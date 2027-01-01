"""The pictures that stand beside a link to a page, 1200 x 630: one idea each, and at most seven words that can be read 300 pixels wide.

    python3 cards.py draw [NAME ...]     writes the scenes beside this file, the pictures into site/public/cards, and site/src/data/cards.json
    python3 cards.py prove FOLDER        every page of the built site in FOLDER has a card that is there

`BM` names the program. The number on the card of the capabilities is counted by it.
"""
import json
import html
import os
import re
import struct
import subprocess
import sys
import tempfile
from contextlib import contextmanager
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT / "examples/capabilities"))
sys.dont_write_bytecode = True
import stage
from stage import INK, LEAF, OCHRE, PAPER, PLUM, RED, k, oval, path, solid
from ink import gallop

BM = os.environ.get("BM", str(ROOT / "out/bm"))
TABLE, SHADE, SHEET = "#d9b48f", "#c79d76", "#fff3e2"
stage.FOLDERS.update(site="../art", demo="../../demo/art", studio="../../demo/studio-art", mary="../../mary", brand="../../../brand/png", here=".")


@contextmanager
def fresh(path):
    """A new file beside `path` that takes its place when it is complete. A link that stands there is replaced, not followed."""
    with tempfile.NamedTemporaryFile(prefix=".card_", suffix=path.suffix, dir=path.parent, delete=False) as file:
        new = Path(file.name)
    try:
        yield new
        new.chmod(0o644)
        os.replace(new, path)
    finally:
        new.unlink(missing_ok=True)


def write(path, text):
    with fresh(path) as new:
        new.write_text(text)


def render(scene, path, *more):
    with fresh(path) as new:
        subprocess.run([BM, "render", str(scene), "-o", str(new), *more, "--jobs", "4"], check=True, stdout=subprocess.DEVNULL)


def torn(points, seed=3, rough=7, step=17):
    """A path through the points whose edges are torn."""
    from random import Random
    r, out = Random(seed), []
    for (a, b), (c, d) in zip(points, points[1:] + points[:1]):
        n = max(1, round(((c - a) ** 2 + (d - b) ** 2) ** .5 / step))
        drift = 0
        for i in range(n):
            drift = drift * .7 + r.uniform(-rough, rough) * .6
            length = max(1, ((c - a) ** 2 + (d - b) ** 2) ** .5)
            out.append((a + (c - a) * i / n - (d - b) / length * drift, b + (d - b) * i / n + (c - a) / length * drift))
    return "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in out) + "Z"


class Card(stage.Scene):
    def __init__(self, background=PAPER, layers=("back", "main", "front", "type"), duration=1, **more):
        super().__init__(duration, 1200, 630, layers=layers, background=background, **more)
        for name, file in (("black", "sansita-black"), ("plain", "sansita")):
            self.data["assets"].append({"id": name, "type": "font", "path": f"{file}.ttf"})

    def words(self, id, text, x, y, size, color=INK, font="black", align="left", layer="type", **more):
        return self.thing(id, {"type": "text", "asset": font, "text": text, "size": size, "align": align, "fill": solid(color), "leading": .92, **more}, layer, [k(0, x, y)])

    def wordmark(self, x, y, width=230, file="wordmark-600", blood=None, color=INK):
        self.picture("wordmark", "brand", file, "type", [k(0, x, y, width / 600)], pivot=(0, 1))
        if blood:
            self.words("blood", blood, x + width + 22, y - 15, 27, color, "plain")

    def tomato(self, x, y, size, eyes="", tilt=0, layer="main", extra=()):
        """The critic. Places of `extra` are those of his painting, 276 x 428; he stands on y."""
        for name in ("tomato", "eyes_right", "eyes_shut"):
            self.asset("site", name)
        art = lambda name: {"type": "sprite", "asset": name, "pivot_x": 0, "pivot_y": 0}
        self.rigs.append({"id": "critic", "bones": [{"id": "o"}, {"id": "a", "parent": "o", "x": -138, "y": -428}],
                          "slots": [{"id": "body", "bone": "a", "shape": art("tomato")}, *([{"id": "eyes", "bone": "a", "shape": art(f"eyes_{eyes}")}] if eyes else []),
                                    *({"id": f"extra_{i}", "bone": "a", "shape": s} for i, s in enumerate(extra))]})
        self.actor("critic", layer, [k(0, x, y, size, rotation=tilt)], rig="critic")

    def save(self, name):
        data = {a: b for a, b in self.data.items() if b != []}
        rows = [f'"{key}": ' + ("[\n  " + ",\n  ".join(json.dumps(v, ensure_ascii=False) for v in value) + "]" if isinstance(value, list) else json.dumps(value, ensure_ascii=False)) for key, value in data.items()]
        write(HERE / f"{name}.json", "{" + ",\n ".join(rows) + "}\n")


