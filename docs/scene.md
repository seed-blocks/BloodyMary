# Writing scenes for `bm`

A scene is one JSON file. `bm` checks it, tells you where everything is, and renders it. You never need a window.

```sh
bm new humanoid -o scene.json          # a character with a walk, faces and two skins, written out in full
bm lib list                            # what a scene can use without writing it
bm check scene.json --json             # every problem, each with a JSON pointer and a hint
bm pose scene.json --frame 12          # where bones, slots and IK ended up, in canvas pixels
bm critique scene.json                 # what is wrong with the motion, and which key to change
bm render scene.json -o sheet.png --sheet 6x4   # 24 moments in one picture
bm render scene.json -o out.mp4
```

Work in that order: **check, pose, critique, sheet, render**. `bm schema --part Bone` prints the schema of one thing with all that it needs, `bm schema --list` names the parts, and `bm schema` alone prints everything, which is long.

`bm pose` also lists `order`: every slot and effect that the frame draws, from back to front, across layers, actor `z` and `attach.under`. Slots that show nothing are not in it.

Units are pixels, degrees and ticks (one tick is one frame). x points right, y points **down**, angle 0 points right, and positive angles turn clockwise. Unknown fields are errors.

## As tools of an agent

`bm mcp --root DIR` serves the commands over standard input and output by the Model Context Protocol:

```json
{"mcpServers": {"bm": {"command": "bm", "args": ["mcp", "--root", "/path/to/scenes"]}}}
```

The tools are `schema`, `new`, `patch`, `check`, `critique`, `pose`, `sheet`, `render`, `import`, `export`, `lib_search` and `lib_show`. `sheet` answers with the picture itself: evenly spaced frames, or one still with `frame`, `onion` and `trail`. Paths count from the root, and nothing outside of it is read or written, not even a picture or a pack that a scene names. The library is `.bm/lib` in the root, then the one beside the scene; `$BM_LIB` and `~/.bm/lib` count only when they lie inside the root.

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

