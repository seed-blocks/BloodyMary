"""One unbroken walk through six media on one sheet of paper. All Marys have the same bones and the same `move`, so the same step phase;
each is cut to her stretch of the way. To exchange the art, exchange the rig with that name: bones and roles stay."""
import copy, json, math, random, sys
sys.path.insert(0, "examples/launch")
from art import circle, linear, part, prop, radial, rect, shape, solid
PAPER, INK, RED, LEAD = "#f8e8d5", "#17130f", "#d9291f", "#6d635a"
W, H, F, Z, S = 1600, 900, 700, 620, 1.5
MEDIA = ["stick", "pencil", "ink", "paper", "liquid", "modern"]
base = json.load(open("out/media/h.json"))["rigs"][0]
X = lambda i: 200 + Z * i
random.seed(11)

def redraw(id, change, **slots):
    """The same rig with every part of its art drawn another way."""
    rig = copy.deepcopy(base); rig["id"] = id
    def go(o):
        if isinstance(o, dict):
            if o.get("type") == "shape" and "parts" in o: o["parts"] = [q for p in o["parts"] for q in change(p)]
            for v in o.values(): go(v)
        elif isinstance(o, list):
            for v in o: go(v)
    go(rig["slots"]); go(rig["skins"])
    return rig
solid_dark = lambda p: any(w in json.dumps(p.get("fill", {})) for w in ("$iris", "$irisdark", "$brow", "$ink", "$mouth", "$lip"))
def inked(p):
    if solid_dark(p) or "fill" not in p: return [p | ({"stroke": solid(INK)} if "stroke" in p else {})]
    return [{**p, "fill": solid(PAPER), "stroke": solid(INK), "stroke_width": 2.6, "join": "round", "cap": "round"}]
def pencilled(p):
    if solid_dark(p): return [{**p, "fill": solid("#8a7f74")}]
    if "fill" not in p: return [{**p, "stroke": solid("#8a7f74"), "stroke_width": 1.4}]
    line = lambda w, c, **k: {**{a: b for a, b in p.items() if a != "fill"}, "stroke": solid(c), "stroke_width": w, "cap": "round", "join": "round", **k}
    return [{**p, "fill": solid(PAPER)}, line(1.5, "#6d635acc", dash=[23, 2.5]), line(3.4, "#6d635a33", dash=[13, 5])]
grey = {"skin": "#fffaf1", "skinshade": "#eadfd0", "skinline": "#d6c8b6", "lid": "#eadfd0", "blush": "#fffaf100", "blushline": "#fffaf100", "hair": "#fbf3e7", "hairlight": "#fffdf8", "hairdark": "#e6d9c7", "brow": "#cbbba6", "iris": "#e0d2bf", "irisdark": "#bba994", "ink": "#bba994",
        "white": "#fffdf8", "whiteshade": "#f0e5d6", "mouth": "#d6c8b6", "tongue": "#eadfd0", "lip": "#cbbba6", "top": "#fdf6ea", "sleeve": "#fdf6ea", "shade": "#eadfd0", "trim": "#e0d2bf", "shirt": "#fffdf8", "scarf": "#fffdf8", "scarfshade": "#e6d9c7", "pants": "#f7ecdd", "pantshade": "#e6d9c7", "shoe": "#fffdf8", "shoetoe": "#fffdf8", "shoeline": "#d6c8b6", "sole": "#e0d2bf"}