def start():
    """He closes the door of the card on whoever reads it."""
    s = Card("#cfa780", layers=("back", "main", "door", "front", "type"))
    s.thing("glow", path(oval(0, 0, 430, 400), "#e6c8a3"), "back", [k(0, 960, 330)])
    s.tomato(846, 806, 1.86, tilt=4)
    s.thing("edge", path("M748 -40H806L786 690H728Z", "#9c7150"), "door")
    s.thing("leaf", path("M-60 -40H764L742 690H-60Z", PAPER), "door")
    s.effect("shade_door", {"type": "filter", "filter": {"type": "shadow", "color": "#000000", "radius": 26, "offset_x": 16, "offset_y": 6, "opacity": .55}}, {"actor": "edge"}, "door")
    s.thing("knob", {"type": "shape", "parts": [{"d": oval(0, 0, 25), "fill": solid(OCHRE), "stroke": solid("#8a5a1c"), "stroke_width": 4}, {"d": oval(-7, -8, 7), "fill": solid("#f8dc93")}]}, "door", [k(0, 712, 214)])
    s.shadow("knob", 8, 5, 7, .4, "door")
    # four fingers of a white glove round the edge
    for i, (x, y, long) in enumerate(((726, 452, 66), (718, 484, 73), (719, 516, 71), (728, 547, 61))):
        finger = {"d": f"M0 -15H{long}V15H0A15 15 0 0 1 0 -15Z", "fill": {"type": "linear", "x1": 0, "y1": -15, "x2": 0, "y2": 15, "stops": [{"at": 0, "color": "#fff1dc"}, {"at": 1, "color": "#dcb98f"}]}, "stroke": solid("#7a4a2c"), "stroke_width": 3}
        s.thing(f"finger_{i}", {"type": "shape", "parts": [finger]}, "front", [k(0, x, y, rotation=-3)])
        s.shadow(f"finger_{i}", 6, -2, 5, .35, "front")
    s.words("no", "Not for\nhumans.", 72, 176, 146, RED)
    s.words("tell", "Tell your agent.", 74, 424, 78)
    s.wordmark(74, 568, 236, blood="Animation, written in Blood")
    s.save("start")


def film():
    """The ink horse does not stay on its sheet."""
    s = Card(TABLE)
    s.thing("sheet", path(torn([(38, 36), (846, 30), (812, 190), (858, 330), (806, 470), (838, 596), (34, 600)], 5, 9), PAPER), "back")
    s.shadow("sheet", 20, 10, 14, .38, "back")
    for i, (x, y, turn, size) in enumerate(((905, 92, 20, 1), (1010, 560, -30, 1.25), (900, 540, 65, .8), (1120, 130, -12, .7))):
        s.thing(f"scrap_{i}", path(torn([(-30, -18), (26, -24), (34, 14), (-12, 26)], i, 5, 9), PAPER), "back", [k(0, x, y, size, rotation=turn)])
        s.shadow(f"scrap_{i}", 8, 5, 7, .35, "back")
    s.rigs.append(gallop())
    for a in ("fore", "hoof", "rear", "heel", "chest", "plume"):
        s.asset("demo", a)
    s.actor("horse", "main", [k(0, 770, 430, .63, rotation=-9)], rig="ink", play=[{"clip": "stride", "start": 0}], ahead=1)
    s.shadow("horse", 14, 12, 18, .3)
    s.words("made", "One text file\nmade this.", 84, 142, 98)
    s.wordmark(84, 552, 200)
    s.words("blood", "Written in Blood", 88, 578, 27, font="plain")
    s.save("film")