Most scenes do not need to write a rig at all: see [Use things again](#use-things-again).

A `background` paint on the canvas is optional. Without one, WebM, PNG, APNG and GIF are transparent.

## Use things again

Do not copy a rig into each scene. Name it:

```json
{
  "use": ["lib:humanoid"],
  "canvas": {"width": 640, "height": 360}, "duration": 72,
  "layers": [{"id": "main"}],
  "rigs": [
    {"id": "ana", "extends": "humanoid", "palette": {"top": "#2a9d8f", "hair": "#1c1418"}},
    {"id": "kid", "extends": "humanoid", "scale": 0.6, "bones": {"head": {"scale": 1.45}}}
  ],
  "actors": [
    {"id": "ana", "rig": "ana", "layer": "main", "play": [{"clip": "walk"}], "keys": [{"t": 0, "x": 120, "y": 330}]},
    {"id": "kid", "rig": "kid", "layer": "main", "play": [{"clip": "walk"}], "keys": [{"t": 0, "x": 60, "y": 335}]}
  ]
}
```

`examples/cast.json` is a scene like this one. It is 1 KB, and 88 KB when written out in full.

### `use`

Each entry is `"lib:ID"` (the newest version), `"lib:ID@2"` (always that one), `"./pack.json"`, or an object:

```json
{"from": "./pack.json", "rigs": ["cat"], "as": "my_", "override": true}
```

- A **pack** is a JSON file with any of `rigs, assets, folders, layers, paths, beats, motions`, and an `about` line. It can `use` other packs. A scene works as a pack too: the rest of it is left out.
- `rigs`, `assets` and the other lists take only what they name, with what that stands on. `as` goes before every name of the pack.
- Two items with one name are a `duplicate_id`, and the note names both files. With `override`, what is named already wins over this pack.
- Paths count from the file that names them. A scene can name its own assets anywhere, and packs below its folder. A pack can name only what is below its own folder, and an item of the library only what is in the library. Links are followed first, so a link cannot lead out. A file given to `bm lib add` is held to its folder like a pack, also when it is a scene.
- Layers of a pack lie behind those of the scene.
- A note about something in a pack has a `file`, and its `path` points into that file.

### Variants

`"extends": "ID"` starts from another rig, of this file or of a pack. What the variant says replaces the same thing in the base:

- `palette`, `poses` and `roles`: name by name.
- `bones`, `slots`, `skins`, `expressions`, `ik`, `springs`, `clips`, `locks` and `connectors`: a **list** adds members, or replaces those of the same id (in a skin, part by part). An **object** changes fields: `"bones": {"head": {"length": 70}}`.

Any rig can have a `scale`, and so can a bone: it then resizes with its art and all that hangs on it. A clip and a pose resize with the rig. When a variant changes a `length`, the art stretches to it (`drawn` keeps the length that it was made for). Longer legs need a higher `hip`.

### Motions

A **motion** is a clip for every rig that has `roles`. It names bones and ik chains by role, and counts from how the rig rests, with lengths in legs:

```json
{"motions": [{"id": "dip", "duration": 12, "keys": [
  {"t": 0, "bones": {"hip": {"y": 0}}},
  {"t": 6, "bones": {"hip": {"y": 0.2}, "spine": {"angle": 12}}, "ik": {"hand_f": {"x": 0.3, "y": -0.4}}}
]}]}
```

Actors play it as `{"clip": "dip"}`. The roles are `hip, spine, chest, neck, head, weapon`, and for ik `hand_f, hand_b, foot_f, foot_b`. Chains that a key leaves out stay as they are, so pin the feet with `{"x": 0, "y": 0}`. A rig's own clip of the same name wins.

### The library

```sh
bm lib list rig                  # one line for each: size, bones, clips, expressions
bm lib search "walk robot"
bm lib show humanoid             # bones, slots, colours and clips, without the art
bm lib add hero.json             # keeps each rig, motion, path and asset as its own item
bm lib add city.json --name city/street --about "A street at night"   # the file as one item
bm lib rm hero@1 && bm lib gc
```

`lib:ID` is looked for in `--lib DIR`, `$BM_LIB`, `.bm/lib` beside the scene, `~/.bm/lib`, and then among the built-in `humanoid` and `stick`. `add` writes to the first of these that is set, or to `.bm/lib` beside the file; `--global` writes to `~/.bm/lib`. `rm` and `gc` do the same from the current folder. `gc` removes nothing when it meets something among the items that it cannot read. Adding a changed item makes the next version, and a number is never used again, also after `rm`, so write `@2` where a scene must never change.

`bm bundle scene.json -o whole.json` writes one file with everything in it, to keep or send.

## Rigs

A **rig** is a reusable character. An **actor** is one use of it in the scene.

- **Bones** are a flat list with parent names. A bone starts at its parent's tip, moved by `x, y, z` in the parent's own direction, and its `angle` counts from the parent's direction. A bone with no parent starts at the actor's origin.
- **Slots** hang on bones and set the drawing order: first is at the back. `z` moves a slot up or down at any time.
- **Skins** say what each slot can show, by name. The skin `default` should hold **every name that can be selected**. A name may be missing there only if every list of skins that an actor of the rig wears has it, at the start, in its keys and in the clips it plays. To show nothing by default, give the name a `shape` with empty `parts`.
- **Expressions** swap several attachments at once and can add bone offsets, for example a dropped jaw.
- **`limit`** keeps a bone's angle in a range. **`stretch`** lets a bone change length, as multiples of its own. Without it a bone's length is fixed, even if a key asks for another.
- **`ik`** bends a chain toward a target. `tip` is its last bone, `length` its bone count, `bend` its side (-1, 0 or 1), and `foot` a child bone that takes the target's rotation. Limits and lengths win over reaching the target; `bm pose` reports what is left as `error`.
- **`locks`** hold a bone's direction whatever its parents do. **`connectors`** stretch a bone between two other tips, in list order.
- **`poses`** are named sets of bone values. **`clips`** are reusable animations.
- **`roles`** say which bones and IK chains are the hips, trunk, head, hands and feet, so that `actions` can move the rig.
- **`scale`**, on a rig or a bone, resizes it with its art and all that hangs on it.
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
| `brush` | freehand strokes with pressure: points are `[x, y, pressure, tilt]`, the last two optional. `angle_mode` turns the tip: `fixed`, `direction` of the stroke or `tilt` of the pen in degrees |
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

### Actions

An action asks for acting in one line, and the engine writes the keys.

```json
"actions": [
  {"type": "move", "start": 0, "to": 900},
  {"type": "move", "to": 1600, "style": "run"},
  {"type": "freeze", "start": 40, "duration": 5}
]
```

The rig needs `roles`. `bm new humanoid` has them; any other rig gets them like this:

```json
"roles": {"hip": "hip", "spine": "spine", "chest": "chest", "neck": "neck", "head": "head",
          "hand_f": "hand_l", "hand_b": "hand_r", "foot_f": "foot_l", "foot_b": "foot_r", "sole": 10}
```

Hands and feet are names of **IK chains**, `f` for the near or leading side and `b` for the other. `neck`, `weapon` (a bone in the front hand) and `sole` (pixels from the ankle down to the ground) are optional. The rig faces right and stands upright at rest. All sizes come from the length of its legs.

- `start` counts in ticks. Without it, an action begins when the one before it in the list ends. List actions by `start`.
- `move` goes to `to` in x, from where the actor is or from `from`. `style` is `walk`, `run`, `sneak`, `march` or `sprint`, and `speed` 1 is the natural pace of that style. `duration` sets the time instead. `lean` adds degrees, and `energy` 0 to 2 the size of the swing.
- Feet are planted on the canvas, so they do not slide. A move that follows another the same way takes over its pace. The figure turns to the way it goes; `"face": "right"` makes it walk backwards to the left.
- `"path": [{"x": 0, "y": 300}, {"x": 400, "y": 260}]` gives the height of the ground.
- `dash {to}`, `jump {to_x, to_y, height, air: tuck|arch|reach|flip}` and `land` travel and come down. `crouch`, `fall` and `get_up` change the stance, and the next action starts from there.
- `draw`, `slash {direction: down|up|across, hand, heavy}`, `thrust {hand}`, `block` and `sheathe` handle a weapon. After `draw` the figure stands ready until `sheathe`. `punch {hand}`, `kick {foot}`, `slam` and `hit {from: front|back, force}` do without. `hand` and `foot` are `f` or `b`.
- All of these take `intensity` 0 to 2, and a `duration` that stretches every phase. `idle` breathes and shifts weight. When no action runs, a figure that has acted breathes where it is, unless the actor says `"settle": false`.
- A blow, a block or a draw during a `move` uses the upper body, and the legs go on. A jump, a kick or a fall ends the move.
- `freeze` stops the actor for `duration` ticks, with its keys and clips, and everything after it comes that much later. Write every other `start` as if there were no freeze.
- Your own keys win over an action. The action takes a property back when it starts after your last key for it. Keys for `x` and `y` at the tick an action starts place the actor for it.

### Which value wins

1. **Numbers:** the rest value, then each `play` entry in order, then the actor's own key, then the expression's offsets, then IK, then locks and connectors, then springs.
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

Use a `move` action. Or key the foot targets in world space, or use a clip with actor-space targets and move the actor at the clip's own speed. The starter's `walk` covers 5.5 pixels a tick. To test it, `bm pose scene.json --frame 0 --trail hero/shin_l` prints that tip at every tick: x must not change while the foot is down.

### Contacts

A contact pins the end of an IK chain to a place for a while, whatever the keys say. It goes on the actor:

```json
"contacts": [{"ik": "foot_l", "start": 10, "duration": 40,
              "target": {"actor": "titan", "bone": "forearm", "x": -20, "y": -5}}]
```

- The place moves with the other actor's `bone` or `point`. `x, y` run along and across it and scale with that actor. Without an `actor` they are a place on the canvas.
- Without a `target`, the end stays where it is on the canvas at `start`. Use that to plant a foot.
- `fade_in` and `fade_out` are 2 ticks. `fade_in` counts only with a `target`. `"rotation": false` lets the chain's `foot` turn freely; otherwise it keeps the turn it had at `start`, counted from the target.
- A place out of reach is not held. `bm pose` shows the gap as the chain's `error`.

## Hair, cloth and ropes

A spring lets a chain of bones follow through by itself, so it needs no keys. It goes on the rig, with the bones from root to tip:

```json
"springs": [{"id": "scarf", "bones": ["scarf_1", "scarf_2", "scarf_3"], "stiffness": 0.15, "ground": 640}]
```

- `stiffness` pulls back to the keyed pose. Keep the default 0.3 for hair, use 0.15 to 0.2 for a scarf and 0 for a rope. At 1 the chain is rigid. At 0.1 and below, a short chain hangs almost straight down whatever its pose.
- `bend` (0.5) keeps each link at its keyed angle to the one before. `drag` (0.06) is the share of its speed that the chain loses in a tick.
- `gravity` (0.25) is in canvas pixels per square tick and does not grow with the actor. `ground` is a canvas `y` that the bones cannot pass; leave room for the width of the art.
- A chain starts at rest. Only long ones do not: 64 links keyed sideways at a stiffness of 0.1 or less still move after tick 0.
- A cut carries the chain along instead of whipping it: a `hold` key or a first key that moves the actor, a flip, a hidden actor, or a move too far for one tick.

`wind` goes on the scene and blows on every spring, in the units of `gravity`:

```json
"wind": {"x": -0.35, "gust": 0.6, "keys": [{"t": 48, "x": -0.35}, {"t": 72, "x": 0.5, "ease": "inout"}]}
```

`gust` (0.3) makes it swell and sends ripples from root to tip; 0 is steady. Another `seed` gives other gusts. A spring's own `wind`, 0 to 4, is its share.

## Camera and effects

`camera.keys` set `x, y` (the canvas point at the centre), `zoom` and `angle`. `follow` tracks actors with a `lag`, and `motion` adds `shake`, `handheld`, `wobble`, `impact` or `pulse`. Layers answer camera travel by their `parallax`.

`effects` are `explosion`, `aura`, `beam`, `smoke`, `emitter` (your own particles) and `filter` (`blur`, `glow`, `shadow`, `outline`, `tint`). The target is an actor with a `bone` or `point`, or `x, y`. A filter on an actor wraps that actor; a filter on a place wraps its whole layer.

Every effect takes `strength` (0 to 1), `fade_in` and `fade_out` (ticks at its two ends).

All but filters also take `time_scale` (0.1 to 4), `delay` (ticks to the first particle), `step` (1, 2 or 3: move on every tick, on twos or on threes), `unique` (copies with other ids or actors look different) and `prefill` (in full swing on the first tick; not for explosions). An `echo` takes `delay` of these: its trail starts that many ticks after `start`.

| Effect | Pieces to switch, and counts |
|---|---|
| `explosion` | `flash`, `ring`, `fireball` (its puffs, discs or bolts), `sparks` and `dust` (dust and smoke puffs), all true. `debris` and `smoke` are amounts |
| `aura` | `flames`, `glow` and `trail` (false: particles go along with the actor), all true; `embers` and `dust`, false. `width` sizes the particles, `height` says how far they rise |
| `beam` | `arcs` 3, the strands of `lightning` |
| `smoke` | `amount` 3 puffs a tick, and `count` 0 more at once at the start |

In your own emitters, `jitter` spreads the birth of a `burst` over ticks and `trail` works as for an aura. Particles start where the target is when they are born. An explosion stays where it went off.

| Filter | Fields and defaults |
|---|---|
| `blur` | `radius` 4, `mode` `gaussian`, `directional` (with `angle`), `zoom` or `radial` (round `center_x`, `center_y`, shares of the canvas, 0.5; pixels half a canvas away move by `radius`) |
| `glow` | `color`, `radius` 12, `intensity` 0.8, `spread` 0, `falloff` 1, `blend`, `mode` `outer`, `inner` or `both`, `source` `color` or `artwork` (the art's own colours), `core_mix` 0 toward `core_color` where the glow is strongest |
| `shadow` | `color`, `radius` 8, `offset_x`, `offset_y` 8, `opacity` 0.5, `spread` 0, `mode` `outer` or `inner` |
| `outline` | `color`, `width` 3, `opacity` 1, `mode` `outside`, `inside` or `center`, `rounded` true, `only` false (leave out the art), `softness` 0 pixels |
| `tint` | `color`, `mix` 0.5, `blend` `normal`, `multiply`, `screen`, `overlay`, `add` or `color` (keeps the brightness of the art) |

## Sound

`audio` gives a scene sound. `bm render scene.json -o mix.wav` writes the mix alone and lists every sound in it, with its tick; MP4 and WebM get it by themselves, and `--mute` leaves it out. The mix is as long as the frames, at about -14 LUFS, with no sample over -1 dBFS. `examples/sound.json` shows all of it.

```json
"assets": [{"id": "song", "type": "audio", "path": "song.wav"}],
"audio": {
  "volume": 1, "room": 0.5, "auto": true,
  "tracks": [{"id": "song", "asset": "song", "start": 0, "offset": 24, "duration": 240, "volume": 0.6, "pan": -0.2,
              "fade_in": 12, "fade_out": 24, "loop": false, "duck": {"under": "lines", "amount": 0.6},
              "keys": [{"t": 96, "volume": 0.6, "ease": "inout"}, {"t": 120, "volume": 0.2}]}],
  "sounds": [{"start": "impact", "type": "boom", "pitch": -2, "length": 80, "volume": 1, "pan": 0.3, "brightness": 0.5, "seed": 1}],
  "music": {"mood": "heroic", "key": "D minor", "tempo": 110, "layers": ["pad", "bass", "drum"], "volume": 0.7}
}
```

- **`tracks`** play files. WAV needs nothing; other formats need `ffmpeg`. Times are ticks. `offset` skips the beginning of the file, `pan` runs from -1 to 1, and `duck` makes room while another track, or everything in `lines`, is heard.
- **`sounds`** are made from nothing: `whoosh`, `hit`, `boom`, `sword`, `step`, `cloth`, `wind`, `rain`, `fire`, `drone`, `riser`, `sub_drop`, `click`, `pop`, `chime`, `type`, `glitch`, `magic`, `heartbeat`. `pitch` is in semitones. Another `seed` is another take of the same sound. A `whoosh` is loudest after half its length and a `riser` at its end, so start them before the moment they lead to.
- **`auto`** adds sounds that fit what is seen: footfalls, fast swings, blows, camera impacts, effects, wind and texts that come up, each from its side of the picture. `auto_volume` sets them all.
- **`music`** is composed from a `mood` (`calm`, `tense`, `heroic`, `dark`, `playful`, `tender`); `key`, `tempo` and `layers` are optional. A bar starts on every named beat of the scene that is four quarter notes or more from the last one, and the tempo bends a little for it; `"hits": false` turns that off. It makes room for `lines` by itself. Or write `notes`: `{"t": 24, "note": "F#3", "length": 12, "instrument": "pluck", "velocity": 0.8}`, with `pluck`, `pad`, `bass`, `bell`, `lead` and `drum`; a drum's note can be `kick`, `snare`, `hat`, `tom` or `crash`.
- **`room`** is how much of a hall is heard behind sounds and music. Tracks and voices stay dry.

### Voices

`lines` are spoken by [Vois Studio](https://vois.so):

```json
"voice": {"provider": "vois", "voice": "narrators_ai_voices/morgan_vale", "engine": "fast", "language": "English"},
"captions": true,
"lines": [
  {"id": "hello", "start": 12, "text": "Did you hear that?", "actor": "hero"},
  {"id": "wait", "gap": 8, "text": "Wait here.", "actor": "hero", "voice": "cloned_mine", "volume": 1}
],
"actors": [{"id": "hero", "keys": [{"t": "hello.end+4", "expression": "surprised"}]}]
```

1. `bm voice --list` prints the voices and their engines.
2. `bm voice scene.json --dry-run` says what it would make and how many characters that is.
3. `bm voice scene.json` makes the recordings that are missing. It starts Vois Studio's service when it is not running, and stops it again.

Every line is a **beat**: `hello` is its first tick and `hello.end` the tick after its last, so keys, sounds, shots and other lines can follow the voice. A line without `start` follows the line before it after `gap` ticks. Vois Studio gives no times for single words, so make one line for each thing that something else waits for.

Recordings lie in `.bm/voice` beside the scene, named by a hash of the text, voice, engine and language, with their lengths in `lock.json`. Nothing but `bm voice` ever calls the service, and it never makes the same line twice. Until then `check`, `pose` and `render` guess a line's length from its letters and warn with `no_voice`. Run them again after `bm voice`, because the ticks move.

Writing recordings needs a paid Vois plan or export credits. `bm voice` finds the program by `$BM_VOIS`, then on the `PATH`, then in `/Applications/Vois.app`.

`captions` shows each line as a subtitle over the picture, in the first `font` of `assets`.

### Mouths

A line with an `actor` moves its mouth. Without a recording, or for a track of your own, say it on the actor:

```json
"say": [{"start": 24, "text": "Hello there!", "duration": 20, "style": "shout"}, {"track": "narration"}]
```

A `text` becomes mouth shapes at the speed of speech, and a `track` opens the mouth by its loudness; give both to put the words where the voice is. `style` is `talk`, `whisper`, `shout` or `sing`.

The rig needs a slot `mouth` with the attachments `a`, `e`, `o`, `m`, `f` and `rest`. Those that are missing are replaced by the nearest one, a closed mouth by the slot's default, and without `rest` the expression has the mouth back in pauses. `speech` in the rig names other ones, and a jaw: `{"slot": "lips", "shapes": {"a": "wide"}, "jaw": "jaw", "open": {"angle": 14}}`.
## Changing a scene

`bm patch scene.json changes.json` applies a JSON Patch (RFC 6902): `add`, `remove`, `replace`, `move`, `copy` and `test`, by the same pointers that notes use.

```json
[
  {"op": "replace", "path": "/actors/0/keys/1/bones/lower/angle", "value": -120},
  {"op": "add", "path": "/actors/0/keys/-", "value": {"t": 30, "x": 160}}
]
```

All steps are done or none. The file is written only when the result passes the check; otherwise the notes come back, with exit code 1, and the file stays as it was. `--dry-run` never writes.

## Notes from `bm check`

| Code | Meaning |
|---|---|
| `unknown_ref` | a name that nothing has; the hint gives the nearest one. For `actions`, a rig without `roles` |
| `duplicate_id`, `cycle` | a name used twice; something that hangs on, uses or extends itself, or holds what moves with it |
| `out_of_range` | a number outside its limits, or fields that do not fit together |
| `missing_attachment` | a name that neither the `default` skin nor every worn list of skins has |
| `bad_path`, `bad_color`, `bad_weights`, `bad_limit` | path data with its byte offset; a colour; mesh weights that do not add to 1; a minimum above its maximum |
| `ik_chain_too_long`, `ik_overlap` | more bones than lead to the tip; two chains on one bone |
| `spring_overlap` | a spring on a bone that another spring, an IK chain, a lock or a connector already moves |
| `key_order`, `duplicate_key` | keys not sorted by `t`; one property keyed twice at a tick |
| `bad_asset`, `unsupported_font` | a file that cannot be read; a font without TrueType outlines |
| `no_voice` | a warning: a line has no recording, so it is silent and may have another length |
| `empty_scene` | a warning: there is nothing to see |

Exit codes: 0 done, 1 invalid scene or file, or a fault under `critique --strict`, 2 wrong usage, 3 reading or writing, 4 encoder, 5 an export that would lose something, 6 the voice service. With `--json`, an error is one JSON object.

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

The name chooses the format: `.mp4`, `.webm` (keeps transparency), `.gif` (up to 50 frames a second), `.apng`, `.png`, `.jpg`, `.svg`. `%04d` in the name of a still writes a numbered sequence. `--size` stretches to fit. MP4 and WebM need `ffmpeg` on the `PATH`; nothing else does. A `.wav` holds the sound alone.

Two marks help you judge motion from one still (`.png` or `.jpg`):

```sh
bm render scene.json -o arc.png --frame 40 --onion 3:6 --trail hero/hand_r --frames 10:80
```

- `--onion N[:STEP]` lays N earlier poses (blue) and N later ones (orange), STEP ticks apart, behind the actors that move. N is at most 24.
- `--trail ACTOR/BONE` draws the path of the bone's tip as the still's camera sees it. There is a dot for each tick, so wide gaps are fast and dense dots are slow. Every tenth tick has a larger dot, and the still's own tick a white one. `--frames` limits the path.

The same scene always gives the same pixels on the same kind of processor.

## Other programs' files

`bm import` reads Pivot `.piv` (versions 2 to 5) and `.stk`, and Stick Nodes `.nodes`, `.nodemc`, `.stknds` and zips of them. `bm export` writes `.piv`, `.stk`, `.nodes` and `.stknds`. An export that would lose anything stops with exit code 5 and lists the losses; `--allow-lossy` writes it anyway.

It also reads StykAnimate's `.stkz`, `.styk` and `.stykmov`, as far as their layout is known: figures, their poses and keys, joins, images and the camera. Everything else is a note, among it text, clip frames, layers with their own timeline, rigs and styles. An image has no known place on its bone and holds the bone by its bottom corners. No file made by StykAnimate itself has been tried yet.

A Stick Nodes project holds shapes, brush strokes and images as pictures in front of or behind the lines of their actor. A `.nodes` figure has no pictures.

Files for Stick Nodes have only been read back by `bm` itself. No Stick Nodes app has confirmed them yet.
