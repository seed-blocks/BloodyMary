#!/usr/bin/env python3
"""EMBERFALL: writes the scene file of a short film for `bm`.

    python3 examples/emberfall/make.py out/emberfall.json
    bm render out/emberfall.json -o out/emberfall.mp4

Everything on screen is in that one file: vector shapes, bones, keys and particles. There are no
image or font files. This script only decides where things are; `bm` does all posing, inverse
kinematics, mesh skinning, particles, filters and drawing. Needs numpy and scipy.
"""
import json
import math
import random
import sys

import numpy as np
from scipy.spatial import Delaunay

W, H, FPS, END = 1920, 1080, 30, 1155
G = 900.0          # the ground line
TX = 2640.0        # where the titan stands
RISE, DRAW, SLAM, LEAP, CUT, BURST, DAWN = 300, 418, 532, 612, 700, 806, 912
rnd = random.Random(7)

# ---- small maths ----


def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def mix(a, b, k): return a + (b - a) * k
def smooth(k): k = clamp(k); return k * k * (3 - 2 * k)
def ramp(t, a, b): return smooth((t - a) / (b - a))
def out3(k): return 1 - (1 - clamp(k)) ** 3
def rot(x, y, deg):
    c, s = math.cos(math.radians(deg)), math.sin(math.radians(deg))
    return x * c - y * s, x * s + y * c


def track(t, keys):
    """Keys are (tick, value[, shape]); the shape belongs to the stretch that follows."""
    if t <= keys[0][0]: return keys[0][1]
    for a, b in zip(keys, keys[1:]):
        if t < b[0]:
            k = (t - a[0]) / (b[0] - a[0])
            how = a[2] if len(a) > 2 else "s"
            k = {"s": smooth(k), "l": k, "o": out3(k), "i": k ** 3, "h": 0.0}[how]
            return mix(a[1], b[1], k)
    return keys[-1][1]


def wobble(t, seed, speed):
    return (math.sin(t * speed + seed * 7.1) + 0.6 * math.sin(t * speed * 2.17 + seed * 3.3)
            + 0.3 * math.sin(t * speed * 4.9 + seed * 1.7)) / 1.9


def hexed(c): return "#%02x%02x%02x" % tuple(int(clamp(v, 0, 255)) for v in c)
def rgb(s): return tuple(int(s[i:i + 2], 16) for i in (1, 3, 5))
def blend(a, b, k): return hexed([mix(p, q, clamp(k)) for p, q in zip(rgb(a), rgb(b))])
def alpha(c, a): return c + "%02x" % int(clamp(a) * 255)


# ---- scene parts ----

def solid(c): return {"type": "solid", "color": c}
def linear(x1, y1, x2, y2, *stops):
    return {"type": "linear", "x1": x1, "y1": y1, "x2": x2, "y2": y2, "stops": [{"at": a, "color": c} for a, c in stops]}
def radial(cx, cy, r, *stops):
    return {"type": "radial", "cx": cx, "cy": cy, "r": r, "stops": [{"at": a, "color": c} for a, c in stops]}
def fill(d, paint): return {"d": d, "fill": paint if isinstance(paint, dict) else solid(paint)}
def line(d, c, w): return {"d": d, "stroke": c if isinstance(c, dict) else solid(c), "stroke_width": w}
def poly(pts): return "M" + "L".join("%.1f %.1f" % (x, y) for x, y in pts) + "Z"
def circle(x, y, r): return f"M{x - r:.1f} {y:.1f}a{r:.1f} {r:.1f} 0 1 0 {2 * r:.1f} 0a{r:.1f} {r:.1f} 0 1 0 {-2 * r:.1f} 0Z"
def rect(x, y, w, h): return f"M{x} {y}h{w}v{h}h{-w}Z"
def shape(parts, **more): return {"type": "shape", "parts": parts, **more}


rigs, actors, effects = [], [], []


def rig(id, bones, slots, **more):
    """Slots are (id, bone, attachment[, extra]); each shows its one attachment."""
    rigs.append({"id": id, "bones": bones,
                 "slots": [{"id": s[0], "bone": s[1], "attachment": "a", **(s[3] if len(s) > 3 else {})} for s in slots],
                 "skins": [{"id": "default", "parts": [{"slot": s[0], "name": "a", "shape": s[2]} for s in slots]}], **more})


def prop(id, parts, **slot): rig(id, [{"id": "b"}], [("s", "b", shape(parts), slot)])


def thin(values, eps):
    """The ticks that straight lines between keys cannot do without."""
    keep = [0]
    i = 0
    n = len(values)
    while i < n - 1:
        j = min(i + 40, n - 1)
        while j > i + 1:
            a, b = values[i], values[j]
            if all(abs(values[m] - mix(a, b, (m - i) / (j - i))) <= eps for m in range(i + 1, j)): break
            j -= 1
        keep.append(j)
        i = j
    if len(keep) == 2 and abs(values[0] - values[-1]) <= eps: keep = [0]
    return keep


def keys_of(tracks, start=0):
    """Sparse keys from a value for each tick. A name is `x`, `bone.hip.angle`, `ik.hand.x`, ..."""
    at = {}
    for name, values in tracks.items():
        path = name.split(".")
        eps = {"opacity": 0.002, "scale": 0.0004}.get(path[-1], 0.04)
        if path[-1] == "angle" or path[-1] == "rotation": values = list(np.degrees(np.unwrap(np.radians(values)))); eps = 0.05
        for i in thin(values, eps):
            k = at.setdefault(start + i, {"t": start + i, "turn": "exact"})
            v = round(float(values[i]), 4)
            if len(path) == 1: k[name] = v
            else: k.setdefault({"bone": "bones", "ik": "ik", "slot": "slots"}[path[0]], {}).setdefault(path[1], {})[path[2]] = v
    return [at[t] for t in sorted(at)]


def shows(*spans):
    """Keys that show an actor only during `spans`."""
    keys = {} if spans and spans[0][0] == 0 else {0: False}
    for a, b in spans:
        keys[a] = True
        if b < END: keys[b] = False
    return [{"t": t, "visible": v} for t, v in sorted(keys.items())]


def actor(id, rig, layer, keys=(), **more): actors.append({"id": id, "rig": rig, "layer": layer, "keys": list(keys), **more})
def still(id, rig, layer, x, y, scale=1.0, **more): actor(id, rig, layer, [{"t": 0, "x": x, "y": y, "scale": scale}], **more)


# ---- camera ----
# Every shot is worked out here for each tick, shakes included, so that backdrops can answer it.

def shot(t):
    """x, y, zoom, roll, and how much the hand that holds the camera moves."""
    if t < 150: return track(t, [(0, 900), (150, 1010)]), track(t, [(0, -330), (128, 505), (150, 520)]), track(t, [(0, .9), (150, 1.04)]), 0, .4
    if t < 292: return hero_x(t) + track(t, [(150, 40), (292, 95)]), track(t, [(150, 745), (292, 765)]), track(t, [(150, 1.95), (292, 2.35)]), 0, 1.2
    if t < DRAW: return track(t, [(292, 1720), (DRAW, 2010)]), track(t, [(292, 520), (345, 440), (DRAW, 210)]), track(t, [(292, .84), (340, .8), (DRAW, .56)]), track(t, [(292, 0), (DRAW, -1.5)]), 1.
    if t < 480: return track(t, [(DRAW, 1200), (480, 1222)]), track(t, [(DRAW, 770), (480, 752)]), track(t, [(DRAW, 2.3), (480, 2.75)]), -2, .8
    if t < 548: return track(t, [(480, 1880), (520, 1840), (548, 1760)]), track(t, [(480, 230), (520, 180), (532, 330), (548, 380)]), track(t, [(480, .57), (522, .6), (548, .72)]), track(t, [(480, 1.5), (532, -2)]), 1.
    if t < LEAP + 4:
        k = ramp(t, 548, 566)
        x, y = hero_at(t)
        return mix(1760, x + 160, k), mix(380, y - 60, k), track(t, [(548, .72), (575, 1.12), (LEAP, .95)]), track(t, [(548, -2), (LEAP, 5)]), 1.6
    if t < CUT:
        x, y = hero_at(t)
        return x + 30, y - 75, track(t, [(LEAP + 4, 1.28), (670, 1.75), (CUT, 1.6)]), track(t, [(LEAP + 4, 7), (CUT, -9)]), .5
    if t < CUT + 14: return 2600, 130, .72, -6, 0
    if t < 772: return track(t, [(CUT + 14, 2810), (772, 2840)]), track(t, [(CUT + 14, 742), (772, 730)]), track(t, [(CUT + 14, 1.9), (772, 2.15)]), 1.5, .6
    if t < DAWN: return track(t, [(772, 2560), (DAWN, 2500)]), track(t, [(772, 240), (DAWN, 150)]), track(t, [(772, .66), (BURST, .7), (BURST + 6, .6, "o"), (DAWN, .52)]), 0, .8
    return track(t, [(DAWN, 2925), (END, 2905)]), track(t, [(DAWN, 735), (END, 628)]), track(t, [(DAWN, 1.75), (END, 1.28)]), 0, .3


SHAKES = [(RISE - 34, 46, 4), (RISE, 120, 9), (SLAM, 26, 34), (CUT + 2, 12, 20), (BURST, 46, 40), (748, 24, 5)]


def camera(t):
    x, y, z, a, hand = shot(t)
    x += hand * 5 * wobble(t, 1, .045) / z
    y += hand * 4 * wobble(t, 2, .052) / z
    a += hand * .35 * wobble(t, 3, .04)
    for start, length, size in SHAKES:
        if start <= t < start + length:
            long = length > 45
            env = math.sin(math.pi * (t - start) / length) if long else (1 - (t - start) / length) ** 2
            x += size * env * math.sin(t * 2.7 + start) / z
            y += size * env * math.sin(t * 3.9 + start * 2) / z
            a += size * env * .05 * math.sin(t * 2.1)
    return x, y, z, a


def on_screen(id, rig, layer, place, spans=None, opacity=None, **more):
    """An actor that ignores the camera. `place(t)` is its x, y, scale and turn on the screen."""
    tr = {k: [] for k in ("x", "y", "scale", "rotation")}
    for t in range(END):
        _, _, z, a = CAM[t]
        x, y, s, r = place(t)
        dx, dy = rot((x - W / 2) / z, (y - H / 2) / z, a)
        for k, v in zip(tr, (W / 2 + dx, H / 2 + dy, s / z, r + a)): tr[k].append(v)
    if opacity: tr["opacity"] = [clamp(opacity(t)) for t in range(END)]
    actor(id, rig, layer, merge(keys_of(tr), shows(*spans) if spans else []), **more)


def backdrop(id, rig, layer, response, depth, x, y, spans=None, extra=None, **more):
    """A layer in the distance. Its size follows only `depth` of the zoom, which a flat layer cannot do."""
    tr = {k: [] for k in ("x", "y", "scale")}
    for t in range(END):
        cx, cy, z, _ = CAM[t]
        s = z ** (depth - 1)
        ex, ey = W / 2 + response * (cx - W / 2), H / 2 + response * (cy - H / 2)
        for k, v in zip(tr, (ex + s * (x - ex), ey + s * (y - ey), s)): tr[k].append(v)
    actor(id, rig, layer, merge(keys_of(tr), extra or [], shows(*spans) if spans else []), **more)


