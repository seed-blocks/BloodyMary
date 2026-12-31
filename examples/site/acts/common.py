"""What all acts of bloodymary.dev share: the size of the sheet, its colours, and a stage that collects a scene.

An act is drawn on the plain colour of the paper. `pack.py` divides that colour out again, and the page multiplies the frame with its real paper:
so nothing needs an outline, and the grain is not in the frames. An act is made twice, `wide` (1600 x 1000) for a window
that is broader than high and `tall` (780 x 1400) for a phone. The scroll of the visitor is its clock: `build.py` renders every second tick."""

import json
import math
import os
import pathlib
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent.parent.parent
ART, DEMO, FONTS = HERE.parent / "art", ROOT / "examples/demo", ROOT / "examples/launch/fonts"
OUT, BM, MARY = ROOT / "out/acts", pathlib.Path(os.environ.get("BM", ROOT / "out/bm")).resolve(), ROOT / "examples/mary/mary.json"
sys.path.insert(0, str(DEMO))

PAPER = "#fce9d4"
INK, RED, LEAD, SHADE, YELLOW = "#031a1a", "#c8281c", "#6d635a", "#5b3a24", "#f2b233"
SIZES = json.loads((ART / "sizes.json").read_text())

solid = lambda c: {"type": "solid", "color": c}
shape = lambda *p: {"type": "shape", "parts": list(p)}


def smooth(x):
    x = min(max(x, 0), 1)
    return x * x * (3 - 2 * x)


def stroke(d, color, width, **k):
    return {"d": d, "stroke": solid(color), "stroke_width": width, "cap": "round", "join": "round", **k}



def run(*args):
    done = subprocess.run([str(BM), *map(str, args)], capture_output=True, text=True)
    if done.returncode:
        raise SystemExit(f"bm {' '.join(map(str, args))}\n{done.stdout}{done.stderr}")
    return done.stdout


class Stage:
    """Collects one scene. `at(wide, tall)` picks what fits the shape."""

    def __init__(self, name, tall, duration):
        self.name, self.tall, self.duration = name, tall, duration
        self.W, self.H = (780, 1400) if tall else (1600, 1000)
        self.at = lambda wide, phone: phone if tall else wide
        self.layers, self.assets, self.rigs, self.actors, self.effects, self.use = [], [], [], [], [], []
        self.more = {}
        self.step = 2  # a frame of the page for so many ticks
        self.best = duration - 1  # the tick that stands for the act where nothing moves
        self.beats, self.lines = {}, {}  # words of the page and when they stand there; real lines of the scene

    def layer(self, id, **k):
        self.layers.append({"id": id, **k})

    def asset(self, id, path=None, type="image"):
        if not any(a["id"] == id for a in self.assets):
            self.assets.append({"id": id, "type": type, "path": os.path.relpath(path or ART / f"{id}.png", OUT)})
        return id

    def font(self):
        return self.asset("display", FONTS / "Sansita-Black.ttf", "font")

    def rig(self, id, slots, **k):
        self.rigs.append({"id": id, "bones": [{"id": "o"}], "slots": slots, **k})

    def actor(self, id, layer, keys, rig=None, **k):
        self.actors.append({"id": id, "rig": rig or id, "layer": layer, "keys": keys, **k})
        return self.actors[-1]

    def shadow(self, id, layer, x=12, y=9, radius=12, opacity=.32):
        self.effects.append({"id": f"sh_{id}", "start": 0, "duration": self.duration, "target": {"actor": id}, "layer": layer,
                             "kind": {"type": "filter", "filter": {"type": "shadow", "color": SHADE, "radius": radius, "offset_x": x, "offset_y": y, "opacity": opacity}}})

    def put(self, id, x, y, scale=1.0, pivot=(.5, 1), up=None, layer="town", shadow=(16, 10, 14, .34), keys=(), flip=False, rise=17, name=None):
        """A piece of paper art. With `up` it lies flat until that tick, and stands up from its lower edge."""
        name = name or id
        self.asset(id)
        self.rigs.append({"id": name, "perspective": {"strength": 1, "distance": 1500}, "bones": [{"id": "o"}],
                          "slots": [{"id": "s", "bone": "o", "shape": {"type": "sprite", "asset": id, "pivot_x": pivot[0], "pivot_y": pivot[1], "scale_x": -scale if flip else scale, "scale_y": scale}}]})
        k0, ks = {"t": 0, "x": x, "y": y}, list(keys)
        if up is not None:
            ks = [{"t": up, "ease": "back", "bones": {"o": {"pitch": 88}}}, {"t": up + 1, "opacity": 1, "ease": "hold"}, {"t": up + rise, "bones": {"o": {"pitch": 0}}}]
            k0 |= {"bones": {"o": {"pitch": 88}}, "opacity": 0, "ease": "hold"}
        if ks and ks[0]["t"] == 0:
            k0 |= ks.pop(0)
        self.actor(name, layer, [k0, *ks])
        if shadow:
            self.shadow(name, layer, *shadow)
        return self.actors[-1]

    def quote(self, name, thing):
        """Keeps a piece of the scene, as it is written in the file, for the page to show."""
        def find(node):
            return node == thing or any(find(v) for v in (node.values() if isinstance(node, dict) else node if isinstance(node, list) else ()))
        assert find(self.scene()), f"{name}: this line is not in the scene"
        self.lines[name] = json.dumps(thing, ensure_ascii=False)

    def scene(self, ground=None):
        return {"bm": 1, **({"use": self.use} if self.use else {}), "canvas": {"width": self.W, "height": self.H, "fps": 24, **({"background": solid(ground)} if ground else {})}, "duration": self.duration,
                "layers": self.layers, "assets": self.assets, "rigs": self.rigs, "actors": self.actors, "effects": self.effects, **self.more}

    def save(self, suffix="", ground=None):
        path = OUT / f"{self.name}{suffix}-{'tall' if self.tall else 'wide'}.json"
        path.write_text(json.dumps(self.scene(ground), indent=1) + "\n")
        return path


