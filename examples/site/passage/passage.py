"""One walk through seven media. Every sheet lies on the one before it and carries its own Mary, cut to its edge."""
import json, math, random, sys
sys.path.insert(0, "examples/launch")
from art import circle, linear, part, prop, radial, rect, rounded, shape, solid
WHITE, INK, RED = "#f7f1e6", "#17130f", "#e5392b"
W, H, F, Z = 1600, 900, 745, 780            # canvas, ground, width of a zone
S = 1.55
H0 = json.load(open("out/media/h.json"))["rigs"][0]
X = lambda i: 560 + Z * i                    # where the sheet i begins
random.seed(4)

def edge(x, wob=16, step=34, top=-80, bottom=H + 80):
    """A cut edge from top to bottom, not quite straight."""
    pts = [(round(x + 26 * math.sin(y / 210 + x) + random.uniform(-wob, wob) * .35, 1), y) for y in range(top, bottom + step, step)]
    return "M" + "L".join(f"{a} {b}" for a, b in pts)
R = X(7) + 2600
CUT = [edge(X(i)) + f"L{R} {H + 114}L{R} -80Z" for i in range(8)]
sheet = lambda i: CUT[i]

# --- the same bones in other clothes
def stick():
    keep = {k: H0[k] for k in ("bones", "ik", "roles", "springs") if k in H0}
    bar = lambda w, c=INK: {"type": "capsule", "width": w, "color": c, "cap": "round"}
    slots = [{"id": b, "bone": b, "shape": bar(9)} for b in ("upper_arm_r", "forearm_r", "thigh_r", "shin_r", "foot_r", "spine", "chest", "neck", "thigh_l", "shin_l", "foot_l", "upper_arm_l", "forearm_l")]
    slots += [{"id": b, "bone": b, "shape": bar(9, RED)} for b in ("tail_1", "tail_2", "tail_3")]
    slots += [{"id": b, "bone": b, "shape": bar(7)} for b in ("lock_1", "lock_2", "lock_3")]
    slots += [{"id": "skull", "bone": "head", "shape": shape(part(circle(30, 0, 33), WHITE, INK, 9))}]
    return {"id": "stick", **json.loads(json.dumps(keep)), "slots": slots}
def dress(id, **p):
    return {"id": id, "extends": "humanoid", "palette": p}
bw = dict(skin="#fffaf0", skinshade="#e6ddcf", skinline="#8b8377", lid="#e6ddcf", blush="#fffaf000", blushline="#fffaf000", top="#fffaf0", sleeve="#fffaf0", shade="#e6ddcf", trim=INK, shirt="#fffaf0", scarf=RED, scarfshade="#b3261c",
          hair=INK, hairlight="#4a423a", hairdark="#000000", brow=INK, iris="#6d655b", irisdark=INK, ink=INK, mouth=INK, tongue=RED, lip=INK, pants="#fffaf0", pantshade="#e6ddcf", shoe="#fffaf0", shoetoe="#fffaf0", shoeline=INK, sole=INK)
paper = bw | dict(skin="#f3dcc4", skinshade="#dcbfa3", top=RED, sleeve=RED, shade="#c22d21", trim="#8f1d15", hair="#2a231d", hairdark="#17130f", hairlight="#4a423a", scarf="#fffaf0", scarfshade="#ddd3c3", pants="#2a231d", pantshade=INK, shoe="#fffaf0", sole=RED)
black = {k: INK for k in bw}
rigs = [stick(), dress("line", **bw), dress("paper", **paper), dress("wet", **{k: RED for k in bw}), dress("cast", **black), dress("print", **paper), dress("modern", **(paper | dict(scarf="#f2b632", scarfshade="#c98a1c", hair="#4a2030", hairlight="#7d3a4c", hairdark="#2c121d", pants="#2b2f45", pantshade="#1d2032")))]
names = [r["id"] for r in rigs]
end, speed = X(7) - 40, 11.2
walk = round((end - 180) / speed); D = walk + 20
layers, actors, effects = [], [], []
def layer(id, **k): layers.append({"id": id, **k})
def put(id, lay, *parts, x=0, y=0, **k):
    rigs.append(prop(id, ("s", shape(*parts)))); actors.append({"id": id, "rig": id, "layer": lay, "keys": [{"t": 0, "x": x, "y": y}], **k})
