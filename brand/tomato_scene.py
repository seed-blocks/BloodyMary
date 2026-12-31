"""Writes examples/tomato.json, the tomato as an actor in the film style: `python3 brand/tomato_scene.py`.

Points are written on a drawing 500 high whose ground is y 750 and whose middle is x 181.
Every part is moved into the space of its bone here, so the numbers below stay readable.
"""
import json
import math
import pathlib
import re

HERE = pathlib.Path(__file__).resolve().parent
K = 1.16
DARK, DARK_LIT, BONE = "#2b1a17", "#4a3029", "#fbe8c6"


def at(px, py):
    return ((px - 181) * K, (py - 750) * K)


def local(d, start, tip):
    """A path of the drawing, seen from the bone that runs from start to tip."""
    (sx, sy), (tx, ty) = at(*start), at(*tip)
    a = math.atan2(ty - sy, tx - sx)
    c, s = math.cos(a), math.sin(a)

    def turn(m):
        x, y = at(float(m[1]), float(m[2]))
        x, y = x - sx, y - sy
        return f"{x * c + y * s:.1f} {-x * s + y * c:.1f}"

    return re.sub(r"(-?[\d.]+) (-?[\d.]+)", turn, d)


def point(px, py, start, tip):
    return [float(v) for v in local(f"{px} {py}", start, tip).split()]


def solid(c):
    return {"type": "solid", "color": c}


def linear(a, b, *stops):
    return {"type": "linear", "x1": a[0], "y1": a[1], "x2": b[0], "y2": b[1],
            "stops": [{"at": o, "color": c} for o, c in stops]}


def radial(c, r, *stops):
    return {"type": "radial", "cx": c[0], "cy": c[1], "r": r, "stops": [{"at": o, "color": x} for o, x in stops]}


def shape(*parts, **more):
    return {"type": "shape", "parts": list(parts), **more}


def fill(d, paint):
    return {"d": d, "fill": paint if isinstance(paint, dict) else solid(paint)}


def stroke(d, colour, width):
    return {"d": d, "stroke": solid(colour), "stroke_width": width, "cap": "round", "join": "round"}


bones, slots, places = [], [], {}


def bone(name, start, tip, parent=None, bend=0, **more):
    """Bones are given by where they lie; offsets and angles from the parent follow from that."""
    (sx, sy), (tx, ty) = at(*start), at(*tip)
    half = math.radians(bend / 2)
    longer = half / math.sin(half) if bend else 1
    angle = math.degrees(math.atan2(ty - sy, tx - sx)) - bend / 2
    if parent:
        px, py, pa = places[parent]
        dx, dy, r = sx - px, sy - py, math.radians(-pa)
        x, y = dx * math.cos(r) - dy * math.sin(r), dx * math.sin(r) + dy * math.cos(r)
    else:
        x, y, pa = sx, sy, 0
    entry = {"id": name, "x": round(x, 2), "y": round(y, 2), "length": round(math.hypot(tx - sx, ty - sy) * longer, 2),
             "angle": round((angle - pa + 180) % 360 - 180, 2)}
    if parent:
        entry["parent"] = parent
    if bend:
        entry["bend"] = bend
    bones.append({**entry, **more})
    places[name] = (tx, ty, angle + bend)


def slot(name, on, art, **more):
    slots.append({"id": name, "bone": on, "shape": art, **more})


# --- bones -----------------------------------------------------------------
BODY = ((181, 608), (181, 408))
bone("hip", (181, 608), (182, 608))
bone("body", *BODY, "hip", stretch={"min": 0.9, "max": 1.12})
for side, x in (("l", 152), ("r", 214)):
    bone(f"thigh_{side}", (x, 600), (x - .4, 662), "hip")
    bone(f"shin_{side}", (x - .4, 662), (x, 727), f"thigh_{side}", limit={"min": -150, "max": 150})
    bone(f"foot_{side}", (x, 727), (x + (-28 if side == "l" else 28), 727), f"shin_{side}")
for side, m in (("l", -1), ("r", 1)):
    p = lambda x, y: (181 + m * x, y)
    bone(f"arm_{side}", p(78, 556), p(103, 630), "body", bend=38 * m)
    bone(f"hand_{side}", p(103, 630), p(102, 684), f"arm_{side}")

