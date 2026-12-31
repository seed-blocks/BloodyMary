# What the notes mean

## `bm check`

| Code | Do |
|---|---|
| `unknown_ref` | a name that nothing has; the hint lists or guesses it. An action is `sit.start`, not `sit` |
| `missing_attachment` | put the name into the skin `default` |
| `out_of_range` | a number outside its limits, fields that do not fit, more pictures or sound together than a scene can hold (use smaller files), or an action that would start before the one ahead of it |
| `key_order`, `duplicate_key` | sort keys by `t`, once for each property at a tick. With beats, the order counts after they are worked out |
| `bad_path` | SVG path data, with the byte offset |
| `bad_asset`, `unsupported_font` | a path (counted from the scene file) or an OpenType font with CFF outlines: take a `.ttf` |
| `no_voice` | run `bm voice`; lengths are guesses until then |
| `heavy` | a frame takes over 2 s to draw; the hint names the cause |

## `bm critique --full`

A `fault` is something a viewer sees; a `warning` may be style.

| Code | Do |
|---|---|
| `foot_slide` | use `move`, or pin the foot with `contacts` |
| `pop` | spread the change over 3 ticks, or key it with `hold` when a jump is meant |
| `overreach`, `float`, `backward_joint` | bring the target closer; land sooner; let an action do it |
| `off_screen`, `tiny` | move the camera or the actor; fine while someone enters or leaves |
| `frozen`, `still` | a slow push-in, `idle`, a blink |
| `linear` | give the first key an `ease` |
| `text_cut`, `text_covered`, `text_small`, `text_contrast`, `text_brief` | move, raise the layer, enlarge, recolour, hold longer. `@captions/edge` covered by its own letters is a false alarm |
| `merged` | the figure has the colour of its background: change the palette or add an `outline` filter |
| `flicker`, `flash`, `blank` | look at the strip of these ticks |
| `masked` | words under other sound: lower `music`, or `duck` the track under `lines` |
| `off_sync`, `unheard` | bind the sound to the moment (`cut.contact`), or set `auto` |
| `loudness`, `silence`, `clipped`, `dropout`, `click` | raise the volume, fill the gap, export the recording again |

`low coverage` means that most of a motion was too short to judge (fights, usually): look at the strips there. `--frames A:B` and `--actor ID` narrow it down, `--json` adds stride, speed and lean.

## Find it yourself

```sh
bm render scene.json -o p.png --frame 52                                  # one still at full size
bm render scene.json -o arc.png --frame 40 --onion 3:6 --trail ana/hand_l # an arc and its spacing
bm pose scene.json --frame 52 | python3 -c "import json,sys; print([(a['id'], a['bounds']) for a in json.load(sys.stdin)['actors']])"
```
