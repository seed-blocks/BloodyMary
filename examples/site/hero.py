"""The first screen of bloodymary.dev: a sheet of paper on which a world stands up. Writes OUT/hero-wide.json and OUT/hero-tall.json,
and OUT/paper-wide.json and OUT/paper-tall.json: the same sheet with nothing on it, of which the page below is made.

    python3 hero.py OUT MARY.json BM

MARY is the pack with her rig `mary`: bones, slots and `roles` as of `bm rig`. To exchange her, give another pack.
Until the beat `rest` things happen once; from there to the end the picture repeats."""

import json
import math
import os
import pathlib
import random
import shutil
import subprocess
import sys

OUT, MARY, BM = (pathlib.Path(a).resolve() for a in sys.argv[1:4])
ART = pathlib.Path(__file__).resolve().parent / "art"
DEMO = ART.parent.parent / "demo"
sys.path.insert(0, str(DEMO))

from ink import gallop  # noqa: E402  the ink stallion of the film "A little more"

INK, RED, LEAD, SHADE = "#2a241f", "#d9291f", "#6d635a", "#5b3a24"
REST, D = 120, 216
ROUND = 72  # what repeats must repeat in this many ticks: frame 192 melts into frame 120
LONGER = 1.06  # the torn lower edge of the sheet lies below the picture: on the page the paper goes on
PACK = OUT / "mary"  # a pack must lie below its scene
shutil.rmtree(PACK, ignore_errors=True)
shutil.copytree(MARY.parent, PACK)

solid = lambda c: {"type": "solid", "color": c}
shape = lambda *p: {"type": "shape", "parts": list(p)}


def stroke(d, color, width, **k):
    return {"d": d, "stroke": solid(color), "stroke_width": width, "cap": "round", "join": "round", **k}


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


