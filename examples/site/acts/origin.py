"""Act 4. How it began: a to-do list with one line on it. The line is ticked, and the list gets out of hand."""

import math
import random

from common import FLAT, INK, LEAD, PAPER, RED, ROOT, Stage, shape, smooth, solid, stroke

TICK, MORE, PAGES, COUNT, SWEEP, END = 14, 32, 76, 84, 150, 180
ITEMS = ("A bone", "All the bones", "Hair with opinions", "Ink", "Paper that folds", "A walk", "71 more actions", "A horse", "Voices", "A critic")


def source():
    """Real lines of the engine."""
    rows = [r for r in (ROOT / "engine/pose.blood").read_text().split("\n")]
    start = next(i for i, r in enumerate(rows) if r.startswith("pub fn arc("))
    return [r.replace("\t", "    ") for r in rows[start:start + 60]]


def lines():
    return sum(len(f.read_text().splitlines()) for d in ("engine", "cli") for f in (ROOT / d).glob("*.blood"))


def corner(s):
    return s.at((820, 170), (110, 420))


def pad(s, id, layer, x, y, scale=1.0, turn=-3, items=("Try Blood", *ITEMS)):
    """A sheet of a note pad with boxes to tick. Its origin is its upper left corner."""
    s.font()
    w, step, size = s.at(620, 560), s.at(74, 78), s.at(40, 44)
    h = 214 + step * len(items)
    parts = [{"d": f"M0 0H{w}V{h}H0Z", "fill": solid("#fffaf0")}, {"d": f"M0 0H{w}V26H0Z", "fill": solid(FLAT)}, *(stroke(f"M34 {184 + step * i}H{w - 34}", "#d8c9b8", 1.5) for i in range(len(items)))]
    slots = [{"id": "sheet", "bone": "o", "shape": shape(*parts)}, {"id": "title", "bone": "o", "shape": {"type": "text", "asset": "display", "text": "To do", "size": size * 1.35, "align": "left", "x": 36, "y": 104, "fill": solid(INK)}}]
    for i, item in enumerate(items):
        y0 = 172 + step * i
        slots += [{"id": f"box{i}", "bone": "o", "shape": shape(stroke(f"M40 {y0 - 32}l31 -2l2 33l-34 1Z", INK, 3))},
                  {"id": f"item{i}", "bone": "o", "shape": {"type": "text", "asset": "display", "text": item, "size": size, "align": "left", "x": 96, "y": y0, "fill": solid(INK)}},
                  {"id": f"tick{i}", "bone": "o", "shape": shape(stroke(f"M44 {y0 - 20}q8 8 12 20q14 -34 38 -52", FLAT, 7))}]
    s.rigs.append({"id": id, "bones": [{"id": "o"}], "slots": slots})
    hidden = {f"{k}{i}": {"opacity": 0} for i in range(1, len(items)) for k in ("box", "item")} | {f"tick{i}": {"trim": {"to": 0}} for i in range(len(items))}
    actor = s.actor(id, layer, [{"t": 0, "x": x, "y": y, "scale": scale, "rotation": turn, "slots": hidden}])
    s.shadow(id, layer, 16 * scale, 14 * scale, 18 * scale, .3)
    return actor