NECK = ((181, 606), (181, 636))
bone("drip", *NECK, "hip", stretch={"min": 0.7, "max": 2.4})
bone("bead", (181, 636), (181, 637), "drip")
bone("drop", (181, 606 + 30 * 2.05), (182, 606 + 30 * 2.05), "hip")

EYE_Y, EYE_R, LID = 459, 37, 46
for side, x in (("l", 127), ("r", 235)):
    bone(f"eye_{side}", (x, EYE_Y), (x + 1, EYE_Y), "body")
    bone(f"pupil_{side}", (x + (5 if side == "l" else -5), EYE_Y + 3), (x + (6 if side == "l" else -4), EYE_Y + 3), "body")
    bone(f"lid_{side}", (x, EYE_Y), (x + 1, EYE_Y), "body")
    bone(f"lash_{side}", (x - LID, EYE_Y), (x + LID, EYE_Y), "body")
    bone(f"brow_{side}", (x - 27, 444), (x + 27, 444), "body")
bone("mouth", (184, 516), (185, 516), "body")

# --- leaves: name, tip, path. The first ones lie behind -------------------
ROOT = (187, 350)
LEAVES = [
    ("stem", (223, 273), "M165 336C159 298 186 273 223 273C206 291 206 316 214 338C200 346 178 346 165 336Z"),
    ("up_l", (88, 331), "M178 352C150 346 118 338 88 331C104 308 150 302 182 330Z"),
    ("up_r", (287, 331), "M196 330C226 308 264 314 287 331C264 333 246 342 232 356C216 362 200 352 196 330Z"),
    ("big_l", (50, 413), "M192 344C122 332 58 358 50 413C76 396 104 392 138 392C166 386 188 368 192 344Z"),
    ("big_r", (314, 421), "M178 344C244 332 306 356 314 421C292 400 268 392 236 390C204 386 182 366 178 344Z"),
    ("small_l", (106, 421), "M190 344C146 346 102 376 106 421C132 402 164 398 182 376Z"),
    ("small_r", (261, 421), "M182 344C224 344 264 374 261 421C238 400 206 398 188 376Z"),
    ("front", (181, 433), "M186 338C154 356 148 398 181 433C214 398 214 356 186 338Z"),
]
for name, tip, _ in LEAVES:
    bone(f"leaf_{name}", ROOT, tip, "body")

# --- art, from back to front ----------------------------------------------
GROUND = radial((0, 0), 150, (0, "#6b2a1e66"), (0.6, "#6b2a1e33"), (1, "#6b2a1e00"))
slot("shadow", "hip", shape(fill("M-150 0C-150 -83 -83 -150 0 -150C83 -150 150 -83 150 0C150 83 83 150 0 150C-83 150 -150 83 -150 0Z", GROUND),
                            y=round((750 - 608) * K, 1), scale_y=0.11))


def limb(*names):
    for tag, width, colour in (("", 25, DARK), ("_lit", 9, DARK_LIT)):
        for name in names:
            slot(name + tag, name, {"type": "capsule", "width": width, "color": colour})


for side in "lr":
    limb(f"thigh_{side}", f"shin_{side}")
    x = 152 if side == "l" else 214
    m = -1 if side == "l" else 1
    shoe = f"M{x + 14 * m * -1} 749C{x + 24 * m * -1} 749 {x + 24 * m * -1} 741 {x + 20 * m * -1} 730C{x + 14 * m * -1} 708 {x + 24 * m} 700 {x + 42 * m} 722C{x + 52 * m} 735 {x + 52 * m} 749 {x + 42 * m} 749Z"
    ends = ((x, 727), (x + 28 * m, 727))
    lx, ly = point(x + 8 * m - 12, 712, *ends)
    slot(f"foot_{side}", f"foot_{side}", shape(
        fill(local(shoe, *ends), radial((lx, ly), 62, (0, "#6d473a"), (0.45, "#46291f"), (1, "#2b1814"))),
        stroke(local(f"M{x + 4 * m - 8} 722C{x + 4 * m - 4} 716 {x + 4 * m + 4} 714 {x + 4 * m + 10} 716", *ends), "#f3cfa0", 6)))
    limb(f"arm_{side}")
    q = lambda d: re.sub(r"(-?[\d.]+) (-?[\d.]+)", lambda g: f"{181 + m * float(g[1]):.1f} {g[2]}", d)
    ends = ((181 + m * 103, 630), (181 + m * 102, 684))
    gx, gy = point(181 + m * 103 - 14, 645, *ends)
    glove = radial((gx, gy), 66, (0, "#fff3dc"), (0.5, "#fbe2bd"), (1, "#d9a878"))
    slot(f"hand_{side}", f"hand_{side}", shape(
        fill(local(q("M86 640C78 648 74 664 80 674C84 680 90 678 92 676C94 686 104 688 108 682C114 688 124 684 124 676C132 672 132 654 122 640Z"), *ends), glove),
        stroke(local(q("M92 676C90 670 90 664 91 660"), *ends), "#c98f63", 3),
        stroke(local(q("M108 682C105 676 105 668 106 663"), *ends), "#c98f63", 3),
        fill(local(q("M88 624C80 624 80 641 88 641L119 641C128 641 128 624 119 624Z"), *ends), glove),
        stroke(local(q("M90 641L118 641"), *ends), "#d9a878", 2.5)))

