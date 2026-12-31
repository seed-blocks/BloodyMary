"""The first screen of bloodymary.dev: a sheet of paper on which a world stands up. Writes OUT/hero-wide.json and OUT/hero-tall.json.

    python3 hero.py OUT MARY.json [BM]

MARY is the pack with her rig `mary`: bones, slots and `roles` as of `bm rig`. To exchange her, give another pack.
Until the beat `rest` things happen once; from there to the end the picture repeats."""

import json
import math
import os
import pathlib
import shutil
import sys

OUT, MARY = (pathlib.Path(a).resolve() for a in sys.argv[1:3])
ART = pathlib.Path(__file__).resolve().parent / "art"
INK, RED, LEAD, SHADE = "#2a241f", "#d9291f", "#6d635a", "#5b3a24"
REST, D = 168, 264
STRIDE = 49  # the tick of her walk in which she stays, in full stride
PACK = OUT / "mary"  # a pack must lie below its scene
shutil.rmtree(PACK, ignore_errors=True)
shutil.copytree(MARY.parent, PACK)

solid = lambda c: {"type": "solid", "color": c}
shape = lambda *p: {"type": "shape", "parts": list(p)}


def stroke(d, color, width, **k):
    return {"d": d, "stroke": solid(color), "stroke_width": width, "cap": "round", "join": "round", **k}


# ---------------------------------------------------------------- wire solids: every edge is a bone in space
def wire(id, points, edges, width=1.6):
    bones, slots = [{"id": "o"}], []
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


