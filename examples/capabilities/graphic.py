"""Fights, type, charts, shapes, liquid, solids and effects."""
from stage import *

CALM = {"style": "paper", "vignette": 0, "haze": 0, "grain": 0}


def duel():
    """Two figures of ink before a red sun."""
    s = Scene(200, width=1280, height=720)
    s.thing("sun", path(oval(0, 0, 250), RED), "back", [k(0, 640, 340)])
    s.thing("hill", path("M-900 0C-620 -46 -380 -20 -90 -34C240 -52 480 -6 900 -30V260H-900Z", INK), "back", [k(0, 640, 612)])
    s.actor("kai", keys=[k(0, 330, 600)], cast={"as": "fighter", "seed": 3, "hair": "topknot", "wear": "gi", "palette": {"top": BONE, "pants": INK, "hair": INK, "headband": RED}}, size=350)
    s.actor("ren", keys=[k(0, 960, 600)], cast={"as": "swordsman", "seed": 2, "hair": "long", "palette": {"top": INK, "pants": INK, "hair": "#5b1f26", "scarf": RED}}, holds="sword", facing="left", size=360)
    s.data["look"] = {"style": "ink", "vignette": 0, "haze": 0, "grain": 0, "shadow": 0}
    s.data["fight"] = {"between": ["kai", "ren"], "start": 16, "blows": [{"by": "ren", "blow": "slash", "then": "dodge"}, {"by": "kai", "blow": "kick", "then": "stagger"}, {"by": "ren", "blow": "slash", "then": "shatter"}, {"by": "kai", "blow": "punch", "then": "down", "strength": 1.3}]}
    s.save("duel")


def vase():
    """The ball was not meant to go there."""
    s = Scene(112)
    s.picture("ridge", "site", "ridge_0", "back", [k(0, 600, 740, 1.2)])
    s.thing("table", path("M-120 0H120V16H-120ZM-96 16H-80V150H-96ZM80 16H96V150H80Z", "#6b4a33"), keys=[k(0, 960, 550)])
    pot = "M-26 -150H26C28 -128 18 -118 20 -104C58 -86 72 -52 58 -22C50 -6 36 0 28 0H-28C-36 0 -50 -6 -58 -22C-72 -52 -58 -86 -20 -104C-18 -118 -28 -128 -26 -150Z"
    s.thing("vase", {"type": "shape", "parts": [{"d": pot, "fill": solid(RED)}, {"d": "M-61 -62C-30 -50 30 -50 61 -62L64 -44C30 -32 -30 -32 -64 -44Z", "fill": solid(BONE)}]}, keys=[k(0, 960, 550), k("hit", visible=False)])
    s.shadow("vase")
    s.actor("kid", keys=[k(0, 260, 700), k(4, face={"joy": .6}), k("hit+6", face={"joy": 0, "surprise": 1}, gaze={"x": 960, "y": 500}), k("hit+44", face={"surprise": 0, "fear": .8}, gaze={"camera": True})],
            cast={"as": "boy", "seed": 2, "hair": "short", "wear": "hoodie", "palette": {"top": OCHRE, "pants": "#3e3440"}}, size=310, actions=[{"type": "kick", "id": "shot", "low": True, "start": 14}])
    s.actor("ball", cast=None, prop={"as": "ball"}, size=74, flights=[{"start": "shot.contact", "by": "kid", "to": {"x": 960, "y": 470}, "height": 130, "duration": 18, "spin": 2}, {"start": "hit", "to": {"x": 1120, "y": 660}, "height": 30, "duration": 22, "spin": 1, "bounces": 2}])
    del s.actors[-1]["cast"], s.actors[-1]["keys"]
    s.data["beats"] = {"hit": "shot.contact+18"}
    s.effect("bits", {"type": "emitter", "emitters": [{"burst": 34, "look": "shard", "life": [30, 60], "speed": [4, 17], "direction": -60, "spread": 200, "gravity": .8, "size": [26, 18], "spin": [-14, 14], "floor": 700, "bounce": .3, "friction": .5, "colors": [RED, "#a51e15", BONE]}]}, {"x": 960, "y": 480}, start="hit", duration=70)
    s.data["camera"] = {"motion": [{"type": "impact", "start": "hit", "strength": .7}]}
    s.data["look"] = CALM
    s.save("vase")


