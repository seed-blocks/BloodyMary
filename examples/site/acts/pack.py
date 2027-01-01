"""Packs the frames of an act for the page.

Every twelfth frame is a key: a picture of all that stands on the sheet. A frame between two keys holds only the places in which it differs
from the key before it. So the page can show any frame from a key, which it keeps, and one small picture.
White is paper: the page multiplies the frame with its sheet.

NAME.a   four bytes with the length of the head, the head (JSON), and the keys
NAME.b   the pictures of all other frames, in order"""

import io
import json
import multiprocessing
import pathlib
import struct

import numpy as np
from PIL import Image
from scipy import ndimage

from common import JOBS, PAPER

EVERY, TILE = 12, 32


def load(path):
    """A frame with the colour of the paper divided out."""
    paper = np.array([int(PAPER[i:i + 2], 16) for i in (1, 3, 5)], "float32")
    pixels = np.asarray(Image.open(path).convert("RGB"), "float32") * (255 / paper)
    return np.clip(np.round(pixels), 0, 255).astype("uint8")


def boxes(mask, most=4):
    """The few rectangles, on a grid, that hold all marked pixels."""
    h, w = mask.shape
    grid = np.add.reduceat(np.add.reduceat(mask, range(0, h, TILE), 0, int), range(0, w, TILE), 1) > 0
    found, _ = ndimage.label(grid, np.ones((3, 3)))
    rects = [[c.start * TILE, r.start * TILE, min(c.stop * TILE, w), min(r.stop * TILE, h)] for r, c in ndimage.find_objects(found)]
    area = lambda b: (b[2] - b[0]) * (b[3] - b[1])
    join = lambda a, b: [min(a[0], b[0]), min(a[1], b[1]), max(a[2], b[2]), max(a[3], b[3])]
    while len(rects) > 1:
        cost, i, j = min((area(join(a, b)) - area(a) - area(b), i, j) for i, a in enumerate(rects) for j, b in enumerate(rects) if i < j)
        if len(rects) <= most and cost > 0:
            break
        rects = [r for k, r in enumerate(rects) if k not in (i, j)] + [join(rects[i], rects[j])]
    return rects


def picture(pixels, rects, quality):
    """The rectangles below each other in one WebP."""
    if not rects:
        return b""
    sheet = np.full((sum(b - t for _, t, _, b in rects), max(r - l for l, _, r, _ in rects), 3), 255, "uint8")
    y = 0
    for l, t, r, b in rects:
        sheet[y:y + b - t, :r - l] = pixels[t:b, l:r]
        y += b - t
    out = io.BytesIO()
    Image.fromarray(sheet).save(out, "WEBP", quality=quality, method=6)
    return out.getvalue()


def group(job):
    """A key and the frames that lean on it: for each its rectangles and its picture."""
    paths, quality = job
    key = load(paths[0])
    rects = boxes((key < 250).any(-1), 3)
    done = [(rects, picture(key, rects, quality))]
    for path in paths[1:]:
        now = load(path)
        rects = boxes((np.abs(now.astype("int16") - key) > 7).any(-1))
        done.append((rects, picture(now, rects, quality)))
    return done


def pack(frames, to, quality=60, **more):
    frames, to = [str(f) for f in frames], pathlib.Path(to)
    with multiprocessing.Pool(JOBS) as pool:
        groups = pool.map(group, [(frames[i:i + EVERY], quality) for i in range(0, len(frames), EVERY)])
    head, files = [], {True: bytearray(), False: bytearray()}
    for i, (rects, data) in enumerate(one for g in groups for one in g):
        is_key = i % EVERY == 0
        head.append([len(files[is_key]), len(data), *(v for l, t, r, b in rects for v in (l, t, r - l, b - t))])
        files[is_key] += data
    w, h = Image.open(frames[0]).size
    top = json.dumps({"w": w, "h": h, "every": EVERY, "frames": head, **more}, separators=(",", ":")).encode()
    to.with_suffix(".a").write_bytes(struct.pack("<I", len(top)) + top + files[True])
    to.with_suffix(".b").write_bytes(files[False])
    print(f"{to.name}: {len(frames)} frames, keys {(len(top) + len(files[True])) // 1000} KB, the rest {len(files[False]) // 1000} KB")