def merge(*lists):
    """Lists of keys as one list in the order of time. No two may set the same property at a tick."""
    return sorted((k for l in lists for k in l), key=lambda k: k["t"])


def screen_of(t, x, y):
    cx, cy, z, a = CAM[t]
    dx, dy = rot((x - cx) * z, (y - cy) * z, -a)
    return W / 2 + dx, H / 2 + dy


# ---- the titan's bones ----

TORSO, CHEST, UPPER, FORE = 540.0, 430.0, 610.0, 640.0


def reach(sx, sy, tx, ty, side):
    d = max(1, math.hypot(tx - sx, ty - sy))
    d2 = min(d, UPPER + FORE - 1)
    a = math.acos(clamp((UPPER ** 2 + d2 ** 2 - FORE ** 2) / (2 * UPPER * d2), -1, 1))
    base = math.atan2(ty - sy, tx - sx)
    u = base + side * a
    ex, ey = sx + UPPER * math.cos(u), sy + UPPER * math.sin(u)
    return math.degrees(u), math.degrees(math.atan2(ty - ey, tx - ex)), (ex, ey)


def titan(t):
    """Where every joint of the titan is at a tick."""
    p = {}
    p["y"] = G + 60 + track(t, [(RISE - 2, 1330), (RISE + 34, 1000), (DRAW - 4, 30), (DRAW + 20, 0)])
    breath = math.sin(t * .07)
    hit = ramp(t, CUT + 4, CUT + 22)
    p["torso"] = -90 + 1.2 * breath + track(t, [(DRAW, 0), (512, 7), (SLAM, -13, "o"), (LEAP, -11), (CUT, -4)]) + 7 * hit
    p["chest"] = p["torso"] + track(t, [(DRAW, 0), (512, 6), (SLAM, -12), (LEAP, -9), (CUT, 0)]) + 5 * hit + 1.5 * math.sin(t * .07 + .6)
    p["head"] = p["chest"] + track(t, [(DRAW - 30, 0), (DRAW, -10), (SLAM, 3), (560, 5), (LEAP, 12), (CUT, 2)]) + 8 * hit
    hx, hy = TX, p["y"]
    cx, cy = hx + TORSO * math.cos(math.radians(p["torso"])), hy + TORSO * math.sin(math.radians(p["torso"]))
    p["neck"] = cx + CHEST * math.cos(math.radians(p["chest"])), cy + CHEST * math.sin(math.radians(p["chest"]))
    p["core"] = tuple(np.add((cx, cy), rot(170, 0, p["chest"])))
    p["shoulder_l"] = tuple(np.add(p["neck"], rot(-70, -400, p["chest"])))
    p["shoulder_r"] = tuple(np.add(p["neck"], rot(-70, 400, p["chest"])))
    # The left fist goes up, comes down, and stays in the ground while she runs along the arm.
    sx, sy = p["shoulder_l"]
    lx = track(t, [(RISE, sx - 280), (DRAW, 1980), (480, 1960), (512, 1500), (SLAM, 1405, "l"), (LEAP + 10, 1405), (CUT + 40, 1800)])
    ly = track(t, [(RISE, sy + 1150), (DRAW, 760), (480, 700), (512, -1150), (518, -1150), (SLAM, 835, "i"), (LEAP + 10, 835), (CUT + 40, 1000)])
    if 480 <= t < SLAM: ly = track(t, [(480, 700), (512, -1150), (518, -1150, "i"), (SLAM, 835)])
    p["arm_l"], p["fore_l"], p["elbow_l"] = reach(sx, sy, lx, ly, -1 if t < 515 else 1)
    p["fist_l"] = p["fore_l"] + 6
    p["hand_l"] = tuple(np.add(p["elbow_l"], rot(FORE, 0, p["fore_l"])))
    sx, sy = p["shoulder_r"]
    rx = sx + track(t, [(RISE, 250), (DRAW, 230), (SLAM, 330), (CUT, 300), (CUT + 30, 420)])
    ry = sy + track(t, [(RISE, 1150), (DRAW, 1010), (SLAM, 860), (LEAP, 700), (CUT, 980), (CUT + 30, 1080)])
    p["arm_r"], p["fore_r"], p["elbow_r"] = reach(sx, sy, rx, ry, -1)
    p["fist_r"] = p["fore_r"] - 6
    return p


# ---- the swordswoman's path ----

def hero_x(t):
    v = 3.3
    if t < 262: return 210 + v * t
    k = clamp((t - 262) / 40)
    return 210 + v * 262 + v * 40 * (k - k * k / 2)


STAND = hero_x(400)
T_PLANT = titan(SLAM + 6)


def along_arm(k, t):
    """A point on top of the upper arm as it is at tick t: 0 at the elbow, 1 at the shoulder."""
    now = titan(t)
    a, b = np.array(now["elbow_l"]), np.array(now["shoulder_l"])
    d = (b - a) / np.linalg.norm(b - a)
    p = a + (b - a) * k
    lift = track(k, [(0, 150), (.3, 126), (.65, 128), (1, 172)])
    return p[0] + d[1] * lift, p[1] - d[0] * lift, math.degrees(math.atan2(d[1], d[0]))


LAND = 550
FEET = (2905.0, G)


def hero_at(t):
    """The point between her feet."""
    if t < 508: return hero_x(t) + track(t, [(480, 0), (503, -26)]), G
    if t < LAND:
        x1, y1, _ = along_arm(-.08, LAND)
        k = (t - 508) / (LAND - 508)
        return mix(STAND - 26, x1, 1 - (1 - k) ** 1.35), mix(G, y1, k) - 620 * k * (1 - k)
    if t < LEAP:
        k = (t - LAND) / (LEAP - LAND)
        x, y, _ = along_arm(mix(-.08, 1, k), t)
        return x, y
    x0, y0, _ = along_arm(1, LEAP)
    if t < CUT:
        k = (t - LEAP) / (CUT - LEAP)
        e = track(k, [(0, 0, "o"), (.42, .55, "l"), (.8, .82, "l"), (1, 1)])
        return mix(x0, 2560, e), y0 - 860 * math.sin(math.pi * .5 * clamp(k / .62)) + 90 * max(0, k - .62)
    x2, y2 = hero_at(CUT - 1)
    k = clamp((t - CUT) / 14)
    return mix(x2, FEET[0], k), mix(y2, FEET[1], k ** 1.4)


def gait(phase, stride, lift, flight=0.0):
    """One foot of a walk or run: x, height and pitch. On the ground for half of the cycle."""
    p = phase % 1.0
    if p < .5: return mix(stride, -stride, p * 2), 0.0, track(p, [(0, -14), (.08, 0), (.36, 0), (.5, 34)])
    k = (p - .5) * 2
    return mix(-stride, stride, smooth(k)), lift * math.sin(math.pi * k) ** .8 + flight, track(k, [(0, 34), (.5, 24), (1, -14)])


def pose(t):
    """Her pose at a tick, in her own space: y is 0 at the ground, up is negative."""
    q = dict(hip=-101.0, hipx=0.0, spine=-86.0, chest=4.0, head=0.0, turn=0.0, blade=60.0, cloth=0.0)
    walk = 1 - ramp(t, 268, 300)
    if t < 480:
        ph = hero_x(t) / 132.0
        f, b = gait(ph, 33, 15), gait(ph + .5, 33, 15)
        q["ff"] = (mix(13, f[0], walk), -f[1] * walk, f[2] * walk)
        q["fb"] = (mix(-15, b[0], walk), -b[1] * walk, b[2] * walk)
        q["hip"] = -101 + 2.6 * math.cos(ph * 4 * math.pi) * walk + 1.1 * math.sin(t * .09) * (1 - walk)
        swing = math.sin(ph * 2 * math.pi) * walk
        q["hf"] = (6 - 24 * swing, -92 - 5 * abs(swing), 80 - 20 * swing)
        q["hb"] = (2 + 26 * swing, -92 - 5 * abs(swing), 80 + 20 * swing)
        q["head"] = track(t, [(270, 6), (300, 0), (330, -20)])
        if t >= DRAW:
            # Reach for the hilt, draw, and sweep the lit blade forward.
            k1, k2 = ramp(t, DRAW + 3, DRAW + 14), ramp(t, DRAW + 18, DRAW + 32)
            q["hf"] = (mix(mix(6, 12, k1), 66, k2), mix(mix(-92, -103, k1), -122, k2), mix(mix(80, 160, k1), -10, k2))
            q["blade"] = mix(-38, -52, k2) if t < DRAW + 18 else track(t, [(DRAW + 18, -25), (DRAW + 32, -68), (480, -60)])
            q["hb"] = (mix(2, -8, k1), -95, 80)
            low = ramp(t, DRAW + 8, DRAW + 34)
            q["ff"], q["fb"] = (mix(13, 32, low), 0, 0), (mix(-15, -38, low), 0, 0)
            q["hip"], q["spine"], q["chest"] = -101 + 15 * low, -86 + 8 * low, 4 + 6 * low
        return q
    if t < 508:
        k = ramp(t, 482, 503)
        q.update(ff=(32, 0, 0), fb=(-38, 0, mix(0, 20, k)), hip=mix(-86, -62, k), hipx=mix(0, -6, k), spine=mix(-78, -46, k), chest=10, head=mix(-20, -34, k),
                 hf=(mix(66, -34, k), mix(-122, -70, k), mix(-10, 150, k)), hb=(mix(-8, 40, k), mix(-95, -58, k), 40), blade=mix(-60, 168, k))
        return q
    if t < LAND:
        k = (t - 508) / (LAND - 508)
        q.update(turn=track(k, [(0, -30), (.3, -18), (.75, 12), (1, -25)]), hip=-96,
                 ff=(track(k, [(0, 14), (.35, 48), (.8, 34), (1, 22)]), track(k, [(0, 0), (.4, -56), (1, -4)]), track(k, [(0, 40), (.5, 10), (1, 0)])),
                 fb=(track(k, [(0, -50), (.5, -58), (1, -26)]), track(k, [(0, 0), (.5, -40), (1, -12)]), 60),
                 spine=-62, chest=12, hf=(-46, -110, 170), hb=(40, -120, -20), blade=track(k, [(0, 168), (1, 196)]))
        return q
    if t < LEAP:
        k = (t - LAND) / (LEAP - LAND)
        _, _, slope = along_arm(mix(-.08, 1, k), t)
        ph = (t - LAND) / 15.5
        f, b = gait(ph, 46, 34, 6), gait(ph + .5, 46, 34, 6)
        swing = math.sin(ph * 2 * math.pi)
        q.update(turn=slope * .7, ff=(f[0], -f[1], f[2]), fb=(b[0], -b[1], b[2]), hip=-88 + 6 * math.cos(ph * 4 * math.pi),
                 spine=-58, chest=10, head=-14, hf=(-48 + 6 * swing, -98, 175), hb=(26 + 30 * swing, -112, 10), blade=192 + 5 * swing)
        return q
    if t < CUT:
        # The leap: a slow arch in front of the moon with the blade over her head.
        k = (t - LEAP) / (CUT - LEAP)
        q.update(turn=track(k, [(0, -28), (.45, -24), (.8, 4), (1, 30)]), hip=-98, spine=track(k, [(0, -70), (.5, -104), (.85, -98), (1, -60)]),
                 chest=track(k, [(0, 6), (.5, -16), (1, 14)]), head=track(k, [(0, 0), (.5, 14), (1, 6)]),
                 ff=(track(k, [(0, 30), (.4, 30), (1, 38)]), track(k, [(0, -10), (.4, -44), (1, -40)]), 30),
                 fb=(track(k, [(0, -48), (.5, -56), (1, -44)]), track(k, [(0, -4), (.5, -50), (1, -20)]), 75),
                 hf=(track(k, [(0, 20), (.45, -18), (.88, -22), (1, 40)]), track(k, [(0, -120), (.45, -214), (.88, -216), (1, -200)]), -110),
                 hb=(track(k, [(0, 30), (.45, -10), (1, 40)]), track(k, [(0, -120), (.45, -210), (1, -196)]), -110),
                 blade=track(k, [(0, 190), (.45, 232), (.88, 226), (1, 300)]))
        return q
    # Down in one stroke, and then still.
    k = clamp((t - CUT) / 14)
    up = ramp(t, 850, 930)
    q.update(turn=mix(40, 0, k), hip=mix(mix(-90, -48, k), -101, up), hipx=mix(-8, 0, up), spine=mix(mix(-60, -58, k), -88, up), chest=mix(16, 3, up),
             head=mix(track(t, [(CUT, -4), (CUT + 14, -34), (760, -28)]), -8, up),
             ff=(mix(40, 14, up), 0, 0), fb=(mix(-46, -13, up), 0, mix(38, 0, up)),
             hf=(mix(56, 24, up), mix(-44, -84, up), mix(20, 70, up)), hb=(mix(18, -12, up), mix(-38, -92, up), 70),
             blade=mix(track(t, [(CUT, 60), (CUT + 14, 22)]), 74, up))
    return q


