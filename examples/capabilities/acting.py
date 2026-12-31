"""Characters, animals and faces."""
from stage import *

from ink import gallop

OLD_HE = {"as": "grandpa", "seed": 4, "build": "round", "wear": "cardigan", "extra": ["moustache", "glasses"], "palette": {"top": "#5d6b45", "shirt": BONE, "pants": "#3b3433"}}
OLD_SHE = {"as": "grandma", "seed": 4, "hair": "bun", "wear": "cardigan", "palette": {"top": "#8f2f3a", "shirt": "#f3dfc8", "pants": "#4a3a48"}}


def company():
    """Ten times the same picture of Mary, and ten different actions."""
    s = Scene(84)
    s.mary()
    acts = [[{"type": "wave", "start": 10}], [{"type": "jump", "start": 14, "height": 90}], [{"type": "think", "start": 8, "duration": 40}],
            [{"type": "cheer", "start": 12}], [{"type": "bow", "start": 14}], [{"type": "laugh", "start": 6}],
            [{"type": "kick", "start": 20}], [{"type": "facepalm", "start": 16, "duration": 32}], [{"type": "salute", "start": 12, "duration": 34}],
            [{"type": "throw", "start": 16}]]
    for i, a in enumerate(acts):
        x, y = 135 + i % 5 * 232, 350 if i < 5 else 712
        s.ground(x, y, 190)
        s.actor(f"mary_{i}", keys=[k(0, x - 10, y, .47, pose="@stand")], rig="mary", actions=a)
    s.save("company")


def moods():
    """One way to walk, three moods."""
    s = Scene(120)
    for i, x in enumerate((560, 1500)):
        s.picture(f"ridge_{i}", "site", f"ridge_{i}", "back", [k(0, x, 705, 1.35)])
    for i, (name, x, size) in enumerate((("tree_3", 90, .75), ("tree_1", 1090, .95), ("tree_5", 1000, .8))):
        s.picture(name, "site", name, "back", [k(0, x, 640 + 6 * i, size)])
    who = [("sad", {"as": "man", "seed": 3, "hair": "short", "wear": "overcoat", "palette": {"top": "#4b5a5c", "pants": "#2c2b30"}}, "sad", 430, 400, 1),
           ("proud", {"as": "woman", "seed": 5, "hair": "bun", "wear": "coat", "extra": ["scarf"], "palette": {"top": RED, "scarf": OCHRE, "pants": INK}}, "proud", 60, 405, 1),
           ("sneaky", {"as": "boy", "seed": 2, "hair": "short", "wear": "hoodie", "palette": {"top": OCHRE, "pants": "#3e3440"}}, "sneaky", -150, 290, 1)]
    for id, cast, mood, x, size, amount in who:
        s.actor(id, keys=[k(0, x, 668, mood={"type": mood, "amount": amount})], cast=cast, size=size, view="side", ahead=30,
                actions=[{"type": "move", "to": x + 1200, "style": "sneak" if id == "sneaky" else "walk", "speed": {"sad": .55, "proud": 1.35, "sneaky": 1}[id]}])
    s.data["look"] = {"style": "paper", "vignette": 0, "haze": 0, "grain": 0}
    s.save("moods")


def flower():
    """He has something for her."""
    s = Scene(150, camera={"keys": [k(0, 600, 375, zoom=1, ease="inout"), k(70, 610, 455, zoom=1.32)]})
    s.picture("ridge", "site", "ridge_1", "back", [k(0, 600, 728, 1.15)])
    s.picture("house", "site", "house_0", "back", [k(0, 1010, 668, 2.1)])
    s.picture("tree", "site", "tree_1", "back", [k(0, 170, 680, 1.6)])
    s.actor("he", keys=[k(0, 210, 690), k(4, face={"joy": .3}), k(76, face={"joy": .7})], cast=OLD_HE, size=400, view="side", holds="flower",
            actions=[{"type": "move", "to": 500}, {"type": "reach", "id": "gift", "give": "she", "start": 56}])
    s.actor("she", keys=[k(0, 735, 690, gaze={"actor": "he"}), k(62, face={"surprise": .6, "joy": .3}), k(84, face={"surprise": 0, "joy": .9})], cast=OLD_SHE, size=370, view="side", facing="left")
    s.data["look"] = {"style": "paper", "vignette": 0, "haze": 0, "grain": 0}
    s.save("flower")


def ink():
    """A horse of wet ink. The stride is a clip of 24 ticks, so two of them are a loop."""
    s = Scene(48)
    s.rigs.append(gallop())
    for a in ("fore", "hoof", "rear", "heel", "chest", "plume"):
        s.asset("demo", a)
    s.actor("horse", keys=[k(0, 640, 385, .7)], rig="ink", play=[{"clip": "stride", "start": 0}])
    s.effect("drops", {"type": "emitter", "emitters": [{"rate": .8, "look": "disc", "source": "point", "life": [20, 40], "speed": [5, 15], "direction": 188, "spread": 70, "gravity": .22, "size": [15, 3], "colors": [RED, "#d9402f"]}]},
             {"x": 370, "y": 440}, prefill=True)
    s.save("ink")


