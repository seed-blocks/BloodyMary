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


# ---------------------------------------------------------------- Mary: eyes that find the visitor
def eyes():
    """Makes the copy of her pack fit for this scene. It gets two slots: `gaze`, eyes turned to the visitor, and `lids`, for a blink. Traced from her head, in its pixels."""
    path = PACK / MARY.name
    pack = json.loads(path.read_text())
    rig = pack["rigs"][0]
    bones = {b["id"]: b for b in rig["bones"]}
    x, y, angle = 0, bones["hip"]["y"], 0
    for id in ("spine", "chest", "neck"):
        angle += bones[id].get("angle", 0)
        x, y = x + bones[id]["length"] * math.cos(math.radians(angle)), y + bones[id]["length"] * math.sin(math.radians(angle))
    c, s = (f(math.radians(angle + bones["head"]["angle"])) for f in (math.cos, math.sin))

    def place(points):
        """From pixels of her head into the bone `head`; the root of the rig is at 495, 1505 of the picture."""
        put = [((px - 495) * .431 - x, (py - 1505) * .431 - y) for px, py in points]
        return [(round(u * c + v * s, 2), round(v * c - u * s, 2)) for u, v in put]

    bones["upper_arm_r"]["y"] -= 13  # the far shoulder sits behind her, or its sleeve looks out in front when the arm swings back

    line = lambda points: "M" + "L".join(f"{u} {v}" for u, v in place(points))
    near = [(507, 208.3), (513.7, 204.7), (524.9, 202.9), (537.1, 204.7), (544.5, 209), (548.8, 216), (550.4, 224), (550.8, 231.6), (541.2, 230.4), (529, 226.9), (517.8, 220.7), (510.6, 214.4)]
    far = [(572.3, 223), (574.9, 218), (579, 216.6), (581.4, 220), (581.6, 237.6), (577, 235.4), (573.4, 230.4)]
    ring = lambda x, y, a, b: [(x + a * math.cos(k * math.tau / 28), y + b * math.sin(k * math.tau / 28)) for k in range(28)]

    def inside(points, hole):
        """What of a shape lies in an eye (Sutherland and Hodgman, 1974)."""
        for (ax, ay), (bx, by) in zip(hole, hole[1:] + hole[:1]):
            side = lambda q: (bx - ax) * (q[1] - ay) - (by - ay) * (q[0] - ax)
            kept = []
            for p, q in zip(points, points[1:] + points[:1]):
                a, b = side(p), side(q)
                if a >= 0:
                    kept.append(p)
                if (a >= 0) != (b >= 0):
                    kept.append((p[0] + (q[0] - p[0]) * a / (a - b), p[1] + (q[1] - p[1]) * a / (a - b)))
            points = kept
        return points

    area = lambda points, colour: {"d": line(points) + "Z", "fill": solid(colour)}

    def pair(white, iris, pupil, skin, lash, glint):
        look = shape(area(near, white), area(inside(ring(530.5, 216, 10.6, 11.4), near), iris), area(inside(ring(530.5, 216, 5.6, 6.2), near), pupil), area(ring(527, 212, 2.2, 2.4), glint),
                     area(far, white), area(inside(ring(576.8, 226.6, 3.9, 9), far), iris), area(inside(ring(576.8, 226.4, 2.1, 5), far), pupil), area(ring(575.8, 223, .9, 1.8), glint))
        lid = shape(area([(498, 202), (508, 197), (524, 194.5), (540, 198), (549, 206), (554, 218), (554, 233), (541, 233), (526, 229), (512, 220), (503, 210)], skin), stroke(line([(495, 203), (505, 214), (517, 223), (531, 229), (543, 231.5), (553, 231)]), lash, 1.9),
                    area([(571.5, 224), (573, 215), (578, 211.5), (582, 213), (582, 239), (576, 236.6), (572.5, 231)], skin), stroke(line([(572, 229), (575.4, 234.6), (581.4, 237.8)]), lash, 1.5))
        return [{"slot": "gaze", "name": "ahead", "shape": shape()}, {"slot": "gaze", "name": "you", "shape": look}, {"slot": "lids", "name": "up", "shape": shape()}, {"slot": "lids", "name": "down", "shape": lid}]

    at = next(k for k, s in enumerate(rig["slots"]) if s["id"] == "head") + 1
    rig["slots"][at:at] = [{"id": "gaze", "bone": "head", "attachment": "ahead"}, {"id": "lids", "bone": "head", "attachment": "up"}]
    for skin in rig["skins"]:
        skin["parts"] += pair("#fbf1ea", "#74412f", "#1d0d0c", "#f2a27a", "#24100f", "#ffffff") if skin["id"] == "default" else pair("#f5ebdd", "#a09a93", "#5f5a55", "#f4e8d8", "#6f6963", "#fbf6ee")
    path.write_text(json.dumps(pack))


