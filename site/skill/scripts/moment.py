#!/usr/bin/env python3
"""The tick of a named moment, and whether a blow lands there.

    moment.py scene.json cut.contact                         -> cut.contact is tick 60
    moment.py scene.json cut.contact ash/hand_l bo/chest     -> ... and the gap in pixels between the two

`bm render --frame` and `bm pose --frame` take numbers only, and a moment moves when anything before it does."""
import json
import math
import os
import re
import subprocess
import sys
import tempfile


def tick_of(scene_file, moment):
    with open(scene_file) as f:
        scene = json.load(f)
    # A lone click at the moment: the list that comes with the sound names its tick.
    # The tracks stay, because mouths may follow them.
    tracks = (scene.get("audio") or {}).get("tracks", [])
    scene["audio"] = {"auto": False, "tracks": tracks, "sounds": [{"start": moment, "type": "click"}]}
    folder = os.path.dirname(os.path.abspath(scene_file))
    with tempfile.NamedTemporaryFile("w", suffix=".json", prefix=".moment_", dir=folder, delete=False) as f:
        json.dump(scene, f)
    wav = f.name[:-5] + ".wav"
    try:
        got = subprocess.run(["bm", "render", f.name, "-o", wav], capture_output=True, text=True)
    finally:
        for path in (f.name, wav):
            if os.path.exists(path):
                os.remove(path)
    found = re.search(r"tick ([\d.]+): click.*Written", got.stdout + got.stderr)
    if not found:
        sys.exit(got.stdout + got.stderr or f"no tick for {moment}")
    return round(float(found[1]))


def bones(pose, name):
    actor, bone = name.split("/")
    for a in pose["actors"]:
        if a["id"] == actor:
            for b in a["bones"]:
                if b["id"] == bone:
                    return b
    sys.exit(f"no bone {name}")


def gap(a, b):
    """From the tip of `a` to the nearest place on the line of `b`."""
    px, py = a["tip"]["x"], a["tip"]["y"]
    x0, y0, x1, y1 = b["start"]["x"], b["start"]["y"], b["tip"]["x"], b["tip"]["y"]
    dx, dy = x1 - x0, y1 - y0
    length = dx * dx + dy * dy
    s = max(0, min(1, ((px - x0) * dx + (py - y0) * dy) / length)) if length else 0
    return math.hypot(px - x0 - s * dx, py - y0 - s * dy)


scene_file, moment, *pair = sys.argv[1:]
tick = tick_of(scene_file, moment)
print(f"{moment} is tick {tick}")
if pair:
    out = subprocess.run(["bm", "pose", scene_file, "--frame", str(tick)], capture_output=True, text=True).stdout
    pose = json.loads(out)
    print(f"{pair[0]} is {gap(bones(pose, pair[0]), bones(pose, pair[1])):.0f} px from {pair[1]}")