def letters():
    """Every letter has a mind of its own."""
    s = Scene(108)
    ways = [("EVERY", {"y": 190}, "expo", "forward", 330, INK, True), ("LETTER", {"rotation": -140, "y": -260, "x": -60}, "bounce", "random", 560, RED, False)]
    for i, (word, start, ease, order, y, color, mask) in enumerate(ways):
        s.text(word.lower(), word, 270, keys=[k(0, 600, y - 20)], color=color,
               animate={"by": "char", "mask": mask, "start": 4 + 14 * i, "end": 88, "in": {"from": start, "ease": ease, "order": order, "each": 2, "duration": 18}, "out": {"to": {"y": 330 if i else -330, "rotation": 30 * i}, "ease": "expo_in", "each": .8, "duration": 14}})
    s.text("mind", "has a mind of its own", 82, keys=[k(0, 600, 665)], font="serif",
           animate={"by": "word", "start": 44, "end": 90, "in": {"from": {"y": 40, "blur": 6}, "ease": "expo", "each": 4, "duration": 14}})
    s.save("letters")


def harvest():
    """Bars that grow, and somebody whom it lifts."""
    s = Scene(150)
    values, labels = [12, 19, 16, 31, 44, 68], ["Apr", "May", "Jun", "Jul", "Aug", "Sep"]
    x0, floor, step = 190, 640, 164
    s.text("title", "Tomatoes per plant", 64, keys=[k(0, 118, 118)], font="serif", align="left")
    s.thing("line", path("M100 0H1100", stroke=INK, width=5), "front", [k(0, 0, floor + 4, slots={"s": {"trim": {"to": 0}}}, ease="out"), k(16, slots={"s": {"trim": {"to": 1}}})])
    for i, (v, l) in enumerate(zip(values, labels)):
        t, h, last = 14 + i * 9, v * 5.6, i == 5
        s.rigs.append({"id": f"bar_{i}", "bones": [{"id": "o", "angle": -90}], "slots": [{"id": "s", "bone": "o", "shape": path(f"M0 0H{h:g}", stroke=RED if last else CLAY, width=112, cap="butt")}]})
        s.actor(f"bar_{i}", keys=[k(0, x0 + step * i, floor, slots={"s": {"trim": {"to": 0}}}), k(t, slots={"s": {"trim": {"to": 0}}}, ease="spring" if last else "expo"), k(t + 26, slots={"s": {"trim": {"to": 1}}})], rig=f"bar_{i}")
        s.text(f"label_{i}", l, 38, keys=[k(0, x0 + step * i, floor + 58)], font="sans")
        s.text(f"value_{i}", str(v), 46, keys=[k(0, x0 + step * i, floor - h + 56, opacity=0), k(t + 22, opacity=0), k(t + 28, opacity=1)], color=BONE if last else INK, font="sans")
    s.asset("site", "eyes_shut")
    s.asset("site", "eyes_right")
    s.asset("site", "tomato")
    s.rigs.append({"id": "critic", "bones": [{"id": "o"}], "slots": [{"id": "body", "bone": "o", "shape": {"type": "sprite", "asset": "tomato", "pivot_x": .5, "pivot_y": 1, "scale_x": .54, "scale_y": .54}}, {"id": "eyes", "bone": "o"}],
                   "skins": [{"id": "default", "parts": [{"slot": "eyes", "name": e, "shape": {"type": "sprite", "asset": f"eyes_{e}", "pivot_x": .5, "pivot_y": 1, "scale_x": .54, "scale_y": .54}} for e in ("shut", "right")]}]})
    x, t = x0 + step * 5, 59
    lift = [k(0, x, floor + 4), k(t, y=floor + 4, ease="spring"), k(t + 26, y=floor - values[5] * 5.6 + 4)]
    blink = [k(q, slots={"eyes": {"attachment": a}}) for q, a in ((30, "shut"), (33, ""), (92, "right"), (112, "shut"), (116, ""))]
    s.actor("critic", keys=sorted(lift + blink, key=lambda q: q["t"]), rig="critic")
    s.save("harvest")