# ---------------------------------------------------------------- Mary's walk out of the sketch
def poses():
    """What the engine says about her: every tick of her walk from the origin, and two of its standing poses."""
    walk = {"type": "move", "start": 0, "to": 2000, "speed": 1.5, "energy": 1.45}
    actor = lambda id, **k: {"id": id, "rig": "mary", "layer": "l", "settle": False, "keys": [{"t": 0, "x": 0, "y": 0, **k}]}
    probe = {"bm": 1, "use": [{"from": f"mary/{MARY.name}", "rigs": ["mary"]}], "canvas": {"width": 800, "height": 800, "fps": 24}, "duration": 60, "layers": [{"id": "l"}],
             "actors": [{**actor("walk"), "actions": [walk]}, actor("contrapposto", pose="@contrapposto"), actor("stand", pose="@stand")]}
    path = OUT / "probe.json"
    path.write_text(json.dumps(probe))

    def at(t):
        found = json.loads(subprocess.run([BM, "pose", str(path), "--frame", str(t)], check=True, capture_output=True, text=True).stdout)
        return {a["id"]: {b["id"]: b for b in a["bones"]} for a in found["actors"]}

    ticks = [at(t) for t in range(34)]
    return walk, [t["walk"] for t in ticks], ticks[0]["contrapposto"], ticks[0]["stand"]


BODY = ("spine", "chest", "neck", "head", "upper_arm_l", "forearm_l", "hand_l", "upper_arm_r", "forearm_r", "hand_r")
turned = lambda a: (a + 180) % 360 - 180
place = lambda pose, bone: (pose[bone]["start"]["x"], pose[bone]["start"]["y"])


