"""python3 -B examples/site/cards/cards_test.py: what cards.py writes stays in its own folders, also where somebody has put a link."""

import json
import os
import pathlib
import sys
import tempfile
import unittest
from unittest import mock

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import cards


class Links(unittest.TestCase):
    def test_a_link_is_replaced_and_its_target_left_alone(self):
        with tempfile.TemporaryDirectory() as folder:
            root = pathlib.Path(folder)
            here, public, data, theirs = root / "cards", root / "public", root / "cards.json", root / "theirs"
            for path in (here / "stills", public, theirs):
                path.mkdir(parents=True)
            bm = root / "bm"  # writes its output as any program would
            bm.write_text('#!/bin/sh\nshift 3\necho drawn > "$1"\n')
            bm.chmod(0o755)
            guide = "guide-chart"
            links = [here / "start.json", here / f"{guide}.json", here / f"stills/{guide}.jpg", public / "start.jpg", public / f"{guide}.jpg", data]
            for i, link in enumerate(links):
                (theirs / str(i)).write_text("mine")
                link.symlink_to(theirs / str(i))
            with mock.patch.multiple(cards, HERE=here, PUBLIC=public, DATA=data, BM=str(bm)):
                cards.draw(["start", guide])
            self.assertEqual([(theirs / str(i)).read_text() for i in range(len(links))], ["mine"] * len(links))
            self.assertEqual([p.name for p in links if p.is_symlink()], [])
            self.assertEqual(json.loads(links[0].read_text())["canvas"]["width"], 1200)
            self.assertEqual({p.stat().st_mode & 0o777 for p in links}, {0o644})
            left = [f for _, _, files in os.walk(root) for f in files if f.startswith(".")]
            self.assertEqual(left, [])


if __name__ == "__main__":
    unittest.main()
