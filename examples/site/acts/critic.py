"""Act 8. Mary walks badly on purpose, and `bm critique` says so. Then the numbers: what four judges thought."""

import json
import subprocess

from common import BM, FLAT, INK, LEAD, OUT, Stage, shape, solid, stroke

SLIDE, RING, MEND, CHART, FOLD, END = 6, 40, 92, 138, 206, 214


def spot(s):
    return s.at((500, 860, 1.05), (230, 1130, 1.15))


def opening(s, layer, place, scale, since=0):
    """What stands here at first, for the act before, small in its moon."""
    x, f, big = spot(s)
    a, b = place(x, f)
    s.actor("next", layer, [{"t": 0, "x": round(a, 4), "y": round(b, 4), "scale": round(big * scale, 5), "opacity": 0 if since else 1, "ease": "hold"}, *([{"t": since, "opacity": 1}] if since else [])], rig="mary", settle=False)


def verdict(s, far):
    """The real words of `bm critique` about this very slide."""
    x, f, big = spot(s)
    scene = {"bm": 1, "use": [{"from": "mary/mary.json", "rigs": ["mary"]}], "canvas": {"width": s.W, "height": s.H, "fps": 24}, "duration": RING, "layers": [{"id": "l"}],
             "actors": [{"id": "mary", "rig": "mary", "layer": "l", "settle": False, "keys": [{"t": 0, "x": x, "y": f, "scale": big}, {"t": SLIDE, "x": x}, {"t": RING - 2, "x": x + far}]}]}
    path = OUT / "slide.json"
    path.write_text(json.dumps(scene))
    said = subprocess.run([str(BM), "critique", str(path)], capture_output=True, text=True).stdout
    return next(row for row in said.split("\n") if "foot_slide" in row)


def build(tall):
    s = Stage("critic", tall, END + 1)
    at = s.at
    s.use.append({"from": "mary/mary.json", "rigs": ["mary"]})
    s.layer("stage"), s.layer("mark"), s.layer("front"), s.layer("paper")
    x, f, big = spot(s)
    far = at(330, 150)
    walk = {"type": "move", "start": MEND, "to": s.W + 420, "style": "walk"}
    s.actor("mary", "stage", [{"t": 0, "x": x, "y": f, "scale": big}, {"t": SLIDE, "x": x, "ease": "inout"}, {"t": RING - 2, "x": x + far, "opacity": 1, "ease": "hold"}, {"t": MEND, "opacity": 0}], rig="mary", settle=False)
    # The mended one takes over where she stopped
    s.actor("mended", "stage", [{"t": 0, "x": x + far, "y": f, "scale": big, "opacity": 0, "ease": "hold"}, {"t": MEND, "opacity": 1}], rig="mary", settle=False, actions=[walk])
    s.quote("mend", walk)
    s.lines["note"] = verdict(s, far)
    # Skid marks, and the red pencil
    marks = [stroke(f"M{x - 60 * big + 30 * i:.0f} {f + 6 + 7 * (i % 3)}h{far + 20 * i}", LEAD + "80", 2.4) for i in range(6)]
    s.rig("skid", [{"id": "s", "bone": "o", "shape": shape(*marks)}])
    s.actor("skid", "stage", [{"t": 0, "x": 0, "y": 0, "slots": {"s": {"trim": {"to": 0}}}}, {"t": SLIDE, "ease": "inout", "slots": {"s": {"trim": {"to": 0}}}}, {"t": RING - 2, "slots": {"s": {"trim": {"to": 1}}}}, {"t": MEND, "opacity": 1}, {"t": MEND + 10, "opacity": 0}])
    rx, ry = x + far, f - 24 * big
    a, b = 170 * big, 66 * big
    ring = f"M{rx - a * .9:.0f} {ry - b * .6:.0f}C{rx - a * .3:.0f} {ry - b * 1.5:.0f} {rx + a * 1.2:.0f} {ry - b * 1.1:.0f} {rx + a:.0f} {ry + b * .2:.0f}C{rx + a * .8:.0f} {ry + b * 1.5:.0f} {rx - a * 1.1:.0f} {ry + b * 1.3:.0f} {rx - a * 1.05:.0f} {ry:.0f}C{rx - a:.0f} {ry - b * .9:.0f} {rx - a * .2:.0f} {ry - b * 1.2:.0f} {rx + a * .3:.0f} {ry - b * 1.02:.0f}"
    s.rig("ring", [{"id": "s", "bone": "o", "shape": shape(stroke(ring, FLAT, 9))}])
    s.actor("ring", "mark", [{"t": 0, "x": 0, "y": 0, "slots": {"s": {"trim": {"to": 0}}}}, {"t": RING, "ease": "inout", "slots": {"s": {"trim": {"to": 0}}}}, {"t": RING + 16, "slots": {"s": {"trim": {"to": 1}}}}, {"t": MEND - 4, "opacity": 1}, {"t": MEND + 6, "opacity": 0}])
    tx, ty, ts = at((1360, 900, .9), (632, 1390, .66))
    s.tomato(tx, ty, ts, [(0, "open"), (RING + 24, "shut"), (RING + 28, "open"), (MEND - 14, "shut"), (MEND - 8, "open")])
    for q in s.actors[-2:]:
        k0 = {k: v for k, v in q["keys"][0].items() if k in "xy"}
        gone = {"x": k0["x"] + at(520, 420), "y": k0["y"]}
        rest = [k for k in q["keys"][1:]]
        q["keys"] = sorted([{"t": 0, **gone}, {"t": 4, **gone, "ease": "out"}, {"t": 20, **k0}, {"t": CHART - 4, **k0, "ease": "in"}, {"t": CHART + 10, **gone}, *rest], key=lambda k: k["t"])
    # A sheet with the votes
    board(s, "paper", CHART)
    s.beats = {"see": (2, RING + 4), "note": (RING + 10, MEND + 2), "job": (RING + 28, MEND + 2), "mend": (MEND + 4, CHART + 2), "votes": (CHART + 14, END)}
    s.best = RING + 34
    return s


