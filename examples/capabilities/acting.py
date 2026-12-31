"""Characters, animals and faces."""
from stage import *

from ink import gallop

OLD_HE = {"as": "grandpa", "seed": 4, "build": "round", "wear": "cardigan", "extra": ["moustache", "glasses"], "palette": {"top": "#5d6b45", "shirt": BONE, "pants": "#3b3433"}}
OLD_SHE = {"as": "grandma", "seed": 4, "hair": "bun", "wear": "cardigan", "palette": {"top": "#8f2f3a", "shirt": "#f3dfc8", "pants": "#4a3a48"}}


def company():
    """Ten times the same picture of Mary, and ten different actions."""
    s = Scene(64)
    s.mary()
    acts = [[{"type": "wave", "start": 10}], [{"type": "jump", "start": 14, "height": 70}], [{"type": "think", "start": 8, "duration": 40}],
            [{"type": "cheer", "start": 12}], [{"type": "bow", "start": 14}], [{"type": "laugh", "start": 6}],
            [{"type": "kick", "start": 20}], [{"type": "facepalm", "start": 16, "duration": 32}], [{"type": "salute", "start": 12, "duration": 34}],
            [{"type": "throw", "start": 16}]]
    for i, a in enumerate(acts):
        x, y = 160 + i % 5 * 222, 342 if i < 5 else 692
        s.ground(x, y, 160)
        s.actor(f"mary_{i}", keys=[k(0, x - 6, y, .4, pose="@stand")], rig="mary", actions=a)
    s.save("company")


def crowd():
    """Market day: one line for each person, and no two are alike."""
    from random import Random
    r = Random(11)
    s = Scene(168)
    s.picture("far", "site", "town_back", "back", [k(0, 640, 470, 1.15)])
    for i, (n, x, y, z) in enumerate((("house_1", 150, 500, 1), ("tree_3", 330, 505, .7), ("house_3", 905, 505, .8), ("house_2", 1090, 510, .85), ("tree_0", 790, 508, .75))):
        s.picture(f"b{i}", "site", n, "back", [k(0, x, y, z)])
    s.picture("ridge", "site", "ridge_1", "back", [k(0, 600, 560, 1.15)])
    colors = [RED, OCHRE, LEAF, "#4b5a5c", PLUM, "#a8563a", "#d8b98f", INK]
    kinds = ["woman", "man", "girl", "boy", "teen", "teacher", "scientist", "grandma", "grandpa", "robot", "swordsman", "woman", "man", "girl", "grandma", "man", "woman", "boy", "teen", "hero"]
    moods = ["proud", "happy", "tired", "sneaky", "sad", None, None]
    r.shuffle(kinds)
    heights = {"girl": .72, "boy": .7, "teen": .9, "grandma": .9, "grandpa": .92}
    for i, kind in enumerate(kinds):
        row = i * 4 // len(kinds)
        right, y = r.random() < .55, 545 + row * 52 + r.randrange(-8, 9)
        x = (90 + (i % 5) * 235 + r.randrange(-50, 50) + 60 * (row % 2)) % 1200
        mood = r.choice(moods)
        walks = i % 3 != 2
        cast = {"as": kind, "seed": i + 3, "palette": {"top": colors[i % 8], "pants": r.choice(["#2c2b30", "#4a3a48", "#5b4a3c", "#33474a"])}}
        first = k(0, x, y, mood={"type": mood, "amount": .8} if mood else None)
        todo = {"type": "move", "to": x + (900 if right else -900), "speed": round(r.uniform(.7, 1.05), 2)} if walks else {"type": r.choice(["wave", "laugh", "point", "talk", "cheer", "bow"]), "start": 10 + r.randrange(30)}
        if todo["type"] == "point":
            todo["at"] = {"x": 900, "y": 200}
        s.actor(f"p{i}", keys=[first], cast=cast, size=round((178 + row * 16) * heights.get(kind, 1)), view="side", facing="right" if right else "left", ahead=30, actions=[todo])
    for i, (a, x, y) in enumerate((("beagle", 300, 730), ("tabby", 820, 648))):
        s.actor(f"pet{i}", keys=[k(0, x, y)], cast={"as": a, "seed": 2}, size=84, ahead=30, actions=[{"type": "move", "to": x + 700, "style": "trot"}])
    s.data["look"] = {"style": "paper", "vignette": 0, "haze": 0, "grain": 0}
    s.save("crowd")


