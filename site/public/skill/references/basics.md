# Scene, time and keys

Read this before you write keys by hand. It covers the canvas, time, easing, fonts and colours, the smallest scene, which value wins, and `bm patch`.

Contents: [Where to start](#where-to-start) · [Files, fonts, paint](#files-fonts-paint) · [The smallest scene](#the-smallest-scene) · [Keys](#keys) · [Which value wins](#which-value-wins) · [Patch a scene](#patch-a-scene)

## Where to start

Rules marked *our preference* are a matter of taste; the rest is measured by `bm critique` or fixed in the engine.

| Question | Start with | Why, and how to tell |
|---|---|---|
| Frame rate | 24 for people and animals, 30 for type, charts and social clips | Tables of moments count at 24. A dash, a jump or a slam can jolt at 12 or 15. The times in seconds stay the same at 60; the file and the work double |
| Canvas | 1920x1080; 1080x1920 for Shorts, Reels and TikTok; 1080x1080 for a feed | Never stretch one into the other with `--size`: write a second scene with its own framing |
| Safe area | 5% free on each side; in 9:16 also the top 12% and the bottom 20%, where the apps lay their buttons (*our preference*) | `text_cut` says when a letter leaves the frame, not when a button covers it |
| Length | `"duration": "last.end+30"`: 1 to 1.5 s after the last word or move | An end that stops on the last word feels cut off |
| First frame | Something is already there: `ahead` for a figure, `prefill` for particles, a word that starts at 0 | It is the thumbnail. `blank` reports a frame with only the background |
| When things happen | Names, not numbers: beats, `line.end+4`, `cut.contact-6` | A voice that changes its length moves everything with it |
| Loop | The last key lies on `duration` and equals the first; `turn` by one step of a pattern that repeats; `play` with `loop` | Make the scene one tick longer for a test, render `--frame 0` and `--frame DURATION` as PNG and compare the files: they must be equal. Waves come back when `speed` times `duration` is a whole number of `length`s; dashes when `dash_offset` moves by whole patterns, measured along the line; springs do not loop: key the swing. A GIF repeats forever, and 20, 25 and 50 fps fit its clock |
| Amount of keys | Actions first, then 2 or 3 keys of your own | Keys win over actions, so many of them quietly switch the acting off |

### Which ease to use

| Move | Ease | Length |
|---|---|---|
| something comes in | `expo` (fast, then settles) | 12 to 18 ticks |
| something leaves | `expo_in` | 8 to 14 ticks |
| from place to place, a slow turn, a camera | `inout` | 20 ticks to the whole shot |
| lands with a bit of life: a logo, a button, a badge | `back`; `spring` or `elastic` for a joke | 12 to 24 ticks |
| falls and hops | `bounce` | 20 to 30 ticks |
| marching dashes, a turning wheel, a scrolling background | `linear` | any |
| a switch, a cut, a pose that snaps | `hold` | |
| keys that belong to one flowing curve | `auto` | |

An ease stands on the key where the move **begins** and rules until the next key of the same thing. The usual mistake is to write it on the last key: the move is then `linear` and stops dead, which `critique` reports as `linear`. Two eases at one tick, such as a steady turn and a pulse: write two keys with the same `t` that name different things (`recipes/loop.json`).

## Files, fonts, paint

- Fonts without a file: `lib:round` (friendly), `lib:serif` (a story, a brand), `lib:sans` (products, numbers), `lib:poster` (loud, narrow). They have Latin letters with their accents, digits, `€ £ ¥ % © °` and the usual quotes and dashes. For others take a TrueType file; one with CFF outlines (`.otf`) is refused.
- An asset of `type` `image`, `font` or `audio` has a `path` that counts from the scene file.
- Colours: `#rrggbb`, `#rrggbbaa`, or `$name` of a rig's palette. Four or five in one film are enough (*our preference*).
- A gradient (`linear` with `x1, y1, x2, y2`; `radial` with `cx, cy, r`) counts in the pixels of what it fills: the canvas for a background, the bone's own x and y for art.
- Blend modes of layers, slots and particles: `add` for light and fire, `screen` for softer light, `multiply` for shadows and paper, `overlay` for grain. A dark thing with `add` disappears.
- A key can mirror (`flip_x`), turn upside down (`flip_y`), tint and hide an actor. `z` orders actors within one layer; layers order everything else.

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

Most scenes do not need to write a rig at all: see [Use things again](rigs.md#reuse-rigs-and-assets).

A `background` paint on the canvas is optional. Without one, WebM, PNG, APNG and GIF are transparent.

## Keys

One key states only what changes. Each property has its own track, so a key that moves an arm does not hold the legs.

<!-- try {"canvas":{"width":1920,"height":1080},"duration":400,"use":["lib:humanoid"],"layers":[{"id":"main"}],"actors":[{"id":"hero","rig":"humanoid","layer":"main","keys":[{"t":0,"x":300,"y":600}]},{"id":"a","rig":"humanoid","layer":"main","keys":[{"t":0,"x":300,"y":600},@]}]} -->
```json
{"t": 12, "ease": "inout", "x": 400, "pose": "crouch", "expression": "angry",
 "bones": {"upper_arm_l": {"angle": -40}},
 "slots": {"mouth": {"attachment": "a"}},
 "ik": {"foot_l": {"x": 380, "y": 640, "rotation": 0}}}
```

- `ease` shapes the time from this key to the next key **of the same property**: `linear`, `hold`, `in`, `out`, `inout`, `auto`, `pivot`, or `bezier` with `curve`. `back`, `elastic`, `spring`, `bounce` and `expo` land with their character: the first three pass the value and come back to it. Add `_in` to set off that way, or `_inout` for both ends.
- Angles take the short way round. `"turn": "exact"` turns by the numbers as written, so 0 to 720 is two full turns.
- A **number** in `turn` faces a person made by `cast`, or a rig with `"turnaround": {}`, towards the viewer at `0`, right at `90`, away at `180`, left at `-90`. In `turnaround`, `{"depth":{"nose":31,"hair_back":-26}}` sets joint depth in pixels from the parent's tip, positive towards the viewer.
- Numbers go as written: `170` to `190` passes the back, `170` to `-170` passes the front, `0` to `360` is a spin. `bm check` suggests a shorter way for a long arc. `move`, `gaze` and automatic steps take the short way; the words `shortest` and `exact` still apply to rotation.
- `path` moves the actor along a path from `paths`, `at` from 0 to 1 by distance. While it is on, it replaces `x` and `y`; `"id": ""` ends it.
- `skins`, `expression`, `attachment`, `visible` and flips change at their key and hold.
- An IK target runs as soon as it has both `x` and `y`. In a clip it pulls by the clip's weight, so fades ease feet on and off. `"mix": 0` turns it off. `"space": "actor"` counts from the actor instead of the canvas.

`play` runs clips under the actor's own keys: `{"clip": "walk", "start": 0, "duration": 48, "fade_out": 4}`.

## Which value wins

1. **Numbers:** the rest value, then each `play` entry in order, then the actor's own key, then the expression's offsets, then IK, then locks and connectors, then springs.
2. **A slot's attachment:** its own key, then the expression, then a matching `view`, then its default. `""` shows nothing, and `"@auto"` gives the slot back to the later rules.
3. **A part:** the actor's `skins` from last to first, then `default`.

`views` pick an attachment by the bone's own `yaw`. Art that a view picked is not foreshortened, because it is already drawn for that angle.

`turns` go smoothly from one drawing to the next instead: `"turns": [{"yaw": 0, "attachment": "front"}, {"yaw": 40, "attachment": "quarter"}, {"yaw": 80, "attachment": "side"}]`. The drawings must be shapes with the same parts and the same path commands, and a yaw below zero turns them over. `also` gives one part to more slots: `{"slot": "hand_l", "also": ["hand_r"], "name": "fist", "shape": ...}`.

## Patch a scene

`bm patch scene.json changes.json` applies a JSON Patch (RFC 6902): `add`, `remove`, `replace`, `move`, `copy` and `test`, by the same pointers that notes use.

<!-- shown: a JSON Patch -->
```json
[
  {"op": "replace", "path": "/actors/0/keys/1/bones/lower/angle", "value": -120},
  {"op": "add", "path": "/actors/0/keys/-", "value": {"t": 30, "x": 160}}
]
```

All steps are done or none. The file is written only when the result passes the check; otherwise the notes come back, with exit code 1, and the file stays as it was. `--dry-run` never writes.