# The drip: a neck that gets longer and a bead that stays round.
slot("drop", "drop", shape(fill("M0 -24C5 -12 15 -5 15 6C15 15 8 21 0 21C-8 21 -15 15 -15 6C-15 -5 -5 -12 0 -24Z", linear((-14, 0), (14, 6), (0, "#ff7a4a"), (0.35, "#ee342b"), (1, "#c4211f"))),
                           stroke("M-7 6C-7 10 -5 13 -3 14", "#ffc09a", 3)), opacity=0)
slot("puddle", "hip", shape(fill("M-34 0C-34 -19 -19 -34 0 -34C19 -34 34 -19 34 0C34 19 19 34 0 34C-19 34 -34 19 -34 0Z", "#c4211f"),
                            y=round((750 - 608) * K, 1), scale_y=0.2), opacity=0)
neck = local("M150 596C166 606 169 616 169 636L193 636C193 616 196 606 212 596Z", *NECK)
slot("drip", "drip", shape(fill(neck, linear((0, 18), (0, -18), (0, "#ff6a42"), (0.4, "#e2302a"), (1, "#c4211f")))))
slot("bead", "bead", shape(fill("M-14 -14L14 -14C15 -8 16 -4 16 1C16 10 9 16 0 16C-9 16 -16 10 -16 1C-16 -4 -15 -8 -14 -14Z".replace("-14 -14L14 -14", "-14 -2L14 -2"),
                                 linear((-16, 0), (16, 6), (0, "#ff6a42"), (0.4, "#e2302a"), (1, "#c4211f"))),
                            stroke("M-8 2C-8 6 -6 9 -4 10", "#ffb28c", 3)))
# the bead is drawn in the space of a bone that points down
for s in slots:
    if s["id"] in ("bead", "drop"):
        s["shape"]["rotation"] = -90 if s["id"] == "bead" else 0

SKIN = "M181 372C262 372 314 424 314 488C314 552 262 600 181 612C100 600 47 552 47 488C47 424 100 372 181 372Z"
LIT = "M181 372C262 372 314 424 314 488C312 530 262 576 192 576C122 576 62 544 47 500C44 420 100 372 181 372Z"
b = lambda x, y: point(x, y, *BODY)
slot("body", "body", shape(
    fill(local(SKIN, *BODY), linear(b(60, 540), b(300, 600), (0, "#d63322"), (0.4, "#c4211f"), (1, "#a8181c"))),
    fill(local(LIT, *BODY), radial(b(150, 450), 215, (0, "#ff4a37"), (0.55, "#f0342b"), (1, "#dd2a26"))),
    fill(local(SKIN, *BODY), radial(b(222, 470), 206, (0, "#ffb84a00"), (0.78, "#ff9a3c00"), (0.93, "#ffac45aa"), (1, "#ffe08a"))),
))
slot("inside", "body", {"type": "clip", "d": local(SKIN, *BODY), "until": "shade_front"})
for name, tip, d in LEAVES[3:]:
    lower = re.sub(r"(-?[\d.]+) (-?[\d.]+)", lambda g: f"{float(g[1]) + 3} {float(g[2]) + 8}", d)
    slot(f"shade_{name}", f"leaf_{name}", shape(fill(local(lower, ROOT, tip), "#9c171b")), opacity=0.55)