# ---------------------------------------------------------------- Mary's walk out of the sketch
def stride(x0, floor, big, start):
    """Her walk to the last long step, and that step: she lands wide, sways over her feet, and stays there. Returns her keys and actions.

    The walk is the engine's. Two ticks before the second landing its pose is read with `bm pose`, and keys take over from there."""
    walk = {"type": "move", "start": 0, "to": 2000, "speed": 1.5, "energy": 1.45}
    probe = {"bm": 1, "use": [{"from": f"mary/{MARY.name}", "rigs": ["mary"]}], "canvas": {"width": 800, "height": 800, "fps": 24}, "duration": 60, "layers": [{"id": "l"}],
             "actors": [{"id": "mary", "rig": "mary", "layer": "l", "keys": [{"t": 0, "x": 0, "y": 0}], "actions": [walk]}]}
    path = OUT / "probe.json"
    path.write_text(json.dumps(probe))

    def pose(t):
        found = json.loads(subprocess.run([BM, "pose", str(path), "--frame", str(t)], check=True, capture_output=True, text=True).stdout)
        return {b["id"]: b for b in found["actors"][0]["bones"]}

    poses = [pose(t) for t in range(34)]
    apart = [p["foot_l"]["start"]["x"] - p["foot_r"]["start"]["x"] for p in poses]
    landings = [t for t in range(6, 33) if abs(apart[t]) > abs(apart[t - 1]) and abs(apart[t]) >= abs(apart[t + 1])]
    land = landings[1]
    take = land - 2
    lead, rear = ("foot_l", "foot_r") if apart[land] > 0 else ("foot_r", "foot_l")
    parent = {b["id"]: b.get("parent") for b in json.loads(MARY.read_text())["rigs"][0]["bones"]}
    turn = lambda a: (a + 180) % 360 - 180
    body = ("spine", "chest", "neck", "head", "upper_arm_l", "forearm_l", "hand_l", "upper_arm_r", "forearm_r", "hand_r")
    local = lambda p: {b: turn(p[b]["angle"] - p[parent[b]]["angle"]) for b in body}
    T, now = start + take, poses[take]
    flat = {f: poses[0][f]["angle"] for f in (lead, rear)}  # her feet flat on the ground
    back = now[rear]["start"]["x"]
    front, mid = back + 262, back + 148  # where the long step lands, and the hips between the feet
    foot = lambda x, y, r: {"x": round(x0 + x * big, 2), "y": round(floor + y * big, 2), "rotation": round(r, 2), "mix": 1}
    hip = lambda p: (p["hip"]["start"]["x"], p["hip"]["start"]["y"])
    a, b = local(now), local(poses[land + 1])
    b = {k: a[k] + turn(b[k] - a[k]) for k in body}
    b[f"upper_arm{lead[4:]}"] += 27  # the far arm swings out behind her, where it can be seen
    # Keys of a place replace the way of the action, so they repeat it up to the last step
    way = [{"t": start + t, "x": round(x0 + hip(p)[0] * big, 2)} for t, p in enumerate(poses[:take])]

    def key(t, x, y, angles, feet, ease):
        return {"t": t, "ease": ease, "x": round(x0 + x * big, 2), "bones": {"hip": {"y": round(y, 2)}, **{k: {"angle": round(v, 2)} for k, v in angles.items()}}, "ik": feet}

    swing = lambda k, by: {**k, "spine": k["spine"] + 2 * by, "chest": k["chest"] + 1.4 * by, "head": k["head"] - 2.2 * by, f"upper_arm{rear[4:]}": k[f"upper_arm{rear[4:]}"] - 7 * by, f"upper_arm{lead[4:]}": k[f"upper_arm{lead[4:]}"] + 6 * by}
    x, y = hip(now)
    down = -312
    heel = lambda r: foot(back + (r - 33) * .72, -49.6 - (r - 33) * .56, r)
    ground = {lead: foot(front, -49.6, flat[lead]), rear: heel(58)}
    keys = [key(T, x, y, a, {lead: foot(now[lead]["start"]["x"], now[lead]["start"]["y"], now[lead]["angle"]), rear: foot(back, now[rear]["start"]["y"], now[rear]["angle"])}, "linear"),
            key(T + 3, x + (mid - x) * .66, y + (down - y) * .6, b, {lead: foot(front - 14, -55, flat[lead] - 16), rear: heel(55)}, "out"),
            key(T + 7, x + (mid - x) * .93, down + 6, swing(b, .8), {**ground, rear: heel(56)}, "out"),
            key(T + 14, mid + 6, down, swing(b, 1.2), {**ground, rear: heel(62)}, "inout"),
            key(T + 28, mid - 2, down - 1, swing(b, -.3), ground, "inout")]
    # Then she only breathes: one slow sway to a round of the film
    for t in range(REST - 48, D + 1, 12):
        s = math.sin((t - REST) / ROUND * math.tau)
        keys.append(key(t, mid + 4 * s, down + 2.5 * math.cos((t - REST) / ROUND * math.tau), swing(b, .55 * math.sin((t - REST) / ROUND * math.tau - .8)), {**ground, rear: heel(60 + 2 * s)}, "auto"))
    return way + [k for k in keys if k["t"] <= T + 28 or k["t"] > T + 38], [{**walk, "start": start, "to": round(x0 + 2000 * big)}]