def capabilities():
    """Everything that it can do, and somebody who has to stand before it."""
    count = json.loads((ROOT / "site/src/data/features.json").read_text())["counts"]["features"]
    s = Card()
    s.ground(890, 590, 900)
    pile = [("site", "house_3", 1085, 400, 1.0, 6), ("site", "house_2", 905, 330, .82, -5), ("site", "tree_1", 720, 470, .95, -12), ("studio", "curtain", 1160, 560, .62, 4), ("site", "house_1", 1010, 470, .86, 7),
            ("studio", "chair", 800, 594, .46, -8), ("site", "tree_3", 830, 360, .62, -16), ("studio", "flag", 985, 250, .42, 12), ("site", "house_0", 1085, 592, .9, 0), ("studio", "stool", 1150, 400, .3, 22)]
    for i, (folder, name, x, y, size, turn) in enumerate(pile):
        s.picture(f"thing_{i}", folder, name, "back", [k(0, x, y, size, rotation=turn)])
        s.shadow(f"thing_{i}", 9, 5, 7, .3, "back")
    s.rigs.append(gallop())
    for a in ("fore", "hoof", "rear", "heel", "chest", "plume"):
        s.asset("demo", a)
    s.actor("horse", "back", [k(0, 905, 112, .25, rotation=-14)], rig="ink", play=[{"clip": "stride", "start": 0}])
    for id, cast, x, y, size, side in (("dog", "corgi", 1118, 606, 150, "left"), ("cat", "blackcat", 520, 103, 92, "right"), ("robot", {"as": "robot", "seed": 3, "palette": {"top": OCHRE}}, 694, 600, 190, "right")):
        s.actor(id, "main" if id != "cat" else "type", [k(0, x, y)], cast=cast, size=size, facing=side)
    s.tomato(915, 606, .92, tilt=-1)
    s.shadow("critic", 16, 6, 10, .42)
    s.words("number", str(count), 66, 308, 292, RED, tracking=-6)
    s.words("things", "things to ask\nyour agent for", 74, 396, 76)
    s.wordmark(74, 566, 214)
    s.save("capabilities")


def docs():
    """The librarian. His spectacles are for looking over them."""
    from random import Random
    r = Random(8)
    s = Card()
    s.thing("wall", path("M640 -10H1210V640H640Z", "#ead0b1"), "back")
    colors = ["#c9ad8c", "#b59a7c", "#dcc3a2", "#8d8f6b", "#a98767", "#6c7560", "#d6b98f"]
    n = 0
    for row, base in enumerate((196, 404, 612)):
        x = 656
        while x < 1196:
            wide, high = r.randrange(22, 46), r.randrange(120, 164)
            lean = r.random() < .1
            s.thing(f"book_{n}", path(f"M0 0V-{high}H{wide}V0Z", RED if n == 21 else r.choice(colors)), "back", [k(0, x, base, rotation=5 if lean else 0)])
            s.thing(f"band_{n}", path(f"M0 -{high - 22}H{wide}M0 -26H{wide}", stroke="#fff3e299", width=3, cap="butt"), "back", [k(0, x, base, rotation=5 if lean else 0)])
            x += wide + (12 if lean else 2)
            n += 1
        s.thing(f"shelf_{row}", path(f"M640 {base}H1210V{base + 16}H640Z", "#8a6545"), "back")
    glass = lambda x, y: path(f"M{x - 37} {y}H{x + 37}C{x + 37} {y + 38} {x - 37} {y + 38} {x - 37} {y}Z", "#fff8ec66", INK, 5)
    specs = [glass(146, 166), glass(227, 163), path("M183 166Q188 158 191 165M109 166L62 148M264 163L282 152", stroke=INK, width=5)]
    s.tomato(930, 800, 1.62, tilt=-2, extra=specs)
    s.shadow("critic", 22, 8, 12, .45)
    s.thing("desk", path("M640 556H1210V640H640Z", "#5b3b28"), "front")
    for i, (x, y, w, c) in enumerate(((684, 556, 176, RED), (694, 524, 158, "#e9d3b3"), (680, 492, 168, "#6c7560"))):
        s.thing(f"pile_{i}", path(f"M0 0H{w}V-32H0C-9 -22 -9 -10 0 0Z", c), "front", [k(0, x, y)])
    s.words("quiet", "Quiet.", 70, 200, 176, RED)
    s.words("reading", "Your agent\nis reading.", 76, 318, 100)
    s.wordmark(76, 566, 214, blood="Docs")
    s.save("docs")


