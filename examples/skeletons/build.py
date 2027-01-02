"""Twelve dancing skeletons, for the question "what would you multiply by 12?".

`python3 skeleton.py && python3 build.py` writes the hero and two scenes that differ in one number:
one.json has `"count": 1`, twelve.json has `"count": 12`. make.sh renders both and joins them
behind the sheet of paper that covers the whole picture in both.
"""
import json
import random
from math import cos, pi, sin
from pathlib import Path

from skeleton import crown, cut, fade, line, n, oval, shape, solid

HERE = Path(__file__).parent
BEAT = 15
# The plan, in beats of half a second: roar, dance, the file, twelve of them, the hero, the card.
GROOVE, CARD, TYPE, TWELVE, HERO, END, LAST = (b * BEAT for b in (2, 8, 10, 12, 17, 24, 29))

INK, TOMATO, BONE = "#031a1a", "#eb3c30", "#fbe2b8"


# What the card shows of the file, as `grep -A1 -B1 count` prints it, and what of it is pale.
FILE = '"repeat": {\n  "count": %d,\n  "delay": 2.5,'
PALE = [{"match": m, "fill": solid(INK + "38")} for m in ('"repeat": {', '"delay": 2.5,')]


def radial(cx, cy, r, *stops):
    return {"type": "radial", "cx": cx, "cy": cy, "r": r, "stops": [{"at": a, "color": c} for a, c in stops]}


def sheet(d, paint, depth=1.0, dy=8):
    """A layer of cut paper with its soft shadow on what lies behind."""
    parts = [{"d": d, "stroke": solid("#02141430"), "stroke_width": w * depth, "join": "round"} for w in (44, 30, 18, 8)]
    return parts + [{"d": d, "fill": paint}]


def rig(name, *slots):
    """One bone and its art; a `clip` cuts all that follows it."""
    return {"id": name, "bones": [{"id": "o", "length": 1}],
            "slots": [{"id": f"s{i}" if i else "art", "bone": "o", "shape": s} for i, s in enumerate(slots)]}


def text(name, words, size, color=INK, font="sans", align="left", **more):
    return rig(name, {"type": "text", "asset": font, "text": words, "size": size, "align": align, "fill": solid(color), **more})


# --- the arena ---------------------------------------------------------------

def moon():
    parts = [{"d": oval(0, 0, r, r), "fill": solid(c)} for r, c in ((620, "#9fd0b512"), (470, "#9fd0b518"), (345, "#b9dcb822"))]
    parts += sheet(oval(0, 0, 226, 226), radial(-70, -80, 330, (0, "#fff3d8"), (.55, BONE), (1, "#dcb883")), .8)
    for x, y, r in ((92, -84, 34), (-96, 70, 46), (58, 96, 24), (-20, -138, 20), (134, 30, 18)):
        parts += [{"d": oval(x, y, r, r), "fill": solid("#d9b98a66")}, {"d": oval(x + 4, y + 5, r * .82, r * .82), "fill": solid("#f3d9aa88")}]
    return parts


def wall(seed, left, right, top, base, width, color, lit, through, rise):
    """A ring of arches that time has bitten into."""
    rnd = random.Random(seed)
    x, edge = left, []
    while x < right:
        h = rnd.choice((0, 0, 0, .12, .3, .5)) * (base - top)
        y = top + h
        edge += [(x, y), (x + width * .34, y + rnd.randint(-5, 5)), (x + width * .4, y + rnd.randint(8, 26)), (x + width * .62, y + rnd.randint(8, 26)),
                 (x + width * .66, y + rnd.randint(-5, 5)), (x + width, y)]
        x += width
    d = f"M{left} {base}" + "".join(f"L{n(a)} {n(b)}" for a, b in edge) + f"L{right} {base}Z"
    parts = sheet(d, fade(0, top, 0, base, (0, lit), (.5, color), (1, color)), .9)
    x = left
    while x < right:
        w, y = width * .24, top + rise
        arch = f"M{n(x+width*.25-w)} {base}V{n(y+w)}C{n(x+width*.25-w)} {n(y-w*.3)} {n(x+width*.25+w)} {n(y-w*.3)} {n(x+width*.25+w)} {n(y+w)}V{base}Z"
        parts += [{"d": arch, "fill": solid(through)}, line(arch.replace(f"V{base}Z", f"V{base}"), lit, 5)]
        parts.append(line(f"M{n(x+width*.58)} {n(base-96)}H{n(x+width*.92)}M{n(x+width*.66)} {n(base-52)}H{n(x+width*.84)}", "#04202028", 6))
        x += width
    return parts


