"""Act 9. The votes fold themselves into a plane, which flies between two braces; there it becomes Mary, who turns to the visitor. In the end one line is left."""

import shutil

from common import FLAT, LEAD, OUT, ROOT, Stage, shape, solid, stroke
from critic import board, sheet_place

FOLD, FLY, IN, WIDE, LOOK, LEAVE, SHUT, END = 4, 20, 62, 82, 116, 166, 176, 196


def ground(s):
    """The height of the line that the last act takes over."""
    return s.at(640, 520)


def build(tall):
    s = Stage("agents", tall, END + 1)
    at = s.at
    # The Mary who can turn round. A pack must lie below its scene
    shutil.copytree(ROOT / "examples/turn", OUT / "turn", dirs_exist_ok=True)
    shutil.copy(ROOT / "examples/turn.json", OUT / "turn.json")
    s.use.append({"from": "turn.json", "rigs": ["mary"]})
    s.layer("window")
    inside = {"by": "window", "mode": "alpha"}
    s.layer("trail"), s.layer("demo", matte=inside), s.layer("type"), s.layer("plane")
    y, mid, half = ground(s), at(1180, 390), at(300, 270)

    # The sheet of the act before, which loses its ink and is folded
    board(s, "plane")
    s.actors[-1]["keys"] += [{"t": FOLD, "opacity": 1, "ease": "hold"}, {"t": FOLD + 1, "opacity": 0}]
    l, t, w, h = sheet_place(s)
    cx, cy = l + w / 2, t + h / 2
    flat = shape({"d": f"M{w / 2} {-h / 2}L{-w / 2} {-h / 2}L{-w / 2} {h / 2}L{w / 2} {h / 2}Z", "fill": solid("#fffaf0")})
    # Seen from the side, flying to the right: the near wing and the keel behind it
    wing = shape({"d": "M190 0L-150 -96L-104 -8L-96 4Z", "fill": solid("#fffaf0")})
    keel = shape({"d": "M190 0L-104 -8L-112 62L-70 4Z", "fill": solid("#e7d3bb")})
    s.rigs.append({"id": "fold", "bones": [{"id": "o"}], "slots": [{"id": n, "bone": "o", "attachment": "sheet"} for n in ("keel", "wing")],
                   "skins": [{"id": "default", "parts": [p for n, d in (("keel", keel), ("wing", wing)) for p in ({"slot": n, "name": "sheet", "shape": flat}, {"slot": n, "name": "dart", "shape": d})]}]})
    into = (mid - at(70, 60), y - at(130, 110))
    way = at(f"M{cx} {cy}C{cx + 300} {cy} 1100 90 620 260C300 420 420 860 700 760C860 700 900 540 {into[0]} {into[1]}", f"M{cx} {cy}C{cx + 330} {cy} 700 330 400 330C120 330 60 760 190 800C300 830 300 560 {into[0]} {into[1]}")
    s.more["paths"] = [{"id": "way", "d": way}]
    folded = lambda v: {n: {"morph": {"to": "dart", "at": v}} for n in ("keel", "wing")}
    s.actor("fold", "plane", [{"t": 0, "x": cx, "y": cy, "opacity": 0, "ease": "hold", "slots": folded(0)}, {"t": FOLD + 1, "opacity": 1}, {"t": FOLD, "ease": "inout", "scale": 1, "slots": folded(0)}, {"t": FLY, "scale": at(.9, .8), "slots": folded(1)},
                              {"t": FLY, "ease": "inout", "path": {"id": "way", "at": 0, "orient": True}}, {"t": IN, "path": {"id": "way", "at": 1, "orient": True}}, {"t": IN - 14, "scale": at(.9, .8), "ease": "in"}, {"t": IN, "scale": 0}])
    merged = {}
    for k in s.actors[-1]["keys"]:
        old = merged.setdefault(k["t"], {"t": k["t"]})
        old.update(k)
    s.actors[-1]["keys"] = sorted(merged.values(), key=lambda k: k["t"])
    s.shadow("fold", "plane", 16, 22, 16, .3)
    s.rig("trail", [{"id": "s", "bone": "o", "shape": {**shape({**stroke(way, LEAD + "90", 2.4), "dash": [12, 11]})}}])
    s.actor("trail", "trail", [{"t": 0, "x": 0, "y": 0, "slots": {"s": {"trim": {"from": 0, "to": 0}}}}, {"t": FLY, "ease": "inout", "slots": {"s": {"trim": {"to": 0}}}}, {"t": IN, "slots": {"s": {"trim": {"to": 1}}}}, {"t": IN + 2, "ease": "in", "slots": {"s": {"trim": {"from": 0}}}}, {"t": WIDE, "slots": {"s": {"trim": {"from": 1}}}}])

    # Two braces that open like a door
    size, base = at(560, 460), y + at(24, 14)
    near, gone = at(112, 94), at(1500, 760)
    for id, glyph, side in (("open", "{", -1), ("close", "}", 1)):
        s.text(id, "type", 0, 0, size, glyph, FLAT, "center")
        s.actors[-1]["keys"] = [{"t": 0, "x": mid + side * near, "y": -300, "ease": "hold"}, {"t": FLY + 6 + (side + 1) * 3, "y": -300, "ease": "bounce"}, {"t": FLY + 30 + (side + 1) * 3, "y": base, "x": mid + side * near},
                                {"t": IN, "x": mid + side * near, "ease": "back"}, {"t": WIDE, "x": mid + side * half}, {"t": LEAVE, "x": mid + side * half, "ease": "in"}, {"t": SHUT, "x": mid + side * near, "ease": "in"}, {"t": END - 4, "x": mid + side * gone}]
    s.rig("window", [{"id": n, "bone": "o", "shape": shape({**stroke(f"M0 {-at(300, 250)}H{side * at(1600, 900)}", "#ffffff", at(760, 660)), "cap": "butt"})} for n, side in (("l", -1), ("r", 1))])
    span = at(1600, 900)
    seen = lambda v: {n: {"trim": {"to": round(v, 4)}} for n in "lr"}
    s.actor("window", "window", [{"t": 0, "x": mid, "y": y, "opacity": 0, "ease": "hold", "slots": seen(0)}, {"t": IN - 6, "opacity": 1}, {"t": IN, "ease": "back", "slots": seen(near / span * .4)}, {"t": WIDE, "slots": seen(half / span)}, {"t": LEAVE, "ease": "in", "slots": seen(half / span)}, {"t": SHUT, "ease": "in", "slots": seen(near / span * .4)}, {"t": END - 4, "slots": seen(gone / span)}])
    s.rig("ground", [{"id": "s", "bone": "o", "shape": shape(stroke(f"M0 {y}H{s.W}", FLAT, 5))}])
    s.actor("ground", "demo", [{"t": 0, "x": 0, "y": 0}])
    go = {"type": "move", "start": WIDE - 10, "duration": LOOK - WIDE + 10, "to": mid, "style": "walk"}
    turn = {"t": LOOK + 20, "turn": 0, "gaze": {"camera": True}}
    s.actor("mary", "demo", [{"t": 0, "x": mid - half - at(10, 0), "y": y, "scale": at(.47, .4)}, {"t": LOOK - 3, "turn": 90, "ease": "inout"}, turn, {"t": SHUT - 1, "opacity": 1, "ease": "hold"}, {"t": SHUT, "opacity": 0}], actions=[go], settle=True)
    s.quote("turn", turn)
    s.beats = {"turn": (LOOK, LEAVE + 4), "start": (IN - 4, LEAVE + 8)}
    s.best = LOOK + 30
    return s
