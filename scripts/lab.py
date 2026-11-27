#!/usr/bin/env python3
"""Create, validate, package and install isolated writing labs (stdlib only)."""
import argparse
import json
import os
from pathlib import Path
import re
import shutil
import sqlite3
import tarfile
import tempfile

ROOT = Path(__file__).resolve().parents[1]
PAYLOAD = ('SKILL.md', 'lab.json', 'writeTech.md', 'rules.md', 'references')


def validate(lab):
    lab = Path(lab).resolve()
    for item in PAYLOAD:
        if not (lab / item).exists():
            raise ValueError(f'Missing {item}: {lab}')
    config = json.loads((lab / 'lab.json').read_text())
    name = config['id']
    if not re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*-writing-lab', name) or len(name) > 64:
        raise ValueError('ID must be lowercase kebab-case ending in -writing-lab (max 64)')
    if lab.name != name or config['schema_version'] != 1:
        raise ValueError('Folder must match ID; schema_version must be 1')
    if not config.get('type') or not config.get('title'):
        raise ValueError('type and title are required')
    if not isinstance(config.get('workspace'), str) or not config['workspace'].strip():
        raise ValueError('workspace must be a nonempty path')
    sources = config.get('sources')
    if not isinstance(sources, list):
        raise ValueError('sources must be a list')
    ids = set()
    for source in sources:
        if not source.get('id') or source['id'] in ids:
            raise ValueError('Sources require unique nonempty IDs')
        ids.add(source['id'])
        if source.get('kind') not in ('markdown', 'sqlite', 'directory', 'url') or not source.get('location'):
            raise ValueError('Sources require kind and location')
    skill = (lab / 'SKILL.md').read_text()
    if not skill.startswith('---\n') or f'\nname: {name}\n' not in skill or '\ndescription: ' not in skill:
        raise ValueError('Invalid skill frontmatter')
    # Never package links to private data or another lab, even inside references.
    for item in PAYLOAD:
        path = lab / item
        for entry in [path, *path.rglob('*')] if path.is_dir() else [path]:
            if entry.is_symlink():
                raise ValueError(f'Symlink not allowed in skill payload: {entry}')
    return lab, config


def create(name, kind, title, parent):
    if not re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*-writing-lab', name) or len(name) > 64:
        raise ValueError('Invalid lab ID')
    dest = Path(parent).resolve() / name
    if dest.exists():
        raise ValueError(f'Refusing to overwrite {dest}')
    dest.mkdir(parents=True)
    (dest / 'references').mkdir()
    config = dict(schema_version=1, id=name, type=kind, title=title,
                  workspace='workspace', sources=[], role_map=None)
    (dest / 'lab.json').write_text(json.dumps(config, ensure_ascii=False, indent=2) + '\n')
    (dest / 'SKILL.md').write_text(f'''---
name: {name}
description: Write and revise {kind} material with lab-specific techniques, evidence and persistent review history.
---

# {title}

Read `lab.json`, `writeTech.md`, `rules.md` and `references/knowledge.md`.
Resolve paths relative to this skill directory. Persist work under the configured
workspace, using `drafts/runs/<unique-run-id>/` and `learning/`.
Use the user's audience, format and success criteria to set the review rubric;
save it with the brief before drafting and keep it stable within a run.
This is a new lab with no established domain techniques or approved lessons.
Do not inherit fiction rubrics or assert expertise from another lab.

Read only relevant configured sources and explicitly supplied materials. Record
provenance. Save the brief, versioned drafts, reviews, comparison and report,
with input/output paths and hashes in manifest.json. Make at most two revision
rounds unless requested otherwise. Select the strongest supported version.
Label same-context reviews honestly. Extract candidate lessons with evidence;
only explicit user decisions promote them to approved rules.
''')
    (dest / 'writeTech.md').write_text(f'# {title}: writing techniques\n\nNo accumulated domain techniques yet. Add source-backed methods with scope,\nexceptions and evidence; distinguish editorial judgment from measured outcomes.\n')
    (dest / 'rules.md').write_text('# Rules\n\nPreserve version history and source provenance. Keep candidate lessons separate\nfrom approved rules. Never invent metrics. External delivery requires an explicit\nrequest. Read external databases without mutation.\n')
    for file in ('knowledge.md', 'knowledge.sql'):
        shutil.copyfile(ROOT / 'labs/shuangwen-writing-lab/references' / file, dest / 'references' / file)
    validate(dest)
    return dest


