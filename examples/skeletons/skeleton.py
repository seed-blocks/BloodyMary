"""Draw the skeleton and write his rig: `python3 skeleton.py` makes skeleton.json.

One beat is 15 ticks (120 beats a minute at 30 fps) and the dance is 8 beats long.
Another tempo: play the clip with a `speed`.
"""
import json
from math import cos, exp, pi, sin, radians
from pathlib import Path

HERE = Path(__file__).parent
BEAT = 15
BEATS = 8
STEP = 3            # ticks between two keys of the trunk and the arms

HIP = 249           # height of the hips over the ground
THIGH = SHIN = 116
ANKLE = 22
SPINE, CHEST, NECK, HEAD = 60, 126, 34, 214
UPPER, FORE, HAND = 112, 106, 36

PALETTE = {
    "bone": "#f4dfb9", "lit": "#fff4dc", "shade": "#b9a382", "deep": "#7d775f",
    "gap": "#06201f", "hollow": "#082c2b", "glint": "#fff4dc",
    "gold": "#c99a4e", "gold_lit": "#efcf86", "gold_shade": "#8a6636",
}


# --- drawing -----------------------------------------------------------------

def n(v):
    return f"{v:.1f}".rstrip("0").rstrip(".")


def smooth(points, tension=0.17, closed=True):
    """A soft outline through the points."""
    p = points
    c = len(p)
    at = (lambda i: p[i % c]) if closed else (lambda i: p[max(0, min(c - 1, i))])
    d = f"M{n(p[0][0])} {n(p[0][1])}"
    for i in range(c if closed else c - 1):
        a, b, e, f = at(i - 1), at(i), at(i + 1), at(i + 2)
        d += "C" + " ".join(n(v) for v in (
            b[0] + (e[0] - a[0]) * tension, b[1] + (e[1] - a[1]) * tension,
            e[0] - (f[0] - b[0]) * tension, e[1] - (f[1] - b[1]) * tension, *e))
    return d + ("Z" if closed else "")


def both(half):
    """The right half of an outline, from top to bottom, with its mirror image."""
    return half + [(-x, y) for x, y in reversed(half) if abs(x) > 0.01]


def flip(points):
    return [(x, -y) for x, y in points]


def oval(x, y, rx, ry, turn=0):
    t = radians(turn)
    return smooth([(x + rx * cos(a) * cos(t) - ry * sin(a) * sin(t), y + rx * cos(a) * sin(t) + ry * sin(a) * cos(t))
                   for a in (i * pi / 4 for i in range(8))], 0.1381 * 1.28)


def solid(color):
    return {"type": "solid", "color": color}


def fade(x1, y1, x2, y2, *stops):
    return {"type": "linear", "x1": x1, "y1": y1, "x2": x2, "y2": y2,
            "stops": [{"at": a, "color": c} for a, c in stops]}


def cut(d, paint, gap=5.5):
    """A piece of cut paper: the dark seam around it, then the piece."""
    return [{"d": d, "stroke": solid("$gap"), "stroke_width": gap * 2, "join": "round", "cap": "round"},
            {"d": d, "fill": paint}]


def line(d, color, width):
    return {"d": d, "stroke": solid(color), "stroke_width": width, "cap": "round", "join": "round"}


def shape(parts, **more):
    return {"type": "shape", **more, "parts": parts}


def upright(parts):
    """Art drawn as it is seen, for a bone that points up."""
    return shape(parts, rotation=90)


def hanging(parts):
    """The same for a bone that points down."""
    return shape(parts, rotation=-90)


def bone(length, width, knob, far, moon):
    """A long bone along x: a round head at the near end, two knuckles at the far one. `moon` is 1 when y < 0 is the lit side."""
    w, k = width / 2, knob / 2
    top = [(-k * .75, -k * .35), (0, -k * .95), (k * .9, -k * .62), (length * .24, -w), (length * .5, -w * .86),
           (length * .76, -w), (length - far * .55, -far * .46), (length + far * .05, -far * .56), (length + far * .34, -far * .3),
           (length + far * .24, 0)]
    paint = fade(0, -width * .7 * moon, 0, width * .8 * moon, (0, "$lit"), (.42, "$bone"), (1, "$shade"))
    return cut(smooth(top + flip(list(reversed(top[:-1])))), paint)