# Eyes. The lid is a cut across the eye, the lash a line that can sag when it is shut.
R = EYE_R * K
ring = lambda r: (f"M0 {-r:.1f}C{r * .5523:.1f} {-r:.1f} {r:.1f} {-r * .5523:.1f} {r:.1f} 0C{r:.1f} {r * .5523:.1f} {r * .5523:.1f} {r:.1f} 0 {r:.1f}"
                  f"C{-r * .5523:.1f} {r:.1f} {-r:.1f} {r * .5523:.1f} {-r:.1f} 0C{-r:.1f} {-r * .5523:.1f} {-r * .5523:.1f} {-r:.1f} 0 {-r:.1f}Z")
for side in "lr":
    slot(f"open_{side}", f"lid_{side}", {"type": "clip", "d": "M-80 0L80 0L80 120L-80 120Z", "until": f"rim_{side}"})
    slot(f"white_{side}", f"eye_{side}", shape(fill(ring(R), linear((0, 0), (0, R), (0, "#e9cfa8"), (0.35, "#fdf0d5"), (1, "#fff6e2")))))
    slot(f"pupil_{side}", f"pupil_{side}", shape(fill(ring(16), DARK), fill("M-6 6C-6 8.2 -4.2 10 -2 10C0.2 10 2 8.2 2 6C2 3.8 0.2 2 -2 2C-4.2 2 -6 3.8 -6 6Z", "#8a6a5c")))
    slot(f"rim_{side}", f"eye_{side}", shape(stroke(ring(R), DARK, 5)))
    slot(f"lash_{side}", f"lash_{side}", {"type": "capsule", "width": 8, "color": DARK})
    slot(f"brow_{side}", f"brow_{side}", {"type": "capsule", "width": 8, "color": DARK}, opacity=0)

# --- mouths ----------------------------------------------------------------
TONGUE = "#e4574a"
MOUTHS = {
    "rest": shape(stroke("M-26 0L26 0", DARK, 9)),
    "m": shape(stroke("M-22 1C-10 -1 10 -1 22 1", DARK, 10)),
    "a": shape(fill("M-30 -8C-30 -13 -27 -15 -22 -15C-8 -13 8 -13 22 -15C27 -15 30 -13 30 -8C30 14 18 28 0 28C-18 28 -30 14 -30 -8Z", DARK),
               fill("M-17 19C-10 9 10 9 17 19C12 25 6 27 0 27C-6 27 -12 25 -17 19Z", TONGUE)),
    "e": shape(fill("M-31 -4C-31 -9 -28 -11 -23 -11C-8 -9 8 -9 23 -11C28 -11 31 -9 31 -4C31 8 20 15 0 15C-20 15 -31 8 -31 -4Z", DARK),
               fill("M-22 -6C-8 -4 8 -4 22 -6L20 0C8 2 -8 2 -20 0Z", BONE)),
    "o": shape(fill("M0 -16C9 -16 15 -9 15 1C15 12 9 19 0 19C-9 19 -15 12 -15 1C-15 -9 -9 -16 0 -16Z", DARK)),
    "f": shape(fill("M-25 -3C-10 -7 10 -7 25 -3C22 7 12 10 0 10C-12 10 -22 7 -25 -3Z", DARK),
               fill("M-14 -4C-5 -6 5 -6 14 -4L12 2C5 4 -5 4 -12 2Z", BONE)),
    "smirk": shape(stroke("M-24 6C-6 8 14 6 24 -10", DARK, 9)),
    "frown": shape(stroke("M-24 7C-14 -5 14 -5 24 7", DARK, 9)),
}
slots.append({"id": "mouth", "bone": "mouth", "attachment": "rest"})

# --- leaves ----------------------------------------------------------------
for name, tip, d in LEAVES:
    far = name in ("stem", "up_l", "up_r")
    left = name in ("stem", "up_l", "big_l", "small_l")
    base = local(d, ROOT, tip)
    inner = re.sub(r"(-?[\d.]+) (-?[\d.]+)", lambda g: f"{float(g[1]) + (3 if left else 1.6):.1f} {float(g[2]) + (3 if left else 2):.1f}", d)
    c = point(*ROOT, ROOT, tip)
    long = math.hypot(tip[0] - ROOT[0], tip[1] - ROOT[1]) * K
    rim = "#e9cf58" if left else "#6fb072"
    green = [(0, "#2f8f5b"), (0.55, "#23784d"), (1, "#175b3e")] if far else [(0, "#5db67a"), (0.45, "#35965f"), (1, "#1d6a45")]
    slot(f"leaf_{name}", f"leaf_{name}", shape(fill(base, rim), fill(local(inner, ROOT, tip), radial(c, long, *green))))

