"""What the scenes of the page of capabilities share: the paper, the brand's colours, and its painted things."""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
EXAMPLES = HERE.parent
sys.path.insert(0, str(EXAMPLES / "demo"))
sys.dont_write_bytecode = True

PAPER, INK, RED, OCHRE, LEAF, PLUM, BONE, CLAY = "#fce9d4", "#142324", "#c8281c", "#e2a72e", "#75874a", "#6b2747", "#fff6e8", "#d9b99a"
FOLDERS = {"site": "../site/art", "demo": "../demo/art", "studio": "../demo/studio-art", "mary": "../mary", "here": "art"}
SIZES = json.loads((EXAMPLES / "site/art/sizes.json").read_text())


def solid(color):
    return {"type": "solid", "color": color}


def k(t, x=None, y=None, scale=None, **more):
    return {a: b for a, b in {"t": t, "x": x, "y": y, "scale": scale, **more}.items() if b is not None}


def path(d, fill=None, stroke=None, width=6, **more):
    part = {"d": d, **({"fill": solid(fill)} if fill else {}), **({"stroke": solid(stroke), "stroke_width": width, "cap": "round", "join": "round"} if stroke else {}), **more}
    return {"type": "shape", "parts": [part]}


def oval(x, y, r, h=None):
    h = h or r
    return f"M{x - r} {y}a{r} {h} 0 1 1 {2 * r} 0a{r} {h} 0 1 1 {-2 * r} 0Z"


class Scene:
    """A scene in the making. Things are added back to front on the layers `back`, `main`, `front` and `type`."""

    def __init__(self, duration, width=1200, height=750, fps=24, layers=("back", "main", "front", "type"), background=PAPER, **more):
        self.data = {"bm": 1, "canvas": {"width": width, "height": height, "fps": fps}, "duration": duration, **more}
        if background:
            self.data["canvas"]["background"] = solid(background)
        if layers:
            self.data["layers"] = [{"id": n} if isinstance(n, str) else n for n in layers]
        for key in ("assets", "rigs", "actors", "effects"):
            self.data.setdefault(key, [])
        self.actors, self.effects, self.rigs = self.data["actors"], self.data["effects"], self.data["rigs"]

    def asset(self, folder, name):
        if name not in [a["id"] for a in self.data["assets"]]:
            kind = "jpg" if name.startswith("deckle") else "png"
            self.data["assets"].append({"id": name, "type": "image", "path": f"{FOLDERS[folder]}/{name}.{kind}"})
        return name

    def font(self, name="poster"):
        if name not in [a["id"] for a in self.data["assets"]]:
            self.data["assets"].append({"id": name, "type": "font", "path": f"lib:{name}"})
        return name

    def mary(self):
        """Mary's painted rig, with her pictures."""
        pack = json.loads((EXAMPLES / "mary/mary.json").read_text())
        self.rigs += pack["rigs"]
        self.data["assets"] += [{**a, "path": "../mary/" + a["path"]} for a in pack["assets"]]

    def actor(self, id, layer="main", keys=None, **more):
        self.actors.append({"id": id, **({"layer": layer} if layer else {}), "keys": keys or [{"t": 0}], **more})
        return self.actors[-1]

    def thing(self, id, shape, layer="main", keys=None, **more):
        self.rigs.append({"id": id, "bones": [{"id": "o"}], "slots": [{"id": "s", "bone": "o", "shape": shape}]})
        return self.actor(id, layer, keys, rig=id, **more)

    def picture(self, id, folder, name, layer="main", keys=None, pivot=(.5, 1), **more):
        self.asset(folder, name)
        return self.thing(id, {"type": "sprite", "asset": name, "pivot_x": pivot[0], "pivot_y": pivot[1]}, layer, keys, **more)

    def text(self, id, text, size, layer="type", keys=None, color=INK, font="poster", align="center", **more):
        self.font(font)
        return self.thing(id, {"type": "text", "asset": font, "text": text, "size": size, "align": align, "fill": solid(color), **more}, layer, keys)

    def effect(self, id, kind, target, layer="main", start=0, duration=None, **more):
        self.effects.append({"id": id, "layer": layer, "start": start, "duration": duration or self.data["duration"] - start, "target": target, "kind": kind, **more})

    def shadow(self, actor, radius=9, x=7, y=6, opacity=.26, layer="main"):
        """The shadow of cut paper on the sheet."""
        self.effect(f"shade_{actor}", {"type": "filter", "filter": {"type": "shadow", "color": "#582708", "radius": radius, "offset_x": x, "offset_y": y, "opacity": opacity}}, {"actor": actor}, layer)

    def ground(self, x, y, wide, layer="back", id=None, keys=None):
        """A soft contact shadow, painted once."""
        id = id or f"ground_{len(self.actors)}"
        return self.picture(id, "demo", "shade", layer, keys or [k(0, x, y, wide / 700)], pivot=(.5, .5))

    def save(self, name):
        data = {a: b for a, b in self.data.items() if b != []}
        # One line for each rig and picture, so that what is particular to the scene can be read
        rows = [f'"{key}": ' + ("[\n  " + ",\n  ".join(json.dumps(v, ensure_ascii=False) for v in value) + "]" if isinstance(value, list) else json.dumps(value, ensure_ascii=False)) for key, value in data.items()]
        (HERE / f"{name}.json").write_text("{" + ",\n ".join(rows) + "}\n")