def skull():
    half = [(0, -214), (52, -207), (94, -172), (108, -122), (98, -80), (84, -56), (74, -36), (54, -26), (47, -4), (24, 2), (0, 3)]
    d = smooth(both(half))
    parts = cut(d, {"type": "radial", "cx": -34, "cy": -150, "r": 190,
                    "stops": [{"at": 0, "color": "$lit"}, {"at": .46, "color": "$bone"}, {"at": 1, "color": "$shade"}]}, 8)
    # A soft second tone down the side that the moon does not reach.
    parts.append({"d": smooth([(70, -192), (101, -150), (105, -112), (94, -76), (80, -52), (70, -36), (60, -36), (66, -62), (80, -92), (86, -130), (80, -166)]),
                  "fill": solid("#8f846866")})
    # Cheek bones.
    for s in (-1, 1):
        parts.append({"d": smooth([(s * 40, -52), (s * 62, -58), (s * 82, -66), (s * 74, -48), (s * 56, -38)]), "fill": solid("#8f846855")})
    # A crack from a hard life.
    parts.append(line("M36 -207L30 -190L42 -180L34 -164", "$deep", 5))
    # The nose: a heart upside down.
    parts.append({"d": smooth([(0, -76), (11, -62), (15, -50), (8, -44), (0, -51), (-8, -44), (-15, -50), (-11, -62)]), "fill": solid("$gap")})
    # Upper teeth.
    for i in range(-2, 3):
        x = i * 17.5
        parts += [{"d": f"M{n(x-8)} -20Q{n(x-9)} -25 {n(x-4)} -25H{n(x+4)}Q{n(x+9)} -25 {n(x+8)} -20L{n(x+7)} 1Q{n(x)} 8 {n(x-7)} 1Z", "fill": solid("$lit"),
                   "stroke": solid("$gap"), "stroke_width": 4, "join": "round"}]
    return parts


def jaw():
    d = smooth([(66, -46), (74, -40), (68, -8), (52, 22), (28, 36), (0, 38), (-28, 36), (-52, 22), (-68, -8), (-74, -40), (-66, -46),
                (-50, -20), (-34, -4), (0, 0), (34, -4), (50, -20)], .15)
    parts = [{"d": smooth([(-58, -52), (58, -52), (54, -8), (34, 10), (-34, 10), (-54, -8)]), "fill": solid("$gap")}]
    parts += cut(d, fade(-60, -10, 60, 30, (0, "$lit"), (.4, "$bone"), (1, "$shade")), 8)
    for i in range(-1, 3):
        x = i * 18 - 9
        parts.append({"d": f"M{n(x-7)} 6L{n(x-7)} -13Q{n(x)} -19 {n(x+7)} -13L{n(x+7)} 6Z", "fill": solid("$lit"),
                      "stroke": solid("$gap"), "stroke_width": 4, "join": "round"})
    parts.append(line("M-10 27Q0 31 10 27", "$deep", 4))
    return parts


def sockets(kind):
    parts = []
    for s in (-1, 1):
        if kind == "happy":
            parts.append({"d": smooth([(s * 14, -84), (s * 24, -108), (s * 46, -118), (s * 68, -106), (s * 78, -82),
                                       (s * 66, -82), (s * 46, -96), (s * 26, -84)]), "fill": solid("$gap")})
        elif kind == "angry":
            parts.append({"d": smooth([(s * 12, -84), (s * 18, -98), (s * 46, -116), (s * 76, -128), (s * 82, -104), (s * 68, -72), (s * 42, -66), (s * 20, -72)]),
                          "fill": solid("$gap")})
        else:
            parts.append({"d": oval(s * 46, -98, 33, 35, s * 12), "fill": solid("$gap")})
            parts.append({"d": oval(s * 46, -93, 25, 26, s * 12), "fill": solid("$hollow")})
    return parts


