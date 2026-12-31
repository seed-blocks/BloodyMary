# Writing scenes for `bm`

A scene is one JSON file. `bm` checks it, tells you where everything is, and renders it. You never need a window.

```sh
bm new humanoid -o scene.json          # a character with a walk, faces and two skins
bm check scene.json --json             # every problem, each with a JSON pointer and a hint
bm pose scene.json --frame 12          # where bones, slots and IK ended up, in canvas pixels
bm render scene.json -o sheet.png --sheet 6x4   # 24 moments in one picture
bm render scene.json -o out.mp4
```

Work in that order: **check, pose, sheet, render**. `bm schema` prints the full JSON Schema.

Units are pixels, degrees and ticks (one tick is one frame). x points right, y points **down**, angle 0 points right, and positive angles turn clockwise. Unknown fields are errors.

## The smallest scene

```json
{
  "canvas": {"width": 320, "height": 240, "fps": 24},
  "duration": 24,
  "layers": [{"id": "main"}],
  "rigs": [{
    "id": "arm",
    "bones": [
      {"id": "upper", "length": 60},
      {"id": "lower", "parent": "upper", "length": 50}
    ],
    "slots": [
      {"id": "upper", "bone": "upper", "attachment": "skin"},
      {"id": "lower", "bone": "lower", "attachment": "skin"}
    ],
    "skins": [{"id": "default", "parts": [
      {"slot": "upper", "name": "skin", "shape": {"type": "capsule", "width": 16, "color": "#3355aa"}},
      {"slot": "lower", "name": "skin", "shape": {"type": "capsule", "width": 12, "color": "#5588dd"}}
    ]}]
  }],
  "actors": [{"id": "a", "rig": "arm", "layer": "main", "keys": [
    {"t": 0, "x": 100, "y": 120, "ease": "inout"},
    {"t": 23, "bones": {"lower": {"angle": -90}}}
  ]}]
}
```

A `background` paint on the canvas is optional. Without one, WebM, PNG, APNG and GIF are transparent.

## Rigs

A **rig** is a reusable character. An **actor** is one use of it in the scene.

- **Bones** are a flat list with parent names. A bone starts at its parent's tip, moved by `x, y, z` in the parent's own direction, and its `angle` counts from the parent's direction. A bone with no parent starts at the actor's origin.
- **Slots** hang on bones and set the drawing order: first is at the back. `z` moves a slot up or down at any time.
- **Skins** say what each slot can show, by name. The skin `default` must hold **every name that can be selected**. To show nothing by default, give the name a `shape` with empty `parts`.
- **Expressions** swap several attachments at once and can add bone offsets, for example a dropped jaw.
- **`limit`** keeps a bone's angle in a range. **`stretch`** lets a bone change length, as multiples of its own. Without it a bone's length is fixed, even if a key asks for another.
- **`ik`** bends a chain toward a target. `tip` is its last bone, `length` its bone count, `bend` its side (-1, 0 or 1), and `foot` a child bone that takes the target's rotation. Limits and lengths win over reaching the target; `bm pose` reports what is left as `error`.
- **`locks`** hold a bone's direction whatever its parents do. **`connectors`** stretch a bone between two other tips, in list order.
- **`poses`** are named sets of bone values. **`clips`** are reusable animations.
- **`palette`** names colours. Parts write `"$skin"`, and each actor can change it.

### What a slot can show

Local x runs along the bone from its start; y is to its right-hand side as you look along it.