# Bone lengths of the swordswoman.
B = dict(spine=36, chest=34, neck=9, head=30, upper=33, fore=31, thigh=53, shin=52)


def trunk(t):
    """Her neck, waist and actor turn on the canvas, for the cloth."""
    q = POSE[t]
    x, y = PLACE[t]
    a = q["turn"]
    hip = (q["hipx"], q["hip"])
    mid = np.add(hip, rot(B["spine"], 0, q["spine"]))
    top = np.add(mid, rot(B["chest"], 0, q["spine"] + q["chest"]))
    return np.add((x, y), rot(*top, a)), np.add((x, y), rot(*hip, a)), a


def cloth(n, seg, anchor, wind, stiff, drag, rest):
    """A hanging chain, by Verlet steps. The answer is the canvas angle of each link at each tick."""
    p = np.array([np.add(anchor(0), rot(seg * i, 0, rest)) for i in range(n + 1)])
    old = p.copy()
    out = []
    for t in range(-60, END):
        tt = max(t, 0)
        cut = tt in CUTS
        for sub in range(3):
            goal = np.array(anchor(tt))
            for i in range(1, n + 1):
                wx, wy = wind(tt, i / n)
                v = (p[i] - old[i]) * drag
                old[i] = p[i].copy()
                p[i] = p[i] + np.clip(v, -30, 30) + np.array([wx, wy + .16]) / 3
            p[0] = goal
            for _ in range(14):
                for i in range(n):
                    d = p[i + 1] - p[i]
                    l = np.linalg.norm(d) or 1
                    e = d * (l - seg) / l
                    if i == 0: p[1] -= e
                    else: p[i] += e * .5; p[i + 1] -= e * .5
                p[0] = goal
                for i in range(n - 1):
                    d = p[i + 2] - p[i]
                    l = np.linalg.norm(d) or 1
                    if l < seg * stiff: e = d * (l - seg * stiff) / l * .3; p[i + 2] -= e
            for i in range(1, n + 1): p[i][1] = min(p[i][1], FLOOR[tt] - 1.5)
        if t >= 0: out.append([math.degrees(math.atan2(*(p[i + 1] - p[i])[::-1])) for i in range(n)])
    return out


CUTS = ()

# ---- low-poly rock ----


def facets(outline, inside, light, base, lit, rough=.35, crack=None, seed=1):
    """Triangles over an outline, shaded by a light, and the seams that can glow."""
    r = random.Random(seed)
    pts = np.array(outline + inside)
    mid = np.mean(outline, axis=0)
    size = np.max(np.abs(np.array(outline) - mid), axis=0) + 1
    tri = Delaunay(pts)
    parts, seams = [], []
    for s in tri.simplices:
        c = pts[s].mean(axis=0)
        n = (c - mid) / size
        k = clamp(.36 + .5 * float(np.dot(n, light)) + r.uniform(-rough, rough) * .5)
        col = blend(base, lit, k ** 1.3)
        parts.append({"d": poly(pts[s]), "fill": solid(col), "stroke": solid(col), "stroke_width": 1.2})
        if crack:
            for a, b in ((s[0], s[1]), (s[1], s[2])):
                if a >= len(outline) and r.random() < crack: seams.append((pts[a], pts[b]))
                elif b >= len(outline) and r.random() < crack * .7: seams.append((pts[a], pts[b]))
    return parts, seams


def boulder(L0, L1, w0, w1, world, seed, n=16, m=12, crack=.13, base="#080c18", lit="#6485bf"):
    """A rock along a bone, from x = L0 to L1, that is w0 wide at its start and w1 at its end."""
    r = random.Random(seed)
    out = []
    for i in range(n):
        a = 2 * math.pi * i / n
        c, s = math.cos(a), math.sin(a)
        x = (L0 + L1) / 2 + (L1 - L0) / 2 * math.copysign(abs(c) ** .7, c)
        w = mix(w0, w1, (x - L0) / (L1 - L0))
        out.append((x + r.uniform(-.05, .05) * (L1 - L0), w * math.copysign(abs(s) ** .75, s) * r.uniform(.86, 1.12)))
    inside = []
    while len(inside) < m:
        u, v = r.uniform(.12, .88), r.uniform(-.74, .74)
        inside.append((mix(L0, L1, u), v * mix(w0, w1, u)))
    lx, ly = rot(-.62, -.78, -world)
    rock, seams = facets(out, inside, (lx, ly), base, lit, crack=crack, seed=seed)
    glow = "".join("M%.1f %.1fL%.1f %.1f" % (*a, *b) for a, b in seams)
    hot = shape([line(glow, alpha("#ff4a12", .35), 17), line(glow, alpha("#ff7a22", .75), 7), line(glow, "#ffe2a0", 2.6)]) if glow else shape([])
    return shape(rock), hot


def ridge(width, base, peaks, rough, seed, dark, light, snow=None, depth=420, step=64):
    """A mountain range as triangles. Heights are above the base line."""
    r = random.Random(seed)
    xs = np.arange(-width / 2, width / 2 + 1, step)
    top = []
    for x in xs:
        h = sum(a * max(0, 1 - abs(x - c) / w) for c, a, w in peaks)
        top.append(base - h - r.uniform(0, rough) * (1 + h / 300))
    rows = [list(zip(xs + np.array([r.uniform(-step * .3, step * .3) for _ in xs]), top))]
    for j in range(1, 6):
        k = j / 5
        rows.append([(x + r.uniform(-.42, .42) * step, mix(y, base + depth, k ** 1.5) + r.uniform(-.2, .2) * step) for x, y in zip(xs, top)])
    parts = [fill(poly(rows[0] + [(width / 2, base + depth), (-width / 2, base + depth)]), dark)]
    for j in range(5):
        for i in range(len(xs) - 1):
            a, b, c, d = rows[j][i], rows[j][i + 1], rows[j + 1][i], rows[j + 1][i + 1]
            for tri in ((a, b, c), (b, d, c)):
                slope = (tri[1][1] - tri[0][1]) / (abs(tri[1][0] - tri[0][0]) + 1)
                k = clamp(.42 - slope * .55 + r.uniform(-.12, .12)) * (1 - j / 5.5)
                col = blend(dark, light, k)
                if snow and j < 1 and a[1] < base - 230 and k > .3: col = blend(col, snow, .5)
                parts.append({"d": poly(tri), "fill": solid(col), "stroke": solid(col), "stroke_width": 1})
    return parts


def pines(count, width, base, size, seed, clear=()):
    """Pine trees as one path."""
    r = random.Random(seed)
    d = ""
    for _ in range(count):
        x = r.uniform(-width / 2, width / 2)
        if any(a < x < b for a, b in clear): continue
        h = size * r.uniform(.55, 1.25)
        w = h * r.uniform(.17, .24)
        y = base + r.uniform(-4, 10)
        left, right = [], []
        for i in range(6):
            k = i / 6
            left += [(x - w * (k + .16) * r.uniform(.85, 1.1), y - h * (1 - k - .17)), (x - w * (k + .16) * .5, y - h * (1 - k - .19))]
            right += [(x + w * (k + .16) * r.uniform(.85, 1.1), y - h * (1 - k - .17)), (x + w * (k + .16) * .5, y - h * (1 - k - .19))]
        d += poly([(x, y - h)] + left + [(x - w * .1, y - h * .02), (x - w * .1, y + 12), (x + w * .1, y + 12), (x + w * .1, y - h * .02)] + right[::-1])
    return d


# ---- build: poses first, since the camera follows her ----

POSE = [pose(t) for t in range(END)]
PLACE = [hero_at(t) for t in range(END)]
CAM = [camera(t) for t in range(END)]
FLOOR = [G if t < 508 or t > CUT + 8 else 9999 for t in range(END)]
TITAN = [titan(t) for t in range(END)]

layers = [
    {"id": "sky", "parallax": {"x": 0, "y": 0}}, {"id": "light", "parallax": {"x": 0, "y": 0}, "blend": "add"},
    {"id": "far", "parallax": {"x": .06, "y": .06}}, {"id": "mid", "parallax": {"x": .16, "y": .16}},
    {"id": "wood", "parallax": {"x": .42, "y": .42}}, {"id": "flat", "parallax": {"x": 0, "y": 0}},
    {"id": "titan"}, {"id": "ridge"}, {"id": "arm"}, {"id": "stage"}, {"id": "hero"}, {"id": "fx"},
    {"id": "near", "parallax": {"x": 1.35, "y": 1.12}}, {"id": "over", "parallax": {"x": 0, "y": 0}},
]

# ---- sky ----

BIG = rect(-1300, -900, 2600, 1800)
prop("night", [fill(BIG, linear(0, -560, 0, 520, (0, "#050716"), (.38, "#0d1836"), (.7, "#24406d"), (.9, "#5d6f97"), (1, "#8d86a0")))])
prop("dawn", [fill(BIG, linear(0, -560, 0, 430, (0, "#2a2f66"), (.34, "#8a5a8f"), (.62, "#ee8a72"), (.82, "#ffc98a"), (1, "#fff0c4")))])
stars = ["", "", ""]
for _ in range(420):
    x, y = rnd.uniform(-1150, 1150), rnd.uniform(-700, 330)
    r = rnd.choice([.7, .7, .9, 1.2, 1.7])
    if rnd.random() < clamp(1.1 - (y + 700) / 1000): stars[rnd.randrange(3)] += circle(x, y, r)