def flower():
    """A shadow play: only the flower has a colour."""
    s = Scene(144)
    s.thing("sun", path(oval(0, 0, 290), "#eeb95a"), "back", [k(0, 600, 372, .97, ease="inout"), k(143, scale=1.03)])
    s.thing("hill", path("M-660 8C-420 -30 -160 -8 60 -16C300 -26 460 -2 660 -20V160H-660Z", INK), "front", [k(0, 600, 640)])
    s.actor("he", keys=[k(0, 330, 640, tint=INK)], cast=OLD_HE, size=350, view="side", holds="flower", actions=[{"type": "move", "to": 505}, {"type": "reach", "id": "gift", "give": "she", "start": 50}])
    s.actor("she", keys=[k(0, 730, 640, tint=INK, gaze={"actor": "he"})], cast=OLD_SHE, size=325, view="side", facing="left")
    s.save("flower")


def ink():
    """A horse of wet ink. The stride is a clip of 24 ticks, so two of them are a loop."""
    s = Scene(48)
    s.rigs.append(gallop())
    for a in ("fore", "hoof", "rear", "heel", "chest", "plume"):
        s.asset("demo", a)
    s.actor("horse", keys=[k(0, 645, 362, .66)], rig="ink", play=[{"clip": "stride", "start": 0}])
    s.effect("drops", {"type": "emitter", "emitters": [{"rate": .8, "look": "disc", "source": "point", "life": [20, 40], "speed": [5, 15], "direction": 188, "spread": 70, "gravity": .22, "size": [15, 3], "colors": [RED, "#d9402f"]}]},
             {"x": 390, "y": 415}, prefill=True)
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
    """A fly lands on the critic. He has three pairs of eyes for it."""
    from players import director
    s = Scene(150)
    for a in ("eyes_right", "eyes_shut"):
        s.asset("site", a)
    s.asset("demo", "critic")
    s.rigs.append(director())
    s.ground(560, 690, 330)
    face = lambda t, eyes, mouth="rest", **more: k(t, slots={"eyes": {"attachment": eyes}, "mouth": {"attachment": mouth}}, **more)
    s.actor("critic", keys=[face(0, "right", x=560, y=305, scale=1.6, rotation=-1, ease="inout"), face(30, "shut"), face(34, "right"), k(56, rotation=1, ease="inout"), face(62, ""), face(76, "shut", rotation=1, ease="out"), face(82, "", "o", rotation=-4, ease="inout"),
                            face(92, "", "m"), k(96, rotation=0, ease="inout"), face(112, "right"), face(126, "shut"), face(131, ""), k(149, rotation=-1)], rig="director")
    s.data["paths"] = [{"id": "way", "d": "M1280 130C1100 60 900 330 1010 430C1110 510 1190 330 1050 250C940 190 700 120 566 268"}, {"id": "away", "d": "M566 268C700 120 1000 420 1290 160"}]
    s.rigs.append({"id": "fly", "bones": [{"id": "o"}, {"id": "l", "parent": "o"}, {"id": "r", "parent": "o"}],
                   "slots": [{"id": "wl", "bone": "l", "shape": path(oval(-5, -21, 12, 19), "#8fa3a3aa")}, {"id": "wr", "bone": "r", "shape": path(oval(8, -21, 12, 19), "#8fa3a3aa")}, {"id": "b", "bone": "o", "shape": path(oval(0, 0, 19, 14) + oval(18, -4, 10), INK)}],
                   "clips": [{"id": "buzz", "duration": 4, "keys": [{"t": 0, "bones": {"l": {"angle": -30}, "r": {"angle": 30}}}, {"t": 2, "bones": {"l": {"angle": 15}, "r": {"angle": -10}}}, {"t": 4, "bones": {"l": {"angle": -30}, "r": {"angle": 30}}}]}]})
    s.actor("fly", "front", [k(0, path={"id": "way", "at": 0, "orient": False}, ease="inout"), k(58, path={"id": "way", "at": 1}), k(84, path={"id": "away", "at": 0}, ease="inout"), k(122, path={"id": "away", "at": 1})], rig="fly", play=[{"clip": "buzz", "start": 0}])
    s.save("fly")


def arc():
    """A jump to look at in one picture."""
    s = Scene(60)
    s.mary()
    s.thing("floor", path("M60 0C420 -6 820 6 1140 0", stroke=INK, width=4), "back", [k(0, 0, 706)])
    s.actor("mary", keys=[k(0, 170, 702, .62, pose="@ready")], rig="mary", actions=[{"type": "jump", "start": 6, "to_x": 960, "height": 230}])
    s.save("arc")


SCENES = [arc, company, crowd, flower, ink, dog, cat, fly]