def init_workspace(lab, config):
    workspace = Path(config['workspace']).expanduser()
    if not workspace.is_absolute():
        workspace = lab / workspace
    for subdir in ('drafts/runs', 'learning', 'techniques', 'knowledge'):
        (workspace / subdir).mkdir(parents=True, exist_ok=True)
    seeds = {'candidate_lessons.jsonl': '', 'rejected_lessons.jsonl': '',
             'approved_rules.md': '# Approved rules\n\nNo approved rules yet.\n',
             'effectiveness_log.csv': 'observation_id,lesson_id,run_id,metric,value,source_ref\n'}
    for name, content in seeds.items():
        path = workspace / 'learning' / name
        try:
            with path.open('x') as stream:
                stream.write(content)
        except FileExistsError:
            pass
    with sqlite3.connect(workspace / 'knowledge/knowledge.sqlite3') as db:
        db.executescript((lab / 'references/knowledge.sql').read_text())
    return workspace


def install(lab, config, skills_dir):
    parent = Path(skills_dir).expanduser().resolve()
    parent.mkdir(parents=True, exist_ok=True)
    dest = parent / config['id']
    if dest.exists():
        raise ValueError(f'Refusing to overwrite installed lab: {dest}')
    with tempfile.TemporaryDirectory(dir=parent, prefix='.lab-install-') as tmp:
        staging = Path(tmp) / config['id']
        staging.mkdir()
        for item in PAYLOAD:
            src = lab / item
            if src.is_dir():
                shutil.copytree(src, staging / item)
            else:
                shutil.copyfile(src, staging / item)
        validate(staging)
        staging.rename(dest)
    return dest


def package(lab, config, output):
    output = Path(output).resolve()
    output.parent.mkdir(parents=True, exist_ok=True)
    # Exclusive creation protects previous releases.
    with output.open('xb') as stream, tarfile.open(fileobj=stream, mode='w:gz') as archive:
        archive.add(Path(__file__), arcname='install.py')
        for item in PAYLOAD:
            archive.add(lab / item, arcname=f"{config['id']}/{item}")
    return output


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest='command', required=True)
    new = commands.add_parser('create')
    new.add_argument('name')
    new.add_argument('--type', required=True)
    new.add_argument('--title', required=True)
    new.add_argument('--parent', type=Path, default=ROOT / 'labs')
    for command in ('validate', 'init-workspace', 'install', 'package'):
        sub = commands.add_parser(command)
        sub.add_argument('lab', type=Path)
        if command == 'install':
            sub.add_argument('--skills-dir', type=Path,
                             default=Path(os.environ.get('CODEX_HOME', '~/.codex')).expanduser() / 'skills')
        if command == 'package':
            sub.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    try:
        if args.command == 'create':
            result = create(args.name, args.type, args.title, args.parent)
        else:
            lab, config = validate(args.lab)
            if args.command == 'validate':
                result = f'Valid: {lab}'
            elif args.command == 'init-workspace':
                result = init_workspace(lab, config)
            elif args.command == 'install':
                result = install(lab, config, args.skills_dir)
            else:
                result = package(lab, config, args.output)
        print(result)
    except (ValueError, KeyError, OSError, sqlite3.Error) as error:
        parser.exit(1, f'Error: {error}\n')


if __name__ == '__main__':
    main()
