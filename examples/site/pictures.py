"""Writes the small scenes whose renders are the moving pictures of bloodymary.dev.

    python3 pictures.py LAUNCH OUT

LAUNCH is the folder of the launch film, whose cast and night they share. OUT gets one scene file for each picture."""

import json
import os
import pathlib
import sys

LAUNCH, OUT = (pathlib.Path(a).resolve() for a in sys.argv[1:3])
sys.path.insert(0, str(LAUNCH))

import art  # noqa: E402
import build as film  # noqa: E402
from art import GOLD, INK, MOON, PAPER, RED, circle, part, prop, rect, shape, solid  # noqa: E402

Y = art.GROUND
FONT = {"id": "display", "type": "font", "path": os.path.relpath(LAUNCH / "fonts/Sansita-Black.ttf", OUT)}


def scene(width, height, fps, duration, layers, rigs, actors, background=None, **more):
    canvas = {"width": width, "height": height, "fps": fps}
    if background:
        canvas["background"] = background if isinstance(background, dict) else solid(background)
    return {"bm": 1, "use": ["lib:humanoid"], "canvas": canvas, "duration": duration, "layers": layers, "rigs": rigs, "actors": actors, **more}


def night(duration, actors, moon=(1000, 400), rigs=(), effects=(), layers=(), **more):
    """A 4:3 look at the night of the film."""
    world = film.world_actors()
    next(a for a in world if a["id"] == "moon")["keys"] = [{"t": 0, "x": moon[0], "y": moon[1]}]
    return scene(1440, 1080, 24, duration, film.world_layers() + [{"id": "stage"}, *layers], art.world()["rigs"] + art.cast()["rigs"] + list(rigs), world + actors, INK, effects=list(effects), **more)


def take(n):
    """One of the two walks of the film, seen from a little nearer. Nothing in it changes but the camera."""
    return film.take(n) | {"camera": {"shots": [{"start": 0, "x": 900, "y": 640, "zoom": 1.45}]}}


def sorry():
    """Mary shakes her head in the round window of the film, for the top of the page."""
    mary = {"id": "mary", "rig": "mary", "layer": "stage",
            "keys": [{"t": 0, "x": 690, "y": Y, "scale": 1.6, "gaze": {"camera": True}, "face": {"focus": 0.3, "joy": 0}}, {"t": 44, "face": {"focus": 0.3, "joy": 0}}, {"t": 52, "face": {"focus": 0, "joy": 0.9}}, {"t": 86, "face": {"focus": 0, "joy": 0.9}}, {"t": 95, "face": {"focus": 0.3, "joy": 0}}],
            "actions": [{"type": "idle", "start": 0, "duration": 12}, {"type": "shake_head", "start": 12, "duration": 28}, {"type": "idle", "start": 40, "duration": 56}]}
    made = night(96, [mary], (870, 400), camera={"shots": [{"start": 0, "x": 730, "y": 520, "zoom": 2.6}]})
    made["canvas"] |= {"width": 1080}
    return made


def faces():
    look = lambda t, gaze, **face: {"t": t, "gaze": gaze, "face": {"joy": 0, "surprise": 0, "anger": 0, "fear": 0, "smirk": 0, **face}}
    cam, up, side = {"camera": True}, {"x": 1500, "y": 100}, {"x": -400, "y": 700}
    mary = {"id": "mary", "rig": "mary", "layer": "stage",
            "keys": [{"t": 0, "x": 700, "y": Y, "scale": 1.6}, look(0, cam, joy=.9), look(18, cam, joy=.9), look(24, up, surprise=.9), look(42, up, surprise=.9), look(48, side, anger=.9), look(66, side, anger=.9), look(72, cam, smirk=.9), look(88, cam, smirk=.9), look(95, cam, joy=.9)],
            "actions": [{"type": "idle", "start": 0, "duration": 96}]}
    return night(96, [mary], (980, 380), camera={"shots": [{"start": 0, "x": 715, "y": 480, "zoom": 3.1}]})