def sheet_place(s):
    """The sheet with the chart: left, top, width, height. The next act folds it."""
    return s.at((760, 150, 700, 700), (90, 560, 600, 680))


def board(s, layer, start=None):
    """Two bars. With `start` the sheet comes in and the bars grow; without, it lies there finished."""
    l, t, w, h = sheet_place(s)
    s.font()
    bars = [("bm", 28, FLAT), ("the agent’s own code", 52, INK)]
    base, high, wide = h - 130, h - 330, w * .3
    slots = [{"id": "sheet", "bone": "o", "shape": shape({"d": f"M{-w / 2} {-h / 2}H{w / 2}V{h / 2}H{-w / 2}Z", "fill": solid("#fffaf0")})}, {"id": "axis", "bone": "o", "shape": shape(stroke(f"M{-w * .42:.0f} {base - h / 2:.0f}H{w * .42:.0f}", INK, 3))}]
    keys = [{"t": 0, "x": l + w / 2, "y": t + h / 2}]
    bones = [{"id": "o"}]
    for i, (name, votes, color) in enumerate(bars):
        x0, tall_ = -w * .22 + i * w * .44, high * votes / 52
        text = lambda words, y, size, c=INK: {"type": "text", "asset": "display", "text": words, "size": size, "align": "center", "x": round(x0), "y": round(y), "fill": solid(c)}
        slots += [{"id": f"bar{i}", "bone": "o", "shape": shape({"d": f"M{x0:.0f} {base - h / 2:.0f}V{base - h / 2 - tall_:.0f}", "stroke": solid(color), "stroke_width": round(wide), "cap": "butt"})}, {"id": f"name{i}", "bone": "o", "shape": text(name, base - h / 2 + 48, s.at(30, 27))}, {"id": f"votes{i}", "bone": "o", "shape": text(str(votes), base - h / 2 - tall_ - 18, 74, color)}]
        if start is not None:
            keys += [{"t": start + 14 + 8 * i, "ease": "out", "slots": {f"bar{i}": {"trim": {"to": 0}}, f"votes{i}": {"opacity": 0}}}, {"t": start + 36 + 8 * i, "slots": {f"bar{i}": {"trim": {"to": 1}}, f"votes{i}": {"opacity": 0}}}, {"t": start + 40 + 8 * i, "slots": {f"votes{i}": {"opacity": 1}}}]
            keys[0].setdefault("slots", {}).update({f"bar{i}": {"trim": {"to": 0}}, f"votes{i}": {"opacity": 0}})
    slots.append({"id": "title", "bone": "o", "shape": {"type": "text", "asset": "display", "text": "80 votes", "size": 50, "align": "left", "x": round(-w * .42), "y": round(-h / 2 + 78), "fill": solid(INK)}})
    if start is not None:
        keys[0] |= {"x": l + w / 2 + s.at(900, 0), "y": t + h / 2 + s.at(200, 1300), "rotation": 16}
        keys += [{"t": start, "x": keys[0]["x"], "y": keys[0]["y"], "rotation": 16, "ease": "out"}, {"t": start + 14, "x": l + w / 2, "y": t + h / 2, "rotation": 0}]
        merged = {}
        for k in keys:
            old = merged.setdefault(k["t"], {"t": k["t"]})
            slot = {**old.get("slots", {}), **k.get("slots", {})}
            old.update(k)
            if slot:
                old["slots"] = slot
        keys = sorted(merged.values(), key=lambda k: k["t"])
    s.rigs.append({"id": "board", "bones": bones, "slots": slots})
    s.actor("board", layer, keys)
    s.shadow("board", layer, 18, 16, 22, .32)