colour = {"skin": "#ffd0b0", "skinshade": "#e79a86", "top": "#c2302c", "sleeve": "#c2302c", "shade": "#962028", "trim": "#6d1a2c", "scarf": "#f2b632", "scarfshade": "#d18f22", "hair": "#6a2350", "hairlight": "#9a4270", "hairdark": "#451637", "brow": "#2a1020", "pants": "#3b3350", "pantshade": "#292340", "iris": "#4a3528", "irisdark": "#1c120c", "sole": "#fff4e6", "shoe": "#a3282c", "shirt": "#fff4e6"}
def stick():
    rig = {k: copy.deepcopy(base[k]) for k in ("bones", "ik", "roles", "springs")}
    bones = {b["id"]: b for b in base["bones"]}
    def rub(b, w=7):
        n = bones[b].get("length", 0)
        strokes = [{"points": [[-2, dy, .7], [n * .3, dy + random.uniform(-1.6, 1.6), 1], [n * .7, dy + random.uniform(-1.6, 1.6), .9], [n + 2, -dy, .7]], "brush": {"tip": "chalk", "size": w, "color": LEAD}} for dy in (-1.2, 1)]
        return {"id": b, "bone": b, "shape": {"type": "brush", "strokes": strokes}}
    ring = [[30 + 30 * math.cos(t / 14 * 6.283), 30 * math.sin(t / 14 * 6.283) + random.uniform(-1, 1), .9] for t in range(17)]
    slots = [rub(b) for b in ("upper_arm_r", "forearm_r", "thigh_r", "shin_r", "foot_r", "spine", "chest", "neck", "thigh_l", "shin_l", "foot_l", "upper_arm_l", "forearm_l", "lock_1", "lock_2", "lock_3")]
    slots += [{"id": "skull", "bone": "head", "shape": {"type": "brush", "strokes": [{"points": ring, "brush": {"tip": "chalk", "size": 7, "color": LEAD}}]}}]
    return {"id": "stick", **rig, "slots": slots, "skins": [{"id": "default", "parts": []}]}
rigs = [stick(), redraw("pencil", pencilled), redraw("ink", inked), {"id": "paper", "extends": "humanoid", "palette": grey}, {"id": "liquid", "extends": "humanoid", "palette": {k: RED for k in grey}}, {"id": "modern", "extends": "humanoid", "palette": colour}]

end, pace = X(6) + 160, 11.0
walk = round((end - 330) / pace); D = walk + 26
layers, actors, effects = [], [], []
def layer(id, **k): layers.append({"id": id, **k})
def put(id, lay, *parts, x=0, y=0, **k):
    rigs.append(prop(id, ("s", shape(*parts)))); actors.append({"id": id, "rig": id, "layer": lay, "keys": [{"t": 0, "x": x, "y": y}], **k})
def fx(id, lay, kind, target=None, **k): effects.append({"id": id, "start": 0, "duration": D, "target": target or {"actor": id}, "layer": lay, "kind": kind, **k})
shadow = lambda id, lay, x=-5, y=9, r=12, o=.34, n="": fx(id, lay, {"type": "filter", "filter": {"type": "shadow", "color": "#6b3f22", "radius": r, "offset_x": x, "offset_y": y, "opacity": o}}, id="") if False else effects.append({"id": f"sh_{id}{n}", "start": 0, "duration": D, "target": {"actor": id}, "layer": lay, "kind": {"type": "filter", "filter": {"type": "shadow", "color": "#6b3f22", "radius": r, "offset_x": x, "offset_y": y, "opacity": o}}})

# One landscape for all of them: the same hills run through every medium.
def hill(k, x): return (F - 250 + 62 * k) + (44 - 6 * k) * math.sin(x / (330 - 40 * k) + k * 1.9) + 14 * math.sin(x / 120 + k)
def line(fn, a, b, step=20, wob=0): return "M" + "L".join(f"{x} {fn(x) + random.uniform(-wob, wob):.1f}" for x in range(int(a), int(b) + step, step))
def torn(fn, a, b, wob=5): return "M" + "L".join(f"{x} {fn(x) + random.uniform(-wob, wob):.1f}" for x in range(int(a), int(b) + 9, 9))
def cut(x):  # where one medium ends: a stroke of a knife, a little uneven
    return "L".join(f"{x + 22 * math.sin(y / 170 + x) + random.uniform(-6, 6):.1f} {y}" for y in range(-60, H + 100, 26))