def build(tall):
    s = Stage("origin", tall, END + 1)
    at = s.at
    s.layer("pages"), s.layer("pad"), s.layer("front"), s.layer("last")
    x, y = corner(s)
    first = pad(s, "pad", "pad", x, y)
    keys = first["keys"]
    keys += [{"t": TICK, "ease": "out", "slots": {"tick0": {"trim": {"to": 0}}}}, {"t": TICK + 8, "slots": {"tick0": {"trim": {"to": 1}}}}]
    s.quote("tick", keys[-1])
    # The list goes on by itself, faster and faster, and pushes itself up
    t = MORE
    for i in range(1, len(ITEMS) + 1):
        a = round(t)
        keys += [{"t": a - 1, "ease": "hold", "slots": {f"box{i}": {"opacity": 0}, f"item{i}": {"opacity": 0}}}, {"t": a, "slots": {f"box{i}": {"opacity": 1}, f"item{i}": {"opacity": 1}}},
                 {"t": a + 3, "ease": "out", "slots": {f"tick{i}": {"trim": {"to": 0}}}}, {"t": a + 7, "slots": {f"tick{i}": {"trim": {"to": 1}}}}]
        t += max(2.4, 6.4 - i * .6)
    up = at(300, 60)
    keys += [{"t": MORE + 6, "y": y, "ease": "inout"}, {"t": PAGES, "y": y - up, "ease": "in"}]
    merged = {}
    for k in keys:
        old = merged.setdefault(k["t"], {"t": k["t"]})
        slots = {**old.get("slots", {}), **k.get("slots", {})}
        old.update(k)
        if slots:
            old["slots"] = slots
    first["keys"] = sorted(merged.values(), key=lambda k: k["t"])

    # Pages of the engine, real ones, drop on each other until nothing else is to be seen
    s.asset("sans", "lib:sans", "font")
    s.assets[-1]["path"] = "lib:sans"
    code, chance = source(), random.Random(11)
    w, h = at((560, 700), (440, 560))
    for i in range(3):
        rows = code[i * 18:i * 18 + 18]
        s.rig(f"page{i}", [{"id": "sheet", "bone": "o", "shape": shape({"d": f"M{-w / 2} {-h / 2}H{w / 2}V{h / 2}H{-w / 2}Z", "fill": solid("#fffaf0")}, stroke(f"M{-w / 2 + 44} {-h / 2}V{h / 2}", "#eab9ab", 2))},
                          *({"id": f"r{k}", "bone": "o", "shape": {"type": "text", "asset": "sans", "text": row.strip() or " ", "size": at(17, 14), "align": "left", "x": -w / 2 + 58 + at(17, 14) * .5 * (len(row) - len(row.lstrip())), "y": -h / 2 + 46 + k * at(35, 28), "fill": solid(RED if "fn " in row else INK)}} for k, row in enumerate(r[:at(62, 58)] for r in rows))])
    spots = at([(420, 330), (1180, 640), (760, 780), (300, 760), (1320, 260), (860, 260), (560, 560), (1060, 420), (200, 420), (1420, 780), (700, 420), (980, 700)], [(200, 420), (560, 900), (300, 1140), (600, 460), (220, 780), (500, 1220), (420, 640), (160, 1080), (620, 720), (360, 300), (480, 1000), (300, 760)])
    for i, (a, b) in enumerate(spots):
        t0 = PAGES + round(i * 3.6)
        angle = chance.uniform(-17, 17)
        s.actor(f"sheet{i}", "front", [{"t": 0, "x": a + chance.uniform(-200, 200), "y": -h, "rotation": angle * 3, "scale": 1.35, "ease": "hold"}, {"t": t0, "x": a + chance.uniform(-200, 200), "y": -h, "ease": "out", "rotation": angle * 3, "scale": 1.35}, {"t": t0 + 9, "x": a, "y": b, "rotation": round(angle, 1), "scale": 1}], rig=f"page{i % 3}")
        s.shadow(f"sheet{i}", "front", 14, 12, 16, .3)
    # How far it went
    total = lines()
    cx, cy = at((800, 560), (390, 740))
    count = {"type": "text", "asset": "display", "size": at(210, 128), "align": "center", "fill": solid(RED), "count": {"from": 1, "to": total, "group": ",", "start": COUNT, "duration": SWEEP - COUNT - 16, "ease": "in"}}
    s.rig("label", [{"id": "s", "bone": "o", "shape": shape({"d": f"M{-at(560, 350)} {-at(210, 150)}L{at(566, 346)} {-at(222, 158)}L{at(556, 352)} {at(128, 92)}L{-at(566, 344)} {at(118, 84)}Z", "fill": solid(PAPER)})},
                    {"id": "n", "bone": "o", "shape": count}, {"id": "w", "bone": "o", "shape": {"type": "text", "asset": "display", "text": "lines of Blood", "size": at(64, 44), "align": "center", "y": at(82, 58), "fill": solid(INK)}}])
    s.actor("label", "front", [{"t": 0, "x": cx, "y": cy, "scale": 0, "rotation": -4, "ease": "hold"}, {"t": COUNT, "scale": 0, "ease": "back"}, {"t": COUNT + 12, "scale": 1}])
    s.shadow("label", "front", 18, 16, 22, .34)
    s.quote("count", count["count"])
    # The last page has no code on it: one picture
    s.use.append({"from": "mary/mary.json", "rigs": ["mary"]})
    figure(s, "last", SWEEP, END - 2)
    s.beats = {"try": (2, MORE - 2), "most": (MORE, PAGES + 2), "hand": (COUNT + 6, SWEEP + 6)}
    s.best = SWEEP - 4
    return s


def stand(s):
    """Where Mary stands when she is only a picture: x, floor, size."""
    return s.at((800, 900, 1.12), (390, 1230, 1.5))


def figure(s, layer, start, end):
    """A page that comes near until it is the whole sheet, with Mary on it, as she was painted."""
    x, f, big = stand(s)
    w, h = s.W, s.H
    s.rig("clean", [{"id": "s", "bone": "o", "shape": shape({"d": f"M{-w * .53} {-h * .53}H{w * .53}V{h * .53}H{-w * .53}Z", "fill": solid(PAPER)})}])
    path = [(start, .42, 14, w / 2 + s.at(500, 160), h * 1.7), (start + (end - start) * .45, .5, -5, w / 2, h * .52), (end, 1, 0, w / 2, h / 2)]
    s.actor("clean", layer, [{"t": 0, "x": path[0][3], "y": path[0][4], "scale": .42, "rotation": 14}, *({"t": round(t), "x": a, "y": b, "scale": z, "rotation": r, "ease": "inout"} for t, z, r, a, b in path)])
    s.shadow("clean", layer, 20, 18, 26, .36)
    # She lies on the page: the same turn and size, counted from its middle
    keys = []
    for t in range(start, end + 1, 2):
        u = (t - start) / (end - start)
        k = u / .45 if u < .45 else (u - .45) / .55
        p, q = (path[0], path[1]) if u < .45 else (path[1], path[2])
        e = smooth_inout(k)
        z, r, a, b = (p[i] + (q[i] - p[i]) * e for i in (1, 2, 3, 4))
        dx, dy, c, n = (x - w / 2) * z, (f - h / 2) * z, math.cos(math.radians(r)), math.sin(math.radians(r))
        keys.append({"t": t, "x": round(a + dx * c - dy * n, 1), "y": round(b + dx * n + dy * c, 1), "scale": round(big * z, 4), "rotation": round(r, 2)})
    s.actor("picture", layer, [{**keys[0], "t": 0}, *keys], rig="mary", settle=False)


def smooth_inout(x):
    """The engine's `inout`: a cosine."""
    return .5 - .5 * math.cos(math.pi * min(max(x, 0), 1))