def scene(tall):
    W, H = (780, 1560) if tall else (1600, 1000)
    at = lambda wide, phone: phone if tall else wide
    asset = lambda id, f=None: {"id": id, "type": "image", "path": os.path.relpath(ART / f"{f or id}.png", OUT)}
    assets, rigs, actors, effects, layers = [asset("sheet", at("sheet_wide", "sheet_tall"))], solids(), [], [], []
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

    layer("sheet"); layer("far"); layer("town"); layer("ink"); layer("front"); layer("near")
    rigs.append({"id": "sheet", "bones": [{"id": "o"}], "slots": [{"id": "s", "bone": "o", "shape": {"type": "sprite", "asset": "sheet", "pivot_x": 0, "pivot_y": 0, "scale_x": W / at(1600, 960), "scale_y": LONGER * H / at(1000, 1440)}}]})
    actors.append({"id": "sheet", "rig": "sheet", "layer": "sheet", "keys": [{"t": 0, "x": 0, "y": 0}]})

    # The town, from far to near: it unfolds after the ink has run.
    ox, oy, k = at((1200, 748, .92), (505, 1216, .62))
    P = lambda x, y: (ox + x * k, oy + y * k)
    put("town_back", *P(20, 0), .86 * k, up=54, lay="far")
    for id, x, y, s, t, f in (("tree_4", -205, -6, .55, 78, 0), ("tree_1", -86, -92, .62, 74, 0), ("house_3", 214, -88, .74, 70, 0), ("house_2", 92, -62, .74, 66, 0), ("tree_3", 196, -40, .6, 82, 0), ("tree_6", 246, -34, .58, 86, 0), ("house_1", -62, -8, .62, 72, 0), ("house_0", 142, -8, .66, 76, 1), ("tree_2", 60, 2, .62, 88, 0), ("tree_5", -160, 12, .7, 90, 0)):
        put(id, *P(x, y), s * k, up=t, flip=bool(f), shadow=(12 * k, 8 * k, 10, .32))
    put("ridge_0", *P(at(-10, -30), 92), at(.6, .42), lay="town", up=48, shadow=(0, -7, 12, .3))
    put("ridge_1", *P(at(60, -20), 178), at(.56, .4), lay="town", up=42, shadow=(0, -7, 12, .3))
    put("tree_0", *P(20, 96), .72 * k, up=94, shadow=(12, 8, 10, .34))

    # Wire solids
    for id, x, y, a, b, s in ((("ball", 930, 158, 0, 90, .92), ("cube", 1092, 128, 20, 110, .95), ("tetra", 1236, 92, 0, 180, 1), ("ico", 1496, 436, 0, 180, 1)) if not tall else (("ball", 108, 792, 0, 90, .66), ("cube", 238, 742, 20, 110, .66), ("tetra", 372, 722, 0, 180, .72), ("ico", 706, 1030, 0, 180, .7))):
        spin = (b - a) / ROUND
        actors.append({"id": id, "rig": id, "layer": "far", "keys": [{"t": 0, "x": x, "y": y, "scale": s, "turn": "exact", "bones": {"tilt": {"pitch": 16}, "o": {"yaw": a - spin * REST}}}, {"t": D, "bones": {"o": {"yaw": a + spin * (D - REST)}}}]})
        effects.append({"id": f"sh_{id}", "start": 0, "duration": D, "target": {"actor": id}, "layer": "far", "kind": {"type": "filter", "filter": {"type": "shadow", "color": SHADE, "radius": 5, "offset_x": 12, "offset_y": 16, "opacity": .3}}})

    # The bottle, and what runs out of it
    bx, by, bs = at((1452, 128, .74), (672, 772, .54))
    put("bottle", bx, by, bs, (.5, .5), lay="front", shadow=(18, 20, 20, .4))
    hx, hy, hs = at((1072, 326, .325), (398, 902, .25))
    q = bs / .74
    n, m = (bx - 62 * q, by + 18 * q), (hx + 300 * hs, hy + 40 * hs)
    bend = f"M{n[0]:.0f} {n[1]:.0f}C{n[0] - 58 * q:.0f} {n[1] + 4 * q:.0f} {n[0] - 84 * q:.0f} {n[1] + 52 * q:.0f} {n[0] - 62 * q:.0f} {n[1] + 122 * q:.0f}S{m[0] + 118 * q:.0f} {m[1] + 14 * q:.0f} {m[0]:.0f} {m[1]:.0f}"
    # One path, narrower strokes reaching farther: a stream that thins out. Light runs down it for as long as it pours
    n_ = 16
    thin = [("#cf3122", 26 - 23.5 * (i / (n_ - 1)) ** .8, .3 + .7 * i / (n_ - 1)) for i in range(n_)]
    glint = {**stroke(bend, "#f4937a", 4 * q), "dash": [34 * q, 30 * q, 9 * q, 47 * q]}
    rigs.append({"id": "stream", "bones": [{"id": "o"}], "slots": [*({"id": f"r{i}", "bone": "o", "shape": shape(stroke(bend, c, round(w * q, 2)))} for i, (c, w, _) in enumerate(thin)), {"id": "glint", "bone": "o", "shape": {**shape(glint), "x": -5 * q, "y": -2 * q}}]})
    run = lambda t: {**{f"r{i}": {"trim": {"to": t * e}} for i, (_, _, e) in enumerate(thin)}, "glint": {"trim": {"to": t * .5}}}
    actors.append({"id": "stream", "rig": "stream", "layer": "front", "keys": [{"t": 0, "x": 0, "y": 0, "slots": {**run(0), "glint": {"trim": {"to": 0}, "dash_offset": 0}}}, {"t": 10, "ease": "in", "slots": run(0)}, {"t": 34, "slots": run(1)}, {"t": D, "slots": {"glint": {"dash_offset": -round(120 * q * 11, 1)}}}]})
    # The stallion rises out of the end of the stream and gallops where he is, a little to and fro
    for part in ("chest", "fore", "hoof", "rear", "heel", "plume"):
        assets.append({"id": part, "type": "image", "path": os.path.relpath(DEMO / f"art/{part}.png", OUT)})
    rigs.append(gallop())
    drift = [{"t": t, "x": round(hx + 9 * math.sin((t - REST) / ROUND * math.tau), 1), "y": round(hy - 7 * math.cos((t - REST) / ROUND * math.tau), 1), "rotation": -4, "scale": hs, "ease": "auto"} for t in range(72, D + 1, 12)]
    actors.append({"id": "horse", "rig": "ink", "layer": "ink", "play": [{"clip": "stride", "start": 0}],
                   "keys": [{"t": 0, "x": m[0], "y": m[1], "scale": .02, "rotation": -30, "opacity": 0, "ease": "hold"}, {"t": 33, "opacity": 1, "x": m[0], "y": m[1], "scale": .04, "rotation": -30, "ease": "out"}, *drift]})
    drops = [(-300, -210, 9), (-395, -150, 5), (-455, -20, 7), (-120, -250, 5), (-330, 170, 6), (-210, 235, 4)]
    rigs.append({"id": "drops", "bones": [{"id": "o"}], "slots": [{"id": f"d{i}", "bone": "o", "shape": shape({"d": f"M{x - r} {y}a{r} {r * .9} 0 1 1 {2 * r} 0a{r} {r * .9} 0 1 1 {-2 * r} 0Z", "fill": solid("#d9402f")})} for i, (x, y, r) in enumerate(drops)]})
    actors.append({"id": "drops", "rig": "drops", "layer": "ink", "keys": [{"t": 0, "x": hx, "y": hy, "scale": hs * 2, "opacity": 0}, {"t": 52, "opacity": 0, "scale": hs * .7, "ease": "out"}, {"t": 66, "opacity": 1, "scale": hs * 1.75}]})

    # The tomato draws circles, because somebody has to
    tx, ty, ts = at((205, 912, .72), (150, 1476, .52))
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
    actors[-1]["keys"] += [look(22, "shut"), look(25, "open"), look(40, "right"), look(112, "shut"), look(116, "open"), look(REST + 26, "shut"), look(REST + 30, "open"), look(REST + 46, "right"), look(REST + 70, "open")]
    pencil = [{**q, "x": tip[0] + 3.4 * math.cos(i * math.pi / 2), "y": tip[1] + 1.4 * math.sin(i * math.pi / 2)} for i, q in enumerate([{"t": 6 * i, "ease": "inout"} for i in range(D // 6 + 1)])]
    put("pencil", *tip, ts * .86, (.03, 1), lay="front", shadow=(9, 6, 9, .3), keys=pencil[1:])

    # Mary, out of her sketch
    f, big, x0 = at((892, .76, 712), (1392, .585, 330))
    left, right = at((330, 1330), (190, 700))
    chance = random.Random(7)
    scrawl = []
    for _ in range(30):  # loose pencil lines, dense under her feet
        long = chance.uniform(.16, .5) * (right - left)
        a, y = min(max(chance.gauss(.45, .24), 0), 1) * (right - left - long) + left, f + 6 + chance.gauss(0, 6)
        scrawl.append(stroke(f"M{a:.0f} {y + chance.uniform(0, 7):.1f}C{a + long * .3:.0f} {y - 5:.1f} {a + long * .65:.0f} {y - 3:.1f} {a + long:.0f} {y + chance.uniform(-2, 6):.1f}", LEAD + chance.choice(("40", "55", "70")), round(chance.uniform(1, 2.2), 1)))
    rigs.append({"id": "scrawl", "bones": [{"id": "o"}], "slots": [{"id": "s", "bone": "o", "shape": shape(*scrawl)}]})
    actors.append({"id": "scrawl", "rig": "scrawl", "layer": "front", "keys": [{"t": 0, "x": 0, "y": 0}]})
    # Her sketch wears the same rig, in the first moment of the same step. Colour climbs into it from the shoes, and that is Mary.
    keys, actions = stride(x0, f, big, 34)
    first = {"t": 0, "x": x0, "y": f, "scale": big, "ease": "hold"}
    actors.append({"id": "pencil_mary", "rig": "mary", "skins": ["sketch"], "layer": "front", "settle": False, "keys": [first], "actions": [{**actions[0], "start": 0}, {"type": "freeze", "start": 1, "duration": D}]})
    climb = [(12, ("leg_r", "leg_l")), (17, ("arm_r", "arm_l", "body")), (22, ("ends", "ring")), (24, ("head", "tail"))]
    colour = [{"t": t + n, "slots": {s: {"opacity": o} for s in slots}} for t, slots in climb for n, o in ((0, 0), (7, 1))]
    first = {**first, "slots": {s: {"opacity": 0} for _, slots in climb for s in slots}}
    actors.append({"id": "mary", "rig": "mary", "layer": "near", "settle": False, "keys": sorted([first, *colour, *keys], key=lambda k: k["t"]), "actions": actions})
    effects.append({"id": "sh_mary", "start": 0, "duration": D, "target": {"actor": "mary"}, "layer": "near", "kind": {"type": "filter", "filter": {"type": "shadow", "color": SHADE, "radius": 16, "offset_x": 20, "offset_y": 9, "opacity": .3}}})
    return {"bm": 1, "use": [{"from": f"mary/{MARY.name}", "rigs": ["mary"]}], "canvas": {"width": W, "height": H, "fps": 24}, "beats": {"rest": REST}, "duration": D, "layers": layers, "assets": assets, "rigs": rigs, "actors": actors, "effects": effects, "wind": {"x": -.9, "y": -.05, "gust": .5}}


for name, tall in (("wide", False), ("tall", True)):
    film = scene(tall)
    (OUT / f"hero-{name}.json").write_text(json.dumps(film, indent=1) + "\n")
    bare = {k: film[k] for k in ("bm", "canvas")} | {"duration": 2, "layers": film["layers"][:1], "assets": film["assets"][:1], "rigs": [r for r in film["rigs"] if r["id"] == "sheet"], "actors": film["actors"][:1]}
    # The second frame shows the sheet up to its torn lower end
    H = film["canvas"]["height"]
    bare["actors"] = [{**bare["actors"][0], "keys": [{"t": 0, "x": 0, "y": 0, "ease": "hold"}, {"t": 1, "y": -H * (LONGER - 1)}]}]
    (OUT / f"paper-{name}.json").write_text(json.dumps(bare, indent=1) + "\n")