def fight():
    shade = {"id": "shade", "rig": "shade", "layer": "stage",
             "keys": [{"t": 0, "x": 430, "y": Y, "scale": 1.6, "face": {"anger": 1}, "gaze": {"actor": "mary"}}, {"t": 39, "opacity": 1}, {"t": 43, "opacity": 0}],
             "actions": [{"type": "idle", "start": 0, "duration": 11}, {"type": "punch", "start": 12, "hand": "f", "intensity": 1.4}, {"type": "hit", "start": "blow.contact", "from": "front", "force": 2}]}
    mary = {"id": "mary", "rig": "mary", "layer": "stage",
            "keys": [{"t": 0, "x": 720, "y": Y, "scale": 1.6, "flip_x": True, "face": {"anger": .9}, "gaze": {"actor": "shade"}}, {"t": 52, "face": {"anger": .9, "joy": 0}}, {"t": 58, "face": {"anger": 0, "joy": .9}}],
            "actions": [{"type": "idle", "start": 0, "duration": 14}, {"type": "crouch", "start": 15, "duration": 13, "intensity": 1.4}, {"type": "punch", "id": "blow", "start": 26, "hand": "f", "intensity": 1.9, "duration": 34, "stop": 6, "stops": ["shade"]}]}
    burst = {"id": "burst", "start": "blow.contact+7", "duration": 44, "target": {"x": 420, "y": Y - 290}, "layer": "stage",
             "kind": {"type": "liquid", "fill": solid(INK), "smoothing": .5, "rim": {"width": 7, "angle": -50, "color": MOON}, "emitters": [{"burst": 46, "speed": [6, 30], "direction": -150, "spread": 210, "gravity": 1.5, "life": [20, 38], "size": [92, 18]}]}}
    crack = {"id": "crack", "start": "blow.contact", "duration": 20, "target": {"actor": "shade", "bone": "neck", "x": 10}, "layer": "stage", "place": "behind",
             "kind": {"type": "explosion", "style": "cartoon", "color": GOLD, "size": 2.2, "smoke": 0, "debris": 0, "flash": False}}
    rims = [film.rim("mary", 0, 80), film.rim("shade", 0, 40)]
    return night(80, [shade, mary], (900, 380), effects=[burst, crack, *rims], camera={"shots": [{"start": 0, "x": 600, "y": 620, "zoom": 1.55}]})


def cat():
    rigs = json.loads((OUT / "cat_rig.json").read_text())["rigs"]
    rigs.append({"id": "tom", "extends": "cat", "palette": {"coat": "#3b1a4f", "dark": "#260f36", "light": "#8a4a96", "ear": "#3b1a4f", "eye": GOLD}})
    tom = {"id": "tom", "rig": "tom", "layer": "stage", "keys": [{"t": 0, "x": -60, "y": Y, "scale": 3.4}],
           "actions": [{"type": "move", "start": 0, "to": 640, "style": "walk", "duration": 48}, {"type": "sit", "id": "sit"}, {"type": "look", "start": "sit.end+2", "at": {"x": 1130, "y": 330}, "duration": 34}]}
    return night(116, [tom], (1130, 330), rigs=rigs, effects=[film.rim("tom", 0, 116, 5, 4)])


def chart():
    """The votes of the blind judges, from docs/evidence.md."""
    rows = [("Own code", 20, "#2f8781"), ("bm, skill", 7, RED), ("bm, guide", 1, GOLD)]
    word = lambda text, size, color, align="left", **k: {"type": "text", "asset": "display", "text": text, "size": size, "align": align, "fill": solid(color), **k}
    rigs, actors = [], []
    for i, (name, votes, color) in enumerate(rows):
        x, start = 330 + 390 * i, 14 + 10 * i
        rigs.append({"id": f"bar_{i}", "bones": [{"id": "b"}, {"id": "up", "angle": -90}, {"id": "top", "y": -36 * votes - 34}],
                     "slots": [{"id": "bar", "bone": "up", "shape": shape({"d": f"M0 0H{36 * votes}", "stroke": solid(color), "stroke_width": 270, "cap": "butt"})},
                               {"id": "n", "bone": "b", "shape": word(name, 74, PAPER, "center", y=86)},
                               {"id": "v", "bone": "top", "shape": word(str(votes), 130, PAPER, "center")}]})
        actors.append({"id": f"bar_{i}", "rig": f"bar_{i}", "layer": "chart", "keys": [
            {"t": 0, "x": x, "y": 930, "slots": {"bar": {"trim": {"to": 0}}, "v": {"opacity": 0}}}, {"t": start, "ease": "back", "slots": {"bar": {"trim": {"to": 0}}}}, {"t": start + 14, "slots": {"v": {"opacity": 0}}},
            {"t": start + 20, "slots": {"bar": {"trim": {"to": 1}}, "v": {"opacity": 1}}}]})
    rigs.append(art.words("title", "Judged best.", 112, 2, 200, MOON))
    rigs.append(art.words("oops", "Oh.", 150, 62, 200, RED))
    actors += [{"id": "title", "rig": "title", "layer": "chart", "keys": [{"t": 0, "x": 580, "y": 190}]}, {"id": "oops", "rig": "oops", "layer": "chart", "keys": [{"t": 0, "x": 580, "y": 360}]}]
    return scene(1440, 1080, 24, 110, [{"id": "chart"}], rigs, actors, INK, assets=[FONT])


