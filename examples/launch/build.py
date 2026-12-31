"""Writes the scenes of the launch film from its script and shot list.

It holds no motion of its own: walks, blows, gallops, springs, type and liquid are asked of the engine."""

import json
import pathlib

import art
from art import GOLD, INK, MOON, PAPER, RED, part, prop, rounded, shape, solid

HERE = pathlib.Path(__file__).parent
Y = art.GROUND
S = 1.6  # how large Mary stands

# ---------------------------------------------------------------- the script
IRIS = 388                 # the page opens
WALK = 452                 # the bad take
KNEE, FOOT = 520, 562      # what the critique says about it
GOOD = 604                 # the same framing, the good take
SIDE = 648                 # both at the same step
OLD = 712
CHASE = 768
DUCK = 846                 # the blow of the shadow goes over her
BLOW = 858
HIT = 875                  # hers does not
STOP = 10                  # hit-stop: it holds the clock of both, so what they do later is written that much earlier
FLEE = 950
HORSE = 976
RIDE = 1042
TYPE = 1092
FACE = 1164
LEAP = 1220
CUT = LEAP + 12
SOLID = LEAP + 60
PAGE = SOLID + 188
END = PAGE + 220

LINES = [  # id, tick, words, whose mouth
    ("one", 4, "I needed a video.", "mary_joke"),
    ("two", 62, "So I invented this.", "mary_joke"),
    ("three", 132, "Today.", "mary_joke"),
    ("legend", 210, "Say it three times.", "mary_page"),
    ("bm1", 262, "B M.", "mary_page"),
    ("bm2", 306, "B M.", "mary_page"),
    ("bm3", 350, "B M!", "mary_page"),
    ("better", SIDE + 14, "Better.", "mary_good"),
    ("grudge", OLD - 3, "Old takes hold grudges.", None),
    ("long", FACE + 6, "Long first day.", "mary_ride"),
    ("file", SOLID + 48, "One text file.", "mary_top"),
    ("badwalk", SOLID + 112, "One bad walk.", "mary_top"),
    ("nothumans", PAGE + 16, "Not for humans.", "mary_end"),
    ("agent", PAGE + 92, "Tell your agent.", "mary_end"),
]
MOTION = [{"type": "impact", "start": IRIS, "duration": 24, "strength": 1}, {"type": "impact", "start": "blow.contact", "duration": 18, "strength": 1.8},
          {"type": "shake", "start": HIT + 26, "duration": 26, "strength": 0.6}, {"type": "impact", "start": SOLID + 40, "duration": 14, "strength": 0.4, "direction": 90, "roll": 0}]


def tile(id, layer, n):
    return {"id": id, "rig": id, "layer": layer, "keys": [{"t": 0, "x": -2400, "y": 0}], "repeat": {"count": n, "x": 2400}}


def world_layers():
    return [{"id": "sky", "space": "screen"}, {"id": "moon", "parallax": {"x": .04, "y": .04}, "depth": .15}, {"id": "far", "parallax": {"x": .15, "y": .15}, "depth": .35},
            {"id": "mid", "parallax": {"x": .35, "y": .35}, "depth": .55}, {"id": "trees", "parallax": {"x": .62, "y": .62}, "depth": .8}, {"id": "ground"}]


def world_actors():
    return [{"id": "sky", "rig": "sky", "layer": "sky"}, {"id": "moon", "rig": "moon", "layer": "moon", "keys": [{"t": 0, "x": 1360, "y": 380, "scale": 1, "ease": "hold"}]},
            tile("far", "far", 8), tile("mid", "mid", 13), tile("trees", "trees", 20), tile("ground", "ground", 30)]


def rim(actor, start, end, dx=-5, dy=4):
    """The light of the moon on the edge of a figure."""
    return {"id": f"rim_{actor}", "start": start, "duration": end - start, "target": {"actor": actor}, "layer": "stage",
            "kind": {"type": "filter", "filter": {"type": "shadow", "mode": "inner", "color": MOON, "radius": 2, "offset_x": dx, "offset_y": dy, "opacity": 0.85}}}


def stiff():
    """The first take: straight legs, a rigid trunk and no weight, written by hand."""
    def legs(a, arm):
        return {"thigh_l": {"angle": 95 - a}, "thigh_r": {"angle": 89 + a}, "upper_arm_l": {"angle": 176 + arm}, "upper_arm_r": {"angle": 176 - arm}}
    still = {"shin_l": {"angle": 0}, "shin_r": {"angle": 0}, "foot_l": {"angle": -92}, "foot_r": {"angle": -88}, "forearm_l": {"angle": 0}, "forearm_r": {"angle": 0}, "spine": {"angle": -91}}
    return {"id": "stiff", "duration": 24, "keys": [{"t": 0, "bones": legs(31, -26) | still}, {"t": 12, "bones": legs(-31, 26)}, {"t": 23, "bones": legs(26, -22)}]}


