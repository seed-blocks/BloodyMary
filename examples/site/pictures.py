"""Writes the scenes whose renders are the moving pictures of bloodymary.dev: the rooms of the house, and Mary, who falls through them.

    python3 pictures.py LAUNCH OUT

LAUNCH is the folder of the launch film, whose cast and night they share. OUT gets one scene file for each picture.
Every room is made twice: `wide` (1600x560) for a screen, `tall` (720x640) for a phone. Mary falls at `shaft`; the page puts her
and the hole in the floor at the same share of the width, so keep it clear. Feet stand on the lower edge of the picture."""

import json
import os
import pathlib
import sys

LAUNCH, OUT = (pathlib.Path(a).resolve() for a in sys.argv[1:3])
sys.path.insert(0, str(LAUNCH))

import art  # noqa: E402
import build as film  # noqa: E402
from art import GOLD, INK, MOON, PAPER, RED, circle, linear, part, prop, radial, rect, rounded, shape, solid  # noqa: E402

FONT = {"id": "display", "type": "font", "path": os.path.relpath(LAUNCH / "fonts/Sansita-Black.ttf", OUT)}
NIGHT, HILL, PLUM, WINE, MINT = "#0b3b45", "#2f8781", "#3b1a4f", "#7d1540", "#c4ead0"
DEEP = "#cf2a33"  # the red behind the red
S = 1.1  # how large Mary stands: 330 pixels
WIND = {"x": 0, "y": -3.2, "gust": 0}  # what a fall does to hair and scarf
OPEN = {"f": "open", "b": "open"}