class Figure:
    """Writes keys for her in the units of her rig, from the place `x0` on the canvas."""

    def __init__(self, x0, floor, big, start):
        self.x0, self.floor, self.big = x0, floor, big
        parents = {b["id"]: b.get("parent") for b in json.loads(MARY.read_text())["rigs"][0]["bones"]}
        self.local = lambda pose: {b: turned(pose[b]["angle"] - pose[parents[b]]["angle"]) for b in BODY}
        self.angles, self.keys = self.local(start), []

    def foot(self, x, y, r):
        return {"x": round(self.x0 + x * self.big, 2), "y": round(self.floor + y * self.big, 2), "rotation": round(r, 2), "mix": 1}

    def key(self, t, hip, angles, feet, ease="auto", **more):
        self.angles = {b: self.angles[b] + turned(angles[b] - self.angles[b]) for b in BODY}  # the short way round
        self.keys.append({"t": t, "ease": ease, "x": round(self.x0 + hip[0] * self.big, 2), "bones": {"hip": {"y": round(hip[1], 2)}, **{b: {"angle": round(a, 2)} for b, a in self.angles.items()}}, "ik": {f: self.foot(*p) for f, p in feet.items()}, **more})

    def stop(self, t, stand, front, back, lead, rear, flat, up, you):
        """The other foot passes and comes down a little ahead, without weight. She stands and breathes; at the tick `up` she looks up at the horse, and at `you` at the visitor."""
        still, moving = self.local(stand), dict(self.angles)
        ends = sorted(place(stand, f)[0] for f in (lead, rear))
        there = front + ends[1] - ends[0]
        hx, hy = place(stand, "hip")
        hx += front - ends[0]
        with_ = lambda **by: {b: still[b] + by.get(b, 0) for b in BODY}
        between = lambda share, **by: {b: moving[b] + turned(still[b] - moving[b]) * share + by.get(b, 0) for b in BODY}
        lands = {lead: (front, -49.6, flat[lead])}
        way = lambda share, y, r: {**lands, rear: (back + (there - back) * share, y, flat[rear] + r)}
        self.key(t + 3, (hx - 40, hy + 3), between(.12, spine=1), way(.24, -90, 40))
        self.key(t + 7, (hx - 11, hy - 1), between(.42, spine=1), way(.7, -86, 8))
        self.key(t + 11, (hx + 3, hy + 5), between(.78, spine=.6), way(1, -50.5, -7))
        self.key(t + 16, (hx + 1, hy + 3), between(1.03), way(1, -49.6, 0))
        self.key(t + 22, (hx, hy + 2), with_(), way(1, -49.6, 0))
        both = way(1, -49.6, 0)
        skyward = dict(spine=-2.5, chest=-3.5, neck=-7, head=-13)
        breath = lambda k: math.sin((k - REST) / ROUND * math.tau * 2)
        self.key(up, (hx, hy + 2), with_(), both)
        self.key(up + 9, (hx - 2, hy + 4), with_(**{b: a * 1.08 for b, a in skyward.items()}), both)
        self.key(you - 3, (hx - 2, hy + 4), with_(**skyward), both)
        self.key(you + 7, (hx + 1, hy + 1), with_(spine=.4, neck=1, head=4), both)
        for k in range(max(REST, you + 12), D + 1, 6):
            b = breath(k)
            self.key(k, (hx + .6 * b, hy + 1.6 * b), with_(spine=-.5 * b, chest=-.7 * b, neck=.4 * b + .6, head=2.6 + .6 * breath(k - 6), upper_arm_l=1.1 * breath(k - 5), upper_arm_r=-1.3 * breath(k - 7)), both)
        # Eyes: a blink when they turn, and one in every round
        blink = lambda k: [{"t": k, "slots": {"lids": {"attachment": "down"}}}, {"t": k + 3, "slots": {"lids": {"attachment": "up"}}}]
        self.keys += [*blink(you), {"t": you + 1, "slots": {"gaze": {"attachment": "you"}}}, *blink(REST + 38 + (you - 100))]
        return self.keys


def out_of_the_sketch(x0, floor, big, start):
    """Her walk: the engine's, until two ticks before the second landing, where keys take over from its pose. Then she stops. Returns keys and actions."""
    walk, steps, easy, _ = poses()
    apart = [place(p, "foot_l")[0] - place(p, "foot_r")[0] for p in steps]
    land = [t for t in range(6, 33) if abs(apart[t]) > abs(apart[t - 1]) and abs(apart[t]) >= abs(apart[t + 1])][1]
    take = land - 2
    lead, rear = ("foot_l", "foot_r") if apart[land] > 0 else ("foot_r", "foot_l")
    flat = {f: steps[0][f]["angle"] for f in (lead, rear)}  # her feet flat on the ground
    now, T = steps[take], start + take
    figure = Figure(x0, floor, big, now)
    x, y = place(now, "hip")
    back = place(now, rear)[0]
    front = back + 205  # where the long step lands
    heel = lambda r: (back + (r - 33) * .72, -49.6 - (r - 33) * .56, r)
    figure.key(T, (x, y), figure.local(now), {lead: (*place(now, lead), now[lead]["angle"]), rear: (*place(now, rear), now[rear]["angle"])})
    figure.key(T + 3, (x + (front - x) * .4, y + 14), figure.local(steps[land + 1]), {lead: (front - 8, -53, flat[lead] - 14), rear: heel(56)})
    figure.key(T + 6, (x + (front - x) * .66, y + 13), figure.local(steps[land + 2]), {lead: (front, -49.6, flat[lead]), rear: heel(66)})
    keys = figure.stop(T + 6, easy, front, heel(66)[0], lead, rear, flat, T + 32, 100)
    # Keys of a place replace the way of the action, so they repeat it up to the last step
    way = [{"t": start + t, "x": round(x0 + place(p, "hip")[0] * big, 2)} for t, p in enumerate(steps[:take])]
    return way + keys, [{**walk, "start": start, "to": round(x0 + 2000 * big)}]


