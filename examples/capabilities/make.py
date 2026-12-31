"""Writes the scenes of the page of capabilities. The film's own scenes stay in examples/demo.

    python3 make.py              all of them
    python3 make.py dog cat      only these
"""
import sys

import acting
import graphic
import world

wanted = sys.argv[1:]
for scene in acting.SCENES + graphic.SCENES + world.SCENES:
    if not wanted or scene.__name__ in wanted:
        scene()