rig("stars", [{"id": "b"}], [(f"s{i}", "b", shape([fill(stars[i], ["#ffffff", "#cfe0ff", "#ffe9cf"][i])])) for i in range(3)])
moon = [fill(circle(0, 0, 250), radial(-70, -80, 360, (0, "#f3e8c8"), (.55, "#e2d0a4"), (1, "#b2966e")))]
for x, y, r in [(-90, -60, 46), (60, 40, 62), (-30, 110, 34), (110, -100, 28), (-150, 60, 24), (20, -150, 20), (150, 60, 18), (-60, 20, 16), (70, 150, 26)]:
    moon += [fill(circle(x, y, r), alpha("#8a6f50", .42)), fill(circle(x + r * .1, y + r * .12, r * .84), alpha("#d6c295", .5))]
prop("moon", moon)
prop("halo", [fill(circle(0, 0, 900), radial(0, 0, 900, (0, "#9fb8ff00"), (.265, "#9fb8ff00"), (.28, "#9fb8ff70"), (.45, "#5f7fd026"), (1, "#30509000")))])
prop("sun", [fill(circle(0, 0, 150), radial(0, 0, 150, (0, "#ffffff"), (.8, "#fff6d8"), (1, "#ffe3a0")))])
prop("sunhalo", [fill(circle(0, 0, 1100), radial(0, 0, 1100, (0, "#fff1c0cc"), (.16, "#ffd48a80"), (.45, "#ff9a6a33"), (1, "#ff705000")))])

night = lambda t: 1 - ramp(t, BURST + 30, DAWN + 40)
# Where the moon hangs in each shot: x, y and size on the screen.
MOON = [(0, (960, 440, 1.0), (1120, 330, .8)), (150, (1330, 330, 1.02), (1220, 330, 1.05)), (292, (640, 330, .82), (560, 380, .72)), (DRAW, (820, 400, 1.35), (800, 410, 1.42)),
        (480, (560, 330, .72), (520, 330, .75)), (548, (700, 360, .9), (900, 420, 1.2)), (LEAP + 4, (960, 520, 1.72), (960, 500, 2.0)), (CUT, (520, 330, .8), (520, 330, .8)),
        (CUT + 14, (480, 330, 1.0), (460, 320, 1.02)), (772, (430, 300, .72), (400, 330, .68)), (DAWN, (300, 260, .5), (300, 260, .5))]


def moon_at(t):
    i = max(j for j in range(len(MOON)) if MOON[j][0] <= t)
    end = MOON[i + 1][0] if i + 1 < len(MOON) else END
    k = smooth((t - MOON[i][0]) / (end - MOON[i][0]))
    return [mix(a, b, k) for a, b in zip(MOON[i][1], MOON[i][2])]


def sky_turn(t): return CAM[t][3] * -.6
on_screen("night", "night", "sky", lambda t: (960, 540, 1, sky_turn(t)))
on_screen("dawn", "dawn", "sky", lambda t: (960, 540, 1, 0), spans=[(BURST + 28, END)], opacity=lambda t: 1 - night(t))


def star_at(t): return 960 - CAM[t][0] * .02, 540 - CAM[t][1] * .10, 1.02, sky_turn(t)
on_screen("stars", "stars", "sky", star_at, opacity=night, spans=[(0, DAWN + 42)])
on_screen("moon", "moon", "sky", lambda t: (*moon_at(t), 0), opacity=night, spans=[(0, DAWN + 42)])
on_screen("sun", "sun", "sky", lambda t: (960, track(t, [(DAWN - 20, 760), (END, 540)]), 1.5, 0), spans=[(DAWN - 20, END)], opacity=lambda t: ramp(t, DAWN - 20, DAWN + 40))
on_screen("halo", "halo", "light", lambda t: (*moon_at(t), 0), opacity=lambda t: night(t) * (.9 + .1 * math.sin(t * .05)), spans=[(0, DAWN + 42)])
on_screen("sunhalo", "sunhalo", "light", lambda t: (960, track(t, [(DAWN - 20, 760), (END, 540)]), 1.0, 0), spans=[(DAWN - 40, END)], opacity=lambda t: ramp(t, DAWN - 40, DAWN + 50))

# Northern lights: ribbons of a mesh, bent by bones.
for n, (c1, c2, y0, h) in enumerate([("#3dffc0", "#2a7dff", -250, 300), ("#7a5cff", "#38e0ff", -330, 260)]):
    joints = 12
    bones = [{"id": f"j{i}", "x": -1250 + i * 230, "y": y0} for i in range(joints)]
    vs, tris, ws = [], [], []
    for i in range(joints):
        for j in range(2):
            vs.append([-1250 + i * 230, y0 + (j - .5) * 2 * h * .5])
            ws.append([{"bone": f"j{i}", "weight": 1}])
    for i in range(joints - 1): tris += [[2 * i, 2 * i + 1, 2 * i + 2], [2 * i + 1, 2 * i + 3, 2 * i + 2]]
    rig(f"aurora{n}", bones, [("s", "j0", {"type": "mesh", "fill": linear(0, y0 - h / 2, 0, y0 + h / 2, (0, alpha(c2, 0)), (.55, alpha(c2, .22)), (.86, alpha(c1, .5)), (1, alpha(c1, 0))), "vertices": vs, "triangles": tris, "weights": ws})])
    keys = []
    for t in range(0, END, 15):
        keys.append({"t": t, "ease": "auto", "bones": {f"j{i}": {"y": round(y0 + 62 * math.sin(t * .013 + i * .8 + n * 2) + 34 * math.sin(t * .021 - i * 1.3), 1)} for i in range(joints)}})
    on_screen(f"aurora{n}", f"aurora{n}", "light", lambda t: (960, 540 - CAM[t][1] * .1 + 60, 1, 0), opacity=lambda t: .75 * night(t), spans=[(0, DAWN + 42)])
    actors[-1]["keys"] = merge(actors[-1]["keys"], keys)

# ---- land ----

DAY = lambda c: [{"t": 0, "tint": c + "00"}, {"t": BURST + 30, "tint": c + "00"}, {"t": DAWN + 30, "tint": c + "a0"}]
prop("far", ridge(5200, 0, [(-1500, 260, 620), (-700, 340, 480), (-140, 210, 380), (520, 300, 520), (1050, 420, 560), (1800, 260, 600)], 46, 3, "#1c3157", "#4f6d9e", snow="#a9bfe6"))
prop("mid", ridge(6400, 0, [(-1900, 210, 700), (-900, 160, 460), (100, 130, 420), (900, 230, 560), (2100, 260, 700)], 34, 5, "#132344", "#2f4a78"))
backdrop("far", "far", "far", .06, .35, 960, 735, extra=DAY("#e58a7c"))
backdrop("mid", "mid", "mid", .16, .5, 960, 800, extra=DAY("#b0627a"))
mist = lambda c: [fill(rect(-3600, -190, 7200, 380), linear(0, -190, 0, 190, (0, alpha(c, 0)), (.5, alpha(c, .55)), (1, alpha(c, 0))))]
prop("mist", mist("#7f9bd0"))
backdrop("mist1", "mist", "mid", .16, .5, 960, 830, extra=DAY("#ffc9a0"))
prop("wood", [fill(d, linear(0, -150, 0, 200, (0, "#101f3d"), (1, "#0a142a"))) for d in (pines(210, 6000, 0, 150, 8), rect(-3000, -6, 6000, 900))])
backdrop("wood", "wood", "wood", .42, .75, 1500, 842, extra=DAY("#7d3f62"))
backdrop("mist2", "mist", "wood", .42, .75, 1500, 868, extra=DAY("#ffb48a"))

near = pines(46, 7600, 0, 270, 21, clear=((-2500, -500), (-180, 330), (850, 1500))) + pines(70, 7600, 6, 120, 22)
prop("ridge", [fill(d, linear(0, -240, 0, 120, (0, "#0b1730"), (1, "#070d1c"))) for d in (near, rect(-4000, 0, 8000, 1500))])
still("ridge", "ridge", "ridge", 2000, G - 34)
actors[-1]["keys"] = merge(actors[-1]["keys"], DAY("#4a2444"))
hump, r = [], random.Random(4)
for x in range(-4200, 4201, 60): hump.append((x, -3 + 3 * math.sin(x * .011) + r.uniform(-1.5, 1.5)))
soil = [fill(poly(hump + [(4200, 1600), (-4200, 1600)]), linear(0, 0, 0, 260, (0, "#0a1224"), (1, "#03050b"))), line("M" + "L".join("%.0f %.1f" % p for p in hump), alpha("#7ea2e6", .55), 2.4)]
prop("soil", soil)
still("soil", "soil", "stage", 2000, G + 3)
actors[-1]["keys"] = merge(actors[-1]["keys"], DAY("#2c1530"))


def grass(n, w, h, seed):
    r = random.Random(seed)
    d = ""
    for _ in range(n):
        x, k, b = r.uniform(-w, w), r.uniform(.4, 1), r.uniform(-.5, .5)
        t = h * k
        d += f"M{x - 1.8:.1f} 4Q{x + b * t * .3:.1f} {-t * .6:.1f} {x + b * t:.1f} {-t:.1f}Q{x + b * t * .3 + 2:.1f} {-t * .5:.1f} {x + 1.8:.1f} 4Z"
    return d


for i in range(5): prop(f"grass{i}", [fill(grass(20, 46, 30, 30 + i), linear(0, -30, 0, 4, (0, "#2a4370"), (1, "#0a1224")))])
for i in range(3): prop(f"reed{i}", [fill(grass(26, 210, 230, 50 + i), "#04070f")])
for i in range(64):
    x = -100 + i * 62 + rnd.uniform(-24, 24)
    phase, s = rnd.uniform(0, 6), rnd.uniform(.7, 1.25)
    keys = [{"t": t, "ease": "inout", "rotation": round(4 * math.sin(t * .05 + phase + x * .004) + 3, 2)} for t in range(0, END + 24, 24)]
    keys[0].update(x=round(x, 1), y=G + 3, scale=round(s, 2), flip_x=bool(i % 2))
    actor(f"grass{i}", f"grass{i % 5}", "stage", merge(keys, DAY("#6b3040")))
for i in range(15):
    x = 300 + i * 330 + rnd.uniform(-80, 80)
    keys = [{"t": t, "ease": "inout", "rotation": round(5 * math.sin(t * .045 + i) + 4, 2)} for t in range(0, END + 24, 24)]
    keys[0].update(x=round(x, 1), y=1130 + rnd.uniform(-10, 40), scale=round(rnd.uniform(.8, 1.2), 2))
    actor(f"reed{i}", f"reed{i % 3}", "near", keys)
effects.append({"id": "soft", "duration": END, "layer": "near", "target": {"x": 0, "y": 0}, "kind": {"type": "filter", "filter": {"type": "blur", "radius": 5}}})

# ---- the titan ----

