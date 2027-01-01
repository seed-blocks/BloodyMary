"""Act 1. Everything stands on the sheet as a pencil drawing. The scroll comes near and brings one after the other to life, each in its own medium:
Mary in paint, the horse in ink, the town in cut paper, solids that turn, the sun that becomes a bird, and a verdict in type.
Then the horse runs through all of it, towards us, until the frame is red: that red is the beginning of the next act."""

import math
import random

from common import DEMO, FLAT, INK, LEAD, OUT, PAPER, RED, YELLOW, Stage, shape, smooth, solid, solids, stroke
from ink import gallop  # the ink stallion of the film "A little more"
from mary import left_behind, out_of_the_sketch
from picture import draft, outline

NEAR, FLOOD, WALK, POUR, TEAR, TOWN, TURN, BIRD, SAY, RUN, END = 4, 20, 46, 106, 148, 184, 238, 252, 290, 330, 398
IDLE = 72
PHASE = 8  # the tick of the stride in which the horse leaves the ink
FINE = {False: 2, True: 3}  # the drafts are drawn larger, because the view comes near


def spot(s):
    """The origin of the town and its size."""
    return s.at((1200, 748, .92), (512, 1104, .56))


def town(s, up=lambda t: None):
    ox, oy, k = spot(s)
    P = lambda x, y: (ox + x * k, oy + y * k)
    s.put("town_back", *P(20, 0), .86 * k, up=up(12), layer="far")
    for id, x, y, z, t, f in (("tree_4", -205, -6, .55, 36, 0), ("tree_1", -86, -92, .62, 32, 0), ("house_3", 214, -88, .74, 28, 0), ("house_2", 92, -62, .74, 24, 0), ("tree_3", 196, -40, .6, 40, 0), ("tree_6", 246, -34, .58, 44, 0), ("house_1", -62, -8, .62, 30, 0), ("house_0", 142, -8, .66, 34, 1), ("tree_2", 60, 2, .62, 46, 0), ("tree_5", -160, 12, .7, 48, 0)):
        s.put(id, *P(x, y), z * k, up=up(t), flip=bool(f), shadow=(12 * k, 8 * k, 10, .32))
    s.put("ridge_0", *P(s.at(-10, -30), 92), s.at(.6, .42), up=up(6), shadow=(0, -7, 12, .3))
    s.put("ridge_1", *P(s.at(60, -20), 178), s.at(.56, .4), up=up(0), shadow=(0, -7, 12, .3))
    s.put("tree_0", *P(20, 96), .72 * k, up=up(52), shadow=(12, 8, 10, .34))
    return P(222, -318)  # the tip of the tower


def horse(s, keys, id="horse", **k):
    for part in ("chest", "fore", "hoof", "rear", "heel", "plume"):
        s.asset(part, DEMO / f"art/{part}.png")
    if not any(r["id"] == "ink" for r in s.rigs):
        s.rigs.append(gallop())
    return s.actor(id, "ink", keys, rig="ink", **{"play": [{"clip": "stride", "start": 0}], **k})


def places(s):
    return s.at((1100, 292, .3), (396, 812, .2))


def drafts(tall):
    """The pencil drawings under it all, taken from the finished art: the horse in the stride in which it is born, and the town."""
    s = Stage("draft", tall, PHASE + 1)
    kind = "tall" if tall else "wide"
    s.layer("ink"), s.layer("far"), s.layer("town")
    hx, hy, hs = places(s)
    horse(s, [{"t": 0, "x": hx, "y": hy, "scale": hs, "rotation": -4}])
    silhouette = outline(s.save("_horse"), PHASE)
    draft(OUT / f"draft_horse-{kind}.json", f"draft_horse-{kind}", PHASE, FINE[tall])
    s.actors, s.rigs, s.assets = [], [], []
    town(s)
    s.effects = []
    draft(s.save("_town"), f"draft_town-{kind}", 0, FINE[tall])
    return silhouette


