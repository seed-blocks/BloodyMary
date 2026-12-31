"""Pictures out of pictures: a pencil drawing of finished art, and the outline of a figure as a path."""

import json

import numpy as np
from PIL import Image, ImageFilter
from skimage import measure

from common import OUT, run


def render(scene, size, frame=0):
    to = scene.with_suffix(".png")
    run("render", scene, "--frame", frame, "--size", size, "-o", to)
    return Image.open(to).convert("RGBA")


def draft(scene, name, frame=0, fine=2):
    """Edges as pencil lines, `fine` times as large as the canvas: where light or alpha changes, the pencil pressed, unevenly."""
    canvas = json.loads(scene.read_text())["canvas"]
    w, h = canvas["width"], canvas["height"]
    art = render(scene, f"{fine * w}x{fine * h}", frame).filter(ImageFilter.GaussianBlur(1.6))
    pixels = np.asarray(art, float) / 255
    alpha = pixels[..., 3]
    light = (pixels[..., :3] @ [.3, .59, .11]) * alpha + (1 - alpha) * 1.25
    dy, dx = np.gradient(light)
    edge = np.clip((np.hypot(dx, dy) - .008) * 14, 0, 1) ** .7
    chance = np.random.default_rng(3)
    grain = np.asarray(Image.fromarray((chance.random((fine * h // 4, fine * w // 4)) * 255).astype("uint8")).resize((fine * w, fine * h), Image.BICUBIC), float) / 255
    ink = np.clip(edge * (.55 + .75 * grain), 0, 1)
    out = np.zeros((fine * h, fine * w, 4), "uint8")
    out[..., :3] = (98, 90, 82)
    out[..., 3] = (ink * 200).astype("uint8")
    Image.fromarray(out).save(OUT / f"{name}.png")


def outline(scene, frame=0):
    """The outer edge of all that is solid enough, on the canvas, as an SVG path."""
    canvas = json.loads(scene.read_text())["canvas"]
    art = render(scene, f"{canvas['width']}x{canvas['height']}", frame)
    solid = np.asarray(art.filter(ImageFilter.GaussianBlur(1.2)), float)[..., 3] > 105
    longest = max(measure.find_contours(np.pad(solid, 1).astype(float), .5), key=len) - 1
    points = measure.approximate_polygon(longest, .7)
    return "M" + "L".join(f"{b:.1f} {a:.1f}" for a, b in points[:-1]) + "Z"