# --- clips: what he can do -------------------------------------------------
BLINK_DOWN = R * 1.12


def eyes(t, shut, ease="inout", side="lr", up=0.0):
    """`shut` 0 is unimpressed, 1 is shut; `up` lifts the lid."""
    # The body bone points up, so +x of its children is up the screen and +y is to the right.
    out = {}
    for s in side:
        out[f"lid_{s}"] = {"x": base_x[f"lid_{s}"] - shut * BLINK_DOWN + up}
        out[f"lash_{s}"] = {"x": base_x[f"lash_{s}"] - shut * 16 + up, "angle": 90 + shut * 24, "bend": -48 * shut}
    return {"t": t, "ease": ease, "bones": out}


base_x = {e["id"]: e["x"] for e in bones}
base_y = {e["id"]: e["y"] for e in bones}


def look(t, right=0.0, down=0.0, ease="inout"):
    return {"t": t, "ease": ease, "bones": {f"pupil_{s}": {"x": base_x[f"pupil_{s}"] - down, "y": base_y[f"pupil_{s}"] + right} for s in "lr"}}


def merge(*keys):
    """Keys of the same tick become one."""
    by = {}
    for k in sorted(keys, key=lambda k: k["t"]):
        have = by.setdefault((k["t"], k.get("ease", "linear")), {"t": k["t"], "ease": k.get("ease", "linear")})
        for field, value in k.items():
            if field in ("bones", "slots"):
                for name, pose in value.items():
                    have.setdefault(field, {}).setdefault(name, {}).update(pose)
            elif field not in ("t", "ease"):
                have[field] = value
    return [by[k] for k in sorted(by)]


def bones_at(t, ease="inout", **pose):
    return {"t": t, "ease": ease, "bones": pose}


def slots_at(t, ease="inout", **pose):
    return {"t": t, "ease": ease, "slots": pose}


LONG = {e["id"]: e["length"] for e in bones}
BODY_LONG = LONG["body"]
blink = merge(eyes(0, 0, "in"), eyes(3, 1, "linear"), eyes(5, 1, "out"), eyes(9, 0))
brow = merge(
    eyes(0, 0, "out", "r"), eyes(6, 0, "inout", "r", 9), eyes(34, 0, "inout", "r", 9), eyes(42, 0, "inout", "r"),
    slots_at(0, "linear", brow_r={"opacity": 0}), slots_at(3, "linear", brow_r={"opacity": 1}),
    slots_at(37, "linear", brow_r={"opacity": 1}), slots_at(42, "linear", brow_r={"opacity": 0}),
    bones_at(0, "back", brow_r={"x": base_x["brow_r"] - 8, "angle": 90, "bend": 0}),
    bones_at(8, "inout", brow_r={"x": base_x["brow_r"] + 9, "angle": 60, "bend": 56}),
    bones_at(34, "in", brow_r={"x": base_x["brow_r"] + 9, "angle": 60, "bend": 56}),
    bones_at(42, "inout", brow_r={"x": base_x["brow_r"] - 8, "angle": 90, "bend": 0}))
droop = lambda t, a, ease="inout": bones_at(t, ease, **{
    f"leaf_{n}": {"angle": round(next(e["angle"] for e in bones if e["id"] == f"leaf_{n}") + a * w, 2)}
    for n, w in (("stem", .8), ("up_l", -.7), ("up_r", .7), ("big_l", -1), ("big_r", 1), ("small_l", -.5), ("small_r", .5))})
arms = lambda t, a, ease="inout": bones_at(t, ease, **{
    f"arm_{s}": {"angle": round(next(e["angle"] for e in bones if e["id"] == f"arm_{s}") + a * m, 2)} for s, m in (("l", 1), ("r", -1))})