def build(tall, silhouette, idle=False):
    """`idle` is what lives while nobody scrolls: her breath, a blink, the pencil of the tomato, and a bead of ink that will not fall."""
    s = Stage("first", tall, IDLE if idle else END + 1)
    D, at = s.duration, s.at
    if idle:
        s.step = 4
    kind = "tall" if tall else "wide"
    later = lambda *ks: [] if idle else [k for k in ks]
    s.layer("sky", parallax={"x": .8, "y": .8}, depth=.8)
    s.layer("draft"), s.layer("far"), s.layer("sun"), s.layer("town"), s.layer("ink"), s.layer("front"), s.layer("flood")
    s.layer("near", matte={"by": "flood"})
    s.layer("top"), s.layer("lens")
    s.layer("wash", space="screen")
    f, big, x0 = at((912, .705, 672), (1262, .5, 316))
    hx, hy, hs = places(s)

    # Near when she gets her colours, along with her, up to the horse, and wide when the town rises
    if not idle:
        s.shots(*at(((0, 800, 500, 1), (NEAR, 800, 500, 1), (WALK - 4, 525, 590, 1.45), (WALK + 6, 525, 590, 1.45), (WALK + 44, 640, 590, 1.45), (POUR - 10, 640, 590, 1.45), (POUR + 8, 812, 430, 1.12), (TOWN - 6, 812, 430, 1.12), (TOWN + 14, 800, 500, 1), (RUN + 16, 800, 500, 1), (END, 860, 560, 1.12)),
                    ((0, 390, 700, 1), (NEAR, 390, 700, 1), (FLOOD + 4, 330, 1036, 2.6), (WALK + 6, 330, 1036, 2.6), (WALK + 44, 452, 1016, 2.35), (POUR - 10, 452, 1016, 2.35), (POUR + 8, 476, 900, 1.9), (TOWN - 6, 452, 900, 1.8), (TOWN + 14, 506, 922, 1.62), (TURN - 2, 506, 922, 1.62), (TURN + 14, 420, 840, 1.25), (SAY - 8, 420, 840, 1.25), (SAY + 8, 372, 890, 1.42), (RUN - 2, 372, 890, 1.42), (RUN + 20, 430, 900, 1.24), (END, 430, 960, 1.3))))

    # The pencil drawings, which go when the thing itself comes
    for id, gone in (("horse", TEAR + 4), ("town", TOWN + 34)):
        s.asset(f"draft_{id}", OUT / f"draft_{id}-{kind}.png")
        s.rig(f"draft_{id}", [{"id": "s", "bone": "o", "shape": {"type": "sprite", "asset": f"draft_{id}", "pivot_x": 0, "pivot_y": 0, "scale_x": 1 / FINE[tall], "scale_y": 1 / FINE[tall]}}])
        s.actor(f"draft_{id}", "draft", [{"t": 0, "x": 0, "y": 0, "opacity": .66}, *later({"t": gone - 16, "opacity": .66}, {"t": gone + 14, "opacity": 0})])

    # The tomato draws circles, because somebody has to
    tx, ty, ts = at((212, 912, .72), (150, 1330, .46))
    tip = (tx - 96 * ts / .72, ty + 26 * ts / .72)
    rings = [stroke(f"M{tip[0] + a * ts:.0f} {tip[1]:.0f}a{a * ts:.0f} {b * ts:.0f} 0 1 1 {-2 * a * ts:.0f} 0a{a * ts:.0f} {b * ts:.0f} 0 1 1 {2 * a * ts:.0f} 0", LEAD + "b0", 1.8) for a, b in (at((34, 9), (30, 8)), at((58, 15), (50, 13)), at((86, 21), (72, 18)))]
    s.rig("rings", [{"id": f"r{i}", "bone": "o", "shape": shape(p)} for i, p in enumerate(rings)])
    s.actor("rings", "front", [{"t": 0, "x": 0, "y": 0}])
    s.tomato(tx, ty, ts, [(44, "shut"), (50, "open")] if idle else [(8, "right"), (TOWN + 16, "shut"), (TOWN + 20, "right"), (BIRD + 10, "shut"), (BIRD + 14, "open"), (SAY - 4, "shut"), (SAY, "open"), (RUN + 4, "right")])
    s.actors[-1]["keys"] = [{"t": 6 * i, "x": tip[0] + 3.4 * math.cos(i * math.pi / 2), "y": tip[1] + 1.4 * math.sin(i * math.pi / 2), "ease": "inout"} for i in range((D if idle else 18) // 6 + 1)]

    # The line that he draws, from his circles to under her feet and on
    left, right = at((330, 1330), (210, 712))
    chance = random.Random(7)
    scrawl = []
    for _ in range(30):
        long = chance.uniform(.16, .5) * (right - left)
        a, y = min(max(chance.gauss(.45, .24), 0), 1) * (right - left - long) + left, f + 6 + chance.gauss(0, 6 * at(1, .7))
        scrawl.append(stroke(f"M{a:.0f} {y + chance.uniform(0, 7):.1f}C{a + long * .3:.0f} {y - 5:.1f} {a + long * .65:.0f} {y - 3:.1f} {a + long:.0f} {y + chance.uniform(-2, 6):.1f}", LEAD + chance.choice(("40", "55", "70")), round(chance.uniform(1, 2.2) * at(1, .7), 1)))
    s.rig("scrawl", [{"id": "s", "bone": "o", "shape": shape(*scrawl)}])
    s.actor("scrawl", "draft", [{"t": 0, "x": 0, "y": 0, "slots": {"s": {"trim": {"to": .34}}}}, *later({"t": NEAR, "slots": {"s": {"trim": {"to": .34}}}}, {"t": NEAR + 20, "slots": {"s": {"trim": {"to": 1}}}})])

    # Mary. Paint floods her drawing from the shoes up, and she walks out of it
    s.use.append({"from": "mary/mary.json", "rigs": ["mary"]})
    still = left_behind(x0, f, big, 70, [(POUR + 14, "sky"), (TOWN + 10, "level"), (BIRD + 14, "sky"), (SAY, "you"), (RUN + 6, "brace")], END)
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
        keys, actions = out_of_the_sketch(x0, f, big, WALK, [(POUR + 8, "sky"), (TOWN + 6, "level"), (BIRD + 10, "sky"), (SAY - 6, "you"), (RUN + 2, "brace")], END)
        # The horse goes by: her hair and her scarf fly after it
        gust = [{"t": t, "ease": "auto", "bones": {"tail_1": {"angle": round(-90.8 + g * (46 + 16 * math.sin(t * .9)), 1)}, "tail_2": {"angle": round(-69.4 + g * (40 + 20 * math.sin(t * .9 - .9)), 1)}, "end_1": {"angle": round(179.1 + g * (40 + 26 * math.sin(t * 1.1)), 1)}}} for t in range(RUN + 10, END + 1, 3) for g in [smooth((t - RUN - 12) / 10)]]
        s.actor("mary", "near", sorted([{"t": 0, "ease": "hold", "x": x0, "y": f, "scale": big}, *keys, *gust], key=lambda k: k["t"]), rig="mary", settle=False, actions=actions)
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
    s.put("bottle", bx, by, bs, (.5, .5), layer="top", shadow=(18, 20, 20, .4), keys=[{"t": 0, "rotation": lean}, *later({"t": POUR - 8, "rotation": lean, "ease": "inout"}, {"t": POUR + 8, "rotation": -4, "ease": "inout"}, {"t": POUR + 16, "rotation": 0}, {"t": TEAR + 2, "rotation": 0, "ease": "inout"}, {"t": TEAR + 16, "rotation": 16})])
    lx, ly = mouth(lean, -74, 40)
    if idle:
        keys = [{"t": t, "x": round(lx + .5 * math.sin(t / 36 * math.tau), 2), "y": round(ly + 3.4 * q * (1 - math.cos(t / IDLE * math.tau)), 2), "scale": round(1 + .2 * (1 - math.cos(t / IDLE * math.tau)), 3), "ease": "auto"} for t in range(0, IDLE + 1, 4)]
    else:
        keys = [{"t": 0, "x": lx, "y": ly, "scale": 1}, {"t": POUR - 8, "x": lx, "y": ly, "opacity": 1}, {"t": POUR - 2, "x": lx - 8 * q, "y": ly + 16 * q, "opacity": 0}]
    s.drop("bead", "top", keys)
    if not idle:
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
        flow = lambda t: {b: dict(zip("xy", along(((t - t0) / speed) ** 1.25 if t > t0 else 0))) for b, t0 in zip(beads, starts)}
        s.actor("pour", "ink", sorted([{"t": 0, "x": 0, "y": 0, "opacity": 0, "ease": "hold", "bones": flow(0)}, {"t": POUR, "opacity": 1}, *({"t": t, "bones": flow(t)} for t in range(POUR, TEAR + 3, 2)),
                                {"t": POUR + 13, "ease": "out", "slots": {"body": {"morph": {"to": "drop", "at": 0}}}}, {"t": POUR + 27, "slots": {"body": {"morph": {"at": 1}}}, "ease": "hold"},
                                {"t": POUR + 28, "slots": {"body": {"attachment": "drop", "morph": {"to": "horse", "at": 0}}}, "ease": "inout"}, {"t": TEAR, "slots": {"body": {"morph": {"at": 1}}}},
                                {"t": TEAR + 2, "opacity": 1}, {"t": TEAR + 12, "opacity": 0}], key=lambda k: k["t"]))
        wet = {"type": "liquid", "slots": [*beads, "body"], "fill": solid(FLAT), "smoothing": .45}
        s.effects.append({"id": "wet", "start": POUR, "duration": TEAR + 2 - POUR, "target": {"actor": "pour"}, "layer": "ink", "kind": wet})
        # The colour gets its shades while the horse holds still, and then it is off
        horse(s, [{"t": 0, "x": hx, "y": hy, "scale": hs, "rotation": -4, "opacity": 0, "ease": "hold"}, {"t": TEAR - 2, "opacity": 0}, {"t": TEAR + 7, "opacity": 1, "ease": "hold"}, {"t": TEAR + 12, "opacity": 0}],
              "horse_born", play=[{"clip": "stride", "start": 0, "speed": round(PHASE / (TEAR + 6), 5)}])
        off = TEAR + 12
        rise = lambda t: at(0, 120) * smooth((t - TOWN) / 30)  # where the headline was there is room now
        way = [{"t": t, "x": round(hx - 22 * q * math.sin((t - off) / 70 * math.tau), 1), "y": round(hy - rise(t) - 8 * q * (1 - math.cos((t - off) / 35 * math.tau)), 1), "ease": "auto"} for t in range(off, RUN, 7)]
        way[0]["opacity"] = 1
        # He leaves: up and round behind the tower, down through the town, and at us
        run = at(((0, None, None, .3, 0, -4), (12, 1290, 200, .3, 0, -12), (20, 1450, 300, .33, 40, 6), (25, 1470, 400, .37, 100, 8), (30, 1400, 500, .43, 170, -10), (38, 1130, 640, .58, 180, -8), (44, 960, 680, .84, 180, -4), (49, 900, 640, 1.35, 180, 4), (54, 860, 600, 2.4, 180, 8), (60, 900, 600, 4.6, 180, 9), (68, 1010, 640, 8.8, 180, 9)),
                 ((0, None, None, .2, 0, -4), (12, 560, 780, .21, 0, -12), (20, 650, 830, .23, 40, 6), (25, 660, 890, .26, 100, 8), (30, 620, 960, .3, 170, -10), (38, 470, 1080, .42, 180, -8), (44, 400, 1120, .62, 180, -4), (49, 390, 1070, 1.05, 180, 4), (54, 400, 1010, 2.0, 180, 8), (60, 440, 960, 4.2, 180, 9), (68, 540, 960, 9.4, 180, 9)))
        last = way[-1]
        for t, x, y, z, yaw, turn in run:
            way.append({"t": RUN + t, "x": x or last["x"], "y": y or last["y"], "scale": z, "rotation": turn, "turn": "exact", "bones": {"o": {"yaw": yaw}}, "ease": "auto"})
        start, over = {"t": 0, "x": hx, "y": hy, "scale": hs, "rotation": -4, "opacity": 0, "ease": "hold"}, RUN + 47
        ride = {"play": [{"clip": "stride", "start": off - PHASE}]}
        horse(s, [start, *way, {"t": over - 1, "opacity": 1, "ease": "hold"}, {"t": over, "opacity": 0}], **ride)
        horse(s, [start, *way[1:], {"t": over, "opacity": 1}], "horse_near", **ride)["layer"] = "lens"  # now he is before everybody
        for a in s.actors[-2:]:
            a["keys"].sort(key=lambda k: k["t"])
        s.rig("blank", [{"id": "s", "bone": "o", "shape": shape({"d": f"M0 0H{s.W}V{s.H}H0Z", "fill": solid(PAPER)})}])
        s.actor("blank", "wash", [{"t": 0, "x": 0, "y": 0, "opacity": 0}, {"t": END - 5, "opacity": 0}, {"t": END - 1, "opacity": 1}])
        s.rig("wash", [{"id": "s", "bone": "o", "shape": shape({"d": s.wash(), "fill": solid(FLAT)})}])
        s.actor("wash", "wash", [{"t": 0, "x": 0, "y": 0, "opacity": 0}, {"t": END - 11, "opacity": 0}, {"t": END - 5, "opacity": 1}])

    # Cut paper: the town. It bends in the wind of the horse
    if not idle:
        tower = town(s, lambda t: TOWN + round(t * .8))
        for a in s.actors:
            if a["layer"] == "town" and a["id"].startswith(("house", "tree")):
                x = a["keys"][0]["x"]
                by_ = RUN + 30 + 14 * (at(1400, 620) - x) / at(460, 230)
                a["keys"] += [{"t": round(by_ - 4), "rotation": 0, "ease": "out"}, {"t": round(by_ + 1), "rotation": -17, "ease": "inout"}, {"t": round(by_ + 6), "rotation": 9, "ease": "inout"}, {"t": round(by_ + 11), "rotation": -5, "ease": "inout"}, {"t": round(by_ + 16), "rotation": 0}]
        s.effects.append({"id": "scraps", "start": RUN + 26, "duration": END - RUN - 26, "target": {"x": at(1150, 480), "y": at(720, 1110)}, "layer": "lens",
                          "kind": {"type": "emitter", "emitters": [{"rate": 2.2, "life": [16, 30], "speed": [24 * at(1, .6), 60 * at(1, .6)], "direction": 205, "spread": 60, "gravity": .25, "drag": .03, "size": [30 * at(1, .6), 20 * at(1, .6)], "colors": ["#d9493c", "#8ea35a", "#f3e4d0", YELLOW], "look": "petal", "turbulence": .8}]}})

    # Wire solids: they turn when it is their turn
    spots = at((("cube", 846, 112, 20, 110, .56), ("tetra", 962, 92, 0, 180, .6), ("ico", 1500, 470, 0, 180, .9)), (("cube", 88, 716, 20, 110, .46), ("tetra", 186, 704, 0, 180, .5), ("ico", 716, 950, 0, 180, .5)))
    s.rigs.extend(r for r in solids() if r["id"] != "ball")
    for id, x, y, a, b, z in spots:
        s.actor(id, "sky", [{"t": 0, "x": x, "y": y, "scale": z, "turn": "exact", "bones": {"tilt": {"pitch": 16}, "o": {"yaw": a}}}, *later({"t": TURN, "ease": "inout", "bones": {"o": {"yaw": a}}}, {"t": TURN + 22, "bones": {"o": {"yaw": b}}})])
        s.shadow(id, "sky", 12, 16, 5, .3)
    # The sun of the drawing: yellow paper when the town rises, then a star, and then a bird, who tries his wings and takes the tower
    ox, oy, k = spot(s)
    cx, cy, r = at((1126, 462, 38), (556, 922, 25))
    g = r / 40
    ring = "M" + "L".join(f"{r * math.cos(i * math.tau / 40):.1f} {r * math.sin(i * math.tau / 40):.1f}" for i in range(40)) + "Z"
    star = "M" + "L".join(f"{(r * 1.35 if i % 2 == 0 else r * .56) * math.sin(i * math.pi / 5):.1f} {-(r * 1.35 if i % 2 == 0 else r * .56) * math.cos(i * math.pi / 5):.1f}" for i in range(10)) + "Z"
    grow = lambda points: "M" + "L".join(f"{x * g:.1f} {y * g:.1f}" for x, y in points) + "Z"
    bird = grow([(-46, 6), (-66, -8), (-60, 8), (-70, 16), (-40, 18), (-8, 26), (18, 20), (36, 2), (54, -4), (38, -14), (24, -18), (10, -10), (-14, -2)])
    wing = grow([(-20, 2), (-6, -14), (-10, -58), (6, -40), (14, -48), (18, -26), (20, 0)])
    rays = [stroke(f"M{math.cos(a) * r * 1.35:.1f} {math.sin(a) * r * 1.35:.1f}L{math.cos(a) * r * (1.7 + .14 * (i % 2)):.1f} {math.sin(a) * r * (1.7 + .14 * (i % 2)):.1f}", LEAD + "a8", 1.7 * at(1, .7)) for i in range(12) for a in [i * math.tau / 12 + .1]]
    s.rig("sun", [{"id": "s", "bone": "o", "shape": shape(stroke(ring, LEAD + "a8", 1.7 * at(1, .7)), *rays)}])
    s.actor("sun", "draft", [{"t": 0, "x": cx, "y": cy}, *later({"t": TOWN + 8, "opacity": 1}, {"t": TOWN + 22, "opacity": 0})])
    if not idle:
        s.rigs.append({"id": "bird", "perspective": {"strength": 1, "distance": 500}, "bones": [{"id": "o"}, {"id": "far", "parent": "o"}, {"id": "near", "parent": "o"}],
                       "slots": [{"id": "far", "bone": "far", "shape": shape({"d": wing, "fill": solid("#d9951c")}), "opacity": 0}, {"id": "body", "bone": "o", "attachment": "disc"}, {"id": "near", "bone": "near", "shape": shape({"d": wing, "fill": solid("#f7c65c")}), "opacity": 0}],
                       "skins": [{"id": "default", "parts": [{"slot": "body", "name": n, "shape": shape({"d": d, "fill": solid(YELLOW)})} for n, d in (("disc", ring), ("star", star), ("bird", bird))]}]})
        go, land = BIRD + 18, SAY + 4
        keys = [{"t": 0, "x": cx, "y": cy, "scale": 0, "ease": "hold"}, {"t": TOWN + 6, "scale": 0, "ease": "back"}, {"t": TOWN + 20, "scale": 1}]
        for i, (a, b) in enumerate((("disc", "star"), ("star", "bird"))):
            t = BIRD + 9 * i
            keys += [{"t": t, "slots": {"body": {"attachment": a, "morph": {"to": b, "at": 0}}}, "ease": "inout"}, {"t": t + 8, "slots": {"body": {"morph": {"at": 1}}}, "ease": "hold"}]
        keys += [{"t": go - 2, "slots": {"far": {"opacity": 0}, "near": {"opacity": 0}}}, {"t": go, "slots": {"far": {"opacity": 1}, "near": {"opacity": 1}}}]
        px, py = tower[0], tower[1] - 24 * g
        for i, t in enumerate(range(go, land + 1, 2)):
            u = smooth((t - go) / (land - go))
            keys.append({"t": t, "x": round(cx + (px - cx) * u, 1), "y": round(cy + (py - cy) * u - at(150, 90) * math.sin(u * math.pi) + 5 * math.cos(i * 1.6), 1), "rotation": round(-22 * math.cos(u * math.pi), 1)})
        for i, t in enumerate(range(go, land + 3, 3)):
            a = -40 if i % 2 else 128
            keys.append({"t": t, "ease": "inout", "bones": {"near": {"pitch": a if t < land else 150}, "far": {"pitch": a + 12 if t < land else 160}}})
        # He will not wait for the horse
        for i, t in enumerate(range(RUN + 8, RUN + 40, 2)):
            u = i / 15
            keys.append({"t": t, "x": round(px + at(260, 150) * u, 1), "y": round(py - at(420, 300) * u ** 1.3, 1), "rotation": -30, "bones": {"near": {"pitch": -40 if i % 2 else 128}, "far": {"pitch": -28 if i % 2 else 140}}})
        s.actor("bird", "top", sorted(keys, key=lambda k: k["t"]))
        s.shadow("bird", "top", 10, 14, 7, .34)

    # Type: his verdict
    if not idle:
        s.font()
        size, tx0, ty0 = at((62, 318, 742), (44, 112, 1006))
        for i, line in enumerate(("The horse", "was good.")):
            s.rig(f"say{i}", [{"id": "s", "bone": "o", "shape": {"type": "text", "asset": "display", "text": line, "size": size, "align": "left", "fill": solid(INK if i == 0 else RED),
                                                             "animate": {"by": "char", "in": {"from": {"y": -size * 1.4, "rotation": -24, "opacity": 0}, "ease": "bounce", "each": 1.2, "duration": 14}, "start": SAY + 11 * i, "end": END + 40}}}])
            s.actor(f"say{i}", "top", [{"t": 0, "x": tx0, "y": ty0 + i * size * .98}])
        s.best = SAY + 36
        # The headline stays until the horse takes it along; on a phone it makes room for the scene at once
        swept = lambda t: max(0, (t - RUN - 44) / 16) ** 2
        s.words = (lambda t: [0, round(-820 * smooth((t - 1) / 20), 1), 0]) if tall else (lambda t: [round(-1300 * min(swept(t), 1.2)), round(-240 * min(swept(t), 1.2)), round(-20 * min(swept(t), 1.2), 1)])
    return s