def pupils():
    parts = []
    for s in (-1, 1):
        parts.append({"d": oval(s * 46, -96, 12.5, 13.5), "fill": solid("$glint")})
    return parts


def brow(s):
    """The ridge over an eye: in the colour of the skull, so that it can sink over the eye like a lid."""
    ridge = smooth([(s * -36, 4), (s * -30, -16), (s * 4, -27), (s * 38, -17), (s * 44, 6), (s * 24, 4), (s * 2, 0), (s * -20, 4)])
    edge = smooth([(s * -36, 5), (s * -20, 5), (s * 2, 1), (s * 24, 5), (s * 44, 7)], closed=False)
    return [{"d": ridge, "fill": fade(0, -28, 0, 6, (0, "#fbebcb00"), (.35, "#f9e8c7"), (1, "#efd9b0"))}, line(edge, "$gap", 6.5)]


def ribs():
    """Four pairs of ribs on a breast bone, over the dark inside."""
    parts = [{"d": smooth(both([(0, -126), (50, -120), (82, -94), (92, -58), (80, -24), (50, -2), (0, -16)])), "fill": solid("$hollow")}]
    rows = [(-98, 76, -8), (-71, 92, 2), (-43, 92, 9), (-15, 74, 12)]
    curves = []
    for y, w, sag in rows:
        for s in (-1, 1):
            curves.append((s, f"M{s*6} {y}C{n(s*w*.45)} {n(y+sag+8)} {n(s*w*.98)} {n(y+sag+4)} {n(s*w)} {n(y-20)}"))
    parts += [line(d, "$gap", 28) for _, d in curves]
    for s, d in curves:
        parts.append(line(d, "$bone" if s < 0 else "#dcc59d", 17))
    for s, d in curves:
        if s < 0:
            parts.append(line(d, "$lit", 5))
    # Collar bones and breast bone.
    for s in (-1, 1):
        d = f"M{s*4} -120C{s*28} -132 {s*54} -116 {s*82} -118"
        parts += [line(d, "$gap", 28), line(d, "$bone" if s < 0 else "#dcc59d", 15)]
    parts += cut(smooth(both([(0, -132), (16, -126), (14, -108), (11, -66), (12, -20), (7, 2), (0, 8)])), fade(-14, 0, 14, 0, (0, "$lit"), (.5, "$bone"), (1, "$shade")), 6)
    return parts


def pelvis():
    half = [(0, -20), (16, -24), (40, -40), (66, -36), (72, -14), (58, 6), (40, 16), (30, 34), (12, 38), (0, 30)]
    parts = cut(smooth(both(half)), fade(-60, -30, 66, 30, (0, "$lit"), (.35, "$bone"), (1, "$shade")), 7)
    for s in (-1, 1):
        parts.append({"d": oval(s * 19, 16, 8.5, 10, s * 20), "fill": solid("$gap")})
        parts.append({"d": smooth([(s * 24, -16), (s * 44, -26), (s * 58, -22), (s * 54, -8), (s * 36, 2)]), "fill": solid("#8f846866")})
    parts.append(line("M0 -12V12", "$deep", 5))
    return parts


def vertebrae(count, size, width):
    parts = []
    for i in range(count):
        x = (i + .5) * size
        parts += cut(smooth([(x - size * .36, -width * .34), (x, -width * .5), (x + size * .36, -width * .34),
                             (x + size * .36, width * .34), (x, width * .5), (x - size * .36, width * .34)]),
                     fade(0, -width / 2, 0, width / 2, (0, "$lit"), (.45, "$bone"), (1, "$shade")), 5)
    return parts