T_BONES = [{"id": "base"}, {"id": "torso", "parent": "base", "length": TORSO, "angle": -90}, {"id": "chest", "parent": "torso", "length": CHEST},
           {"id": "head", "parent": "chest", "x": 10, "length": 260}]
for s, y in (("l", -400), ("r", 400)):
    T_BONES += [{"id": f"arm_{s}", "parent": "chest", "x": -70, "y": y, "length": UPPER, "angle": 180}, {"id": f"fore_{s}", "parent": f"arm_{s}", "length": FORE}, {"id": f"fist_{s}", "parent": f"fore_{s}", "length": 150}]
SEEDS = iter(range(100, 200))


def rock_slots(bone, specs):
    out = []
    for i, (a, b, w0, w1, world, n, m) in enumerate(specs):
        r, hot = boulder(a, b, w0, w1, world, next(SEEDS), n, m)
        out += [(f"{bone}_{i}", bone, r), (f"{bone}_{i}_hot", bone, hot, {"blend": "add", "opacity": 0})]
    return out


def tree_tuft(d): return shape([fill(d, "#0b1a26")], rotation=90)
arm = lambda s: rock_slots(f"arm_{s}", [(-90, 330, 170, 128, 100, 16, 13), (250, 680, 126, 136, 100, 15, 11), (-150, 150, 165, 165, 100, 14, 9)])
fore = lambda s: rock_slots(f"fore_{s}", [(-150, 150, 138, 138, 95, 13, 8), (-20, 350, 118, 142, 95, 15, 12), (250, 690, 148, 170, 95, 16, 14)]) + rock_slots(f"fist_{s}", [(-60, 200, 165, 150, 90, 14, 11)])
slots = arm("r") + rock_slots("torso", [(-200, 330, 330, 250, -90, 18, 22), (210, 580, 235, 290, -90, 17, 16)])
slots += rock_slots("chest", [(-40, 250, 270, 400, -90, 18, 22), (150, 500, 430, 330, -90, 20, 26)])
rune = "".join(circle(0, 0, r) for r in ()) or ""
teeth = "".join("M%.1f %.1fL%.1f %.1f" % (*rot(92, 0, a), *rot(118, 0, a)) for a in range(0, 360, 30))
core = shape([fill(circle(0, 0, 230), radial(0, 0, 230, (0, "#ffb04ab0"), (.35, "#ff6a1c66"), (1, "#ff3a0a00"))), line(circle(0, 0, 84), "#ff9a3c", 11), line(circle(0, 0, 84), "#fff0c0", 4),
              line(teeth, "#ffb25a", 8), fill(poly([rot(58 if i % 2 else 20, 0, i * 45) for i in range(8)]), "#fff3cf")], x=170)
slots += [("core", "chest", core, {"blend": "add", "opacity": 0})]
slots += rock_slots("head", [(-50, 190, 128, 150, -90, 15, 10), (110, 290, 158, 92, -90, 14, 9)])
brow = shape([fill(poly([(150, -150), (190, -20), (176, 0), (190, 20), (150, 150), (214, 120), (232, 0), (214, -120)]), "#05080f")])
slots += [("brow", "head", brow)]
eyes = []
for s in (-1, 1):
    pts = [(148, 26 * s), (166, 96 * s), (142, 88 * s), (130, 34 * s)]
    eyes += [fill(circle(148, 62 * s, 95), radial(148, 62 * s, 95, (0, "#ff8a2ac0"), (1, "#ff3a0a00"))), fill(poly(pts), "#ffd27a"), fill(poly([(147, 38 * s), (157, 84 * s), (145, 80 * s), (139, 42 * s)]), "#fffbe6")]
jaw = "M50 -84L66 -50L46 -24L64 0L46 24L66 50L50 84"
slots += [("eyes", "head", shape(eyes), {"blend": "add", "opacity": 0}), ("jaw", "head", shape([line(jaw, alpha("#ff5a1a", .5), 20), line(jaw, "#ffb25a", 6)]), {"blend": "add", "opacity": 0})]
antlers = ""
for s in (-1, 1):
    base, tips = (250, 70 * s), [((430, 190 * s), 26), ((520, 120 * s), 16), ((400, 330 * s), 14), ((560, 250 * s), 12)]
    antlers += poly([(base[0], base[1] - 24), (430, 170 * s), (600, 150 * s), (450, 205 * s), (560, 300 * s), (425, 235 * s), (420, 380 * s), (390, 215 * s), (base[0], base[1] + 30)])
slots += [("antlers", "head", shape([fill(antlers, linear(240, 0, 600, 0, (0, "#0a1120"), (1, "#5a78ab")))]))]
# A wood has grown on its shoulders while it slept.
slots += [("wood_r", "chest", shape([fill(pines(13, 300, 0, 130, 61), "#0c1c2c")], x=395, y=235, rotation=98)), ("wood_l", "chest", shape([fill(pines(13, 300, 0, 130, 62), "#0c1c2c")], x=395, y=-235, rotation=82))]
slots += fore("r")
back_l = arm("l") + fore("l")
rig("titan", T_BONES, slots + [(f"{s[0]}", *s[1:]) for s in back_l])
rig("arm", [{"id": "arm_l", "length": UPPER}, {"id": "fore_l", "parent": "arm_l", "length": FORE}, {"id": "fist_l", "parent": "fore_l", "length": 150}], back_l)


def heat(t):
    """How hot its seams are."""
    pulse = .82 + .18 * math.sin(t * .16)
    k = track(t, [(RISE + 4, 0), (RISE + 60, .5), (DRAW, .75), (500, 1), (CUT, .9), (CUT + 10, .3), (756, .35), (BURST - 4, 2.2)])
    return clamp(k * pulse if t < 756 else k)


def body_tracks(names, a, b):
    tr = {}
    parent = {"chest": "torso", "head": "chest", "arm_l": "chest", "arm_r": "chest", "fore_l": "arm_l", "fore_r": "arm_r", "fist_l": "fore_l", "fist_r": "fore_r"}
    for n in names:
        p = parent.get(n) if parent.get(n) in names else None
        tr[f"bone.{n}.angle"] = [TITAN[t][n] - (TITAN[t][p] if p else 0) for t in range(a, b)]
    return tr


HOT = [s[0] for s in slots + back_l if s[0].endswith("_hot")]
SWAP = 500
tr = {"x": [TX] * (BURST + 2 - 280), "y": [TITAN[t]["y"] for t in range(280, BURST + 2)], **body_tracks(["torso", "chest", "head", "arm_l", "arm_r", "fore_l", "fore_r", "fist_l", "fist_r"], 280, BURST + 2)}
for s in HOT: tr[f"slot.{s}.opacity"] = [heat(t) for t in range(280, BURST + 2)]
tr["slot.core.opacity"] = [clamp(track(t, [(DRAW - 40, 0), (DRAW, .9), (CUT, 1), (CUT + 12, .5), (BURST - 20, 1)])) for t in range(280, BURST + 2)]
tr["slot.eyes.opacity"] = [track(t, [(292, 0), (RISE + 46, 0), (RISE + 58, 1), (CUT + 2, 1), (CUT + 20, .25), (BURST - 30, 1)]) * (.9 + .1 * math.sin(t * .4)) for t in range(280, BURST + 2)]
tr["slot.jaw.opacity"] = [clamp(track(t, [(DRAW - 30, 0), (DRAW - 6, 1), (DRAW + 30, .3), (505, 1), (SLAM, .6), (CUT, .8), (CUT + 14, 0)])) for t in range(280, BURST + 2)]
left = [s[0] for s in back_l]
INK = [(CUT, "#000000ff"), (CUT + 5, "#ffffffff"), (CUT + 9, "#000000ff"), (CUT + 14, "#00000000")]
ink_keys = [{"t": 0, "tint": "#00000000", "ease": "hold"}] + [{"t": t, "tint": c, "ease": "hold"} for t, c in INK]
actor("titan", "titan", "titan", merge(keys_of(tr, 280), shows((288, BURST + 1)), ink_keys,
      [{"t": 0, "slots": {n: {"attachment": "a"} for n in left}}, {"t": SWAP, "slots": {n: {"attachment": ""} for n in left}}]))
tr = {"x": [TITAN[t]["shoulder_l"][0] for t in range(SWAP, BURST + 2)], "y": [TITAN[t]["shoulder_l"][1] for t in range(SWAP, BURST + 2)], **body_tracks(["arm_l", "fore_l", "fist_l"], SWAP, BURST + 2)}
for s in back_l:
    if s[0].endswith("_hot"): tr[f"slot.{s[0]}.opacity"] = [heat(t) for t in range(SWAP, BURST + 2)]
actor("arm", "arm", "arm", merge(keys_of(tr, SWAP), shows((SWAP, BURST + 1)), ink_keys))

# ---- the swordswoman ----

INKY, EDGE, RED = "#0b0e18", "#8fb0ee", "#ff3d2a"


def taper(L, a, b, over=.0): return f"M0 {-a}C{-a * 1.3} {-a} {-a * 1.3} {a} 0 {a}L{L} {b}C{L + b * 1.3} {b} {L + b * 1.3} {-b} {L} {-b}Z"
def limb(L, a, b, c=INKY, edge=1): return shape([fill(taper(L, a, b), c)] + ([line(f"M2 {edge * (a - .8)}L{L - 2} {edge * (b - .6)}", alpha(EDGE, .8), 1.3)] if edge else []))


def ribbon(chain, seg, widths, paint):
    """A strip of cloth over a chain that rests along +x from (0, 0) in the rig."""
    n = len(chain)
    vs, ws, tris = [], [], []
    for i in range(2 * n + 1):
        k = i / 2
        w = np.interp(k / n, np.linspace(0, 1, len(widths)), widths)
        a, b = max(0, math.ceil(k) - 1), min(n - 1, math.floor(k))
        for s in (-1, 1):
            vs.append([round(k * seg, 2), round(s * w, 2)])
            ws.append([{"bone": chain[a], "weight": 1}] if a == b else [{"bone": chain[a], "weight": .5}, {"bone": chain[b], "weight": .5}])
    for i in range(2 * n): tris += [[2 * i, 2 * i + 1, 2 * i + 2], [2 * i + 1, 2 * i + 3, 2 * i + 2]]
    return {"type": "mesh", "fill": paint, "vertices": vs, "triangles": tris, "weights": ws}


CHAINS = {"scarf": ("top", 13, 13.0), "tail": ("top", 10, 12.0), "coat": ("hip", 6, 13.0), "skirt": ("hip", 5, 11.0), "hair": ("top", 6, 8.0)}
bones = [{"id": "hip", "y": -101}, {"id": "spine", "parent": "hip", "length": B["spine"], "angle": -86}, {"id": "chest", "parent": "spine", "length": B["chest"], "angle": 4},
         {"id": "neck", "parent": "chest", "length": B["neck"]}, {"id": "head", "parent": "neck", "length": B["head"]}]
