"""Looks, places, the camera, sound, and files."""
from acting import OLD_HE, OLD_SHE
from stage import *

CALM = {"style": "paper", "vignette": 0, "haze": 0, "grain": 0}
KID = {"as": "boy", "seed": 2, "hair": "short", "wear": "hoodie", "palette": {"top": OCHRE, "pants": "#3e3440"}}
GIRL = {"as": "girl", "seed": 6, "hair": "plait", "wear": "coat", "extra": ["scarf"], "palette": {"top": RED, "scarf": OCHRE, "pants": INK, "hair": PLUM}}


def looks():
    """One robot and a lamp that goes round it. Only the word after "look" changes, and where the lamp is."""
    s = Scene(160, look="paper", light={"yaw": -80, "pitch": 25, "ambient": .4}, place={"name": "studio", "color": PAPER})
    keys = [k(0, 600, 1400, face={"joy": .25}, gaze={"x": -200, "y": 500})]
    for i in range(4):
        keys += [k(40 * i + 1, gaze={"x": -200, "y": 500}), k(40 * i + 14, gaze={"camera": True}), k(40 * i + 27, gaze={"x": 1400, "y": 500})]
    s.actor("robot", "main", keys, cast={"as": "robot", "seed": 3, "palette": {"top": RED}}, size=1250, view="front")
    s.save("looks")


PLACES = {"street": "sky clouds city_0 city_1 houses ground", "room": "wall ground", "forest": "sky clouds wood_0 wood_1 wood_2 beams ground front", "stage": "drop ground beams front",
          "temple": "sky clouds far mid trees gate ground front", "sky": "sky clouds bank_0 bank_1 front", "meadow": "sky clouds far mid trees ground front"}


def places():
    """The same girl in seven places. They are printed in one brown, she keeps her colours."""
    for name, layers in PLACES.items():
        s = Scene(90, layers=None, place={"name": name, "time": "sunset" if name == "temple" else "day", "seed": 4}, look="paper")
        s.data["canvas"]["background"] = {"type": "linear", "x1": 0, "y1": 0, "x2": 0, "y2": 640, "stops": [{"at": 0, "color": "#e2bf98"}, {"at": 1, "color": "#fbecd8"}]}
        s.actor("girl", None, [k(0, 320, face={"joy": .4})], cast=GIRL, size=470, holds="balloon", view="side", ahead=20, actions=[{"type": "move", "to": 1500, "speed": .62}])
        for layer in layers.split():
            s.effect(f"brown_{layer}", {"type": "filter", "filter": {"type": "tint", "color": "#cfa57c", "mix": .85, "blend": "color"}}, {"x": 0, "y": 0}, f"place_{layer}")
        s.save(f"places_{name}")


def hours():
    """They sit. Only the hour changes."""
    s = Scene(144, layers=None, background=None, place={"name": "meadow", "time": "dawn", "seed": 3}, look="paper")
    s.actor("chair", None, [k(0, 452)], prop="chair", size=112)
    s.actor("he", None, [k(0, 482, gaze={"x": 1300, "y": 200})], cast=OLD_HE, size=212, view="side", ahead=60, actions=[{"type": "sit", "start": 0}])
    s.actor("dog", None, [k(0, 625)], cast={"as": "beagle", "seed": 2}, size=112, ahead=60, actions=[{"type": "sit", "start": 0}])
    s.data["camera"] = {"keys": [k(0, 600, 400, zoom=1.12, ease="inout"), k(143, 590, 420, zoom=1.24)]}
    s.save("hours")