def licence():
    """He hands the reel over. It was never his."""
    s = Card()
    s.ground(905, 592, 560)
    s.tomato(1010, 606, 1.28, eyes="right", tilt=2)
    s.shadow("critic", 18, 8, 12, .4)
    reel = lambda r: {"type": "shape", "parts": [{"d": oval(0, 0, r), "fill": solid(INK)}, {"d": oval(0, 0, r - 14), "fill": solid("#e9d3b3")}, {"d": oval(0, 0, r * .17) + "".join(oval(x * r * .5, y * r * .5, r * .2) for x, y in ((0, -1), (.95, -.31), (.59, .81), (-.59, .81), (-.95, -.31))), "fill": solid(INK)}]}
    s.thing("strip", path("M-10 118C60 150 40 210 -40 214C-150 220 -250 190 -330 226V270C-250 236 -150 264 -40 258C100 250 120 130 30 88Z", INK), "front", [k(0, 792, 336)])
    holes = "".join(f"M{x} {y}h13v11h-13z" for x, y in ((-300, 233), (-262, 226), (-224, 224), (-186, 226), (-148, 229), (-110, 232), (-72, 232), (-34, 228), (4, 214)))
    s.thing("holes", path(holes, PAPER), "front", [k(0, 792, 336)])
    s.thing("reel", reel(124), "front", [k(0, 792, 336, rotation=14)])
    s.shadow("reel", 12, 6, 9, .35, "front")
    s.words("yours", "Your films\nare yours.", 72, 186, 114, RED)
    s.wordmark(74, 566, 214, blood="Licence")
    s.save("licence")


def lost():
    """Nothing on the card but him."""
    s = Card()
    s.ground(880, 592, 460)
    s.tomato(880, 606, 1.1, eyes="shut")
    s.shadow("critic", 16, 8, 12, .38)
    s.words("nothing", "Nothing here.\nI looked.", 72, 236, 92)
    s.wordmark(74, 566, 214)
    s.save("lost")


def framed(name, words, label, still):
    """The same frame for every guide and every recipe: its words, its own picture, and him, who has seen better ones."""
    wide, high = STILLS[name][2:] if len(STILLS[name]) > 2 else (16, 9)
    s = Card(layers=("back", "main", "front", "type"))
    s.data["assets"].append({"id": "still", "type": "image", "path": f"stills/{name}.jpg"})
    w = 680 if name == "recipe-lower_third" else 900 if wide > high else wide * 470 / high  # the lower third must be seen whole
    h, turn = w * high / wide, -1.4
    x, y = 502 if wide > high else 540, 194 + h / 2
    s.thing("mount", path(torn([(-w / 2 - 20, -h / 2 - 20), (w / 2 + 20, -h / 2 - 20), (w / 2 + 20, h / 2 + 20), (-w / 2 - 20, h / 2 + 20)], 6, 4, 15), SHEET), "back", [k(0, x, y, rotation=turn)])
    s.shadow("mount", 18, 7, 11, .36, "back")
    s.thing("still", {"type": "sprite", "asset": "still", "pivot_x": .5, "pivot_y": .5, "scale_x": w / still[0], "scale_y": w / still[0]}, "main", [k(0, x, y, rotation=turn)])
    s.tomato(1050, 640, 1.04, eyes="", tilt=2, layer="front")
    s.shadow("critic", 16, 7, 11, .42, "front")
    s.words("words", words, 56, 124, min(96, round(1500 / len(words))))
    s.picture("wordmark", "brand", "wordmark-600", "type", [k(0, 1150, 88, 190 / 600)], pivot=(1, 1))
    s.words("label", label, 1146, 126, 26, font="plain", align="right")
    s.save(name)