CUTS = [cut(X(i)) for i in range(7)]
back = lambda c: "L".join(reversed(c.split("L")))
region = lambda i: "M" + (CUTS[i] if i else f"-900 -60L-900 {H + 60}") + "L" + (back(CUTS[i + 1]) if i < 5 else f"{X(6) + 3000} {H + 60}L{X(6) + 3000} -60") + "Z"
ground = lambda x: F + 5 + 3 * math.sin(x / 210)
for i, m in enumerate(MEDIA):
    a, b, L = X(i) - 60, X(i + 1) + 60, f"in_{m}"
    if i == 0: a = -900
    if i == 5: b = X(6) + 1600
    layer(f"cut_{m}"); put(f"cut_{m}", f"cut_{m}", part(region(i), INK))
    layer(L, matte={"by": f"cut_{m}"})
    if m == "stick":
        scr = [{"points": [[x + random.uniform(-9, 9), ground(x) + random.uniform(-2, 16), .5], [x + 30, ground(x) + random.uniform(-3, 5), .8], [x + 52, ground(x) + random.uniform(4, 14), .4]], "brush": {"tip": "chalk", "size": 5, "color": LEAD, "opacity": .6}} for x in range(-300, int(X(1)) + 60, 15)]
        rigs.append(prop("g_stick", ("s", {"type": "brush", "strokes": scr}))); actors.append({"id": "g_stick", "rig": "g_stick", "layer": L, "keys": [{"t": 0, "x": 0, "y": 0}]})
    if m == "pencil":
        put("g_pencil", L, *[part(line(lambda x, k=k: hill(k, x), a, b, 20, 1.5), None, "#6d635a99", 2, dash=[31, 3]) for k in range(4)], *[part(line(lambda x, k=k: hill(k, x) + 2, a, b, 20, 2.5), None, "#6d635a33", 4, dash=[17, 6]) for k in range(4)], part(line(ground, a, b, 20, 1), None, LEAD, 4, dash=[41, 3]),
            part(" ".join(f"M{x} {ground(x) + 5:.0f}l{-16 - x % 9} {12 + x % 7}" for x in range(int(a), int(b), 9)), None, "#6d635a88", 2))
    if m == "ink":
        put("g_ink", L, *[part(line(lambda x, k=k: hill(k, x), a, b) + f"V{H}H{a}Z", PAPER, INK, 3 + k * .7) for k in range(4)], part(circle(a + 470, 210, 62), PAPER, INK, 4), part(rect(a, F + 5, b - a, 300), PAPER), part(line(ground, a, b), None, INK, 6))
    if m == "paper":
        put("sun_paper", L, part(circle(a + 480, 205, 66), "#fffaf1")); shadow("sun_paper", L, -8, 10, 14, .4)
        for k in range(4):
            put(f"h_{k}", L, part(line(lambda x, k=k: hill(k, x), a, b) + f"V{H + 90}H{a}Z", ("#fdf5e9", "#faf0e2", "#f7ebdb", "#f4e6d4")[k])); shadow(f"h_{k}", L, -5, -9, 16, .3)
        put("g_paper", L, part(torn(ground, a, b, 2) + f"L{b} {F + 62}" + "L" + "L".join(f"{x} {F + 60 + 12 * math.sin(x / 47) + random.uniform(-6, 6):.1f}" for x in range(int(b), int(a), -11)) + "Z", "#fffaf1")); shadow("g_paper", L, -3, 10, 13, .42)
    if m == "liquid":
        for k in (0, 2):
            put(f"w_{k}", L, part(line(lambda x, k=k: hill(k, x), a, b) + f"V{F + 20}H{a}Z", "#d9291f22" if k else "#d9291f14"))
        fx("pool", L, {"type": "liquid", "fill": solid(RED), "smoothing": .5, "rim": {"width": 6, "angle": -80, "color": "#ff9d8a"}, "surface": {"y": 0, "depth": 34, "left": -Z / 2 - 90, "right": Z / 2 + 90, "waves": [{"height": 6, "length": 230, "speed": 3}, {"height": 3, "length": 130, "speed": -2}]}}, {"x": (a + b) / 2, "y": F + 2}, prefill=True)
        runs = [(70, 60), (128, 104), (205, 38), (300, 92), (362, 46), (470, 122), (566, 66), (640, 98)]
        rigs.append({"id": "runs", "bones": [{"id": f"r{k}", "x": x, "angle": 90, "length": l, "stretch": {"min": .04, "max": 1}} for k, (x, l) in enumerate(runs)], "slots": [], "skins": [{"id": "default", "parts": []}]})
        t0 = round((X(4) - 700) / pace)
        actors.append({"id": "runs", "rig": "runs", "layer": L, "keys": [{"t": 0, "x": a, "y": F + 26, "bones": {f"r{k}": {"length": l * .05} for k, (x, l) in enumerate(runs)}}, {"t": t0, "ease": "inout", "bones": {f"r{k}": {"length": l * .05} for k, (x, l) in enumerate(runs)}}] + sorted([{"t": t0 + 60 + k * 9, "bones": {f"r{k}": {"length": l}}} for k, (x, l) in enumerate(runs)], key=lambda q: q["t"])})
        fx("runs", L, {"type": "liquid", "fill": solid(RED), "smoothing": .4, "rim": {"width": 4, "angle": 200, "color": "#ff9d8a"}, "bones": 9})
    if m == "modern":
        put("g_modern", L, *[part(line(lambda x, k=k: hill(k, x), a, b) + f"V{F + 5}H{a}Z", linear(0, F - 300, 0, F, (0, ("#f3cdb0", "#e9ad8f", "#d98a72", "#b9645a")[k]), (1, "#f8e8d5"))) for k in range(4)], part(circle(a + 500, 215, 74), radial(a + 480, 190, 110, (0, "#ff8a6a"), (1, RED))), part(rect(a, F + 5, b - a, 300), PAPER), part(line(ground, a, b), None, INK, 6))
        rigs.append(prop("mark", ("m", {"type": "sprite", "asset": "mark", "scale_x": .17, "scale_y": .17, "pivot_y": .94}))); actors.append({"id": "mark", "rig": "mark", "layer": L, "keys": [{"t": 0, "x": end + 260, "y": F + 8}]})
    who = {"id": f"m_{m}", "rig": m, "layer": L, "keys": [{"t": 0, "x": 330, "y": F, "scale": S}], "actions": [{"type": "move", "start": 0, "to": end, "duration": walk, "style": "walk"}]}
    if m == "paper": who["look"] = "paper"
    if m == "modern": who["look"] = "soft3d"
    actors.append(who)
    if m == "paper": shadow("m_paper", L, -9, 9, 12, .5)
    if m == "liquid":
        body = [x["id"] for x in base["slots"] if x["id"] in ("hair_back", "lock_3", "lock_2", "lock_1", "upper_arm_r", "forearm_r", "hand_r", "shin_r", "foot_r", "thigh_r", "shin_l", "foot_l", "thigh_l", "pelvis", "tail_3", "tail_2", "tail_1", "neck", "head", "hair_front", "upper_arm_l", "forearm_l", "hand_l", "collar")]
        fx("m_liquid", L, {"type": "liquid", "fill": solid(RED), "smoothing": .16, "rim": {"width": 7, "angle": -50, "color": "#ff9d8a"}, "slots": body})
scene = {"bm": 1, "use": ["lib:humanoid"], "canvas": {"width": W, "height": H, "fps": 24, "background": solid(PAPER)}, "duration": D, "layers": layers, "assets": [{"id": "mark", "type": "image", "path": "../../../BloodyMary/out/brand/a_deadpan.png"}], "rigs": rigs, "actors": actors, "effects": effects,
         "camera": {"keys": [{"t": 0, "x": 800, "y": 450}, {"t": round(470 / pace), "x": 800, "y": 450}, {"t": walk, "x": end + 20, "y": 450}]}}
json.dump(scene, open("out/media/walk.json", "w")); print(D, "ticks; she crosses at", [round((X(i) - 330) / pace) for i in range(1, 6)])
