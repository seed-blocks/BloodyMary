"""Act 2. The red of the horse draws together until it is the screen on which the page shows the film."""

from common import FLAT, Stage, shape, solid

OPEN, SHOW, END = 26, 32, 92


def screen(s):
    """Where the film stands: left, top, width, height. styles/page.css has the same numbers."""
    return s.at((74, 190, 1152, 648), (84, 250, 612, 1088))


def sheet(s):
    """The red screen, as a path."""
    x, y, w, h = screen(s)
    r = 6
    return f"M{x + r} {y}H{x + w - r}Q{x + w} {y} {x + w} {y + r}V{y + h - r}Q{x + w} {y + h} {x + w - r} {y + h}H{x + r}Q{x} {y + h} {x} {y + h - r}V{y + r}Q{x} {y} {x + r} {y}Z"


def build(tall):
    s = Stage("film", tall, END + 1)
    s.layer("ink")
    s.rigs.append({"id": "red", "bones": [{"id": "o"}], "slots": [{"id": "body", "bone": "o", "attachment": "wash"}],
                   "skins": [{"id": "default", "parts": [{"slot": "body", "name": n, "shape": shape({"d": d, "fill": solid(FLAT)})} for n, d in (("wash", s.wash()), ("screen", sheet(s)))]}]})
    s.actor("red", "ink", [{"t": 0, "x": 0, "y": 0, "slots": {"body": {"morph": {"to": "screen", "at": 0}}}}, {"t": 4, "ease": "inout", "slots": {"body": {"morph": {"at": 0}}}}, {"t": OPEN, "slots": {"body": {"morph": {"at": 1}}}}])
    s.beats = {"title": (OPEN - 6, END - 6), "screen": (SHOW, END - 8)}
    s.best = END
    return s
