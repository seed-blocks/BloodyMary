"""Act 3. The screen melts and runs down the sheet into five letters, which it fills: Blood. Then the view goes through one of them."""

import math

from PIL import ImageFont

import origin
from common import FLAT, FONTS, LEAD, Stage, shape, smooth, solid
from film import screen, sheet

MELT, ARRIVE, FULL, DIVE, END = 3, 34, 84, 148, 188


def build(tall):
    s = Stage("blood", tall, END + 1)
    at, q = s.at, s.at(1, .62)
    way = s.H  # so far down the sheet stand the letters
    x, y, w, h = screen(s)
    size, wx, wy = at((520, 800, 640 + way), (262, 390, 700 + way))
    s.layer("letters"), s.layer("liquid", matte={"by": "letters"}), s.layer("line"), s.layer("ink"), s.layer("front"), s.layer("pad")

    # The hole in the second o, through which the view leaves
    font = ImageFont.truetype(FONTS / "Sansita-Black.ttf", 1000)
    left = wx - font.getlength("Blood") / 2000 * size
    l, t, r, b = font.getbbox("o", anchor="ls")
    ox, oy = left + (font.getlength("Blo") + (l + r) / 2) / 1000 * size, wy + (t + b) / 2000 * size

    def view(t):
        down = way * smooth((t - 12) / 30)
        if t <= DIVE:
            return s.W / 2, s.H / 2 + down, 1
        e = smooth((t - DIVE) / (END - DIVE))
        z = 34 ** e
        return ox + (s.W / 2 - ox) * (1 - e) / z, oy + (s.H / 2 + way - oy) * (1 - e) / z, z

    s.more["camera"] = {"keys": [dict(zip(("t", "x", "y", "zoom"), (t, *(round(v, 4) for v in view(t))))) for t in range(0, END + 1)]}
    s.cam = lambda t: round(way * smooth((t - 12) / 30), 1)

    # Paint that runs: columns that let go one after the other. The effect `liquid` keeps them one body, with soft fingers
    n = at(22, 13)
    wide = w / n
    round_ = lambda a, b, c, d, r: f"M{a + r} {b}H{c - r}A{r} {r} 0 0 1 {c} {b + r}V{d - r}A{r} {r} 0 0 1 {c - r} {d}H{a + r}A{r} {r} 0 0 1 {a} {d - r}V{b + r}A{r} {r} 0 0 1 {a + r} {b}Z"
    column = shape({"d": round_(0, 0, round(wide * 1.12, 1), h, round(wide * .5, 1)), "fill": solid(FLAT)})
    s.rigs.append({"id": "run", "bones": [{"id": "o"}, *({"id": f"c{i}", "parent": "o", "x": round(x + wide * (i - .06), 1), "y": y} for i in range(n))], "slots": [{"id": f"c{i}", "bone": f"c{i}", "shape": column} for i in range(n)]})
    pull = [1.1 + .3 * math.sin(i * 1.15 + .8) + .22 * math.sin(i * 2.5) for i in range(n)]
    late = [3 + 3 * math.sin(i * .8) for i in range(n)]
    drop = lambda i, t: y + .5 * (2.0 * way / 42 ** 2) * pull[i] * max(t - MELT - late[i], 0) ** 2
    keys = [{"t": 0, "x": 0, "y": 0, "opacity": 0, "ease": "hold"}, {"t": MELT, "opacity": 1}, *({"t": t, "bones": {f"c{i}": {"y": round(drop(i, t), 1)} for i in range(n)}} for t in range(MELT, 62, 2))]
    s.rig("still", [{"id": "s", "bone": "o", "shape": shape({"d": sheet(s), "fill": solid(FLAT)})}])
    s.actor("still", "ink", [{"t": 0, "x": 0, "y": 0, "ease": "hold"}, {"t": MELT + 1, "opacity": 0}])
    s.actor("run", "ink", keys)
    s.effects.append({"id": "wet", "start": MELT, "duration": 62 - MELT, "target": {"actor": "run"}, "layer": "ink", "kind": {"type": "liquid", "slots": [f"c{i}" for i in range(n)], "fill": solid(FLAT), "smoothing": .9}})

    letters = {"type": "text", "asset": s.font(), "text": "Blood", "size": size, "align": "center"}
    s.rig("letters", [{"id": "s", "bone": "o", "shape": {**letters, "fill": solid("#ffffff")}}])
    s.actor("letters", "letters", [{"t": 0, "x": wx, "y": wy}])
    s.rig("outline", [{"id": "s", "bone": "o", "shape": {**letters, "fill": solid("#ffffff00"), "stroke": solid(LEAD), "stroke_width": round(2.4 * q + .6, 1)}}])
    s.actor("outline", "line", [{"t": 0, "x": wx, "y": wy, "opacity": .8}, {"t": DIVE, "opacity": .8}, {"t": DIVE + 10, "opacity": 0}])
    low, high = wy + size * .06, wy - size * .82
    s.rig("vat", [{"id": "s", "bone": "o", "shape": shape()}])
    s.actor("vat", "liquid", [{"t": 0, "x": 0, "y": 0}])
    pour = {"type": "liquid", "fill": solid(FLAT), "surface": {"y": round(low), "to": round(high), "duration": FULL - ARRIVE, "ease": "out", "waves": [{"height": round(13 * q, 1), "length": round(330 * q), "speed": 9}, {"height": round(7 * q, 1), "length": round(190 * q), "speed": -6}]}}
    s.effects.append({"id": "blood", "start": ARRIVE, "duration": END + 1 - ARRIVE, "target": {"actor": "vat"}, "layer": "liquid", "kind": pour})
    s.quote("waves", pour["surface"]["waves"])

    tx, ty, ts = at((214, 946 + way, .56), (150, 1300 + way, .56))
    s.tomato(tx, ty, ts, [(0, "right"), (FULL - 20, "shut"), (FULL - 16, "open"), (FULL + 22, "shut"), (FULL + 26, "open")])
    # What the next act begins with stands in the hole of the o
    px, py = origin.corner(s)
    origin.pad(s, "pad", "pad", round(ox + (px - s.W / 2) / 34, 4), round(oy + (py - s.H / 2) / 34, 4), 1 / 34)
    s.beats = {"written": (ARRIVE + 14, DIVE + 4), "dramatic": (FULL - 18, FULL + 8), "language": (FULL + 10, DIVE + 4), "course": (FULL + 32, DIVE + 4), "line": (ARRIVE + 22, DIVE + 4)}
    s.best = FULL + 40
    return s
