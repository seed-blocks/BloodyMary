"""The packs of the launch film: Mary, her old take, the horse, the night and the words.

Everything here is drawing: colours, paths and rest poses. Motion belongs to the scene."""

PAPER, INK = "#f5f7f4", "#06171c"
MOON, GOLD, RED = "#ffe9c4", "#ffc247", "#f0403a"


def solid(c):
    return {"type": "solid", "color": c}


def linear(x1, y1, x2, y2, *stops):
    return {"type": "linear", "x1": x1, "y1": y1, "x2": x2, "y2": y2, "stops": [{"at": a, "color": c} for a, c in stops]}


def radial(cx, cy, r, *stops):
    return {"type": "radial", "cx": cx, "cy": cy, "r": r, "stops": [{"at": a, "color": c} for a, c in stops]}


def part(d, fill=None, stroke=None, width=1, **more):
    p = {"d": d, **more}
    if fill:
        p["fill"] = solid(fill) if isinstance(fill, str) else fill
    if stroke:
        p.update(stroke=solid(stroke) if isinstance(stroke, str) else stroke, stroke_width=width)
        p.setdefault("cap", "round")
        p.setdefault("join", "round")
    return p


def shape(*parts):
    return {"type": "shape", "parts": list(parts)}


def prop(id, *slots, **more):
    """A rig of one bone: (slot name, attachment) from back to front."""
    return {"id": id, "bones": [{"id": "b"}], "slots": [{"id": n, "bone": "b", "shape": a} for n, a in slots], **more}


def rect(x, y, w, h):
    return f"M{x} {y}h{w}v{h}h{-w}Z"


def rounded(x, y, w, h, r):
    return (f"M{x + r} {y}h{w - 2 * r}a{r} {r} 0 0 1 {r} {r}v{h - 2 * r}a{r} {r} 0 0 1 {-r} {r}"
            f"h{-(w - 2 * r)}a{r} {r} 0 0 1 {-r} {-r}v{-(h - 2 * r)}a{r} {r} 0 0 1 {r} {-r}Z")


def circle(x, y, r):
    return f"M{x - r} {y}a{r} {r} 0 1 1 {2 * r} 0a{r} {r} 0 1 1 {-2 * r} 0Z"


# ---------------------------------------------------------------- the night
GROUND = 880          # the canvas y that everybody stands on
FAR = "C200 560 330 470 520 480C700 490 780 610 980 600C1180 590 1290 440 1500 430C1720 420 1800 590 2000 610C2180 625 2260 640 2400 640"
MID = "C160 700 300 640 470 650C660 660 760 760 960 750C1130 742 1220 660 1420 672C1610 684 1720 770 1900 772C2090 774 2220 740 2400 740"


def tree(x, y, s, lean=1):
    """A bare, crooked tree: a trunk and its boughs, each a tapering limb of two curves."""
    def limb(ax, ay, bx, by, cx, cy, w, tip=1.5):
        p = lambda a, b: f"{round(x + a * s * lean, 1)} {round(y + b * s, 1)}"
        return (f"M{p(ax - w, ay)}Q{p(bx - w * .7, by)} {p(cx - tip, cy)}L{p(cx + tip, cy)}Q{p(bx + w * .7, by)} {p(ax + w, ay)}Z")
    return "".join(limb(*a) for a in (
        (0, 4, -26, -120, 16, -210, 17, 8), (14, -196, 34, -270, -6, -372, 9), (-6, -118, -66, -150, -104, -238, 8), (-74, -176, -112, -176, -150, -206, 4),
        (14, -200, 76, -224, 118, -310, 8), (84, -248, 132, -250, 168, -276, 4), (10, -290, 52, -316, 58, -380, 4.5), (6, -316, -36, -336, -52, -392, 4),
        (-96, -212, -86, -244, -98, -282, 3), (106, -280, 98, -316, 106, -350, 3)))


def tuft(x, y, s):
    return (f"M{x - 14 * s} {y}Q{x - 16 * s} {y - 22 * s} {x - 26 * s} {y - 34 * s}Q{x - 8 * s} {y - 24 * s} {x - 5 * s} {y - 6 * s}"
            f"Q{x - 4 * s} {y - 36 * s} {x + 4 * s} {y - 52 * s}Q{x + 6 * s} {y - 26 * s} {x + 6 * s} {y - 6 * s}"
            f"Q{x + 12 * s} {y - 24 * s} {x + 28 * s} {y - 32 * s}Q{x + 18 * s} {y - 18 * s} {x + 16 * s} {y}Z")


