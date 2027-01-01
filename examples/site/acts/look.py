"""Act 7. One line added: the same scene as a print of two colours, and then a night on its own dark paper. The view leaves through the moon."""

import json
import math
import random

import critic
from audition import curtains
from common import FLAT, PAPER, Stage, shape, smooth, solid
from first import horse, town
from mary import Figure, poses

OPEN, WIPE, NIGHT, DIVE, END = 22, 44, 104, 184, 222
Z = 30


def mary(s, id, layer, x, f, big, end):
    """She stands with a hand on her hip, and breathes."""
    _, _, easy, _ = poses()
    figure = Figure(x, f, big, easy)
    feet = {k: (easy[k]["start"]["x"], easy[k]["start"]["y"], easy[k]["angle"]) for k in ("foot_l", "foot_r")}
    still = figure.local(easy)
    hx, hy = easy["hip"]["start"]["x"], easy["hip"]["start"]["y"]
    for t in range(0, end + 1, 6):
        b = math.sin(t / 42 * math.tau)
        figure.key(t, (hx, hy + 2 + 1.6 * b), {**still, "chest": still["chest"] - .7 * b, "head": still["head"] + 3 + .6 * b, "upper_arm_l": still["upper_arm_l"] + b}, feet)
    figure.keys[0] |= {"y": f, "scale": big}
    s.actor(id, layer, [*figure.keys, {"t": 1, "slots": {"gaze": {"attachment": "you"}}}], rig="mary", settle=False)
    s.actors[-1]["keys"].sort(key=lambda k: k["t"])
    s.shadow(id, layer, 16, 8, 14, .3)