def plane():
    """A camera that flies along with a paper plane."""
    s = Scene(168, layers=({"id": "far", "parallax": {"x": .22, "y": .5}}, {"id": "mid", "parallax": {"x": .55, "y": .8}, "shutter": .3}, "main", {"id": "near", "parallax": {"x": 1.5, "y": 1.2}, "shutter": .5}))
    for i in range(2):
        s.picture(f"hill_{i}", "site", "town_back", "far", [k(0, 520 + i * 1150, 560, 1.35)])
    for i in range(4):
        s.picture(f"mid_ridge_{i}", "site", f"ridge_{i % 2}", "mid", [k(0, 300 + i * 1150, 660, 1.1)])
    for i, (n, x, z) in enumerate((("house_1", 260, 1), ("tree_3", 560, .8), ("house_3", 900, .95), ("house_0", 1250, 1.1), ("tree_1", 1600, .95), ("house_2", 1980, 1), ("tree_5", 2300, 1.1), ("house_1", 2620, 1))):
        s.picture(f"mid_{i}", "site", n, "mid", [k(0, x, 610, z)])
    for i in range(5):
        s.picture(f"ridge_{i}", "site", f"ridge_{(i + 1) % 2}", "main", [k(0, 300 + i * 1200, 770, 1.3)])
    for i, (n, x, z) in enumerate((("tree_0", 330, 1.2), ("house_2", 1150, 1.35), ("house_3", 2150, 1.7), ("tree_2", 2550, 1.6), ("house_0", 3300, 1.6), ("tree_4", 3850, 1.3))):
        s.picture(f"main_{i}", "site", n, "main", [k(0, x, 730, z)])
    for i, x in enumerate((1500, 3300, 5200)):
        s.picture(f"near_{i}", "site", ("tree_6", "tree_1", "tree_4")[i], "near", [k(0, x, 900, (2.6, 2.3, 2.8)[i])])
    s.data["paths"] = [{"id": "flight", "d": "M150 420C650 180 900 260 1200 330C1600 420 1700 120 2000 90C2350 60 2420 420 2750 440C3050 460 3200 250 3550 230C3700 222 3800 240 3900 262"}]
    s.rigs.append({"id": "plane", "bones": [{"id": "o"}], "slots": [{"id": "s", "bone": "o", "shape": {"type": "shape", "parts": [
        {"d": "M150 4L-120 -74L-62 -2Z", "fill": solid("#fffaf0")}, {"d": "M150 4L-62 -2L-52 62L-22 12Z", "fill": solid("#e3c9ab")}, {"d": "M150 4L-22 12L-94 50L-62 -2Z", "fill": solid(RED)}]}}]})
    s.actor("plane", keys=[k(0, path={"id": "flight", "at": 0, "orient": True}, scale=1.25, ease="inout"), k(167, path={"id": "flight", "at": 1})], rig="plane")
    s.shadow("plane", 12, 16, 26, .22)
    s.data["camera"] = {"follow": [{"targets": [{"actor": "plane"}], "duration": 168, "lag": 7, "look_ahead": 8, "follow_y": .55, "offset_x": -60, "fade_in": 0}]}
    s.save("plane")


def meeting():
    """She meets her own sketch. Five shots, and nobody says a word."""
    s = Scene(190)
    s.mary()
    s.picture("far", "site", "town_back", "back", [k(0, 640, 650, 1.35)])
    s.picture("ridge", "site", "ridge_0", "back", [k(0, 600, 735, 1.2)])
    s.ground(400, 702, 280)
    s.ground(800, 702, 280)
    s.actor("mary", keys=[k(0, 390, 700, .72, pose="@stand"), k(118, pose="@stand", ease="inout"), k(130, pose="@hands_on_hips")], rig="mary", actions=[{"type": "wave", "start": 14}, {"type": "laugh", "start": 150, "duration": 36}])
    s.actor("sketch", keys=[k(0, 810, 700, .72, flip_x=True, pose="@stand")], rig="mary", skins=["sketch"], actions=[{"type": "think", "start": 40, "duration": 30}, {"type": "wave", "start": 84}, {"type": "bow", "start": 146, "duration": 36}])
    head = lambda who, y=0: {"actor": who, "bone": "head", "y": y, "lag": 3}
    s.data["camera"] = {"shots": [{"start": 0, "to": {"zoom": 1.05}}, {"start": 38, "zoom": 3.1, "track": head("sketch", 10)}, {"start": 74, "zoom": 1.9, "track": head("sketch", 90)}, {"start": 112, "zoom": 3.1, "track": head("mary", 10)}, {"start": 146, "zoom": 1.3, "x": 600, "y": 440, "to": {"zoom": 1.2}}]}
    s.save("meeting")