STARS = [(120, 90, 3), (310, 210, 2), (470, 70, 2.5), (640, 260, 2), (730, 120, 3.5), (905, 60, 2), (1010, 230, 2.5), (1705, 90, 3),
         (1800, 260, 2), (1880, 130, 2.5), (60, 330, 2), (230, 400, 2.5), (560, 390, 2), (840, 360, 2), (1150, 90, 2), (1640, 330, 2)]


def world():
    top = lambda d, y0: f"M0 {y0}{d}"
    return {"about": "A night with one light: a large moon behind hills, bare trees and an open road",
            "rigs": [
        prop("sky", ("sky", shape(part(rect(-40, -40, 2000, 1160), linear(0, 0, 0, 900, (0, "#04161d"), (0.42, "#0b3b45"), (0.78, "#2f8480"), (1, "#a9d3b4"))))),
             ("stars", shape(*[part(circle(x, y, r), "#fff4dd") for x, y, r in STARS]))),
        prop("moon", ("halo", shape(part(circle(0, 0, 640), radial(0, 0, 640, (0, "#ffe9c4b0"), (0.34, "#ffe2b080"), (0.6, "#bfe0c030"), (1, "#7fc0b000"))))),
             ("disc", shape(part(circle(0, 0, 210), radial(-60, -70, 330, (0, "#fff8e8"), (0.6, MOON), (1, "#f6c99a"))),
                            part(circle(-70, -40, 34), "#f3d3a266"), part(circle(50, 60, 52), "#f3d3a266"), part(circle(80, -70, 22), "#f3d3a266"), part(circle(-40, 90, 18), "#f3d3a266")))),
        prop("far", ("body", shape(part(top(FAR, 640) + "V1300H0Z", linear(0, 430, 0, 900, (0, "#2f8781"), (1, "#165a5e")))),),
             ("rim", shape(part(top(FAR, 640), None, "#c4ead0", 4)))),
        prop("mid", ("body", shape(part(top(MID, 740) + "V1300H0Z", linear(0, 640, 0, 940, (0, "#14555b"), (1, "#0b383f")))),),
             ("rim", shape(part(top(MID, 740), None, "#5fb3a6", 3)))),
        prop("trees", ("t", shape(part(tree(220, 850, 1.25), "#082a31"), part(tree(980, 850, 0.9, -1), "#0a3038"), part(tree(1660, 850, 1.5, -1), "#082a31"),
                                  part(tree(2150, 850, 0.8), "#0a3038"), part("M0 846Q600 826 1200 846T2400 846V1300H0Z", "#082a31")))),
        prop("ground", ("body", shape(part(f"M0 {GROUND - 8}H2400V2200H0Z", linear(0, GROUND, 0, 1120, (0, "#0c3038"), (0.25, "#08222a"), (1, "#041318"))))),
             ("edge", shape(part(f"M0 {GROUND - 8}H2400", None, "#7fc7b4", 5))),
             ("tufts", shape(*[part(tuft(x, GROUND - 4, s), "#08222a") for x, s in ((90, 1), (410, .7), (760, 1.1), (1180, .8), (1540, 1.2), (1930, .7), (2240, 1))])),
             ("stones", shape(*[part(f"M{x} {y}h{w}", None, "#1f5a60", 6) for x, y, w in ((150, 930, 90), (520, 985, 150), (980, 940, 60), (1330, 1010, 180), (1720, 935, 110), (2080, 990, 130))]))),
        prop("fore", ("g", shape(*[part(tuft(x, 1110, s), "#030e12") for x, s in ((200, 5), (900, 3.6), (1500, 5.4), (2300, 4.2), (3000, 5))]))),
    ]}