FLOOR = "M-2800 -250C-1400 -286 1400 -286 2800 -250V1200H-2800Z"


def floor():
    """The ring in which one fights, seen from a little above."""
    parts = [{"d": FLOOR, "fill": radial(-280, -40, 900, (0, "#a9d2b070"), (.5, "#7fb79d38"), (1, "#7fb79d00"))}]
    for k in (330, 620, 1000, 1500, 2100):
        parts += [line(oval(0, 4, k, k * .27), "#9fcdb02e", 5), line(oval(0, 0, k, k * .27), "#08302f70", 6)]
    for r0, r1, count in ((620, 1000, 20), (1000, 1500, 28), (1500, 2100, 36)):
        for i in range(count):
            a = (i + .4) * 2 * pi / count
            parts.append(line(f"M{n(r0*cos(a))} {n(r0*.27*sin(a))}L{n(r1*cos(a))} {n(r1*.27*sin(a))}", "#08302f50", 5))
    return [shape(sheet(FLOOR, fade(0, -290, 0, 620, (0, "#2b6660"), (.35, "#3c7d73"), (1, "#1d5450")), 1)),
            {"type": "clip", "d": FLOOR, "until": "s2"}, shape(parts)]


def grave(w, h, color, lit, tilt):
    return shape(sheet(f"M{-w} 30V{-h+w}C{-w} {-h-w*.35} {w} {-h-w*.35} {w} {-h+w}V30Z", fade(-w, 0, w, 0, (0, lit), (.3, color), (1, color)), .6)
                 + [line(f"M{-w*.3:.0f} {-h*.62:.0f}H{w*.3:.0f}M0 {-h*.74:.0f}V{-h*.42:.0f}", "#04202050", 9)], rotation=tilt)


FLOOR = "M-2800 -250C-1400 -286 1400 -286 2800 -250V1200H-2800Z"


def floor():
    """The ring in which one fights, seen from a little above."""
    parts = [{"d": FLOOR, "fill": radial(-280, -40, 900, (0, "#a9d2b070"), (.5, "#7fb79d38"), (1, "#7fb79d00"))}]
    for k in (330, 620, 1000, 1500, 2100):
        parts += [line(oval(0, 4, k, k * .27), "#9fcdb02e", 5), line(oval(0, 0, k, k * .27), "#08302f70", 6)]
    for r0, r1, count in ((620, 1000, 20), (1000, 1500, 28), (1500, 2100, 36)):
        for i in range(count):
            a = (i + .4) * 2 * pi / count
            parts.append(line(f"M{n(r0*cos(a))} {n(r0*.27*sin(a))}L{n(r1*cos(a))} {n(r1*.27*sin(a))}", "#08302f50", 5))
    return [shape(sheet(FLOOR, fade(0, -290, 0, 620, (0, "#2b6660"), (.35, "#3c7d73"), (1, "#1d5450")), 1)),
            {"type": "clip", "d": FLOOR, "until": "s2"}, shape(parts)]


def grave(w, h, color, lit, tilt):
    return shape(sheet(f"M{-w} 30V{-h+w}C{-w} {-h-w*.35} {w} {-h-w*.35} {w} {-h+w}V30Z", fade(-w, 0, w, 0, (0, lit), (.3, color), (1, color)), .6)
                 + [line(f"M{-w*.3:.0f} {-h*.62:.0f}H{w*.3:.0f}M0 {-h*.74:.0f}V{-h*.42:.0f}", "#04202050", 9)], rotation=tilt)


def front():
    """Dark stones and dry grass before everything."""
    parts = []
    for x, s in ((-1500, 1), (2300, -1)):
        parts += sheet(smooth([(x - 260, 260), (x - 210, 30), (x - 90, -66), (x + 20, -30), (x + 120, 60), (x + 300, 110), (x + 420, 260)] if s > 0 else
                              [(x - 430, 260), (x - 300, 120), (x - 130, 70), (x - 30, -24), (x + 90, -70), (x + 220, 30), (x + 270, 260)]), solid("#062726"), 1)
        for i in range(7):
            g = x + s * (60 + i * 44)
            lean = s * (30 - i * 9)
            parts.append({"d": f"M{g-9} 190Q{n(g+lean*.3)} 60 {n(g+lean)} {n(-10-34*((i*3)%4))}Q{n(g+lean*.3+9)} 70 {g+11} 190Z", "fill": solid("#062726")})
    return parts