FINGERS = {
    # angle at the palm, length, and how far the last joint folds
    "open": [(-58, 30, 20), (-27, 42, 8), (-6, 47, 0), (14, 44, -6), (36, 36, -14)],
    "claw": [(-66, 26, 58), (-34, 38, 62), (-10, 42, 58), (12, 40, 54), (34, 32, 50)],
    "loose": [(-44, 26, 26), (-16, 38, 24), (-2, 42, 22), (11, 40, 20), (25, 33, 18)],
}


def hand(kind, s):
    """Along x from the wrist. `s` puts the thumb on y < 0 (1) or y > 0 (-1)."""
    fingers = []
    for k, (a, l, fold) in enumerate(FINGERS[kind]):
        x, y = (8, -11) if k == 0 else (25, -13 + (k - 1) * 8.8)
        t = radians(a)
        kx, ky = x + l * .56 * cos(t), y + l * .56 * sin(t)
        t2 = radians(a + fold)
        fingers.append(f"M{n(x)} {n(y*s)}L{n(kx)} {n(ky*s)}L{n(kx+l*.5*cos(t2))} {n((ky+l*.5*sin(t2))*s)}")
    palm = [(-4, -9), (8, -15), (22, -18), (31, -12), (33, 2), (30, 16), (16, 17), (2, 11)]
    if s < 0:
        palm = flip(palm)
    parts = [line(d, "$gap", 23) for d in fingers] + cut(smooth(palm), solid("$bone"), 6)
    parts += [line(d, "$bone", 11.5) for d in fingers]
    for d in fingers:  # knuckles
        x, y = d.split("L")[1].split(" ")
        parts.append({"d": oval(float(x), float(y), 7.4, 7.4), "fill": solid("$lit")})
    return parts


def foot(s):
    """Heel to toes along x, with the sole on y > 0 (1) or y < 0 (-1)."""
    def at(p):
        return p if s > 0 else flip(p)
    toes = []
    for y0, x1, y1 in ((-7, 64, 6), (0, 70, 13), (7, 66, 17)):
        a, b, c = at([(14, y0), (44, (y0 + y1) / 2 - 2), (x1, y1)])
        toes.append(f"M{n(a[0])} {n(a[1])}L{n(b[0])} {n(b[1])}L{n(c[0])} {n(c[1])}")
    parts = [line(d, "$gap", 24) for d in toes]
    heel = at([(-20, 6), (-14, -8), (2, -14), (20, -12), (28, 2), (18, 14), (-4, 21), (-18, 20)])
    parts += cut(smooth(heel), fade(0, -14 * s, 0, 22 * s, (0, "$lit"), (.5, "$bone"), (1, "$shade")), 6)
    for d, c in zip(toes, ("$bone", "$bone", "$lit")):
        parts.append(line(d, c, 12))
    return parts


def crown():
    d = ("M-62 6Q-66 -28 -78 -62Q-52 -44 -40 -34Q-28 -58 0 -88Q28 -58 40 -34Q52 -44 78 -62Q66 -28 62 6Q0 22 -62 6Z")
    parts = cut(d, fade(-70, -40, 74, 10, (0, "$gold_lit"), (.45, "$gold"), (1, "$gold_shade")), 7)
    parts.append(line("M-58 -8Q0 8 58 -8", "$gold_shade", 6))
    for x, y in ((-79, -66), (0, -92), (79, -66)):
        parts += cut(oval(x, y, 9, 9), solid("$gold_lit"), 5)
    return parts


# --- the rig -----------------------------------------------------------------