# ---------------------------------------------------------------- the cast
def cast():
    mary = {"skin": "#ffd0b0", "skinshade": "#e79a86", "top": RED, "sleeve": RED, "shade": "#b9244a", "trim": "#7d1540", "scarf": GOLD, "scarfshade": "#e08a2c",
            "hair": "#3b1a4f", "hairlight": "#8a4a96", "hairdark": "#260f36", "brow": "#1f0a2a", "pants": "#2b2f5e", "pantshade": "#1b1d42",
            "iris": "#2b9a8c", "irisdark": "#0d4450", "sole": RED, "shoe": "#fff4e6", "shirt": "#fff4e6"}
    draft = {"skin": "#c9c6d2", "skinshade": "#aeaabb", "skinline": "#8e8a9e", "lid": "#bbb7c6", "blush": "#aaa6b800", "blushline": "#aaa6b800",
             "hair": "#77738a", "hairlight": "#918da3", "hairdark": "#625e74", "brow": "#4d495e", "iris": "#8e8a9e", "irisdark": "#4d495e",
             "ink": "#4d495e", "mouth": "#625e74", "tongue": "#918da3", "lip": "#625e74", "top": "#9f9bb0", "sleeve": "#9f9bb0", "shade": "#85819a",
             "trim": "#6d6980", "shirt": "#d9d7e0", "scarf": "#b7b3c4", "scarfshade": "#9a96aa", "pants": "#7c788f", "pantshade": "#686479",
             "shoe": "#d9d7e0", "shoetoe": "#e4e2ea", "shoeline": "#a5a1b4", "sole": "#85819a"}
    shade = {k: "#0c2a30" for k in draft} | {"pants": "#081d22", "pantshade": "#061519", "shade": "#081d22", "hair": "#061519", "hairlight": "#12383e", "hairdark": "#040f12", "iris": "#fff8e8", "irisdark": "#fff8e8",
                                              "white": "#fff8e8", "whiteshade": "#fff8e8", "ink": "#061519", "brow": "#040f12", "scarf": "#123c42", "mouth": "#fff8e8", "lip": "#040f12", "blush": "#00000000", "blushline": "#00000000"}
    return {"about": "Mary, who invented this, and her old take", "use": [{"from": "./figure.json", "rigs": ["humanoid"]}], "rigs": [
        {"id": "mary", "extends": "humanoid", "palette": mary},
        {"id": "old", "extends": "humanoid", "palette": draft},
        {"id": "shade", "extends": "humanoid", "palette": shade},
    ]}


def horse():
    """The horse of `bm new horse` in moonlight, with a rein to hold and a place to sit."""
    pale = {"coat": "#fff1da", "dark": "#e3cfb4", "light": "#fff8ea", "muzzle": "#e0b9a0", "ear": "#fff1da", "inner": "#e7a893", "paw": "#d9c2a6",
            "nose": "#a8705f", "eye": "#1f0a2a", "line": "#c9ae92", "mouth": "#a8705f", "hair": "#e4573f", "hoof": "#6b4a48"}
    return {"id": "pale", "extends": "horse", "palette": pale,
            "bones": [{"id": "seat", "parent": "croup", "x": 6, "y": -8}, {"id": "hold", "parent": "back", "x": 12, "y": -44}, {"id": "bit", "parent": "neck_top", "x": 6, "y": 46},
                      {"id": "rein", "parent": "back", "length": 60, "stretch": {"min": 0.2, "max": 4}}],
            "connectors": [{"bone": "rein", "from": "hold", "to": "bit"}],
            "slots": [{"id": "rein", "bone": "rein", "shape": {"type": "capsule", "width": 3.5, "color": RED}}]}


# The outline of the galloping horse 42 ticks after it sets off, counted from the tip of its croup.
GALLOP = ("M450 -189L429 -169L425 -169L424 -193L419 -208L404 -189L392 -162L379 -160L375 -174L360 -177L327 -169L254 -113L196 -56L179 -53L169 -47L59 -28L7 -29L-58 -42L-109 -39L-139 -24L-197 -4L-241 19L-268 38L-299 67L-317 93L-323 113L-304 111L-268 97L-228 72L-179 34L-174 35L-175 50L-170 68L-157 87L-"
          "138 97L-137 103L-147 114L-191 147L-205 175L-259 207L-268 219L-271 246L-284 260L-254 281L-243 225L-226 209L-214 203L-215 218L-226 254L-224 286L-234 301L-199 315L-202 240L-189 188L-167 180L-131 159L-66 135L-50 123L-40 110L106 126L147 125L194 115L202 135L236 181L253 212L263 245L265 265L279 "
          "291L277 312L315 311L288 254L284 253L279 242L264 183L265 177L280 184L303 203L326 232L352 273L351 292L388 288L357 233L351 233L337 219L310 178L260 128L260 119L272 108L288 82L289 53L315 22L345 -32L376 -69L393 -62L410 -42L466 -3L477 -3L483 -9L494 -11L503 -20L505 -30L499 -47L440 -130L451 -161Z")


