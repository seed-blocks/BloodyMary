# Text, charts, shapes and solids

Read this for everything that is not a character: text, charts, logos, self-drawing lines, morphs, solids, copies, mattes and brushes.

Contents: [Where to start](#where-to-start) · [Animated text](#animated-text) · [Lines that draw themselves](#lines-that-draw-themselves) · [Morphing shapes](#morphing-shapes) · [Solids](#solids) · [Repeating things](#repeating-things) · [Mattes](#mattes)

## Where to start

| I want | Take |
|---|---|
| a headline, now | `words` with `title`, `plain`, `party` or `shout` |
| type with its own font, place and motion | a rig with one bone, one slot and a `text` |
| bars for a story of 3 to 8 numbers | `chart`; it names the first and the last value |
| a number on every bar, single colours, a line chart | strokes with `trim` (`recipes/chart_bars.json`) |
| one large number | `count` |
| a logo | its paths as a `shape`; a `morph` or a `trim` to bring it in (`recipes/logo.json`) |
| a phone, a card, a box | a `solid` with a small `depth`; flat art on a bone before its front (`recipes/product.json`) |
| a pattern, confetti in order, a wave | `repeat` |

### Readable text

| | 1920x1080 | 1080x1920 | 1080x1080 |
|---|---|---|---|
| headline, up to 4 words a line | 130 to 230 px | 110 to 190 px | 110 to 170 px |
| second line | 60 to 90 px | 60 to 80 px | 56 to 76 px |
| the smallest | 36 px | 44 px | 40 px |

The sizes are *our preference*, tried in the recipes. The limits are measured: critique reports letters under 1.6% of the frame's height, a contrast under 3 to 1, and texts that stand shorter than **0.25 s plus 1 s for each 25 characters**, counted from when all letters are there. So 3 words need about 1 s, a line of 50 characters 2.25 s.

- `lib:poster` at size 230 is about 97 px wide for each letter, spaces counted; `lib:sans` at 120 about 72. Check with one still.
- **In:** `by` `char` for up to 3 words, `word` for a sentence, `line` for a list. `each` 1 to 1.5 for letters, 3 for words, 8 to 10 for lines, `duration` 14, `expo`, `mask` true, `from` `y` about the size of the text.
- **Out before in.** The old words leave (`end`) 2 to 4 ticks before the new ones start. Two texts at one place read as "ot 9 seconds?".
- **One idea at a time**, one accent colour, for one word.
- Text hangs on its baseline at the bone. Without `x, y` the art of `align` `center` is centred across, not down.

### A promo

What hurts, the product doing its one thing, the name. The product is on screen, with its real words in it, for a third of the time or more. One picture carries the idea through the cut into the logo. Names are written as your user writes them, capitals too. No word stands longer than 1.5 s without something moving. The name is held for 1.5 to 2 s.

### A chart

1. One headline for each part of the story, one colour for the point that matters, one for the rest.
2. A `beat` for every turn; bars 5 to 9 ticks apart, each growing for about 20 with `expo`.
3. True numbers only: let the number fade in when the bar has landed. A counter that runs while the bar grows shows false values for a moment.
4. Heights by one scale from zero; check two bars against the data.
5. The last frame is the one people photograph: it still says why the line fell and rose.
6. The camera stays out of it: at most a push to 1.05.

A bar of your own is a thick stroke that draws itself, on a bone with `"angle": -90`:

<!-- try {"duration":60,"canvas":{"width":1280,"height":720},"layers":[{"id":"m"}],"rigs":[{"id":"r","palette":{"bar":"#4cc9f0"},"bones":[{"id":"b","angle":-90}],"slots":[{"id":"jan","bone":"b","attachment":"bar"}],"skins":[{"id":"default","parts":[@]}]}],"actors":[{"id":"a","rig":"r","layer":"m","keys":[{"t":0,"x":300,"y":600}]}]} -->
```json
{"slot": "jan", "name": "bar", "shape": {"type": "shape", "parts": [{"d": "M0 0 H240", "stroke": {"type": "solid", "color": "$bar"}, "stroke_width": 130, "cap": "butt"}]}}
```

Key `trim` from `{"to": 0}` to `{"to": 1}`. A `capsule` with square ends grows past its bone by half its width: not for bars.

### Brushes

For a line that should look made by hand: an underline, an arrow, a signature, a scribbled shadow. Tips: `round` for ink, `chalk` for a blackboard, `bristle` for paint, `sponge` for clouds and moss. Points are `[x, y, pressure]`; let the pressure rise and fall (0.2, 1, 0.3), and set `taper_in` 10 to 30 and `taper_out` 30 to 80, or the ends look cut off. `size` is 1 to 3% of the frame's height. `spacing` stays as it is; larger leaves dots. `texture` 0.3 to 0.6 with the grain `paper` or `canvas` on light grounds. `stabilization` 0.2 to 0.5 calms points that you guessed. To let it draw itself, use a `shape` with a stroke and `trim` instead: a brush has no `trim`. Pressure runs from 0 to 1. Corners come out round: a letter with sharp ones needs a stroke for each line. `chalk` over 40 px shows as stripes: use `round` for wide letters and chalk for thin ones.

### Which solid to use

`box` for phones, cards, books and packs; `prism` for thick letters and logos (`depth` a quarter of the `size`); `cylinder` for cans, coins and wheels; `sphere` for balls and planets; `lathe` for bottles, vases and lamps; `mesh` only for a file that you already have. `shine` 0.2 to 0.4 for plastic, 0.6 and more for metal. Turn by 15 to 40 degrees of `yaw`: from the front a solid looks flat.

## Animated text

`text` also takes `tracking` (pixels between letters), `leading` (a multiple of the line distance), `width` (where words wrap) and `spans`, which give some of the words another `fill`, `stroke`, font (`asset`) or `scale`. A span names its words by `match`, or its characters by `from` and `to`.

<!-- try {"canvas":{"width":1920,"height":1080},"duration":110,"assets":[{"id":"display","type":"font","path":"lib:poster"},{"id":"font","type":"font","path":"lib:poster"}],"layers":[{"id":"main"}],"rigs":[{"id":"r","bones":[{"id":"b","length":50}],"slots":[{"id":"s","bone":"b","shape":@}]}],"actors":[{"id":"a","rig":"r","layer":"main","keys":[{"t":0,"x":300,"y":600}]}]} -->
<!-- clip: The words MOVE EVERY LETTER rise letter by letter from behind an edge and leave upward. -->
```json
{"type": "text", "asset": "display", "text": "MOVE EVERY LETTER", "size": 180, "fill": {"type": "solid", "color": "#ffffff"},
 "spans": [{"match": "EVERY", "fill": {"type": "solid", "color": "#ff5533"}}],
 "animate": {"by": "char", "mask": true, "start": 10, "end": 90,
   "in": {"from": {"y": 200}, "ease": "expo", "each": 1.2, "duration": 18},
   "out": {"to": {"y": -200}, "ease": "expo_in"}}}
```

- **`animate`** moves a text `by` `char`, `word` or `line`. Each piece sets off `each` ticks after the one before it, in the `order` `forward`, `backward`, `center` or `random`. `from` and `to` say how far away it is: `x, y, rotation, scale, blur` and `opacity`, which is 0 unless you say otherwise. Nothing shows before `start`; from `end` on all of it is gone. `mask` cuts each line at its own height, so that letters rise from behind an edge.
- **`count`** stands in place of `text`: `{"from": 0, "to": 1284.5, "decimals": 1, "group": ",", "prefix": "$", "suffix": "M", "start": 0, "duration": 60, "ease": "expo"}`.
- **`type_on`** types a text with a caret: `{"start": 6, "each": 1.5}`. `color` colours the caret, `blink` sets its beat, and `"caret": false` leaves it out.

Their ticks are those of the scene.

## Lines that draw themselves

A stroked part of a `shape` can have a `dash`, as in `[12, 8]` for dash and gap, and a `trim`: the window `from`, `to` (0 to 1 by length) and `offset` of the line that shows. Keys move the slot's own window, on capsules, rings and stroked text too:

<!-- try {"canvas":{"width":1920,"height":1080},"duration":400,"layers":[{"id":"main"}],"rigs":[{"id":"r","bones":[{"id":"b","length":50}],"slots":[{"id":"route","bone":"b","attachment":"a"}],"skins":[{"id":"default","parts":[{"slot":"route","name":"a","shape":{"type":"shape","parts":[{"d":"M0 0 H90 V90","stroke":{"type":"solid","color":"#ffffff"},"stroke_width":4,"dash":[9,9]}]}}]}]}],"actors":[{"id":"a","rig":"r","layer":"main","keys":@}]} -->
```json
[
  {"t": 0, "ease": "inout", "slots": {"route": {"trim": {"to": 0}}}},
  {"t": 30, "slots": {"route": {"trim": {"to": 1}, "dash_offset": -80}}}
]
```

Subpaths are drawn one after the other, or all at once with `"trim": {"each": true}` on the part. The letters of a text are always drawn at once.

## Morphing shapes

A slot can turn its `shape` into any other of its shapes, or a text at rest into another text. Give the shapes names in the skin `default` and key `morph`:

<!-- try {"canvas":{"width":1920,"height":1080},"duration":400,"layers":[{"id":"main"}],"rigs":[{"id":"r","bones":[{"id":"b","length":50}],"slots":[{"id":"icon","bone":"b","attachment":"a"}],"skins":[{"id":"default","parts":[{"slot":"icon","name":"a","shape":{"type":"shape","parts":[{"d":"M0 0 H90 V90","stroke":{"type":"solid","color":"#ffffff"},"stroke_width":4,"dash":[9,9]}]}},{"slot":"icon","name":"star","shape":{"type":"shape","parts":[{"d":"M0 0 H90 V90","stroke":{"type":"solid","color":"#ffffff"},"stroke_width":4,"dash":[9,9]}]}},{"slot":"icon","name":"heart","shape":{"type":"shape","parts":[{"d":"M0 0 H90 V90","stroke":{"type":"solid","color":"#ffffff"},"stroke_width":4,"dash":[9,9]}]}}]}]}],"actors":[{"id":"a","rig":"r","layer":"main","keys":@}]} -->
```json
[
  {"t": 10, "ease": "inout", "slots": {"icon": {"morph": {"to": "star"}}}},
  {"t": 34, "slots": {"icon": {"morph": {"at": 1}}}},
  {"t": 60, "ease": "inout", "slots": {"icon": {"morph": {"to": "heart"}}}},
  {"t": 84, "slots": {"icon": {"morph": {"at": 1}}}}
]
```

`to` starts the way at 0, from where the last one ended; `at` 1 is the new shape itself. Outlines, fills, gradients and line widths blend. Contours without a partner grow from a point or shrink to one. Parts are paired in their order, so draw both shapes with the same layers.

## Solids

A `solid` stands around the start of its bone and turns with the bone's `yaw`, `pitch` and `angle`. Give the rig a `perspective` to see it in depth.

<!-- try {"canvas":{"width":1920,"height":1080},"duration":400,"assets":[{"id":"display","type":"font","path":"lib:poster"},{"id":"font","type":"font","path":"lib:poster"}],"layers":[{"id":"main"}],"rigs":[{"id":"r","bones":[{"id":"b","length":50}],"slots":[{"id":"s","bone":"b","shape":@}]}],"actors":[{"id":"a","rig":"r","layer":"main","keys":[{"t":0,"x":300,"y":300}]}]} -->
```json
{"type": "solid", "form": {"type": "prism", "text": "SOLID", "asset": "display", "size": 300, "depth": 90},
 "fill": {"type": "solid", "color": "#c2410c"}, "front": {"type": "solid", "color": "#ffd166"}, "shine": 0.3}
```

- **`form`** is `box` (`width, height, depth`), `prism` (a path `d` or a `text` with its font, and a `depth`), `cylinder` (`radius, height`), `sphere` (`radius`), `lathe` (a `profile` of `[distance from the axis, y]`) or `mesh` (`vertices` and `faces`, whose corners run clockwise as seen from outside). Round forms stand upright on the y axis and take `sides`.
- `fill` paints every face; `front`, `side` and `back` can differ. `picture` lays an image over the front of a box or prism, for phones and cards. `edge` draws the edges.
- For all solids together, count each face edge once and each drawn outline twice, including copies. This count times 16 times the output height must fit 500 million crossings per frame, also with `--size`. Spheres count crossings along their rings and meridians. Without perspective, at most three box faces show, and only one box or sphere face can cover any point.
- Where faces can overlap, a translucent gradient lets the faces behind it show. Allow 16 samples per output pixel for each face that can have one, up to 2 billion samples per frame, also with `--size`. A smooth face can turn a flat colour into a gradient in the light. Palette entries count as possibly translucent. A sphere shows just one front surface even at the camera's near limit, so it needs no overlap allowance. Neither does a box without perspective.
- One `light` shines on all solids of the scene: `"light": {"yaw": -30, "pitch": 35, "color": "#ffffff", "ambient": 0.5}`. `yaw` moves it to the right and `pitch` up. Without a `color` it is white, or has the colour of the `look`.
- `"facing": "front"` on a slot shows it only while its bone turns that side to the viewer. Put flat art on both sides of a card that way, on bones moved out by their `z`.

## Repeating things

`repeat` on an actor or a slot draws it `count` times, without more actors. Each copy is `x, y` farther than the one before it, turned by `rotation`, `scale` times as large and `opacity` times as strong.

<!-- try {"canvas":{"width":1920,"height":1080},"duration":400,"layers":[{"id":"main"}],"rigs":[{"id":"dot","bones":[{"id":"b","length":50}],"slots":[{"id":"s","bone":"b","shape":{"type":"shape","parts":[{"d":"M0 0 H90 V90 H0 Z","fill":{"type":"solid","color":"#ffffff"}}]}}]}],"actors":[@]} -->
```json
{"id": "dots", "rig": "dot", "layer": "main", "repeat": {
  "count": 24, "x": 60, "rows": {"count": 12, "y": 60, "delay": 1.5},
  "center": true, "delay": 1.5, "order": "center"}}
```

`delay` is the number of ticks by which each copy trails the one before it, so one set of keys becomes a wave; `order` starts it `forward`, `backward`, from the `center` or at `random`. `rotation` and `radius` make a ring. Copies of an actor stand on the canvas, around its own place. Copies of a slot stand along and across its bone, and only what moves the slot itself trails. What hangs on an actor is copied when it is tucked `under` a slot. Its trails, and a matte that hangs on the same actor, go along.

`bm check` refuses a scene when its copies, dashes, mattes and liquids could add more than 3 million drawing steps to a frame, and names what adds the most. Copies multiply: those of a slot count in every copy of its actor, and in every echo.

## Mattes

`"matte": {"by": "title"}` shows a thing only where another of its kind is, and hides that other. A slot takes a slot of its rig, an actor an actor, and a layer a whole layer: put a moving scene on one layer, a text on another, and the text is filled with the scene. `mode` is `alpha` (where the matte is), `luma` (as bright as it is, for soft wipes with a gradient) or `invert` (where it is not). Whatever moves the matte wipes the picture. A matte cannot have a matte of its own, and the look of the scene leaves it unlit, so that no shadow or outline adds to it.