def rig():
    bones = [
        {"id": "ground", "length": 0},
        {"id": "hip", "y": -HIP, "length": 0},
        {"id": "spine", "parent": "hip", "y": -12, "length": SPINE, "angle": -90},
        {"id": "chest", "parent": "spine", "length": CHEST},
        {"id": "neck", "parent": "chest", "length": NECK},
        {"id": "head", "parent": "neck", "length": HEAD},
        {"id": "jaw", "parent": "head", "x": -HEAD - 4, "length": 30, "angle": 180},
        {"id": "pupils", "parent": "head", "x": -HEAD, "length": 0},
        {"id": "brow_l", "parent": "head", "x": -HEAD + 124, "y": -47, "length": 0},
        {"id": "brow_r", "parent": "head", "x": -HEAD + 124, "y": 47, "length": 0},
        {"id": "crown", "parent": "head", "x": -16, "y": 8, "length": 60, "angle": 7},
    ]
    for side, s in (("l", -1), ("r", 1)):
        bones += [
            {"id": f"upper_{side}", "parent": "chest", "x": -8, "y": s * 82, "length": UPPER, "angle": s * 160},
            {"id": f"fore_{side}", "parent": f"upper_{side}", "length": FORE, "angle": -s * 14,
             "limit": {"min": 0, "max": 145} if s < 0 else {"min": -145, "max": 0}},
            {"id": f"hand_{side}", "parent": f"fore_{side}", "length": HAND, "angle": 0},
            {"id": f"thigh_{side}", "parent": "hip", "x": s * 38, "y": 8, "length": THIGH, "angle": 90},
            {"id": f"shin_{side}", "parent": f"thigh_{side}", "length": SHIN, "angle": 0},
            {"id": f"foot_{side}", "parent": f"shin_{side}", "length": 50, "angle": -90 * s},
        ]
    slots = []

    def slot(name, on, art, **more):
        slots.append({"id": name, "bone": on, **more, "shape": art} if art else {"id": name, "bone": on, **more})

    slot("shadow", "ground", shape([{"d": oval(0, 0, 150, 150), "fill": {"type": "radial", "cx": 0, "cy": 0, "r": 150,
         "stops": [{"at": 0, "color": "#021212d0"}, {"at": .6, "color": "#021212a0"}, {"at": 1, "color": "#02121200"}]}}], y=4, scale_y=.17))
    for side, s in (("l", -1), ("r", 1)):
        slot(f"foot_{side}", f"foot_{side}", shape(foot(s)))
        slot(f"shin_{side}", f"shin_{side}", shape(bone(SHIN - 8, 17, 34, 27, -1)))
        slot(f"thigh_{side}", f"thigh_{side}", shape(bone(THIGH - 6, 19, 32, 36, -1)))
    slot("spine", "spine", shape(vertebrae(3, SPINE / 3 + 2, 34)))
    slot("pelvis", "hip", shape(pelvis()))
    slot("neck", "neck", shape(vertebrae(2, 19, 28), x=-6))
    slot("ribs", "chest", upright(ribs()))
    for side, s in (("l", -1), ("r", 1)):
        slot(f"upper_{side}", f"upper_{side}", shape(bone(UPPER - 4, 16, 32, 29, -s)))
        slot(f"fore_{side}", f"fore_{side}", shape(bone(FORE - 2, 14, 27, 23, -s)))
        slot(f"hand_{side}", f"hand_{side}", None, attachment="loose")
    slot("jaw", "jaw", hanging(jaw()))
    slot("skull", "head", upright(skull()))
    slot("sockets", "head", None, attachment="open")
    slot("pupils", "pupils", upright(pupils()))
    slot("brow_l", "brow_l", upright(brow(-1)))
    slot("brow_r", "brow_r", upright(brow(1)))
    slot("crown", "crown", upright(crown()))
    parts = [{"slot": "sockets", "name": k, "shape": upright(sockets(k))} for k in ("open", "happy", "angry")]
    for side, s in (("l", -1), ("r", 1)):
        # Thumbs towards the head when the arms are up.
        parts += [{"slot": f"hand_{side}", "name": k, "shape": shape(hand(k, -s), scale_x=1.22, scale_y=1.22)} for k in FINGERS]
    return {
        "id": "skeleton",
        "bones": bones,
        "slots": slots,
        "skins": [{"id": "default", "parts": parts}],
        "ik": [{"id": f"leg_{side}", "tip": f"shin_{side}", "length": 2, "bend": s, "foot": f"foot_{side}"} for side, s in (("l", 1), ("r", -1))]
              + [{"id": f"arm_{side}", "tip": f"fore_{side}", "length": 2, "bend": s} for side, s in (("l", -1), ("r", 1))],
        "roles": {"hip": "hip", "spine": "spine", "chest": "chest", "neck": "neck", "head": "head", "hand_f": "arm_r", "hand_b": "arm_l", "foot_f": "leg_r", "foot_b": "leg_l"},
        "palette": PALETTE,
        "clips": [dance(), roar()],
    }


