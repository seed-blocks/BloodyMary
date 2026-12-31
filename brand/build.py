# /// script
# requires-python = ">=3.10"
# dependencies = ["skia-pathops", "fonttools", "brotli"]
# ///
"""Draws every logo file in this folder: `uv run brand/build.py` (needs rsvg-convert and magick).

All curves are written by hand below. Nothing is traced.
"""
import pathlib
import re
import subprocess

import pathops
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.svgLib.path import parse_path
from fontTools.ttLib import TTFont

HERE = pathlib.Path(__file__).resolve().parent
INK, RED, LEAF, BONE, PAPER = "#031a1a", "#eb3c30", "#2a8b83", "#fbe2b8", "#f5f7f4"


# --- paths -----------------------------------------------------------------

def move(d, k=1.0, x=0.0, y=0.0, flip=False):
    """The path scaled by k (and mirrored), then moved."""
    out, sx = [], -k if flip else k
    for command, numbers in re.findall(r"([MLCZ])([^MLCZ]*)", d):
        v = [float(n) for n in re.findall(r"-?[\d.]+", numbers)]
        pts = [f"{v[i] * sx + x:.1f} {v[i + 1] * k + y:.1f}" for i in range(0, len(v), 2)]
        out.append(command + " ".join(pts))
    return re.sub(r"\.0\b", "", "".join(out))


def bowl(cx, cy, r):
    """The lower half of a circle, closed along the lid."""
    c = r * 0.5523
    return (f"M{cx + r} {cy}C{cx + r} {cy + c} {cx + c} {cy + r} {cx} {cy + r}"
            f"C{cx - c} {cy + r} {cx - r} {cy + c} {cx - r} {cy}Z")


def oval(cx, cy, rx, ry):
    a, b = rx * 0.5523, ry * 0.5523
    return (f"M{cx} {cy - ry}C{cx + a} {cy - ry} {cx + rx} {cy - b} {cx + rx} {cy}"
            f"C{cx + rx} {cy + b} {cx + a} {cy + ry} {cx} {cy + ry}"
            f"C{cx - a} {cy + ry} {cx - rx} {cy + b} {cx - rx} {cy}"
            f"C{cx - rx} {cy - b} {cx - a} {cy - ry} {cx} {cy - ry}Z")


def path_from_lid(cx, y, r, down):
    """A pupil whose centre is `down` below the lid that covers its top."""
    c = r * 0.5523
    return (f"M{cx + r} {y}L{cx + r} {y + down}C{cx + r} {y + down + c} {cx + c} {y + down + r} {cx} {y + down + r}"
            f"C{cx - c} {y + down + r} {cx - r} {y + down + c} {cx - r} {y + down}L{cx - r} {y}Z")


# --- the tomato, in three optical sizes ------------------------------------
# Each is a list of (path, fill, width of the ink line or None, open line?).

MARK_LINE = 30
MARK_BODY = ("M610 318C802 318 955 470 955 668C955 836 838 962 700 997C662 1007 647 1022 647 1052"
             "C647 1074 650 1086 650 1108C650 1132 632 1148 610 1148C588 1148 570 1132 570 1108"
             "C570 1086 573 1074 573 1052C573 1022 558 1007 520 997C382 962 265 836 265 668"
             "C265 470 418 318 610 318Z")
MARK_LEAF = ("M727 157C690 196 676 250 684 302C760 262 860 268 922 312C880 314 836 334 812 360"
             "C890 384 960 460 988 545C930 490 870 456 792 441C804 466 806 494 796 516"
             "C770 478 724 440 675 418C636 458 622 516 632 570C572 546 541 480 545 412"
             "C490 434 440 480 406 527C399 494 402 466 416 437C360 440 306 456 253 481"
             "C274 404 350 344 459 333C432 306 404 294 373 290C430 252 510 252 573 289"
             "C586 218 648 158 727 157Z")


def mark():
    n = MARK_LINE
    parts = [(MARK_BODY, RED, n, False), (MARK_LEAF, LEAF, n, False)]
    for eye, pupil in ((458, 471), (762, 749)):
        parts += [(bowl(eye, 631, 100), BONE, n, False), (bowl(pupil, 631, 41), INK, None, False),
                  (f"M{eye - 118} 631L{eye + 118} 631", None, n, True)]
    return parts + [("M566 788L654 788", None, n, True)]