def dog():
    """He arrives in a hurry, sits, and wants to know."""
    s = Scene(150)
    s.picture("ridge", "site", "ridge_0", "back", [k(0, 640, 730, 1.3)])
    s.picture("house", "site", "house_1", "back", [k(0, 230, 668, 1.25)])
    s.picture("tree", "site", "tree_0", "back", [k(0, 1040, 676, 1.7)])
    s.actor("rex", keys=[k(0, -160, 700), k(78, gaze={"camera": True}), k(96, face={"joy": .8}), k(112, bones={"head": {"angle": 0}}, ease="inout")],
            cast={"as": "corgi", "seed": 3}, size=300, actions=[{"type": "move", "to": 330, "style": "gallop"}, {"type": "move", "to": 640, "style": "trot"}, {"type": "sit"}, {"type": "bark", "times": 1, "start": 122}])
    s.data["look"] = {"style": "paper", "vignette": 0, "haze": 0, "grain": 0}
    s.data["camera"] = {"keys": [k(0, 600, 375, zoom=1), k(62, 600, 375, zoom=1, ease="inout"), k(100, 650, 505, zoom=1.85)]}
    s.save("dog")


def cat():
    """The cat has seen the bird. The bird has seen the cat."""
    s = Scene(144)
    s.picture("ridge", "site", "ridge_1", "back", [k(0, 600, 735, 1.2)])
    s.picture("house", "site", "house_2", "back", [k(0, 1075, 700, 1.55)])
    s.actor("cat", keys=[k(0, 170, 700, gaze={"actor": "bird"}), k(100, face={"surprise": .7}), k(124, gaze={"camera": True}, face={"surprise": 0, "sad": .5})], cast={"as": "blackcat", "seed": 2}, size=330,
            actions=[{"type": "move", "to": 420, "style": "stalk"}, {"type": "pounce", "to_x": 690, "height": 90, "start": 74}])
    s.actor("bird", keys=[k(0, 760, 700)], cast={"as": "bird", "seed": 2}, size=130, facing="left",
            actions=[{"type": "peck", "times": 3, "start": 6}, {"type": "fly", "to": 1090, "height": 420, "start": 78}])
    s.data["look"] = {"style": "paper", "vignette": 0, "haze": 0, "grain": 0}
    s.save("cat")


def fly():
    """A fly crosses the room, and a whole conversation happens in one face."""
    s = Scene(168)
    loop = "M1250 120C1000 60 760 330 860 420C960 500 1080 330 900 210C700 80 420 90 330 250C250 400 430 480 520 380C590 300 610 300 603 322"
    s.data["paths"] = [{"id": "way", "d": loop}]
    s.actor("she", keys=[k(0, 600, 1330, gaze={"actor": "fly"}, face={"joy": .25}), k(34, face={"joy": 0, "focus": .8}), k(70, face={"focus": 0, "disgust": .7}), k(104, face={"disgust": .2, "fear": .5, "surprise": .5}),
                         k(126, face={"disgust": 0, "fear": 0, "surprise": 1}), k(146, face={"surprise": 0, "anger": .9})],
            cast={"as": "teacher", "seed": 6, "hair": "bun", "wear": "cardigan", "extra": ["glasses"], "palette": {"top": RED, "shirt": BONE}}, view="front", size=1290)
    s.rigs.append({"id": "fly", "bones": [{"id": "o"}, {"id": "l", "parent": "o"}, {"id": "r", "parent": "o"}],
                   "slots": [{"id": "wl", "bone": "l", "shape": path(oval(-5, -21, 12, 19), "#8fa3a3aa")}, {"id": "wr", "bone": "r", "shape": path(oval(8, -21, 12, 19), "#8fa3a3aa")}, {"id": "b", "bone": "o", "shape": path(oval(0, 0, 19, 14) + oval(18, -4, 10), INK)}],
                   "clips": [{"id": "buzz", "duration": 4, "keys": [{"t": 0, "bones": {"l": {"angle": -30}, "r": {"angle": 30}}}, {"t": 2, "bones": {"l": {"angle": 15}, "r": {"angle": -10}}}, {"t": 4, "bones": {"l": {"angle": -30}, "r": {"angle": 30}}}]}]})
    s.actor("fly", "front", [k(0, path={"id": "way", "at": 0, "orient": False}, ease="inout"), k(112, path={"id": "way", "at": 1})], rig="fly", play=[{"clip": "buzz", "start": 0, "fade_out": 4}])
    s.data["look"] = {"style": "paper", "vignette": 0, "haze": 0, "grain": 0}
    s.save("fly")


def arc():
    """A jump to look at in one picture."""
    s = Scene(60)
    s.mary()
    s.thing("floor", path("M60 0C420 -6 820 6 1140 0", stroke=INK, width=4), "back", [k(0, 0, 706)])
    s.actor("mary", keys=[k(0, 170, 702, .62, pose="@ready")], rig="mary", actions=[{"type": "jump", "start": 6, "to_x": 960, "height": 230}])
    s.save("arc")


SCENES = [arc, company, moods, flower, ink, dog, cat, fly]