def shapes():
    """One line becomes another."""
    s = Scene(144)
    forms = {"drop": "M0 -210C60 -110 150 -20 150 70C150 152 84 210 0 210C-84 210 -150 152 -150 70C-150 -20 -60 -110 0 -210Z",
             "heart": "M0 -110C60 -230 230 -200 230 -50C230 70 90 140 0 220C-90 140 -230 70 -230 -50C-230 -200 -60 -230 0 -110Z",
             "bird": "M-20 -60C60 -190 190 -230 300 -190C220 -150 190 -80 150 -20C120 60 40 110 -60 110C-140 150 -230 150 -300 120C-230 90 -190 60 -170 10C-220 -10 -270 -60 -290 -130C-190 -110 -90 -110 -20 -60Z",
             "star": "M0 -240L62 -82L230 -72L100 34L142 198L0 108L-142 198L-100 34L-230 -72L-62 -82Z"}
    s.rigs.append({"id": "form", "bones": [{"id": "o"}], "slots": [{"id": "s", "bone": "o", "attachment": "drop"}], "skins": [{"id": "default", "parts": [{"slot": "s", "name": n, "shape": path(d, RED)} for n, d in forms.items()]}]})
    keys, order = [k(0, 600, 390, rotation=0)], ["heart", "bird", "star", "drop"]
    for i, n in enumerate(order):
        t = 14 + 36 * i
        keys += [k(t, slots={"s": {"morph": {"to": n}}}, ease="inout"), k(min(t + 20, 143), slots={"s": {"morph": {"at": 1}}})]
    s.actor("form", keys=keys, rig="form")
    s.shadow("form", 14, 14, 12)
    s.save("shapes")


def bloom():
    """One pencil, many times."""
    s = Scene(120)
    s.asset("site", "pencil")
    s.rigs.append({"id": "pencil", "bones": [{"id": "o"}, {"id": "p", "parent": "o"}], "slots": [{"id": "s", "bone": "p", "shape": {"type": "sprite", "asset": "pencil", "pivot_x": .09, "pivot_y": .985, "rotation": -18, "scale_x": .72, "scale_y": .72}}]})
    s.actor("ring", keys=[k(0, 600, 375, rotation=0, scale=.02, ease="back"), k(26, scale=1), k(60, rotation=30, ease="inout"), k(92, scale=1, ease="back_in"), k(118, scale=.02, rotation=90)], rig="pencil", repeat={"count": 18, "rotation": 20, "radius": 40, "delay": .8})
    s.shadow("ring", 6, 6, 7, .3)
    s.save("bloom")


def filled():
    """A word that fills up."""
    s = Scene(120, layers=("back", "main", {"id": "water", "matte": {"by": "word"}}, "word", "front", "type"))
    s.text("word", "THIRSTY", 330, "word", [k(0, 600, 520)])
    s.text("line", "THIRSTY", 330, "front", [k(0, 600, 520)], color="#00000000", stroke=solid(INK), stroke_width=5)
    s.effect("level", {"type": "liquid", "fill": solid(RED), "smoothing": .5, "surface": {"y": 170, "to": -170, "duration": 88, "left": -640, "right": 640, "depth": 700, "waves": [{"height": 13, "length": 420, "speed": 6}, {"height": 7, "length": 190, "speed": -4}]}}, {"x": 600, "y": 400}, "water")
    s.picture("bottle", "site", "bottle", "front", [k(0, 1010, 175, .8, rotation=20, ease="inout"), k(18, rotation=-24), k(82, rotation=-24, ease="inout"), k(104, rotation=20)], pivot=(.5, .5))
    s.save("filled")


def solids():
    """A still life of paper, turning in the light."""
    s = Scene(96, light={"yaw": -38, "pitch": 42, "ambient": .55, "color": "#fff3e0"})
    s.font()
    forms = [("vase", {"type": "lathe", "profile": [[0, 150], [62, 150], [96, 90], [92, 20], [44, -60], [34, -110], [54, -150], [46, -150], [26, -110]], "sides": 36}, RED, 250, 470, .25),
             ("box", {"type": "box", "width": 190, "height": 190, "depth": 190}, "#efd3b4", 560, 520, 0),
             ("can", {"type": "prism", "text": "bm", "asset": "poster", "size": 250, "depth": 90}, OCHRE, 900, 512, .15),
             ("ball", {"type": "sphere", "radius": 78, "sides": 32}, LEAF, 560, 352, .15)]
    for id, form, color, x, y, shine in forms:
        s.rigs.append({"id": id, "perspective": {"strength": .6, "distance": 1500}, "bones": [{"id": "o"}, {"id": "b", "parent": "o"}], "slots": [{"id": "s", "bone": "b", "shape": {"type": "solid", "form": form, "fill": solid(color), "shine": shine}}]})
    for i, (id, x) in enumerate((("vase", 250), ("box", 560), ("can", 900))):
        s.ground(x + 20, 622, 300)
    for id, form, color, x, y, shine in forms:
        keys = [k(0, x, y, bones={"o": {"pitch": 14}, "b": {"yaw": 0}}, turn="exact"), k(96, bones={"b": {"yaw": 90 if id == "box" else 360}})]
        s.actor(id, "front" if id == "ball" else "main", keys, rig=id)
    s.save("solids")