# The o of the wordmark: one lid for both eyes, six leaves, no drip.
O_LEAF = ("M-39 -210C-14 -213 14 -186 18 -169C44 -184 70 -184 91 -176C76 -172 62 -163 53 -150"
          "C68 -142 78 -130 81 -116C62 -121 44 -127 25 -129C28 -116 26 -104 21 -92"
          "C10 -101 0 -110 -5 -122C-23 -117 -40 -110 -53 -98C-54 -114 -49 -126 -40 -139"
          "C-56 -146 -74 -152 -91 -154C-68 -168 -42 -176 -18 -167C-20 -184 -28 -198 -39 -210Z")


def o_tomato():
    n = 15
    return [(oval(0, 0, 134, 138), RED, n, False), (O_LEAF, LEAF, 12, False),
            (bowl(-50, -33, 45), BONE, 12, False), (bowl(50, -33, 45), BONE, 12, False),
            (bowl(-46, -33, 19), INK, None, False), (bowl(46, -33, 19), INK, None, False),
            ("M-98 -33L98 -33", None, 13, True), ("M-20 50L20 50", None, 13, True)]


# 16 to 32 px, on a 32 grid: at 16 px lid and mouth fill whole rows of pixels.
SMALL_LEAF = ("M20.5 1.6C18.4 3 17.4 4.8 17.4 6.8C20.6 5.4 24.6 6 27.8 9.6C25 9.4 22.4 10 20.6 11"
              "C19 11.2 17.4 12 16 14C14.6 12 13 11.2 11.4 11C9.6 10 7 9.4 4.2 9.6C7 6 10.6 5.4 13.6 6.8"
              "C14.2 3.8 16.8 1.6 20.5 1.6Z")


def small():
    return [(oval(16, 18.4, 13, 12.6), RED, 2, False), (SMALL_LEAF, LEAF, 1.6, False),
            (bowl(10.4, 17, 5.2), BONE, None, False), (bowl(21.6, 17, 5.2), BONE, None, False),
            (bowl(11, 17, 3), INK, None, False), (bowl(21, 17, 3), INK, None, False),
            ("M5.6 17L26.4 17", None, 2, True), ("M13.6 25L18.4 25", None, 2, True)]


# The app icon is the tomato from very near: the whole square is his skin.
ICON_LEAF = ("M-60 -60L1084 -60L1084 330C1030 262 940 216 850 206C866 262 844 326 802 376C774 300 712 240 630 214"
             "C584 290 562 380 574 472C482 420 420 318 424 206C340 236 266 300 212 380C196 322 202 262 226 212"
             "C120 214 20 262 -60 340Z")


def close_up():
    n = 44
    parts = [("M0 0L1024 0L1024 1024L0 1024Z", RED, None, False), (ICON_LEAF, LEAF, n, False)]
    for eye, pupil in ((318, 340), (706, 684)):
        parts += [(bowl(eye, 560, 138), BONE, n, False), (bowl(pupil, 560, 60), INK, None, False),
                  (f"M{eye - 166} 560L{eye + 166} 560", None, n, True)]
    return parts + [("M436 794L588 794", None, n, True)]


# The link card: he looks down at the name.
CARD_LEAF = ("M-40 -40L1240 -40L1240 150C1170 106 1080 82 990 78C1002 112 986 146 950 176C920 128 850 90 760 78"
             "C716 116 676 164 664 214C586 184 528 130 520 74C430 82 340 120 284 178C264 146 262 110 278 76"
             "C160 74 40 106 -40 160Z")


def card():
    n = 20
    parts = [("M0 0L1200 0L1200 630L0 630Z", RED, None, False), (CARD_LEAF, LEAF, n, False)]
    for eye in (408, 792):
        parts += [(bowl(eye, 236, 84), BONE, n, False), (path_from_lid(eye, 236, 38, 16), INK, None, False),
                  (f"M{eye - 104} 236L{eye + 104} 236", None, n, True)]
    return parts


def place(parts, k=1.0, x=0.0, y=0.0, flip=False):
    return [(move(d, k, x, y, flip), fill, line and round(line * k, 2), is_open)
            for d, fill, line, is_open in parts]


# --- letters: capital 400 high on a baseline at 500, x-height 305 ----------

