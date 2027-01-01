"""Build a scene from Python when it has more parts than you want to type.

    from bmkit import *
    s = scene(1920, 1080, 30, "#101418", duration=180, font="fonts/Anton-Regular.ttf", layers=["set", "type"])
    put(s, art("card", path("M0 0 H600 V300 H0 Z", "#ffffff")), "set", 200, 200)
    put(s, text("title", "HELLO", 160, "#ff5a36", animate=rise("intro")), "type", 960, 540)
    s["beats"] = {"intro": 6}
    save(s, "scene.json")

Everything is a plain dict of the scene format, so change or add any field by hand."""
import json


def solid(color):
    return {"type": "solid", "color": color}


def scene(width, height, fps, background, duration, layers, font=None, **more):
    s = {"canvas": {"width": width, "height": height, "fps": fps}, "duration": duration,
         "assets": [{"id": "font", "type": "font", "path": font}] if font else [],
         "layers": [l if isinstance(l, dict) else {"id": l} for l in layers], "rigs": [], "actors": [], **more}
    if background:
        s["canvas"]["background"] = solid(background) if isinstance(background, str) else background
    return s


def _rig(name, shape):
    return {"id": name, "bones": [{"id": "b"}], "slots": [{"id": "s", "bone": "b", "attachment": "a"}],
            "skins": [{"id": "default", "parts": [{"slot": "s", "name": "a", "shape": shape}]}]}


def text(name, words, size, color, align="center", font="font", **more):
    """`more` is any field of Attachment.text. For a counter pass words=None and count={...}."""
    shape = {"type": "text", "asset": font, "size": size, "align": align, "fill": solid(color), **more}
    if words is not None:
        shape["text"] = words
    return _rig(name, shape)


def path(d, fill=None, stroke=None, width=None, **more):
    p = {"d": d, **more}
    if fill:
        p["fill"] = solid(fill) if isinstance(fill, str) else fill
    if stroke:
        p["stroke"] = solid(stroke) if isinstance(stroke, str) else stroke
        p["stroke_width"] = width or 4
    return p


def art(name, *paths):
    """Flat art: one rig out of paths, back to front."""
    return _rig(name, {"type": "shape", "parts": list(paths)})


def round_rect(x, y, w, h, r):
    return (f"M{x + r} {y} H{x + w - r} Q{x + w} {y} {x + w} {y + r} V{y + h - r} Q{x + w} {y + h} {x + w - r} {y + h} "
            f"H{x + r} Q{x} {y + h} {x} {y + h - r} V{y + r} Q{x} {y} {x + r} {y} Z")


def put(s, rig, layer, x=0, y=0, *keys, **first):
    """Add the rig and one actor of the same name. `first` joins the key at 0; `keys` follow it. Returns the actor."""
    if isinstance(rig, dict):
        s["rigs"].append(rig)
        rig = rig["id"]
    actor = {"id": rig, "rig": rig, "layer": layer, "keys": [{"t": 0, "x": x, "y": y, **first}, *keys]}
    s["actors"].append(actor)
    return actor


def rise(start, end=None, by="char", y=160, each=1, duration=14):
    """Letters, words or lines that rise from behind an edge, and leave upwards by `end`."""
    a = {"by": by, "mask": True, "start": start, "in": {"from": {"y": y}, "ease": "expo", "each": each, "duration": duration}}
    if end is not None:
        a.update(end=end, out={"to": {"y": -y}, "ease": "expo_in"})
    return a


def save(s, file):
    with open(file, "w") as f:
        json.dump(s, f, indent=1, ensure_ascii=False)
