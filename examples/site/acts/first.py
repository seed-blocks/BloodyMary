"""Act 1. Everything stands on the sheet as a pencil drawing, and one after the other comes to life in its own medium:
Mary in paint, the horse in ink, the town in cut paper, solids that turn, a shape that becomes a bird, and type. A last drop leads out."""

import math
import random

from common import DEMO, INK, LEAD, OUT, RED, YELLOW, Stage, shape, smooth, solid, solids, stroke
from ink import gallop  # the ink stallion of the film "A little more"
from mary import left_behind, out_of_the_sketch
from picture import draft, outline

FLOOD, WALK, POUR, TEAR, TOWN, TURN, BIRD, SAY, YOU, FALL, END = 14, 42, 100, 142, 170, 224, 240, 276, 296, 316, 350
IDLE = 72
FLAT = "#d63a28"  # the ink while it is one drop
PHASE = 8  # the tick of the stride in which the horse leaves the ink


def town(s, up=lambda t: None, pieces=True):
    ox, oy, k = s.at((1200, 748, .92), (512, 1104, .56))
    P = lambda x, y: (ox + x * k, oy + y * k)
    s.put("town_back", *P(20, 0), .86 * k, up=up(12), layer="far")
    for id, x, y, z, t, f in (("tree_4", -205, -6, .55, 36, 0), ("tree_1", -86, -92, .62, 32, 0), ("house_3", 214, -88, .74, 28, 0), ("house_2", 92, -62, .74, 24, 0), ("tree_3", 196, -40, .6, 40, 0), ("tree_6", 246, -34, .58, 44, 0), ("house_1", -62, -8, .62, 30, 0), ("house_0", 142, -8, .66, 34, 1), ("tree_2", 60, 2, .62, 46, 0), ("tree_5", -160, 12, .7, 48, 0)):
        s.put(id, *P(x, y), z * k, up=up(t), flip=bool(f), shadow=(12 * k, 8 * k, 10, .32))
    s.put("ridge_0", *P(s.at(-10, -30), 92), s.at(.6, .42), up=up(6), shadow=(0, -7, 12, .3))
    s.put("ridge_1", *P(s.at(60, -20), 178), s.at(.56, .4), up=up(0), shadow=(0, -7, 12, .3))
    s.put("tree_0", *P(20, 96), .72 * k, up=up(52), shadow=(12, 8, 10, .34))
    return P(222, -318)  # the tip of the tower


def horse(s, keys, **k):
    for part in ("chest", "fore", "hoof", "rear", "heel", "plume"):
        s.asset(part, DEMO / f"art/{part}.png")
    s.rigs.append(gallop())
    s.actor("horse", "ink", keys, rig="ink", play=[{"clip": "stride", "start": 0}], **k)


def places(s):
    return s.at((1100, 292, .3), (396, 812, .2))


def drafts(tall):
    """The pencil drawings under it all, taken from the finished art: the horse in the stride in which it is born, and the town."""
    s = Stage("draft", tall, PHASE + 1)
    s.layer("ink"), s.layer("far"), s.layer("town")
    hx, hy, hs = places(s)
    horse(s, [{"t": 0, "x": hx, "y": hy, "scale": hs, "rotation": -4}])
    silhouette = outline(s.save("_horse"), PHASE)
    draft(OUT / f"draft_horse-{'tall' if tall else 'wide'}.json", f"draft_horse-{'tall' if tall else 'wide'}", PHASE)
    s.actors, s.rigs, s.assets = [], [], []
    town(s)
    s.effects = []
    draft(s.save("_town"), f"draft_town-{'tall' if tall else 'wide'}")
    return silhouette


