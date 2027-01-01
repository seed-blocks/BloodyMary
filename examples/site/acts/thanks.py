"""Act 10. The line that is left becomes a voice, and thanks the people who lend it. The critic has stayed to the end."""

import array
import math
import wave

from agents import ground
from common import DEMO, FLAT, INK, Stage, shape, solid, stroke

SPEAK, DONE, COME, SAY, END = 6, 64, 58, 78, 124


def voice(points):
    """How loud a real line of the film is, from its first word to its last, in so many steps."""
    path = max((DEMO / ".bm/voice").glob("*.wav"), key=lambda p: (p.stat().st_size, p.name))
    with wave.open(str(path)) as w:
        n, data = w.getnchannels(), array.array("h", w.readframes(w.getnframes()))
    data = data[::n]
    loud = [i for i, v in enumerate(data) if abs(v) > 600]
    data = data[loud[0]:loud[-1]]
    step = len(data) // points
    rms = [math.sqrt(sum(v * v for v in data[i * step:(i + 1) * step:4]) / (step / 4)) for i in range(points)]
    top = max(rms)
    return [(v / top) ** .8 for v in rms]


def build(tall):
    s = Stage("thanks", tall, END + 1)
    at = s.at
    s.layer("line"), s.layer("front"), s.layer("type")
    y, high = ground(s), at(170, 130)
    loud = voice(at(110, 62))
    gap = s.W / (len(loud) + 1)
    d, last, long = f"M0 {y}", (0, y), [0]
    for i, v in enumerate(loud):
        x, up = gap * (i + 1), max(3, high * v)
        for a, b in ((x - gap * .25, y - up), (x + gap * .25, y + up)):
            d += f"L{a:.1f} {b:.1f}"
            long.append(long[-1] + math.dist(last, (a, b)))
            last = (a, b)
    long.append(long[-1] + math.dist(last, (s.W, y)))
    d += f"L{s.W} {y}"
    s.rig("voice", [{"id": "still", "bone": "o", "shape": shape(stroke(f"M0 {y}H{s.W}", FLAT, 5))}, {"id": "loud", "bone": "o", "shape": shape(stroke(d, FLAT, 5))}])
    keys = [{"t": 0, "x": 0, "y": 0, "slots": {"still": {"trim": {"from": 0}}, "loud": {"trim": {"to": 0}}}}]
    for i in range(0, DONE - SPEAK + 1, 2):
        u = i / (DONE - SPEAK)
        k = u * (len(long) - 1)
        a, r = int(k), k - int(k)
        done = (long[a] + (long[min(a + 1, len(long) - 1)] - long[a]) * r) / long[-1]
        keys.append({"t": SPEAK + i, "slots": {"still": {"trim": {"from": round(u, 5)}}, "loud": {"trim": {"to": round(done, 5)}}}})
    s.actor("voice", "line", keys)
    tx, ty, ts = at((1370, 960, .8), (610, 1370, .7))
    s.tomato(tx, ty, ts, [(0, "open"), (SAY - 8, "shut"), (SAY - 3, "open"), (SAY + 30, "shut")])
    for a in s.actors[-2:]:
        k0 = {k: v for k, v in a["keys"][0].items() if k in "xy"}
        off = {"x": k0["x"] + at(420, 380), "y": k0["y"]}
        a["keys"] = sorted([{"t": 0, **off}, {"t": COME, **off, "ease": "out"}, {"t": COME + 16, **k0}, *a["keys"][1:]], key=lambda k: k["t"])
    s.font()
    size, x0, y0 = at((74, 700, 880), (62, 54, 1130))
    for i, words in enumerate(("I have seen it.", "Twice.")):
        when = SAY + 18 * i
        s.rig(f"say{i}", [{"id": "s", "bone": "o", "shape": {"type": "text", "asset": "display", "text": words, "size": size, "align": "left", "fill": solid(FLAT if i else INK), "animate": {"by": "char", "in": {"from": {"y": -size * 1.4, "rotation": -24, "opacity": 0}, "ease": "bounce", "each": 1, "duration": 12}, "start": when, "end": END + 60}}}])
        s.actor(f"say{i}", "type", [{"t": 0, "x": x0, "y": y0 + i * size}])
    s.beats = {"thanks": (4, END)}
    s.best = END
    return s
