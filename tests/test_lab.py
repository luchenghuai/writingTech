import importlib.util
import json
from pathlib import Path
import sqlite3
import tarfile
import tempfile
import unittest

spec = importlib.util.spec_from_file_location('lab', Path(__file__).resolve().parents[1] / 'scripts/lab.py')
lab = importlib.util.module_from_spec(spec)
spec.loader.exec_module(lab)


class LabTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.path = lab.create('technology-writing-lab', 'technology', 'Technology', self.root / 'labs')
        _, self.config = lab.validate(self.path)

    def test_isolated_install_preserves_source_and_refuses_overwrite(self):
        workspace = lab.init_workspace(self.path, self.config)
        (workspace / 'private.txt').write_text('private source')
        installed = lab.install(self.path, self.config, self.root / 'skills')
        self.assertFalse((installed / 'workspace').exists())
        self.assertEqual(json.loads((installed / 'lab.json').read_text())['id'], self.config['id'])
        with self.assertRaises(ValueError):
            lab.install(self.path, self.config, self.root / 'skills')
        self.assertEqual((workspace / 'private.txt').read_text(), 'private source')

    def test_archive_is_deployable_and_excludes_workspace(self):
        lab.init_workspace(self.path, self.config)
        archive = lab.package(self.path, self.config, self.root / 'release.tar.gz')
        with tarfile.open(archive) as tar:
            names = tar.getnames()
            self.assertIn('install.py', names)
            self.assertIn('technology-writing-lab/SKILL.md', names)
            self.assertFalse(any('/workspace' in name for name in names))
        with self.assertRaises(FileExistsError):
            lab.package(self.path, self.config, archive)

    def test_init_preserves_lessons_and_foreign_keys(self):
        workspace = lab.init_workspace(self.path, self.config)
        ledger = workspace / 'learning/candidate_lessons.jsonl'
        ledger.write_text('{"lesson_id":"L-1","human_status":"pending"}\n')
        lab.init_workspace(self.path, self.config)
        self.assertIn('L-1', ledger.read_text())
        with sqlite3.connect(workspace / 'knowledge/knowledge.sqlite3') as db:
            db.execute('PRAGMA foreign_keys = ON')
            for key, kind in [('lesson:L-1', 'lesson'), ('scene:S-1', 'scene')]:
                db.execute('INSERT INTO data_points(id, kind, label) VALUES (?, ?, ?)', (key, kind, key))
            db.execute("INSERT INTO relations VALUES ('lesson:L-1', 'supported_by', 'scene:S-1', 'draft_v1.md#scene-1', '{}')")
            self.assertEqual(db.execute('SELECT count(*) FROM relations').fetchone()[0], 1)
            with self.assertRaises(sqlite3.IntegrityError):
                db.execute("INSERT INTO relations VALUES ('missing', 'supported_by', 'scene:S-1', 'draft.md', '{}')")

    def test_invalid_names_and_symlinks_rejected(self):
        with self.assertRaises(ValueError):
            lab.create('../escaped', 'office', 'Office', self.root)
        (self.path / 'references/private').symlink_to(self.root)
        with self.assertRaises(ValueError):
            lab.validate(self.path)


if __name__ == '__main__':
    unittest.main()