LETTERS = {
    "B": "M166 100C256 100 332 114 332 188C332 234 308 252 279 268C318 284 351 308 351 364"
         "C351 460 250 500 131 500C40 500 0 484 0 448C0 400 61 400 61 283C61 178 10 205 10 159"
         "C10 112 80 100 166 100Z"
         "M187 156C170 156 165 180 165 214C165 238 170 247 183 247C203 247 215 230 215 199C215 174 203 156 187 156Z"
         "M185 300C170 300 165 312 165 342C165 380 171 404 189 404C209 404 224 385 224 353C224 320 208 300 185 300Z",
    "l": "M105 88C134 88 148 101 148 130C148 157 127 203 127 304C127 424 161 409 161 447"
         "C161 484 130 500 69 500C25 500 0 492 0 459C0 420 39 412 39 276C39 172 7 191 7 154C7 112 62 88 105 88Z",
    "d": "M219 88C245 88 258 98 258 118C258 143 230 178 230 273C230 392 267 380 267 415"
         "C267 455 215 496 188 496C163 496 158 470 156 446C138 476 110 502 75 502C25 502 0 432 0 352"
         "C0 262 48 200 105 200C118 200 130 203 140 209C140 174 116 174 116 148C116 113 181 88 219 88Z"
         "M123 264C107 264 95 294 95 327C95 355 103 372 119 372C133 372 143 350 143 315C143 285 138 264 123 264Z",
    "y": "M118 195C158 195 176 209 176 227C176 246 164 250 164 274C164 296 178 325 190 325"
         "C201 325 210 305 210 278C210 253 195 249 195 231C195 207 225 195 255 195C290 195 309 207 309 229"
         "C309 242 303 251 294 265C213 391 227 604 85 604C33 604 0 576 0 532C0 494 28 468 61 468"
         "C104 468 87 508 112 508C126 508 136 492 136 470C136 452 84 311 61 277C48 258 33 262 33 242"
         "C33 212 66 195 118 195Z",
    "M": "M108 100C166 100 172 130 184 172C195 210 197 244 207 244C218 244 230 240 250 181C265 134 275 100 340 100"
         "C380 100 409 110 409 143C409 175 379 174 379 256C379 415 418 405 418 456C418 486 385 500 324 500"
         "C275 500 254 488 254 459C254 420 295 412 295 333C295 316 293 306 286 306C278 306 272 319 260 352"
         "C235 422 229 447 206 447C183 447 178 417 152 347C141 317 138 311 131 311C124 311 122 322 122 346"
         "C122 416 155 415 155 455C155 487 120 500 71 500C22 500 0 490 0 458C0 410 58 395 58 247"
         "C58 176 28 186 28 150C28 120 55 100 108 100Z",
    "a": "M126 195C190 195 214 215 214 261C214 280 211 306 211 331C211 395 239 380 239 419"
         "C239 455 205 500 174 500C148 500 141 480 135 461C118 482 98 502 67 502C22 502 0 460 0 412"
         "C0 335 50 325 86 314C107 308 125 302 125 275C125 260 120 251 111 251C97 251 98 262 93 273"
         "C83 298 70 308 51 308C26 308 14 290 14 268C14 222 70 195 126 195Z"
         "M118 349C107 349 90 368 90 386C90 397 95 407 105 407C117 407 124 392 124 364C124 353 123 349 118 349Z",
    "r": "M78 195C103 195 108 214 111 232C122 214 138 197 163 197C200 197 215 235 215 273C215 316 192 339 165 339"
         "C140 339 137 322 132 308C128 296 125 290 119 290C111 290 108 300 108 323C108 400 150 410 150 452"
         "C150 485 115 500 63 500C22 500 0 490 0 464C0 425 30 417 30 338C30 268 1 288 1 255C1 220 45 195 78 195Z",
}
DROP = ("M16 560L16 580C16 605 0 625 0 650C0 666 10 676 24 676C38 676 48 666 48 650"
        "C48 625 32 605 32 580L32 560Z")
GAP, WORD_GAP = 9, 34


def path(d):
    p = pathops.Path()
    parse_path(d, p.getPen(glyphSet=None))
    return p


def samples(d, n=14):
    pts, at = [], (0, 0)
    for command, numbers in re.findall(r"([MLCZ])([^MLCZ]*)", d):
        v = [float(x) for x in re.findall(r"-?[\d.]+", numbers)]
        q = list(zip(v[::2], v[1::2]))
        for i in range(0, len(q), 3 if command == "C" else 1):
            if command == "C":
                a, b, c = q[i:i + 3]
                for j in range(1, n + 1):
                    t = j / n
                    w = ((1 - t) ** 3, 3 * (1 - t) ** 2 * t, 3 * (1 - t) * t * t, t ** 3)
                    pts.append(tuple(sum(k * p[m] for k, p in zip(w, (at, a, b, c))) for m in (0, 1)))
                at = c
            else:
                at = q[i]
                pts.append(at)
    return pts