for s, dx in (("f", -4), ("b", -4)):
    bones += [{"id": f"upper_{s}", "parent": "chest", "x": dx, "y": 3 if s == "f" else -3, "length": B["upper"], "angle": 175}, {"id": f"fore_{s}", "parent": f"upper_{s}", "length": B["fore"], "angle": -14, "limit": {"min": -155, "max": 0}},
              {"id": f"hand_{s}", "parent": f"fore_{s}", "length": 8},
              {"id": f"thigh_{s}", "parent": "hip", "x": 2 if s == "f" else -3, "length": B["thigh"], "angle": 90}, {"id": f"shin_{s}", "parent": f"thigh_{s}", "length": B["shin"], "angle": 4, "limit": {"min": 0, "max": 155}},
              {"id": f"foot_{s}", "parent": f"shin_{s}", "length": 17, "angle": -94}]
bones += [{"id": "grip", "parent": "hand_f", "length": 0, "inherit_angle": False}]
for name, (at, n, seg) in CHAINS.items():
    for i in range(n):
        # Meshes are drawn in the rest pose, so a chain rests along +x from the rig's root.
        bones.append({"id": f"{name}{i}", "parent": f"{name}{i - 1}" if i else ("chest" if at == "top" else "hip"), "length": seg, "angle": 0, "inherit_angle": False})


def rest_at(name):
    if CHAINS[name][0] == "hip": return 0, -101
    a = np.add((0, -101), rot(B["spine"], 0, -86))
    return tuple(np.add(a, rot(B["chest"], 0, -82)))


def strip(name, widths, paint_from, paint_to):
    at, n, seg = CHAINS[name]
    ox, oy = rest_at(name)
    m = ribbon([f"{name}{i}" for i in range(n)], seg, widths, linear(round(ox, 2), 0, round(ox + n * seg, 2), 0, (0, paint_from), (1, paint_to)))
    m["vertices"] = [[round(x + ox, 2), round(y + oy, 2)] for x, y in m["vertices"]]
    return m


hat = shape([fill("M33 -46Q30 -20 20 -1Q17 3 20 7Q31 26 33 42Q28 41 25 42Q-2 8 25 -44Z" if False else poly([(12, -45), (15, -40), (43, 0), (15, 40), (12, 45), (7, 30), (9, 0), (7, -30)]), linear(8, -44, 30, 40, (0, "#1b2338"), (1, "#0a0d16"))),
             line("M13 -44L43 0L13 44", alpha(EDGE, .85), 1.5), line("M10 -36Q15 0 10 36", alpha("#ff8a4a", .5), 1.2)], rotation=-7, x=8)
face = shape([fill("M-3 -9Q-5 10 4 13Q14 14 20 10L22 -11Z", "#e9b48f"), fill("M-4 -10Q-6 11 5 14L8 13L9 -11Z", RED), fill("M-2 -12L22 -13L22 -2Q8 -5 -2 -4Z", INKY), fill("M11 6L14 5L14 11L12 11.5Z", "#fff2c0"), fill(circle(12.6, 9, 9), radial(12.6, 9, 9, (0, "#ffb04a90"), (1, "#ff7a2a00")))])
trunk_shape = shape([fill("M-4 -11Q12 -13 34 -12Q42 -8 40 3Q38 12 30 13Q10 12 -4 11Z", INKY), line("M-2 11Q12 12 30 13Q38 11 40 3", alpha(EDGE, .75), 1.4)])
sash = shape([fill("M-6 -13L8 -13L9 13L-5 13Z", "#8f1c1c"), line("M-5 13L9 13", "#ff7a5a", 1.4)])
sheath = shape([fill("M22 -3L-62 -2.2Q-66 0 -62 2.2L22 3Z", "#1a2136"), line("M20 -2.6L-60 -2", alpha(EDGE, .8), 1.1), fill(rect(18, -4, 5, 8), "#c9973e")], rotation=72, x=4, y=-3)
hilt = shape([fill(rect(23, -2.4, 19, 4.8), "#c33327")], rotation=72, x=4, y=-3)
sleeve = lambda: shape([fill(f"M-4 -7Q-8 0 -4 7L31 9L36 -8Z", INKY), line("M-3 7L31 9", alpha(EDGE, .8), 1.3)])
cuff = lambda: shape([fill("M-3 -7.5L18 -8.5L19 9L-3 7Z", INKY), fill("M14 -3.4L32 -2.6L32 2.8L14 3.6Z", "#d9a07d"), line("M-2 7L19 9", alpha(EDGE, .7), 1.2)])
hand = shape([fill(circle(3, 0, 4), "#d9a07d")])
foot = shape([fill("M-6 -6Q-7 5 -2 6L16 6Q21 5 18 1L6 -6Z", "#06080e")])
order = [("upper_b", "upper_b", sleeve()), ("fore_b", "fore_b", cuff()), ("hand_b", "hand_b", hand), ("hair", "hair0", strip("hair", [4, 5, 3.5, .6], "#0a0c14", "#1d2438")), ("coat", "coat0", strip("coat", [9, 11, 13, 14, 9], "#0b0e18", "#1c2742")),
         ("thigh_b", "thigh_b", limb(53, 9, 7, "#080b13", 0)), ("shin_b", "shin_b", limb(52, 7, 4.4, "#080b13", 0)), ("foot_b", "foot_b", foot),
         ("sheath", "hip", sheath), ("hilt", "hip", hilt), ("thigh_f", "thigh_f", limb(53, 9.5, 7.2)), ("shin_f", "shin_f", limb(52, 7.2, 4.6)), ("foot_f", "foot_f", foot),
         ("skirt", "skirt0", strip("skirt", [9, 11, 12, 8], "#0e1220", "#202c4a")), ("trunk", "spine", limb(36, 11, 12)), ("chest", "chest", trunk_shape), ("sash", "hip", shape(sash["parts"], rotation=-86)),
         ("tail", "tail0", strip("tail", [5, 8, 8, 6, 1.5], "#c1281c", "#ff5a34")), ("face", "head", face), ("wrap", "neck", shape([fill("M-6 -10Q-8 0 -4 11Q6 14 12 9Q15 0 11 -11Q2 -14 -6 -10Z", "#e0301f"), line("M-3 11Q6 14 12 9", "#ff9a78", 1.3)])),
         ("scarf", "scarf0", strip("scarf", [5.5, 9.5, 10, 9, 8, 1.5], "#e8321f", "#ff6a3c")), ("hat", "head", hat),
         ("upper_f", "upper_f", sleeve()), ("fore_f", "fore_f", cuff()), ("hand_f", "hand_f", hand)]
rig("ronin", bones, order, ik=[{"id": "hand_f", "tip": "fore_f", "length": 2, "bend": 1, "foot": "hand_f"}, {"id": "hand_b", "tip": "fore_b", "length": 2, "bend": 1, "foot": "hand_b"},
                               {"id": "foot_f", "tip": "shin_f", "length": 2, "bend": -1, "foot": "foot_f"}, {"id": "foot_b", "tip": "shin_b", "length": 2, "bend": -1, "foot": "foot_b"}])


def gust(t, size):
    base = track(t, [(0, .9), (280, .8), (RISE, 1.6), (DRAW, 1.0), (480, 1.5), (508, .4), (LEAP, .2), (CUT, .1), (720, .8), (BURST - 1, .5, "h"), (BURST, 5.5, "o"), (BURST + 40, 1.6), (DAWN, .7)])
    return -size * base


def wind(size, lift):
    return lambda t, k: (gust(t, size) * (1 + .55 * math.sin(t * .13 - k * 5) + .3 * math.sin(t * .31 - k * 9)), -lift * abs(gust(t, 1)) + size * .62 * k * math.sin(t * .22 - k * 7))


neck = lambda t: trunk(t)[0]
waist = lambda t: trunk(t)[1]
SWAY = {"scarf": cloth(13, 13., neck, wind(.62, .12), 1.72, .955, 170), "tail": cloth(10, 12., neck, wind(.5, .04), 1.7, .95, 150), "coat": cloth(6, 13., waist, wind(.075, .0), 1.9, .9, 100),
        "skirt": cloth(5, 11., waist, wind(.05, .0), 1.94, .88, 92), "hair": cloth(6, 8., neck, wind(.26, .02), 1.85, .93, 110)}


def hero_tracks(a, b):
    tr = {"x": [PLACE[t][0] for t in range(a, b)], "y": [PLACE[t][1] for t in range(a, b)], "rotation": [POSE[t]["turn"] for t in range(a, b)]}
    P = POSE[a:b]
    tr["bone.hip.x"] = [q["hipx"] for q in P]
    tr["bone.hip.y"] = [q["hip"] for q in P]
    for n in ("spine", "chest", "head"): tr[f"bone.{n}.angle"] = [q[n] for q in P]
    for n, k, ankle in (("hand_f", "hf", 0), ("hand_b", "hb", 0), ("foot_f", "ff", -6), ("foot_b", "fb", -6)):
        tr[f"ik.{n}.x"] = [q[k][0] for q in P]
        tr[f"ik.{n}.y"] = [q[k][1] + ankle for q in P]
        tr[f"ik.{n}.rotation"] = [q[k][2] for q in P]
    tr["bone.grip.angle"] = [q["blade"] for q in P]
    for name, links in SWAY.items():
        for i in range(len(links[0])): tr[f"bone.{name}{i}.angle"] = [links[t][i] - POSE[t]["turn"] for t in range(a, b)]
    return tr


def hero_keys(a, b):
    keys = keys_of(hero_tracks(a, b), a)
    for k in keys:
        for v in k.get("ik", {}).values(): v["space"] = "actor"
    return keys


LIT = DRAW + 18
actor("hero", "ronin", "hero", merge(hero_keys(0, END), ink_keys, [{"t": 0, "slots": {"hilt": {"attachment": "a"}}}, {"t": LIT, "slots": {"hilt": {"attachment": ""}}}]))

# The blade: heat over steel, which grows out of the hilt when it is drawn.
L = 98
edge = f"M6 -2.2L{L - 9} -1.7Q{L - 2} -1 {L} 2.2L{L - 8} 2.4L6 2.6Z"
rig("sword", [{"id": "blade", "length": L, "stretch": {"min": 0, "max": 1}}], [
    ("heat", "blade", shape([fill(f"M0 -9Q{L * .6} -14 {L + 7} 0Q{L * .6} 14 0 9Z", radial(L * .5, 0, L * .62, (0, "#ff7a2aa0"), (1, "#ff3a1000")))]), {"blend": "add"}),
    ("steel", "blade", shape([fill(edge, linear(0, 0, L, 0, (0, "#ffb45a"), (.5, "#fff0c0"), (1, "#ffffff")))])),
    ("hilt", "blade", shape([fill(rect(-17, -2.4, 21, 4.8), "#c33327"), fill(rect(3, -6, 3.4, 12), "#ffcf70")]))])
actor("sword", "sword", "hero", merge([{"t": 0, "visible": False}, {"t": LIT, "visible": True}, {"t": LIT, "ease": "out", "bones": {"blade": {"length": 4}}}, {"t": LIT + 9, "bones": {"blade": {"length": L}}}], ink_keys),
      attach={"actor": "hero", "bone": "grip", "under": "upper_f"})