def watching(s, start, floor, x, whom="ball"):
    """A dog whose eyes follow a ball. `whom` is what the file calls the ball."""
    s.actor("dog", keys=[k(0, x, floor), k(start, gaze={"actor": whom}), k(start + 70, face={"joy": .8})], cast={"as": "corgi", "seed": 3}, size=205, actions=[{"type": "sit", "start": 0}])
    s.actor("ball", prop={"as": "ball", "color": RED}, size=74, keys=[k(0, x + 640, floor - 215)], flights=[{"start": start, "to": {"x": x + 300, "y": floor - 37}, "height": 40, "duration": 26, "spin": 1, "bounces": 3}])


def ball():
    s = Scene(130)
    watching(s, 26, 700, 420)
    s.data["look"] = CALM
    s.save("ball")


def repair():
    """What `bm check` really says about ball.json with one wrong letter, the repair, and the film."""
    import os
    import subprocess
    import tempfile
    ball()
    tool = os.environ.get("BM", str(HERE.parents[1] / "out/bm"))
    says = lambda name: [x for x in subprocess.run([tool, "check", name], cwd=HERE, capture_output=True, text=True).stdout.splitlines() if x.strip()]
    right = HERE / "ball.json"
    text = right.read_text()
    assert text.count('"gaze": {"actor": "ball"}') == 1
    with tempfile.NamedTemporaryFile("w", dir=HERE, prefix=".try_", suffix=".json") as file:
        file.write(text.replace('"gaze": {"actor": "ball"}', '"gaze": {"actor": "bal"}'))
        file.flush()
        wrong = Path(file.name)
        found = [x.replace(wrong.name, right.name) for x in says(wrong.name)][:2]
        found[:1] = [part.strip() for part in found[0].replace("actor: ", "actor:\n").split("\n")]
    s = Scene(300)
    s.thing("card", path("M62 40L300 34L640 41L1000 35L1142 42L1138 160L1144 310L1139 436L820 430L500 437L200 431L58 438L63 270L57 130Z", INK), "back")
    s.shadow("card", 12, 8, 10, layer="back")
    def line(id, text, y, start, end=300, color=BONE, **more):
        s.text(id, text, 34, keys=[k(0, 104, y, visible=False), k(start, visible=True)] + ([k(end, visible=False)] if end < 300 else []), color=color, font="sans", align="left", **more)
    line("ask", "bm check ball.json", 98, 6, type_on={"start": 6, "each": 1.3})
    for i, x in enumerate(found):
        line(f"found_{i}", x.strip(), 148 + 44 * i, 40 + 4 * i, color="#e8c9a4" if "hint" in x else "#ff9d8c")
    before, after = '"gaze": {"actor": "bal"}', '"gaze": {"actor": "ball"}'
    line("before", before, 298, 96, 142)
    line("after", after, 298, 142, spans=[{"match": "ball", "fill": solid("#ff9d8c")}])
    line("again", "bm check ball.json", 354, 160, type_on={"start": 160, "each": 1})
    line("fine", says(right.name)[0], 400, 186, color="#b9cc8c")
    watching(s, 200, 706, 420)
    s.data["look"] = CALM
    for a in s.actors:
        if a["id"] in ("dog", "ball"):
            a["keys"][0]["opacity"] = 0
            a["keys"] = sorted(a["keys"] + [k(190, opacity=0), k(200, opacity=1, **({"gaze": a["keys"][1]["gaze"]} if a["id"] == "dog" else {}))], key=lambda q: q["t"])
    dog = next(a for a in s.actors if a["id"] == "dog")
    dog["keys"] = [q for n, q in enumerate(dog["keys"]) if not (q["t"] == 200 and "opacity" not in q)]
    s.save("repair")


