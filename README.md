# Writing labs: structure and guidelines

Each lab is an independently installable skill with its own techniques, rules,
source registry and persistent learning. Shared Python tooling handles lifecycle
operations; domain prompts and rubrics belong to individual labs.

```text
template/writingLabTemplate.tar.gz  Source template with lab-local workspace paths
scripts/lab.py                    Shared create/validate/install/package tooling
labs/<type>-writing-lab/
  SKILL.md                        Portable skill entrypoint
  lab.json                        Identity, workspace and source configuration
  writeTech.md                    Domain writing knowledge
  rules.md                        Domain constraints and review conventions
  references/                     Prompts, procedures and knowledge schema
  workspace/                      Local runtime data (ignored by Git)
    drafts/runs/<run-id>/          Immutable drafts, reviews and manifest
    learning/                     Candidate/approved/rejected lessons and metrics
    techniques/                   Reviewable candidate catalog
    knowledge/knowledge.sqlite3   Typed data points and evidence relationships
```

## Use the initial lab

From this repository, with Python 3.9 or newer and no third-party dependencies:

```sh
python3 scripts/lab.py validate labs/shuangwen-writing-lab
python3 scripts/lab.py init-workspace labs/shuangwen-writing-lab
python3 scripts/lab.py install labs/shuangwen-writing-lab
```

Installation copies only skill instructions, configuration and references into
`$CODEX_HOME/skills/shuangwen-writing-lab` (default `~/.codex/skills/`). Use
`--skills-dir /path/to/skills` for another host/runtime. Existing installations
are refused to protect accumulated work. For an upgrade, compare instructions,
back up the installed lab and explicitly merge changes; do not delete its
workspace. Invoke the installed skill as `$shuangwen-writing-lab` in a session
that has discovered it. These commands do not publish or message anyone.

The installed skill is a standalone copy. Its default workspace is beside that
installed skill, not the repository workspace. To share persistent work
intentionally, configure an absolute workspace path in `lab.json` before
installation. Verify permissions on the execution host.

## Deploy a lab to another host

```sh
python3 scripts/lab.py package labs/shuangwen-writing-lab --output dist/shuangwen-writing-lab.tar.gz
```

The archive includes the lab and `install.py`; it excludes drafts, learning
ledgers, databases and external sources. Extract a trusted release into a new
directory, then run:

```sh
python3 install.py install shuangwen-writing-lab --skills-dir ~/.codex/skills
```

The bundled tool also supports `validate` and `init-workspace`. Use `create`
from the source repository, where the shared scaffold resources are available.
Review configured paths before deploying: a source location on one machine
may not exist on another. Release archives refuse to overwrite an existing file.

## Add a different writing lab

```sh
python3 scripts/lab.py create technology-writing-lab --type technology --title 'Technology Writing Lab'
python3 scripts/lab.py create office-writing-lab --type office --title 'Office Writing Lab'
```

These commands create independent, usable starting structures without importing
shuangwen assumptions. The repository includes shuangwen-writing-lab and bainingbing-writing-lab.
The latter uses 白凝冰 as the female protagonist (女主) and first-person narrator
“我”, with its own viewpoint rules, prompts, techniques and learning workspace.
It was created from the template; historical examples remain reference material.
The `longnovel-writing-lab` lab (display title `longNovel-writing-lab`) is created
with the shared `create` scaffold for long-form novels. It has its own workspace,
chapter/arc continuity guidance and empty learning state; no other lab's domain
rules or approved lessons are inherited. IDs and folder names use lowercase as
required by the template tooling. Validate it with
`python3 scripts/lab.py validate labs/longnovel-writing-lab`.

For each new lab:

1. Define its audience, deliverables, style, evidence requirements and review
   rubric in its own `writeTech.md`, `rules.md` and optional prompt references.
   A new lab starts with no accumulated techniques or approved lessons.
2. Register relevant data sources in `lab.json.sources`. Both included fiction labs default `role_map` to
   `~/src_code/dockerCopy/seedanceApi/novel/roleMap/roleMap.yaml`. Expand `~` on
   the execution host; override the path or set it to `null` to use the brief’s
   cast. New generic labs have no role map by default. Keep secrets out of configuration.
3. Use the [knowledge contract](labs/shuangwen-writing-lab/references/knowledge.md)
   copied into each lab to link lessons to source excerpts, runs, entities,
   claims and audience observations. Custom types/relations need no table changes.
4. Validate, initialize its workspace and test a representative brief before
   packaging with the same commands, substituting the new lab path.

Keep domain learning local. Sharing a source or importing another lab's lesson
requires explicit provenance and a new applicability review; approval is not
inherited. Preserve run versions, keep candidate and approved rules distinct,
and record real evidence before claiming audience effectiveness. The relational
database indexes evidence; the learning ledger remains the approval authority.

## Template provenance and adaptation

The shuangwen lab imports all seven original reference files and `writeTech.md`
from the supplied archive. The imported workflow is retained as
`references/template-workflow.md`. Active knowledge and run paths in the workflow
and review references now point to this lab’s local `workspace/`; the template archive
uses the same lab-local knowledge paths. `lab.json` records its current SHA-256.
The new entrypoint overrides legacy host paths, required role-map assumptions,
runtime-specific delegation and automatic integration behavior. Read that
entrypoint before using the imported prompts. Historical database counts and
source-specific observations are imported claims, not locally verified data.

No external corpora or existing approved lessons were supplied. The character
map is referenced through the configured default path and is not bundled.
The new learning workspace begins empty; the imported writing guidance is kept
separate from approved rules. The shuangwen workflow preserves the template's
plot-first and behavior-second reviews with independent scores and bounded
revision rounds.

## Verify tooling

```sh
python3 -m unittest discover -s tests -v
```

Tests cover isolated creation/installation, archive contents, overwrite refusal,
persistence across initialization, and evidence relationship integrity.