def drink():
    """What the name promises."""
    inside = "M470 250H970L925 930Q920 965 885 965H555Q520 965 515 930Z"
    stalk = "M760 900C770 640 800 420 850 130C870 90 905 95 910 135C890 420 850 660 830 900Z"
    leaf = lambda x, y, s: part(f"M{x} {y}C{x - 70 * s} {y - 30 * s} {x - 80 * s} {y - 110 * s} {x - 20 * s} {y - 130 * s}C{x + 60 * s} {y - 140 * s} {x + 100 * s} {y - 60 * s} {x} {y}Z", "#5fb3a6")
    rigs = [prop("mask", ("m", shape(part(inside, "#ffffff")))),
            prop("celery", ("c", shape(leaf(850, 150, .9), leaf(920, 150, 1), part(stalk, "#8fd0a8"), part("M810 880C825 640 850 420 882 150", None, "#5fb3a6", 7)))),
            prop("glass", ("g", shape(part(inside, "#ffffff14"), part("M462 240L508 930Q514 972 555 972H885Q926 972 932 930L978 240", None, "#e9f6ee", 14), part("M540 330L570 800", None, "#ffffff66", 16)))),
            prop("table", ("t", shape(part(rect(0, 972, 1440, 200), "#0b383f"), part("M0 972H1440", None, "#5fb3a6", 5))))]
    actors = [{"id": "table", "rig": "table", "layer": "back"}, {"id": "mask", "rig": "mask", "layer": "mask"},
              {"id": "celery", "rig": "celery", "layer": "back", "keys": [{"t": 0, "x": 60, "y": -1000, "ease": "in"}, {"t": 46, "y": -1000, "ease": "in"}, {"t": 56, "x": 0, "y": 0}]}, {"id": "glass", "rig": "glass", "layer": "front"}]
    juice = {"id": "juice", "start": 0, "duration": 110, "target": {"x": 720, "y": 960}, "layer": "juice",
             "kind": {"type": "liquid", "fill": solid(RED), "smoothing": .5, "rim": {"width": 10, "angle": -90, "color": "#ff8a70"},
                      "surface": {"y": 40, "to": -560, "duration": 50, "ease": "inout", "waves": [{"height": 14, "length": 420, "speed": 7}, {"height": 7, "length": 210, "speed": -5}], "splashes": [{"t": 54, "x": 110, "strength": 120}]},
                      "emitters": [{"burst": 26, "delay": 54, "speed": [10, 26], "direction": -90, "spread": 60, "gravity": 1.1, "life": [22, 38], "size": [44, 10]}]}}
    return scene(1440, 1080, 24, 110, [{"id": "back"}, {"id": "mask"}, {"id": "juice", "matte": {"by": "mask"}}, {"id": "front"}], rigs, actors, "#0b3b45", effects=[juice])


def card():
    """The picture that a link shows."""
    mary = {"id": "mary", "rig": "mary", "layer": "stage", "keys": [{"t": 0, "x": 290, "y": 1010, "scale": 2.9, "gaze": {"camera": True}, "face": {"focus": .3}}], "actions": [{"type": "idle", "start": 0, "duration": 10}]}
    moon = [prop("night", ("n", shape(part(circle(0, 0, 330), art.linear(0, -330, 0, 330, (0, "#04161d"), (.5, "#0b3b45"), (1, "#2f8480"))), part(circle(70, -70, 150), MOON)))),]
    text = lambda id, words, size, color: prop(id, ("t", {"type": "text", "asset": "display", "text": words, "size": size, "fill": solid(color)}))
    rigs = moon + [art.cast()["rigs"][0], text("a", "Not for\nhumans.", 128, INK), text("b", "Tell your agent.", 62, INK), text("c", "bloodymary.dev", 62, RED)]
    at = lambda id, x, y, layer="words": {"id": id, "rig": id, "layer": layer, "keys": [{"t": 0, "x": x, "y": y}]}
    return scene(1200, 630, 24, 10, [{"id": "back"}, {"id": "stage"}, {"id": "words"}], rigs, [at("night", 270, 330, "back"), mary, at("a", 640, 200), at("b", 645, 480), at("c", 645, 560)], PAPER, assets=[FONT])


def icon():
    """The night window, small."""
    rigs = [prop("i", ("i", shape(part(circle(90, 90, 90), INK), part(circle(112, 66, 40), MOON), part("M8 128C40 96 74 104 104 122C130 136 152 128 173 124A90 90 0 0 1 8 128Z", RED))))]
    return scene(180, 180, 24, 1, [{"id": "l"}], rigs, [{"id": "i", "rig": "i", "layer": "l"}])


for name, make in {"walk_bad": lambda: take(1), "walk_good": lambda: take(2), "sorry": sorry, "faces": faces, "fight": fight, "cat": cat, "chart": chart, "drink": drink, "card": card, "icon": icon}.items():
    (OUT / f"{name}.json").write_text(json.dumps(make(), indent=1) + "\n")
