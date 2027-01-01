"""python3 -B site/docs_test.py: what a reader of the pages would notice when docs.py is wrong."""

import json
import os
import pathlib
import re
import subprocess
import tempfile
import unittest
from types import SimpleNamespace
from unittest.mock import patch

import docs


class Files(unittest.TestCase):
    def test_linked_public_docs_stops_cleanup_of_both_trees(self):
        with tempfile.TemporaryDirectory() as folder:
            root = pathlib.Path(folder)
            pages, public, other = root / "pages", root / "docs", root / "other"
            for path in (pages, other):
                path.mkdir()
                (path / "keep").write_text("mine")
            public.symlink_to(other)
            with patch.multiple(docs, ROOT=root, PAGES=pages, PUBLIC=public, MEDIA=public / "media",
                                build=lambda bm: ({}, [], {})):
                with self.assertRaisesRegex(SystemExit, "linked"):
                    docs.write("bm")
            for path in (pages, other):
                self.assertEqual((path / "keep").read_text(), "mine")
    def test_a_scene_beside_others_leaves_their_files_alone(self):
        with tempfile.TemporaryDirectory() as folder:
            theirs = [pathlib.Path(folder) / name for name in (".docs_loop.json", ".try_docs_1.json", "scene.json")]
            for path in theirs:
                path.write_text("mine")
            with docs.beside(pathlib.Path(folder), "{}") as one, docs.beside(pathlib.Path(folder), "[]") as two:
                self.assertEqual((one.read_text(), two.read_text()), ("{}", "[]"))
                self.assertNotIn(one, theirs)
            self.assertEqual(sorted(os.listdir(folder)), sorted(p.name for p in theirs))
            self.assertEqual({p.read_text() for p in theirs}, {"mine"})


class Links(unittest.TestCase):
    def test_scene_guide_points_to_existing_files_and_headings(self):
        self.assertEqual(docs.guide_errors(docs.ROOT / "docs/scene.md"), [])

    def test_a_relative_link_counts_from_the_page_that_it_stands_on(self):
        self.assertEqual(docs.address("/docs/camera/", "docs.md"), ("/docs/camera/docs.md", ""))
        self.assertEqual(docs.address("/docs/camera/", "../sound/#voices"), ("/docs/sound/", "voices"))
        self.assertEqual(docs.address("/docs/camera/", "#decide"), ("/docs/camera/", "decide"))
        self.assertEqual(docs.address("/docs/camera.md", "https://bloodymary.dev/docs/sound.md#voices"), ("/docs/sound.md", "voices"))
        self.assertIsNone(docs.address("/docs/camera/", "https://vois.so"))
        self.assertIsNone(docs.address("/docs/camera/", "mailto:a@b.c"))


class Commands(unittest.TestCase):
    def test_command_proof_finds_bm_on_path_from_a_temporary_directory(self):
        with tempfile.TemporaryDirectory() as folder:
            root = pathlib.Path(folder)
            (root / "out").mkdir()
            program = root / "test-bm"
            program.write_text('#!/bin/sh\ntest "$1" = check && test -f "$2"\n')
            program.chmod(0o755)
            chapter = SimpleNamespace(twin='```json\n{"canvas":{},"duration":1}\n```\n```sh\nbm check scene.json\n```', unrun=[])
            with patch.object(docs, "ROOT", root), patch.dict(os.environ, PATH=folder):
                self.assertEqual(docs.follow_commands({"test": chapter}, "test-bm"), (1, []))

    def test_release_downloads_match_the_cli_and_fail_on_http_errors(self):
        package = (docs.ROOT / "cli/package.blood").read_text()
        version = re.search(r'(?m)^\s*version:\s*"([^"]+)"', package)[1]
        matches = subprocess.check_output(
            ["git", "grep", "-I", "-o", "-E", r"(curl[[:blank:]]+([^[:space:]|;&:`]+[[:blank:]]+)*)?https?://[^[:space:]]+/seed-blocks/BloodyMary/releases/download/v[0-9][^/]+/[^[:space:]`\"\\]+"],
            cwd=docs.ROOT, text=True)
        for line in matches.splitlines():
            source, command = line.split(":", 1)
            with self.subTest(source=source):
                self.assertIn(f"/releases/download/v{version}/", command)
                if "/bm-" in command:
                    self.assertIn(f"/bm-{version}-", command)
                if command.startswith("curl"):
                    self.assertIn("-fL", command.split()[1:-1], command)

    scene = json.dumps({"actors": [{"id": "ana"}]})

    def test_only_what_needs_nothing_but_the_scene_is_run(self):
        run = lambda line: docs.runnable(line, self.scene)
        self.assertEqual(run("bm render scene.json -o a.png --frame 24   # one still"), ["render", "scene.json", "-o", "a.png", "--frame", "24"])
        self.assertEqual(run("bm render scene.json -o arc.png --frame 40 --trail ana/hand_l"), ["render", "scene.json", "-o", "arc.png", "--frame", "40", "--trail", "ana/hand_l"])
        for line in ("bm render scene.json -o arc.png --trail bob/hand_l", "bm rig figure.png --joints joints.json -o w.json", "bm voice scene.json", "bm lib add hero.json", "bm new KIND -o scene.json", "ffmpeg -i demo.mp4"):
            self.assertIsNone(run(line), line)


if __name__ == "__main__":
    unittest.main()