def left_behind(x0, floor, big, start):
    """The drawing notices that she is gone, brings its other foot up too, and does as she does, a beat later."""
    _, steps, _, plain = poses()
    first = steps[1]
    lead, rear = sorted(("foot_l", "foot_r"), key=lambda f: -place(first, f)[0])
    flat = {f: steps[0][f]["angle"] for f in (lead, rear)}
    figure = Figure(x0, floor, big, first)
    (front, _), (back, low) = place(first, lead), place(first, rear)
    for t, ease in ((0, "hold"), (start, "auto")):
        figure.key(t, place(first, "hip"), figure.local(first), {lead: (front, -49.6, flat[lead]), rear: (back, low, first[rear]["angle"])}, ease)
    figure.key(start + 4, (place(first, "hip")[0] + 16, place(first, "hip")[1] + 2), figure.local(first), {lead: (front, -49.6, flat[lead]), rear: (back + 14, -61, flat[rear] + 24)})
    return figure.stop(start + 4, plain, front, back + 14, lead, rear, flat, start + 32, 109)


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

    layer("sheet"); layer("far"); layer("town"); layer("pour"); layer("ink"); layer("front"); layer("near")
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
    for id, x, y, a, b, s in ((("ball", 905, 128, 0, 90, .82), ("cube", 1062, 96, 20, 110, .8), ("tetra", 1214, 74, 0, 180, .86), ("ico", 1496, 436, 0, 180, 1)) if not tall else (("ball", 108, 792, 0, 90, .66), ("cube", 238, 742, 20, 110, .66), ("tetra", 372, 722, 0, 180, .72), ("ico", 706, 1030, 0, 180, .7))):
        spin = (b - a) / ROUND
        actors.append({"id": id, "rig": id, "layer": "far", "keys": [{"t": 0, "x": x, "y": y, "scale": s, "turn": "exact", "bones": {"tilt": {"pitch": 16}, "o": {"yaw": a - spin * REST}}}, {"t": D, "bones": {"o": {"yaw": a + spin * (D - REST)}}}]})
        effects.append({"id": f"sh_{id}", "start": 0, "duration": D, "target": {"actor": id}, "layer": "far", "kind": {"type": "filter", "filter": {"type": "shadow", "color": SHADE, "radius": 5, "offset_x": 12, "offset_y": 16, "opacity": .3}}})

    # The bottle, and what runs out of it
    bx, by, bs = at((1452, 128, .74), (672, 772, .54))
    put("bottle", bx, by, bs, (.5, .5), lay="front", shadow=(18, 20, 20, .4))
    hx, hy, hs = at((1112, 284, .3), (402, 884, .23))
    q = bs / .74
    n, m = (bx - 62 * q, by + 18 * q), (hx + 175 * hs, hy + 12 * hs)  # from the neck of the bottle into the chest of the horse
    low = m[1] + 34 * q
    bend = f"M{n[0]:.0f} {n[1]:.0f}C{n[0] - 52 * q:.0f} {n[1] + 4 * q:.0f} {n[0] - 66 * q:.0f} {n[1] + 48 * q:.0f} {n[0] - 58 * q:.0f} {(n[1] + low) / 2:.0f}S{m[0] + 96 * q:.0f} {low + 6 * q:.0f} {m[0]:.0f} {m[1]:.0f}"
    # One path, narrower strokes reaching farther: a stream that thins out. Light runs down it for as long as it pours
    n_ = 16
    thin = [("#cf3122", 26 - 15 * (i / (n_ - 1)) ** .8, .3 + .7 * i / (n_ - 1)) for i in range(n_)]
    glint = {**stroke(bend, "#f4937a", 4 * q), "dash": [34 * q, 30 * q, 9 * q, 47 * q]}
    rigs.append({"id": "stream", "bones": [{"id": "o"}], "slots": [*({"id": f"r{i}", "bone": "o", "shape": shape(stroke(bend, c, round(w * q, 2)))} for i, (c, w, _) in enumerate(thin)), {"id": "glint", "bone": "o", "shape": {**shape(glint), "x": -5 * q, "y": -2 * q}}]})
    run = lambda t: {**{f"r{i}": {"trim": {"to": t * e}} for i, (_, _, e) in enumerate(thin)}, "glint": {"trim": {"to": t * .5}}}
    actors.append({"id": "stream", "rig": "stream", "layer": "pour", "keys": [{"t": 0, "x": 0, "y": 0, "slots": {**run(0), "glint": {"trim": {"to": 0}, "dash_offset": 0}}}, {"t": 10, "ease": "in", "slots": run(0)}, {"t": 34, "slots": run(1)}, {"t": D, "slots": {"glint": {"dash_offset": -round(120 * q * 11, 1)}}}]})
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
    tx, ty, ts = at((212, 912, .72), (160, 1476, .52))
    tip = (tx - 96 * ts / .72, ty + 26 * ts / .72)
    rings = [stroke(f"M{tip[0] + a * ts:.0f} {tip[1]:.0f}a{a * ts:.0f} {b * ts:.0f} 0 1 1 {-2 * a * ts:.0f} 0a{a * ts:.0f} {b * ts:.0f} 0 1 1 {2 * a * ts:.0f} 0", LEAD + "b0", 1.8) for a, b in (at((34, 9), (30, 8)), at((58, 15), (50, 13)), at((86, 21), (72, 18)), at((112, 27), (92, 22)))]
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
    f, big, x0 = at((912, .705, 672), (1396, .56, 324))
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
    keys, actions = out_of_the_sketch(x0, f, big, 26)
    first = {"t": 0, "x": x0, "y": f, "scale": big, "ease": "hold"}
    actors.append({"id": "pencil_mary", "rig": "mary", "skins": ["sketch"], "layer": "front", "settle": False, "keys": [{**k, **({"y": f, "scale": big} if k["t"] == 0 else {})} for k in sorted(left_behind(x0, f, big, 52), key=lambda k: k["t"])]})
    climb = [(5, ("leg_r", "leg_l")), (10, ("arm_r", "arm_l", "body")), (14, ("ends", "ring")), (16, ("head", "tail"))]
    colour = [{"t": t + n, "slots": {s: {"opacity": o} for s in slots}} for t, slots in climb for n, o in ((0, 0), (7, 1))]
    first = {**first, "slots": {s: {"opacity": 0} for _, slots in climb for s in slots}}
    actors.append({"id": "mary", "rig": "mary", "layer": "near", "settle": False, "keys": sorted([first, *colour, *keys], key=lambda k: k["t"]), "actions": actions})
    effects.append({"id": "sh_mary", "start": 0, "duration": D, "target": {"actor": "mary"}, "layer": "near", "kind": {"type": "filter", "filter": {"type": "shadow", "color": SHADE, "radius": 16, "offset_x": 20, "offset_y": 9, "opacity": .3}}})
    return {"bm": 1, "use": [{"from": f"mary/{MARY.name}", "rigs": ["mary"]}], "canvas": {"width": W, "height": H, "fps": 24}, "beats": {"rest": REST}, "duration": D, "layers": layers, "assets": assets, "rigs": rigs, "actors": actors, "effects": effects, "wind": {"x": -.9, "y": -.05, "gust": .5}}


eyes()
for name, tall in (("wide", False), ("tall", True)):
    film = scene(tall)
    (OUT / f"hero-{name}.json").write_text(json.dumps(film, indent=1) + "\n")
    bare = {k: film[k] for k in ("bm", "canvas")} | {"duration": 2, "layers": film["layers"][:1], "assets": film["assets"][:1], "rigs": [r for r in film["rigs"] if r["id"] == "sheet"], "actors": film["actors"][:1]}
    # The second frame shows the sheet up to its torn lower end
    H = film["canvas"]["height"]
    bare["actors"] = [{**bare["actors"][0], "keys": [{"t": 0, "x": 0, "y": 0, "ease": "hold"}, {"t": 1, "y": -H * (LONGER - 1)}]}]
    (OUT / f"paper-{name}.json").write_text(json.dumps(bare, indent=1) + "\n")