def tune():
    """A tune written note by note, and a dot for each of them."""
    names = "C D E F G A B".split()
    tune = [("G4", 0), ("E4", 8), ("G4", 16), ("C5", 24), ("B4", 36), ("G4", 42), ("A4", 48), ("F4", 56), ("A4", 64), ("D5", 72), ("C5", 84), ("A4", 90), ("G4", 96), ("E4", 104), ("F4", 112), ("D4", 120), ("C4", 132)]
    bass = [("C2", 0), ("G2", 24), ("C2", 48), ("F2", 60), ("F2", 72), ("D2", 84), ("G2", 96), ("G2", 114), ("C2", 132)]
    s = Scene(168)
    for i in range(5):
        s.thing(f"staff_{i}", path("M80 0C360 -5 820 6 1120 0", stroke=INK, width=3.5), "back", [k(0, 0, 230 + 46 * i, slots={"s": {"trim": {"to": 0}}}, ease="out"), k(12 + i, slots={"s": {"trim": {"to": 1}}})])
    for i, (name, t) in enumerate(tune):
        t += 12
        height = names.index(name[0]) + 7 * (int(name[1]) - 4) - 2
        x, y = 320 + i * 47, 414 - 23 * height
        s.thing(f"note_{i}", path(oval(0, 0, 25, 19), RED), keys=[k(0, x, y, .55, rotation=-18, tint=INK, ease="hold"), k(t, y=y, scale=.55, tint=RED + "00", ease="out"), k(t + 4, y=y - 34, scale=1.35, ease="in"), k(t + 10, y=y, scale=1)])
    s.asset("site", "pencil")
    for a in ("tomato", "eyes_shut", "eyes_right"):
        s.asset("site", a)
    s.rigs.append({"id": "critic", "bones": [{"id": "o"}], "slots": [{"id": "body", "bone": "o", "shape": {"type": "sprite", "asset": "tomato", "pivot_x": .5, "pivot_y": 1}}, {"id": "eyes", "bone": "o", "attachment": "shut"}],
                   "skins": [{"id": "default", "parts": [{"slot": "eyes", "name": e, "shape": {"type": "sprite", "asset": f"eyes_{e}", "pivot_x": .5, "pivot_y": 1}} for e in ("shut", "right")]}]})
    beats = [t + 12 for _, t in bass]
    s.ground(170, 716, 250)
    s.actor("critic", keys=[k(0, 170, 712, .9, ease="inout")] + [k(t, rotation=(-3, 3)[i % 2], ease="inout") for i, t in enumerate(beats)] + [k(154, slots={"eyes": {"attachment": "right"}}), k(160, rotation=0)], rig="critic")
    s.data["audio"] = {"music": {"notes": [{"t": t + 12, "note": n, "length": 14, "instrument": "pluck", "velocity": .8} for n, t in tune] + [{"t": t + 12, "note": n, "length": 20, "instrument": "bass", "velocity": .55} for n, t in bass], "volume": .8}}
    s.save("tune")


def cut_out():
    """A picture on a flat colour, and the same picture after `bm key`."""
    s = Scene(96, layers=("back", {"id": "before", "matte": {"by": "window"}}, "window", "main", "front", "type"))
    s.asset("here", "chair_green")
    s.asset("here", "chair_clear")
    s.ground(610, 668, 420)
    s.thing("after", {"type": "sprite", "asset": "chair_clear", "pivot_x": .5, "pivot_y": .5}, "main", [k(0, 600, 375)], matte=None)
    del s.actors[-1]["matte"]
    s.thing("plate", {"type": "sprite", "asset": "chair_green", "pivot_x": .5, "pivot_y": .5}, "before", [k(0, 600, 375)])
    s.thing("window", path("M0 -400H1300V400H0Z", INK), "window", [k(0, 280, 375), k(14, x=280, ease="inout"), k(64, x=930)])
    s.thing("edge", path("M0 -340V340", stroke=RED, width=7), "front", [k(0, 280, 375), k(14, x=280, ease="inout"), k(64, x=930, ease="hold"), k(66, opacity=0)])
    s.save("cut_out")


def overlay():
    """A cat with nothing behind it: the film is transparent."""
    s = Scene(96, width=640, height=400, background=None)
    s.actor("cat", keys=[k(0, 320, 385, gaze={"camera": True}), k(40, gaze={"x": 600, "y": 100}, ease="inout"), k(70, gaze={"camera": True})], cast={"as": "ginger", "seed": 5}, size=330, ahead=60, actions=[{"type": "sit", "start": 0}])
    s.save("overlay")