class Room:
    """One floor in one of its two framings. A room has two parts: until `falls` its people go about their business, and from there
    on they see Mary come through. The page plays the first in a loop and the second when she passes."""

    def __init__(self, name, tall, height=None):
        self.name, self.tall = name, tall
        self.width, self.height = (720, height or 640) if tall else (1600, height or 560)
        self.shaft = 600 if tall else 1248
        self.floor = self.height - (0 if height else 30)
        self.falls = 0

    def at(self, wide, tall):
        """A place across the room, or None when there is no space for it on a phone."""
        return tall if self.tall else wide

    def shell(self, wall, dark, boards, trim, lights, *things):
        """A lit back wall with its rail and skirting, a floor that comes toward you, and what stands at the wall."""
        w, h, back = self.width, self.height, self.height - 92
        planks = " ".join(f"M{x} {back}L{round((x - w / 2) * 1.32 + w / 2)} {h}" for x in range(-160, w + 200, 120))
        glow = [part(f"M{x - reach} 7H{x + reach}V{back}H{x - reach}Z", radial(x, y, reach * .96, (0, f"{c}{a:02x}"), (1, f"{c}00"))) for x, y, reach, c, a in lights]
        pool = [part(f"M{x - reach} {back}H{x + reach}V{h}H{x - reach}Z", radial(x, back + 40, reach * .8, (0, f"{c}{a // 2:02x}"), (1, f"{c}00"))) for x, _, reach, c, a in lights]
        return prop("shell", ("wall", shape(part(rect(0, 0, w, back), linear(0, 0, 0, back, (0, wall), (1, dark))), *glow, part(rect(0, 0, w, 7), trim), part(rect(0, 7, w, 10), dark + "88"))),
                    ("floor", shape(part(rect(0, back, w, 92), linear(0, back, 0, h, (0, art_mix(boards, "#000000", .35)), (1, boards))), part(planks, None, art_mix(boards, "#000000", .3), 3), *pool, part(rect(0, back - 20, w, 20), trim), part(rect(0, back - 3, w, 5), dark))),
                    ("things", shape(*things)))

    def scene(self, shell, duration, actors, rigs=(), assets=(), **more):
        return {"bm": 1, "use": ["lib:humanoid"], "canvas": {"width": self.width, "height": self.height, "fps": 24}, "duration": duration,
                "layers": [{"id": "wall"}, {"id": "back"}, {"id": "stage"}, {"id": "front"}], "assets": list(assets), "rigs": art.cast()["rigs"] + [shell, *rigs],
                "actors": [{"id": "shell", "rig": "shell", "layer": "wall"}] + [a for a in actors if a], **({"beats": {"falls": self.falls}} if self.falls else {}), **more}

    def who(self, id, kind, size, x, keys=(), actions=(), **more):
        """Somebody of the cast on this floor. Leaves out whoever has no place."""
        if x is None:
            return None
        first, *rest = [dict(k) for k in keys] or [{"t": 0}]
        early = more.get("ahead", 0)
        rest = [k | {"t": k["t"] + early} for k in rest]
        actions = [a | {"start": a["start"] + early} if early and a.get("start") else a for a in actions]
        return {"id": id, "cast": kind, "layer": "stage", "size": size, "keys": [{**first, "x": x, "y": self.floor}, *rest], "actions": actions, **more}

    def watch(self, rest, late=0, **mood):
        """Eyes that rest on something, hear a noise above, follow Mary down, look at the hole, and then at you."""
        s, f = self.shaft, self.falls
        calm = {"surprise": 0, "joy": 0, **mood}
        return [{"t": 0, "gaze": rest, "face": calm}, {"t": f - 34 + late, "gaze": {"x": s, "y": -300}, "face": {**calm, "surprise": .4}}, {"t": f - 14 + late, "gaze": rest, "face": calm},
                {"t": f + 1 + late // 2, "gaze": {"x": s, "y": -100}, "face": {**dict.fromkeys(calm, 0), "surprise": .95}}, {"t": f + 13 + late // 2, "gaze": {"x": s, "y": self.height + 160}},
                {"t": f + 44 + late, "gaze": {"camera": True}, "face": {"surprise": .7}}, {"t": f + 62 + late, "gaze": rest, "face": {**calm, "surprise": 0}}]


def art_mix(a, b, k):
    """The colour between two others."""
    return "#" + "".join(f"{round(int(a[i:i + 2], 16) * (1 - k) + int(b[i:i + 2], 16) * k):02x}" for i in (1, 3, 5))


def item(id, x, y, layer="back", rig=None, **key):
    return {"id": id, "rig": rig or id, "layer": layer, "keys": [{"t": 0, "x": x, "y": y, **key}]}


def write(id, text, size, color, align="left", **more):
    return prop(id, ("t", {"type": "text", "asset": "display", "text": text, "size": size, "align": align, "fill": solid(color), **more}))


def window(x, y, w, h, frame, moon=False):
    """A view of the night that Mary comes from."""
    return [part(rounded(x, y, w, h, 8), linear(0, y, 0, y + h, (0, "#061d26"), (1, HILL))), *([part(circle(x + w * .66, y + h * .36, w * .17), MOON)] if moon else []),
            part(f"M{x} {y + h * .8}C{x + w * .3} {y + h * .6} {x + w * .5} {y + h * .95} {x + w} {y + h * .7}V{y + h}H{x}Z", NIGHT), part(rounded(x, y, w, h, 8) + f"M{x + w / 2} {y}V{y + h}", None, frame, 9), part(rect(x - 12, y + h, w + 24, 11), frame)]


def lamp(x, y, color, metal):
    """A lamp on its cord, with the light under it left to the shell."""
    return [part(f"M{x} 0V{y}", None, metal, 5), part(f"M{x - 46} {y + 40}Q{x - 40} {y} {x} {y}Q{x + 40} {y} {x + 46} {y + 40}Z", color), part(f"M{x - 20} {y + 41}Q{x} {y + 62} {x + 20} {y + 41}Z", "#fff4dc")]


# ---------------------------------------------------------------- the floors, from the roof down
def roof(r):
    """The first look: a night, a moon, and Mary on the roof. From `falls` on she is gone, and the cat wonders."""
    w, h, s = r.width, r.height, r.shaft
    hills = lambda d, y, f, rim: shape(part(f"M0 {y}{d}V1500H0Z", f), part(f"M0 {y}{d}", None, rim, 4))
    stars = [(x * (w / 1920), y * 1.1, k) for x, y, k in art.STARS]
    rigs = [prop("sky", ("s", shape(part(rect(0, 0, w, h), linear(0, 0, 0, h, (0, "#04161d"), (.45, NIGHT), (.82, "#2f8480"), (1, "#a9d3b4"))))), ("stars", shape(*[part(circle(x, y, k), "#fff4dd") for x, y, k in stars]))),
            next(x for x in art.world()["rigs"] if x["id"] == "moon"),
            prop("far", ("f", hills(art.FAR, 640, linear(0, 430, 0, 1000, (0, HILL), (1, "#165a5e")), MINT))),
            prop("mid", ("f", hills(art.MID, 740, linear(0, 640, 0, 1040, (0, "#14555b"), (1, "#0b383f")), "#5fb3a6"))),
            prop("cloud", ("c", shape(part("M-190 0C-190 -34 -130 -44 -104 -30C-86 -78 -8 -82 14 -40C52 -66 112 -48 116 -16C160 -24 196 -12 196 0Z", "#0b3b45cc")))),
            prop("stack", ("s", shape(part(rect(-52, -150, 104, 160), "#0a2e37"), part(rect(-64, -172, 128, 30), "#0a2e37"), part("M-64 -172H64", None, "#5fb3a6", 4), part("M50 -140V0", None, "#165a5e", 5), part(rect(-34, -200, 24, 30), "#7d1540"), part(rect(10, -200, 24, 30), "#7d1540")))),
            prop("aerial", ("a", shape(part("M0 0V-250M-70 -230H70M-54 -200H54M-38 -170H38M-70 -230V-246M70 -230V-246", None, "#0a2e37", 7))))]
    r.falls = 144
    drift = lambda id, x, y, k, d: {"id": id, "rig": "cloud", "layer": "back", "keys": [{"t": 72 * i, "x": x + d * (i % 2), "y": y, "scale": k, "ease": "inout"} for i in range(5)]}
    down = {"x": s, "y": h + 400}
    mary = {"id": "mary", "rig": "mary", "layer": "stage", "keys": [{"t": 0, "x": s, "y": h, "scale": S, "gaze": {"camera": True}, "face": {"focus": .3}}, {"t": 62, "gaze": down, "face": {"focus": 0, "surprise": .5}}, {"t": 88, "gaze": {"camera": True}, "face": {"surprise": 0, "smirk": .8}}, {"t": 130, "face": {"smirk": 0, "focus": .3}}, {"t": 143, "opacity": 1}, {"t": 144, "opacity": 0}],
            "actions": [{"type": "idle", "start": 0, "duration": 144}]}
    actors = [item("sky", 0, 0, "wall"), item("moon", s, h - 370, "wall", scale=r.at(1.18, .98)), drift("c1", s + 130, h - 480, 1, -60), drift("c2", s - 220, h - 215, .8, 46),
              item("far", r.at(-330, -900), h - 1000 + r.at(238, 190), "back"), item("mid", r.at(-560, -300), h - 1000 + 170, "back"), *([] if r.tall else [item("stack", 770, h, "stage"), item("aerial", 850, h, "stage")]),
              mary, r.who("tom", {"as": "blackcat", "seed": 3}, 120, r.at(1490, 440), [{"t": 0, "gaze": {"x": s, "y": h - 260}}, {"t": 150, "gaze": down}, {"t": 200, "gaze": {"camera": True}}, {"t": 250, "gaze": down}], [{"type": "sit", "start": 0}], ahead=60, facing="left" if not r.tall else "right")]
    smoke = {"id": "smoke", "start": 0, "duration": 288, "target": {"x": r.at(748, 54), "y": h - 204}, "layer": "back", "kind": {"type": "smoke", "style": "cartoon", "color": "#4d9a92", "size": 18, "amount": .3}, "prefill": True}
    return r.scene(rigs[0] | {"id": "shell"}, 288, actors[1:], rigs[1:], effects=[] if r.tall else [smoke], wind={"x": -.8, "y": -.1, "gust": .5})


def cinema(r):
    """Those who watch the film on the wall above them. The cat prefers what fell through."""
    r.falls, w, back = 96, r.width, r.height - 92
    up = {"x": r.at(520, 300), "y": -420}
    curtain = lambda x, n: [part(f"M{x + i * 34} 7h36V{back - 20}q-18 14 -36 0Z", c) for i in range(n) for c in [("#a3243f", "#c9303f", "#8a1c3c")[i % 3]]]
    sconce = lambda x: [part(f"M{x - 16} 210h32l-7 34h-18Z", GOLD), part(f"M{x - 60} 60L{x - 14} 208h28L{x + 60} 60Z", linear(0, 60, 0, 208, (0, "#ffe9c400"), (1, "#ffe9c455")))]
    shell = r.shell("#2c1140", "#1c0a2b", "#5a2446", "#8a4a96", [(r.at(500, 260), 60, r.at(760, 420), MOON, 90)], *curtain(-14, r.at(3, 1)), *curtain(w - r.at(92, 26), 3), *sconce(r.at(1080, 440)), *(sconce(1420) if not r.tall else []))
    cast = [("man", {"as": "man", "seed": 4, "wear": "hoodie"}, 305, r.at(310, 110), [{"type": "laugh", "start": 40, "duration": 26}]), ("gran", {"as": "grandma", "seed": 5}, 290, r.at(500, 280), []),
            ("kid", {"as": "girl", "seed": 2, "hair": "pigtails"}, 245, r.at(690, 440), [{"type": "clap", "start": r.falls + 48, "duration": 24}]), ("bot", {"as": "robot", "seed": 1}, 305, r.at(890, None), [])]
    actors = []
    for i, (id, kind, size, x, acts) in enumerate(cast):
        if x:
            actors += [{"id": f"seat{i}", "prop": {"as": "chair", "color": RED}, "layer": "back", "size": size * .62, "keys": [{"t": 0, "x": x + 26, "y": r.floor, "flip_x": True}]},
                       r.who(id, kind, size, x, r.watch(up, 3 * i, joy=.5), [{"type": "sit", "start": 0}, *acts], facing="left", ahead=60)]
    cat = r.who("cat", {"as": "ginger", "seed": 2}, 125, r.at(1490, None), [{"t": 0, "gaze": up}, {"t": r.falls, "gaze": {"x": r.shaft, "y": 100}}, {"t": r.falls + 14, "gaze": {"x": r.shaft, "y": r.height + 200}}], [{"type": "sit", "start": 0}, {"type": "move", "start": r.falls + 22, "to": 1400, "style": "stalk"}], facing="left", ahead=60)
    beam = prop("beam", ("b", shape(part(f"M{w} 150L0 -700V-60L{w} 156Z", linear(0, 0, w, 0, (0, "#ffe9c44d"), (1, "#ffe9c426"))))))
    return r.scene(shell, r.falls + 84, [*actors, cat, item("beam", 0, 0, "front")], [beam])


def critic(r):
    """Take one walks on straight legs, the critic rings the foot that slides, and take two knows what knees are for."""
    pace, stop, f = 7.0, r.at(620, 320), r.floor
    t1 = r.at(92, 60)
    x0 = stop - pace * t1
    t2 = t1 + 40
    end = r.falls = t2 + r.at(112, 84)
    old = {"id": "old", "rig": "old", "layer": "stage", "settle": False, "play": [{"clip": "stiff", "start": 0, "duration": t1}],
           "keys": [{"t": 0, "x": x0, "y": f, "scale": S, "ease": "linear"}, {"t": t1, "x": stop}, {"t": t2 - 6, "opacity": 1}, {"t": t2, "opacity": 0}]}
    mary = {"id": "mary", "rig": "mary", "layer": "stage", "keys": [{"t": 0, "x": -140, "y": f, "scale": S}, {"t": end, "gaze": {"x": r.shaft, "y": -100}, "face": {"surprise": .9}}, {"t": end + 12, "gaze": {"x": r.shaft, "y": r.height + 200}}, {"t": end + 40, "gaze": {"camera": True}, "face": {"surprise": 0, "smirk": .8}}, {"t": end + 66, "opacity": 1}, {"t": end + 72, "opacity": 0}],
            "actions": [{"type": "move", "start": t2 - 4, "from": -140, "to": stop, "duration": end - t2 - 14, "style": "walk"}, {"type": "shrug", "start": end + 42, "duration": 18}]}
    bot = r.who("critic", {"as": "robot", "seed": 1}, 330, r.at(965, 455), [{"t": 0, "gaze": {"actor": "old"}}, {"t": t2, "gaze": {"actor": "mary"}}, {"t": end, "gaze": {"x": r.shaft, "y": -100}}, {"t": end + 12, "gaze": {"x": r.shaft, "y": r.height + 200}}, {"t": end + 36, "gaze": {"camera": True}}],
                [{"type": "point", "start": t1, "at": {"x": stop + 40, "y": f - 20}, "duration": 14}, {"type": "shake_head", "start": t1 + 18, "duration": 20}, {"type": "nod", "start": end - 24, "duration": 20}], facing="left")
    ring = prop("ring", ("o", shape(part(circle(0, 0, 46), None, GOLD, 11))))
    foot = {"id": "ring", "rig": "ring", "layer": "front", "keys": [{"t": 0, "x": stop + r.at(62, 58), "y": f - 26, "visible": False, "slots": {"o": {"trim": {"to": 0}}}}, {"t": t1, "visible": True, "ease": "out"}, {"t": t1 + 10, "slots": {"o": {"trim": {"to": 1}}}}, {"t": t2, "visible": False}]}
    sign = prop("sign", ("s", shape(part("M0 0V-150", None, INK, 9), part(rounded(-112, -262, 224, 124, 14), PAPER), part(rounded(-112, -262, 224, 124, 14), None, INK, 6))), ("t", {"type": "text", "asset": "display", "text": "0 slides", "size": 50, "align": "center", "y": -184, "fill": solid(INK)}))
    held = {"id": "sign", "rig": "sign", "layer": "front", "keys": [{"t": 0, "x": r.at(880, 360), "y": f + 300}, {"t": end + 34, "ease": "back", "y": f + 300}, {"t": end + 48, "y": f - 60}, {"t": end + 70, "ease": "in", "y": f - 60}, {"t": end + 78, "y": f + 300}]}
    cabinet = lambda x, n: [p for i in range(n) for p in (part(rounded(x, f - 78 - 74 * (i + 1), 118, 70, 5), "#1f6f70"), part(f"M{x + 42} {f - 78 - 74 * i - 42}h34", None, GOLD, 8))]
    frames = [p for i in range(r.at(4, 2)) for x in [r.at(250, 60) + 150 * i] for p in (part(rounded(x, 70 + 14 * (i % 2), 116, 84, 5), INK), part(rounded(x + 9, 79 + 14 * (i % 2), 98, 66, 3), ("#c4ead0", "#ffc247", "#ffe9c4", "#f0403a")[i]), part(f"M{x + 36} {138 + 14 * (i % 2)}l18 -34l20 34M{x + 54} {104 + 14 * (i % 2)}v-10", None, INK, 6))]
    shell = r.shell("#7cc0a6", "#3f8f83", "#2b6a63", "#e9f6ee", [(r.at(620, 300), 90, r.at(620, 330), "#fff4dc", 170)], *frames, *cabinet(r.at(1420, 24), r.at(4, 2)), *(window(1010, 60, 150, 190, "#e9f6ee", True) if not r.tall else []), *lamp(r.at(620, 300), 24, INK, INK))
    made = r.scene(shell, end + 84, [old, mary, bot, foot, held], [ring, sign], [FONT])
    made["rigs"][1]["clips"] = [film.stiff()]
    return made


def casting(r):
    """Everybody comes from one word: "grandma", "corgi", "bay". The cat goes after her."""
    f, r.falls = r.floor, 110
    out = {"x": r.at(700, 330), "y": f - 200}
    w = lambda late=0, **m: r.watch({"camera": True}, late, **m)
    away = [{"t": r.falls + 8, "x": r.at(1490, None), "y": f}]
    cast = [("horse", {"as": "bay", "seed": 2}, 385, r.at(230, None), [{"t": 0}], [{"type": "idle", "start": 0, "duration": r.falls}, {"type": "look", "start": r.falls + 2, "at": {"x": r.shaft, "y": r.height}, "duration": 50}], {}),
            ("gran", {"as": "grandma", "seed": 5}, 295, r.at(470, 80), w(4, joy=.4), [{"type": "wave", "start": 14}, {"type": "shrug", "start": r.falls + 48, "duration": 14}], {}),
            ("boy", {"as": "boy", "seed": 3, "hair": "spiky"}, 245, r.at(620, 235), w(0, joy=.8), [{"type": "cheer", "start": 34}, {"type": "gasp", "start": r.falls + 4}, {"type": "point", "start": r.falls + 30, "at": {"x": r.shaft, "y": f}, "duration": 14}], {}),
            ("dog", "corgi", 135, r.at(780, 385), [{"t": 0, "gaze": {"camera": True}}, {"t": r.falls, "gaze": {"x": r.shaft, "y": -100}}, {"t": r.falls + 14, "gaze": {"x": r.shaft, "y": r.height + 100}}, {"t": r.falls + 70, "gaze": {"camera": True}}], [{"type": "idle", "start": 0, "duration": 22}, {"type": "sit", "start": 24, "duration": 24}, {"type": "bark", "start": r.falls + 24, "times": 3}], {}),
            ("ren", {"as": "swordsman", "hair": "long", "seed": 2}, 335, r.at(985, None), w(8), [{"type": "bow", "start": 40}], {}),
            ("tux", "tuxedo", 135, r.at(1510, None), [{"t": 0, "gaze": {"camera": True}}, {"t": r.falls, "gaze": {"x": r.shaft, "y": 0}}, {"t": r.falls + 12, "gaze": {"x": r.shaft, "y": r.height + 100}}, {"t": r.falls + 46, "opacity": 1}, {"t": r.falls + 47, "opacity": 0}], [{"type": "sit", "start": 0}, {"type": "pounce", "start": r.falls + 20, "to_x": r.shaft + 30, "height": 120, "duration": 30}], {"facing": "left", "ahead": 60})]
    poster = lambda x, y, c, d: [part(rounded(x, y, 104, 138, 5), c), part(d.format(x=x + 52, y=y + 64), INK), part(f"M{x + 22} {y + 116}h60", None, INK, 7)]
    head, bone, star = "M{x} {y}m-26 0a26 26 0 1 1 52 0a26 26 0 1 1 -52 0Z", "M{x} {y}m-34 -8q-12 -20 8 -14h52q20 -6 8 14q12 20 -8 14h-52q-20 6 -8 -14Z", "M{x} {y}m0 -34l10 22l24 3l-17 16l5 24l-22 -12l-22 12l5 -24l-17 -16l24 -3Z"
    shell = r.shell("#f0a92e", "#c9761f", "#8c3f2a", "#fff1d6", [(r.at(300, 160), 80, r.at(420, 300), "#fff4dc", 150), (r.at(860, 470), 80, 380, "#fff4dc", 130)], *poster(r.at(530, 40), 60, MINT, head), *poster(r.at(680, 170), 74, PAPER, bone), *poster(r.at(1040, 300), 60, "#ff8a70", star),
                    *window(r.at(1390, 900), 66, 150, 180, "#fff1d6"), *lamp(r.at(300, 160), 26, RED, INK), *lamp(r.at(860, 470), 26, RED, INK))
    ticket = prop("ticket", ("b", shape(part(rounded(-74, -44, 148, 88, 10), INK))), ("n", {"type": "text", "asset": "display", "text": "31", "size": 66, "align": "center", "y": 23, "fill": solid(GOLD)}),
                  skins=[{"id": "default", "parts": [{"slot": "n", "name": "next", "shape": {"type": "text", "asset": "display", "text": "32", "size": 66, "align": "center", "y": 23, "fill": solid(GOLD)}}]}])
    call = {"id": "ticket", "rig": "ticket", "layer": "back", "keys": [{"t": 0, "x": r.at(900, 560), "y": r.at(120, 90)}, {"t": r.falls + 40, "slots": {"n": {"attachment": "next"}}}]}
    return r.scene(shell, r.falls + 90, [call] + [r.who(i, k, s, x, keys, acts, **more) for i, k, s, x, keys, acts, more in cast], [ticket], [FONT])


def gym(r):
    """Four blows. The noises are found by the engine. When Mary comes through, the girl counts her out."""
    c, f = r.at(560, 250), r.floor
    r.falls = 150
    s, down = r.shaft, r.height + 200
    after = [{"t": r.falls, "gaze": {"x": s, "y": -100}, "face": {"surprise": .9, "anger": 0}}, {"t": r.falls + 13, "gaze": {"x": s, "y": down}}, {"t": r.falls + 50, "gaze": {"camera": True}, "face": {"surprise": .5}}]
    guard = [{"t": 0, "pose": "@guard", "gaze": {"actor": "boss"}, "face": {"anger": .5}}]
    kai = [{"type": "crouch", "id": "duck", "start": 12, "duration": 16, "intensity": 1.3}, {"type": "kick", "id": "k", "start": 38, "stop": 3, "stops": ["boss"]}, {"type": "block", "start": 74, "duration": 22}, {"type": "punch", "id": "p", "start": 104, "hand": "b", "intensity": 1.6, "stop": 4, "stops": ["boss"]}]
    boss = [{"type": "punch", "start": 9}, {"type": "hit", "start": "k.contact", "from": "front", "force": .9}, {"type": "punch", "start": 74}, {"type": "hit", "start": "p.contact", "from": "front", "force": 1.8}]
    actors = [r.who("kai", {"as": "fighter", "seed": 1}, 335, c - 82, [*guard, *after], [*kai, {"type": "shrug", "start": r.falls + 52, "duration": 16}], facing="right"),
              r.who("boss", {"as": "boss", "seed": 2}, 355, c + 82, [guard[0] | {"gaze": {"actor": "kai"}}, *after], boss, facing="left"),
              r.who("ref", {"as": "girl", "seed": 6, "extra": "cap"}, 250, r.at(1050, 455), [{"t": 0, "gaze": {"actor": "kai"}}, {"t": 100, "face": {"joy": .9}}, {"t": 140, "face": {"joy": 0}}, *after[:2]], [{"type": "clap", "start": 104, "duration": 30}, {"type": "count", "start": r.falls + 26, "n": 3, "duration": 60}], facing="left" if not r.tall else "right")]
    burst = lambda id, up: {"id": f"star_{id}", "start": f"{id}.contact", "duration": 14, "target": {"x": c + 40, "y": f - 190 - up}, "layer": "front", "kind": {"type": "explosion", "style": "cartoon", "color": GOLD, "size": 1.3, "smoke": 0, "debris": 0, "flash": False}}
    rope = [p for y in (150, 196, 242) for p in (part(f"M{c - 400} {f - y}Q{c} {f - y + 12} {c + 400} {f - y}", None, ("#f0403a", PAPER, "#f0403a")[(y - 150) // 46], 7),)]
    posts = [part(rounded(x - 11, f - 282, 22, 262, 8), GOLD) for x in (c - 400, c + 400)]
    mat = part(f"M{c - 420} {f - 26}H{c + 420}L{c + 460} {f + 14}H{c - 460}Z", "#dfe8e0")
    bag = [part(f"M{r.at(1450, -200)} 0V120", None, INK, 7), part(rounded(r.at(1402, -248), 116, 96, 230, 36), RED), part(f"M{r.at(1402, -248)} 176h96", None, WINE, 10)]
    lockers = [p for i in range(3) for x in [r.at(70, -300) + 74 * i - 40] for p in (part(rounded(x, f - 330, 68, 270, 4), "#17585c"), part(f"M{x + 16} {f - 300}h36M{x + 16} {f - 288}h36M{x + 52} {f - 190}v22", None, MINT, 5))]
    shell = r.shell("#1d6a6c", "#0d3f46", "#2b5a58", MINT, [(c, 60, r.at(620, 360), "#fff4dc", 120)], *lockers, *bag, *rope, *posts, mat, *lamp(c - 120, 30, GOLD, INK), *lamp(c + 120, 30, GOLD, INK))
    return r.scene(shell, r.falls + 96, actors, effects=[burst("k", 0), burst("p", 60)], audio={"auto": True, "room": .4})


def gallery(r):
    """`bm rig` made this figure from one flat picture. He leaves his frame to fetch a lantern, and lights Mary the way."""
    painted = json.loads((LAUNCH.parent / "painted.json").read_text())
    f, k = r.floor, 1.28
    x0, table = r.at(330, 130), r.at(860, 420)
    r.falls, scale = 130, lambda y: f + (y - 372) * k
    assets = [a | {"path": os.path.relpath((LAUNCH.parent / a["path"]).resolve(), OUT)} for a in painted["assets"]]
    rigs = painted["rigs"]
    hold, s = table - 18 * k, r.shaft
    reach = lambda t, x, y, mix, ease="inout": {"t": t, "ease": ease, "ik": {"hand_l": {"x": x, "y": y, "mix": mix}}}
    man = {"id": "walker", "rig": "walker", "layer": "stage", "actions": [{"type": "move", "start": 14, "to": table - 90 * k, "duration": 62}],
           "keys": [{"t": 0, "x": x0, "y": f, "scale": k}, reach(78, table - 58 * k, scale(242), 0), {**reach(94, hold - 8, scale(213), 1), "slots": {"hand_l": {"attachment": "grip"}}}, reach(98, hold - 8, scale(213), 1), reach(112, table - 40 * k, scale(180), 1), reach(r.falls, table - 40 * k, scale(180), 1),
                    reach(r.falls + 14, table - 10 * k, scale(110), 1), reach(r.falls + 40, table + 6 * k, scale(150), 1), reach(r.falls + 84, table - 40 * k, scale(180), 1), {"t": r.falls + 92, "opacity": 1}, {"t": r.falls + 98, "opacity": 0}]}
    lamps = [{"id": "lamp_there", "rig": "lamp", "layer": "back", "keys": [{"t": 0, "x": hold, "y": scale(222), "scale": k}, {"t": 96, "visible": False}]},
             {"id": "lamp_held", "rig": "lamp", "layer": "stage", "attach": {"actor": "walker", "bone": "hand_l", "inherit_rotation": False, "under": "hand_l"}, "keys": [{"t": 0, "visible": False, "x": -8, "y": 0}, {"t": 96, "visible": True}]}]
    def frame(x, y, w, h, *inside):
        return [part(rect(x, y, w, h), "#5b2f1c"), *inside, part(rect(x, y, w, h), None, GOLD, 18), part(rect(x + 14, y + 14, w - 28, h - 28), None, "#a86a1c", 5)]
    hills = lambda x, y, w, h: [part(rect(x, y, w, h), linear(0, y, 0, y + h, (0, "#f3e3c6"), (1, "#d9b98a"))), part(f"M{x} {y + h * .7}Q{x + w * .4} {y + h * .5} {x + w} {y + h * .74}V{y + h}H{x}Z", "#a8895a")]
    # His own frame stands on the floor, so that he can step out of it.
    own = frame(x0 - 120, f - 400, 240, 392, *hills(x0 - 120, f - 400, 240, 392))
    more = [] if r.tall else [*frame(610, 70, 190, 140, part(rect(610, 70, 190, 140), "#165a5e"), part(circle(740, 122, 26), MOON), part("M610 180Q680 130 800 176V210H610Z", NIGHT)), *frame(1000, 60, 110, 170, part(rect(1000, 60, 110, 170), WINE), part("M1055 96C1090 130 1088 176 1055 188C1022 176 1020 130 1055 96Z", RED)),
              *frame(1400, 80, 130, 180, part(rect(1400, 80, 130, 180), "#ffe9c4"), part("M1465 122m-24 0a24 24 0 1 1 48 0a24 24 0 1 1 -48 0M1428 250Q1465 130 1502 250Z", "#3b1a4f"))]
    shell = r.shell("#e8c79c", "#b98a55", "#6e3f26", "#fff1d6", [(x0, 60, r.at(420, 300), "#fff4dc", 190), (r.at(860, 420), 160, r.at(420, 260), "#fff4dc", 120)], *own, *more)
    place = {"id": "table", "rig": "table", "layer": "back", "keys": [{"t": 0, "x": table, "y": scale(278), "scale": k}]}
    return r.scene(shell, r.falls + 100, [place, lamps[0], man, lamps[1]], rigs, assets)


def shop(r):
    """Type that jumps, a solid that turns and a shape that cannot decide. The word sees Mary fall and changes its mind."""
    x1, x2, x3 = r.at(290, 170), r.at(740, 410), r.at(1035, None)
    star = "M0 -92L27 -32L92 -26L43 18L58 82L0 48L-58 82L-43 18L-92 -26L-27 -32Z"
    heart = "M0 -34C30 -96 104 -76 96 -14C90 32 38 62 0 92C-38 62 -90 32 -96 -14C-104 -76 -30 -96 0 -34Z"
    forms = {"dot": circle(0, 0, 80), "star": star, "heart": heart}
    icon = {"id": "icon", "bones": [{"id": "b"}], "slots": [{"id": "i", "bone": "b", "attachment": "dot"}],
            "skins": [{"id": "default", "parts": [{"slot": "i", "name": n, "shape": shape(part(d, c))} for (n, d), c in zip(forms.items(), (GOLD, PAPER, RED))]}]}
    turn = [k for i, n in enumerate(("star", "heart", "dot")) for k in ({"t": 14 + 48 * i, "ease": "inout", "slots": {"i": {"morph": {"to": n}}}}, {"t": 34 + 48 * i, "slots": {"i": {"morph": {"at": 1}}}})]
    bm = {"id": "bm", "perspective": {"strength": 1, "distance": 1600}, "bones": [{"id": "o"}], "slots": [{"id": "s", "bone": "o", "shape": {"type": "solid", "form": {"type": "prism", "text": "bm", "asset": "display", "size": r.at(230, 180), "depth": 80},
          "fill": solid("#b9244a"), "front": solid(RED), "shine": .25}}]}
    stand = prop("stand", ("s", shape(part(rect(-110, 0, 220, 300), INK), part(rect(-130, -16, 260, 20), GOLD))))
    word = lambda id, text, start, end, ease, y: {"id": id, "bones": [{"id": "b"}], "slots": [{"id": "t", "bone": "b", "shape": {"type": "text", "asset": "display", "text": text, "size": r.at(200, 140), "align": "center", "fill": solid(MOON),
            "animate": {"by": "char", "start": start, "end": end, "in": {"from": {"y": y, "rotation": -24, "opacity": 0}, "ease": ease, "each": 5, "duration": 24}, "out": {"to": {"y": 260}, "ease": "in", "each": 3, "duration": 10}}}}]}
    f, r.falls = r.floor, 144
    whole = r.falls + 84
    turns = [{"t": 72 * i, "x": x2, "y": f - r.at(214, 196), "turn": "exact", "bones": {"o": {"yaw": -26 if i % 2 == 0 else 26}}, "ease": "inout"} for i in range(4)]
    actors = [item("word", x1, f - 34, "stage"), item("ow", x1, f - 34, "stage"), item("st1", x2, f - 116, rig="stand"), {"id": "bm", "rig": "bm", "layer": "stage", "keys": turns}]
    if x3:
        actors += [item("st2", x3, f - 116, rig="stand"), {"id": "icon", "rig": "icon", "layer": "stage", "keys": [{"t": 0, "x": x3, "y": f - 226}, *turn]}]
    shelf = {"id": "shelf", "bones": [{"id": "b"}], "slots": [{"id": "t", "bone": "b", "shape": {"type": "text", "asset": "display", "text": "BLOOD", "size": 92, "tracking": 26, "fill": solid("#d9b4c9")}}]}
    keeper = r.who("keeper", {"as": "teen", "seed": 5, "extra": "cap", "wear": "hoodie"}, 300, r.at(1440, None), r.watch({"actor": "word"}, joy=.6), [{"type": "clap", "start": 40, "duration": 40}], facing="left")
    shell = r.shell("#7a3f88", "#3f1c52", "#53285f", MOON, [(r.at(330, 170), 60, r.at(460, 300), MOON, 110), (r.at(860, 420), 60, 420, "#ff8a70", 90)], part(rect(r.at(130, 24), 164, r.at(520, 440), 12), "#3b1a4f"))
    actors += [item("shelf", r.at(150, 40), 163), keeper]
    return r.scene(shell, whole, actors, [shelf, icon, bm, stand, word("word", "Hop!", 6, r.falls - 6, "bounce", -420), word("ow", "Ow.", r.falls + 14, whole - 8, "back", 140)], [FONT], light={"yaw": -30, "pitch": 34, "ambient": .55})


def accounts(r):
    """The votes of the blind judges, from docs/evidence.md. After the fall the shorter bar tries to grow, and is told off."""
    tall, start, f, r.falls = r.at(6.6, 7.6), 14, r.floor, 128
    q = r.falls
    rigs, actors = [], []
    for i, (name, votes, color) in enumerate((("own code", 52, HILL), ("bm", 28, RED))):
        x, top = r.at(230 + 230 * i, 100 + 170 * i), -tall * votes - 16
        full, more = tall * votes, tall * 50
        bar = lambda d: shape({"d": f"M0 0H{d}", "stroke": solid(color), "stroke_width": r.at(190, 140), "cap": "butt"})
        rigs.append({"id": f"bar_{i}", "bones": [{"id": "b"}, {"id": "up", "angle": -90}, {"id": "top"}],
                     "slots": [{"id": "bar", "bone": "up", "shape": bar(more if i else full)}, {"id": "n", "bone": "b", "shape": {"type": "text", "asset": "display", "text": name, "size": r.at(38, 32), "align": "center", "y": -22, "fill": solid(PAPER if i else INK)}},
                               {"id": "v", "bone": "top", "shape": {"type": "text", "asset": "display", "text": str(votes), "size": 84, "align": "center", "fill": solid(INK)}}]})
        end = full / more if i else 1
        at = lambda t, to, ease="inout", **k: {"t": t, "ease": ease, "bones": {"top": {"y": -(more if i else full) * to - 16}}, "slots": {"bar": {"trim": {"to": to}}}}
        keys = [at(0, .16), at(start + 10 * i, .16, "back"), at(start + 24 + 10 * i, end)]
        if i:
            keys += [at(q + 44, end), at(q + 62, .84), at(q + 72, .84, "in"), at(q + 80, end)]
        keys += [at(q + 96, end), at(q + 108, .16)]
        keys[0] |= {"x": x, "y": f + 14}
        actors.append({"id": f"bar_{i}", "rig": f"bar_{i}", "layer": "stage", "keys": keys})
    look = lambda late: r.watch({"actor": "bar_0"}, late)
    clerk = r.who("clerk", {"as": "teacher", "seed": 3, "extra": "glasses"}, 310, r.at(740, 440), [*look(0)[:-2], {"t": q + 52, "gaze": {"x": r.at(460, 270), "y": f - 300}, "face": {"surprise": 0, "anger": .5}}, {"t": q + 90, "gaze": {"actor": "bar_0"}, "face": {"anger": 0}}],
                  [{"type": "point", "start": 40, "at": {"x": r.at(230, 100), "y": f - tall * 52}, "duration": 20}, {"type": "shake_head", "start": q + 62, "duration": 22}], facing="left", view="side")
    boss = r.who("boss", {"as": "scientist", "seed": 4}, 330, r.at(960, None), look(5), [{"type": "facepalm", "start": 58, "duration": 34}], facing="left", view="side")
    ledgers = lambda x, y, n: [p for i in range(n) for h in [(74, 62, 80, 68)[i % 4]] for p in (part(rounded(x + 24 * i, y - h, 21, h, 3), (RED, HILL, GOLD, PLUM, "#5fb3a6")[i % 5]),)] + [part(rect(x - 10, y, 24 * n + 18, 10), PLUM)]
    clock = [part(circle(r.at(740, 440), 100, 46), PAPER), part(circle(r.at(740, 440), 100, 46), None, INK, 8), part(f"M{r.at(740, 440)} 72V100L{r.at(762, 462)} 112", None, INK, 7)]
    shell = r.shell("#dfe8e0", "#a9c0b8", "#7a5a48", HILL, [(r.at(345, 185), 60, r.at(480, 330), "#ffffff", 170)], *(ledgers(870, 120, 8) if not r.tall else []), *clock, *(window(1410, 70, 140, 180, HILL, True) if not r.tall else []))
    return r.scene(shell, q + 110, [clerk, boss, *actors], rigs, [FONT])


def bar(r):
    """Somebody left the tap open. This is where the fall ends."""
    f, w, r.falls = r.height, r.width, 144
    whole, level = r.falls + 96, f - 130
    shelf = lambda x, y, n: [part(f"M{x} {y}h{n * 46 + 16}", None, "#5fb3a6", 7)] + [part(rounded(x + 12 + i * 46, y - h - 3, 28, h, 7), c) for i, (h, c) in enumerate(zip((92, 70, 100, 78, 88, 96, 66, 84), (RED, GOLD, HILL, MOON, "#8a4a96", RED, "#5fb3a6", GOLD))) if i < n]
    x0, x1 = r.at(170, 20), r.at(800, 400)
    rigs = [prop("shelves", ("s", shape(*shelf(r.at(210, 40), 130, r.at(8, 7)), *(shelf(r.at(210, 40), 262, r.at(5, 3)))))),
            prop("counter", ("c", shape(part(rect(x0 + 16, f - 190, x1 - x0 - 32, 190), WINE), part(rounded(x0, f - 216, x1 - x0, 34, 10), GOLD)))),
            prop("tap", ("t", shape(part(f"M{x1 - 60} {f - 214}V{f - 300}H{x1 + 6}V{f - 276}", None, MINT, 18, join="round"), part(f"M{x1 - 78} {f - 312}h36", None, RED, 14)))),
            prop("celery", ("c", shape(part("M-120 8Q0 -14 120 0", None, "#8fd0a8", 24), part("M-110 4Q0 -18 116 -4", None, "#5fb3a6", 5), part("M112 -4q26 -52 60 -30q30 -16 34 12q28 14 0 34q-40 14 -94 -16Z", "#5fb3a6")))),
            prop("lemon", ("l", shape(part(circle(0, 0, 40), GOLD), part(circle(0, 0, 31), "#fff1c9"), part("M0 -30V30M-26 -15L26 15M-26 15L26 -15", None, GOLD, 5))))]
    bob = lambda id, x, y, a, p: {"id": id, "rig": id, "layer": "stage", "keys": [{"t": 24 * i, "x": x + (10 if i % 2 else 0), "y": y + (p if i % 2 else -p), "rotation": a + (5 if i % 2 else -5), "ease": "inout"} for i in range(11)]}
    man = r.who("barman", {"as": "man", "seed": 8, "wear": "vest", "extra": "moustache", "hair": "swept"}, 390, r.at(430, 190), r.watch({"camera": True}, smirk=.4)[:5] + [{"t": r.falls + 30, "gaze": {"camera": True}, "face": {"surprise": 0, "joy": .9}}, {"t": r.falls + 80, "face": {"joy": 0}}], [{"type": "shrug", "start": 40, "duration": 22}, {"type": "wave", "start": r.falls + 34}], view="front")
    man["layer"] = "back"
    flood = {"id": "flood", "start": 0, "duration": whole, "prefill": True, "target": {"x": w / 2, "y": level}, "layer": "front",
             "kind": {"type": "liquid", "fill": solid(DEEP), "smoothing": .5, "rim": {"width": 8, "angle": -90, "color": RED}, "surface": {"y": 0, "left": -w, "right": w, "waves": [{"height": 12, "length": w / 3, "speed": w / 432}, {"height": 7, "length": w / 5, "speed": -w / 360}]}}}
    stream = {"id": "stream", "start": 0, "duration": whole, "prefill": True, "target": {"x": x1 + 6, "y": f - 262}, "layer": "stage", "kind": {"type": "liquid", "fill": solid(DEEP), "smoothing": .5, "emitters": [{"rate": 1.6, "speed": [3, 4], "direction": 90, "spread": 4, "gravity": .5, "life": [22, 24], "size": [24, 28]}]}}
    shell = r.shell("#123f4c", "#071f28", "#071f28", "#5fb3a6", [(r.at(480, 210), 70, r.at(520, 340), "#ffc247", 110)], *lamp(r.at(330, 110), 40, RED, INK), *lamp(r.at(640, 330), 40, RED, INK))
    return r.scene(shell, whole, [item("shelves", 0, 0), man, item("counter", 0, 0), item("tap", 0, 0, "stage"), bob("celery", r.at(1010, 470), level + 2, -8, 5), bob("lemon", r.at(1480, 660), level, 12, 7)], rigs, effects=[stream, flood])


def thanks(r):
    """A bow for the sponsor."""
    x, f, r.falls = r.width / 2 - r.at(0, 20), r.height - 30, 0
    curtain = lambda x, n, w: [part(f"M{x + i * w} 7h{w + 2}V{f - 60}q{-w / 2} 16 {-w - 2} 0Z", ("#a3243f", "#c9303f", "#8a1c3c")[i % 3]) for i in range(n)]
    shell = r.shell("#5c1033", "#360a22", "#7a3322", GOLD, [], *curtain(-20, r.at(9, 4), 46), *curtain(r.width - r.at(394, 160), r.at(9, 4), 46), part(f"M{x - 60} 0H{x + 60}L{x + 330} {f + 10}H{x - 330}Z", linear(0, 0, 0, f, (0, "#ffe9c477"), (1, "#ffe9c422"))), part(f"M{x - 330} {f + 4}a330 26 0 1 0 660 0a330 26 0 1 0 -660 0Z", "#ffe9c433"))
    mic = prop("mic", ("m", shape(part("M0 0V-262", None, INK, 9), part("M-46 0H46", None, INK, 14), part("M-2 -262L-26 -280", None, INK, 16), part("M-30 -283L-40 -291", None, MOON, 40))))
    mary = {"id": "mary", "rig": "mary", "layer": "stage", "keys": [{"t": 0, "x": x - 90, "y": f, "scale": S, "gaze": {"camera": True}, "face": {"joy": .7}}], "actions": [{"type": "talk", "start": 6, "duration": 40}, {"type": "bow", "start": 60}, {"type": "wave", "start": 112, "duration": 30}]}
    return r.scene(shell, 168, [item("mic", x + 60, f, "front"), mary], [mic])


# ---------------------------------------------------------------- Mary, without a wall behind her
BOX, FEET = (360, 440), 412  # her picture, and where the ground is in it


UP = {"lock_1": {"angle": -52}, "lock_2": {"angle": 8}, "lock_3": {"angle": 8}, "tail_1": {"angle": -16}, "tail_2": {"angle": 6}, "tail_3": {"angle": 6}}  # hair and scarf stay behind in a fall


def alone(duration, keys, actions=(), wind=None, rigs=(), actors=(), **more):
    mary = {"id": "mary", "rig": "mary", "layer": "stage", "keys": [{"x": 180, "y": FEET, "scale": S, **keys[0]}, *keys[1:]], "actions": list(actions)}
    made = {"bm": 1, "use": ["lib:humanoid"], "canvas": {"width": BOX[0], "height": BOX[1], "fps": 24}, "duration": duration, "layers": [{"id": "back"}, {"id": "stage"}, {"id": "front"}],
            "rigs": art.cast()["rigs"] + list(rigs), "actors": [mary, *actors], **more}
    return made | ({"wind": wind} if wind else {})


def stand():
    return alone(96, [{"t": 0, "gaze": {"camera": True}, "face": {"focus": .3}}, {"t": 48, "gaze": {"x": 180, "y": 900}, "face": {"focus": 0, "surprise": .4}}, {"t": 66, "gaze": {"camera": True}, "face": {"surprise": 0, "smirk": .8}}, {"t": 88, "face": {"smirk": 0, "focus": .3}}], [{"type": "idle", "start": 0, "duration": 96}], {"x": -.8, "y": -.1, "gust": .5})


def flail(a, b, period, count, **first):
    """Two poses that take turns. The film counts from the third round, when hair and scarf have found their way."""
    keys = [{"t": i * period // 2, "ease": "inout", **(b if i % 2 else a)} for i in range(count * 2 + 1)]
    keys[0] = {**first, **keys[0]}
    return keys


def fall():
    a = {"rotation": -10, "pose": "@jump", "bones": {"upper_arm_l": {"angle": 28}, "upper_arm_r": {"angle": -18}, **UP, "thigh_l": {"angle": 58}, "shin_l": {"angle": 78}, "thigh_r": {"angle": 112}, "shin_r": {"angle": 40}}}
    b = {"rotation": 4, "pose": "@jump", "bones": {"upper_arm_l": {"angle": -22}, "upper_arm_r": {"angle": 32}, **UP, "thigh_l": {"angle": 104}, "shin_l": {"angle": 36}, "thigh_r": {"angle": 62}, "shin_r": {"angle": 82}}}
    return alone(120, flail(a, b, 20, 6, x=182, y=436, hands=OPEN, gaze={"x": 260, "y": 900}, face={"surprise": .9, "fear": .3}), wind=WIND)


def hang():
    """The scroll has stopped just under a floor: she has got hold of its edge, which is at the line 48 of her picture."""
    a = {"rotation": 3, "bones": {"thigh_l": {"angle": 88}, "shin_l": {"angle": 20}, "thigh_r": {"angle": 80}, "shin_r": {"angle": 34}}}
    b = {"rotation": -3, "bones": {"thigh_l": {"angle": 98}, "shin_l": {"angle": 30}, "thigh_r": {"angle": 92}, "shin_r": {"angle": 12}}}
    keys = flail(a, b, 48, 3, y=396, pose="@reach_up", hands={"f": "grip", "b": "grip"}, gaze={"camera": True}, face={"fear": .5, "surprise": .2})
    return alone(144, keys, wind={"x": 0, "y": .2, "gust": 0})


def rise():
    a = {"rotation": 6, "bones": {"upper_arm_l": {"angle": 170}, "upper_arm_r": {"angle": 190}, "thigh_l": {"angle": 84}, "shin_l": {"angle": 14}, "thigh_r": {"angle": 100}, "shin_r": {"angle": 20}}}
    b = {"rotation": 0, "bones": {"upper_arm_l": {"angle": 150}, "upper_arm_r": {"angle": 212}, "thigh_l": {"angle": 98}, "shin_l": {"angle": 22}, "thigh_r": {"angle": 84}, "shin_r": {"angle": 10}}}
    return alone(120, flail(a, b, 24, 5, y=380, hands=OPEN, gaze={"x": 200, "y": -600}, face={"surprise": .6}), wind={"x": 0, "y": 2, "gust": 0})


def hover():
    """The scroll has stopped, and so has she."""
    a = {"y": 392, "bones": {"thigh_l": {"angle": 84}, "shin_l": {"angle": 22}, "thigh_r": {"angle": 98}, "shin_r": {"angle": 30}, "foot_l": {"angle": -60}, "foot_r": {"angle": -56}}}
    b = {"y": 382, "bones": {"thigh_l": {"angle": 90}, "shin_l": {"angle": 34}, "thigh_r": {"angle": 92}, "shin_r": {"angle": 16}, "foot_l": {"angle": -56}, "foot_r": {"angle": -60}}}
    return alone(144, flail(a, b, 48, 3, gaze={"camera": True}, face={"smirk": .5}), [{"type": "cross_arms", "start": 0, "duration": 144}], wind={"x": 0, "y": -.3, "gust": 0})


def splash():
    """She arrives. The page draws its own wave in front of what is below the surface."""
    drops = {"id": "drops", "start": 0, "duration": 30, "target": {"x": 180, "y": 330}, "layer": "front",
             "kind": {"type": "liquid", "fill": solid(RED), "smoothing": .5, "rim": {"width": 5, "angle": -70, "color": "#ff8a70"}, "emitters": [{"burst": 44, "speed": [5, 17], "direction": -90, "spread": 110, "gravity": .9, "life": [16, 28], "size": [48, 12]}]}}
    return alone(28, [{"t": 0, "y": 470, "pose": "@jump", "hands": OPEN, "face": {"surprise": 1}, "ease": "out"}, {"t": 10, "y": 640, "ease": "inout"}, {"t": 26, "y": 560}], wind=WIND, effects=[drops])


def float_():
    """On a stalk of celery."""
    stalk = prop("stalk", ("s", shape(part("M-170 10Q0 -16 120 2", None, "#8fd0a8", 34), part("M-160 2Q0 -24 116 -6", None, "#5fb3a6", 6), part("M110 -6q22 -56 52 -34q14 -8 12 16q20 14 -4 36q-26 10 -60 -18Z", "#5fb3a6"))))
    keys = [{"t": 24 * i, "x": 215, "y": 394 + (5 if i % 2 else -5), "rotation": 2 if i % 2 else -2, "ease": "inout"} for i in range(5)]
    raft = {"id": "stalk", "rig": "stalk", "layer": "back", "keys": [{"t": 24 * i, "x": 178, "y": 338 + (5 if i % 2 else -5), "rotation": -3 if i % 2 else 3, "ease": "inout"} for i in range(5)]}
    cat = {"id": "tux", "cast": "tuxedo", "layer": "front", "size": 92, "facing": "left", "ahead": 60, "actions": [{"type": "sit", "start": 0}], "keys": [{"t": 24 * i, "x": 66, "y": 346 + (4 if i % 2 else -8), "gaze": {"camera": True}, "ease": "inout"} for i in range(8)]}
    keys[0] |= {"pose": "@sit_floor", "gaze": {"camera": True}, "face": {"joy": .5, "smirk": .3}}
    return alone(96, keys, rigs=[stalk], actors=[raft, cat])


# ---------------------------------------------------------------- the small things
def hole():
    """The broken edges of a floor, left and right of the hole. 320 pixels across, 60 thick."""
    left = "M0 0H46L60 12L38 20L66 34L44 44L52 60H0Z"
    right = "M320 0H262L250 9L274 22L246 30L270 46L256 60H320Z"
    rig = prop("hole", ("h", shape(part(left, INK), part(right, INK), part("M0 2H46", None, "#5fb3a6", 4), part("M262 2H320", None, "#5fb3a6", 4), part("M8 30H30M4 44H24M286 26H312M292 42H316", None, "#1f5a60", 4))))
    return {"bm": 1, "canvas": {"width": 320, "height": 60, "fps": 24}, "duration": 1, "layers": [{"id": "l"}], "rigs": [rig], "actors": [{"id": "h", "rig": "hole", "layer": "l"}]}


def notch():
    """The same hole in the boards that come toward you, 92 deep."""
    d = "M46 92L58 70L44 58L74 44L70 30L104 36L122 22L150 32L176 20L204 34L232 26L240 44L268 50L252 66L272 78L262 92Z"
    rig = prop("notch", ("n", shape(part(d, "#04141a"), part("M58 70L44 58L74 44L70 30L104 36L122 22L150 32L176 20L204 34L232 26L240 44L268 50L252 66", None, "#ffe9c4", 4))))
    return {"bm": 1, "canvas": {"width": 320, "height": 92, "fps": 24}, "duration": 1, "layers": [{"id": "l"}], "rigs": [rig], "actors": [{"id": "n", "rig": "notch", "layer": "l"}]}


def small(rigs, actors, duration=24, effects=(), width=360, height=440, **more):
    """A picture without a wall, as large as hers."""
    return {"bm": 1, "canvas": {"width": width, "height": height, "fps": 24}, "duration": duration, "layers": [{"id": "back"}, {"id": "stage"}, {"id": "front"}], "rigs": list(rigs), "actors": list(actors), "effects": list(effects), **more}


def dust():
    """A floor gives way: splinters and dust. The boards were at the line 260."""
    chip = lambda id, d, c: prop(id, ("c", shape(part(d, c))))
    rigs = [chip("a", "M-34 -7L30 -10L38 4L-28 9Z", INK), chip("b", "M-20 -8L22 -5L16 9L-24 5Z", "#1f5a60"), chip("c", "M-12 -6L14 -8L10 7Z", INK)]
    fly = [("a", 130, -9, -15, 9), ("b", 170, -3, -19, -14), ("c", 200, 4, -20, 20), ("a", 235, 9, -13, -10), ("c", 110, -13, -9, 16), ("b", 250, 12, -9, 12), ("c", 180, 1, -13, -24)]
    actors = [{"id": f"s{i}", "rig": rig, "layer": "front", "keys": [{"t": t, "x": x + vx * t, "y": 260 + vy * t + .95 * t * t, "rotation": spin * t, "opacity": 1 if t < 18 else 0, "turn": "exact"} for t in range(0, 25, 3)]} for i, (rig, x, vx, vy, spin) in enumerate(fly)]
    puff = {"id": "puff", "start": 0, "duration": 28, "target": {"x": 180, "y": 262}, "layer": "stage", "kind": {"type": "explosion", "style": "dust", "color": "#d9c9a8", "size": 1.1, "debris": 0, "flash": False}}
    return small(rigs, actors, 28, [puff])


def corn():
    """What the grandmother of the cinema let go of."""
    tub = prop("tub", ("t", shape(part("M-36 -40H36L26 44H-26Z", PAPER), *[part(f"M{x} -40L{round(x * .72)} 44", None, RED, 11) for x in (-24, 0, 24)])))
    pop = prop("pop", ("p", shape(part("M-11 3a9 9 0 0 1 4 -15a9 9 0 0 1 15 2a9 9 0 0 1 0 15a10 10 0 0 1 -19 -2Z", "#fff1c9"), part("M-4 0q4 -5 8 0", None, GOLD, 3))))
    turn = lambda x, y, a, d: [{"t": 0, "x": x, "y": y, "rotation": a, "turn": "exact"}, {"t": 24, "rotation": a + d}]
    bits = [(130, 150), (205, 120), (250, 190), (110, 230), (170, 70), (240, 270), (150, 300)]
    bob = [{"id": f"p{i}", "rig": "pop", "layer": "back", "keys": [{"t": 6 * k, "x": x, "y": y + (9 if (k + i) % 2 else -9), "rotation": 90 * k, "ease": "inout", "turn": "exact"} for k in range(5)]} for i, (x, y) in enumerate(bits)]
    return small([tub, pop], [{"id": "tub", "rig": "tub", "layer": "stage", "keys": turn(180, 200, 0, 360)}, *bob])


def bulb():
    """The lamp of the critic."""
    rig = prop("bulb", ("l", shape(part("M0 -170C30 -130 -26 -100 0 -46", None, INK, 6), part("M-56 0Q-48 -50 0 -50Q48 -50 56 0Z", INK), part("M-24 1Q0 28 24 1Z", "#fff4dc"))))
    glow = prop("glow", ("g", shape(part(circle(0, 0, 120), radial(0, 0, 120, (0, "#ffe9c4aa"), (1, "#ffe9c400"))))))
    return small([rig, glow], [{"id": "glow", "rig": "glow", "layer": "back", "keys": [{"t": 0, "x": 180, "y": 240}]}, {"id": "bulb", "rig": "bulb", "layer": "stage", "keys": [{"t": 6 * i, "x": 180, "y": 230, "rotation": (0, 24, 0, -24, 0)[i], "ease": "inout"} for i in range(5)]}])


def tux():
    """The cat of the casting, on its way after her."""
    cat = {"id": "tux", "cast": "tuxedo", "layer": "stage", "size": 135, "facing": "left", "keys": [{"t": 6 * i, "x": 180, "y": 260, "rotation": (8, -14, 8, -14, 8, -14, 8, -14, 8)[i], "gaze": {"x": 180, "y": 900}, "ease": "inout"} for i in range(9)], "actions": [{"type": "jump", "start": 0, "to_x": 180, "height": 4, "duration": 48}]}
    return small([], [cat], 48)


def wave():
    """The front wave: the page goes on in its colour."""
    d = "M0 46C130 6 250 6 400 44S670 84 800 46S1070 6 1200 44S1470 84 1600 46V120H0Z"
    rig = prop("wave", ("w", shape(part(d, RED), part(d.split("V")[0], None, "#ff8a70", 6))))
    return {"bm": 1, "canvas": {"width": 1600, "height": 120, "fps": 24}, "duration": 1, "layers": [{"id": "l"}], "rigs": [rig], "actors": [{"id": "w", "rig": "wave", "layer": "l"}]}


def card():
    """The picture that a link shows."""
    rigs = [prop("house", ("h", shape(part(rect(0, 0, 1200, 630), "#04141a"), part(rect(0, 0, 1200, 250), linear(0, 0, 0, 250, (0, "#04161d"), (1, HILL))), part("M730 150a170 170 0 0 1 340 0q0 56 -34 100H764q-34 -44 -34 -100Z", MOON), part(rect(0, 284, 1200, 180), GOLD), part(rect(0, 498, 1200, 132), RED),
                              *[p for y in (250, 464) for p in (part(f"M0 {y}H742L760 {y + 9}L738 {y + 16}L752 {y + 34}H0Z", INK), part(f"M1200 {y}H1046L1030 {y + 10}L1052 {y + 20}L1036 {y + 34}H1200Z", INK))]))),
            write("a", "Not for humans.", 88, PAPER), write("b", "Tell your agent.", 88, INK), write("c", "An animation engine written in Blood", 38, INK)]
    at = lambda id, y: item(id, 50, y, "front")
    mary = {"id": "mary", "rig": "mary", "layer": "stage", "keys": [{"t": 0, "x": 905, "y": 596, "scale": 1.5, "pose": "@jump", "hands": OPEN, "gaze": {"x": 960, "y": 1500}, "face": {"surprise": .9}}]}
    return {"bm": 1, "use": ["lib:humanoid"], "canvas": {"width": 1200, "height": 630, "fps": 24}, "duration": 72, "assets": [FONT], "layers": [{"id": "back"}, {"id": "stage"}, {"id": "front"}], "wind": WIND,
            "rigs": art.cast()["rigs"] + rigs, "actors": [item("house", 0, 0), mary, at("a", 165), at("b", 405), at("c", 580)]}


def icon():
    """The night window, small."""
    rigs = [prop("i", ("i", shape(part(circle(90, 90, 90), INK), part(circle(112, 66, 40), MOON), part("M8 128C40 96 74 104 104 122C130 136 152 128 173 124A90 90 0 0 1 8 128Z", RED))))]
    return {"bm": 1, "canvas": {"width": 180, "height": 180, "fps": 24}, "duration": 1, "layers": [{"id": "l"}], "rigs": rigs, "actors": [{"id": "i", "rig": "i", "layer": "l"}]}


made = {f"{make.__name__}-{'tall' if tall else 'wide'}": make(Room(make.__name__, tall, *([1000] if make is roof else []))) for make in (roof, cinema, critic, casting, gym, gallery, shop, accounts, bar, thanks) for tall in (False, True)}
made |= {make.__name__.strip("_"): make() for make in (stand, fall, rise, hover, hang, splash, float_, hole, notch, dust, corn, bulb, tux, wave, card, icon)}
(OUT / "falls.json").write_text(json.dumps({n: round(s["beats"]["falls"] / s["canvas"]["fps"], 3) for n, s in made.items() if s.get("beats", {}).get("falls")}))
for name, scene in made.items():
    (OUT / f"{name}.json").write_text(json.dumps(scene, indent=1) + "\n")