def arena():
    stars = random.Random(4)
    return {
        "about": "A moonlit arena of cut paper, and the crown. Made by build.py.",
        "rigs": [
            rig("stars", shape([{"d": oval(stars.randint(-1500, 1500), stars.randint(-760, 160), r, r), "fill": solid(c)}
                                for r, c in (stars.choice(((3, "#cfe6c8aa"), (4.5, "#fbe2b8cc"), (2.5, "#cfe6c877"))) for _ in range(90))])),
            rig("moon", shape(moon())),
            rig("far", shape(wall(3, -2400, 2400, -200, 60, 210, "#235f59", "#4a9182", "#356f67", 84))),
            rig("arches", shape(wall(8, -2640, 2640, -150, 80, 330, "#123f3d", "#3a8376", "#2c6d65", 62))),
            rig("floor", *floor()),
            rig("grave_a", grave(44, 130, "#1b5450", "#4d9384", -5)), rig("grave_b", grave(56, 160, "#1b5450", "#4d9384", 6)),
            rig("prize", shape(crown(), scale_x=1.25, scale_y=1.25)) | {"palette": {"gap": "#06201f", "gold": "#c99a4e", "gold_lit": "#efcf86", "gold_shade": "#8a6636"}},
        ],
    }


# --- the hero ----------------------------------------------------------------

def hero():
    """The tomato of examples/tomato.json with lighter limbs for the night, wide eyes, a cocktail pick and a dance."""
    t = json.loads((HERE.parent / "tomato.json").read_text())["rigs"][0]
    t["id"], t["palette"] = "hero", {"gap": "#06201f"}
    for s in t["slots"]:
        a = s.get("shape") or {}
        if a.get("type") == "capsule" and s["id"].split("_")[0] in ("thigh", "shin", "arm"):
            a["color"] = "#7c5648" if s["id"].endswith("lit") else "#3b2420"
    pick = [line("M0 0L208 0", "#06201f", 17), line("M0 0L206 0", "#f4dfb9", 9), line("M0 -2L196 -2", "#fff4dc", 3)]
    pick += cut(oval(-4, 0, 34, 26), radial(-14, -10, 52, (0, "#a9c46a"), (.5, "#7c9b45"), (1, "#4c6a33")), 5)
    pick += [{"d": oval(-30, 0, 8, 10), "fill": solid(TOMATO)}]
    at = next(i for i, s in enumerate(t["slots"]) if s["id"] == "hand_r")
    t["bones"].append({"id": "pick", "parent": "hand_r", "x": -26, "length": 200, "angle": -14})
    t["slots"].insert(at, {"id": "pick", "bone": "pick", "shape": shape(pick)})
    for side in "lr":
        slot = next(s for s in t["slots"] if s["id"] == f"pupil_{side}")
        usual = slot.pop("shape")
        slot["attachment"] = "usual"
        small = {**usual, "scale_x": .56, "scale_y": .56}
        t["skins"][0]["parts"] += [{"slot": slot["id"], "name": "usual", "shape": usual}, {"slot": slot["id"], "name": "small", "shape": small}]
    t["ik"][0]["bend"], t["ik"][1]["bend"] = 1, -1         # knees go out when he dips
    t["clips"].append(bob(t))
    return {"about": "The unimpressed tomato as a tiny hero with a cocktail pick. Made by build.py from examples/tomato.json.", "rigs": [t]}


def rest(rig, name):
    return next(b for b in rig["bones"] if b["id"] == name)


def bob(t):
    """He joins in, and would rather not: two beats, side to side."""
    keys = []
    hip, body = rest(t, "hip"), rest(t, "body")
    for i, s in enumerate((1, -1, 1)):
        at = i * BEAT
        keys.append({"t": at, "ease": "out", "bones": {"hip": {"x": 15 * s, "y": hip["y"] + 16}, "body": {"angle": -90 + 7 * s, "length": 221},
                     "arm_l": {"angle": -142 + (64 if s > 0 else 6), "bend": -38}, "arm_r": {"angle": 142 - (64 if s < 0 else 6), "bend": 38}}})
        if i < 2:
            keys.append({"t": at + 7, "ease": "in", "bones": {"hip": {"x": 0, "y": hip["y"] + 3}, "body": {"angle": -90, "length": 236},
                         "arm_l": {"angle": -142 + 34, "bend": -20}, "arm_r": {"angle": 142 - 34, "bend": 20}}})
    for side, x, turn in (("l", -35, 180), ("r", 37, 0)):
        keys[0].setdefault("ik", {})[f"leg_{side}"] = {"x": x, "y": -26, "rotation": turn, "space": "actor", "mix": 1}
    return {"id": "bob", "duration": 2 * BEAT, "keys": keys}