def build(tall):
    s = Stage("look", tall, END + 1)
    at = s.at
    s.use.append({"from": "mary/mary.json", "rigs": ["mary"]})
    s.layer("wipe")
    for copy in ("", "p_"):
        by = {"by": "wipe", "mode": "alpha" if copy else "invert"}
        for id in ("far", "town", "ink", "near"):
            s.layer(copy + id, matte=by)
    s.layer("moonlit"), s.layer("night_far", look="night"), s.layer("night", look="night"), s.layer("hole"), s.layer("line"), s.layer("curtain", space="screen"), s.layer("wash", space="screen")
    x, f, big = at((640, 905, .95), (250, 1240, 1.1))

    def scene(prefix):
        """Town, horse and Mary: once as they are, once as a print, from the same lines."""
        before = len(s.actors)
        town(s)
        horse(s, [{"t": 0, "x": at(1090, 390), "y": at(270, 610), "scale": at(.34, .29), "rotation": -4}])
        mary(s, "mary", "near", x, f, big, END)
        for a in s.actors[before:]:
            if prefix:
                # No soft shadows here: two inks and the paper
                s.effects = [e for e in s.effects if e["target"].get("actor") != a["id"]]
                a.update(id=prefix + a["id"], layer=prefix + a["layer"])
                tint = {"type": "tint", "color": FLAT, "mix": 1, "blend": "normal" if a["rig"] == "ink" else "color"} if a["rig"] != "mary" else {"type": "tint", "color": "#f3cfae", "mix": 1, "blend": "threshold"}
                s.effects.append({"id": f"print_{a['id']}", "start": 0, "duration": s.duration, "target": {"actor": a["id"]}, "layer": a["layer"], "kind": {"type": "filter", "filter": tint}})

    scene("p_")
    scene("")
    kept, seen = [], set()
    for r in s.rigs:  # both copies wear the same rigs
        if r["id"] not in seen:
            seen.add(r["id"])
            kept.append(r)
    s.rigs = kept

    s.quote("print", next(e["kind"]["filter"] for e in s.effects if e["id"] == "print_p_mary"))

    # A straight edge goes across, and behind it is the print
    slant = at(120, 90)
    s.rig("wipe", [{"id": "s", "bone": "o", "shape": shape({"d": f"M0 -50L{slant} {s.H + 50}H-3000V-50Z", "fill": solid("#ffffff")})}])
    s.actor("wipe", "wipe", [{"t": 0, "x": -slant - 60, "y": 0}, {"t": WIPE, "x": -slant - 60, "ease": "inout"}, {"t": WIPE + 40, "x": s.W + 60}])
    s.rig("ruler", [{"id": "s", "bone": "o", "shape": shape({"d": f"M0 -50L{slant} {s.H + 50}", "stroke": solid(FLAT), "stroke_width": 7})}])
    s.actor("ruler", "line", [{"t": 0, "x": -slant - 60, "y": 0}, {"t": WIPE, "x": -slant - 60, "ease": "inout"}, {"t": WIPE + 40, "x": s.W + 60}])

    # Night has its own paper: dark blue, torn along the top, with a moon
    chance = random.Random(3)
    l, r_, foot = 12, s.W - 12, s.H - 40
    across = lambda y, rough, back=False: "".join(f"L{(r_ - i * (r_ - l) / 40) if back else (l + i * (r_ - l) / 40):.0f} {y + chance.uniform(-rough, rough):.0f}" for i in range(41))
    along = lambda x, up: "".join(f"L{x + chance.uniform(-5, 5):.0f} {foot * ((30 - i) if up else i) / 30:.0f}" for i in range(1, 30))
    top = across(0, 16)
    dark = [{"id": "lip", "bone": "o", "shape": shape({"d": f"M{l} -20{top}{across(-18, 8, True)}Z", "fill": solid("#8d97ad")})}, {"id": "sheet", "bone": "o", "shape": shape({"d": f"M{l} 0{top}{along(r_, False)}{across(foot, 6, True)}{along(l, True)}Z", "fill": solid("#1b2b49")})}]
    s.rig("dark", dark)
    rise = [{"t": 0, "y": s.H + 60}, {"t": NIGHT, "y": s.H + 60, "ease": "inout"}, {"t": NIGHT + 34, "y": at(26, 30)}]
    s.actor("dark", "moonlit", [{**k, "x": 0} for k in rise])
    s.shadow("dark", "moonlit", 0, -14, 26, .5)
    mx, my, r = at((1130, 300, 150), (520, 440, 120))
    disc = lambda q: f"M{q} 0A{q} {q} 0 1 1 {-q} 0A{q} {q} 0 1 1 {q} 0Z"
    lift = lambda y: [{**k, "y": round(k["y"] - at(26, 30) + y, 1)} for k in rise]
    s.rig("moon", [{"id": "s", "bone": "o", "shape": shape({"d": disc(r), "fill": solid(PAPER)})}])
    s.actor("moon", "moonlit", [{**k, "x": mx} for k in lift(my)])
    for i in range(at(34, 22)):
        a, b = chance.uniform(40, s.W - 40), chance.uniform(70, s.H * .55)
        if math.hypot(a - mx, b - my) > r * 1.3:
            s.rig(f"star{i}", [{"id": "s", "bone": "o", "shape": shape({"d": disc(round(chance.uniform(1.5, 4), 1)), "fill": solid("#e9dcc6")})}])
            s.actor(f"star{i}", "moonlit", [{**k, "x": round(a)} for k in lift(b)])
    for id, px, py, z, tint in (("ridge_0", at(560, 250), at(872, 1190), at(1.0, .8), "#1d2f52d0"), ("ridge_1", at(1100, 540), at(948, 1290), at(1.1, .9), "#152341d8")):
        s.put(id, px, py, z, layer="night_far", name=f"night_{id}", shadow=None, keys=[{**k, "tint": tint} for k in lift(py)])
        s.actors[-1]["keys"] = [{**k, "x": px} for k in s.actors[-1]["keys"]]
    for id, px, z in (("house_3", at(330, 130), at(.8, .66)), ("house_1", at(180, 104), at(.8, .6)), ("tree_6", at(430, 220), at(.7, .56))):
        py = at(880, 1196)
        s.put(id, px, py, z, layer="night_far", name=f"night_{id}", shadow=None, keys=[{**k, "tint": "#20335ab8"} for k in lift(py)])
        s.actors[-1]["keys"] = [{**k, "x": px} for k in s.actors[-1]["keys"]]
    step = at(300, 170)
    s.actor("sneak", "night", [{"t": 0, "x": at(640, 160), "y": s.H + 900, "scale": big, "tint": "#22345a9c", "ease": "hold"}, {"t": NIGHT, "y": round(f + s.H + 40), "ease": "inout"}, {"t": NIGHT + 34, "y": f}], rig="mary", settle=False, actions=[{"type": "move", "style": "sneak", "start": NIGHT + 35, "to": at(640, 160) + step, "duration": DIVE - NIGHT - 35}])
    s.quote("sneak", s.actors[-1]["actions"][0])

    # Out through the moon, in which the next act waits
    s.cam = None
    del s.cam

    def view(t):
        if t <= DIVE:
            return s.W / 2, s.H / 2, 1
        e = smooth((t - DIVE) / (END - DIVE))
        z = Z ** e
        return mx + (s.W / 2 - mx) * (1 - e) / z, my + (s.H / 2 - my) * (1 - e) / z, z

    s.more["camera"] = {"keys": [dict(zip(("t", "x", "y", "zoom"), (t, *(round(v, 4) for v in view(t))))) for t in range(DIVE, END + 1)]}
    critic.opening(s, "hole", lambda a, b: (mx + (a - s.W / 2) / Z, my + (b - s.H / 2) / Z), 1 / Z, DIVE)
    curtains(s, [(0, 0), (4, 0), (OPEN, 1.5)])
    s.rig("wash", [{"id": "s", "bone": "o", "shape": shape({"d": s.wash(), "fill": solid(FLAT)})}])
    s.actor("wash", "wash", [{"t": 0, "x": 0, "y": 0, "opacity": 1, "ease": "hold"}, {"t": 4, "opacity": 0}])
    s.beats = {"word": (OPEN - 2, NIGHT + 4), "print": (WIPE + 4, NIGHT + 4), "night": (NIGHT + 30, DIVE + 4)}
    s.best = WIPE + 44
    return s