def stick():
    """The oldest trick: a figure of ten lines."""
    s = Scene(108)
    s.thing("floor", path("M70 0C420 -7 820 6 1130 0", stroke=INK, width=5), "back", [k(0, 0, 642)])
    limbs = [("spine", None, 118, -90), ("head", "spine", 74, 0), ("arm_b", "spine", 62, 200), ("fore_b", "arm_b", 58, -20), ("thigh_b", None, 82, 98), ("shin_b", "thigh_b", 80, 6), ("thigh_f", None, 82, 82), ("shin_f", "thigh_f", 80, 6), ("arm_f", "spine", 62, 160), ("fore_f", "arm_f", 58, -20)]
    s.rigs.append({"id": "stick", "bones": [{"id": "hip"}] + [{"id": n, "parent": p or "hip", "length": l, "angle": a} for n, p, l, a in limbs],
                   "slots": [{"id": n, "bone": n, "shape": {"type": "disc", "mode": "fill", "width": 6, "color": RED if n == "head" else INK} if n == "head" else {"type": "capsule", "width": 15, "color": INK, "cap": "round"}} for n, *_ in limbs]})
    run = [k(0, 90, 483)]
    s.actor("stick", keys=run, rig="stick")
    a = s.actors[-1]["keys"]
    leg = lambda f, fs, b, bs, af=0, ab=0, lean=6: {"thigh_f": {"angle": 90 + f}, "shin_f": {"angle": fs}, "thigh_b": {"angle": 90 + b}, "shin_b": {"angle": bs}, "arm_f": {"angle": 180 - af}, "arm_b": {"angle": 180 - ab}, "spine": {"angle": lean - 90}, "fore_f": {"angle": -50}, "fore_b": {"angle": -50}}
    for i in range(5):
        fwd, back = leg(-48, 20, 32, 62, 45, -45, 14), leg(26, 62, -54, 20, -45, 45, 14)
        a.append(k(i * 6 + 1, 90 + i * 78, bones=fwd if i % 2 else back, ease="inout"))
    end = lambda up: {**leg(-13, 0, 13, 0, up, -up, 0), "fore_f": {"angle": -14}, "fore_b": {"angle": 14}}
    a += [k(32, 480, 528, rotation=0, bones=leg(-62, 108, -46, 104, -60, -50, 30), ease="out"), k(45, 640, 285, rotation=175, bones=leg(-100, 122, -92, 118, 30, 30, 34), turn="exact", ease="in"),
          k(58, 790, 520, rotation=360, bones=leg(-64, 104, -46, 98, 70, 80, 32), turn="exact", ease="out"), k(68, 800, 486, bones=end(128), ease="inout"), k(84, bones=end(118), ease="inout"), k(107, bones=end(128))]
    s.save("stick")


def turn():
    """Five flat drawings go in, and a figure that turns round comes out. Rig and pictures are those of examples/turn.json."""
    pack = json.loads((EXAMPLES / "turn.json").read_text())
    s = Scene(150)
    s.data["assets"] = [{**a, "path": "../" + a["path"]} for a in pack["assets"]]
    s.rigs += pack["rigs"]
    views = [v["at"] for v in pack["rigs"][0]["turnaround"]["views"]]
    s.ground(850, 706, 420)
    first, step = 10, 62 / 180  # to her back and round again, and a drawing wakes up whenever the figure passes its side
    for i, at in enumerate(views):
        x, y = (120, 305, 490, 212, 398)[i], 352 if i < 3 else 672
        s.ground(x, y + 2, 150)
        keys = [k(0, x, y, .36, turn=at, opacity=1 if i == 0 else .4)]
        for way in sorted({at, 360 - at}):
            t = round(first + way * step)
            if t > first:
                keys.append(k(t - 9, opacity=.4))
            keys.append(k(t, opacity=1))
            if t + 9 < 150:
                keys.append(k(t + 9, opacity=.4))
        keys = [{**a, "t": max(1, a["t"])} if n else a for n, a in enumerate(keys)]
        s.actor(f"drawing_{at}", keys=keys, rig="mary")
    s.actor("mary", keys=[k(0, 850, 702, .74, turn=0)] + [k(round(first + way * step), turn=min(way, 360 - way)) for way in (0, 90, 180, 270, 360)], rig="mary")
    s.save("turn")


SCENES = [turn, looks, places, repair, hours, plane, meeting, tune, cut_out, overlay, stick]