def kern(left, right, gap):
    """How far right the second outline goes so that the two are `gap` apart at their nearest."""
    a, b = samples(left), samples(right)
    lo, hi = -400.0, 900.0
    near = lambda x: min((p[0] - q[0] - x) ** 2 + (p[1] - q[1]) ** 2 for p in a for q in b) ** 0.5
    right_most = max(p[0] for p in a) - min(q[0] for q in b) + gap
    x = right_most
    while near(x - 1) > gap and x > lo:
        x -= 1
    return x


def wordmark():
    """The letters as one path each, the two tomatoes, and the drop."""
    letters, x = [], 0.0
    rim = lambda cx: oval(cx, 357, 141.5, 145.5)
    letters.append(LETTERS["B"])
    letters.append(move(LETTERS["l"], x=kern(letters[-1], LETTERS["l"], GAP)))
    o1 = kern(letters[-1], rim(0), GAP)
    o2 = o1 + 268  # they share one line where they meet
    letters.append(move(LETTERS["d"], x=kern(rim(o2), LETTERS["d"], GAP)))
    y1 = kern(letters[-1], LETTERS["y"], GAP)
    letters.append(move(LETTERS["y"], x=y1))
    for name, gap in zip("Mary", (WORD_GAP, GAP, GAP, GAP)):
        letters.append(move(LETTERS[name], x=kern(letters[-1], LETTERS[name], gap)))
    right = max(p[0] for p in samples(letters[-1]))
    tomatoes = place(o_tomato(), x=o1, y=357) + place(o_tomato(), x=o2, y=357, flip=True)
    return letters, tomatoes, move(DROP, x=y1 + 4), right


# --- writing ---------------------------------------------------------------

def draw(parts, line=INK):
    out = []
    for d, fill, width, is_open in parts:
        stroke = (f' stroke="{line}" stroke-width="{width:g}" stroke-linejoin="round"'
                  + (' stroke-linecap="round"' if is_open else "")) if width else ""
        out.append(f'<path fill="{fill or "none"}"{stroke} d="{d}"/>')
    return "\n".join(out)


def stroked(d, width):
    p = path(d)
    p.stroke(width, pathops.LineCap.ROUND_CAP, pathops.LineJoin.ROUND_JOIN, 4)
    p.convertConicsToQuads(0.02)
    return p


def join(a, b):
    return pathops.op(a, b, pathops.PathOp.UNION)


def cut(a, b):
    return pathops.op(a, b, pathops.PathOp.DIFFERENCE)


def regions(parts):
    """What is colour and what is line, as seen: later parts cover earlier ones."""
    colour, line, leaf = pathops.Path(), pathops.Path(), pathops.Path()
    for d, fill, width, is_open in parts:
        if fill and not is_open:
            area = path(d)
            if fill == INK:
                line, colour = join(line, area), cut(colour, area)
            else:
                colour, line = join(colour, area), cut(line, area)
                leaf = join(leaf, area) if fill == LEAF else cut(leaf, area)
        if width:
            band = stroked(d, width)
            line, colour, leaf = join(line, band), cut(colour, band), cut(leaf, band)
    return colour, line, leaf


def d_of(p, digits=1):
    pen = SVGPathPen(None, ntos=lambda v: f"{v:.{digits}f}".rstrip("0").rstrip("."))
    p.draw(pen)
    return pen.getCommands()


def single(parts, colour, positive, digits=1):
    """One colour. `positive` is for light grounds: lines and leaves are solid.
    Otherwise it is for dark ones: the skin is solid and the lines are holes, so the eyes stay light."""
    skin, line, leaf = regions(parts)
    return f'<path fill="{colour}" fill-rule="evenodd" d="{d_of(join(line, leaf) if positive else skin, digits)}"/>'


def svg(name, box, body, title="BloodyMary"):
    text = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{box}" role="img" aria-label="{title}">\n'
            f"<title>{title}</title>\n{body}\n</svg>\n")
    (HERE / name).write_text(text)


def group(body, k, x, y):
    return f'<g transform="translate({x:g} {y:g}) scale({k:g})">\n{body}\n</g>'