# Where the picture of a guide or a recipe comes from: scene, tick, and its shape when that is not 16 to 9
STILLS = {
    "guide-character": ("examples/capabilities/meeting.json", 20, 8, 5),
    "guide-chart": ("examples/capabilities/harvest.json", 118, 8, 5),
    "guide-explainer": ("examples/studio/explainer.json", 330),
    "guide-fight": ("examples/capabilities/duel.json", 166),
    "guide-import": ("examples/capabilities/stick.json", 84, 8, 5),
    "guide-logo": ("examples/capabilities/logo.json", 50),
    "guide-puppet": ("examples/capabilities/turn.json", 30, 8, 5),
    "guide-vertical": ("skills/bloodymary/recipes/vertical.json", 110, 9, 16),
    "guide-voice": ("examples/capabilities/tune.json", 100, 8, 5),
}
RECIPES = ROOT / "skills/bloodymary/recipes"
WORDS = {  # at most seven on each
    "guide-character": "Animate a character", "guide-chart": "Animate a chart", "guide-explainer": "Make an explainer", "guide-fight": "Make a fight", "guide-import": "Import stick figures",
    "guide-logo": "Bring a logo to life", "guide-puppet": "Your drawing moves", "guide-vertical": "Make it vertical", "guide-voice": "Give it a voice",
    "chart": "A chart with a point", "chart_bars": "Bars with a story", "creature": "A snail of your own", "dialogue": "Two people talk", "dog": "A dog runs in", "fight": "A fight", "liquid": "A glass fills up",
    "logo": "A logo appears", "loop": "A loop without end", "lower_third": "A name for your video", "presenter": "Somebody explains", "product": "Show the product", "promo": "Big moving words", "vertical": "A vertical clip",
}
WORDS = {(n if n.startswith("guide-") else f"recipe-{n}"): w for n, w in WORDS.items()}
TICKS = {"chart": 190, "chart_bars": 220, "creature": 150, "dialogue": 40, "dog": 150, "fight": 96, "liquid": 80, "logo": 80, "loop": 12, "lower_third": 90, "presenter": 90, "product": 150, "promo": 168, "vertical": 40}
for _name, _tick in TICKS.items():
    _canvas = json.loads((RECIPES / f"{_name}.json").read_text())["canvas"]
    STILLS[f"recipe-{_name}"] = (f"skills/bloodymary/recipes/{_name}.json", _tick, _canvas["width"], _canvas["height"])


CARDS = {  # what stands on them, for whoever cannot see them
    start: "A tomato with bored eyes closes a door of paper on you. On the door: Not for humans. Tell your agent.",
    film: "A horse of red ink leaps over the torn edge of its sheet of paper. Beside it: One text file made this.",
    capabilities: "A bored tomato stands before a heap of everything: a paper town, a horse of ink, a robot, a dog. Beside it: {number} things to ask your agent for.",
    licence: "A tomato hands over a reel of film. Beside it: Your films are yours.",
    lost: "A tomato with closed eyes stands on an empty card. Beside it: Nothing here. I looked.",
    docs: "A tomato with reading glasses looks at you over a pile of books. Beside it: Quiet. Your agent is reading.",
}
PAGES = {"/": "start", "/capabilities/": "capabilities", "/docs/licence/": "licence", "/404": "lost", **{f"/docs/{n}/": n for n in WORDS if n.startswith("guide-")}, **{f"/docs/recipes/{n}/": f"recipe-{n}" for n in TICKS}}  # every other page has the card of the docs