def bad_walk(id, t0, x0):
    """Actor and late steps of the first take."""
    actor = {"id": id, "rig": "mary", "layer": "stage", "play": [{"clip": "stiff", "start": t0, "duration": 100, "fade_out": 6}],
             "keys": [{"t": t0, "x": x0, "y": Y, "scale": S, "ease": "linear"}, {"t": t0 + 60, "x": x0 + 840, "ease": "linear"}, {"t": t0 + 100, "x": x0 + 960}]}
    return actor, [{"start": t0 + 12 * i + 8, "type": "step", "pitch": -3} for i in range(1, 8)]


def show(actor, start, end):
    """Keeps an actor to its own shots."""
    keys = actor.setdefault("keys", [])
    if start:
        first = {"t": 0, "visible": False}
        keys[:] = [first] + keys
    for t, v in ((start, True), (end, False)):
        if v and not start or t >= END:
            continue
        same = next((k for k in keys if k["t"] == t and "ease" not in k), None)
        if same:
            same["visible"] = v
        else:
            keys.append({"t": t, "visible": v})
    keys.sort(key=lambda k: k["t"])
    return actor


def film():
    actors, effects, sounds, shots, rigs = [], [], [], [], []
    world = world_actors()
    shot = lambda start, **k: shots.append({"start": start, **k})
    sound = lambda start, type, **k: sounds.append({"start": start, "type": type, **k})

    def text(id, words, size, start, end, color, x, y, **k):
        rigs.append(art.words(f"w_{id}", words, size, start, end, color, **k))
        actors.append({"id": f"w_{id}", "rig": f"w_{id}", "layer": "words", "keys": [{"t": 0, "x": x, "y": y}]})

    def say(id, words, size, end, color, x, y, **k):
        text(id, words, size, id, end, color, x, y, **k)

    def code(id, line, lands, end, each=0.8):
        """One line of the scene, always in the same place. Its last letter lands on the tick `lands`, and the world answers."""
        start = lands - round(each * len(line)) - 5
        rigs.append(art.code(f"c_{id}", line, round(lands - each * len(line)), each))
        actors.append(show({"id": f"c_{id}", "rig": f"c_{id}", "layer": "words", "keys": [
            {"t": start, "x": 90, "y": 1180, "ease": "back"}, {"t": start + 7, "x": 90, "y": 985}, {"t": end - 5, "y": 985, "ease": "in"}, {"t": end, "y": 1180}]}, start, end + 1))
        sound(lands, "click", volume=0.8)

    def mary(id, start, end, keys, actions=(), **more):
        actors.append(show({"id": id, "rig": more.pop("rig", "mary"), "layer": "stage", "keys": keys, "actions": list(actions), **more}, start, end))

    # -------------------------------------------------------------- 1. the joke, on a blank page
    mary("mary_joke", 0, 200, [
        {"t": 0, "x": 960, "y": Y, "scale": S, "alive": False, "gaze": {"camera": True}, "face": {"focus": 0.25, "joy": 0}},  # she does not even blink
        {"t": 56, "alive": True}, {"t": 122, "alive": False},
        {"t": 146, "face": {"focus": 0.25, "joy": 0}},
        {"t": 160, "face": {"focus": 0, "joy": 1}}],
        [{"type": "idle", "start": 0, "duration": 58}, {"type": "present", "start": 58, "duration": 56, "intensity": 1.3}, {"type": "idle", "start": 114, "duration": 86}])
    shot(0, x=1040, y=452, zoom=4.7, to={"zoom": 4.9}, duration=56)
    shot(56, x=1125, y=575, zoom=2.35, to={"zoom": 2.45}, duration=66)
    shot(122, x=1040, y=452, zoom=4.7, to={"zoom": 5.1}, ease="inout", duration=78)
    say("one", "I needed\na video.", 180, 55, INK, 1010, 500)
    say("two", "So I invented\nthis.", 140, 121, INK, 880, 200)
    say("three", "Today.", 230, 199, INK, 1040, 600, by="char", each=0.5)
    rigs.append(art.manuscript())  # what she invented, half in the picture
    actors.append(show({"id": "manuscript", "rig": "manuscript", "layer": "words", "keys": [{"t": 60, "x": 1000, "y": 1200, "ease": "back"}, {"t": 76, "y": 560, "ease": "linear"}, {"t": 121, "y": 535}]}, 60, 122))
    sound(62, "whoosh", length=14, volume=0.5)

    # -------------------------------------------------------------- 2. say it three times
    mary("mary_page", 200, WALK, [
        {"t": 200, "x": 400, "y": Y, "scale": S, "gaze": {"camera": True}, "face": {"smirk": 0.4}},
        {"t": 256, "gaze": {"x": 760, "y": 420}},
        {"t": 300, "gaze": {"x": 1040, "y": 400}},
        {"t": 344, "gaze": {"x": 1360, "y": 380}, "face": {"smirk": 0.4, "surprise": 0}},
        {"t": IRIS + 4, "face": {"smirk": 0, "surprise": 0.9}},
        {"t": IRIS + 34, "face": {"surprise": 0.9, "joy": 0}},
        {"t": IRIS + 44, "gaze": {"camera": True}, "face": {"surprise": 0.1, "joy": 0.7}}],
        [{"type": "idle", "start": 200, "duration": 8}, {"type": "beckon", "start": 208, "duration": 44, "hand": "f"}, {"type": "point", "start": 256, "duration": 120, "at": {"x": 1360, "y": 380}},
         {"type": "gasp", "start": IRIS + 2, "duration": 40}, {"type": "idle", "start": IRIS + 42}])
    shot(200, x=590, y=560, zoom=2.0, to={"zoom": 2.15}, duration=56)
    shot(256, x=960, y=540, zoom=1)
    shot(IRIS + 28, x=520, y=500, zoom=2.1, to={"zoom": 2.25}, ease="out", duration=36)
    say("legend", "Say it\nthree times.", 140, 255, INK, 880, 430)
    for id, x, y, size in (("bm1", 615, 440, 120), ("bm2", 915, 450, 200), ("bm3", 1360, 482, 300)):
        say(id, "bm", size, IRIS + 1, INK if id == "bm3" else RED, x, y, by="line", align="center")
    line = lambda d, w: shape(part(d, None, INK, w))
    rigs.append(prop("draft", ("ground", line(f"M0 {Y - 8}H1920", 7)), ("far", line("M0 640" + art.FAR, 5)), ("mid", line("M0 740" + art.MID, 5)),
                     ("tree_a", line(art.tree(220, 850, 1.25), 4)), ("tree_b", line(art.tree(980, 850, .9, -1), 4)), ("tree_c", line(art.tree(1660, 850, 1.5, -1), 4)), ("moon", line(art.circle(1360, 380, 210), 7))))
    beats = ((284, 20, "hills", ["ground", "far", "mid"]), (328, 22, "trees", ["tree_a", "tree_b", "tree_c"]), (366, 18, None, ["moon"]))
    drawn = [{"t": 262, "slots": {n: {"trim": {"to": 0}} for *_, names in beats for n in names}}]
    for t, d, name, names in beats:
        drawn += [{"t": t, "ease": "inout", "slots": {n: {"trim": {"to": 0}} for n in names}}, {"t": t + d, "slots": {n: {"trim": {"to": 1}} for n in names}}]
        if name:
            code(name, f'"rig": "{name}"', t, t + 21, each=0.9)
    code("moon", '"rig": "moon"', IRIS, IRIS + 14, each=1.2)
    actors.append({"id": "page", "rig": "page", "layer": "page"})
    actors.append(show({"id": "draft", "rig": "draft", "layer": "page", "keys": drawn}, 262, IRIS + 40))
    rigs += [prop("page", ("p", shape(part("M-60 -60H1980V1140H-60Z", PAPER)))), prop("iris", ("i", shape(part(art.circle(0, 0, 100), INK))))]
    actors.append({"id": "iris", "rig": "iris", "layer": "iris", "keys": [
        {"t": 0, "x": 1360, "y": 380, "scale": 0.001, "ease": "hold"}, {"t": IRIS, "scale": 0.001, "ease": "in"}, {"t": IRIS + 20, "scale": 19, "ease": "hold"},
        {"t": PAGE - 20, "x": 700, "y": 480, "scale": 19, "ease": "out"}, {"t": PAGE, "scale": 0.001}]})
    sound(IRIS - 24, "riser", length=24, volume=0.7)
    sound(IRIS, "boom", volume=0.7, pitch=-3)
    sound(IRIS + 6, "wind", length=60, volume=0.35)

    # -------------------------------------------------------------- 3. the turn
    bad, late = bad_walk("mary_bad", WALK, 420)
    actors.append(show(bad, WALK, KNEE))
    sounds.extend(s for s in late if s["start"] < KNEE)
    shot(WALK, zoom=1.35, track={"actor": "mary_bad", "x": 120, "y": -260, "lag": 5})
    code("stiff", '"clip": "stiff"', WALK + 14, KNEE - 6)
    # what is wrong, on her body: the legs and nothing else
    bx = 420 + 14 * (KNEE - WALK)
    legs = lambda a: {"thigh_l": {"angle": 95 - a}, "thigh_r": {"angle": 89 + a}, "shin_l": {"angle": 0}, "shin_r": {"angle": 0}, "foot_l": {"angle": -92}, "foot_r": {"angle": -88}}
    mary("mary_marked", KNEE, GOOD, [
        {"t": KNEE, "x": bx, "y": Y, "scale": S, "ease": "linear", "bones": legs(31)}, {"t": KNEE + 20, "ease": "inout", "bones": legs(-20)}, {"t": FOOT, "x": bx + 170, "ease": "hold", "bones": legs(26)},
        {"t": FOOT + 10, "x": bx + 170, "ease": "inout"}, {"t": FOOT + 26, "x": bx + 285}], settle=False)
    shot(KNEE, zoom=3.0, track={"actor": "mary_marked", "x": 165, "y": -120})
    shot(FOOT, x=bx + 170 + 215, y=Y - 100, zoom=3.0)
    code("critique", "bm critique", KNEE, GOOD - 16, each=1)
    for id, start, end, bone, words in (("knee", KNEE + 2, FOOT, "thigh_l", "No knee\nbends."), ("foot", FOOT + 1, GOOD, "shin_l", "Slides\n115 px.")):
        rigs.append(prop(f"m_{id}", ("ring", shape(part(art.circle(0, 0, 46), None, GOLD, 12)))))
        actors.append(show({"id": f"m_{id}", "rig": f"m_{id}", "layer": "marks", "attach": {"actor": "mary_marked", "bone": bone, "inherit_rotation": False, "inherit_scale": False},
                            "keys": [{"t": start, "scale": 1.9, "ease": "out", "slots": {"ring": {"trim": {"to": 0}}}}, {"t": start + 7, "scale": 1, "slots": {"ring": {"trim": {"to": 1}}}}]}, start, end))
        text(id, words, 190, start + 1, end, PAPER, 1010, 390, each=2)
        sound(start, "hit", volume=0.6, pitch=5)
    rigs.append(prop("skid", ("l", shape(part("M0 0H115", None, GOLD, 9)))))
    actors.append(show({"id": "skid", "rig": "skid", "layer": "marks", "keys": [{"t": FOOT + 10, "x": bx + 170 + 95, "y": Y + 16, "ease": "inout", "slots": {"l": {"trim": {"to": 0}}}}, {"t": FOOT + 26, "slots": {"l": {"trim": {"to": 1}}}}]}, FOOT + 10, GOOD))
    # the same framing, the good take
    code("walk", '"style": "walk"', GOOD, SIDE)
    shot(GOOD, zoom=3.0, track={"actor": "mary_good", "x": 165, "y": -120})
    gx = lambda t: 1480 + 10.3 * (t - GOOD + 30) - 20  # where she is while she walks
    shot(SIDE, zoom=1.5, track={"actor": "mary_good", "x": -210, "y": -255, "lag": 0})
    say("better", "Better.", 190, OLD - 1, PAPER, 110, 250)
    stop = SIDE + 48
    mary("old", SIDE, OLD + 32, [
        {"t": SIDE, "x": gx(SIDE) - 330, "y": Y, "scale": S, "ease": "linear", "face": {"focus": 0, "anger": 0}}, {"t": stop, "x": gx(stop) - 330, "ease": "out"}, {"t": stop + 10, "x": gx(stop) - 290},
        {"t": OLD + 6, "gaze": {"x": 4000, "y": 500}, "face": {"anger": 0}}, {"t": OLD + 18, "face": {"anger": 0.8}}], rig="old",
        play=[{"clip": "stiff", "start": SIDE - 24, "duration": stop + 8 - SIDE + 24, "speed": 0.78, "fade_out": 8}])
    ox = gx(stop) - 290
    X = 4900  # where she stops running
    mary("shade", OLD + 18, HIT + 12, [
        {"t": OLD + 18, "x": ox, "y": Y, "scale": S, "opacity": 0, "face": {"anger": 1}, "gaze": {"x": 6000, "y": 500}}, {"t": OLD + 28, "opacity": 1, "x": ox, "ease": "hold"}, {"t": CHASE, "x": X - 2350},
        {"t": HIT + 3, "opacity": 1}, {"t": HIT + 6, "opacity": 0}],
        [{"type": "move", "start": CHASE, "to": X - 270, "style": "sprint", "duration": DUCK - CHASE - 6}, {"type": "punch", "start": DUCK - 13, "hand": "f", "intensity": 1.4},
         {"type": "hit", "id": "hurt", "start": "blow.contact", "from": "front", "force": 2}], rig="shade")
    mary("mary_good", GOOD, RIDE - STOP, [
        {"t": GOOD - 30, "x": 1480, "y": Y, "scale": S, "mood": {"type": "proud", "amount": 0.7}, "face": {"joy": 0.7}},
        {"t": OLD, "visible": False}, {"t": CHASE, "visible": True, "gaze": {"x": 2300, "y": 500}, "face": {"joy": 0.6, "fear": 0, "surprise": 0}},
        {"t": CHASE + 10, "face": {"joy": 0, "fear": 0.9, "surprise": 0.5}, "mood": {"type": "proud", "amount": 0}, "gaze": {}},
        {"t": DUCK - 16, "face": {"fear": 0, "surprise": 0, "anger": 0.9}, "gaze": {"actor": "shade"}},
        {"t": HIT + 14, "gaze": {"x": X - 500, "y": 860}, "face": {"anger": 0.9, "joy": 0}}, {"t": HIT + 16, "face": {"anger": 0, "joy": 0.8, "surprise": 0, "fear": 0}},
        {"t": HIT + 30, "gaze": {"x": X - 700, "y": 100}, "face": {"joy": 0.8, "surprise": 0, "fear": 0}}, {"t": HIT + 38, "face": {"joy": 0, "surprise": 0.8, "fear": 0.9}},
        {"t": FLEE - STOP, "gaze": {}}],
        [{"type": "move", "start": GOOD - 30, "to": 4200, "style": "walk"}, {"type": "move", "start": CHASE + 6, "to": X, "style": "run", "duration": DUCK - 20 - CHASE - 6},
         {"type": "move", "start": DUCK - 20, "to": X - 50, "duration": 12}, {"type": "crouch", "start": DUCK - 8, "intensity": 1.4},
         {"type": "punch", "id": "blow", "start": BLOW, "hand": "f", "intensity": 1.9, "duration": 46, "stop": STOP, "stops": ["shade"]},
         {"type": "gasp", "start": HIT + 34, "duration": 26, "intensity": 2}, {"type": "move", "start": HIT + 38, "to": X + 130, "duration": 26, "face": "left", "lean": -14}, {"type": "move", "start": FLEE - STOP, "to": 8050, "style": "sprint", "duration": 104}, {"type": "jump", "start": RIDE - 14 - STOP, "to_x": 8200, "height": 260}])
    shot(OLD, x=ox + 270, y=540, zoom=2.0, to={"zoom": 2.35, "x": ox + 225, "y": 510}, ease="inout", duration=CHASE - OLD)
    say("grudge", "Old takes\nhold grudges.", 150, CHASE - 1, PAPER, 860, 650)
    sound(OLD, "drone", length=CHASE - OLD, volume=0.35)
    sound(OLD + 16, "glitch", length=12, volume=0.3)
    shot(CHASE, zoom=0.92, track={"actor": "mary_good", "x": -230, "y": -290, "lag": 3})
    code("run", '"style": "run"', CHASE + 14, DUCK - 18)
    effects.append({"id": "trail", "start": CHASE + 4, "duration": DUCK - CHASE, "target": {"actor": "shade"}, "layer": "stage", "kind": {"type": "echo", "copies": 4, "every": 3, "tint": "#1f6d6a", "opacity": 0.45}})
    shot(DUCK - 18, x=X - 170, y=590, zoom=1.6, to={"zoom": 1.8, "x": X - 160}, duration=HIT - DUCK + 13)
    code("punch", '"type": "punch"', HIT, HIT + 22)
    shot(HIT - 5, x=X - 180, y=510, zoom=2.7, to={"zoom": 2.9}, duration=17)
    shot(HIT + 12, x=X - 330, y=560, zoom=1.35, to={"x": X - 430, "y": 450, "zoom": 0.72}, ease="inout", duration=30)
    shot(HIT + 46, x=X - 110, y=570, zoom=1.45, to={"x": X - 60, "zoom": 1.5}, duration=FLEE - HIT - 46)  # she sees it before she runs
    effects.append({"id": "crack", "start": "blow.contact", "duration": 24, "target": {"actor": "shade", "bone": "neck", "x": 10}, "layer": "stage", "place": "behind",
                    "kind": {"type": "explosion", "style": "cartoon", "color": GOLD, "size": 2.6, "smoke": 0, "debris": 0, "flash": False}})
    ink = lambda **k: {"type": "liquid", "fill": solid(INK), "smoothing": 0.5, "rim": {"width": 7, "angle": -50, "color": MOON}, **k}
    effects.append({"id": "burst", "seed": 10, "start": "blow.contact+11", "duration": 60, "target": {"x": X - 300, "y": Y - 290}, "layer": "fx",
                    "kind": ink(emitters=[{"burst": 60, "speed": [6, 32], "direction": -165, "spread": 180, "gravity": 1.3, "life": [24, 46], "size": [92, 18]}])})
    code("liquid", '"type": "liquid"', HIT + 40, FLEE - 2)
    sound(HIT, "hit", volume=1, pitch=-4)
    sound(HIT + 14, "sub_drop", length=40, volume=0.8)
    sound(HIT + 20, "drone", length=RIDE - HIT - 20, volume=0.45, pitch=-5)

    # -------------------------------------------------------------- 4. the chase: ink, a horse, a word, a face, a leap
    shot(FLEE, zoom=0.72, track={"actor": "mary_good", "x": -420, "y": -430, "lag": 3})
    v = 50.2
    at = lambda t: 7716 + v * (t - RIDE)  # where the croup of the horse is
    actors.append(show({"id": "horse", "rig": "pale", "layer": "stage", "keys": [{"t": RIDE - 60, "x": 5550, "y": Y, "scale": 2.1, "opacity": 0}, {"t": RIDE - 18, "opacity": 0}, {"t": RIDE - 14, "opacity": 1}],
                        "actions": [{"type": "move", "start": RIDE - 60, "to": 65000, "style": "gallop", "speed": 0.8}, {"type": "jump", "start": LEAP + 1, "to_x": 20300, "height": 430, "duration": 76}]}, RIDE - 60, SOLID))
    actors.append(show({"id": "moonball", "rig": "moonball", "layer": "stage", "keys": [
        {"t": HORSE + 6, "x": at(HORSE + 6), "ease": "linear"}, {"t": HORSE + 6, "y": -250, "ease": "bounce"}, {"t": HORSE + 24, "y": 568}, {"t": RIDE - 8, "x": at(RIDE - 8)},
        {"t": RIDE - 32, "ease": "inout", "slots": {"ball": {"morph": {"to": "horse"}}}}, {"t": RIDE - 18, "slots": {"ball": {"morph": {"at": 1}}}, "opacity": 1}, {"t": RIDE - 10, "opacity": 0}]}, HORSE + 6, RIDE - 8))
    code("horse", '"to": "horse"', RIDE - 32, RIDE - 1)
    sound(HORSE + 15, "chime", volume=0.7)
    sound(RIDE - 32, "magic", length=26, volume=0.8)
    mary("mary_ride", RIDE, SOLID, [
        {"t": RIDE, "x": 0, "y": 225, "scale": S, "face": {"fear": 0.8, "joy": 0, "smirk": 0}, "gaze": {}, "bones": {"spine": {"angle": -66}, "chest": {"angle": 6}, "thigh_l": {"angle": 32}, "shin_l": {"angle": 84}},
         "slots": {k: {"opacity": 0} for k in ("thigh_r", "shin_r", "foot_r")}},
        {"t": TYPE + 4, "face": {"fear": 0.8, "joy": 0}}, {"t": TYPE + 20, "face": {"fear": 0, "joy": 0.7}},
        {"t": FACE, "face": {"joy": 0.4, "focus": 0, "fear": 0}, "gaze": {"camera": True}}, {"t": FACE + 6, "face": {"joy": 0, "focus": 0.3}}, {"t": FACE + 38, "alive": False, "face": {"smirk": 0, "focus": 0.3}}, {"t": FACE + 46, "face": {"smirk": 0.9, "focus": 0}},
        {"t": CUT, "gaze": {}, "face": {"smirk": 0.9, "joy": 0}}, {"t": CUT + 8, "face": {"smirk": 0, "joy": 1}}],
        attach={"actor": "horse", "bone": "seat", "inherit_scale": False}, settle=False,
        contacts=[{"ik": h, "start": RIDE, "duration": SOLID - RIDE, "target": {"actor": "horse", "bone": "hold"}, "rotation": False} for h in ("hand_l", "hand_r")])
    shot(RIDE, zoom=0.72, track={"actor": "horse", "x": -300, "y": -400, "lag": 4})
    code("gallop", '"style": "gallop"', RIDE + 18, TYPE - 1)
    # each letter comes up under the hooves: the word is the road
    left = at(TYPE) + 540
    for i, c in enumerate("FASTER"):
        rigs.append({"id": f"letter_{i}", "perspective": {"strength": 1, "distance": 4000}, "bones": [{"id": "b", "pitch": 12}], "slots": [{"id": "l", "bone": "b", "shape": {
            "type": "solid", "form": {"type": "prism", "text": c, "asset": "display", "size": 780, "depth": 160}, "fill": solid("#2f8781"), "front": solid(MOON), "side": solid("#1f6d6a"), "shine": 0.1}}]})
        x = left + 470 * i
        up = round(RIDE + (x - 7716) / v) - 15
        actors.append(show({"id": f"letter_{i}", "rig": f"letter_{i}", "layer": "road", "keys": [{"t": up, "x": x, "y": Y + 1300, "ease": "back"}, {"t": up + 13, "y": Y + 295}]}, up, FACE))
        sound(up + 7, "hit", pitch=2 * i, volume=0.7)
    shot(TYPE, x=left + 1160, y=770, zoom=0.64, to={"x": left + 1330}, duration=FACE - TYPE)
    shot(FACE, zoom=3.2, track={"actor": "mary_ride", "bone": "head", "x": 130, "y": 40, "lag": 2})
    say("long", "Long\nfirst day.", 150, CUT - 1, PAPER, 1130, 250)
    shot(CUT, x=17150, y=400, zoom=0.8, to={"x": 18800}, duration=SOLID - CUT)
    sound(CUT - 24, "riser", length=24, volume=0.6)
    for who in ("horse", "mary_ride"):  # against the moon they are nearly silhouettes
        effects.append({"id": f"backlit_{who}", "start": CUT, "duration": SOLID - CUT, "target": {"actor": who}, "layer": "stage",
                        "kind": {"type": "filter", "filter": {"type": "tint", "color": "#0a2229", "mix": 0.8, "blend": "normal"}}})
    # the ink that hunts them comes up where the shadow burst
    rise = HIT + 22
    flow = [(rise, X - 800, 900, "inout"), (rise + 26, X - 640, 60, "linear"), (FLEE - 6, X - 580, 60, "linear"), (RIDE - 1, 6550, 0, "hold"), (RIDE, at(RIDE) - 640, 0, "linear"), (FACE + 10, at(FACE + 10) - 640, 0, "linear")]
    keys = [{"t": t, "x": x, "y": Y + dy, "ease": ease, "scale": 1.15} for t, x, dy, ease in flow]
    beat = [{"t": t, "ease": "inout", "slots": {"body": {"morph": {"to": to}}}} for t, to in zip(range(rise + 14, FACE - 14, 22), ["over", "back"] * 20)]
    beat += [{"t": k["t"] + 21, "slots": {"body": {"morph": {"at": 1}}}} for k in beat]
    rigs.extend(art.wave())
    actors.append(show({"id": "wave", "rig": "wave", "layer": "behind", "keys": sorted(keys + beat, key=lambda k: k["t"])}, rise, FACE + 10))
    actors.append(show({"id": "glare", "rig": "glare", "layer": "behind", "attach": {"actor": "wave", "bone": "b"}, "keys": [{"t": rise, "scale": 1}]}, rise + 16, FACE + 10))
    effects.append({"id": "ink", "start": rise, "duration": FACE + 10 - rise, "target": {"actor": "wave"}, "layer": "behind", "place": "behind",
                    "kind": ink(slots=["body"], emitters=[{"rate": 1.2, "speed": [8, 22], "direction": -40, "spread": 70, "gravity": 0.9, "life": [18, 34], "size": [70, 16]}])})

    # -------------------------------------------------------------- 5. the claim, on something solid
    hx = 40960
    next(a for a in world if a["id"] == "moon")["keys"] += [
        {"t": FACE, "x": 1120, "y": 420, "scale": 1.15, "ease": "hold"}, {"t": CUT, "x": 1636, "y": 330, "scale": 2.6, "ease": "hold"}, {"t": SOLID, "x": 1360 + 1600, "y": 330, "scale": 1}]
    next(a for a in world if a["id"] == "moon")["keys"][1:1] = [  # out of the picture while there is something to read in it
        {"t": KNEE, "x": 1360, "y": -900, "scale": 1, "ease": "hold"}, {"t": SIDE, "x": 1360, "y": 380, "scale": 1, "ease": "hold"}]
    rigs.append({"id": "slab", "perspective": {"strength": 1, "distance": 2600}, "bones": [{"id": "b"}], "slots": [{"id": "l", "bone": "b", "shape": {
        "type": "solid", "form": {"type": "prism", "text": "bm", "asset": "display", "size": 640, "depth": 220}, "fill": solid("#b9244a"), "front": solid(RED), "side": solid("#b9244a"), "shine": 0.25}}]})
    actors.append(show({"id": "slab", "rig": "slab", "layer": "behind", "keys": [
        {"t": SOLID, "x": hx - 290, "y": Y + 600, "ease": "back", "bones": {"b": {"yaw": 200}}}, {"t": SOLID + 34, "y": Y - 120, "bones": {"b": {"yaw": 16}}, "ease": "inout"}, {"t": PAGE, "bones": {"b": {"yaw": 10}}}]}, SOLID, PAGE))
    mary("mary_top", SOLID + 22, PAGE, [{"t": SOLID + 22, "x": hx - 85, "y": -200, "scale": S * .8, "ease": "in", "face": {"surprise": 0.6, "joy": 0}}, {"t": SOLID + 40, "y": Y - 246}, {"t": SOLID + 54, "face": {"surprise": 0, "joy": 0.7}, "gaze": {"camera": True}},
        {"t": SOLID + 104, "face": {"joy": 0.7, "smirk": 0}}, {"t": SOLID + 112, "face": {"joy": 0, "smirk": 0.8}}],
        [{"type": "land", "start": SOLID + 40}, {"type": "hands_on_hips", "start": SOLID + 62, "duration": 48}, {"type": "shrug", "start": SOLID + 112, "duration": 34}])
    shot(SOLID, x=hx, y=540, zoom=1, to={"zoom": 1.05}, duration=PAGE - SOLID)
    effects.append({"id": "pool", "start": SOLID, "duration": PAGE - SOLID, "target": {"x": hx, "y": Y}, "layer": "fx", "kind": ink(surface={"y": -880, "to": 26, "duration": 24, "ease": "out", "waves": [{"height": 9, "length": 520, "speed": 4}, {"height": 5, "length": 260, "speed": -3}],
                    "splashes": [{"t": SOLID + 10, "x": -420, "strength": 110}]})})
    effects.append({"id": "flood", "start": SOLID - 14, "duration": 14, "target": {"x": 960, "y": 0}, "layer": "words", "kind": ink(surface={"y": 1200, "to": -60, "duration": 14, "ease": "in", "waves": [{"height": 50, "length": 900, "speed": 18}]})})
    sound(SOLID - 16, "whoosh", length=30, volume=0.9, pitch=-7)
    sound(SOLID + 6, "boom", volume=0.7, pitch=-5)
    out = PAGE - 21
    say("file", "One text file.", 98, out, PAPER, 1200, 660)
    text("frames", f"{END:,} frames.", 98, SOLID + 80, out, PAPER, 1200, 770)
    say("badwalk", "One bad walk.", 98, out, GOLD, 1200, 880)

    # -------------------------------------------------------------- 6. the end card
    agent = PAGE + 92
    mary("mary_end", PAGE - 20, END, [{"t": PAGE - 20, "x": hx + 20000, "y": Y, "scale": S, "gaze": {"camera": True}, "face": {"focus": 0.3, "joy": 0}}, {"t": agent + 10, "face": {"focus": 0.3, "joy": 0}}, {"t": agent + 24, "face": {"focus": 0, "joy": 0.9}}],
         [{"type": "idle", "start": PAGE - 20, "duration": 38}, {"type": "shake_head", "start": PAGE + 18, "duration": 30}, {"type": "idle", "start": PAGE + 48, "duration": 40}, {"type": "point", "start": agent - 4, "duration": 50, "at": {"x": hx + 20600, "y": 560}}, {"type": "idle", "start": agent + 46}])
    shot(PAGE - 20, x=hx + 20000 + 175, y=530, zoom=2.4, to={"zoom": 2.5}, duration=END - PAGE + 20)
    say("nothumans", "Not for humans.", 122, agent - 6, INK, 850, 520)
    say("agent", "Tell your agent.", 122, END + 10, INK, 850, 520)
    text("url", "bloodymary.dev", 122, agent + 36, END + 10, RED, 850, 670, by="char", each=0.6)
    sound(PAGE - 18, "whoosh", length=20, volume=0.6)

    for a in ("mary_page", "mary_bad", "mary_marked", "old", "shade", "mary_good", "horse", "mary_ride", "mary_top"):
        on = [k["t"] for k in next(x for x in actors if x["id"] == a)["keys"] if "visible" in k]
        effects.append(rim(a, IRIS + 8 if a == "mary_page" else on[-2], on[-1]))
    cast = art.cast()["rigs"]
    for r in cast:
        r["clips"] = [stiff()]
    horse = json.loads((HERE / "horse.json").read_text())["rigs"]
    return {
        "bm": 1, "use": [{"from": "./figure.json", "rigs": ["humanoid"]}], "canvas": {"width": 1920, "height": 1080, "fps": 30, "background": solid(PAPER)}, "duration": END,
        "assets": [{"id": "display", "type": "font", "path": "fonts/Sansita-Black.ttf"}, {"id": "mono", "type": "font", "path": "../assets/fonts/JetBrainsMono-Bold.ttf"}, {"id": "stroll", "type": "audio", "path": "../../out/launch/stroll.wav"}],
        "layers": [{"id": "iris", "space": "screen"}] + world_layers() + [{"id": "behind"}, {"id": "road"}, {"id": "page", "space": "screen", "matte": {"by": "iris", "mode": "invert"}},
                   {"id": "stage"}, {"id": "fx"}, {"id": "marks"}, {"id": "words", "space": "screen"}],
        "rigs": horse + art.world()["rigs"] + cast + [art.horse(), art.moonball()] + rigs, "actors": world + actors, "effects": effects, "camera": {"motion": MOTION, "shots": sorted(shots, key=lambda s: s["start"])},
        "light": {"yaw": 25, "pitch": 30, "color": "#fff1d6", "ambient": 0.6},
        "voice": {"provider": "vois", "voice": "premium/ada", "engine": "fast", "language": "English"},
        "lines": [{"id": id, "text": words, "start": t, **({"actor": who} if who else {})} for id, t, words, who in LINES],
        "beats": {"night": IRIS, "flight": CHASE, "ink": rise, "ride": RIDE, "aside": FACE, "over_the_moon": CUT, "claim": SOLID + 40, "blank": PAGE},
        "audio": {"auto": True, "auto_volume": 0.8, "room": 0.4,
                  "tracks": [{"id": "stroll_bad", "asset": "stroll", "start": WALK, "duration": KNEE - WALK, "volume": 0.5, "fade_out": 2},
                             {"id": "stroll_good", "asset": "stroll", "start": GOOD, "duration": OLD - GOOD, "volume": 0.4, "fade_out": 4, "duck": {"under": "lines", "amount": 0.75}}],
                  "music": {"mood": "heroic", "key": "D minor", "tempo": 150, "start": CHASE, "duration": PAGE - CHASE + 10, "volume": 0.75, "fade_out": 14},
                  "sounds": sorted(sounds, key=lambda s: str(s["start"]))},
    }