def text_path(text, size, x, y, colour, font):
    f = TTFont(font)
    glyphs, names, at = f.getGlyphSet(), f.getBestCmap(), x
    k, pen = size / f["head"].unitsPerEm, SVGPathPen(None, ntos=lambda v: f"{v:.1f}")
    for c in text:
        g = glyphs[names[ord(c)]]
        g.draw(TransformPen(pen, (k, 0, 0, -k, at, y)))
        at += g.width * k
    return f'<path fill="{colour}" d="{pen.getCommands()}"/>', at - x


def main():
    big = place(mark(), 0.47, 256 - 610 * 0.47, 256 - 651 * 0.47)
    svg("mark.svg", "0 0 512 512", draw(big))
    svg("mark-ink.svg", "0 0 512 512", single(big, INK, True))
    svg("mark-bone.svg", "0 0 512 512", single(big, BONE, False))
    tiny = small()
    svg("mark-small.svg", "0 0 32 32", draw(tiny))
    svg("mark-small-ink.svg", "0 0 32 32", single(tiny, INK, True, 2))
    svg("mark-small-bone.svg", "0 0 32 32", single(tiny, BONE, False, 2))
    svg("favicon.svg", "0 0 32 32", draw(tiny))

    letters, tomatoes, drop, right = wordmark()
    box = f"0 0 {right + 40:.0f} 620"
    words = lambda c: f'<path fill="{c}" fill-rule="evenodd" d="{"".join(letters)}"/>'
    put = lambda body: group(body, 1, 20, -70)
    colour = lambda c, fall=RED: f'{draw(tomatoes)}\n<path fill="{fall}" d="{drop}"/>\n{words(c)}'
    svg("wordmark.svg", box, put(colour(INK)))
    svg("wordmark-dark.svg", box, put(colour(BONE)))
    svg("wordmark-on-red.svg", box, put(colour(INK, INK)))
    flat = lambda c, light: f'{single(tomatoes, c, light)}\n<path fill="{c}" d="{drop}"/>\n{words(c)}'
    svg("wordmark-ink.svg", box, put(flat(INK, True)))
    svg("wordmark-bone.svg", box, put(flat(BONE, False)))

    # Lockups. The mark is as wide as three letters; the gap is half of its width.
    whole = place(mark(), 1, 0, 0)
    for suffix, c, fall in (("", INK, RED), ("-dark", BONE, RED), ("-on-red", INK, INK)):
        body = group(draw(whole), 0.86, -190, -258) + "\n" + group(colour(c, fall), 1, 812, 20)
        svg(f"lockup-horizontal{suffix}.svg", f"0 -160 {right + 850:.0f} 930", body)
        body = group(draw(whole), 1.1, right / 2 - 610 * 1.1, -153) + "\n" + group(colour(c, fall), 1, 0, 1140)
        svg(f"lockup-stacked{suffix}.svg", f"-20 -20 {right + 40:.0f} 1860", body)

    svg("icon.svg", "0 0 1024 1024", draw(close_up()))
    k = 880 / right
    line = "Animation for AI agents. He has notes."
    font = HERE.parent / "site/fonts/sansita-black.woff2"
    _, wide = text_path(line, 36, 0, 0, INK, font)
    words_line, _ = text_path(line, 36, 600 - wide / 2, 596, INK, font)
    svg("card.svg", "0 0 1200 630", "\n".join([draw(card()), group(colour(INK, INK), k, 160, 354 - 88 * k), words_line]))
    pngs()


def pngs():
    out = HERE / "png"
    out.mkdir(exist_ok=True)
    jobs = {"mark": (256, 512, 1024), "mark-ink": (1024,), "mark-bone": (1024,), "mark-small": (16, 24, 32, 48),
            "wordmark": (600, 1200, 2400), "wordmark-dark": (600, 1200, 2400), "wordmark-on-red": (1200, 2400), "wordmark-ink": (2400,),
            "wordmark-bone": (2400,), "lockup-horizontal": (1600,), "lockup-horizontal-dark": (1600,), "lockup-horizontal-on-red": (1600,),
            "lockup-stacked": (1200,), "lockup-stacked-dark": (1200,),
            "lockup-stacked-on-red": (1200,), "icon": (180, 192, 512, 1024), "card": (1200,)}
    for name, widths in jobs.items():
        for w in widths:
            subprocess.run(["rsvg-convert", "-w", str(w), HERE / f"{name}.svg", "-o", out / f"{name}-{w}.png"], check=True)
    subprocess.run(["magick", *(out / f"mark-small-{w}.png" for w in (16, 32, 48)), HERE / "favicon.ico"], check=True)


if __name__ == "__main__":
    main()