PUBLIC, DATA = ROOT / "site/public/cards", ROOT / "site/src/data/cards.json"
SIZE, HEAVIEST = (1200, 630), 300_000


def draw(wanted):
    PUBLIC.mkdir(parents=True, exist_ok=True)
    number = json.loads((ROOT / "site/src/data/features.json").read_text())["counts"]["features"]
    for card in CARDS:
        name = card.__name__
        if wanted and name not in wanted:
            continue
        card()
        render(HERE / f"{name}.json", PUBLIC / f"{name}.jpg", "--frame", "0")
    for name, (scene, tick, *shape) in STILLS.items():
        if wanted and name not in wanted:
            continue
        wide, high = shape or (16, 9)
        w = 900 if wide > high else 540
        size = (w, round(w * high / wide / 2) * 2)
        still = HERE / f"stills/{name}.jpg"
        still.parent.mkdir(exist_ok=True)
        render(ROOT / scene, still, "--frame", str(tick), "--size", f"{size[0]}x{size[1]}")
        framed(name, WORDS[name], "Guide" if name.startswith("guide-") else "Recipe", size)
        render(HERE / f"{name}.json", PUBLIC / f"{name}.jpg", "--frame", "0")
    alts = {card.__name__: alt.replace("{number}", str(number)) for card, alt in CARDS.items()} | {name: f"A tomato with bored eyes stands beside a picture of the {'guide' if name.startswith('guide-') else 'recipe'}. Above it: {words}." for name, words in WORDS.items()}
    write(DATA, json.dumps({"width": SIZE[0], "height": SIZE[1], "alts": alts, "pages": PAGES}, indent=1, ensure_ascii=False) + "\n")


def measure(path):
    """Width and height of a JPEG, from its frame header."""
    data, at = path.read_bytes(), 2
    while data[at + 1] not in (0xC0, 0xC1, 0xC2):
        at += 2 + struct.unpack(">H", data[at + 2:at + 4])[0]
    high, wide = struct.unpack(">HH", data[at + 5:at + 9])
    return wide, high


def prove(folder):
    wrong, used, pages = [], set(), sorted(folder.rglob("*.html"))
    site = re.search(r'URL = "([^"]+)"', (ROOT / "site/src/data/site.js").read_text())[1]
    for page in pages:
        text, where = page.read_text(), page.relative_to(folder).as_posix()
        tag = lambda name: [html.unescape(x) for x in re.findall(rf'<meta (?:property|name)="{name}" content="([^"]*)"', text)]
        images = tag("og:image")
        if not images or tag("twitter:image") != images[:1] or tag("twitter:card") != ["summary_large_image"]:
            wrong.append(f"{where}: no card, or another one for twitter")
        if tag("og:image:width") != [str(SIZE[0])] * len(images) or tag("og:image:height") != [str(SIZE[1])] * len(images):
            wrong.append(f"{where}: the size of the card is missing")
        if len(tag("og:image:alt")) != len(images) or not all(tag("og:image:alt") + tag("twitter:image:alt")) or not tag("twitter:image:alt"):
            wrong.append(f"{where}: the card has no words for those who cannot see it")
        for image in images:
            file = folder / image.removeprefix(site + "/")
            if not image.startswith(site + "/") or not file.is_file():
                wrong.append(f"{where}: there is no {image}")
            used.add(file)
    for file in sorted(f for f in used if f.is_file()):
        if measure(file) != SIZE or file.stat().st_size > HEAVIEST:
            wrong.append(f"{file.name}: {measure(file)}, {file.stat().st_size} bytes")
    wrong += [f"{f.name} is the card of no page" for f in (folder / "cards").glob("*") if f not in used]
    if wrong:
        sys.exit("the cards do not hold:\n  " + "\n  ".join(wrong))
    print(f"cards hold: {len(pages)} pages, {len(used)} cards")


if __name__ == "__main__":
    if sys.argv[1] == "prove":
        prove(Path(sys.argv[2]).resolve())
    else:
        draw(sys.argv[2:])