# --- movement ----------------------------------------------------------------

def arrive(track, b, move=.78, ring=.2):
    """The value at beat `b`: each pose is reached on its beat, a little too far, and settles."""
    b %= BEATS
    k = max((i for i, (at, _) in enumerate(track) if at <= b), default=-1)
    at, v = track[k] if k >= 0 else (track[-1][0] - BEATS, track[-1][1])
    last = track[k - 1][1] if k > 0 else track[k - 1 if k == 0 else -2][1]
    nxt, to = track[k + 1] if k + 1 < len(track) else (track[0][0] + BEATS, track[0][1])
    since, left = b - at, nxt - b
    go = min(move, nxt - at)
    settle = ring * (v - last) * exp(-5.5 * since) * sin(since * 2 * pi * 1.15)
    u = 1 - left / go if left < go else 0
    u = u * u * (3 - 2 * u)
    return v + settle * (1 - u) + (to - v) * u


def arm(side, lift, elbow, wrist):
    """`lift` 0 hangs, 90 is level and 180 points up; an elbow only folds towards the head."""
    s = -1 if side == "l" else 1
    return {f"upper_{side}": {"angle": r1(s * (180 - lift))}, f"fore_{side}": {"angle": r1(-s * max(0, elbow))},
            f"hand_{side}": {"angle": r1(-s * wrist)}}


def trunk(pelvis, chest, head):
    """Three tilts against the ground, clockwise, made from the joints between them."""
    return {"hip": {"angle": r1(pelvis)}, "spine": {"angle": r1(-90 + (chest - pelvis) * .6)}, "chest": {"angle": r1((chest - pelvis) * .4)},
            "neck": {"angle": r1((head - chest) * .4)}, "head": {"angle": r1((head - chest) * .6)}}


def r1(v):
    return round(v, 1) + 0.0


def merge(*parts):
    out = {}
    for p in parts:
        for k, v in p.items():
            out.setdefault(k, {}).update(v)
    return out


# Beats 0 to 3: the hips go right, left, right, left and the arms answer. Beats 4 to 7: knee up, squat, other knee up, squat.
HIPS = [(0, 46), (1, -46), (2, 46), (3, -46), (4, 36), (5, 0), (6, -36), (7, 0)]
DIP = [(0, 15), (.5, 3), (1, 15), (1.5, 3), (2, 15), (2.5, 3), (3, 15), (3.5, 5), (4, 5), (4.45, 8), (5, 46), (5.5, 20), (6, 5), (6.45, 8), (7, 50), (7.5, 14)]
TILT = [(0, -14), (1, 14), (2, -14), (3, 14), (4, 9), (5, 0), (6, -9), (7, 0)]
SHOULDERS = [(0, 9), (1, -9), (2, 9), (3, -9), (4, -6), (5, 0), (6, 6), (7, 0)]
NOD = [(0, 12), (1, -12), (2, 12), (3, -12), (4, -10), (5, 2), (6, 10), (7, -2)]
LIFT_L = [(0, 137), (1, 22), (2, 137), (3, 22), (4, 148), (5, 86), (6, 148), (7, 28)]
LIFT_R = [(0, 22), (1, 137), (2, 22), (3, 137), (4, 148), (5, 86), (6, 148), (7, 28)]
ELBOW_L = [(0, 34), (1, 16), (2, 34), (3, 16), (4, 12), (5, 90), (6, 12), (7, 20)]
ELBOW_R = [(0, 16), (1, 34), (2, 16), (3, 34), (4, 12), (5, 90), (6, 12), (7, 20)]
WRIST_L = [(0, 24), (1, -20), (2, 24), (3, -20), (4, -14), (5, 30), (6, -14), (7, 34)]
WRIST_R = [(0, -20), (1, 24), (2, -20), (3, 24), (4, -14), (5, 30), (6, -14), (7, 34)]
JAW = [(0, 30), (.45, 0), (1, 30), (1.45, 0), (2, 30), (2.45, 0), (3, 30), (3.45, 0), (4, 20), (4.45, 2), (5, 44), (5.6, 0), (6, 20), (6.45, 2), (7, 46), (7.6, 0)]
HOP = [(0, 0), (6.35, 0), (6.72, 42), (7.05, 0)]                       # his head leaves his neck for a moment
CROWN = [(0, 0), (.3, 9), (.6, 0), (1, 0), (1.3, 9), (1.6, 0), (2, 0), (2.3, 9), (2.6, 0), (3, 0), (3.3, 9), (3.6, 0), (4, 0), (4.3, 9), (4.6, 0),
         (5, 0), (5.3, 16), (5.7, 0), (6.5, 0), (6.9, 54), (7.3, 0)]