# ---------------------------------------------------------------- wire solids: every edge is a bone in space
def wire(id, points, edges, width=1.6):
    bones, slots = [{"id": "tilt"}, {"id": "o", "parent": "tilt"}], []  # turned about its own axis first, then tilted: so it looks the same after a part of a turn
    for i, (a, b) in enumerate(edges):
        (x, y, z), (u, v, w) = points[a], points[b]
        n = math.dist((x, y, z), (u, v, w))
        bones.append({"id": f"e{i}", "parent": "o", "x": x, "y": y, "z": z, "length": n, "angle": math.degrees(math.atan2(v - y, u - x)), "yaw": -math.degrees(math.asin((w - z) / n))})
        slots.append({"id": f"e{i}", "bone": f"e{i}", "shape": {"type": "capsule", "width": width, "color": INK, "cap": "round"}})
    return {"id": id, "perspective": {"strength": 1, "distance": 900}, "bones": bones, "slots": slots}


def near(points, far):
    """All pairs that lie as close as the closest."""
    pairs = [(math.dist(p, q), i, j) for i, p in enumerate(points) for j, q in enumerate(points) if i < j]
    least = min(p[0] for p in pairs)
    return [(i, j) for n, i, j in pairs if n < least * far]


def solids():
    k, g = 50, (1 + 5 ** .5) / 2
    cube = [(x * k, y * k, z * k) for x in (-1, 1) for y in (-1, 1) for z in (-1, 1)]
    tetra = [(x * 34, y * 34, z * 34) for x, y, z in ((1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1))]
    ico = [(x * 27, y * 27, z * 27) for a in (-1, 1) for b in (-g, g) for x, y, z in ((0, a, b), (a, b, 0), (b, 0, a))]
    ring, ball, edges = 16, [], []
    for f in (lambda c, s: (c, s, 0), lambda c, s: (0, s, c), lambda c, s: (c, 0, s), lambda c, s: (c * .82, .57, s * .82), lambda c, s: (c * .82, -.57, s * .82)):
        n = len(ball)
        ball += [tuple(58 * v for v in f(math.cos(t * math.tau / ring), math.sin(t * math.tau / ring))) for t in range(ring)]
        edges += [(n + t, n + (t + 1) % ring) for t in range(ring)]
    return [wire("cube", cube, near(cube, 1.05)), wire("tetra", tetra, near(tetra, 1.05)), wire("ico", ico, near(ico, 1.05)), wire("ball", ball, edges, 1.3)]