shadow = lambda id, lay, x=-10, y=6, r=16, o=.38: effects.append({"id": f"sh_{id}", "start": 0, "duration": D, "target": {"actor": id}, "layer": lay, "kind": {"type": "filter", "filter": {"type": "shadow", "color": "#2a1a10", "radius": r, "offset_x": x, "offset_y": y, "opacity": o}}})
def mary(i, lay, **k):
    actors.append({"id": f"m_{names[i]}", "rig": names[i], "layer": lay, "keys": [{"t": 0, "x": 180, "y": F, "scale": S}], "actions": [{"type": "move", "start": 0, "to": end, "duration": walk, "style": "walk"}], **k})

LOOKS = {0: None, 1: {"style": "ink", "air": "#ffffff", "shadow": 0}, 2: "paper", 5: {"style": "print", "air": "#ffffff"}, 6: "soft3d"}
def hills(y, amp, n, x0, x1, ph=0):
    p = [(x, y + amp * math.sin(x / n + ph) + amp * .4 * math.sin(x / n * 2.3 + ph)) for x in range(int(x0), int(x1) + 40, 40)]
    return "M" + "L".join(f"{x} {b:.0f}" for x, b in p)
for i in range(7):
    a, b = X(i), X(i + 1) + 120
    if i:
        layer(f"cut_{i}"); layer(f"sheet_{i}")
        put(f"sheet_{i}", f"sheet_{i}", part(sheet(i), INK if i == 3 else WHITE if i != 6 else "#efe4d2")); shadow(f"sheet_{i}", f"sheet_{i}", -14, 6, 20, .42)
        put(f"cut_{i}", f"cut_{i}", part(sheet(i), INK))
    layer(f"in_{i}", **({"matte": {"by": f"cut_{i}"}} if i else {}))
    L = f"in_{i}"
    if i == 0:
        put("g0", L, part(f"M-200 {F + 4}H{b}", None, INK, 7))
    if i == 1:
        lines = [part(hills(520 + 40 * k, 60, 170, a - 60, b, k * .5), None, INK, 4) for k in range(4)]
        hatch = " ".join(f"M{x} {F + 14 + (x * 7) % 90}l{26 + (x * 3) % 30} -14" for x in range(a, b, 23))
        put("g1", L, *lines, part(circle(a + 520, 230, 90), None, INK, 5), part(f"M{a - 60} {F + 4}H{b}", None, INK, 6), part(hatch, None, INK, 3))
    if i == 2:
        for k, (y, amp, c) in enumerate(((330, 60, "#fbf7ee"), (430, 70, "#f1e9da"), (540, 60, "#e6dbc7"), (640, 34, "#d8cab2"))):
            put(f"p{k}", L, part(hills(y, amp, 150 + 30 * k, a - 80, b, k * 1.7) + f"V{H + 80}H{a - 80}Z", c)); shadow(f"p{k}", L, -4, -10, 18, .36)
        put("sun", L, part(circle(a + 500, 190, 96), RED)); shadow("sun", L, -8, 12, 14, .4); actors.insert(len(actors) - 5, actors.pop())
        put("g2", L, part(hills(F + 2, 3, 90, a - 80, b) + f"V{H + 80}H{a - 80}Z", WHITE)); shadow("g2", L, -4, -10, 16, .4)
    if i == 5:
        put("g5", L, part("".join(circle(x + (y // 15 % 2) * 7.5, y, round(8.6 * min(1, max(.22, ((x - a - 180) * .5 + (y - 120)) / 420)), 1)) for y in range(125, 545, 15) for x in range(a + 210, a + 640, 15) if (x - a - 425) ** 2 + (y - 335) ** 2 < 205 ** 2), RED), part(f"M{a - 60} {F + 4}H{b}V{H + 80}H{a - 60}Z", INK), part("".join(circle(x, y, 1.2 + (y - F) / 22) for y in range(F + 24, H + 20, 18) for x in range(a + 10, b, 18)), WHITE))
    if i == 6:
        put("g6", L, part(rect(a - 60, -80, 3000, 1200), linear(0, 0, 0, F, (0, "#f6ead9"), (1, "#f0cdb4"))), part(circle(a + 560, 360, 210), radial(a + 500, 290, 330, (0, "#ff8a6a"), (.6, RED), (1, "#b3261c"))), part(rect(a - 60, F, 3000, 300), linear(0, F, 0, H, (0, "#d98f74"), (1, "#a8523f"))))
    if i == 3:
        effects.append({"id": "wet", "start": 0, "duration": D, "target": {"actor": "m_wet"}, "layer": L, "kind": {"type": "liquid", "fill": solid(RED), "smoothing": .3, "rim": {"width": 7, "angle": -60, "color": "#ffb3a3"}, "bones": 19}})
        mary(i, L); actors[-1]["keys"][0]["opacity"] = 1
        effects.append({"id": "pool", "start": 0, "duration": D, "prefill": True, "target": {"x": (a + b) / 2, "y": F + 4}, "layer": L, "kind": {"type": "liquid", "fill": solid(RED), "smoothing": .5, "rim": {"width": 7, "angle": -90, "color": "#ff9a86"}, "surface": {"y": 0, "left": -Z, "right": Z, "to": 0, "waves": [{"height": 7, "length": 260, "speed": 3}, {"height": 4, "length": 150, "speed": -2}]}}})
        # A paper ledge in front, and the red that runs over it
        layer("ledge", matte={"by": "cut_3b"}); layers.insert(len(layers) - 1, {"id": "cut_3b"}); put("cut_3b", "cut_3b", part(sheet(3), INK))
        put("ledge", "ledge", part(hills(F + 34, 3, 60, a - 80, b) + f"V{H + 80}H{a - 80}Z", WHITE)); shadow("ledge", "ledge", 0, -9, 16, .7)
        runs = [(90, 70, 60), (150, 130, 20), (228, 46, 90), (330, 118, 70), (392, 60, 130), (476, 140, 100), (560, 84, 150), (640, 120, 60), (700, 52, 170)]
        rigs.append({"id": "runs", "bones": [q for k, (x, l, t) in enumerate(runs) for q in ({"id": f"r{k}", "x": x, "y": 0, "angle": 90, "length": l, "stretch": {"min": .05, "max": 1.2}},)], "slots": []})
        actors.append({"id": "runs", "rig": "runs", "layer": "ledge", "keys": [{"t": 0, "x": a, "y": F + 22, "bones": {f"r{k}": {"length": l * .1} for k, (x, l, t) in enumerate(runs)}}] + sorted([q for k, (x, l, t) in enumerate(runs) for q in ({"t": t + 90, "ease": "out", "bones": {f"r{k}": {"length": l * .1}}}, {"t": t + 250, "bones": {f"r{k}": {"length": l}}})], key=lambda q: q["t"])})
        effects.append({"id": "runs", "start": 0, "duration": D, "target": {"actor": "runs"}, "layer": "ledge", "kind": {"type": "liquid", "fill": solid(RED), "smoothing": .5, "rim": {"width": 6, "angle": 200, "color": "#ff9a86"}, "bones": 13}})
        effects.append({"id": "lip", "start": 0, "duration": D, "prefill": True, "target": {"x": (a + b) / 2, "y": F + 18}, "layer": "ledge", "kind": {"type": "liquid", "fill": solid(RED), "smoothing": .5, "surface": {"y": 0, "depth": 24, "left": -Z, "right": Z, "waves": [{"height": 5, "length": 190, "speed": 3}]}}})
    elif i == 4:
        # words on the sheet, seen only where she is
        layers.pop(); layer("in_4_m"); layer("in_4", matte={"by": "in_4_m"}); layer("in_4_g")
        mary(i, "in_4_m")
        row = "she walks " * 10
        rigs.append(prop("words", ("t", {"type": "text", "asset": "f", "text": "\n".join((row[k * 3 % 10:] + row[:k * 3 % 10]) for k in range(48)), "size": 15.5, "leading": .8, "fill": solid(INK), "spans": [{"from": k * 101, "to": k * 101 + 101, "fill": solid(RED)} for k in range(11, 15)]})))
        actors.append({"id": "words", "rig": "words", "layer": "in_4", "keys": [{"t": 0, "x": a, "y": F - 560}]})
        put("g4", "in_4_g", part(f"M{a + 26} {F + 4}H{b}", None, INK, 7))
    else:
        mary(i, L, **({"look": LOOKS[i]} if LOOKS.get(i) else {}))
s = {"bm": 1, "use": ["lib:humanoid"], "canvas": {"width": W, "height": H, "fps": 24, "background": solid(WHITE)}, "duration": D, "layers": layers, "assets": [{"id": "f", "type": "font", "path": "../../examples/launch/fonts/Sansita-Black.ttf"}], "rigs": rigs, "actors": actors, "effects": effects,
     "camera": {"follow": [{"actor": "m_modern", "y": -295 , "x": 90, "axis": "x"}]} if False else {"keys": [{"t": 0, "x": 800, "y": 450}, {"t": round((710 - 180) / speed), "x": 800, "y": 450}, {"t": walk, "x": end + 90, "y": 450}]}}
json.dump(s, open("out/media/passage.json", "w")); print(D, "ticks")