def foot_keys(side):
    """Feet stand still on the ground or are in the air, never between."""
    s = -1 if side == "l" else 1
    rest = 180 if side == "l" else 0
    down, tap = (66, -ANKLE, 0), (48, -ANKLE - 13, 22)
    free = [0, 2] if side == "l" else [1, 3]          # beats on which this foot only taps
    high = 4 if side == "l" else 6                    # the beat of its knee
    keys = []

    def key(beat, pose, ease):
        x, y, turn = pose
        keys.append({"t": round(beat * BEAT), "ease": ease, "ik": {f"leg_{side}": {
            "x": s * x, "y": y, "rotation": rest + s * turn, "space": "actor", "mix": 1}}})

    def over(a, b):
        return ((a[0] + b[0]) / 2, min(a[1], b[1]) - 24, max(a[2], b[2]) + 4)

    for b in free:
        if b > 0:
            key(b - .5, down, "out")
            key(b - .25, over(down, tap), "in")
        key(b, tap, "linear")
        key(b + .5, tap, "out")
        key(b + .75, over(tap, down), "in")
        key(b + 1, down, "linear")
    key(high - .55, down, "inout")
    key(high, (92, -ANKLE - 104, 26), "inout")
    key(high + .35, (90, -ANKLE - 98, 24), "in")
    key(high + 1, down, "linear")
    if side == "l":                                    # beat 8 is beat 0
        key(7.5, down, "out")
        key(7.75, over(down, tap), "in")
        key(8, tap, "linear")
    else:
        key(0, down, "linear")
        key(8, down, "linear")
    return sorted(keys, key=lambda k: k["t"])


def dance():
    keys = []
    for t in range(0, BEATS * BEAT + 1, STEP):
        b = t / BEAT
        keys.append({"t": t, "ease": "auto", "bones": merge(
            trunk(arrive(TILT, b + .05), arrive(SHOULDERS, b - .1), arrive(NOD, b - .3)),
            {"hip": {"x": r1(arrive(HIPS, b + .05)), "y": r1(-HIP + max(0, arrive(DIP, b, .5)))}},
            arm("l", arrive(LIFT_L, b - .06), arrive(ELBOW_L, b - .16), arrive(WRIST_L, b - .3)),
            arm("r", arrive(LIFT_R, b - .06), arrive(ELBOW_R, b - .16), arrive(WRIST_R, b - .3)),
            {"head": {"x": r1(max(0, arrive(HOP, b, .4, 0)))}, "crown": {"x": r1(-16 + max(0, arrive(CROWN, b, .3, 0)))},
             "jaw": {"x": r1(-HEAD - 4 - max(0, arrive(JAW, b, .3, 0)))}},
            {"ground": {"x": r1(arrive(HIPS, b) * .7)}},
            {"brow_l": {"x": r1(-HEAD + 124 + arrive(JAW, b, .3, 0) * .35)}, "brow_r": {"x": r1(-HEAD + 124 + arrive(JAW, b, .3, 0) * .35)}},
        )})
    for t, eyes, l, r in ((0, "open", "claw", "loose"), (1, "open", "loose", "claw"), (2, "open", "claw", "loose"), (3, "open", "loose", "claw"),
                          (4, "open", "open", "open"), (5, "happy", "claw", "claw"), (6, "open", "open", "open"), (7, "happy", "open", "open")):
        keys.append({"t": round(max(0, t - .3) * BEAT), "slots": {"hand_l": {"attachment": l}, "hand_r": {"attachment": r}}})
        keys.append({"t": t * BEAT, "ease": "hold", "slots": {"sockets": {"attachment": eyes}, "pupils": {"opacity": 0 if eyes == "happy" else 1}}})
    keys += foot_keys("l") + foot_keys("r")
    return {"id": "dance", "duration": BEATS * BEAT, "keys": sorted(keys, key=lambda k: k["t"])}