def moonball():
    """A drop of the moon that turns into a horse."""
    return prop("moonball", ("glow", shape(part(circle(0, 0, 200), radial(0, 0, 200, (0, "#ffe9c4c0"), (0.45, "#ffe2b050"), (1, "#ffe2b000"))))),
                ("ball", shape(part(circle(0, 0, 58), "#fff4dc"))),
                skins=[{"id": "default", "parts": [{"slot": "ball", "name": "horse", "shape": shape(part(GALLOP, "#fff4dc"))}]}])


# ---------------------------------------------------------------- the ink
def wave():
    """A breaking wave of ink. Two drawings with the same commands, to turn into each other."""
    a = ("M-3200 260L-3200 -330C-2700 -300 -2300 -470 -1850 -520C-1400 -570 -1050 -800 -640 -800C-330 -800 -90 -640 -60 -430"
         "C-50 -350 -90 -300 -140 -290C-130 -380 -210 -450 -310 -440C-450 -425 -520 -290 -440 -150C-380 -45 -190 0 40 20C110 30 170 46 230 80L-3200 420Z")
    b = ("M-3200 260L-3200 -400C-2700 -440 -2300 -400 -1850 -580C-1400 -690 -1050 -760 -640 -850C-300 -880 0 -700 30 -500"
         "C40 -400 0 -340 -60 -330C-60 -430 -150 -500 -260 -480C-420 -450 -480 -300 -400 -170C-340 -60 -160 -10 90 20C170 32 230 48 300 80L-3200 420Z")
    eye = lambda x, y, s: f"M{x - 62 * s} {y - 26 * s}Q{x} {y - 8 * s} {x + 60 * s} {y + 22 * s}Q{x + 6 * s} {y + 52 * s} {x - 34 * s} {y + 26 * s}Q{x - 56 * s} {y + 8 * s} {x - 62 * s} {y - 26 * s}Z"
    return [prop("wave", ("body", shape(part(a, INK))), skins=[{"id": "default", "parts": [{"slot": "body", "name": "over", "shape": shape(part(b, INK))}, {"slot": "body", "name": "back", "shape": shape(part(a, INK))}]}]),
            prop("glare", ("eyes", shape(part(eye(-470, -610, 1.25), "#fff8e8"), part(eye(-300, -590, .95), "#fff8e8"))))]


# ---------------------------------------------------------------- words and marks
def words(id, text, size, start, end, color, x=0, y=0, by="word", each=3, align="left", lead=1.0, angle=0, asset="display"):
    """A line of the film. It comes in piece by piece and leaves at once."""
    return prop(id, ("t", {"type": "text", "asset": asset, "text": text, "size": size, "align": align, "x": x, "y": y, "rotation": angle, "leading": lead, "fill": solid(color),
                           "animate": {"by": by, "start": start, "end": end, "in": {"from": {"y": size * .5, "scale": .8, "opacity": 0}, "ease": "back", "each": each, "duration": 9},
                                       "out": {"to": {"y": -size * .2}, "ease": "in", "each": 0, "duration": 5}}}))


def code(id, text, start, each):
    """A line of the scene, typed on a plate."""
    width = 76 + 52.8 * (len(text) + 1)
    plate = rounded(0, -98, width, 140, 22)
    return prop(id, ("plate", shape(part(plate, "#04141aee"), part(plate, None, "#2f8781", 3))),
                ("t", {"type": "text", "asset": "mono", "text": text, "size": 88, "x": 38, "y": 0, "fill": solid("#e9f6ee"), "type_on": {"start": start, "each": each, "color": GOLD}}))


def manuscript():
    """What she invented: the first lines of this very scene, half in the picture."""
    lines = '{"bm": 1,\n "actors": [\n  {"id": "mary",\n   "actions": [\n    {"type": "run"'
    return prop("manuscript", ("sheet", shape(part(rounded(0, 0, 1100, 900, 28), "#06171c"))),
                ("t", {"type": "text", "asset": "mono", "text": lines, "size": 64, "x": 56, "y": 104, "leading": 1.12, "fill": solid("#e9f6ee"),
                       "spans": [{"match": '"mary"', "fill": solid(GOLD)}]}))