# ---------------------------------------------------------------- the ink
def horse():
    """The horse of `cast` in one colour, with streamers for mane and tail. It only cuts the shape out of the wash."""
    red = {k: RED for k in ("coat", "dark", "light", "muzzle", "ear", "inner", "paw", "nose", "line", "mouth", "hair", "hoof", "eye")}
    rigs, actors = [], []
    for id, bone, n, each, thick, curl, lift in (("t1", "tail_1", 11, 28, 32, 7, -14), ("t2", "tail_2", 10, 27, 20, -9, 8), ("t3", "tail_3", 10, 30, 12, 13, -20), ("t4", "tail_2", 9, 25, 8, -16, 26), ("m1", "neck_top", 7, 24, 19, -13, 20), ("m2", "neck", 8, 22, 15, 10, 4), ("m3", "head", 6, 21, 11, -17, 30), ("m4", "neck_top", 7, 21, 8, 15, 8)):
        rigs.append({"id": id, "bones": [{"id": f"b{k}", **({"parent": f"b{k - 1}"} if k else {}), "length": each, "angle": 180 + lift if not k else 0, "bend": curl * (1 if k < n * .55 else -1.3)} for k in range(n)],
                     "springs": [{"id": "s", "bones": [f"b{k}" for k in range(n)], "stiffness": .32, "gravity": -.02, "wind": 1}],
                     "slots": [{"id": f"c{k}", "bone": f"b{k}", "shape": {"type": "capsule", "width": round(max(2.5, thick * math.sin(math.pi * min(1, (k + 2.2) / (n + 2.2))) ** .8), 1), "color": RED, "cap": "round"}} for k in range(n)]})
        actors.append({"id": id, "rig": id, "layer": "ink", "attach": {"actor": "horse", "bone": bone, "inherit_rotation": False}, "keys": [{"t": 0, "x": 0, "y": 0, "opacity": 0}, {"t": 32, "opacity": 0}, {"t": 48, "opacity": 1}]})
    drops = [(-190, -96, 11), (-255, -58, 6), (-318, -120, 8), (-300, 26, 5), (-130, -150, 5), (-372, -34, 4), (-215, 74, 7), (-150, 118, 4)]
    rigs.append({"id": "drops", "bones": [{"id": "o"}], "slots": [{"id": f"d{i}", "bone": "o", "shape": shape({"d": f"M{x - r} {y}a{r} {r * .86} 0 1 1 {2 * r} 0a{r} {r * .86} 0 1 1 {-2 * r} 0Z", "fill": solid(RED)})} for i, (x, y, r) in enumerate(drops)]})
    actors.append({"id": "drops", "rig": "drops", "layer": "ink", "attach": {"actor": "horse", "bone": "croup", "inherit_rotation": False}, "keys": [{"t": 24 * i, "x": 6 * (i % 2), "y": -5 * (i % 2), "opacity": 1 if i > 1 else 0, "ease": "inout"} for i in range(D // 24 + 1)]})
    return red, rigs, actors


def scene(tall):
    W, H = (780, 1560) if tall else (1600, 1000)
    at = lambda wide, phone: phone if tall else wide
    asset = lambda id, f=None: {"id": id, "type": "image", "path": os.path.relpath(ART / f"{f or id}.png", OUT)}
    assets, rigs, actors, effects, layers = [asset("sheet", at("sheet_wide", "sheet_tall")), asset("wash")], solids(), [], [], []
    size = json.loads((ART / "sizes.json").read_text())

    def layer(id, **k):
        layers.append({"id": id, "space": "screen", **k})

    def put(id, x, y, scale=1.0, pivot=(.5, 1), up=None, lay="town", shadow=(16, 10, 14, .34), keys=None, flip=False):
        """A piece of paper art. With `up` it lies flat until that tick, and stands up from its lower edge."""
        assets.append(asset(id))
        w, h = size[id]
        rigs.append({"id": id, "perspective": {"strength": 1, "distance": 1500}, "bones": [{"id": "o"}], "slots": [{"id": "s", "bone": "o", "shape": {"type": "sprite", "asset": id, "pivot_x": pivot[0], "pivot_y": pivot[1], "scale_x": -scale if flip else scale, "scale_y": scale}}]})
        k0 = {"t": 0, "x": x, "y": y}
        ks = keys or []
        if up is not None:
            ks = [{"t": up, "ease": "back", "bones": {"o": {"pitch": 88}}}, {"t": up + 1, "opacity": 1, "ease": "hold"}, {"t": up + 24, "bones": {"o": {"pitch": 0}}}]
            k0 |= {"bones": {"o": {"pitch": 88}}, "opacity": 0, "ease": "hold"}
        actors.append({"id": id, "rig": id, "layer": lay, "keys": [k0, *ks]})
        if shadow:
            sx, sy, r, o = shadow
            effects.append({"id": f"sh_{id}", "start": 0, "duration": D, "target": {"actor": id}, "layer": lay, "kind": {"type": "filter", "filter": {"type": "shadow", "color": SHADE, "radius": r, "offset_x": sx, "offset_y": sy, "opacity": o}}})

    layer("sheet"); layer("far"); layer("town"); layers.append({"id": "ink"}); layer("wash", matte={"by": "ink"}); layer("front"); layer("near")
    rigs.append({"id": "sheet", "bones": [{"id": "o"}], "slots": [{"id": "s", "bone": "o", "shape": {"type": "sprite", "asset": "sheet", "pivot_x": 0, "pivot_y": 0, "scale_x": W / at(1600, 960), "scale_y": H / at(1000, 1440)}}]})
    actors.append({"id": "sheet", "rig": "sheet", "layer": "sheet", "keys": [{"t": 0, "x": 0, "y": 0}]})

    # The town, from far to near: it unfolds after the ink has run.
    ox, oy, k = at((1200, 748, .92), (505, 1216, .62))
    P = lambda x, y: (ox + x * k, oy + y * k)
    put("town_back", *P(20, 0), .86 * k, up=54, lay="far")
    for id, x, y, s, t, f in (("tree_4", -205, -6, .55, 78, 0), ("tree_1", -86, -92, .62, 74, 0), ("house_3", 214, -88, .74, 70, 0), ("house_2", 92, -62, .74, 66, 0), ("tree_3", 196, -40, .6, 82, 0), ("tree_6", 246, -34, .58, 86, 0), ("house_1", -62, -8, .62, 72, 0), ("house_0", 142, -8, .66, 76, 1), ("tree_2", 60, 2, .62, 88, 0), ("tree_5", -160, 12, .7, 90, 0)):
        put(id, *P(x, y), s * k, up=t, flip=bool(f), shadow=(12 * k, 8 * k, 10, .32))
    put("ridge_0", *P(-10, 92), at(.6, .53), lay="town", up=48, shadow=(0, -7, 12, .3))
    put("ridge_1", *P(60, 178), at(.56, .47), lay="town", up=42, shadow=(0, -7, 12, .3))
    put("tree_0", *P(20, 96), .72 * k, up=94, shadow=(12, 8, 10, .34))

    # Wire solids
    for id, x, y, a, b, s in ((("ball", 930, 158, 0, 90, .92), ("cube", 1092, 128, 20, 110, .95), ("tetra", 1236, 92, 0, 120, 1), ("ico", 1496, 436, 0, 72, 1)) if not tall else (("ball", 112, 806, 0, 90, .7), ("cube", 240, 770, 20, 110, .7), ("tetra", 364, 748, 0, 120, .76), ("ico", 706, 1030, 0, 72, .7))):
        spin = (b - a) / (D - REST)
        actors.append({"id": id, "rig": id, "layer": "far", "keys": [{"t": 0, "x": x, "y": y, "scale": s, "turn": "exact", "bones": {"o": {"yaw": a - spin * REST, "pitch": 16}}}, {"t": D, "bones": {"o": {"yaw": b, "pitch": 16}}}]})
        effects.append({"id": f"sh_{id}", "start": 0, "duration": D, "target": {"actor": id}, "layer": "far", "kind": {"type": "filter", "filter": {"type": "shadow", "color": SHADE, "radius": 5, "offset_x": 12, "offset_y": 16, "opacity": .3}}})

    # The bottle, and what runs out of it
    bx, by, bs = at((1452, 128, .74), (668, 806, .56))
    put("bottle", bx, by, bs, (.5, .5), lay="front", shadow=(18, 20, 20, .4))
    hx, hy, hs = at((1140, 336, .8), (424, 930, .56))
    q = bs / .74
    n, m = (bx - 62 * q, by + 18 * q), (hx + 262 * hs / .82, hy + 40 * hs / .82)
    bend = f"M{n[0]:.0f} {n[1]:.0f}C{n[0] - 52 * q:.0f} {n[1] + 6 * q:.0f} {n[0] - 74 * q:.0f} {n[1] + 50 * q:.0f} {n[0] - 62 * q:.0f} {n[1] + 104 * q:.0f}S{m[0] + 78 * q:.0f} {m[1] + 6 * q:.0f} {m[0]:.0f} {m[1]:.0f}"
    # One path, narrower strokes reaching farther: a stream that thins out
    thin = [("#d23524", 27, .4), ("#d23524", 23, .52), ("#d23524", 18, .64), ("#d23524", 13, .76), ("#d23524", 8, .9), ("#d23524", 4, 1), ("#f08a70", 4, .5)]
    rigs.append({"id": "stream", "bones": [{"id": "o"}], "slots": [{"id": f"r{i}", "bone": "o", "shape": shape(stroke(bend, c, w * q))} for i, (c, w, _) in enumerate(thin)]})
    run = lambda t: {f"r{i}": {"trim": {"to": t * e}} for i, (_, _, e) in enumerate(thin)}
    actors.append({"id": "stream", "rig": "stream", "layer": "front", "keys": [{"t": 0, "x": 0, "y": 0, "slots": run(0)}, {"t": 10, "ease": "in", "slots": run(0)}, {"t": 34, "slots": run(1)}]})
    red, more, tails = horse()
    rigs.extend(more)
    pace = 22.5 * hs / .82
    actors.append({"id": "horse", "rig": "horse", "layer": "ink", "palette": red, "ahead": 60, "keys": [{"t": 0, "x": -1500, "y": hy + 150 * hs / .82, "scale": hs * 1.18}, {"t": 92, "opacity": 0}, {"t": 108, "opacity": 1}], "actions": [{"type": "move", "start": 0, "to": -1500 + pace * (D + 60), "duration": D + 60, "style": "gallop"}]})
    actors[-1]["keys"][0]["opacity"] = 0
    actors.extend(tails)
    rigs.append({"id": "wash", "bones": [{"id": "o"}], "slots": [{"id": "s", "bone": "o", "shape": {"type": "sprite", "asset": "wash", "pivot_x": .5, "pivot_y": .5, "scale_x": hs * 1.15, "scale_y": hs}}]})
    actors.append({"id": "wash", "rig": "wash", "layer": "wash", "keys": [{"t": 0, "x": hx - 60, "y": hy}]})

    # The tomato draws circles, because somebody has to
    tx, ty, ts = at((205, 912, .72), (128, 1452, .62))
    tip = (tx - 96 * ts / .72, ty + 26 * ts / .72)
    rings = [stroke(f"M{tip[0] + a * ts:.0f} {tip[1]:.0f}a{a * ts:.0f} {b * ts:.0f} 0 1 1 {-2 * a * ts:.0f} 0a{a * ts:.0f} {b * ts:.0f} 0 1 1 {2 * a * ts:.0f} 0", LEAD + "b0", 1.8) for a, b in ((34, 9), (58, 15), (86, 21), (112, 27))]
    rigs.append({"id": "rings", "bones": [{"id": "o"}], "slots": [{"id": f"r{i}", "bone": "o", "shape": shape(p)} for i, p in enumerate(rings)]})
    rounds = [{"t": 0, "x": 0, "y": 0, "slots": {f"r{i}": {"trim": {"to": 1 if i < 3 else 0}} for i in range(4)}}, {"t": REST + 10, "slots": {"r3": {"trim": {"to": 0}}}}, {"t": REST + 58, "slots": {"r3": {"trim": {"to": 1}}}}, {"t": D - 14, "slots": {"r3": {"opacity": 1}}}, {"t": D - 2, "slots": {"r3": {"opacity": 0}}}]
    actors.append({"id": "rings", "rig": "rings", "layer": "front", "keys": rounds})
    put("tomato", tx, ty, ts, lay="front", shadow=(12, 9, 12, .34))
    assets.extend([asset("eyes_shut"), asset("eyes_right")])
    sprite = lambda a: {"type": "sprite", "asset": a, "pivot_x": .5, "pivot_y": 1, "scale_x": ts, "scale_y": ts}
    rigs[-1]["slots"].append({"id": "eyes", "bone": "o", "attachment": "open"})
    rigs[-1]["skins"] = [{"id": "default", "parts": [{"slot": "eyes", "name": "open", "shape": shape()}, {"slot": "eyes", "name": "shut", "shape": sprite("eyes_shut")}, {"slot": "eyes", "name": "right", "shape": sprite("eyes_right")}]}]
    look = lambda t, n: {"t": t, "slots": {"eyes": {"attachment": n}}}
    actors[-1]["keys"] += [look(22, "shut"), look(25, "open"), look(40, "right"), look(112, "shut"), look(116, "open"), look(REST + 26, "shut"), look(REST + 30, "open"), look(REST + 62, "right"), look(REST + 84, "open")]
    turn = [{"t": t, "rotation": a, "ease": "inout"} for i in range(D // 24 + 1) for t, a in [(24 * i, 1.6 if i % 2 else -1.6)]]
    pencil = [{**q, "x": tip[0] + 3.4 * math.cos(i * math.pi / 2), "y": tip[1] + 1.4 * math.sin(i * math.pi / 2)} for i, q in enumerate([{"t": 6 * i, "ease": "inout"} for i in range(D // 6 + 1)])]
    put("pencil", *tip, ts * .86, (.03, 1), lay="front", shadow=(9, 6, 9, .3), keys=pencil[1:])

    # Mary, out of her sketch
    f, big, x0, x1 = at((892, .84, 668, 880), (1408, .66, 236, 452))
    scrawl = [stroke(f"M{x} {f + 6 + (i * 7) % 11}q{60 + (i * 13) % 50} {-9 + (i * 5) % 8} {150 + (i * 29) % 90} {(i * 3) % 7}", LEAD + "66", 2) for i, x in enumerate(range(int(x0 - 190 * big), int(x1 + 90 * big), 13))]
    rigs.append({"id": "scrawl", "bones": [{"id": "o"}], "slots": [{"id": "s", "bone": "o", "shape": shape(*scrawl)}]})
    actors.append({"id": "scrawl", "rig": "scrawl", "layer": "front", "keys": [{"t": 0, "x": 0, "y": 0}]})
    # Her sketch wears the same rig, in the middle of a step
    actors.append({"id": "pencil_mary", "rig": "mary", "skins": ["sketch"], "layer": "front", "keys": [{"t": 0, "x": x0, "y": f, "scale": big, "pose": "@walk"}]})
    mary = {"id": "mary", "rig": "mary", "layer": "near", "keys": [{"t": 0, "x": x0, "y": f, "scale": big, "opacity": 0, "ease": "hold"}, {"t": 20, "ease": "linear", "opacity": 0}, {"t": 30, "opacity": 1}],
            "actions": [{"type": "move", "start": 26, "to": x1 + 330 * big, "style": "walk"}, {"type": "freeze", "start": STRIDE, "duration": D}]}
    actors.append(mary)
    effects.append({"id": "sh_mary", "start": 0, "duration": D, "target": {"actor": "mary"}, "layer": "near", "kind": {"type": "filter", "filter": {"type": "shadow", "color": SHADE, "radius": 16, "offset_x": 20, "offset_y": 9, "opacity": .3}}})
    return {"bm": 1, "use": ["lib:horse", {"from": f"mary/{MARY.name}", "rigs": ["mary"]}], "canvas": {"width": W, "height": H, "fps": 24}, "beats": {"rest": REST}, "duration": D, "layers": layers, "assets": assets, "rigs": rigs, "actors": actors, "effects": effects, "wind": {"x": -.9, "y": -.05, "gust": .5},
            "camera": {"follow": [{"targets": [{"actor": "horse"}], "start": 0, "duration": D, "lag": 0, "offset_x": hx - W / 2, "offset_y": hy - H / 2, "fade_out": 0}]}}


for name, tall in (("wide", False), ("tall", True)):
    (OUT / f"hero-{name}.json").write_text(json.dumps(scene(tall), indent=1) + "\n")