def build(tall, silhouette, idle=False):
    """`idle` is what lives while nobody scrolls: her breath, a blink, the pencil of the tomato, and a bead of ink that will not fall."""
    s = Stage("first", tall, IDLE if idle else END + 1)
    D, at = s.duration, s.at
    if idle:
        s.step = 4
    kind = "tall" if tall else "wide"
    later = lambda *ks: [] if idle else [k for k in ks]
    for id in ("draft", "far", "town", "ink", "front"):
        s.layer(id)
    s.layer("flood", visible=True)
    s.layer("near", matte={"by": "flood"})
    s.layer("top")

    # The pencil drawings, which go when the thing itself comes
    for id, gone in (("horse", TEAR + 4), ("town", TOWN + 30)):
        s.asset(f"draft_{id}", OUT / f"draft_{id}-{kind}.png")
        s.rig(f"draft_{id}", [{"id": "s", "bone": "o", "shape": {"type": "sprite", "asset": f"draft_{id}", "pivot_x": 0, "pivot_y": 0}}])
        s.actor(f"draft_{id}", "draft", [{"t": 0, "x": 0, "y": 0, "opacity": .62}, *later({"t": gone - 16, "opacity": .62}, {"t": gone + 14, "opacity": 0})])

    # The tomato draws circles, because somebody has to
    tx, ty, ts = at((212, 912, .72), (150, 1330, .46))
    tip = (tx - 96 * ts / .72, ty + 26 * ts / .72)
    rings = [stroke(f"M{tip[0] + a * ts:.0f} {tip[1]:.0f}a{a * ts:.0f} {b * ts:.0f} 0 1 1 {-2 * a * ts:.0f} 0a{a * ts:.0f} {b * ts:.0f} 0 1 1 {2 * a * ts:.0f} 0", LEAD + "b0", 1.8) for a, b in (at((34, 9), (30, 8)), at((58, 15), (50, 13)), at((86, 21), (72, 18)))]
    s.rig("rings", [{"id": f"r{i}", "bone": "o", "shape": shape(p)} for i, p in enumerate(rings)])
    s.actor("rings", "front", [{"t": 0, "x": 0, "y": 0}])
    s.put("tomato", tx, ty, ts, layer="front", shadow=(12, 9, 12, .34))
    face = lambda a: {"type": "sprite", "asset": s.asset(a), "pivot_x": .5, "pivot_y": 1, "scale_x": ts, "scale_y": ts}
    s.rigs[-1]["slots"].append({"id": "eyes", "bone": "o", "attachment": "open"})
    s.rigs[-1]["skins"] = [{"id": "default", "parts": [{"slot": "eyes", "name": "open", "shape": shape()}, {"slot": "eyes", "name": "shut", "shape": face("eyes_shut")}, {"slot": "eyes", "name": "right", "shape": face("eyes_right")}]}]
    look = lambda t, n: {"t": t, "slots": {"eyes": {"attachment": n}}}
    s.actors[-1]["keys"] += [look(44, "shut"), look(50, "open")] if idle else [look(8, "right"), look(WALK + 40, "shut"), look(WALK + 44, "right"), look(TOWN + 2, "shut"), look(TOWN + 6, "open"), look(BIRD + 10, "right"), look(SAY - 4, "shut"), look(SAY, "open")]
    around = [{"t": 6 * i, "x": tip[0] + 3.4 * math.cos(i * math.pi / 2), "y": tip[1] + 1.4 * math.sin(i * math.pi / 2), "ease": "inout"} for i in range((D if idle else 18) // 6 + 1)]
    s.put("pencil", *tip, ts * .86, (.03, 1), layer="front", shadow=(9, 6, 9, .3), keys=around)

    # The line that he draws, from his circles to under her feet and on
    f, big, x0 = at((912, .705, 672), (1262, .5, 330))
    left, right = at((330, 1330), (210, 712))
    chance = random.Random(7)
    scrawl = []
    for _ in range(30):
        long = chance.uniform(.16, .5) * (right - left)
        a, y = min(max(chance.gauss(.45, .24), 0), 1) * (right - left - long) + left, f + 6 + chance.gauss(0, 6)
        scrawl.append(stroke(f"M{a:.0f} {y + chance.uniform(0, 7):.1f}C{a + long * .3:.0f} {y - 5:.1f} {a + long * .65:.0f} {y - 3:.1f} {a + long:.0f} {y + chance.uniform(-2, 6):.1f}", LEAD + chance.choice(("40", "55", "70")), round(chance.uniform(1, 2.2), 1)))
    s.rig("scrawl", [{"id": "s", "bone": "o", "shape": shape(*scrawl)}])
    s.actor("scrawl", "draft", [{"t": 0, "x": 0, "y": 0, "slots": {"s": {"trim": {"to": .34}}}}, *later({"t": 2, "slots": {"s": {"trim": {"to": .34}}}}, {"t": 22, "slots": {"s": {"trim": {"to": 1}}}})])

    # Mary. Paint floods her drawing from the shoes up, and she walks out of it
    s.use.append({"from": "mary/mary.json", "rigs": ["mary"]})
    first = {"x": x0, "y": f, "scale": big}
    still = left_behind(x0, f, big, 66, [(130, "sky"), (YOU + 8, "you")], END)
    if idle:
        hold = still[0]
        breath = lambda t: math.sin(t / IDLE * math.tau)
        keys = [{**hold, "t": t, "ease": "auto", "bones": {**hold["bones"], "hip": {"y": hold["bones"]["hip"]["y"] + 1.6 * breath(t)}, **{b: {"angle": round(hold["bones"][b]["angle"] + a * breath(t - d), 2)} for b, a, d in (("spine", -.5, 0), ("chest", -.8, 0), ("head", .8, 5), ("upper_arm_l", 1.4, 6), ("upper_arm_r", -1.4, 6))}}} for t in range(0, IDLE + 1, 6)]
        keys = sorted([*keys, *({"t": t, "slots": {"lids": {"attachment": a}}} for t, a in ((30, "down"), (34, "up")))], key=lambda k: k["t"])
    else:
        keys = sorted(still, key=lambda k: k["t"])
    keys[0] = {**keys[0], "y": f, "scale": big}
    s.actor("pencil_mary", "front", keys, rig="mary", skins=["sketch"], settle=False)
    if not idle:
        keys, actions = out_of_the_sketch(x0, f, big, WALK, [(130, "sky"), (TOWN + 4, "level"), (BIRD + 8, "sky"), (YOU, "you")], END)
        s.actor("mary", "near", sorted([{"t": 0, "ease": "hold", **first}, *keys], key=lambda k: k["t"]), rig="mary", settle=False, actions=actions)
        s.shadow("mary", "near", 16, 8, 14, .3)
        crest = "".join(f"q{60 * big:.0f} {-34 * big if i % 2 else 34 * big:.0f} {120 * big:.0f} 0" for i in range(60))
        s.rig("flood", [{"id": "s", "bone": "o", "shape": shape({"d": f"M0 0{crest}V3000H0Z", "fill": solid("#ffffff")})}])
        low, high = f + 30, f - 760 * big
        s.actor("flood", "flood", [{"t": 0, "x": x0 - 2400 * big, "y": low, "ease": "hold"}, {"t": FLOOD, "ease": "inout", "x": x0 - 2400 * big, "y": low}, {"t": WALK - 2, "x": x0 - 2000 * big, "y": high, "ease": "hold"}, {"t": WALK, "x": x0 - 2000 * big, "y": -1500}])

    # The bottle leans over; its ink runs out, swells, takes the form of the horse, tears off and gallops
    bx, by, bs = at((1452, 128, .74), (676, 742, .5))
    q = bs / .74
    mouth = lambda a, dx=-62, dy=18: (bx + q * (dx * math.cos(math.radians(a)) - dy * math.sin(math.radians(a))), by + q * (dx * math.sin(math.radians(a)) + dy * math.cos(math.radians(a))))
    lean = 26  # how far it stands back at first
    s.put("bottle", bx, by, bs, (.5, .5), layer="top", shadow=(18, 20, 20, .4), keys=[{"t": 0, "rotation": lean}, *later({"t": POUR - 8, "rotation": lean, "ease": "inout"}, {"t": POUR + 8, "rotation": -4, "ease": "inout"}, {"t": POUR + 16, "rotation": 0}, {"t": TEAR + 2, "rotation": 0, "ease": "inout"}, {"t": TEAR + 16, "rotation": 14})])
    lx, ly = mouth(lean, -74, 40)
    bead = {"d": f"M0 {-13 * q:.1f}C{4 * q:.1f} {-5 * q:.1f} {8 * q:.1f} {-1 * q:.1f} {8 * q:.1f} {5 * q:.1f}A{8 * q:.1f} {8 * q:.1f} 0 0 1 {-8 * q:.1f} {5 * q:.1f}C{-8 * q:.1f} {-1 * q:.1f} {-4 * q:.1f} {-5 * q:.1f} 0 {-13 * q:.1f}Z", "fill": solid(FLAT)}
    light = {"d": f"M{-3.6 * q:.1f} {5 * q:.1f}a{1.8 * q:.1f} {2.6 * q:.1f} 0 1 0 {3.4 * q:.1f} {-3.4 * q:.1f}Z", "fill": solid("#f7a48f")}
    s.rig("bead", [{"id": "s", "bone": "o", "shape": shape(bead, light)}])
    if idle:
        keys = [{"t": t, "x": round(lx + .5 * math.sin(t / 36 * math.tau), 2), "y": round(ly + 3.4 * q * (1 - math.cos(t / IDLE * math.tau)), 2), "scale": round(1 + .2 * (1 - math.cos(t / IDLE * math.tau)), 3), "ease": "auto"} for t in range(0, IDLE + 1, 4)]
    else:
        fx, fy = mouth(14, -74, 34)
        keys = [{"t": 0, "x": lx, "y": ly, "scale": 1}, {"t": POUR - 8, "x": lx, "y": ly, "opacity": 1}, {"t": POUR - 2, "x": lx - 8 * q, "y": ly + 16 * q, "opacity": 0, "ease": "hold"},
                {"t": FALL - 16, "x": fx, "y": fy, "scale": .3, "ease": "hold"}, {"t": FALL - 15, "opacity": 1, "ease": "inout"}, {"t": FALL, "x": fx, "y": fy + 5 * q, "scale": 1.25, "ease": "in"}]
        # and the last drop falls, the view behind it
        under = s.H * 1.16
        for t in range(FALL, END + 1, 2):
            u = (t - FALL) / (END - FALL)
            keys.append({"t": t, "x": round(fx + (s.W / 2 - fx) * smooth(u), 1), "y": round(fy + 5 * q + (under + s.H * .42 - fy) * (.25 * u + .75 * u * u), 1), "scale": round(1.25 + .5 * u, 3)})
        fall = lambda t: .25 * ((t - FALL) / (END - FALL)) + .75 * ((t - FALL) / (END - FALL)) ** 2
        s.more["camera"] = {"keys": [{"t": 0, "x": s.W / 2, "y": s.H / 2}, *({"t": t, "x": s.W / 2, "y": round(s.H / 2 + under * smooth(max(t - FALL - 5, 0) / (END - FALL - 5)) ** 1.15, 1)} for t in range(FALL, END + 1, 2))]}
        s.cam = lambda t: round(under * smooth(max(t - FALL - 5, 0) / (END - FALL - 5)) ** 1.15, 1) if t > FALL else 0
    s.actor("bead", "top", sorted({k["t"]: k for k in keys}.values(), key=lambda k: k["t"]))
    if not idle:
        hx, hy, hs = places(s)
        n = mouth(0)
        bend = [n, (n[0] - 58 * q, n[1] + 4 * q), (n[0] - 84 * q, n[1] + 50 * q), (n[0] - 90 * q, n[1] + 92 * q), (n[0] - 104 * q, n[1] + 150 * q), (hx + 150 * q, hy + 20 * q), (hx + 40 * q, hy)]
        def along(u):
            """A place on the way of the ink: two cubic curves, one after the other."""
            u = min(max(u, 0), 1) * 2
            a, b, c, d = bend[:4] if u < 1 else bend[3:]
            v = u - (u >= 1) if u < 2 else 1
            return tuple(round((1 - v) ** 3 * a[k] + 3 * (1 - v) ** 2 * v * b[k] + 3 * (1 - v) * v * v * c[k] + v ** 3 * d[k], 1) for k in (0, 1))

        # Beads of ink run down the way and into the body; the effect `liquid` makes one stream of them, which tears by itself when the last has left
        disc = lambda r, x=0, y=0, k=1.0: f"M{x + r:.1f} {y:.1f}A{r:.1f} {r * k:.1f} 0 1 1 {x - r:.1f} {y:.1f}A{r:.1f} {r * k:.1f} 0 1 1 {x + r:.1f} {y:.1f}Z"
        count, speed = 40, 15
        beads, starts = [f"b{i}" for i in range(count)], [POUR + i * .62 for i in range(count)]
        s.rigs.append({"id": "pour", "bones": [{"id": "o"}, *({"id": b, "parent": "o"} for b in beads)],
                       "slots": [*({"id": b, "bone": b, "shape": shape({"d": disc((11.5 - 2.5 * math.sin(i * 1.7)) * q), "fill": solid(FLAT)})} for i, b in enumerate(beads)), {"id": "body", "bone": "o", "attachment": "seed"}],
                       "skins": [{"id": "default", "parts": [{"slot": "body", "name": n, "shape": shape({"d": d, "fill": solid(FLAT)})} for n, d in (("seed", disc(.4 * q, hx + 40 * q, hy)), ("drop", disc(62 * q, hx + 8 * q, hy, .86)), ("horse", silhouette))]}]})
        run_ = lambda t: {b: dict(zip("xy", along(((t - t0) / speed) ** 1.25 if t > t0 else 0))) for b, t0 in zip(beads, starts)}
        s.actor("pour", "ink", sorted([{"t": 0, "x": 0, "y": 0, "opacity": 0, "ease": "hold", "bones": run_(0)}, {"t": POUR, "opacity": 1}, *({"t": t, "bones": run_(t)} for t in range(POUR, TEAR + 3, 2)),
                                {"t": POUR + 13, "ease": "out", "slots": {"body": {"morph": {"to": "drop", "at": 0}}}}, {"t": POUR + 27, "slots": {"body": {"morph": {"at": 1}}}, "ease": "hold"},
                                {"t": POUR + 28, "slots": {"body": {"attachment": "drop", "morph": {"to": "horse", "at": 0}}}, "ease": "inout"}, {"t": TEAR, "slots": {"body": {"morph": {"at": 1}}}},
                                {"t": 0, "slots": {"body": {"opacity": 0}}, "ease": "hold"}, {"t": POUR + 12, "slots": {"body": {"opacity": 1}}},
                                {"t": TEAR + 2, "opacity": 1}, {"t": TEAR + 12, "opacity": 0}], key=lambda k: k["t"]))
        s.effects.append({"id": "wet", "start": POUR, "duration": TEAR + 2 - POUR, "target": {"actor": "pour"}, "layer": "ink", "kind": {"type": "liquid", "slots": [*beads, "body"], "fill": solid(FLAT), "smoothing": .45}})
        # The colour gets its shades while the horse holds still, and then it is off
        horse(s, [{"t": 0, "x": hx, "y": hy, "scale": hs, "rotation": -4, "opacity": 0, "ease": "hold"}, {"t": TEAR - 2, "opacity": 0}, {"t": TEAR + 7, "opacity": 1, "ease": "hold"}, {"t": TEAR + 12, "opacity": 0}])
        s.actors[-1].update(id="horse_born", play=[{"clip": "stride", "start": 0, "speed": round(PHASE / (TEAR + 6), 5)}])
        way = [{"t": t, "x": round(hx - 22 * q * math.sin((t - TEAR - 12) / 70 * math.tau), 1), "y": round(hy - 8 * q * (1 - math.cos((t - TEAR - 12) / 35 * math.tau)), 1), "ease": "auto"} for t in range(TEAR + 12, END + 1, 7)]
        s.actor("horse", "ink", [{"t": 0, "x": hx, "y": hy, "scale": hs, "rotation": -4, "opacity": 0, "ease": "hold"}, {"t": TEAR + 12, "opacity": 1}, *way], rig="ink", play=[{"clip": "stride", "start": TEAR + 12 - PHASE}])
        s.actors[-1]["keys"] = [k for k in s.actors[-1]["keys"] if k != {"t": TEAR + 12, "opacity": 1}]
        s.actors[-1]["keys"][1]["opacity"] = 1

    # Cut paper: the town
    if not idle:
        tower = town(s, lambda t: TOWN + round(t * .8))

    # Wire solids: they turn when it is their turn. The ball does more
    spots = at((("cube", 1062, 96, 20, 110, .8), ("tetra", 1214, 74, 0, 180, .86), ("ico", 1496, 436, 0, 180, 1)), (("cube", 262, 712, 20, 110, .54), ("tetra", 380, 700, 0, 180, .6), ("ico", 712, 962, 0, 180, .56)))
    s.rigs.extend(r for r in solids() if r["id"] != "ball")
    for id, x, y, a, b, z in spots:
        s.actor(id, "far", [{"t": 0, "x": x, "y": y, "scale": z, "turn": "exact", "bones": {"tilt": {"pitch": 16}, "o": {"yaw": a}}}, *later({"t": TURN, "ease": "inout", "bones": {"o": {"yaw": a}}}, {"t": TURN + 26, "bones": {"o": {"yaw": b}}})])
        s.shadow(id, "far", 12, 16, 5, .3)
    # A disc of yellow paper: a square, a star, and then a bird, who tries his wings and takes the tower
    cx, cy, r = at((905, 128, 40), (112, 744, 27))
    ring = "M" + "L".join(f"{r * math.cos(i * math.tau / 40):.1f} {r * math.sin(i * math.tau / 40):.1f}" for i in range(40)) + "Z"
    square = f"M{-r * .9:.1f} {-r * .9:.1f}H{r * .9:.1f}V{r * .9:.1f}H{-r * .9:.1f}Z"
    star = "M" + "L".join(f"{(r * 1.25 if i % 2 == 0 else r * .52) * math.sin(i * math.pi / 5):.1f} {-(r * 1.25 if i % 2 == 0 else r * .52) * math.cos(i * math.pi / 5):.1f}" for i in range(10)) + "Z"
    g = r / 40
    grow = lambda points: "M" + "L".join(f"{x * g:.1f} {y * g:.1f}" for x, y in points) + "Z"
    bird = grow([(-46, 6), (-66, -8), (-60, 8), (-70, 16), (-40, 18), (-8, 26), (18, 20), (36, 2), (54, -4), (38, -14), (24, -18), (10, -10), (-14, -2)])
    wing = grow([(-20, 2), (-6, -14), (-10, -58), (6, -40), (14, -48), (18, -26), (20, 0)])
    paper, dark = solid(YELLOW), solid("#d9951c")
    s.rigs.append({"id": "bird", "perspective": {"strength": 1, "distance": 500}, "bones": [{"id": "o"}, {"id": "far", "parent": "o"}, {"id": "near", "parent": "o"}],
                   "slots": [{"id": "far", "bone": "far", "shape": shape({"d": wing, "fill": dark}), "opacity": 0}, {"id": "body", "bone": "o", "attachment": "disc"}, {"id": "near", "bone": "near", "shape": shape({"d": wing, "fill": solid("#f7c65c")}), "opacity": 0}],
                   "skins": [{"id": "default", "parts": [{"slot": "body", "name": n, "shape": shape({"d": d, "fill": paper})} for n, d in (("disc", ring), ("square", square), ("star", star), ("bird", bird))]}]})
    keys = [{"t": 0, "x": cx, "y": cy, "rotation": 0}]
    if not idle:
        for i, (a, b) in enumerate((("disc", "square"), ("square", "star"), ("star", "bird"))):
            t = BIRD + 7 * i
            keys += [{"t": t, "slots": {"body": {"attachment": a, "morph": {"to": b, "at": 0}}}, "ease": "inout"}, {"t": t + 6, "slots": {"body": {"morph": {"at": 1}}}, "ease": "hold"}]
        go, land = BIRD + 22, SAY + 8
        keys += [{"t": go - 3, "slots": {"far": {"opacity": 0}, "near": {"opacity": 0}}}, {"t": go, "slots": {"far": {"opacity": 1}, "near": {"opacity": 1}}}]
        px, py = tower[0], tower[1] - 24 * g
        for i, t in enumerate(range(go, land + 1, 2)):
            u = smooth((t - go) / (land - go))
            keys.append({"t": t, "x": round(cx + (px - cx) * u, 1), "y": round(cy + (py - cy) * u - at(70, 40) * math.sin(u * math.pi) + 5 * math.cos(i * 1.6), 1), "rotation": round(-10 * math.cos(u * math.pi), 1)})
        for i, t in enumerate(range(go, land + 3, 3)):
            a = -40 if i % 2 else 128
            keys.append({"t": t, "ease": "inout", "bones": {"near": {"pitch": a if t < land else 150}, "far": {"pitch": a + 12 if t < land else 160}}})
    s.actor("bird", "town" if not idle else "far", sorted(keys, key=lambda k: k["t"]))
    s.shadow("bird", "town" if not idle else "far", 10, 14, 7, .34)

    # Type: his verdict
    if not idle:
        s.font()
        size, tx0, ty0 = at((62, 318, 742), (40, 44, 1000))
        for i, line in enumerate(("The horse", "was good.")):
            s.rig(f"say{i}", [{"id": "s", "bone": "o", "shape": {"type": "text", "asset": "display", "text": line, "size": size, "align": "left", "fill": solid(INK if i == 0 else RED),
                                                             "animate": {"by": "char", "in": {"from": {"y": -size * 1.4, "rotation": -24, "opacity": 0}, "ease": "bounce", "each": 1.2, "duration": 14}, "start": SAY + 11 * i, "end": END + 40}}}])
            s.actor(f"say{i}", "top", [{"t": 0, "x": tx0, "y": ty0 + i * size * .98}])
    if not idle:
        s.best = SAY + 36
    return s