def wind():
    """Wind takes everything that hangs."""
    s = Scene(120, wind={"x": -.9, "gust": .8})
    s.mary()
    s.picture("ridge", "site", "ridge_1", "back", [k(0, 600, 735, 1.2)])
    s.picture("tree", "site", "tree_1", "back", [k(0, 960, 668, 1.9)], pivot=(.5, 1))
    for i in range(5):
        s.actors[-1]["keys"].append(k(12 + 24 * i, rotation=(-3, 0)[i % 2], ease="inout"))
    s.actor("mary", keys=[k(0, 480, 708, .84, pose="@stand", gaze={}), k(30, pose="@stand", ease="inout"), k(56, pose="@hero")], rig="mary")
    del s.actors[-1]["keys"][0]["gaze"]
    s.effect("leaves", {"type": "emitter", "emitters": [{"rate": .7, "look": "petal", "life": [60, 100], "speed": [9, 15], "direction": 176, "spread": 26, "turbulence": 2.4, "gravity": .03, "size": [22, 18], "colors": [LEAF, "#97a765", "#5d6b3a", RED]}]}, {"x": 1010, "y": 330}, prefill=True)
    s.save("wind")


def storm():
    """The tower was the highest thing around."""
    night, pale = "#13252c", "#24404a"
    s = Scene(96, background=night)
    for i, (n, x, y, z) in enumerate((("ridge_0", 640, 735, 1.4), ("house_1", 250, 690, 1.25), ("house_3", 700, 700, 1.5), ("house_0", 960, 705, 1.35), ("ridge_1", 600, 790, 1.4))):
        s.picture(f"{n}", "site", n, "main", [k(0, x, y, z, tint="#17303aB8")])
    for t in (16, 22, 50):
        for a in s.actors:
            a["keys"] += [k(t, tint="#17303aB8", ease="hold"), k(t + 1, tint="#cfe4e020"), k(t + 3, tint="#17303aB8")]
    for a in s.actors:
        a["keys"].sort(key=lambda q: q["t"])
    for i, (x, y) in enumerate(((700, 330), (700, 422), (204, 640), (1062, 652))):
        s.thing(f"lamp_{i}", path("M-10 -16H10V16H-10Z", "#f3b44d"), "main", [k(0, x, y), k(16, opacity=0, ease="hold"), k(26 + 9 * i, opacity=1)])
    s.thing("rain", path("M0 0L-10 46", stroke="#9fb9b855", width=2.5), "front", [k(0, 0, -120), k(96, -480, 2088)], repeat={"count": 34, "x": 58, "rows": {"count": 18, "x": 31, "y": 138}, "center": True})
    s.data["audio"] = {"sounds": [{"type": "rain", "start": 0, "length": 96, "volume": .5}, {"type": "wind", "start": 0, "length": 96, "volume": .3}, {"type": "boom", "start": 16, "volume": .9}, {"type": "fire", "start": 24, "length": 72, "volume": .5}]}
    s.effect("bolt", {"type": "beam", "style": "lightning", "aim": {"x": 700, "y": 172}, "charge": 0, "travel": 2, "width": 60, "color": "#ffe9b8", "arcs": 3, "sparks": 2}, {"x": 860, "y": -40}, "front", 14, 16)
    s.effect("flash", {"type": "explosion", "style": "electric", "size": .7}, {"x": 700, "y": 172}, "front", 17, 24)
    s.effect("fire", {"type": "aura", "style": "fire", "embers": True, "height": 1.6, "width": 2.2}, {"x": 700, "y": 190}, "front", 20, 76, fade_in=8)
    s.data["camera"] = {"motion": [{"type": "impact", "start": 16, "strength": .8}]}
    s.save("storm")


def logo():
    """The logo of examples/logo.json on this page's paper."""
    data = json.loads((EXAMPLES / "logo.json").read_text())
    data["canvas"]["background"] = solid(PAPER)
    (HERE / "logo.json").write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n")


SCENES = [logo, duel, vase, letters, harvest, shapes, bloom, filled, solids, wind, storm]
