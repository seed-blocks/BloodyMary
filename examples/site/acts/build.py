"""Draws the acts of the start page of bloodymary.dev and packs their frames into site/public/acts.

    examples/site/acts/build.sh            all acts
    examples/site/acts/build.sh first      one act, after a change

`BM` names the binary. The facts that the page needs (how many frames, when which words stand there, the real lines of the scene files)
go to site/src/data/acts.json."""

import json
import pathlib
import shutil
import sys

import numpy as np
from PIL import Image

import acts
import mary
from common import OUT, PAPER, ROOT, run
from pack import load, pack

TO, FACTS = ROOT / "site/public/acts", ROOT / "site/src/data/acts.json"


def frames(stage, suffix=""):
    """Renders a scene and gives the files of every `step`th tick."""
    scene = stage.save(suffix, PAPER)
    folder = scene.with_suffix("")
    shutil.rmtree(folder, ignore_errors=True)
    folder.mkdir()
    run("render", scene, "--size", f"{stage.W}x{stage.H}", "-o", folder / "%04d.png")
    return sorted(folder.glob("*.png"))[::stage.step]


def still(path, to, quality=60):
    """One picture for the page itself. What is packed on white becomes as clear as it is light, so that the paper shows through without a blend mode."""
    frame = load(path).astype(float)
    light = frame.min(2, keepdims=True)
    cover = 255 - light
    Image.fromarray(np.dstack([(frame - light) * 255 / np.maximum(cover, 1), cover]).round().astype("uint8")).save(to, "WEBP", quality=quality, alpha_quality=60, method=6)


def main(wanted):
    OUT.mkdir(parents=True, exist_ok=True)
    TO.mkdir(parents=True, exist_ok=True)
    mary.pack()
    facts = json.loads(FACTS.read_text()) if FACTS.exists() else {}
    for name, make in acts.ACTS.items():
        if wanted and name not in wanted:
            continue
        for tall in (False, True):
            shape = "tall" if tall else "wide"
            stage, idle = make(tall)
            files = frames(stage)
            cam = {"cam": [stage.cam(i * stage.step) for i in range(len(files))]} if hasattr(stage, "cam") else {}
            if hasattr(stage, "words"):
                cam["words"] = [stage.words(i * stage.step) for i in range(len(files))]
            pack(files, TO / f"{name}-{shape}", quality=46 if tall else 60, **cam)  # a phone draws two or three of its pixels for one of these
            still(files[0], TO / f"{name}-{shape}-first.webp")
            still(files[stage.best // stage.step], TO / f"{name}-{shape}.webp")
            if idle:
                pack(frames(idle, "_idle"), TO / f"{name}_idle-{shape}")
            last = len(files) - 1
            facts[name] = {"frames": len(files), "down": cam["cam"][-1] if "cam" in cam else 0, "beats": {k: [round(a / stage.step), min(round(b / stage.step), last)] for k, (a, b) in stage.beats.items()}, "lines": stage.lines}
    FACTS.write_text(json.dumps(facts, indent=1, ensure_ascii=False) + "\n")


if __name__ == "__main__":
    main(sys.argv[1:])