effects.append({"id": "blade_glow", "start": LIT, "duration": CUT - LIT, "layer": "hero", "target": {"actor": "sword"}, "kind": {"type": "filter", "filter": {"type": "glow", "color": "#ff7a2a", "radius": 13, "intensity": 1.5}}})
effects.append({"id": "blade_glow2", "start": CUT + 14, "duration": END - CUT - 14, "layer": "hero", "target": {"actor": "sword"}, "kind": {"type": "filter", "filter": {"type": "glow", "color": "#ff7a2a", "radius": 13, "intensity": 1.3}}})

# Afterimages of the dash, the run and the leap: the same rig, a few ticks behind.
for n, lag in enumerate((9, 6, 3)):
    a, b = 512, CUT
    keys = [dict(k, t=k["t"] + lag) for k in hero_keys(a - lag, b - lag)]
    actor(f"ghost{n}", "ronin", "stage", merge([{"t": 0, "visible": False, "tint": "#ff5a24ff"}, {"t": a, "visible": True}, {"t": b, "visible": False}], keys,
          [{"t": a, "opacity": 0}, {"t": a + 10, "opacity": .12 + .09 * n}, {"t": LEAP + 6, "opacity": .12 + .09 * n}, {"t": LEAP + 26, "opacity": .05 * (n + 1)}, {"t": LEAP + 40, "opacity": 0}]))


# ---- particles ----

def emit(id, start, duration, layer, target, *emitters, place="front", seed=1):
    effects.append({"id": id, "start": start, "duration": duration, "layer": layer, "target": target, "place": place, "seed": seed, "kind": {"type": "emitter", "emitters": list(emitters)}})


FIRE = ["#fff2c0", "#ffb04a", "#ff5a1a", "#7a1a08"]
DUST = ["#5d75a6", "#33466f", "#1a2744"]
spark = dict(look="streak", blend="add", colors=FIRE, size=[4, .5])
mote = dict(look="disc", blend="add", turbulence=1.6)
# Motes over the valley, night and dawn.
for i in range(18): emit(f"motes{i}", 0, DAWN, "fx", {"x": i * 210, "y": 880 - 40 * (i % 3)}, dict(mote, rate=.05, life=[120, 220], speed=[.4, 2.4], direction=-70, spread=150, drag=.01, size=[3.4, .5], colors=["#9fd0ff", "#5f90ff"], opacity=.6), seed=i + 1)
emit("steps", 0, 285, "stage", {"actor": "hero", "x": -10, "y": -2}, dict(rate=.3, life=[26, 46], speed=[.3, 1], direction=-165, spread=50, size=[9, 34], colors=DUST, look="puff", opacity=.35))
# The titan wakes.
for i, (x, n) in enumerate([(TX - 520, 2.2), (TX - 150, 2.6), (TX + 260, 2.4), (TX + 620, 2)]):
    emit(f"wake{i}", RISE - 14, 130, "ridge", {"x": x, "y": G - 50}, dict(rate=n, life=[50, 100], speed=[2, 8], direction=-90, spread=110, drag=.04, size=[70, 260], colors=DUST, look="puff", opacity=.5), place="behind", seed=i + 3)
    emit(f"rocks{i}", RISE - 4, 100, "ridge", {"x": x, "y": G - 70}, dict(rate=.7, life=[50, 80], speed=[9, 24], direction=-90, spread=80, gravity=.42, size=[20, 14], colors=["#22304f", "#0e1628"], look="shard"), place="behind", seed=i + 9)
emit("tremble", RISE - 34, 60, "stage", {"x": STAND, "y": G}, dict(rate=2.4, life=[14, 26], speed=[2, 6], direction=-90, spread=150, gravity=.4, size=[5, 3], colors=["#41598c", "#1a2744"], look="shard"))
emit("breath", DRAW - 26, 60, "titan", {"actor": "titan", "bone": "head", "x": 0, "y": 190}, dict(rate=3, life=[24, 50], speed=[3, 10], direction=100, spread=80, drag=.05, size=[30, 90], colors=["#ff9a4a", "#7a3a2a", "#2a2a3a"], look="puff", opacity=.35))
# The blade is lit.
emit("ignite", LIT, 20, "fx", {"actor": "sword", "bone": "blade", "x": -30}, dict(spark, burst=70, life=[14, 34], speed=[2, 11], spread=360, gravity=.12, drag=.05), dict(look="ring", burst=1, life=[12, 12], speed=[0, 0], size=[6, 130], colors=["#ffd08a", "#ff5a1a"], blend="add"),
     dict(look="disc", burst=1, life=[8, 8], speed=[0, 0], size=[90, 10], colors=["#ffe2a0"], blend="add", opacity=.5))
emit("embers", LIT, CUT - LIT, "fx", {"actor": "sword", "bone": "blade"}, dict(mote, rate=2.6, life=[16, 40], speed=[.3, 2], direction=-90, spread=160, gravity=-.03, size=[4, .4], colors=FIRE))
emit("embers2", CUT + 14, END - CUT - 14, "fx", {"actor": "sword", "bone": "blade", "x": -12}, dict(mote, rate=.8, life=[20, 50], speed=[.2, 1.1], direction=-90, spread=120, gravity=-.03, size=[2.6, .3], colors=FIRE))
# Dash, slam and run.
emit("kick", 507, 6, "stage", {"x": STAND - 20, "y": G - 4}, dict(burst=16, life=[16, 34], speed=[2, 9], direction=-168, spread=40, drag=.1, size=[16, 60], colors=DUST, look="puff", opacity=.6))
fist = {"x": T_PLANT["hand_l"][0] - 40, "y": G - 6}
emit("slam", SLAM, 60, "stage", fist, dict(burst=46, life=[30, 70], speed=[5, 26], direction=-90, spread=176, drag=.09, size=[50, 230], colors=["#7288b8", "#33466f", "#16213c"], look="puff", opacity=.6),
     dict(burst=46, life=[34, 70], speed=[12, 40], direction=-90, spread=130, gravity=.9, size=[24, 14], colors=["#2f426b", "#0c1322"], look="shard"), dict(spark, burst=60, life=[14, 36], speed=[14, 44], direction=-90, spread=170, gravity=.5, size=[7, 1]),
     dict(look="ring", burst=1, life=[13, 13], speed=[0, 0], size=[60, 900], colors=["#ffd9a0", "#ff7a2a"], blend="add", opacity=.8))
emit("sprint", LAND, LEAP - LAND, "stage", {"actor": "hero"}, dict(spark, rate=3.4, life=[9, 22], speed=[3, 11], direction=150, spread=70, gravity=.3, size=[3.4, .6]), dict(rate=.8, life=[14, 28], speed=[1, 3], direction=150, spread=60, size=[10, 40], colors=DUST, look="puff", opacity=.5))
emit("jump", LEAP, 6, "stage", {"actor": "hero"}, dict(burst=20, life=[16, 36], speed=[3, 12], direction=140, spread=80, drag=.08, size=[20, 80], colors=DUST, look="puff", opacity=.6), dict(spark, burst=36, life=[12, 28], speed=[5, 18], direction=130, spread=90, gravity=.3))
# Landing, the long breath, the burst.
emit("skid", CUT + 13, 20, "stage", {"x": FEET[0], "y": G - 4}, dict(burst=24, life=[24, 52], speed=[3, 14], direction=-60, spread=150, drag=.1, size=[18, 90], colors=DUST, look="puff", opacity=.55), dict(spark, burst=30, life=[10, 26], speed=[6, 18], direction=-150, spread=60, gravity=.3))
CORE = TITAN[BURST]["core"]
emit("leak", 756, BURST - 756, "fx", {"x": CORE[0], "y": CORE[1]}, dict(spark, rate=4, life=[14, 30], speed=[8, 30], spread=360, size=[8, 1], drag=.03), dict(mote, rate=4, life=[20, 50], speed=[4, 16], spread=360, drag=.04, size=[12, 1], colors=FIRE))
effects.append({"id": "blast", "start": BURST, "duration": 90, "layer": "fx", "target": {"x": CORE[0], "y": CORE[1]}, "kind": {"type": "explosion", "style": "fireball", "size": 5, "intensity": 1.2, "density": 1.5, "debris": 1.5, "smoke": 0}})
emit("shock", BURST, 200, "fx", {"x": CORE[0], "y": CORE[1]}, dict(look="ring", burst=1, life=[22, 22], speed=[0, 0], size=[100, 2900], colors=["#fff2d0", "#ff9a4a"], blend="add", opacity=.8), dict(look="ring", burst=1, delay=5, life=[26, 26], speed=[0, 0], size=[60, 2300], colors=["#ffb46a", "#ff4a1a"], blend="add", opacity=.5),
     dict(spark, burst=240, life=[30, 80], speed=[16, 80], spread=360, gravity=.35, drag=.03, size=[12, 1]), dict(mote, burst=420, life=[70, 230], speed=[4, 58], spread=360, drag=.05, gravity=-.012, size=[10, 1], colors=["#fff6d8", "#ffc46a", "#ff7a2a"]))
# What it was made of drifts up and becomes the morning.
for i in range(24): emit(f"souls{i}", BURST + 20, END - BURST - 20, "fx", {"x": 1700 + i * 95, "y": G - 20 - 60 * (i % 4)}, dict(mote, rate=.07, life=[90, 200], speed=[.5, 3], direction=-90, spread=90, gravity=-.01, size=[5, .6], colors=["#ffe2a0", "#ffa04a", "#ff6a2a"], opacity=.85), seed=i + 1)
emit("petals", DAWN, END - DAWN, "fx", {"x": 3750, "y": 330}, dict(rate=.5, life=[110, 190], speed=[5, 11], direction=163, spread=46, gravity=.012, size=[9, 7], colors=["#ffd0c0", "#ff9a8a"], look="shard", opacity=.85, turbulence=2))

# ---- the rubble of the titan ----

for i in range(7):
    a, hot = boulder(-52, 52, 46, 42, -90, 300 + i, 9, 4, crack=.55)
    rig(f"rubble{i}", [{"id": "b"}], [("s", "b", a), ("hot", "b", hot, {"blend": "add"})])
places = []
P = TITAN[BURST]
for a, b, w, n in [("neck", "core", 330, 12), ("core", None, 260, 10), ("shoulder_l", "elbow_l", 100, 7), ("elbow_l", "hand_l", 100, 7), ("shoulder_r", "elbow_r", 100, 7), ("elbow_r", None, 100, 5), ("neck", "head", 120, 6)]:
    for _ in range(n):
        q = P[a]
        e = P[b] if b in P and isinstance(P[b], tuple) else (q[0], q[1] + (380 if a != "neck" else -260))
        k = rnd.random()
        places.append((mix(q[0], e[0], k) + rnd.uniform(-w, w), mix(q[1], e[1], k) + rnd.uniform(-60, 60)))
