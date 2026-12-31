# Writing scenes for `bm`

A scene is one JSON file. `bm` checks it, tells you where everything is, and renders it. You never need a window.

```sh
bm new humanoid -o scene.json          # a character with a walk, faces and two skins
bm check scene.json --json             # every problem, each with a JSON pointer and a hint
bm pose scene.json --frame 12          # where bones, slots and IK ended up, in canvas pixels
bm critique scene.json                 # what is wrong with the motion, and which key to change
bm render scene.json -o sheet.png --sheet 6x4   # 24 moments in one picture
bm render scene.json -o out.mp4
```

Work in that order: **check, pose, critique, sheet, render**. `bm schema` prints the full JSON Schema.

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
| `text` | text from a TrueType font asset |
| `brush` | freehand strokes with pressure |
| `clip` | cuts every slot drawn after it, up to and including `until` |
| `point` | an invisible, named place to hang things on |

## Keys

One key states only what changes. Each property has its own track, so a key that moves an arm does not hold the legs.

```json
{"t": 12, "ease": "inout", "x": 400, "pose": "crouch", "expression": "angry",
 "bones": {"arm_l": {"angle": -40}},
 "slots": {"mouth": {"attachment": "open"}},
 "ik": {"foot_l": {"x": 380, "y": 640, "rotation": 0}}}
```

- `ease` shapes the time from this key to the next key **of the same property**: `linear`, `hold`, `in`, `out`, `inout`, `auto`, `pivot`, or `bezier` with `curve`.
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

Exit codes: 0 done, 1 invalid scene or file, or a fault under `critique --strict`, 2 wrong usage, 3 reading or writing, 4 encoder, 5 an export that would lose something. With `--json`, an error is one JSON object.

## Notes from `bm critique`

`bm critique scene.json` watches the motion of every tick. Each finding names the actor, the part, the ticks (`to` is not included) and a hint. A `fault` is an error that a viewer sees; a `warning` can be a choice of style. Legs, spine and head are found from the shape of the rig, never from bone names: draw the rest pose standing, and give each leg an `ik` entry with its `foot`.

| Code | Meaning | What to do |
|---|---|---|
| `foot_slide` | a foot moves along the ground, or along the support its contact names | move the actor at the clip's speed, or pin the foot with `contacts` |
| `pop` | a part jumps for one tick, and no `hold` key, swap or camera cut asks for it | spread the change over 3 ticks, fade the clip, or key it with `hold` |
| `overreach` | an IK target is further away than the limb is long | bring the target or the body closer |
| `float` | no foot is down for longer than the jump explains | put a foot down, shorten it, or jump higher |
| `slouch` | the line from hip to head leans over 20 degrees in a walk or a stand | bring the spine angles closer to upright |
| `bent_knees`, `stiff_legs` | the standing knee never gets nearly straight; no knee bends in the swing | raise the hip over the standing foot; lift the foot that swings |
| `no_flight` | the speed of a run, but one foot is always down | shorten the time each foot is down, or slow the actor |
| `frozen` | a large figure does not move for 24 ticks | loop a clip that breathes, or add a blink |
| `linear` | a long turn at one speed with a dead stop | give its first key an `ease` |
| `off_screen`, `tiny` | the camera misses the figure, its head or its feet; it stays under 3% of the frame's height | move the camera or the actor, zoom in, or hide it |
| `unread` | an attachment, expression or skin shows for under 3 ticks | hold it for 3 ticks |
| `legs_unknown` | no legs were found, so feet, walk and posture were not checked | add leg `ik`, or ignore it for a figure without legs |

`--strict` exits with 1 when there is a fault, `--actor ID` reports on one actor, and `--frames A:B` watches a part. At most 200 findings are listed, the worst first; `dropped` counts the rest. A walk on the spot over a moving background counts as `foot_slide`.

`--json` adds `metrics` for each character. Lengths are in leg lengths, so rigs compare, and a number that the scene does not show is null.

| Field | Meaning |
|---|---|
| `legs`, `leg_length` | how many were found, and their length in pixels |
| `stride`, `cadence` | landing to landing of one foot, and steps a minute |
| `contact` | share of the time that a foot is down while the actor travels; about 0.6 in a walk, under 0.5 in a run |
| `mean_speed`, `top_speed` | leg lengths a second |
| `hip_rise` | how far the hip goes up and down within a step |
| `lean` | mean degrees from hip to head off the vertical, positive to the right |
| `in_frame` | share of its visible ticks that the actor is on screen |

## Rendering

The name chooses the format: `.mp4`, `.webm` (keeps transparency), `.gif` (up to 50 frames a second), `.apng`, `.png`, `.jpg`, `.svg`. `%04d` in the name of a still writes a numbered sequence. `--size` stretches to fit. MP4 and WebM need `ffmpeg` on the `PATH`; nothing else does. Output has no sound.

The same scene always gives the same pixels on the same kind of processor.

## Other programs' files

`bm import` reads Pivot `.piv` (versions 2 to 5) and `.stk`, and Stick Nodes `.nodes`, `.nodemc`, `.stknds` and zips of them. `bm export` writes `.piv`, `.stk`, `.nodes` and `.stknds`. An export that would lose anything stops with exit code 5 and lists the losses; `--allow-lossy` writes it anyway.

Files for Stick Nodes have only been read back by `bm` itself. No Stick Nodes app has confirmed them yet.
