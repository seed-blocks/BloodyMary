"""Act 6. The curtain opens. Mary does what she is told, one word each, and then the view goes along the queue of the others."""

import json
import math

from common import DEMO, FLAT, INK, RED, Stage, shape, smooth, solid, stroke
from mary import PACK
from players import gestures

OPEN, END = 22, 322
CUES = (("punch", 26, 24), ("kick", 58, 24), ("jump", 88, 26), ("bow", 118, 26), ("cry", 148, 38))
QUEUE, CLOSE = 194, 294


def curtains(s, keys, layer="curtain"):
    """Two halves of a red curtain, which part from the middle. `keys`: ticks and how far open, 0 to 1."""
    w, h = s.W, s.H
    half, n = w * .56, 9
    for side in (-1, 1):
        edge = "".join(f"q{side * -14} {h * 1.02 / 12:.0f} 0 {h * 1.02 / 6:.0f}" for _ in range(6))
        folds = [{"d": f"M{side * half * (i + .5) / n:.0f} {-h * .04:.0f}q{side * 18} {h * .5:.0f} 0 {h * 1.02:.0f}h{side * half / n * .42:.0f}q{side * 18} {-h * .5:.0f} 0 {-h * 1.02:.0f}Z", "fill": solid("#a8241580")} for i in range(n)]
        name = "right" if side > 0 else "left"
        s.rig(f"curtain_{name}", [{"id": "cloth", "bone": "o", "shape": shape({"d": f"M0 {-h * .04:.0f}{edge}H{side * half:.0f}V{-h * .04:.0f}Z", "fill": solid(FLAT)})}, {"id": "folds", "bone": "o", "shape": shape(*folds)}])
        s.actor(f"curtain_{name}", layer, [{"t": t, "x": round(w / 2 + side * w * .46 * u, 1), "y": 0, "slots": {"folds": {"opacity": min(1, u * 4)}}, "ease": "inout"} for t, u in keys])
        s.shadow(f"curtain_{name}", layer, 14, 8, 22, .3)