for i, (x, y) in enumerate(places):
    s = rnd.uniform(.5, 1.9)
    dx, dy = x - CORE[0], y - CORE[1]
    d = math.hypot(dx, dy) + 60
    v = rnd.uniform(8, 24)
    vx, vy, spin, r = dx / d * v * 1.3, dy / d * v - rnd.uniform(4, 14), rnd.uniform(-7, 7), rnd.uniform(0, 360)
    if 2560 < x + vx * 46 < 3300: vx += 14 if x + vx * 46 > 2930 else -14
    front = i % 4 == 0
    floor = G + (18 if front else -8) - 22 * s
    tr = {"x": [], "y": [], "rotation": []}
    for t in range(BURST, END):
        for n, value in zip(tr, (x, y, r)): tr[n].append(value)
        x, y, r, vy = x + vx, y + vy, r + spin, vy + 1.05
        if y > floor and vy > 0:
            y, vy, vx, spin = floor, -vy * .28 if vy > 4 else 0, vx * .5, spin * .4
            if vy == 0: vx = spin = 0
    actor(f"rubble{i}", f"rubble{i % 7}", "stage" if front else "ridge", merge(keys_of(tr, BURST), shows((BURST, END)), [{"t": BURST, "scale": round(s, 2)}, {"t": BURST, "slots": {"hot": {"opacity": 1}}}, {"t": BURST + 90, "slots": {"hot": {"opacity": .0}}}],
          [{"t": BURST + 40, "tint": "#4a244400"}, {"t": DAWN + 30, "tint": "#4a2444a0"}]))

# ---- the cut: ink frames and the stroke ----

prop("white", [fill(BIG, "#ffffff")])
prop("black", [fill(BIG, "#000000")])
prop("red", [fill(BIG, "#ff2a14")])
full = lambda t: (960, 540, 1, 0)
on_screen("ink1", "red", "flat", full, spans=[(CUT, CUT + 5), (CUT + 9, CUT + 14)])
on_screen("ink2", "black", "flat", full, spans=[(CUT + 5, CUT + 9)])
stroke = lambda w: f"M-1500 -8Q-200 {-w} 1500 0Q-200 {w} -1500 8Z"
prop("stroke", [fill(stroke(60), "#ffffff")])
on_screen("stroke", "stroke", "over", lambda t: (980, 500, track(t, [(CUT, .4, "o"), (CUT + 4, 1.1)]), 52), spans=[(CUT, CUT + 14)], opacity=lambda t: track(t, [(CUT + 9, 1), (CUT + 14, 0)]))
# The wound it leaves, seen when the titan is next in view.
prop("wound", [fill("M-620 -5Q-100 -46 620 0Q-100 46 -620 5Z", radial(0, 0, 620, (0, "#ff7a22c0"), (1, "#ff3a0a30"))), fill("M-600 -2Q-100 -17 600 0Q-100 17 -600 2Z", "#fff6da")], blend="add")
for t0 in (CUT + 14,):
    tr = {"x": [], "y": [], "rotation": [], "scale": [], "opacity": []}
    for t in range(t0, BURST + 2):
        c = TITAN[t]["core"]
        for n, v in zip(tr, (c[0], c[1], 52 + TITAN[t]["chest"] + 90, .9 + .5 * ramp(t, 760, BURST), track(t, [(t0, .5), (750, .35), (BURST, 1)]))): tr[n].append(v)
    actor("wound", "wound", "titan", merge(keys_of(tr, t0), shows((t0, BURST + 1))))
# Light through the breaking stone.
rays = ""
for i in range(18):
    a, w = i * 20 + rnd.uniform(-7, 7), rnd.uniform(1.6, 5)
    rays += poly([(0, 0), rot(2600, 0, a - w), rot(2600, 0, a + w)])
prop("rays", [fill(rays, radial(0, 0, 2400, (0, "#fff0c0d0"), (.25, "#ff8a2a78"), (1, "#ff6a1c00")))], blend="add")
span = range(766, BURST + 40)
tr = {"rotation": [(t - 766) * .5 for t in span], "opacity": [clamp(track(t, [(766, 0), (BURST, .95), (BURST + 8, 1), (BURST + 40, 0)])) for t in span], "scale": [track(t, [(766, .15), (BURST, 1)]) for t in span]}
actor("rays", "rays", "fx", merge(keys_of(tr, 766), [{"t": 766, "x": CORE[0], "y": CORE[1]}], shows((766, BURST + 40))))
on_screen("flash", "white", "over", full, spans=[(LIT, LIT + 6), (SLAM, SLAM + 6), (CUT + 14, CUT + 24), (BURST - 5, BURST + 34)],
          opacity=lambda t: track(t, [(LIT, .5), (LIT + 6, 0)]) if t < 500 else track(t, [(SLAM, .55), (SLAM + 6, 0)]) if t < 600 else track(t, [(CUT + 14, .9), (CUT + 24, 0)]) if t < 760 else track(t, [(BURST - 5, 0), (BURST, 1, "h"), (BURST + 5, 1, "l"), (BURST + 34, 0)]))

# ---- frame: bars, title, fades ----

prop("bars", [fill(rect(-1100, -700, 2200, 292) + rect(-1100, 408, 2200, 292), "#000000")])
on_screen("bars", "bars", "over", full)
shade = radial(0, 0, 1150, (0, "#00000000"), (.55, "#00000000"), (1, "#000000a8"))
prop("vignette", [fill(BIG, shade)])
on_screen("vignette", "vignette", "over", full, opacity=lambda t: mix(1, .45, ramp(t, DAWN - 20, DAWN + 40)))
on_screen("fade", "black", "over", full, spans=[(0, 40), (END - 24, END)], opacity=lambda t: 1 - ramp(t, 4, 38) if t < 60 else ramp(t, END - 22, END - 3))

GLYPHS = {"E": ("M1 0H0V1H1M0 .5H.8", 1), "M": ("M0 1V0L.6 .62L1.2 0V1", 1.2), "B": ("M0 0V1H.55A.27 .27 0 0 0 .55 .46H0M.5 .46A.23 .23 0 0 0 .5 0H0", .82), "R": ("M0 1V0H.55A.28 .28 0 0 1 .55 .56H0M.45 .56L.86 1", .86), "F": ("M0 1V0H.95M0 .5H.75", .95),
          "A": ("M0 1L.55 0L1.1 1M.2 .66H.9", 1.1), "L": ("M0 0V1H.85", .85), "O": ("M.5 0A.5 .5 0 0 0 .5 1A.5 .5 0 0 0 .5 0", 1), "D": ("M0 0V1H.4A.5 .5 0 0 0 .4 0Z", .9), "Y": ("M0 0L.5 .5L1 0M.5 .5V1", 1), "N": ("M0 1V0L.9 1V0", .9), "I": ("M0 0V1", 0), "J": ("M.6 0V.7A.3 .3 0 0 1 0 .7", .6),
          "S": ("M.8 .14A.36 .26 0 1 0 .4 .5A.36 .25 0 1 1 0 .86", .8), "T": ("M0 0H.9M.45 0V1", .9), "U": ("M0 0V.6A.4 .4 0 0 0 .8 .6V0", .8)}


def lettering(text, size, gap):
    x, out = 0.0, []
    for c in text:
        if c == " ": x += size * .7 + gap; continue
        out.append((c, x + GLYPHS[c][1] * size / 2))
        x += GLYPHS[c][1] * size + gap
    return [(c, p - (x - gap) / 2) for c, p in out]


def glyph(c, size, w, color):
    d, width = GLYPHS[c]
    return {**line(d, color, w / size), "cap": "butt", "join": "miter"}, dict(scale_x=size, scale_y=size, x=-width * size / 2, y=-size / 2)


SHOW = 996
for c in sorted(set("EMBERFALL")):
    part, at = glyph(c, 92, 8.5, "#fffaf0")
    rig(f"big{c}", [{"id": "b"}], [("s", "b", shape([part], **at))])
for i, (c, x) in enumerate(lettering("EMBERFALL", 92, 46)):
    a = SHOW + i * 4
    on_screen(f"title{i}", f"big{c}", "over", lambda t, x=x, a=a: (960 + x * (1 + .05 * ramp(t, a, END)), 214 + 26 * (1 - out3((t - a) / 24)), 1, 0), spans=[(a, END)], opacity=lambda t, a=a: ramp(t, a, a + 22))
    effects.append({"id": f"title{i}", "start": a, "duration": END - a, "layer": "over", "target": {"actor": f"title{i}"}, "kind": {"type": "filter", "filter": {"type": "glow", "color": "#ff8a3c", "radius": 16, "intensity": 1.1}}})
small = []
for c, x in lettering("RENDERED BY BLOODYMARY FROM ONE JSON FILE", 15, 10):
    d, width = GLYPHS[c]
    small.append((c, x))
bones_s = [{"id": f"b{i}", "x": round(x, 2)} for i, (_, x) in enumerate(small)]
rig("small", bones_s, [(f"s{i}", f"b{i}", (lambda p: shape([p[0]], **p[1]))(glyph(c, 15, 1.9, "#fff6e6"))) for i, (c, _) in enumerate(small)])
on_screen("small", "small", "over", lambda t: (960, 296, 1, 0), spans=[(SHOW + 46, END)], opacity=lambda t: .95 * ramp(t, SHOW + 46, SHOW + 72))

# Birds that leave when the ground begins to shake.
rig("bird", [{"id": "l", "length": 15, "angle": 205}, {"id": "r", "length": 15, "angle": -25}], [("l", "l", limb(15, 1.8, .4, "#0a1224", 0)), ("r", "r", limb(15, 1.8, .4, "#0a1224", 0))],
    clips=[{"id": "flap", "duration": 10, "keys": [{"t": 0, "ease": "inout", "bones": {"l": {"angle": 215}, "r": {"angle": -35}}}, {"t": 5, "ease": "inout", "bones": {"l": {"angle": 155}, "r": {"angle": 25}}}, {"t": 9, "ease": "inout", "bones": {"l": {"angle": 213}, "r": {"angle": -33}}}]}])
for i in range(16):
    x, y, late = 1500 + rnd.uniform(-380, 900), G - 120 - rnd.uniform(0, 120), rnd.randrange(1, 13)
    actor(f"bird{i}", "bird", "ridge", merge([{"t": 0, "visible": False}, {"t": 292, "visible": True, "x": x, "y": y, "scale": round(rnd.uniform(.9, 1.7), 2)}, {"t": 292 + late, "x": x, "y": y, "ease": "in"}, {"t": 400, "x": x - rnd.uniform(500, 1500), "y": y - rnd.uniform(500, 1000)}, {"t": 402, "visible": False}]),
          play=[{"clip": "flap", "start": rnd.randrange(10), "speed": round(rnd.uniform(.9, 1.5), 2)}])

cam = {"x": [c[0] for c in CAM], "y": [c[1] for c in CAM], "zoom": [c[2] for c in CAM], "angle": [c[3] for c in CAM]}
scene = {"bm": 1, "canvas": {"width": W, "height": H, "fps": FPS, "background": solid("#050716")}, "duration": END, "rigs": rigs, "layers": layers, "actors": actors,
         "camera": {"keys": [{"t": t, "turn": "exact", **{k: round(v[t], 4) for k, v in cam.items()}} for t in range(END)]}, "effects": effects}
out = sys.argv[1] if len(sys.argv) > 1 else "out/emberfall.json"
with open(out, "w") as f: json.dump(scene, f, separators=(",", ":"))
bones = sum(len(next(r for r in rigs if r["id"] == a["rig"])["bones"]) for a in actors)
print(f"{out}: {len(json.dumps(scene)) // 1024} KiB, {END} frames, {len(rigs)} rigs, {len(actors)} actors, {bones} bones, {len(effects)} effects")
