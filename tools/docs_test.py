"""Run with python3 -B tools/docs_test.py."""

import pathlib
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

import docs
from skill_files import copy_skill


class Probes(unittest.TestCase):
    def test_failed_probe_preserves_existing_scene(self):
        with tempfile.TemporaryDirectory() as folder:
            root = pathlib.Path(folder)
            existing = root / ".try_0.json"
            existing.write_text("mine")
            with patch.object(docs, "ROOT", root), patch.object(docs, "snippets", return_value=["{}"]), \
                    patch.object(docs.ranges, "find", side_effect=RuntimeError):
                with self.assertRaises(RuntimeError):
                    docs.fields("bm")
            self.assertEqual(list(root.iterdir()), [existing])
            self.assertEqual(existing.read_text(), "mine")


class Distribution(unittest.TestCase):
    def test_only_public_skill_files_enter_the_book(self):
        with tempfile.TemporaryDirectory() as folder:
            root = pathlib.Path(folder)
            (root / 'cli').mkdir()
            shutil.copy(docs.ROOT / 'LICENSING.md', root)
            (root / 'tools').mkdir()
            for name in ('docs.py', 'ranges.py', 'skill_files.py'):
                shutil.copy(docs.ROOT / 'tools' / name, root / 'tools')
            (root / 'docs').mkdir()
            skill = root / 'skills/bloodymary'
            copy_skill(skill)
            (skill / '.env').write_text('PRIVATE_TOKEN')
            (skill / 'references/private.md').write_text('PRIVATE_NOTE')
            cmd = [sys.executable, '-B', 'tools/docs.py', '--book']
            subprocess.run(cmd, cwd=root, check=True)
            book = (root / 'cli/book.blood').read_text()
            self.assertTrue('SKILL.md' in book and 'PRIVATE_' not in book and 'evals/' not in book)
            for name in ('references/licence.md', 'recipes'):
                path = skill / name
                target = path.rename(root / path.name)
                path.symlink_to(target)
                self.assertNotEqual(subprocess.run(cmd, cwd=root, capture_output=True).returncode, 0)
                path.unlink()
                target.rename(path)


if __name__ == '__main__':
    unittest.main()