def look_at(up=0, right=0):
    return {"pupil_l": {"x": -62.64 + up, "y": -56.84 + right}, "pupil_r": {"x": -62.64 + up, "y": 56.84 + right}}


def lids(up):
    """0 is his usual half shut eye, 46 is wide open."""
    return {k: ({"x": -59.16 + up} if k[:3] == "lid" else {"x": -59.16 + up, "angle": 90, "bend": 0}) for k in ("lid_l", "lid_r", "lash_l", "lash_r")}


# --- sound -------------------------------------------------------------------

def score():
    out = []

    def note(beat, pitch, length, instrument, velocity=.8):
        out.append({"t": round(beat * BEAT), "note": pitch, "length": max(1, round(length * BEAT)), "instrument": instrument, "velocity": velocity})

    bass = [(0, "D2"), (.53, "D3"), (1, "F2"), (1.53, "A2"), (2, "G2"), (2.53, "G2"), (3, "A2"), (3.53, "C#3")]
    bones = [(0, "D5"), (.53, "F5"), (1, "A5"), (1.53, "G#5"), (2, "G5"), (2.53, "F5"), (3, "E5"), (3.27, "F5"), (3.53, "E5"),
             (4, "D5"), (4.53, "A4"), (5, "D5"), (5.53, "F5"), (6, "E5"), (6.53, "C#5"), (7, "D5")]
    sections = [(GROOVE / BEAT, CARD / BEAT, 1), (TWELVE / BEAT, END / BEAT, 2)]
    for start, stop, level in sections:
        b = start
        while b < stop:
            bar = b - start
            for at, p in bass:
                if b + at < stop:
                    note(b + at, p, .42, "bass", .9)
            for at in range(4):
                if b + at >= stop:
                    continue
                note(b + at, "kick" if at % 2 == 0 else "snare", .3, "drum", .95 if at % 2 == 0 else .7)
                note(b + at + .53, "hat", .2, "drum", .42)
                if level == 2:
                    note(b + at, "hat", .2, "drum", .3)
                    note(b + at + .53, ("A3", "D4", "D4", "E4")[at], .3, "pluck", .5)
                    note(b + at + .53, ("F4", "A4", "G4", "A4")[at], .3, "pluck", .5)
            for at, p in bones:
                if bar + at - bar < 8 and b + at < stop and (bar // 4) % 2 == 0:
                    note(b + at, p, .3, "bell", .62)
                    if level == 2:
                        note(b + at, p[:-1] + str(int(p[-1]) + 1), .25, "pluck", .5)
            b += 4
    # The file: everything stops but a ticking hat, until the key is struck.
    for i in range(8):
        note(8 + i * .5, "hat", .2, "drum", .25 if i < 4 else .45)
    note(10, "D2", 1.6, "bass", 1)
    for i in range(4):
        note(11 + i * .25, "tom", .2, "drum", .5 + i * .12)
    note(12, "crash", 2, "drum", .7)
    # The card.
    for p in ("D2", "D3"):
        note(24, p, 2, "bass", 1)
    for p in ("D4", "F4", "A4"):
        note(24, p, 2, "pluck", .8)
    note(24, "crash", 2, "drum", .5)
    note(24, "kick", .3, "drum", 1)
    for b, p in ((26, "A5"), (26.27, "F5"), (26.53, "E5"), (27, "D5")):
        note(b, p, .4, "bell", .6)
    note(27, "D2", 1.5, "bass", .9)
    note(27, "kick", .3, "drum", .8)
    return sorted(out, key=lambda k: (k["t"], k["instrument"], k["note"]))


def sounds():
    rise = (0, 2, 3, 5, 7, 8, 11, 12, 14, 15, 17, 19)      # D minor, up the twelve of them
    out = [{"start": 0, "type": "whoosh", "length": 14, "volume": .8, "pan": .2}, {"start": 7, "type": "boom", "pitch": -6, "length": 40, "volume": .9, "pan": .2},
           {"start": 0, "type": "drone", "pitch": 5, "length": 26, "volume": .7, "brightness": .7},
           {"start": 24, "type": "click", "pitch": -8, "volume": .8, "pan": .2}, {"start": 27, "type": "click", "pitch": -11, "volume": .8, "pan": .2},
           {"start": CARD - 9, "type": "whoosh", "length": 14, "volume": .7},
           {"start": TYPE, "type": "type", "volume": 1.6}, {"start": TYPE, "type": "hit", "pitch": 4, "volume": .5},
           {"start": TWELVE - 28, "type": "riser", "length": 28, "volume": .55},
           {"start": TWELVE - 5, "type": "whoosh", "length": 12, "volume": .7}]
    out += [{"start": TWELVE + 2 + round(k * 2.5), "type": "pop", "pitch": p - 5, "volume": .75, "pan": round(-.5 + k * .09, 2)} for k, p in enumerate(rise)]
    for b in range(2, 24):                                # teeth on the beat
        if not 8 <= b < 12:
            out.append({"start": b * BEAT, "type": "click", "pitch": -4 if b % 2 else -7, "volume": .5, "seed": b})
    out += [{"start": END - 9, "type": "whoosh", "length": 14, "volume": .7}, {"start": END + 2 * BEAT, "type": "chime", "pitch": -3, "volume": .5},
            {"start": END + 2 * BEAT, "type": "click", "pitch": -10, "volume": .9}]
    return sorted(out, key=lambda s: s["start"])


# --- the scene ---------------------------------------------------------------

def paper_keys(start, stop=None):
    keys = [{"t": 0, "ease": "hold", "x": 960, "y": 1900}, {"t": start - 7, "ease": "expo", "y": 1900}, {"t": start + 2, "ease": "hold", "y": 540}]
    if stop:
        keys += [{"t": stop - 3, "ease": "in", "y": 540}, {"t": stop + 4, "y": 1900}]
    return keys


def on_paper(x, y, start, stop=None):
    return [{**k, "x": x, "y": k["y"] - 540 + y} for k in paper_keys(start, stop)]


def scene(count):
    skeleton = {
        "id": "skeleton", "rig": "skeleton", "layer": "stage",
        "repeat": {"count": count, "delay": 2.5, "scale": 1.045, "x": 184, "y": 80},
        "play": [{"clip": "dance", "start": GROOVE, "mode": "loop"}, {"clip": "roar", "start": 0, "duration": 36, "fade_out": 7}],
        "keys": [{"t": 0, "x": 640, "y": 700, "scale": .57, "ease": "hold"}, {"t": CARD + 20, "scale": 0, "ease": "hold"},
                 {"t": TWELVE - 1, "scale": 0, "ease": "back"}, {"t": TWELVE + 9, "scale": .57}],
    }
    tomato = {
        "id": "hero", "rig": "hero", "layer": "stage",
        "play": [{"clip": "breathe", "mode": "loop"}, {"clip": "blink", "start": 27, "duration": 10, "mode": "once"}, {"clip": "brow", "start": 62, "duration": 43, "mode": "once"}],
        "keys": [
            {"t": 0, "x": 368, "y": 776, "scale": .35, "z": 5, "slots": {"mouth": {"attachment": "rest"}}},
            {"t": 0, "ease": "inout", "bones": {**look_at(16, 14), "arm_r": {"angle": 74, "bend": 30}, "pick": {"angle": -62}, "body": {"angle": -90}}},
            {"t": 7, "ease": "inout", "bones": {"body": {"angle": -98}}},
            {"t": 22, "ease": "inout", "bones": {"body": {"angle": -97}}},
            {"t": 34, "bones": {"body": {"angle": -90}}},
            {"t": 62, "ease": "inout", "bones": {"arm_r": {"angle": 74, "bend": 30}, "pick": {"angle": -62}}},
            {"t": 92, "bones": {"arm_r": {"angle": 126, "bend": 34}, "pick": {"angle": -14}}},
            {"t": HERO, "visible": False},
        ],
    }
    # From the cut on he stands right before the lens.
    close = {
        "id": "witness", "rig": "hero", "layer": "near",
        "play": [{"clip": "breathe", "mode": "loop"}, {"clip": "blink", "start": HERO + 29, "duration": 10, "mode": "once"},
                 {"clip": "bob", "start": HERO + 3 * BEAT, "mode": "loop", "fade_in": 5}],
        "keys": [
            {"t": 0, "x": 700, "y": 1325, "scale": 1.22, "visible": False, "slots": {"mouth": {"attachment": "rest"}}},
            {"t": HERO, "visible": True, "ease": "hold", "bones": look_at(30, 22)},
            {"t": HERO, "ease": "back", "bones": lids(0)},
            {"t": HERO + 6, "ease": "hold", "bones": lids(44), "slots": {"pupil_l": {"attachment": "small"}, "pupil_r": {"attachment": "small"}, "mouth": {"attachment": "o"}}},
            {"t": HERO + 24, "ease": "expo", "bones": {**lids(44), **look_at(30, 22)}},
            {"t": HERO + 29, "bones": {**lids(0), **look_at(0, 0)}, "slots": {"pupil_l": {"attachment": "usual"}, "pupil_r": {"attachment": "usual"}, "mouth": {"attachment": "rest"}}},
        ],
    }
    king = {
        "id": "king", "rig": "hero", "layer": "desk_art",
        "play": [{"clip": "breathe", "mode": "loop"}, {"clip": "blink", "start": END + 2 * BEAT + 8, "duration": 10, "mode": "once"}],
        "keys": [{**k, "scale": .94} for k in on_paper(1565, 925, END)]
        + [{"t": END, "ease": "inout", "bones": look_at(0, -6)}, {"t": END + 22, "ease": "inout", "bones": look_at(0, -6)}, {"t": END + 29, "ease": "hold", "bones": look_at(18, 0)},
           {"t": END + 2 * BEAT, "ease": "out", "bones": {"body": {"length": 232}}}, {"t": END + 2 * BEAT + 3, "ease": "back", "bones": {"body": {"length": 211}}},
           {"t": END + 2 * BEAT + 14, "bones": {"body": {"length": 232}}},
           {"t": END + 2 * BEAT + 10, "ease": "inout", "bones": look_at(18, 0)}, {"t": END + 2 * BEAT + 18, "bones": look_at(0, 0)}],
    }
    king["keys"].sort(key=lambda k: k["t"])
    prize = {"id": "prize", "rig": "prize", "layer": "desk_art", "keys": [
        {"t": 0, "x": 1565, "y": -200, "rotation": -40, "visible": False}, {"t": END + 14, "visible": True, "ease": "in", "x": 1565, "y": -200, "rotation": -40},
        {"t": END + 2 * BEAT, "ease": "out", "y": 485, "rotation": 6}, {"t": END + 2 * BEAT + 3, "ease": "back", "y": 506, "rotation": 10}, {"t": END + 2 * BEAT + 14, "y": 485, "rotation": 8}]}

    def still(name, layer, x, y, **more):
        return {"id": name, "rig": name, "layer": layer, "keys": [{"t": 0, "x": x, "y": y, **more}]}

    def typed(name, x, y, start, stop):
        return {"id": name, "rig": name, "layer": "desk_art", "keys": on_paper(x, y, start, stop)}

    def shown(a, since=None, until=None):
        if since:
            a["keys"][0]["visible"] = False
            a["keys"].append({"t": since, "visible": True})
        if until:
            a["keys"].append({"t": until, "visible": False})
        a["keys"].sort(key=lambda k: k["t"])
        return a

    size, left = 250, 150
    caret = shown(typed("caret", 1405, 540, CARD, TWELVE))
    caret["keys"] += [{"t": CARD + 9, "visible": False}, {"t": CARD + 16, "visible": True}, {"t": TYPE, "x": 1552}]
    caret["keys"] = sorted(({**k, "x": 1552} if k["t"] >= TYPE else k for k in caret["keys"]), key=lambda k: k["t"])
    return {
        "bm": 1,
        "canvas": {"width": 1920, "height": 1080, "fps": 30, "background": fade(0, 0, 0, 760, (0, "#06211f"), (.55, "#0e3c3a"), (1, "#256059"))},
        "duration": LAST,
        "look": {"style": "paper", "grain": 0, "vignette": .8, "shadow": 1.6},
        "light": {"yaw": 150, "pitch": 30},
        "use": ["./skeleton.json", "./hero.json", "./arena.json"],
        "assets": [{"id": "sans", "type": "font", "path": "lib:sans"}, {"id": "serif", "type": "font", "path": "lib:serif"},
                   {"id": "paper", "type": "image", "path": "../site/art/sheet_wide.png"}],
        "layers": [{"id": "sky", "parallax": {"x": .7, "y": .7}}, {"id": "ruins", "parallax": {"x": .85, "y": .85}}, {"id": "ground"}, {"id": "stage"},
                   {"id": "near"}, {"id": "hud", "space": "screen"}, {"id": "desk", "space": "screen"}, {"id": "desk_art", "space": "screen"}],
        "rigs": [
            rig("sheet", shape([{"d": "M-1000 -600H1000V600H-1000Z", "fill": solid("#f3e6cf")}]),
                {"type": "sprite", "asset": "paper", "scale_x": 1.4, "scale_y": 1.4}),
            text("file_one", FILE % 1, size, leading=.8, spans=PALE), text("file_twelve", FILE % 12, size, leading=.8, spans=PALE + [{"match": "12", "fill": solid(TOMATO)}]),
            text("boss", "Skeleton King", 62, BONE, "serif"), rig("tab", shape([{"d": "M-28 30V-62H414L446 -18V30Z", "fill": solid(INK + "d8")}])),
            rig("bar", shape([{"d": "M-14 -19H954L968 0L954 19H-14L-28 0Z", "fill": solid(INK), "stroke": solid(BONE), "stroke_width": 4, "join": "round"},
                              {"d": "M-6 -9H946L953 0L946 9H-6L-13 0Z", "fill": solid(TOMATO)}, line("M0 -4H940", "#ffb09c66", 3)])),
            rig("caret", shape([{"d": "M-5 -116H5V116H-5Z", "fill": solid(TOMATO)}])),
            text("joke", "Patch notes:\n11 more skeletons.", 150, INK, "serif"), text("site", "bloodymary.dev", 118, TOMATO),
        ],
        "actors": [
            still("stars", "sky", 960, 500), still("moon", "sky", 905, 392),
            still("far", "ruins", 1000, 560), still("arches", "ruins", 1060, 560), still("floor", "ground", 960, 850),
            still("grave_a", "ground", 130, 640), still("grave_b", "ground", 1010, 622),
            skeleton, tomato, close,
            shown(still("tab", "hud", 850, 984), until=CARD + 20), shown(still("bar", "hud", 850, 1010), until=CARD + 20), shown(still("boss", "hud", 850, 970), until=CARD + 20),
            {"id": "sheet", "rig": "sheet", "layer": "desk", "keys": paper_keys(CARD, TWELVE) + paper_keys(END)[1:]},
            shown(typed("file_one", left, 308, CARD, TWELVE), until=TYPE), shown(typed("file_twelve", left, 308, CARD, TWELVE), since=TYPE), caret,
            {"id": "joke", "rig": "joke", "layer": "desk_art", "keys": on_paper(130, 330, END)}, {"id": "site", "rig": "site", "layer": "desk_art", "keys": on_paper(130, 800, END)},
            king, prize,
        ],
        # He and the boss; the same place after the paper; out to all twelve; down to the hero, and out again.
        "camera": {
            "shots": [{"start": 0, "x": 590, "y": 522, "zoom": 1.72, "to": {"x": 590, "y": 530, "zoom": 1.9}, "ease": "inout"},
                      {"start": CARD + 20, "x": 594, "y": 530, "zoom": 1.8},
                      {"start": TWELVE, "x": 594, "y": 530, "zoom": 1.8, "to": {"x": 1590, "y": 930, "zoom": .735}, "duration": 33, "ease": "inout"},
                      {"start": HERO, "x": 1215, "y": 838, "zoom": 1.02},
                      {"start": HERO + 3 * BEAT, "x": 1215, "y": 838, "zoom": 1.02, "to": {"x": 1595, "y": 935, "zoom": .735}, "ease": "inout"}],
            "motion": [{"type": "impact", "start": 7, "duration": 18, "strength": .7}],
        },
        "audio": {"room": .35, "music": {"notes": score(), "volume": .8}, "sounds": sounds()},
    }


if __name__ == "__main__":
    (HERE / "hero.json").write_text(json.dumps(hero(), indent=1, ensure_ascii=False) + "\n")
    (HERE / "arena.json").write_text(json.dumps(arena(), indent=1, ensure_ascii=False) + "\n")
    for name, count in (("one", 1), ("twelve", 12)):
        (HERE / f"{name}.json").write_text(json.dumps(scene(count), indent=2, ensure_ascii=False) + "\n")