sigh = merge(
    bones_at(0, "inout", body={"length": BODY_LONG}), bones_at(20, "inout", body={"length": BODY_LONG * 1.06}),
    bones_at(26, "inout", body={"length": BODY_LONG * 1.06}), bones_at(46, "inout", body={"length": BODY_LONG * .945}),
    bones_at(58, "inout", body={"length": BODY_LONG * .945}), bones_at(76, "inout", body={"length": BODY_LONG}),
    droop(0, 0), droop(20, -7), droop(28, -7), droop(48, 9), droop(60, 9), droop(78, 0),
    arms(0, 0), arms(20, 9), arms(27, 9), arms(47, -5), arms(60, -5), arms(76, 0),
    eyes(10, 0), eyes(20, 1), eyes(50, 1), eyes(60, 0),
    slots_at(0, "hold", mouth={"attachment": "rest"}), slots_at(26, "hold", mouth={"attachment": "o"}),
    slots_at(46, "hold", mouth={"attachment": "frown"}), slots_at(66, "hold", mouth={"attachment": "@auto"}))
FALL = LONG["drip"]
FLOOR = (750 - 608) * K - 8  # below the hip
drip = merge(
    bones_at(0, "inout", drip={"length": FALL}), bones_at(64, "in", drip={"length": FALL * 1.75}),
    bones_at(70, "elastic", drip={"length": FALL * 2.05}), bones_at(94, "inout", drip={"length": FALL}),
    {"t": 0, "ease": "hold", "slots": {"drop": {"opacity": 0}}}, {"t": 70, "ease": "hold", "slots": {"drop": {"opacity": 1}}},
    {"t": 80, "ease": "hold", "slots": {"drop": {"opacity": 0}}},
    bones_at(70, "in", drop={"y": base_y["drop"]}), bones_at(80, "inout", drop={"y": FLOOR}),
    bones_at(108, "hold", drop={"y": base_y["drop"]}),   # back up, unseen
    {"t": 0, "ease": "hold", "slots": {"puddle": {"opacity": 0}}}, {"t": 80, "ease": "linear", "slots": {"puddle": {"opacity": 1}}},
    {"t": 92, "ease": "linear", "slots": {"puddle": {"opacity": 1}}}, {"t": 110, "ease": "linear", "slots": {"puddle": {"opacity": 0}}})
breathe = merge(
    bones_at(0, "inout", body={"length": BODY_LONG}), bones_at(24, "inout", body={"length": BODY_LONG * 1.012}),
    bones_at(48, "inout", body={"length": BODY_LONG}), droop(0, 0), droop(26, -1.6), droop(48, 0))

rig = {
    "id": "tomato", "bones": bones, "slots": slots,
    "skins": [{"id": "default", "parts": [{"slot": "mouth", "name": n, "shape": s} for n, s in MOUTHS.items()]}],
    "ik": [{"id": f"leg_{s}", "tip": f"shin_{s}", "length": 2, "bend": -1 if s == "l" else 1, "foot": f"foot_{s}"} for s in "lr"],
    "clips": [{"id": "breathe", "duration": 48, "keys": breathe}, {"id": "blink", "duration": 10, "keys": blink},
              {"id": "brow", "duration": 43, "keys": brow}, {"id": "sigh", "duration": 79, "keys": sigh},
              {"id": "drip", "duration": 111, "keys": drip}],
}
play = lambda clip, start, long: {"clip": clip, "start": start, "duration": long, "mode": "once"}
scene = {
    "bm": 1,
    "canvas": {"width": 960, "height": 760, "fps": 24, "background": radial((480, 350), 640, (0, "#fff6e8"), (1, "#fbe3c4"))},
    "duration": 336,
    "layers": [{"id": "main"}],
    "rigs": [rig],
    "actors": [{
        "id": "tomato", "rig": "tomato", "layer": "main",
        "play": [{"clip": "breathe", "start": 0, "mode": "loop"}, play("blink", 16, 10), play("brow", 66, 43),
                 play("blink", 118, 10), play("sigh", 178, 79), play("drip", 196, 111), play("blink", 306, 10)],
        "say": [{"start": 130, "text": "It moves. So does milk.", "duration": 40}],
        "keys": merge({"t": 0, "ease": "linear", "x": 480, "y": 706, "scale": 1.14},
                      look(34), look(37, right=-13), look(56, right=-13), look(59),
                      look(270), look(273, right=0, down=12), look(294, right=0, down=12), look(297)),
    }],
}

if __name__ == "__main__":
    out = HERE.parent / "examples/tomato.json"
    text = json.dumps(scene, separators=(",", ":"))
    out.write_text(text + "\n")