| `type` | Use |
|---|---|
| `capsule` | a line as wide as `width`, along the bone and its bend |
| `disc` | a circle with the bone as its diameter: `fill`, `ring` or `white` |
| `shape` | SVG paths with fills, gradients and strokes |
| `sprite` | an image or a `region` of one, with a pivot |
| `span` | an image with two of its pixels pinned to the bone's ends |
| `mesh` | an image or paint on triangles, weighted over up to 4 bones a vertex, drawn in the rig's rest pose |
| `polygon` | a filled outline through bone tips (`"root"` is the actor's origin) |
| `text` | text from a TrueType font asset, which can also move, count or type itself |
| `brush` | freehand strokes with pressure |
| `solid` | a body in space: box, extruded path or text, cylinder, sphere, turned profile or mesh |
| `clip` | cuts every slot drawn after it, up to and including `until` |
| `point` | an invisible, named place to hang things on |

`examples/motion_graphics.json` shows everything from here to the liquids, one after the other.

### Lines that draw themselves

A stroked part of a `shape` can have a `dash`, as in `[12, 8]` for dash and gap, and a `trim`: the window `from`, `to` (0 to 1 by length) and `offset` of the line that shows. Keys move the slot's own window, on capsules, rings and stroked text too:

```json
{"t": 0, "ease": "inout", "slots": {"route": {"trim": {"to": 0}}}},
{"t": 30, "slots": {"route": {"trim": {"to": 1}, "dash_offset": -80}}}
```

Subpaths are drawn one after the other, or all at once with `"trim": {"each": true}` on the part. The letters of a text are always drawn at once.

### Shapes that turn into others

A slot can turn its `shape` into any other of its shapes, or a text at rest into another text. Give the shapes names in the skin `default` and key `morph`:

```json
{"t": 10, "ease": "inout", "slots": {"icon": {"morph": {"to": "star"}}}},
{"t": 34, "slots": {"icon": {"morph": {"at": 1}}}},
{"t": 60, "ease": "inout", "slots": {"icon": {"morph": {"to": "heart"}}}},
{"t": 84, "slots": {"icon": {"morph": {"at": 1}}}}
```

`to` starts the way at 0, from where the last one ended; `at` 1 is the new shape itself. Outlines, fills, gradients and line widths blend. Contours without a partner grow from a point or shrink to one. Parts are paired in their order, so draw both shapes with the same layers.

### Solids

A `solid` stands around the start of its bone and turns with the bone's `yaw`, `pitch` and `angle`. Give the rig a `perspective` to see it in depth.

```json
{"type": "solid", "form": {"type": "prism", "text": "SOLID", "asset": "display", "size": 300, "depth": 90},
 "fill": {"type": "solid", "color": "#c2410c"}, "front": {"type": "solid", "color": "#ffd166"}, "shine": 0.3}
```

- **`form`** is `box` (`width, height, depth`), `prism` (a path `d` or a `text` with its font, and a `depth`), `cylinder` (`radius, height`), `sphere` (`radius`), `lathe` (a `profile` of `[distance from the axis, y]`) or `mesh` (`vertices` and `faces`, whose corners run clockwise as seen from outside). Round forms stand upright on the y axis and take `sides`.
- `fill` paints every face; `front`, `side` and `back` can differ. `picture` lays an image over the front of a box or prism, for phones and cards. `edge` draws the edges.
- One `light` shines on all solids of the scene: `"light": {"yaw": -30, "pitch": 35, "color": "#ffffff", "ambient": 0.5}`. `yaw` moves it to the right and `pitch` up.
- `"facing": "front"` on a slot shows it only while its bone turns that side to the viewer. Put flat art on both sides of a card that way, on bones moved out by their `z`.

### Many copies of one thing

`repeat` on an actor or a slot draws it `count` times, without more actors. Each copy is `x, y` farther than the one before it, turned by `rotation`, `scale` times as large and `opacity` times as strong.

```json
{"id": "dots", "rig": "dot", "layer": "main", "repeat": {
  "count": 24, "x": 60, "rows": {"count": 12, "y": 60, "delay": 1.5},
  "center": true, "delay": 1.5, "order": "center"}}
```

`delay` is the number of ticks by which each copy trails the one before it, so one set of keys becomes a wave; `order` starts it `forward`, `backward`, from the `center` or at `random`. `rotation` and `radius` make a ring. Copies of an actor stand on the canvas, around its own place. Copies of a slot stand along and across its bone, and only what moves the slot itself trails. What hangs on an actor is copied when it is tucked `under` a slot.

### Mattes

`"matte": {"by": "title"}` shows a thing only where another of its kind is, and hides that other. A slot takes a slot of its rig, an actor an actor, and a layer a whole layer: put a moving scene on one layer, a text on another, and the text is filled with the scene. `mode` is `alpha` (where the matte is), `luma` (as bright as it is, for soft wipes with a gradient) or `invert` (where it is not). Whatever moves the matte wipes the picture. A matte cannot have a matte of its own.

### Moving text

`text` also takes `tracking` (pixels between letters), `leading` (a multiple of the line distance), `width` (where words wrap) and `spans`, which give some of the words another `fill`, `stroke`, font (`asset`) or `scale`. A span names its words by `match`, or its characters by `from` and `to`.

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

## Keys

One key states only what changes. Each property has its own track, so a key that moves an arm does not hold the legs.

```json
{"t": 12, "ease": "inout", "x": 400, "pose": "crouch", "expression": "angry",
 "bones": {"arm_l": {"angle": -40}},
 "slots": {"mouth": {"attachment": "open"}},
 "ik": {"foot_l": {"x": 380, "y": 640, "rotation": 0}}}
```

- `ease` shapes the time from this key to the next key **of the same property**: `linear`, `hold`, `in`, `out`, `inout`, `auto`, `pivot`, or `bezier` with `curve`. `back`, `elastic`, `spring`, `bounce` and `expo` land with their character: the first three pass the value and come back to it. Add `_in` to set off that way, or `_inout` for both ends.
- Angles take the short way round. `"turn": "exact"` turns by the numbers as written, so 0 to 720 is two full turns.
- `path` moves the actor along a path from `paths`, `at` from 0 to 1 by distance. While it is on, it replaces `x` and `y`; `"id": ""` ends it.
- `skins`, `expression`, `attachment`, `visible` and flips change at their key and hold.
- An IK target runs as soon as it has both `x` and `y`. In a clip it pulls by the clip's weight, so fades ease feet on and off. `"mix": 0` turns it off. `"space": "actor"` counts from the actor instead of the canvas.

`play` runs clips under the actor's own keys: `{"clip": "walk", "start": 0, "duration": 48, "fade_out": 4}`.

### Which value wins

1. **Numbers:** the rest value, then each `play` entry in order, then the actor's own key, then the expression's offsets, then IK, then locks and connectors.
2. **A slot's attachment:** its own key, then the expression, then a matching `view`, then its default. `""` shows nothing, and `"@auto"` gives the slot back to the later rules.
3. **A part:** the actor's `skins` from last to first, then `default`.

`views` pick an attachment by the bone's own `yaw`. Art that a view picked is not foreshortened, because it is already drawn for that angle.

### Hanging one actor on another

```json
{"id": "sword", "rig": "sword", "layer": "main",
 "attach": {"actor": "hero", "point": "hand_l", "under": "fingers_l"}}
```

`under` draws the sword just below that slot of the hero, so it sits between palm and fingers. A `point` must be in the parent's `default` skin. The child follows position, turn, mirror and scale unless you switch the last two off.

## Feet that do not slide

Key the foot targets in world space, or use a clip with actor-space targets and move the actor at the clip's own speed. The starter's `walk` covers 5.5 pixels a tick. To test it, `bm pose scene.json --frame 0 --trail hero/shin_l` prints that tip at every tick: x must not change while the foot is down.

## Camera and effects

`camera.keys` set `x, y` (the canvas point at the centre), `zoom` and `angle`. `follow` tracks actors with a `lag`, and `motion` adds `shake`, `handheld`, `wobble`, `impact` or `pulse`. Layers answer camera travel by their `parallax`.

`effects` are `explosion`, `aura`, `beam`, `smoke`, `emitter` (your own particles) and `filter` (`blur`, `glow`, `shadow`, `outline`, `tint`). The target is an actor with a `bone` or `point`, or `x, y`. A filter on an actor wraps that actor; a filter on a place wraps its whole layer.

### Liquids

An effect of the kind `liquid` lets drops, bodies and a surface run into each other. Everything counts from the target.

```json
{"id": "sea", "layer": "main", "start": 0, "duration": 120, "target": {"x": 960, "y": 820}, "kind": {
  "type": "liquid", "fill": {"type": "solid", "color": "#2563ff"}, "smoothing": 0.5, "rim": {"width": 8, "angle": -110},
  "surface": {"y": 300, "to": 0, "duration": 50,
    "waves": [{"height": 14, "length": 520, "speed": 5}, {"height": 8, "length": 260, "speed": -3}],
    "splashes": [{"t": 60, "x": 0, "strength": 120}]},
  "emitters": [{"burst": 24, "delay": 60, "speed": [10, 24], "spread": 50, "gravity": 0.9, "life": [24, 40], "size": [40, 8]}]}}
```

- **`emitters`** give drops as wide as their `size`. Their colours and looks do not count.
- **`bones`** wraps every bone of the target actor in liquid that thick, and **`slots`** makes the shapes or the text of its slots liquid.
- **`surface`** fills what is below `y`, between `left` and `right` and down to `depth`. It rises to `to`, and adds up its `waves` and `splashes`.
- `smoothing` is how far things reach for each other, `threshold` makes the whole swell (below 1) or draw back, and `rim` lights the edge that looks toward its `angle`.

## Notes from `bm check`

| Code | Meaning |
|---|---|
| `unknown_ref` | a name that nothing has; the hint gives the nearest one |
| `duplicate_id`, `cycle` | a name used twice; something that hangs on itself |
| `out_of_range` | a number outside its limits, or fields that do not fit together |
| `missing_attachment` | a name that the `default` skin lacks |
| `bad_path`, `bad_color`, `bad_weights`, `bad_limit` | path data with its byte offset; a colour; mesh weights that do not add to 1; a minimum above its maximum |
| `ik_chain_too_long`, `ik_overlap` | more bones than lead to the tip; two chains on one bone |
| `key_order`, `duplicate_key` | keys not sorted by `t`; one property keyed twice at a tick |
| `bad_asset`, `unsupported_font` | a file that cannot be read; a font without TrueType outlines |
| `empty_scene` | a warning: there is nothing to see |

Exit codes: 0 done, 1 invalid scene or file, 2 wrong usage, 3 reading or writing, 4 encoder, 5 an export that would lose something. With `--json`, an error is one JSON object.

## Rendering

The name chooses the format: `.mp4`, `.webm` (keeps transparency), `.gif` (up to 50 frames a second), `.apng`, `.png`, `.jpg`, `.svg`. `%04d` in the name of a still writes a numbered sequence. `--size` stretches to fit. MP4 and WebM need `ffmpeg` on the `PATH`; nothing else does. Output has no sound.

The same scene always gives the same pixels on the same kind of processor.

## Other programs' files

`bm import` reads Pivot `.piv` (versions 2 to 5) and `.stk`, and Stick Nodes `.nodes`, `.nodemc`, `.stknds` and zips of them. `bm export` writes `.piv`, `.stk`, `.nodes` and `.stknds`. An export that would lose anything stops with exit code 5 and lists the losses; `--allow-lossy` writes it anyway.

Files for Stick Nodes have only been read back by `bm` itself. No Stick Nodes app has confirmed them yet.
