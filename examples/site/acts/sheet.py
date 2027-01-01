"""The paper of the page, out of the two painted sheets: a piece that repeats without a seam, and the torn upper and lower ends that lie over it."""

import json
import os

import numpy as np
from PIL import Image

from common import ART, OUT, ROOT, run

LONGER = 1.06  # the sheet is drawn a little longer than the picture, so that its torn lower end lies below it
TO = ROOT / "site/public/media"


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for shape, (w, h), art, fold, band in (("wide", (1600, 1000), (1600, 1000), 600, (90, 200)), ("tall", (780, 1560), (960, 1440), 900, (90, 200))):
        scene = {"bm": 1, "canvas": {"width": w, "height": h, "fps": 24}, "duration": 2, "layers": [{"id": "sheet"}],
                 "assets": [{"id": "sheet", "type": "image", "path": os.path.relpath(ART / f"sheet_{shape}.png", OUT)}],
                 "rigs": [{"id": "sheet", "bones": [{"id": "o"}], "slots": [{"id": "s", "bone": "o", "shape": {"type": "sprite", "asset": "sheet", "pivot_x": 0, "pivot_y": 0, "scale_x": w / art[0], "scale_y": LONGER * h / art[1]}}]}],
                 "actors": [{"id": "sheet", "rig": "sheet", "layer": "sheet", "keys": [{"t": 0, "x": 0, "y": 0, "ease": "hold"}, {"t": 1, "y": -h * (LONGER - 1)}]}]}
        path = OUT / f"sheet-{shape}.json"
        path.write_text(json.dumps(scene))
        run("render", path, "--size", f"{w}x{h}", "-o", OUT / f"sheet-{shape}-%d.png")
        upper, lower = (np.asarray(Image.open(OUT / f"sheet-{shape}-{i}.png").convert("RGB")) for i in (0, 1))
        piece = upper[h - fold:]
        save = lambda pixels, name, quality: Image.fromarray(pixels).save(TO / f"{name}-{shape}.webp", "WEBP", quality=quality, alpha_quality=60, method=6)
        save(np.vstack([piece[::-1], piece]), "paper", 40)  # upside down, then upright: it joins itself at both ends
        fade = lambda strip, ramp: np.dstack([strip, np.broadcast_to((np.clip(ramp, 0, 1) * 255).astype("uint8")[:, None], strip.shape[:2])])
        top, end = band
        save(fade(upper[:top], (top - np.arange(top)) / 40), "top", 60)
        save(fade(lower[h - end:], np.arange(end) / 100), "end", 60)


if __name__ == "__main__":
    main()
