# /// script
# requires-python = ">=3.10"
# dependencies = ["skia-pathops", "fonttools", "brotli"]
# ///
"""Writes examples/logo.json, the wordmark in two seconds, from the same curves: `uv run brand/logo_scene.py`."""
import json

import build as b

FLOOR = 500
paint = lambda c: {"type": "solid", "color": c}


def art(parts, dx=0.0, dy=0.0):
    out = []
    for d, fill, width, is_open in parts:
        part = {"d": b.move(d, 1, -dx, -dy), "join": "round"}
        if fill:
            part["fill"] = paint(fill)
        if width:
            part |= {"stroke": paint(b.INK), "stroke_width": width}
        if is_open:
            part["cap"] = "round"
        out.append(part)
    return {"type": "shape", "parts": out}


letters, _, drop, right = b.wordmark()
bones, slots, keys = [], [], []


def bone(name, x, y, parent=None):
    bones.append({"id": name, "x": round(x, 1), "y": round(y, 1), **({"parent": parent} if parent else {})})


def key(t, ease, **pose):
    keys.append({"t": t, "ease": ease, "bones": pose})


def arrive(name, y, start, long=9, high=-1250):
    if start:
        key(0, "hold", **{name: {"y": round(y + high, 1)}})
    key(start, "back", **{name: {"y": round(y + high, 1)}})
    key(start + long, "linear", **{name: {"y": y}})


# The drop hangs behind the y, so it can come out of it.
first = min(p[0] for p in b.samples(drop))
bone("drop", first + 24, 560)
hang = b.move(b.DROP, 1, -24, -560)
tear = "M0 10L0 10C4 40 24 62 24 90C24 106 14 116 0 116C-14 116 -24 106 -24 90C-24 62 -4 40 0 10L0 10Z"
slots.append({"id": "drop", "bone": "drop", "attachment": "hang"})

order = ["B", "l", "d", "y1", "M", "a", "r", "y2"]
for i, (name, d) in enumerate(zip(order, letters)):
    xs = [p[0] for p in b.samples(d)]
    x = round((min(xs) + max(xs)) / 2, 1)
    bone(name, x, FLOOR)
    slots.append({"id": name, "bone": name, "shape": art([(d, b.INK, None, False)], x, FLOOR)})
    arrive(name, FLOOR, i // 2)

# The two o's come last, asleep. Lids cut across the eyes, as in the film rig.
o = b.o_tomato()
SHUT = 51
rim = lambda cx: b.oval(cx, 357, 141.5, 145.5)
o1 = b.kern(letters[1], rim(0), b.GAP)
for name, x, toward, start in (("o1", o1, 1, 6), ("o2", o1 + 268, -1, 8)):
    bone(name, x, 357)
    arrive(name, 357, start, 8)
    for part in ("lid", "pupils"):
        bone(f"{name}_{part}", 0, -33, name)
    flip = name == "o2"
    parts = b.place(o, flip=flip)
    slots.append({"id": name, "bone": name, "shape": art(parts[:2])})
    slots.append({"id": f"{name}_cut", "bone": f"{name}_lid",
                  "shape": {"type": "clip", "d": "M-130 0L130 0L130 90L-130 90Z", "until": f"{name}_pupils"}})
    slots.append({"id": f"{name}_eyes", "bone": name, "shape": art(parts[2:4])})
    slots.append({"id": f"{name}_pupils", "bone": f"{name}_pupils", "shape": art(parts[4:6], 0, -33)})
    slots.append({"id": f"{name}_lid", "bone": f"{name}_lid", "shape": art(parts[6:7], 0, -33)})
    slots.append({"id": f"{name}_mouth", "bone": name, "shape": art(parts[7:])})
    wake = 20 if name == "o1" else 22
    lid, pupils = f"{name}_lid", f"{name}_pupils"
    key(0, "hold", **{lid: {"y": -33 + SHUT}})
    key(wake, "out", **{lid: {"y": -33 + SHUT}})
    key(wake + 5, "linear", **{lid: {"y": -33}})
    key(29, "inout", **{pupils: {"x": 0}})
    key(32, "linear", **{pupils: {"x": 23 * toward}})
    key(40, "inout", **{pupils: {"x": 23 * toward}})
    key(43, "linear", **{pupils: {"x": 0}})

key(0, "hold", drop={"y": 430})
key(22, "inout", drop={"y": 430})
key(38, "in", drop={"y": 560})
key(48, "inout", drop={"y": 1500})
key(51, "hold", drop={"y": 430})
key(52, "out", drop={"y": 430})
key(59, "linear", drop={"y": 560})
keys += [{"t": 0, "ease": "hold", "slots": {"drop": {"opacity": 0}}}, {"t": 22, "ease": "hold", "slots": {"drop": {"opacity": 1}}},
         {"t": 48, "ease": "hold", "slots": {"drop": {"opacity": 0}}}, {"t": 52, "ease": "hold", "slots": {"drop": {"opacity": 1}}},
         {"t": 37, "ease": "inout", "slots": {"drop": {"morph": {"to": "tear"}}}}, {"t": 40, "slots": {"drop": {"morph": {"at": 1}}}},
         {"t": 50, "slots": {"drop": {"morph": {"to": "hang"}}}}, {"t": 51, "slots": {"drop": {"morph": {"at": 1}}}}]

by_tick = {}
for k in keys:
    into = by_tick.setdefault((k["t"], k.get("ease", "linear")), {"t": k["t"], "ease": k.get("ease", "linear")})
    for field in ("bones", "slots"):
        for name, pose in k.get(field, {}).items():
            into.setdefault(field, {}).setdefault(name, {}).update(pose)

SCALE = 1120 / right
scene = {
    "bm": 1,
    "canvas": {"width": 1280, "height": 720, "fps": 30, "background": paint(b.PAPER)},
    "duration": 60,
    "layers": [{"id": "main"}],
    "rigs": [{"id": "wordmark", "bones": bones, "slots": slots, "skins": [{"id": "default", "parts": [
        {"slot": "drop", "name": "hang", "shape": art([(hang, b.RED, None, False)])},
        {"slot": "drop", "name": "tear", "shape": art([(tear, b.RED, None, False)])}]}]}],
    "actors": [{"id": "logo", "rig": "wordmark", "layer": "main", "keys": [
        {"t": 0, "x": 80, "y": round(360 - 360 * SCALE, 1), "scale": round(SCALE, 4)},
        *(by_tick[k] for k in sorted(by_tick))]}],
}
(b.HERE.parent / "examples/logo.json").write_text(json.dumps(scene, separators=(",", ":")) + "\n")