def roar():
    """He grows, opens everything he has, and then loses interest."""
    keys = []

    def key(t, ease, tilt, dip, lift, elbow, wrist, mouth, brow, head=0, **more):
        keys.append({"t": t, "ease": ease, **more, "bones": merge(
            trunk(tilt * .4, tilt, tilt + head), {"hip": {"x": 0, "y": -HIP + dip}}, arm("l", lift, elbow, wrist), arm("r", lift, elbow, wrist),
            {"jaw": {"x": -HEAD - 4 - mouth}, "head": {"x": 0}, "crown": {"x": -16 + mouth * .2}, "ground": {"x": 0},
             "brow_l": {"x": -HEAD + 124 + brow, "angle": 20 if brow < 0 else 0}, "brow_r": {"x": -HEAD + 124 + brow, "angle": -20 if brow < 0 else 0}})})

    wild = {"sockets": {"attachment": "angry"}, "hand_l": {"attachment": "claw"}, "hand_r": {"attachment": "claw"}}
    calm = {"sockets": {"attachment": "open"}, "hand_l": {"attachment": "loose"}, "hand_r": {"attachment": "loose"}}
    key(0, "expo", 9, 52, 70, 88, 20, 14, -8, 6, slots=wild)
    key(8, "inout", -9, 3, 122, 52, -14, 66, -8, -7)
    for i, t in enumerate(range(11, 21, 3)):           # it shakes him
        key(t, "inout", -3 if i % 2 else -11, 7, 120 + (i % 2) * 8, 52, -16 + (i % 2) * 22, 60 + (i % 2) * 8, -8, 3 if i % 2 else -9)
    key(23, "inout", 0, 8, 112, 60, 0, 40, -4)
    key(28, "out", 0, 20, 24, 16, 30, 0, 10, 8, slots=calm)
    key(40, "linear", 0, 15, 22, 14, 24, 0, 10, 8)
    # The last thing that he does is to take his weight off one foot, and with that the dance can begin.
    for t, x, y, turn, ease in ((0, 66, ANKLE, 0, "linear"), (22, 66, ANKLE, 0, "out"), (25, 57, ANKLE + 32, 26, "in"), (28, 48, ANKLE + 13, 22, "linear")):
        keys.append({"t": t, "ease": ease, "ik": {"leg_l": {"x": -x, "y": -y, "rotation": 180 - turn, "space": "actor", "mix": 1}}})
    keys.append({"t": 0, "ik": {"leg_r": {"x": 66, "y": -ANKLE, "rotation": 0, "space": "actor", "mix": 1}}})
    return {"id": "roar", "duration": 40, "keys": sorted(keys, key=lambda k: k["t"])}


if __name__ == "__main__":
    pack = {"about": "A skeleton in a crown who would rather dance than fight. Clips: `dance`, 8 beats of 15 ticks, and `roar`, 40 ticks.",
            "rigs": [rig()]}
    (HERE / "skeleton.json").write_text(json.dumps(pack, indent=1, ensure_ascii=False) + "\n")