def build(tall):
    s = Stage("audition", tall, END + 1)
    at = s.at
    s.layer("back"), s.layer("stage"), s.layer("front"), s.layer("curtain", space="screen"), s.layer("wash", space="screen")
    s.use.append({"from": "mary/mary.json", "rigs": ["mary"]})
    rig = json.loads((PACK / "mary.json").read_text())["rigs"][0]
    s.rigs.append(gestures(rig))
    for a in ("sleeve_l", "sleeve_r", "fist", "palm", "chair"):
        s.asset(a, DEMO / f"studio-art/{a}.png")
    x, f, big = at((600, 890, 1.0), (330, 1220, 1.32))
    actions = [{"type": kind, "start": t, "duration": d} for kind, t, d in CUES]
    actions[0]["stop"] = actions[1]["stop"] = 3
    actions[2]["height"] = 95 * big
    grip = [{"t": t, "slots": {f"grip_{side}": {"attachment": a} for side in "lr"}} for t, a in ((0, "fist"), (CUES[2][1], "palm"))]
    s.actor("mary", "stage", [{**grip[0], "x": x, "y": f, "scale": big}, grip[1]], rig="gesture", ahead=0, guard=False, actions=actions)
    s.shadow("mary", "stage", 18, 8, 16, .3)
    for i, a in enumerate(actions):
        s.quote(a["type"], a)
    # What gets in her way
    hit = CUES[0][1] + 12
    for j in range(7):
        x0, y0 = x + 262 * big, f - (52 + j * 74) * big
        s.rig(f"brick{j}", [{"id": "s", "bone": "o", "shape": shape({"d": "M-60 -36L62 -34L60 34L-61 36Z", "fill": solid(["#c4553f", "#d97a58", "#b9563c"][j % 3])})}])
        t = hit + abs(4 - j)
        s.actor(f"brick{j}", "back", [{"t": 0, "x": x0, "y": y0, "scale": .9 * big}, {"t": t, "x": x0, "y": y0, "rotation": 0, "ease": "out"}, {"t": t + 16, "x": round(x0 + (330 - abs(4 - j) * 50) * big), "y": round(y0 + ((3 - j) * 60 - 90) * big), "rotation": 80 - 43 * j, "ease": "in"}, {"t": t + 30, "y": f + 700, "rotation": 200 - 60 * j}])
        s.shadow(f"brick{j}", "back", 9, 8, 9, .3)
    kick = CUES[1][1] + 9
    cx, cy = x + 292 * big, f - 150 * big
    s.put("chair", cx + 900, cy, .5 * big, (.5, .5), layer="back", keys=[{"t": CUES[0][1] + 18, "x": cx + at(1100, 700), "y": cy, "ease": "out"}, {"t": CUES[1][1] - 2, "x": cx, "y": cy}, {"t": kick, "x": cx, "y": cy, "rotation": 0, "ease": "out"}, {"t": kick + 12, "x": cx + 160 * big, "y": cy - 380 * big, "rotation": 150, "ease": "in"}, {"t": kick + 28, "x": cx + 420 * big, "y": f + 700, "rotation": 400}])

    # The others wait their turn
    crowd = [("grandma", {"cast": "grandma"}, .80), ("corgi", {"cast": "corgi"}, .30), ("robot", {"cast": "robot"}, .98), ("tabby", {"cast": "tabby"}, .26), ("swordsman", {"cast": {"as": "swordsman", "hair": "topknot"}}, .95), ("dalmatian", {"cast": "dalmatian"}, .40), ("scientist", {"cast": {"as": "scientist", "extra": "glasses"}}, .9)]
    tallest = 640 * big
    left = x + at(1080, 640)
    gap = at(300, 270)
    for i, (id, call, z) in enumerate(crowd):
        s.actors.append({"id": id, **call, "facing": "left", "size": round(tallest * z), "layer": "stage", "keys": [{"t": 0, "x": left + i * gap, "y": f}], "actions": [{"type": "idle", "duration": 40}, *wait(id)]})
        s.shadow(id, "stage", 14, 8, 14, .28)
    s.quote("cast", {k: v for k, v in crowd[4][1]["cast"].items()})
    go = left + (len(crowd) - 1) * gap / 2 - x
    s.shots((0, s.W / 2, s.H / 2, 1), (QUEUE, s.W / 2, s.H / 2, 1), (CLOSE, round(s.W / 2 + at(1960, 1840)), s.H / 2, 1), (END, round(s.W / 2 + at(1960, 1840)), s.H / 2, 1))
    curtains(s, [(0, 0), (4, 0), (OPEN, 1), (QUEUE, 1), (QUEUE + 20, 1.5), (CLOSE, 1.5), (END - 8, 0)])
    s.rig("wash", [{"id": "s", "bone": "o", "shape": shape({"d": s.wash(), "fill": solid(FLAT)})}])
    s.actor("wash", "wash", [{"t": 0, "x": 0, "y": 0, "opacity": 1, "ease": "hold"}, {"t": 4, "opacity": 0, "ease": "hold"}, {"t": END - 4, "opacity": 1}])
    s.beats = {"audition": (OPEN - 4, QUEUE - 2), **{k: (t - 3, t + d + 3) for k, t, d in CUES}, "sad": (CUES[-1][1] + 14, QUEUE - 2), "queue": (QUEUE + 14, CLOSE + 4)}
    s.best = CUES[1][1] + 14
    return s


def wait(id):
    at = QUEUE + 14
    return {"grandma": [{"type": "wave", "start": at}], "corgi": [{"type": "bark", "start": at + 10, "times": 2}], "robot": [{"type": "salute", "start": at + 16}], "tabby": [{"type": "sit", "start": 60}, {"type": "scratch", "start": at + 20}],
            "swordsman": [{"type": "draw", "start": at + 30}], "dalmatian": [{"type": "stretch", "start": at + 32}], "scientist": [{"type": "think", "start": at + 30}]}[id]
