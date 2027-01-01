"""Act 5. One picture, and what `bm rig` puts into it: joints, bones, pins under the feet, springs in the hair. The critic has none of these."""

import json

from common import FLAT, Stage, run, shape, solid, stroke
from mary import PACK
from origin import stand
from players import radiograph

DOTS, LENS, OPEN, STEP, STOP, FACE, END = 4, 26, 72, 88, 150, 160, 208


def build(tall):
    s = Stage("xray", tall, END + 1)
    at = s.at
    x, f, big = stand(s)
    s.layer("lens"), s.layer("paint", matte={"by": "lens", "mode": "invert"}), s.layer("ghost", matte={"by": "lens"}), s.layer("bones", matte={"by": "lens"}), s.layer("front"), s.layer("glass"), s.layer("critic"), s.layer("wash", space="screen")
    s.use.append({"from": "mary/mary.json", "rigs": ["mary"]})
    rig = json.loads((PACK / "mary.json").read_text())["rigs"][0]
    s.rigs.append(radiograph(rig))
    own = [slot["id"] for slot in rig["slots"]]
    # She walks across the sheet and back into the middle of it, so that the view can stay
    go = at(330, 120)
    action = {"type": "move", "start": STEP, "to": x + go, "style": "walk", "speed": .9, "duration": STOP - STEP}
    place = {"t": 0, "x": x, "y": f, "scale": big}
    s.actor("paint", "paint", [place], rig="mary", settle=False, actions=[action])
    s.actor("ghost", "ghost", [{**place, "opacity": .16}], rig="mary", settle=False, actions=[action])
    # The bones, driven by the same keys: what shows here is what moves her
    bare = {"t": 0, "slots": {i: {"opacity": 0} for i in own}}
    s.actor("skeleton", "bones", [{**place, **bare}], rig="radiograph", settle=False, actions=[action])
    s.quote("feet", action)
    s.lines["springs"] = json.dumps(rig["springs"][0], ensure_ascii=False)
    s.lines["ik"] = json.dumps(next(i for i in rig["ik"] if i["id"] == "foot_l"), ensure_ascii=False)
    s.lines["joints"] = "bm rig mary.png --joints joints.json -o mary.json"

    # Somebody marks the joints with a red pencil
    rest = json.loads(run("pose", s.save("_probe"), "--frame", 0))
    bones = {b["id"]: b["start"] for b in next(a for a in rest["actors"] if a["id"] == "paint")["bones"]}
    marks = [b for b in ("head", "neck", "upper_arm_r", "forearm_r", "hand_r", "upper_arm_l", "forearm_l", "hand_l", "hip", "thigh_l", "shin_l", "foot_l", "thigh_r", "shin_r", "foot_r")]
    r = at(11, 13)
    ring = f"M{r} 0A{r} {r} 0 1 1 {-r} 0A{r} {r} 0 1 1 {r} 0Z"
    for i, b in enumerate(marks):
        t = DOTS + round(i * 1.4)
        s.rig(f"mark{i}", [{"id": "s", "bone": "o", "shape": shape(stroke(ring, FLAT, 5))}])
        s.actor(f"mark{i}", "front", [{"t": 0, "x": bones[b]["x"], "y": bones[b]["y"], "scale": 0, "ease": "hold"}, {"t": t, "scale": 0, "ease": "back"}, {"t": t + 5, "scale": 1}, {"t": OPEN - 6, "opacity": 1}, {"t": OPEN + 4, "opacity": 0}])

    # The glass goes over her from the head to the feet, and then it opens over all of her
    R = at(170, 190)
    way = [(0, x + at(1200, 900), f - 800 * big), (LENS - 6, x + at(1200, 900), f - 800 * big), (LENS + 12, x + 20, f - 560 * big), (LENS + 24, x - 10, f - 400 * big), (LENS + 36, x + 10, f - 190 * big), (OPEN - 2, x, f - 60 * big), (OPEN + 14, x, f - 320 * big)]
    path = [{"t": t, "x": round(a, 1), "y": round(b, 1), "ease": "auto"} for t, a, b in way]
    circle = lambda r: f"M{r} 0A{r} {r} 0 1 1 {-r} 0A{r} {r} 0 1 1 {r} 0Z"
    s.rig("hole", [{"id": "s", "bone": "o", "shape": shape({"d": circle(R), "fill": solid("#ffffff")})}])
    grow = [{"t": OPEN - 2, "scale": 1, "ease": "in"}, {"t": OPEN + 14, "scale": at(8.5, 9)}]
    s.actor("hole", "lens", merge(path, grow))
    s.rig("glass", [{"id": "s", "bone": "o", "shape": shape({"d": f"M{R * .74} {R * .74}L{R * 1.62} {R * 1.62}", "stroke": solid("#5b3a24"), "stroke_width": 40, "cap": "round"}, {"d": circle(R), "stroke": solid("#d99a2b"), "stroke_width": 20}, {"d": circle(R - 9), "stroke": solid("#8a5a17"), "stroke_width": 3}, {"d": f"M{-R * .74} {-R * .36}A{R * .82} {R * .82} 0 0 1 {-R * .2} {-R * .8}", "stroke": solid("#ffffffc0"), "stroke_width": 11, "cap": "round"})}])
    s.actor("glass", "glass", merge(path, [{"t": 0, "scale": 1}, *grow]))
    s.shadow("glass", "glass", 16, 18, 14, .34)

    # He watches from the corner. Then he comes near, and his red is the curtain of the next act
    tx, ty, ts = at((1392, 938, .74), (640, 1352, .7))
    s.tomato(tx, ty, ts, [(0, "open"), (LENS + 20, "shut"), (LENS + 24, "open"), (STEP + 30, "shut"), (STEP + 34, "open")], layer="critic")
    for a in s.actors[-2:]:
        k0 = a["keys"][0]
        a["keys"] = merge([k for k in a["keys"] if k["t"]] and [{q: v for q, v in k.items() if q not in "xy"} for k in a["keys"]] or [{"t": 0}], [ {"t": 0, "x": k0["x"] + at(420, 360), "y": k0["y"]}, {"t": 2, "x": k0["x"] + at(420, 360), "y": k0["y"], "ease": "out"}, {"t": 16, "x": k0["x"], "y": k0["y"]}, {"t": FACE, "opacity": 1, "x": k0["x"], "y": k0["y"], "ease": "in"}, {"t": FACE + 10, "x": k0["x"], "y": k0["y"] + 420 * ts / .7}])
    s.asset("tomato")
    s.put("tomato", s.W / 2, s.H * 3.2, at(4.3, 4.1), layer="critic", shadow=None, name="face", keys=[{"t": FACE + 8, "y": s.H * 3.2, "x": s.W / 2, "scale": 1, "ease": "out"}, {"t": FACE + 22, "y": s.H * at(1.72, 1.28), "x": s.W / 2, "scale": 1, "ease": "hold"}, {"t": END - 18, "scale": 1, "y": s.H * at(1.72, 1.28), "ease": "in"}, {"t": END - 5, "scale": 2.6, "y": s.H * at(3.4, 2.45)}])
    face = lambda a: {"type": "sprite", "asset": s.asset(a), "pivot_x": .5, "pivot_y": 1, "scale_x": at(4.3, 4.1), "scale_y": at(4.3, 4.1)}
    s.rigs[-1]["slots"].append({"id": "eyes", "bone": "o", "attachment": "open"})
    s.rigs[-1]["skins"] = [{"id": "default", "parts": [{"slot": "eyes", "name": "open", "shape": shape()}, {"slot": "eyes", "name": "shut", "shape": face("eyes_shut")}]}]
    s.actors[-1]["keys"] += [{"t": FACE + 27, "slots": {"eyes": {"attachment": "shut"}}}, {"t": FACE + 30, "slots": {"eyes": {"attachment": "open"}}}]
    s.actors[-1]["keys"].sort(key=lambda k: k["t"])
    s.rig("wash", [{"id": "s", "bone": "o", "shape": shape({"d": s.wash(), "fill": solid(FLAT)})}])
    s.actor("wash", "wash", [{"t": 0, "x": 0, "y": 0, "opacity": 0}, {"t": END - 10, "opacity": 0}, {"t": END - 5, "opacity": 1}])
    s.beats = {"picture": (2, LENS + 4), "bones": (LENS + 8, OPEN + 8), "feet": (OPEN + 12, STEP + 28), "hair": (STEP + 32, FACE), "none": (FACE + 20, END - 16)}
    s.best = OPEN + 20
    return s


def merge(*lists):
    """Keys of several properties, one for each tick."""
    found = {}
    for keys in lists:
        for k in keys:
            old = found.setdefault(k["t"], {"t": k["t"]})
            slots = {**old.get("slots", {}), **k.get("slots", {})}
            old.update({a: b for a, b in k.items() if a != "ease"})
            if "ease" in k:
                old.setdefault("ease", k["ease"])
            if slots:
                old["slots"] = slots
    return sorted(found.values(), key=lambda k: k["t"])