def take(n):
    """One of the two walks alone, for `bm critique`."""
    if n == 1:
        actor, steps = bad_walk("mary", 0, 420)
        audio = {"sounds": steps}
    else:
        actor = {"id": "mary", "rig": "mary", "layer": "stage", "keys": [{"t": 0, "x": 420, "y": Y, "scale": S}], "actions": [{"type": "move", "start": 0, "to": 1380, "style": "walk"}]}
        audio = {"auto": True}
    mary = art.cast()["rigs"][0] | {"clips": [stiff()]}
    return {"bm": 1, "use": [{"from": "./figure.json", "rigs": ["humanoid"]}], "canvas": {"width": 1920, "height": 1080, "fps": 30, "background": solid(PAPER)}, "duration": 110, "layers": world_layers() + [{"id": "stage"}],
            "rigs": art.world()["rigs"] + [mary], "actors": world_actors() + [actor], "effects": [rim("mary", 0, 110)], "audio": audio}


def stroll():
    """The tune of the walk. `make.sh` renders it to a file, because a scene has one score."""
    return {"bm": 1, "canvas": {"width": 64, "height": 64, "fps": 30}, "duration": 180, "layers": [{"id": "none"}],
            "audio": {"room": 0.4, "music": {"mood": "playful", "key": "D minor", "tempo": 112}}}


if __name__ == "__main__":
    for name, scene in (("launch", film()), ("take_1", take(1)), ("take_2", take(2)), ("stroll", stroll())):
        (HERE / f"{name}.json").write_text(json.dumps(scene, indent=1) + "\n")
