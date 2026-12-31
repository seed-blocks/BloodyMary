"""Mary on the page: the copy of her pack that the acts use, and how she walks out of her drawing."""

import functools
import json
import math
import shutil

from common import INK, MARY, OUT, run, shape, smooth, solid, stroke

PACK = OUT / "mary"  # a pack must lie below its scene


def pack():
    shutil.rmtree(PACK, ignore_errors=True)
    OUT.mkdir(parents=True, exist_ok=True)
    shutil.copytree(MARY.parent, PACK)
    eyes()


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


@functools.cache
def poses():
    """What the engine says about her: every tick of her walk from the origin, and two of its standing poses."""
    walk = {"type": "move", "start": 0, "to": 2000, "speed": 1.5, "energy": 1.45}
    actor = lambda id, **k: {"id": id, "rig": "mary", "layer": "l", "settle": False, "keys": [{"t": 0, "x": 0, "y": 0, **k}]}
    probe = {"bm": 1, "use": [{"from": f"mary/{MARY.name}", "rigs": ["mary"]}], "canvas": {"width": 800, "height": 800, "fps": 24}, "duration": 60, "layers": [{"id": "l"}],
             "actors": [{**actor("walk"), "actions": [walk]}, actor("contrapposto", pose="@contrapposto"), actor("stand", pose="@stand")]}
    path = OUT / "probe.json"
    path.write_text(json.dumps(probe))

    def at(t):
        found = json.loads(run("pose", path, "--frame", t))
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

    def stop(self, t, stand, front, back, lead, rear, flat, moods, end):
        """The other foot passes and comes down a little ahead, without weight. Then she stands and breathes until `end`.
        `moods` says where she looks from a tick on: `level`, at the `sky`, or at `you`."""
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
        sway = {"level": {}, "sky": dict(spine=-2.5, chest=-3.5, neck=-7, head=-13), "you": dict(spine=.4, neck=1, head=4), "brace": dict(spine=-6, chest=-7, neck=2, head=9, upper_arm_l=-24, upper_arm_r=-46, forearm_r=-50)}
        begin = t + 26
        for k in range(begin, end + 1, 4):
            lean, was = {b: 0 for b in BODY}, "level"
            for at, mood in moods:  # from one mood to the next in ten ticks
                share = smooth((k - at) / 10)
                for b in BODY:
                    lean[b] += (sway[mood].get(b, 0) - sway[was].get(b, 0)) * share
                was = mood
            b, late = (math.sin((k - begin - d) / 42 * math.tau) for d in (0, 5))
            wave = dict(spine=-.5 * b, chest=-.7 * b, neck=.4 * b, head=.6 * late, upper_arm_l=1.1 * late, upper_arm_r=-1.3 * late)
            self.key(k, (hx + .6 * b, hy + 2 + 1.6 * b), {q: still[q] + lean[q] + wave.get(q, 0) for q in BODY}, both)
        blink = lambda k: [{"t": k, "slots": {"lids": {"attachment": "down"}}}, {"t": k + 4, "slots": {"lids": {"attachment": "up"}}}]
        for at, mood in moods:
            self.keys += [*blink(at + 1), {"t": at + 2, "slots": {"gaze": {"attachment": "you" if mood == "you" else "ahead"}}}]
        return self.keys


def out_of_the_sketch(x0, floor, big, start, moods, end):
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
    keys = figure.stop(T + 6, easy, front, heel(66)[0], lead, rear, flat, moods, end)
    # Keys of a place replace the way of the action, so they repeat it up to the last step
    way = [{"t": start + t, "x": round(x0 + place(p, "hip")[0] * big, 2)} for t, p in enumerate(steps[:take])]
    return way + keys, [{**walk, "start": start, "to": round(x0 + 2000 * big)}]


def left_behind(x0, floor, big, start, moods, end):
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
    return figure.stop(start + 4, plain, front, back + 14, lead, rear, flat, moods, end)
