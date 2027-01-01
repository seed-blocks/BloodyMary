# Writing scenes for `bm`

Written by `tools/docs.py` from `skills/bloodymary/references/`; change it there. The map of all features is `docs/features.md`, every field is in `skills/bloodymary/references/fields.md`.

# Scene, time and keys

Read this before you write keys by hand. It covers the canvas, time, easing, fonts and colours, the smallest scene, which value wins, and `bm patch`.

Contents: [Where to start](#where-to-start) · [Make a seamless loop](#make-a-seamless-loop) · [Files, fonts, paint](#files-fonts-paint) · [The smallest scene](#the-smallest-scene) · [Keys](#keys) · [Which value wins](#which-value-wins) · [Patch a scene](#patch-a-scene)

## Where to start

Rules marked *our preference* are a matter of taste. The others are checked by `bm critique` or built into `bm`.

| Question | Start with | Why |
|---|---|---|
| Frame rate | 24 for people and animals, 30 for text, charts and social clips | the tables of action timings assume 24. At 12 or 15, a dash, jump or slam can look jerky. At 60, the timing in seconds stays the same, but the file size and rendering time double |
| Canvas | 1920x1080; 1080x1920 for Shorts, Reels and TikTok; 1080x1080 for a feed | do not stretch one format into another with `--size`: write a second scene with its own framing |
| Safe area | 5% free on every side; in 9:16 also the top 12% and the bottom 20%, where the apps place their buttons (*our preference*) | `text_cut` reports letters outside the frame, but not letters behind a button |
| Length | `"duration": "last.end+30"`: 1 to 1.5 s after the last word or movement | a video that stops on its last word feels cut off |
| First frame | something is already visible: `ahead` for a figure, `prefill` for particles, a text that starts at 0 | it becomes the thumbnail. `blank` reports frames that show only the background |
| Timing | names instead of numbers: beats, `line.end+4`, `cut.contact-6` | when a voice gets longer or shorter, everything shifts with it |
| Keys | actions first, then 2 or 3 keys of your own | keys override actions, so many keys switch the acting off without telling you |

### Which ease to use

| Movement | Ease | Length |
|---|---|---|
| something enters | `expo` (fast, then settles) | 12 to 18 ticks |
| something leaves | `expo_in` | 8 to 14 ticks |
| a move from place to place, a slow turn, a camera move | `inout` | from 20 ticks to the whole shot |
| a logo, button or badge that lands with some life | `back`; for a joke `spring` or `elastic` | 12 to 24 ticks |
| something falls and bounces | `bounce` | 20 to 30 ticks |
| moving dashes, a turning wheel, a scrolling background | `linear` | any |
| a switch, a cut, a pose that snaps into place | `hold` | |
| several keys along one smooth curve | `auto` | |

Put the ease on the key where the movement **starts**. It applies until the next key of the same property. A common mistake is to put it on the last key: the movement is then `linear` and stops dead, which `critique` reports as `linear`. If two properties need different eases at the same tick, such as a steady rotation and a pulse, write two keys with the same `t` (`recipes/loop.json`).

### Make a seamless loop

1. Put the last key of every property on `duration`, with the same value as the first. For a rotating pattern, turn it by exactly one step of the pattern.
2. Play clips with `"mode": "loop"`. Waves repeat when `speed` times `duration` is a multiple of `length`. Dashes repeat when `dash_offset` moves by whole patterns.
3. Animate everything else with keys. Particles and springs do not loop: draw sparks or flames as shapes and key them. Let a spark jump back to its start while its `opacity` is 0.
4. Test it: set `duration` one tick higher, render the first tick and the old `duration` as stills, and compare the files. For a loop of 48 ticks, set 49:

```sh
bm render scene.json -o first.png --frame 0
bm render scene.json -o last.png --frame 48
cmp first.png last.png        # prints nothing when they are identical
```

Then set `duration` back. A GIF always repeats; 20, 25 and 50 `fps` fit its clock.

## Files, fonts, paint

- Fonts without a file: `lib:round` (friendly), `lib:serif` (a story, a brand), `lib:sans` (products, numbers), `lib:poster` (loud, narrow). They have Latin letters with their accents, digits, `€ £ ¥ % © °` and the usual quotes and dashes. For others take a TrueType file; one with CFF outlines (`.otf`) is refused.
- An asset of `type` `image`, `font` or `audio` has a `path` that counts from the scene file.
- Colours: `#rrggbb`, `#rrggbbaa`, or `$name` of a rig's palette. Four or five in one video are enough (*our preference*).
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

Most scenes do not need to write a rig at all: see [Use things again](#reuse-rigs-and-assets).

A `background` paint on the canvas is optional. Without one, WebM, PNG, APNG and GIF are transparent.

## Keys

A key contains only what changes. Each property has its own track, so a key that moves an arm does not hold the legs. Keep all keys of an actor in one list, sorted by `t`; several keys may share a tick. Everything that changes over time belongs in a key, including `opacity`, `scale` and the drawing order `z`: `{"t": 0, "x": 300, "z": 5}`.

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

```json
[
  {"op": "replace", "path": "/actors/0/keys/1/bones/lower/angle", "value": -120},
  {"op": "add", "path": "/actors/0/keys/-", "value": {"t": 30, "x": 160}}
]
```

Either all steps are applied or none. `bm` writes the file only if the result passes the check. Otherwise it prints the errors, exits with code 1 and leaves the file unchanged. The scene itself may have errors before the patch, so you can use one to repair it. `--dry-run` never writes.

# Look, cast, place, shots and words

Read this for every video with characters. `look`, `cast`, `place`, `shots`, `words`, `fight`, `prop` and `chart` take one line each; here are all their options.

Contents: [Layers, bones and slots](#layers-bones-and-slots) · [Where to start](#where-to-start) · [Reference](#reference)

## Where to start

- **Begin here for every video with figures.** `cast`, `place`, `look`, `shots`, `words` and `fight` cost one line each. Write your own rigs only for what they do not have.
- **`cast`, `lib:humanoid` or `bm rig`?** `cast` for anyone who can be drawn by lot. `bm rig` when the figure exists as a picture. `lib:humanoid` with `extends` only when you must change single bones or slots.
- **Cast on purpose.** The judges of our test marked down videos whose figure was not the person asked for: an old keeper who came out young and slim. Say `as`, `build`, `hair`, `wear` and `extra` whenever the request names an age, a job or a character: `{"as": "grandma", "build": "old", "hair": "bun", "wear": "cardigan", "extra": ["glasses"], "seed": 4}`. Then look at one still, and try three seeds.
- **The same person again:** copy the `cast` with its `seed`, and `size`. There is nothing to put into the library.
- **Look:** `soft3d` for friendly, children, products; `ink` for action and comics; `paper` for stories and craft; `print` for retro and posters; `night` for tension; `flat` for diagrams and interfaces (*our preference*). One look for the whole video.
- **Place:** the ground is where actors stand; leave `y` out and they stand on it. Choose a `time` for the feeling: `day` is open, `sunset` warm or grave, `night` tense or tender.
- **Which place:** `meadow` for animals, play and health; `street` for errands, shops and meetings; `room` for talks, families and work at home; `forest` for quests and danger; `stage` for announcements and performers; `sky` for flying and dreams; `studio` (one plain colour, set `color`) for explaining and products; `temple` for fights and legends.
- **Which style of `words`:** `title` for names and claims, `plain` for captions and headlines over a chart, `party` for birthdays and prizes (it brings confetti), `shout` for one or two words that hit.
- **Which `prop`:** the thing the sentence is about, one at a time: `gift` for a surprise, `bulb` for an idea, `laptop` or `phone` for software, `ball` and `goal` for sport, `chair` and `table` to furnish, `bottle`, `cup` and `book` for daily life. In the hand (`holds`): `sword` and `staff` for fighters, `umbrella` for rain, `balloon` and `flower` for children and love, `lantern` for night.
- **Size:** whole figures 0.45 to 0.65 of the frame's height, so 500 to 700 px at 1080. Below 3% critique says `tiny`; at 1 to 2 of 10 the face cannot be read. Someone alone who talks to the viewer is framed close by itself when you leave `size` and `shots` out: do that.
- **Words beside a speaker** go to the free side by themselves. At most 3 short lines, out before the next ones come in.

## Reference

One line each for what makes a video look drawn and directed. `bm` writes them out as plain layers, rigs, keys and effects before it checks the scene, so everything below can be mixed with them. What you write yourself wins: your keys stay beside those of a flight or a fight, your `camera.shots` stay where a named shot starts at the same tick, and a face or `guard` that you give a fighter is kept. Notes name the line that you wrote, such as `/shots/2` or `/fight/blows/1`. Of two `shots` that start together the later one is seen, with a warning. All short fields of a scene can write out 48 MB together, which is about two hundred people.

```json
{
  "canvas": {"width": 1280, "height": 720}, "duration": 260,
  "place": {"name": "temple", "time": "sunset"}, "look": "ink",
  "actors": [
    {"id": "kai", "cast": "fighter", "size": 330, "keys": [{"t": 0, "x": 330}]},
    {"id": "ren", "cast": {"as": "swordsman", "hair": "long"}, "holds": "sword", "facing": "left", "size": 350, "keys": [{"t": 0, "x": 930}]}
  ],
  "shots": [{"type": "wide"}, {"type": "eyes", "on": ["ren", "kai"], "start": 12, "duration": 14}],
  "fight": {"between": ["kai", "ren"], "start": 28, "blows": [
    {"by": "ren", "blow": "slash", "then": "dodge"}, {"by": "kai", "blow": "kick"},
    {"by": "ren", "blow": "slash", "then": "shatter"}, {"by": "kai", "blow": "punch", "then": "down"}]}
}
```

The places, each `{"place": NAME}`:


The looks, on one and the same figure:


- **`look`** on the scene, a layer or an actor: `flat`, `soft3d` (rounded, with rim light and a shadow on the ground), `ink` (outlines, one hard shade), `night`, `paper` (cut sheets), `print` (dots) or `none`. As an object it takes `style` and amounts that multiply what the style has, 0 to 4: `volume`, `rim`, `shadow`, `line`, `grain`, `haze`, `vignette`; and the colours `air`, `ground` and `grade`. The scene's `light` says where the light is; a `yaw` past 90 puts it behind the figures. Figures are rigs with `roles`; liquids take the light too, without a shadow; texts and layers of the `screen` stay as they are.
- **`cast`** on an actor, in place of `rig`: a kind, or `{"as", "seed", "age", "hair", "wear", "build", "extra", "palette"}`. What you leave out is drawn by lot from the `seed`, or from the actor's id. Keep the seed to have the same person again.
  - People, and a machine: `robot`, `woman`, `man`, `girl`, `boy`, `teen`, `teacher`, `scientist`, `grandma`, `grandpa`, `fighter`, `swordsman`, `hero`, `boss`.
  - `age`: `child`, `teen`, `adult` or `old`. It sets the proportions, the face, how bent someone stands and how fast they go, for any kind: `{"as": "man", "age": "old", "build": "round"}`. Without it, the kind says it.
  - `hair`: `plait`, `ponytail`, `bob`, `long`, `bun`, `curly`, `spiky`, `short`, `swept`, `buzz`, `bald`, `pigtails`, `wisps`, `topknot`. `wear`: `jacket`, `cardigan`, `tee`, `hoodie`, `suit`, `dress`, `gi`, `coat`, `lab`, `vest`, `overcoat`, `apron`, `pyjamas`. `build`: `slim`, `broad`, `round`, `tall`, `small`, `old`. `extra`: `glasses`, `beard`, `moustache`, `headband`, `earrings`, `scarf`, `cap`, `beanie`, `nightcap`, `big_beard`, `backpack`, `peg_leg`. Key the `length` of the bones `beard_1` to `beard_3` down to trim a `big_beard`.
  - Animals: `dog`, `cat`, `horse` (a breed by lot), `fox`, `wolf`, `bird`, `spider`; `puppy`, `beagle`, `golden`, `husky`, `corgi`, `terrier`, `dalmatian`, `shepherd`, `spaniel`; `ginger`, `tabby`, `tuxedo`, `siamese`, `blackcat`; `bay`, `chestnut`, `blackhorse`, `grey`, `palomino`, `pinto`. Dogs, cats, foxes and wolves turn to the viewer with `"gaze": {"camera": true}`.
- **`view`** `front` or `side`. To show someone from behind or turn them round, key `turn` ([characters.md](#turn-round-and-look-back)). Someone who has a line or talks, presents, counts, waves or shrugs, and stays where they are, is built from the front and looks at the viewer; everybody else is in profile. A single one without `size`, shots or a camera of your own is close, from the waist up, and leaves room for a `chart` or `words`. From the front, `present` opens the arm to the right (`"facing": "left"` turns that round), `point` takes the arm on the side of its mark, and `count` holds the hand beside the head.
- **Lines act by themselves.** Whoever has a line and nothing else to do, or only sits, talks with the hands while it runs. People without a line look at who speaks, and nod.
- **`ahead`**: the ticks by which the clock of an actor is ahead when the video starts, so that it is already in full gallop, or already sits. Its keys, actions and contacts count from its own beginning; what it says is heard on the clock of the video, and so are the names of moments and lines.
- **`size`** is the height in pixels and **`facing`** `left` or `right`. The first key gets a place on the ground when it has none. **`holds`** puts a `sword`, `staff`, `umbrella`, `cup`, `book`, `phone`, `balloon`, `flower`, `lantern`, `letter`, `scissors` or `comb` in the front hand. It is seen while its holder is.
- **`prop`**, in place of `rig`, makes the actor a thing: any of those, or a `goal`, `ball`, `bottle`, `gift`, `laptop`, `bulb`, `chair` or `table`, with `{"as", "color"}` and a `size`. It stands on the ground; the place of a ball is its middle. The point `top` is its upper end.
- **`flights`** on such a thing: `[{"start": "shot.contact", "by": "kid", "to": {"x": 1900, "y": 330}, "height": 90, "duration": 34, "spin": 3, "bounces": 2}]`. It flies as gravity has it and hops when it lands on the ground. `by` on the first one lays it before the foot of that actor, unless its own first key has a place. `duration` is 2 ticks or more, and `bounces` 0 to 6. Struck again in the air, it takes the new way. A `kick` with `"low": true` strikes what lies on the ground; without it the foot comes at the height of the hip, 0.43 of the figure's `size` ahead.
- **`place`**: `meadow`, `street`, `room`, `forest`, `stage`, `sky`, `studio` or `temple`, or `{"name", "time", "seed", "color", "ground"}`. `time` is `day`, `sunset`, `night` or `dawn`. It brings its light. Actors without a `layer` stand in it, on the layer `stage`.
- **`shots`** are `{"type", "on", "start", "duration", "zoom", "strength"}`. `start` can be a moment such as `"finish.contact"`.
- On your own `rig`, `size` sets the height of the artwork at rest in pixels. Without it the rig keeps its drawn height. Named shots measure the front drawing (or the first view) with scale, turns and flips inherited at the cut, and aim at the `head` role or the top of the artwork.

| Shots | |
|---|---|
| `wide`, `medium`, `close`, `two` (`on` two actors), `follow` | the camera from `start` until the next one |
| `push_in`, `pull_out`, `over_shoulder` (`over`), `whip` | a move of the camera |
| `flight` (`on` a thing) | the camera goes along with it |
| `eyes` | the eyes of one or two people across the frame |
| `impact` | the stop, the frames of ink, lines, shake and pieces of a blow. `strength` 0.1 to 3, and `material`: `dust`, `steel`, `stone`, `wood`, `glass`, `leaves`, `sparks` |
| `speed_lines`, `rush` (nothing behind but speed), `smear`, `debris` | one of these alone |
| `slow` | plays the action `of` this id `by` times as slowly |

- **`fight`** is a list of `blows`, each `{"by", "blow", "then", "after", "strength", "id"}`: a `punch`, `kick`, `slash`, `thrust` or `slam`, and then `hit`, `block`, `dodge`, `stagger`, `shatter` (the weapon breaks) or `down`. It walks the two up to each other so that every blow lands, and frames it, unless `"camera": false`. Both keep a low guard between the blows, which `"guard": true` gives any figure. The blows are actions named `blow_1`, `blow_2` and so on.
- **`words`**: `[{"text", "start", "end", "style", "x", "y", "size", "color"}]` in the first font of `assets`, or in one of the library; `style` is `title`, `plain`, `party` or `shout`.
- **`chart`**: bars that grow: `{"title", "values", "labels", "base", "prefix", "start", "each", "x", "y", "width", "height"}`. With a `base`, a counter shows the sum and each bar names its gain; `unit` says what plain numbers in `labels` count (`Year`). `start` can be a list with one tick for each of the first bars, and they are the actors `bar_0`, `bar_1` to point at.

- **Fonts** that need no file: an asset with the path `lib:round`, `lib:serif`, `lib:sans` or `lib:poster`. What they hold: [basics.md](#files-fonts-paint).

`examples/studio` has eight videos made this way, each in fewer than 60 lines.

## Layers, bones and slots

For the moment when you add to what the short way draws, or change it. `bm pose scene.json --frame 0` prints the same for your own scene: every actor with its bones, slots and bounds.

**Layers of a place,** back to front. Your actors stand on `stage`. The ground is at about 0.84 of the canvas height; set it by `"place": {"name": "street", "ground": 900}`.

| Place | Layers |
|---|---|
| `meadow` | `place_sky place_clouds place_far place_mid place_trees place_ground stage place_front` |
| `street` | `place_sky place_clouds place_city_0 place_city_1 place_houses place_ground stage` |
| `room` | `place_wall place_ground stage` |
| `forest` | `place_sky place_clouds place_wood_0 place_wood_1 place_wood_2 place_beams place_ground stage place_front` |
| `stage` | `place_drop place_ground place_beams stage place_front` |
| `sky` | `place_sky place_clouds place_bank_0 place_bank_1 stage place_front` |
| `studio` | `place_ground stage` |
| `temple` | `place_sky place_clouds place_far place_mid place_trees place_gate place_ground stage place_front` |

- A layer of your own in `layers` lies in front of all of them. Give it `parallax` 1.5 to 3 for posts and leaves that pass close to the camera.
- To put something between two of them, use the layer's name for your actor: `"layer": "place_trees"`.
- To change one, list **all** of them in `layers` in this order, with your values on that one. Listing only one moves it to the front.
- The sun, the moon and the stars cannot be taken out. Choose another `time` or `seed`, or cover them with an actor on `place_clouds`.
- There is no switch for the light of a room. Lay a layer with `"blend": "multiply"` and a dark rectangle over it, and key its actor's `opacity`; for the lamp's light a layer with `add` and a radial gradient, `opacity` 0.3 or less.

**Bones of a person:** `hip spine chest neck head face`, `upper_arm_l forearm_l hand_l`, `thigh_l shin_l foot_l`, the same with `_r`. In profile `_l` is the near side and `hand` `f`; the ik chains are `hand_l hand_r foot_l foot_r`, and so are the points in the hands. **Of a dog, cat, fox, wolf:** `croup back_1 back_2 withers neck neck_top head jaw tail_1` and so on, with the chains `foot_fl foot_fr foot_bl foot_br`.

- An arm bone counts from the chest, which points up: `upper_arm_l` at 180 hangs down, 90 points forward, 0 up, -90 back. `forearm_l` counts from the upper arm: 0 is straight, -90 bends it forward.
- Slots to tuck things under: `fingers_l`, `hand_l`, `forearm_l`, `head`, `collar`, `torso`.
- Colours of `cast` people: `skin hair top trim shirt pants shoe accent scarf iris blush`. `accent` is for what they wear on top: headband, cap, scarf. The shades follow by themselves.
- What `holds` puts into the hand swings with the arm. To keep an umbrella or a balloon upright, make it an actor of its own: `{"id": "umbrella", "prop": "umbrella", "attach": {"actor": "ana", "point": "hand_l", "under": "fingers_l", "inherit_rotation": false}, "keys": [{"t": 0, "x": 0, "y": 0, "scale": 1}]}`. With `attach`, `x` and `y` count from the hand: write 0, or it goes to the ground. `scale` sizes it, `size` does not.
- Something that no `cast` or `prop` has (a mask, a crate, a rope): a rig of one `shape`, hung on `face`, `chest` or a hand by `attach`. x runs along the bone, y across it, in pixels of the figure's drawing.
- Things of the place stand at fixed spots, and `bm pose` names them: `place_lamp_0` and so on. Your scene cannot key them; draw a lamp that goes on and off yourself.
- `y` of `words` is the line on which the letters stand, and `x` is their middle. Capitals are about 0.75 of `size` high in the font `poster`: to centre them on 540 at size 200, write `y` 615.
- `rotation` turns an actor around the place where it stands, not around its middle.

# People: gestures, faces and hands

Read this when people act: gestures, facial expressions, gaze, moods, poses, holding things, and feet that stay in place.

Contents: [Where to start](#where-to-start) · [Colours of `lib:humanoid`](#colours-of-libhumanoid) · [Acting with the face, hands and body](#acting-with-the-face-hands-and-body) · [Turn round and look back](#turn-round-and-look-back) · [Attach one actor to another](#attach-one-actor-to-another) · [Keep feet from sliding](#keep-feet-from-sliding)

## Where to start

| They should show | Take | Hold |
|---|---|---|
| greeting | `wave` with `"hand": "b"` when they face the viewer, since the near hand crosses the face | about 1.5 s |
| explaining | `talk` for the line, and one clear gesture at its main word | the line |
| "this here" | `point` with `at`, bound to the word: `"start": "price+4"` | to the end of the line |
| a list | `count` with `n`, then `present` toward the words | the line |
| not knowing, giving up | `shrug` | 1 s |
| no | `shake_head`, stronger with `stop` | 1 s |
| shock | `gasp`, `face` `surprise` 0.8. `gasp` lifts both hands to the face: with a thing in the hand take the `face` alone, or `stare` | 1 s before anything else moves |
| failure, shame | `facepalm`, then `mood` `sad` | 1.5 s |
| victory | `cheer`, `"pose": "@triumph"` | 1.5 s |
| thought | `think`, `gaze` away from us, then back at the answer | 1.5 to 2 s |

- **One gesture for a sentence.** A gesture on every word looks nervous.
- **The face first, then the hands, then the words.** Key `face` and `gaze` 4 to 8 ticks before the gesture and the line they belong to (*our preference*, and how people do it).
- **`joy` 0.3 to 0.4 while someone talks.** From about 0.6 on it is an open grin, also in the pauses. With no feeling at all a silent face stares: give it 0.2.
- **`gaze` always.** `{"camera": true}` for whoever talks to the viewer, the other person in a dialogue, the thing they point at.
- **Give the moment room.** In the blind test 16 of 52 lost votes said that the moment the video is for was skipped, hidden or fell flat. Hold still for half a second before it, show it in a closer shot, let the reaction last a second, and put no smoke, flash or word over it.
- **Puppets.** 23 of those votes said that figures moved like puppets, or that limbs, hands and hair broke. What helps: `move` and actions instead of keys for single bones; no arm that hangs still while the other one talks; feet on the ground or a real `jump`; look at every strip of a fast move and shorten what breaks.
- A figure from your own art, in parts or as a sheet of sprites: [sprites.md](../skills/bloodymary/references/sprites.md), from cutting to the rig. The brief for an image model that paints it: [prompts.md](../skills/bloodymary/references/prompts.md). From one whole picture: `bm rig`, [rigs.md](#rigs-reuse-and-the-library).
- A figure in profile (`"view": "side"`) for walking, fighting and talking with each other; from the `front` for talking to the viewer.

### Moods and poses

- `mood` is for a whole scene, `face` for a moment. `proud` for a winner or a boss, `tired` after work, `sad` for a loss, `happy` for a stroll, `angry` before a fight, `scared` in the dark, `sneaky` with the style `sneak`, `drunk` for comedy only. Begin with an `amount` of 0.6.
- A pose with `@` is for a figure that is seen in it for a second or more, blended in over 8 to 12 ticks with `inout`. To stand: `stand`, `contrapposto` (at ease), `hero` (strong), `ready` (about to act), `lean_wall`, `relax`. To sit or lie: `sit_chair` (needs a chair of its height), `sit_floor`, `lie`, `slump` (given up). To speak without words: `think`, `cross_arms` (no), `hands_on_hips` (well?), `shrug`, `present`, `point`, `wave`, `salute`, `bow`, `facepalm`, `phone`. Large feelings: `triumph`, `star`, `dance`, `cower`, `pray`, `kneel`, `kneel_both`. In the middle of an action, for a still or a freeze: `run`, `walk`, `jump`, `land`, `lunge`, `crouch`, `sneak`, `fall`, `throw`, `punch`, `guard`, `kick`, `push`, `pull`, `reach_up`, `stretch`.
- For something that should be seen as a movement take the action of that name, not the pose.
- `hands`: `grip` for a thing that is held, `fist` for anger, `open` for explaining, `flat` for stop or a table, `point` with `point`, `thumb_up`, `peace`, `three`, `four` as signs (hold 1 s, near the face), `claw` for monsters, `relaxed` for the rest.

- **Age and build make the person.** `"age": "old"` on any kind, `"build": "round"`, `"wear": "overcoat"`, `"extra": ["beanie", "peg_leg"]`, `"hair": "plait"`, `"big_beard"`: ask for them before you draw anything by hand. A part drawn by hand breaks in motion.

### Hold and use things

| Action | Use |
|---|---|
| `reach` | `at` a place, with `busy` for work there (cutting, painting) or `take` for a thing; `"give": "boy"` hands over what is held. Set `hand` to `f` or `b` to override the choice of arm. |
| `read stare` | reads what is in the hand; stops and looks at the viewer |
| `hang climb` | leap to an edge and hold on, `slip` for a fright; pull up over it |

### The key moment

- Show the act itself: the hand on the handle (`reach`), the cut, the catch (`hang`). Never put smoke, a dissolve or a cut in its place.
- Time what follows by the act: `"start": "open.contact+8"`.
- After a surprise hold everybody still for a second (`stare`, or a face alone). The laugh is there, not in the next gag.
- Three beats read better than one long one: see it, do it, feel it. Give each its own face key.
- Things hidden by the dark must be `visible: false`, or a dark layer shows them faintly and gives the joke away.

## Colours of `lib:humanoid`

`skin skinshade skinline lid blush blushline`, `hair hairlight hairdark brow`, `iris irisdark`, jacket `top sleeve shade trim`, `shirt`, `scarf scarfshade`, `pants pantshade`, `shoe shoetoe shoeline sole`, `mouth tongue lip ink white whiteshade`. Change a colour together with its shades, or the shading looks dirty. The skin `short` is short hair.

## Acting with the face, hands and body

```json
{
  "keys": [
    {"t": 0, "x": 300, "y": 500, "mood": {"type": "tired", "amount": 0.6}, "gaze": {"actor": "bob"}},
    {"t": 40, "face": {"joy": 0}},
    {"t": 50, "face": {"joy": 0.8, "surprise": 0.3}, "hands": {"f": "open"}},
    {"t": 90, "ease": "inout", "pose": "@hero", "gaze": {"camera": true}}
  ]
}
```

- **`face`** mixes `joy`, `sad`, `anger`, `fear`, `surprise`, `disgust`, `smirk` and `focus`, each 0 to 1, and `closed` shuts the eyes. The parts move and the mouth changes its curve; the eyes start, then the brows, then the mouth. One that is not stated keeps its value, so write `"joy": 0` to end it.
- **`gaze`** is `{"actor"}`, `{"x", "y"}` or `{"camera": true}`. The eyes leap first, then the head turns, then the chest. `"head": 0` moves the eyes alone, and `{}` ends it, which also saves work in a long scene. The head can look back over its shoulder.
- A face blinks, darts its eyes and breathes by itself. `"alive": false` stops that, and no `freeze` holds a blink.
- **`mood`** is `proud`, `tired`, `sad`, `happy`, `angry`, `scared`, `sneaky` or `drunk`. It changes posture and face from its key on, over time when a later key has another amount, and the pace and swing of every `move` that starts under it.
- **`hands`** sets the front (`f`) and back (`b`) hand to `open`, `relaxed`, `fist`, `point`, `grip`, `flat`, `thumb_up`, `peace` or `claw`; the starter also has `three` and `four`.
- **`pose`** with an `@` takes a pose of the library, on any rig with `roles`: `stand`, `hero`, `contrapposto`, `ready`, `lunge`, `crouch`, `fall`, `sit_floor`, `sit_chair`, `lean_wall`, `slump`, `triumph`, `think`, `cross_arms`, `hands_on_hips`, `salute`, `bow`, `kneel`, `kneel_both`, `pray`, `point`, `wave`, `shrug`, `run`, `walk`, `jump`, `land`, `throw`, `punch`, `guard`, `kick`, `push`, `pull`, `reach_up`, `cower`, `sneak`, `stretch`, `relax`, `lie`, `star`, `dance`, `present`, `phone`, `facepalm`. `"mirror": true` swaps the sides. They blend like your own poses. A mistyped name lists the near one.



A gesture is an action. While a `move` runs, only the upper body acts and the feet go on. Give it a `start` inside the move.

```json
{
  "actions": [{"type": "move", "to": 700}, {"type": "wave", "start": 14}, {"type": "sit", "start": 90}, {"type": "talk", "duration": 96}]
}
```

| Actions | |
|---|---|
| `wave`, `point`, `beckon` | `hand` is `f` or `b`; `point` takes `at`: `{"actor"}` or `{"x", "y"}` |
| `nod`, `shake_head`, `look` | `look` needs `at` and goes back after its `duration` |
| `shrug`, `stop`, `clap`, `think`, `facepalm`, `salute`, `present`, `cross_arms`, `hands_on_hips`, `pray`, `plead` | `duration` is how long it is held or repeated |
| `count` | `n` 1 to 5 on the fingers |
| `talk`, `phone`, `type` | go on for `duration`; `talk` beats time with hands and head and moves a mouth that has no voice |
| `laugh`, `cry`, `gasp`, `tremble` | bring their face with them |
| `bow`, `cheer`, `push`, `pull`, `throw`, `catch`, `drink`, `carry` | `throw` takes `to` and lets go 16 ticks in at 24 a second; `catch` closes after 13 |
| `sit`, `kneel`, `lean`, `pose` | stay until the next move or whole-body action. The seat is 0.45 leg lengths behind and half a leg high. `lean` takes `on`, a place for the hand; `pose` takes `name` and `mirror` |

`intensity` 0 to 2 sets how large all of this is. A key of your own for a hand, the face or the gaze, from the start of a gesture on, stays through the rest of that gesture.

A rig of your own names its parts for this, as slots:

```json
{
  "face": {"head": "face", "brow_l": "brow_l", "brow_r": "brow_r", "eye_l": "eye_l", "eye_r": "eye_r", "pupil_l": "pupil_l", "pupil_r": "pupil_r",
           "lid_l": {"upper": "lid_l", "lower": "under_l"}, "lid_r": {"upper": "lid_r", "lower": "under_r"}, "mouth": "mouth", "nose": "nose"},
  "hands": {"f": "fingers_l", "b": "fingers_r"}
}
```

Every part is optional, and so are `jaw`, `cheek_l` and `cheek_r`. `head` is the bone whose `yaw` turns the head; put eyes, brows and mouth on bones of their own in front of it (`z`), and they stay on the face as it turns. Brows and pupils move as they are. For the rest, draw the form of a feeling as a part of the same slot, named `joy`, `sad` and so on, with the same path commands as the default part; a lid closes toward its part `closed`. A mouth for speech has the parts `rest`, `a`, `e`, `i`, `o`, `u`, `m`, `f` and `l`.

`examples/acting.json` is a minute of all this.

## Turn round and look back

`turn` sets the direction of a person from `cast` in degrees: `0` faces the viewer, `90` looks right, `180` faces away, `-90` looks left. Key it like any other value. In a large turn the feet step round by themselves. `gaze` is independent of it: the eyes move first, then the head, and the chest and feet follow only as far as needed.

```json
{
  "canvas": {"width": 1280, "height": 720, "fps": 24},
  "duration": 130,
  "place": "room",
  "actors": [
    {"id": "mia", "cast": {"as": "woman", "seed": 8}, "view": "front", "size": 460,
     "keys": [
       {"t": 0, "x": 640, "turn": 180},
       {"t": 20, "gaze": {"camera": true}},
       {"t": 50, "turn": 180, "ease": "inout"},
       {"t": 78, "turn": 0}],
     "actions": [{"type": "wave", "hand": "b", "start": 86}]}],
  "shots": [{"type": "wide"}],
  "audio": {"auto": true}
}
```

Hold the old direction with a second key, as at tick 50, or the turn starts at tick 0. Allow at least twelve ticks for a large turn. `"gaze": {}` releases the look. A rig from `lib:humanoid` needs `"turnaround": {}` to do this; for your own drawings, see [sprites.md](../skills/bloodymary/references/sprites.md#turnarounds).

## Attach one actor to another

```json
{"id": "sword", "rig": "sword", "layer": "main",
 "attach": {"actor": "hero", "point": "hand_l", "under": "fingers_l"}}
```

`under` draws the sword just below that slot of the hero, so it sits between palm and fingers. A `point` must be in the parent's `default` skin. The child follows position, turn, mirror and scale unless you switch the last two off.

## Keep feet from sliding

Use a `move` action. Or key the foot targets in world space, or use a clip with actor-space targets and move the actor at the clip's own speed. The starter's `walk` covers 8.054 pixels a tick, and its `run` 25.53. To test it, `bm pose scene.json --frame 0 --trail hero/shin_l` prints that tip at every tick: x must not change while the foot is down.

### Contacts

A contact pins the end of an IK chain to a place for a while, whatever the keys say. It goes on the actor:

```json
{
  "contacts": [{"ik": "foot_l", "start": 10, "duration": 40,
                "target": {"actor": "titan", "bone": "forearm", "x": -20, "y": -5}}]
}
```

- The place moves with the other actor's `bone` or `point`. `x, y` run along and across it and scale with that actor. Without an `actor` they are a place on the canvas.
- Without a `target`, the end stays where it is on the canvas at `start`. Use that to plant a foot.
- `fade_in` and `fade_out` are 2 ticks. `fade_in` counts only with a `target`. `"rotation": false` lets the chain's `foot` turn freely; otherwise it keeps the turn it had at `start`, counted from the target.
- A place out of reach is not held. `bm pose` shows the gap as the chain's `error`.

# Actions: moving, jumping, fighting

Read this when a character walks, runs, jumps, climbs, picks something up or fights, or when something else has to happen at the moment of a step or a blow.

Contents: [Where to start](#where-to-start) · [Actions](#actions)

## Where to start

- **Going somewhere:** `move`. Leave out `duration`: the natural pace is for a walk about 0.64 of the figure's height a second, so someone of 500 px needs 3 s for 1000 px. Too far for the time? Start with `ahead` or nearer, or take `run`; a long `duration` makes slow motion, a short one skating legs.
- **Never the clips `walk` and `run` on an actor that also moves by keys:** the feet slide unless both speeds agree. `foot_slide` tells.
- **A fight:** `fight` with a list of blows first. It places the two, times the answers, stops them and frames it. Write actions by hand only for what it cannot do.
- **Between a wait and a blow:** wait 1 to 2 s, two quick blows, wait, the last one. Even trading looks like a dance (*our preference*). At least one `dodge` or `block`; one `down`, at the end, `strength` 1.5.
- **Hit-stop:** `stop` 2 to 3 for a jab, 5 to 6 for the last blow, with `stops` naming the other one.
- **After the last blow** hold for 1.5 to 2 s.

### Choreograph a blow by hand

1. **Distance.** At the height that `cast` gives, from the hips a fist reaches about 0.43 and a foot 0.46 of the figure's `size`; a sword adds its own length. Closer than a third of the `size` the bodies run into each other. Measure: `python3 scripts/moment.py scene.json jab.contact ash/hand_l bo/chest` prints the tick and the gap. Then look at a still of that tick: a gap shows most in the frozen frame.
2. **One clock.** Give the blow an `id`. The other one reacts at its contact: `{"type": "hit", "start": "jab.contact"}`; a `block` starts 6 ticks before it.
3. **Where a blade is at the contact:** `across` and `thrust` have it in the chest; `down` has already passed to the hip; `up` stands over the head. `across` with `heavy` is the one to finish with.
4. **Weight.** The shot `impact` on whoever is hit, or `camera.motion` `impact` and one effect of `size` 0.4 to 0.7 at the point of contact. A burst over both figures hides the very blow it should sell.
5. **Shots.** Eyes or blade before the exchange and before the finish. Purely from the side "like a platform game" cost five votes.
6. A `jump` with `flip` needs clear air: go over the other one with `height`, never through.

### Limits of actions

- **`push`, `pull` and `carry` move only the figure's body.** Move the thing by keys of its own over the same ticks, and hold the hands to it by `contacts` with a `target` on it, 0.3 of the figure's `size` above the ground or higher.
- **`hang` and `climb` are for an edge that stands still.** Nothing swings on a rope by itself: pin the hand by `contacts` to the rope's bone, key the actor's `x`, `y` and `rotation` as a pendulum, and leave the legs to a pose such as `@fall`.
- **From walking by actions to flying by keys: take two actors.** Later `x` and `y` keys also bend the way before them, back to the key before, and the feet stay planted below. Give a second actor the same `cast` with the same `seed`, let it wait at the take-off with `"visible": false`, and at that tick switch the `visible` of both. Hung-on things do not vanish with their actor: switch theirs too.
  With one actor it goes nearly as well when the walk is short: `x` keys with `"ease": "inout"` at the first tick and at the **last tick of the `move`**, a `y` key with `hold` at the first, and `ik` of both feet with `mix` 1 there and 0 four ticks later. The feet then miss by a few pixels.
- **A key for an arm holds through one action.** The next action takes the arm back: write the key again at its first tick.
- **`jump`:** `height` is how far the hips rise above where they were. To land on something, `to_y` is its top, and `height` at least its height plus a third of the figure's `size`.
- **The clock:** after a `freeze`, `contacts`, keys and actions of that actor come later by its length; so do `ahead` ticks earlier. Names (`grab.contact`) count both, numbers do not. `slow` stretches only the action that it names, not the others in the picture.
- **Single steps have no names.** To let something happen when a foot lands, take the `step` lines of `bm render scene.json -o mix.wav`, or `bm pose --frames A:B --actor ID` and look where the foot's tip stops.
- An animal's `pounce` has only `start` and `end`, and `end` is when it stands again: the paws come down after about two thirds of it (tick 36 of 53 for a dog over 600 px). Look at that tick in a strip before you set the victim's fall on it.

## Actions

An action asks for acting in one line, and the engine writes the keys.

```json
{
  "actions": [
    {"type": "move", "start": 0, "to": 900},
    {"type": "move", "to": 1600, "style": "run"},
    {"type": "slash", "id": "cut", "stop": 4, "stops": ["foe"]}
  ]
}
```

The rig needs `roles`. `bm new humanoid` has them; any other rig gets them like this:

```json
{
  "roles": {"hip": "hip", "spine": "spine", "chest": "chest", "neck": "neck", "head": "head",
            "hand_f": "hand_l", "hand_b": "hand_r", "foot_f": "foot_l", "foot_b": "foot_r", "sole": 10}
}
```

Hands and feet are names of **IK chains**, `f` for the near or leading side and `b` for the other. `neck`, `weapon` (a bone in the front hand) and `sole` (pixels from the ankle down to the ground) are optional. The rig faces right and stands upright at rest. All sizes come from the length of its legs.

- `start` counts in ticks. Without it, an action begins when the one before it in the list ends. List actions by `start`.
- `move` goes to `to` in x, from where the actor is or from `from`. `style` is `walk`, `run`, `sneak`, `march` or `sprint`, and `speed` 1 is the natural pace of that style. `duration` sets the time instead. `lean` adds degrees, and `energy` 0 to 2 the size of the swing.
- Feet are planted on the canvas, so they do not slide. A move that follows another the same way takes over its pace. The figure turns to the way it goes; `"face": "right"` makes it walk backwards to the left.
- The body has weight: the trunk, the head and hanging arms follow a start, a stop and an arm that is held out, and swing out after it. Who waits shifts from leg to leg. `"weight": 0` in the `roles` of a rig turns that off, for a machine or a puppet. `stoop`, 0 to 1, rounds the back in all that it does, and `pace` 0.2 to 3 multiplies its natural speed.
- `"path": [{"x": 0, "y": 300}, {"x": 400, "y": 260}]` gives the height of the ground.
- `dash {to}`, `jump {to_x, to_y, height, air: tuck|arch|reach|flip}` and `land` travel and come down. `crouch`, `fall` and `get_up` change the stance, and the next action starts from there. `"thrown": 260` on a `fall` carries the figure that many pixels back through the air first.
- `hang {at, slip}` leaps to an edge, catches it with both hands and hangs there; `at` is the corner of the edge, and `slip` lets one hand slide off and catch again. `climb` then pulls up over it. Their `contact` is the catch, and the first foot on top. Start `hang` at `"run.settle"` of the run before it to leap at full speed.
- `reach {at, hand, busy, take, give}` brings a hand to a place and keeps it there: a handle, a lamp, someone's hair. The body leans, steps or bends its knees as far as that needs. `busy` keeps the hand at work there. `take` with `"at": {"actor": "bottle"}` picks up that thing, which then hangs in the hand as the actor `bottle_held`. `"give": "boy"` hands over what the actor `holds`, and the boy reaches for it by himself; both need a `cast`. The hand arrives at `contact`. A place farther off than an arm, a lean and a step is not reached.
- A `take` or `give` needs at least two ticks. Leave both actors free to reach. The thing changes hands at the giver's `contact` tick, even after a freeze. Give a thing you picked up with the same hand that took it. From the front the nearer hand takes it unless you name `hand`. The thing keeps its world size. When the clocks differ or the prop cannot use `attach.transfer`, it changes hands under the closing fingers without the short settling move.
- `read` holds the thing in the front hand up with both hands and follows the lines. `stare` stops and looks at the viewer: use it for the moment after a surprise.
- `draw`, `slash {direction: down|up|across, hand, heavy}`, `thrust {hand}`, `block` and `sheathe` handle a weapon. After `draw` the figure stands ready until `sheathe`. `punch {hand}`, `kick {foot}`, `slam` and `hit {from: front|back, force}` do without. `hand` and `foot` are `f` or `b`.
- All of these take `intensity` 0 to 2, and a `duration` that stretches every phase. A dash, a jump or a slam needs about two seconds, and one more third of a second from the knee; less than that can jolt, most of all at 12 or 15 frames a second. `idle` breathes and shifts weight. When no action runs, a figure that has acted breathes where it is, unless the actor says `"settle": false`.
- A blow, a block or a draw during a `move` uses the upper body, and the legs go on. A jump, a kick or a fall ends the move.
- An action with an `id` names its **moments**, and any tick in the scene can stand on them: `"start": "cut.contact"` for an effect or a shake, `"duration": "cut.end-cut.start"`. The table below lists them. They count the ticks that freezes add. Actions can stand on each other in chains of any length, and only one that waits for itself is refused. Animals have only `start` and `end`.
- `stop` on `slash`, `thrust`, `punch`, `kick`, `slam` and `land` holds the actor for that many ticks as the blow lands, and `stops` names other actors to hold with it. A blow that another action cuts off before it lands stops nobody. Use it for hit-stop, not a `freeze`: one that starts in full swing jolts the limb, and gives a warning.
- `freeze` stops the actor for `duration` ticks, with its keys and clips, and everything after it comes that much later. Write every other `start` as if there were no freeze.
- Your own keys win over an action. The action takes a property back when it starts after your last key for it. Keys for `x` and `y` at the tick an action starts place the actor for it.
- A stated `start` is never moved. One that comes before the action ahead of it in the list, when that has no `start` of its own, is refused with the tick it could have. After a `fall` the figure gets up by itself in the time there is. If that is less than about a second, the next action starts from the ground, and a warning says when the figure would have been up.
- The acting budget is 60,000 ticks per actor and 240,000 per scene. Each pose generated for a gesture also counts as a tick. Long busy reaches and trembling use more of the budget than holding still. Actions that others cut off count too.
- Let a trip end before something else takes the legs: another trip, a fall, a kick, sitting down. About one cut in a hundred still jolts a knee or slides a foot; `bm critique` finds it, and moving the cut by a tick or two helps. A jump goes over from a trip almost anywhere.

Ticks from the start of each action to its moments, at 24 frames a second, without `duration`. A dash changes with its distance and a jump with its height.

| Action | `wind` | `contact` | `settle` | `end` |
|---|---|---|---|---|
| `slash` | 11 | 18 | 20 | 36 |
| `slash`, `heavy` | 18 | 24 | 27 | 49 |
| `thrust` | 10 | 14 | 17 | 32 |
| `punch` | 6 | 10 | 14 | 26 |
| `kick` | 6 | 10 | 15 | 29 |
| `slam` | 24 | 31 | 37 | 58 |
| `draw` | 11 | 17 | 19 | 34 |
| `sheathe` | 6 | 21 | 21 | 35 |
| `fall` | 4 | 13 | 18 | 27 |
| `dash` (4 legs far) | 10 | 16 | 19 | 32 |
| `jump` | 7 | 27 | 38 | 48 |
| `block` | | 6 | 22 | 35 |
| `crouch` | | 6 | 6 | 16 |
| `land` | | 2 | 11 | 21 |
| `hit` | | 2 | 10 | 27 |
| `get_up` | | 22 | 30 | 46 |

Every action also has `start`. Gestures have `start`, `settle` and `end`, and take a little longer or shorter from one actor to the next. `jump` has `takeoff` (9), `apex` (18) and `land` (27), `dash` has `takeoff` and `land`, `idle` only `start` and `end`, and `move` has `settle`, `arrive` and `end`.

# Animals

Read this for dogs, cats, foxes, wolves, horses and birds: how to make them walk, sit, bark and look around, and how to add an animal of your own.

Contents: [Where to start](#where-to-start) · [Animal actions](#animal-actions)

## Where to start

- **One line:** `{"id": "rex", "cast": {"as": "puppy", "seed": 3}, "size": 460}`. `puppy` for cute, `dog` for a grown one, a breed by name. `size` is the height; an animal beside a person has 0.3 to 0.5 of the person's.
- **Arriving:** two or three moves in a row, fast to slow, then the posture: `gallop`, `trot` for the last 2 body lengths, `sit`. A gallop straight into `sit` brakes too hard.
- **Which pace:** `walk` for calm, `trot` for busy, `gallop` for joy or danger, `stalk` for a hunter, `bound` for a small or snowy one.
- **Looking at us:** dogs, cats, foxes and wolves take `"gaze": {"camera": true}` and `face`. Horses, birds and spiders have no face for that: `look` at a point, or a closer shot.
- **Barks and howls are silent.** Bring a sound file as a `track` at `bark.start`, or tell your user that it is missing.
- **What wins:** big readable faces, small thefts and tricks that a child can follow, and a last picture that is held. Animals are where `bm` shoots won 7 of 8 votes.
- Colours of dogs, cats, foxes, wolves and horses: `coat dark light muzzle ear inner paw`. A name that the animal does not have changes nothing and gives no note: look at a still.
- Do not cut to a close shot during a gallop: half of the horse was out of the picture, and the judges called it a serious fault.

## Animal actions


Animals take the same `actions` by roles of their own. Every animal of `cast` has them. The rig faces right at rest and stands on its origin, and `l` is the near side.

```json
{
  "roles": {"hip": "croup", "chest": "withers", "head": "head", "jaw": "jaw", "tail": ["tail_1", "tail_2"], "ears": ["ear_l", "ear_r"],
            "foot_fl": "foot_fl", "foot_fr": "foot_fr", "foot_bl": "foot_bl", "foot_br": "foot_br"}
}
```

- **Four legs:** the trunk runs from `hip`, the croup, to `chest`, the withers. Every bone between them bends, and so does every bone between the withers and the `head`. A back with two bones or more between croup and withers is supple.
- **Legs** are IK chains of 2 or 3 bones with the paw or hoof as `foot`. The rest pose says which way each joint bends, so draw the stifle forward, the hock and the elbow back. `jaw`, `tail`, `ears` and `sole` are optional.
- **A bird** has `hip`, `head`, `foot_f`, `foot_b` and `"wings": ["wing_l", "wing_r"]`, the first bone of each.
- **A crawler** has `hip` and `legs`, 4 to 16 IK chains from front to back, each near leg before its far one.

`{"type": "move", "to": 900, "style": "trot"}` takes `speed`, `duration`, `lean`, `energy`, `face` and `path` as above. On a `path` the body pitches with the ground. Moves that follow each other the same way run into each other, so walk, trot, canter and gallop in a row speed up.

A stated `start` always holds: whatever still runs then, even a flight or a leap, ends there and goes on from where the animal is. A key for `x` or `y` at the tick a move starts is where it starts.

| `style` | Feet | Leg lengths a second |
|---|---|---|
| `walk` | four beats: a hind foot, then the fore one of its side | 1.75 |
| `trot` | diagonal pairs with a flight after each | 4.1 |
| `canter` | three beats and a flight | 5 |
| `gallop` | hind pair, then fore pair. A supple back flies twice a cycle, stretched and gathered; a stiff one only gathered | 9 or 8.4 |
| `stalk` | a slow, low walk with a level head | 0.6 |
| `bound` | both hind feet, then both fore feet | 5.2 |

`"lead": "far"` puts the far forefoot last in a canter, gallop or bound; the default is `near`. A bird walks or takes `hop`. A crawler steps in waves, faster with `run`.

| Action | Does |
|---|---|
| `idle` | breathes, flicks an ear, swings the tail, rests a hind foot |
| `sit`, `lie`, `get_up` | keep their posture until something else is asked for. A `move` or a `jump` gets up by itself |
| `jump` | to `to_x`, `to_y`, by `height` pixels; `pounce` leaps higher and lands on its forefeet |
| `look` | at `{"actor"}` or `{"x", "y"}` |
| `bark` | `times` 2; `howl`, `sniff`, `shake`, `scratch`, `stretch` and `eat` have no fields of their own |
| `fly` | a bird goes to `to` and ends `height` above the ground; 0 lands. `"glide": true` holds the wings out |
| `peck` | a bird, `times` 3 |

`look`, `bark`, `howl` and `sniff` with a `start` inside a `move` go on top of it. All take `duration` and `intensity` 0 to 2. An animal that waits still breathes.

# Camera, shots and depth

Read this when you set up shots, cuts, camera moves, shakes or layers with depth.

Contents: [Where to start](#where-to-start) · [Named shots](#named-shots) · [Camera by hand](#camera-by-hand) · [Depth and layers](#depth-and-layers)

## Where to start

- **`shots` first** (on the scene): one line each, they frame by the figure, not by numbers. `camera.shots` for a cut or a push that they do not have. `camera.keys` only for one long unbroken move. `camera.follow` for someone who runs through a set.
- **When to cut:** at a new thought, a reaction, or a contact; every 2 to 4 seconds in a short clip (*our preference*). Start the shot 2 to 6 ticks before the word or move it is for. Never cut to a close-up in the middle of a run, and never shorter than 12 ticks except `eyes` and `impact`.
- **Which size:** `wide` first, to say where we are; `medium` for hands and talking; `close` for a feeling or a joke; `two` for a dialogue and its silence; back to `wide` or `two` for the end.
- **A still shot is allowed.** Without anything that moves for 2 s critique says `still`: a push of 1.00 to 1.05 over the whole shot is enough: `{"start": 0, "to": {"zoom": 1.05}}`.
- **Type and camera:** a camera that pushes in cuts off words, numbers and lists; that lost a whole data video. Put type on a layer with `"space": "screen"`, or keep `zoom` at 1.05 or less while it is read. `words` are on such a layer already.
- **Shake:** `impact` at a blow, `strength` 0.5 to 1; `handheld` 0.2 to 0.4 on a shot that should feel close; `shake` only for quakes and engines; `wobble` for a ship or a dizzy head; `pulse` on a beat of music. All of it at once hides the picture.

## Named shots


| Shot | Shows | Starting values |
|---|---|---|
| `wide` | the whole canvas | first and last shot |
| `medium` | a person from the hips up, about 0.62 of the height; an animal whole | 1.5 to 4 s |
| `close` | head and shoulders, about 0.36 of the height | 1 to 3 s |
| `two` | both of `on` | `on` two ids |
| `follow` | stays with `on` while it moves | from `start` to the next shot |
| `push_in`, `pull_out` | slowly toward or away; `to` `medium` or `close` | `duration` 30 to 60 |
| `over_shoulder` | `on`, seen past `over` | a dialogue with tension |
| `whip` | tears away to the next place | 8 to 12 ticks, once in a video |
| `eyes` | a band with the eyes of one or two | 12 to 18 ticks, before a blow or a decision |
| `impact` | stop, ink frames, lines, shake and pieces of a blow | `start` at `ID.contact`, `strength` 0.5 to 1.5, `material` by what breaks; `"frame": false` without the ink |
| `speed_lines`, `rush`, `smear`, `debris` | one of these alone | 8 to 14 ticks |
| `flight` | goes along with a thrown thing | the length of the flight |
| `slow` | the action `of` this id, `by` times as slow | `by` 2 to 3, once |

## Camera by hand

`camera.shots` are hard cuts, each with an own move: `x, y` is the place in the middle, `zoom` 1 shows the whole canvas, `to` where it ends, `duration` how long that takes, `handheld` a sway. `track` keeps an actor's `bone` in the middle, moved by `x, y`, `lag` ticks behind; with a second actor in `with` it frames both and draws back when they need more than `room` of the width.

Together, tracked shots can cover 100,000 ticks and use 100 million pose steps, counting parents and contact targets. The camera measures the art once per rig, not at every tick.

`camera.keys` set `x, y` (the canvas point at the centre), `zoom` and `angle`. A key without `x` keeps the last one.

`camera.follow` goes along with one or more `targets`, each with a `weight`. Start with `{"targets": [{"actor": "ana"}], "duration": 150, "lag": 10, "look_ahead": 6}`:

- `lag` 6 to 14 ticks: less is stiff, more loses a runner. `look_ahead` 4 to 10 shows where the runner goes. `dead_zone` 0.1 to 0.3 lets someone shift without the camera; it is a share of the frame, not pixels.
- `follow_y` 0 to 0.3 for walkers, or every step rocks the picture. `offset_x` puts the figure off the middle, `offset_y` -80 to -150 leaves the ground in.
- `zoom_fit` 1 zooms so that all targets fit, with `padding` 0.15 to 0.25 around them and no closer than `max_zoom`.
- It blends in and out over 8 ticks (`fade_in`, `fade_out`). One that starts at tick 0, where no camera key states `x` or `y`, is on its target at once.

- A positive `offset_x` moves the figure to the right on the screen, a negative one to the left. "Behind her, looking ahead" is `offset_x` -200 to -300 for someone who walks to the right, with `lag` 12 and `look_ahead` 6: the look-ahead takes away from the lag.
- `camera.keys` with only `y`, `zoom` or `angle` go together with a `follow`, which then moves `x`. A key at tick 0 makes the follow blend in from the middle: write `"fade_in": 0` to be on the target at once.
- `bm pose` prints places on the screen, after the camera. For places in the scene, to key a crate to a hand, take the camera out for that call.

`camera.motion` adds shakes. What each does when you leave the numbers out:

| `type` | `move_x`, `move_y` px | `roll` deg | `zoom` | `frequency` per s | lasts |
|---|---|---|---|---|---|
| `shake` | 14, 10 | 0.8 | 0 | 9 | 30 |
| `handheld` | 4, 3 | 0.25 | 0 | 0.6 | 30 |
| `wobble` | 6, 3 | 1.6 | 0 | 1.2 | 30 |
| `impact` | 22, 16 | 1.2 | 0.05 | 7 | 14 |
| `pulse` | 0, 0 | 0 | 0.1 | | 30 |

`strength` multiplies all of it. `roughness` 0 is smooth and 1 nervous; `direction` is the way of an impact, `recovery` how fast it dies down.

## Depth and layers

- `parallax` is the share of the camera's travel that a layer answers: 1 for the actors, 0.6 for trees, 0.3 for hills, 0.05 for the sky, 1.2 to 1.5 for grass before the actors. A `place` has all of this already. On the screen a thing lies at `x - parallax * (camera x - half the width)` while `zoom` is 1.
- `depth` is the same for zoom: 0.5 grows half as fast.
- `"space": "screen"` leaves the camera out, shakes too: titles, logos, captions of your own.
- `shutter` 0.5 smears a layer by the camera's travel, as a video camera does. Use it for whips and fast follows; at rest it costs drawing time and shows nothing.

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

```json
[
  {"t": 0, "ease": "inout", "slots": {"route": {"trim": {"to": 0}}}},
  {"t": 30, "slots": {"route": {"trim": {"to": 1}, "dash_offset": -80}}}
]
```

Subpaths are drawn one after the other, or all at once with `"trim": {"each": true}` on the part. The letters of a text are always drawn at once.

## Morphing shapes

A slot can turn its `shape` into any other of its shapes, or a text at rest into another text. Give the shapes names in the skin `default` and key `morph`:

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

```json
{"id": "dots", "rig": "dot", "layer": "main", "repeat": {
  "count": 24, "x": 60, "rows": {"count": 12, "y": 60, "delay": 1.5},
  "center": true, "delay": 1.5, "order": "center"}}
```

`delay` is the number of ticks by which each copy trails the one before it, so one set of keys becomes a wave; `order` starts it `forward`, `backward`, from the `center` or at `random`. `rotation` and `radius` make a ring. Copies of an actor stand on the canvas, around its own place. Copies of a slot stand along and across its bone, and only what moves the slot itself trails. What hangs on an actor is copied when it is tucked `under` a slot. Its trails, and a matte that hangs on the same actor, go along.

`bm check` refuses a scene when its copies, dashes, mattes and liquids could add more than 3 million drawing steps to a frame, and names what adds the most. Copies multiply: those of a slot count in every copy of its actor, and in every echo.

## Mattes

`"matte": {"by": "title"}` shows a thing only where another of its kind is, and hides that other. A slot takes a slot of its rig, an actor an actor, and a layer a whole layer: put a moving scene on one layer, a text on another, and the text is filled with the scene. `mode` is `alpha` (where the matte is), `luma` (as bright as it is, for soft wipes with a gradient) or `invert` (where it is not). Whatever moves the matte wipes the picture. A matte cannot have a matte of its own, and the look of the scene leaves it unlit, so that no shadow or outline adds to it.

# Effects, particles, liquids and filters

Read this for fire, smoke, sparks, beams, petals, water and drops, and for the filters blur, glow, shadow, outline and tint.

Contents: [Where to start](#where-to-start) · [Effect types](#effect-types) · [Liquids](#liquids)

## Where to start

| I want | Take | Starting values |
|---|---|---|
| a blow to be felt | the shot `impact`, not an explosion | `camera.md` |
| something blows up | `explosion` `fireball`; `cartoon` for jokes, `dust` for a fall, `electric` for machines | `size` 0.5 to 1 beside a person, 24 to 40 ticks |
| power around someone | `aura` | `intensity` 0.6 to 1; `embers` for fire |
| a ray | `beam` with `aim` at the target | `charge` 12, `travel` 4 to 6, an explosion of `size` 0.4 where it lands |
| fire smoke, steam, breath | `smoke` `soft` | `amount` 1 to 3, `opacity` 0.3 to 0.5 |
| snow, petals, rain, sparks, dust in light | `emitter` | below |
| speed after an actor | `echo` | `copies` 3, `every` 2 to 3, `opacity` 0.3 |
| water, paint, slime | `liquid` | `smoothing` 0.4 to 0.6 |
| a card that lifts off its ground | filter `shadow` | `radius` 1 to 2% of the frame, `offset_y` half of it, `opacity` 0.3 |
| a figure that gets lost before its background | filter `outline`, `width` 3 to 6, or `glow` | cures `merged` |
| depth of field | filter `blur` on a place in the far layer | `radius` 4 to 10 |

- **One large effect in a video, at the moment it is for, and never over it.** "A cloud of white smoke hides the actual transformation" lost a joke. Put smoke `behind`, or let it clear 6 ticks before what it reveals.
- **Particles do not loop.** For a seamless loop, draw flames and sparks as shapes and move them with keys: [basics.md](#make-a-seamless-loop).
- A filter on an actor wraps the actor; on `x, y` it wraps the whole layer.
- `add` needs a dark ground: fire and beams before a white wall are pale.
- `heavy` from `bm check` means over 2 s for a frame: fewer pieces, smaller `radius`, or a smaller area.

- **Order:** effects of one layer are drawn in the order of the list, in front of its actors, or behind them with `"place": "behind"`. There is no `z`.
- **Nesting of a filter:** `"kind": {"type": "filter", "filter": {"type": "shadow", "radius": 12}}`.
- **Rain, snow over the whole frame:** an emitter has one place, so its drops fan out from a point. For even rain take an actor with a short stroke and `repeat` with `rows`, larger than the frame, and move it by one row's distance in a loop: 30 to 80 px a tick, `opacity` 0.3 to 0.5, two or three layers.
- **Ripples:** one ellipse as a `shape` stroke for each ring, `scale` 0.1 to 1 with `out`, `opacity` to 0, a new ring every 5 ticks. Bones have no `scale` in keys; actors have.
- **Water in letters:** the liquid on a layer whose `matte` is the layer with the text or brush. A liquid stays level when its target turns. `prefill` gives emitters their run-up; waves do not need it.
- `auto` gives particles a sound too: `spark` and `streak` in a `burst` sound like metal. For water or leaves turn `auto` off and write the sounds.

### Custom particles

`rate` for something that goes on (0.3 to 3 a tick), `burst` for something that happens (10 to 60, `jitter` 0 to 4 ticks). `life`, `speed` and `size` are `[least, most]`; `size` runs from birth to end. `direction` -90 is up.

```json
{"id": "petals", "layer": "stage", "start": 0, "duration": 90, "target": {"x": 960, "y": -40}, "kind": {"type": "emitter", "emitters": [
  {"rate": 0.6, "look": "petal", "life": [120, 180], "speed": [2, 4], "direction": 100, "spread": 50, "turbulence": 1.5, "size": [16, 14], "colors": ["#ffb7c5", "#ffd6e0"], "opacity": 0.9}]}, "prefill": true}
```

`look`: `disc` dots, snow; `puff` soft clouds; `smoke` thick ones; `streak` rain, sparks that fly; `spark` glitter; `ring` waves; `shard` splinters; `bolt` lightning; `petal` leaves, petals, paper. `gravity` pulls down, `drag` brakes, `turbulence` swirls. With a `floor` they land there, hop by `bounce` and slide by `friction`; `spin` turns them. `"source": "bones"` lets a whole figure give them off.

## Effect types

`effects` are `explosion`, `aura`, `beam`, `smoke`, `emitter` (your own particles) and `filter` (`blur`, `glow`, `shadow`, `outline`, `tint`). The target is an actor with a `bone` or `point`, or `x, y`. A filter on an actor wraps that actor; a filter on a place wraps its whole layer.

## Liquids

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
- `time_scale`, `delay`, `step` and `prefill` act on the whole liquid. The `t` of a splash stays a tick of the scene, and only what follows it runs faster or slower. `prefill` gives the drops and the waves their run-up, while the level still starts at `y`.

Every effect takes `strength` (0 to 1), `fade_in` and `fade_out` (ticks at its two ends).

All but filters also take `time_scale` (0.05 to 8), `delay` (ticks to the first particle), `step` (1 to 4: move on every tick, on twos, on threes or on fours), `unique` (copies with other ids or actors look different) and `prefill` (in full swing on the first tick; not for explosions). An `echo` takes `delay` of these: its trail starts that many ticks after `start`.

| Effect | Pieces to switch, and counts |
|---|---|
| `explosion` | `flash`, `ring`, `fireball` (its puffs, discs or bolts), `sparks` and `dust` (dust and smoke puffs), all true. `debris` and `smoke` are amounts |
| `aura` | `flames`, `glow` and `trail` (false: particles go along with the actor), all true; `embers` and `dust`, false. `width` sizes the particles, `height` says how far they rise |
| `beam` | `arcs` 4, the strands of `lightning` |
| `smoke` | `amount` 2.5 puffs a tick, and `count` 0 more at once at the start |

In your own emitters, `jitter` spreads the birth of a `burst` over ticks and `trail` works as for an aura. Particles start where the target is when they are born. An explosion stays where it went off.

| Filter | Fields and defaults |
|---|---|
| `blur` | `radius` 5, `mode` `gaussian`, `directional` (with `angle`), `zoom` or `radial` (round `center_x`, `center_y`, shares of the canvas, 0.5; pixels half a canvas away move by `radius`) |
| `glow` | `color`, `radius` 14, `intensity` 1, `spread` 0, `falloff` 1, `blend`, `mode` `outer`, `inner` or `both`, `source` `color` or `artwork` (the art's own colours), `core_mix` 0 toward `core_color` where the glow is strongest |
| `shadow` | `color`, `radius` 10, `offset_x` 5, `offset_y` 10, `opacity` 0.4, `spread` 0, `mode` `outer` or `inner` |
| `outline` | `color`, `width` 4, `opacity` 1, `mode` `outside`, `inside` or `center`, `rounded` true, `only` false (leave out the art), `softness` 0 pixels |
| `tint` | `color`, `mix` 0.6, `blend` `normal`, `multiply`, `screen`, `overlay`, `add` or `color` (keeps the brightness of the art) |

# Voices, sound, music and lip sync

Read this when the video needs voices, captions, music, sound effects or lip sync.

Contents: [Where to start](#where-to-start) · [Sound](#sound) · [Voices](#voices) · [Lip sync](#lip-sync)

## Where to start

- **Voice:** Vois Studio, by `lines` and `bm voice`. Voice before polish: real lengths move the ticks.
- **How much text:** English runs at about 2.5 words a second: 10 s hold 20 to 22 words, 30 s about 65. Short sentences, one thought each, numbers as they are said.
- **One line for each thing that something waits for.** `"start": "wait"` works; a word inside a line has no name.
- **Pauses:** `gap` 6 to 10 within a thought, 14 to 24 before a turn or a joke.
- **Levels:** music `volume` 0.3 to 0.45 under a voice, 0.6 to 0.8 alone; `auto_volume` 0.4 to 0.6, less with much type, since each letter pops. The mix is brought to -14 LUFS by itself, so only the proportions count. Critique says `masked` when words are less than 6 dB over the rest.
- **A video without a voice still needs sound:** `"auto": true` and `music` is the least; `silence` reports 3 s of nothing.
- **Music:** `playful` for how-tos and jokes, `calm` for data and products, `heroic` for launches, `tender` for stories, `tense` for fights (`tempo` 125 to 140), `dark` for danger. It is simple synthesised music; a brand video deserves your user's own track.
- **Three written sounds are enough** beside `auto`: one that leads in, one on the main moment, one at the end. A `whoosh` peaks at half its length, a `riser` at its end: start them that much earlier.
- **You cannot hear it.** `bm render scene.json -o mix.wav` lists every sound with its tick: read that list against the picture.
- **There is no splash, bark, creak or voice of a crowd.** Water is a short `rain` with two or three `pop`s of different `pitch`; the rest needs a file. `length` of a sound is in ticks. Let `rain`, `wind` and `fire` run on 2 s after the video ends, because they fade out at their end.
- **Captions:** on, for anything that runs on a phone. Keep the lowest 15% free of feet, faces and words. Their place cannot be changed; when they would lie on someone, leave them out and write each line as `words` with `start` and `end`.

### Which sound to use

| Sound | For |
|---|---|
| `whoosh` | something large passes or a card flies in; start it 6 ticks before |
| `riser`, `sub_drop` | the 1 to 2 s before a reveal; the moment itself |
| `boom`, `hit` | an explosion or a title that lands; a blow |
| `hit` twice, `pitch` -6, 6 ticks apart | a knock at a door |
| `pop`, `click` | a small thing appears; a button |
| `chime`, `magic` | success, a logo; a transformation |
| `sword`, `cloth`, `step` | only when `auto` does not hear them already |
| `type`, `glitch` | text that types itself; a fault or a digital cut |
| `drone`, `heartbeat` | a bed under tension; a decision that takes time |
| `wind`, `rain`, `fire` | what the picture shows, quietly, `volume` 0.2 to 0.4, for the whole shot |

### Without Vois

Not installed, no plan, a cloud machine: do not stop, and do not fake it. In this order:

1. recordings that your user has: a `track`, and `"say": [{"track": "vo", "text": "..."}]` on the actor for the mouth;
2. another voice program that is there (macOS `say -o line.aiff`), one file for each line, and say so: it sounds like a draft;
3. keep the `lines`: captions show and mouths move without a recording. Tell your user that the video is silent there and that `bm voice scene.json` finishes it.

## Sound

`audio` gives a scene sound. `bm render scene.json -o mix.wav` writes the mix alone and lists every sound in it, with its tick; MP4 and WebM get it by themselves, and `--mute` leaves it out. The mix is as long as the frames, at about -14 LUFS, with true peaks of -2 dBTP, so that the encoded sound of a video stays under -1 dBTP. `audio.volume` turns the finished mix down, peaks and all; over 1 it presses the mix harder against that ceiling, which then goes down to -3. `examples/sound.json` shows all of it.

```json
{
  "assets": [{"id": "song", "type": "audio", "path": "examples/assets/tone.wav"}],
  "audio": {
    "volume": 1, "room": 0.5, "auto": true,
    "tracks": [{"id": "song", "asset": "song", "start": 0, "offset": 24, "duration": 240, "volume": 0.6, "pan": -0.2,
                "fade_in": 12, "fade_out": 24, "loop": false, "duck": {"under": "lines", "amount": 0.6},
                "keys": [{"t": 96, "volume": 0.6, "ease": "inout"}, {"t": 120, "volume": 0.2}]}],
    "sounds": [{"start": "impact", "type": "boom", "pitch": -2, "length": 80, "volume": 1, "pan": 0.3, "brightness": 0.5, "seed": 1}],
    "music": {"mood": "heroic", "key": "D minor", "tempo": 110, "layers": ["pad", "bass", "drum"], "volume": 0.7}
  }
}
```

- **`tracks`** play files. WAV needs nothing; other formats need `ffmpeg`. Sounds can come from packs and the library like every asset. Times are ticks. `offset` skips the beginning of the file, `pan` runs from -1 to 1, and `duck` makes room while another track, or everything in `lines`, is heard.
- **`sounds`** are made from nothing: `whoosh`, `hit`, `boom`, `sword`, `step`, `cloth`, `wind`, `rain`, `fire`, `drone`, `riser`, `sub_drop`, `click`, `pop`, `chime`, `type`, `glitch`, `magic`, `heartbeat`. `pitch` is in semitones. Another `seed` is another take of the same sound. A `whoosh` is loudest after half its length and a `riser` at its end, so start them before the moment they lead to.
- **`auto`** adds sounds that fit what is seen: footfalls, fast swings, blows, camera impacts, effects, wind, words that fly in and characters that are typed, each from its side of the picture. `auto_volume` sets them all.
- **`music`** is composed from a `mood` (`calm`, `tense`, `heroic`, `dark`, `playful`, `tender`); `key`, `tempo` and `layers` are optional. A bar starts on every named beat of the scene that is four quarter notes or more from the last one, and the tempo bends a little for it; `"hits": false` turns that off. It makes room for `lines` by itself. Or write `notes`: `{"t": 24, "note": "F#3", "length": 12, "instrument": "pluck", "velocity": 0.8}`, with `pluck`, `pad`, `bass`, `bell`, `lead` and `drum`; a drum's note can be `kick`, `snare`, `hat`, `tom` or `crash`.
- **`room`** is how much of a hall is heard behind sounds and music. Tracks and voices stay dry.

## Voices

`lines` are spoken by [Vois Studio](https://vois.so):

```json
{
  "voice": {"provider": "vois", "voice": "narrators_ai_voices/morgan_vale", "engine": "fast", "language": "English"},
  "captions": true,
  "lines": [
    {"id": "hello", "start": 12, "text": "Did you hear that?", "actor": "hero"},
    {"id": "wait", "gap": 8, "text": "Wait here.", "actor": "hero", "voice": "npcs_ai_voices/blacksmith_bruno", "volume": 1}
  ],
  "actors": [{"id": "hero", "cast": "hero", "keys": [{"t": "hello.end+4", "expression": "surprised"}]}]
}
```

1. `bm voice --list` prints the voices and their engines.
2. `bm voice scene.json --dry-run` says what it would make and how many characters that is.
3. `bm voice scene.json` makes the recordings that are missing. It starts Vois Studio's service when it is not running, and stops it again.

Write `take` as an integer from 1 to 99, not a string. Leave it out for take 1. Give a voice a nonempty name, or leave the line's `voice` out to use the scene's. `bm check` and `bm voice` point to malformed recording fields before reading the recording ledger or asking for any lines.

Every line is a **beat**: `hello` is its first tick and `hello.end` the tick after its last, so keys, sounds, shots and other lines can follow the voice. A line without `start` follows the line before it after `gap` ticks. Vois Studio gives no times for single words, so make one line for each thing that something else waits for.

Recordings lie in `.bm/voice` beside the scene, named by a hash of the text, voice, engine, language, direction and take, with their lengths in `lock.json`. Nothing but `bm voice` ever calls the service, and it makes a line that is there never again. Keep `lock.json` with the scene. Until then `check`, `pose` and `render` guess a line's length from its letters and warn with `no_voice`. Run them again after `bm voice`, because the ticks move.

**Direction.** The engines `omni` and `craft` follow a written `direction` of up to 500 characters: `"voice": {"voice": "ID", "engine": "omni", "direction": "Warm and unhurried, like a friend at a kitchen table."}`. A line can have a `direction` of its own, and `""` takes the voice's away. Say how it sounds (pace, emotion, tone, loudness), not what happens in the scene. The other engines ignore it, and `bm check` warns with `dropped`. `bm voice --list` shows the engines of each voice in brackets.

A direction is a wish, not a setting. In our one trial the line became slower, but the pause that was asked for did not come: for a pause that must be there, write two lines with a `gap`.

**Takes.** `"take": 2` on a line makes another recording of the same words and keeps the first: go back to `1`, and nothing is made. `lock.json` has the seconds and the loudness of every take, so they can be compared, and a changed `direction` keeps the old recording too. `--again hello` is different: it asks once more for a line whose recording is lost.

With a Vois subscription a line that failed is simply asked for again by the next `bm voice`. Where each recording costs a credit, `bm voice` never asks for a line twice by itself, not even after a crash, a timeout or when a recording was deleted: it stops, and `--again hello` is your word to have that line made, and perhaps charged for, once more. While Vois has a charge that is not settled it asks for nothing; `--settled` goes on when `vois-cli status` is too old to say that it is. This guard counts for one scene folder: a copy without `.bm/voice` knows nothing of what was paid for.

Writing recordings needs a paid Vois plan or export credits. `bm voice` finds the program by `$BM_VOIS`, then on the `PATH`, then in `/Applications/Vois.app`.

`captions` shows each line as a subtitle over the picture, in the first `font` of `assets`.

## Lip sync

A line with an `actor` moves its mouth, also while it has no recording yet. Without `lines`, for a `track` of your own or a mouth that only seems to speak, say it on the actor:

```json
{
  "say": [{"start": 24, "text": "Hello there!", "duration": 20, "style": "shout"}, {"track": "narration"}]
}
```

A `text` becomes mouth shapes at the speed of speech, and a `track` opens the mouth by its loudness; give both to put the words where the voice is. In English a text is read as it is spoken: `BM` and `API` by the names of their letters, `115` and `2027` as numbers, `%`, `$` and `&` as words, and the dot of `bloodymary.dev` as "dot". `STOP` stays a word; up to three capitals are letters unless they are a common word, such as `NOW`. With another `voice.language` every letter is a sound. `style` is `talk`, `whisper`, `shout` or `sing`.

The rig needs a slot `mouth` with the attachments `a`, `e`, `o`, `m`, `f` and `rest`. Those that are missing are replaced by the nearest one, a closed mouth by the slot's default, and without `rest` the expression has the mouth back in pauses. A key of the actor for the slot goes before speech, until a key with `"@auto"`. `speech` in the rig names other ones, and a jaw: `{"slot": "lips", "shapes": {"a": "wide"}, "jaw": "jaw", "open": {"angle": 14}}`.

# Rigs, reuse and the library

Read this when you reuse a rig or the library, draw your own creature or object, rig a picture, or need hair and cloth that follow the movement.

Contents: [Where to start](#where-to-start) · [Reuse rigs and assets](#reuse-rigs-and-assets) · [Rigs](#rigs) · [What a slot can contain](#what-a-slot-can-contain) · [A rig from a picture](#a-rig-from-a-picture) · [Hair, cloth and ropes](#hair-cloth-and-ropes)

## Where to start

- **Do not write a person's rig.** `cast`, then `lib:humanoid` with `extends`, then `bm rig` from a picture; your own bones only for machines, props, mascots and graphics.
- **One bone, one slot, one `shape`** is the rig of every graphic. Write the art straight into the slot; the skin `default` is needed only when a slot can show more than one thing.
- **Never copy a big rig into a scene.** 100 KB of rig hide your 2 KB of video. `use` it.
- **A picture that should act:** ask the image model for a whole figure on a plain ground, arms and legs held away from the body, relaxed A pose, then cut the ground away. Then `bm rig`. A picture that only moves as a whole: `sprite`.
- **`ik` keys keep their `space`** until a later key names the other one. Write `space` in every key that has another one than before, or the limb flies far off.
- **Hair, scarf, tail, rope:** 3 to 6 bones and a `spring`, not keys. `stiffness` 0.3 for hair, 0.15 to 0.2 for a scarf, 0 for a rope. Stiff as a rod means too high, or `bend` too high.
- **To see the front and back of a card:** two slots with `facing`, on bones moved out by `z`.
- **`sort`:** leave it at `slots`. `depth` only for figures whose limbs pass each other in space.
- `yaw` and `pitch` need a `perspective` to look like depth: `strength` 0.4 to 0.7.
- `static` marks a bone that no key may move; `"inherit_angle": false` keeps a bone upright whatever its parent does, like a hanging sign.

## Reuse rigs and assets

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
bm lib rm hero@1 && bm lib gc    # by the name that `add` printed: that of the rig, not of the file
bm lib fonts                     # the licence of the fonts that are part of bm
```

`lib:ID` is looked for in `--lib DIR`, `$BM_LIB`, `.bm/lib` beside the scene, `~/.bm/lib`, and then among the built-in `humanoid` and `stick`. `add` writes to the first of these that is set, or to `.bm/lib` beside the file; `--global` writes to `~/.bm/lib`. `rm` and `gc` do the same from the current folder. `gc` removes nothing when it meets something among the items that it cannot read. Adding a changed item makes the next version, and a number is never used again, also after `rm`, so write `@2` where a scene must never change.

`bm bundle scene.json -o whole.json` writes one file with everything in it, to keep or send. Each picture, sound and font is in it once: an asset with the content of another has `"path": "asset:ID"`, which you can write too. The recordings of its `lines` go into `takes`, so it sounds the same and keeps its timing in any folder, and `bm voice` does not make them again.

## Rigs

A **rig** is a reusable character. An **actor** is one use of it in the scene.

- **Bones** are a flat list with parent names. A bone starts at its parent's tip, moved by `x, y, z` in the parent's own direction, and its `angle` counts from the parent's direction. A bone with no parent starts at the actor's origin.
- **Slots** hang on bones and set the drawing order: first is at the back. `z` moves a slot up or down at any time.
- **Turnaround** gives one skeleton several drawings. A number in `turn` keys the body direction. `move` supplies a side direction when there is no key, `gaze` leads with the head and the feet step around. See [one character from five drawings](../skills/bloodymary/references/sprites.md#a-turnaround-from-five-drawings) and `examples/turn.json`.
- **Skins** say what each slot can show, by name. The skin `default` should hold **every name that can be selected**. A name may be missing there only if every list of skins that an actor of the rig wears has it, at the start, in its keys and in the clips it plays. To show nothing by default, give the name a `shape` with empty `parts`.
- **Expressions** swap several attachments at once and can add bone offsets, for example a dropped jaw.
- **Handover:** `"attach": {"actor": "boy", "point": "hand_l", "transfer": {"from": "gift", "t": 18}}` starts at the other actor's world position and angle at tick 18 and settles into the hand over 0.2 seconds. Its world size stays the same unless you key `scale`. Switch visibility at that tick. Use a simple prop without contacts or springs, no `ahead` or `freeze` on the prop or holders, and no chains or cycles. The copy cannot hold other actors or be a contact target. One transfer per tick, 256 per scene, actors times transfers at most 1,000,000.
- **`limit`** keeps a bone's angle in a range. **`stretch`** lets a bone change length, as multiples of its own. Without it a bone's length is fixed, even if a key asks for another.
- **`ik`** bends a chain toward a target. `tip` is its last bone, `length` its bone count, `bend` its side (-1, 0 or 1), and `foot` a child bone that takes the target's rotation. Limits and lengths win over reaching the target; `bm pose` reports what is left as `error`.
- **`locks`** hold a bone's direction whatever its parents do. **`connectors`** stretch a bone between two other tips, in list order.
- **`poses`** are named sets of bone values. **`clips`** are reusable animations.
- **`face`** and **`hands`** say which slots are the eyes, brows, mouth and hands, so that keys can move them by feeling and by name.
- **`roles`** say which bones and IK chains are the hips, trunk, head, hands and feet, so that `actions` can move the rig.
- **`scale`**, on a rig or a bone, resizes it with its art and all that hangs on it.
- **`palette`** names colours. Parts write `"$skin"`, and each actor can change it.

## What a slot can contain

Local x runs along the bone from its start; y is to its right-hand side as you look along it.

| `type` | Use |
|---|---|
| `capsule` | a line as wide as `width`, along the bone and its bend |
| `disc` | a circle with the bone as its diameter: `fill`, `ring` or `white` |
| `shape` | SVG paths with fills, gradients and strokes |
| `sprite` | an image or a `region` of one, with a pivot |
| `span` | an image with two of its pixels pinned to the bone's ends |
| `mesh` | an image or paint on triangles, weighted over up to 4 bones a vertex, drawn in the rig's rest pose. `"skin": "volume"` keeps a bent elbow or knee as wide as it is at rest; without it, a joint past 90 degrees gets thin |
| `piece` | the triangles of a mesh that some bones hold, in a slot of their own: see [below](#pieces-of-a-mesh) |
| `polygon` | a filled outline through bone tips (`"root"` is the actor's origin) |
| `text` | text from a TrueType font asset, which can also move, count or type itself |
| `brush` | freehand strokes with pressure: points are `[x, y, pressure, tilt]`, the last two optional. `angle_mode` turns the tip: `fixed`, `direction` of the stroke or `tilt` of the pen in degrees |
| `solid` | a body in space: box, extruded path or text, cylinder, sphere, turned profile or mesh |
| `clip` | cuts every slot drawn after it, up to and including `until` |
| `point` | an invisible, named place to hang things on |

`examples/motion_graphics.json` shows everything from here to the liquids, one after the other.

### Pieces of a mesh

A figure that is one weighted `mesh` cannot have its arm in front of its own trunk and behind a prop, because a slot has one place in the order. A `piece` gives the triangles that some bones hold a slot of their own:

```json
{
  "slots": [
    {"id": "body", "bone": "hip", "shape": {"type": "mesh", "skin": "volume", "asset": "ana", "vertices": [], "uvs": [], "triangles": [], "weights": []}},
    {"id": "box", "bone": "hand_l", "shape": {"type": "sprite", "asset": "box"}},
    {"id": "arm", "bone": "upper_arm_l", "shape": {"type": "piece", "of": "body", "bones": ["upper_arm_l", "forearm_l", "hand_l"]}}
  ]
}
```

- `of` is the slot whose default mesh it is taken from, and that slot no longer draws it. Both draw a band around the joint, the same picture in the same place, so no line shows at the shoulder. A piece can be taken from a piece: a hand from an arm. Pieces that differ only in `asset` share their triangles; all different pieces of a rig can have 4 million together.
- Later `bones` of the list lie over earlier ones, so a bent forearm covers its sleeve. `above` (0.55) is how much of every corner the bones must hold.
- `asset` shows the triangles in another picture of the same figure, such as a hand that makes a fist. Without `bones` a piece is all that is left of the mesh, in that picture: a coat for a skin.

With `"skin": "volume"` a vertex turns by the blend of its bones' turns, which count from rest. A joint without a `limit` changes sides when it is half a turn from rest, and the skin jumps there. Give a joint that goes that far, such as a shoulder, a `limit` less than a full turn wide: the jump then lies outside of it.

**Shoulders.** Place the bone of an upper arm in the middle of the round end of its sleeve, out at the corner of the shoulder, and leave the cap of the trunk to `chest` alone. Let the arms rest a little out and a little bent. A joint near the neck makes one slope from collar to elbow as soon as the arm hangs, and the figure looks squeezed and slouched.

## A rig from a picture

`bm rig PICTURE --joints FILE -o SCENE` makes a rig of one painted or photographed figure, seen whole on a transparent background or one flat colour. The picture is not cut: it is one weighted `mesh` with `"skin": "volume"` and a [piece](#pieces-of-a-mesh) for each limb. You say where the joints are, in pixels of the picture:

```json
{
  "id": "ana", "height": 300,
  "joints": {
    "hip": [320, 690], "neck": [320, 300], "crown": [326, 52],
    "shoulder_l": [222, 352], "elbow_l": [120, 496], "wrist_l": [64, 656],
    "shoulder_r": [408, 346], "elbow_r": [509, 488], "wrist_r": [570, 642],
    "thigh_l": [270, 715], "knee_l": [259, 915], "ankle_l": [250, 1130], "toe_l": [320, 1175],
    "thigh_r": [372, 715], "knee_r": [385, 905], "ankle_r": [392, 1112], "toe_r": [462, 1152]
  },
  "pictures": {"hand_l": {"fist": "ana_fist.png"}}
}
```

- `_l` is the near side and `_r` the far one. `thigh` is the joint at the hip. `chest`, `head` (where the skull sits on the neck) and `fingers_l`, `fingers_r` (the tips) are found from the others when you leave them out.
- The bones, chains and `roles` are named as in `bm new humanoid`, so **`actions` work at once**. The far limbs lie behind the trunk and the near ones before it; change the order of the slots for another view. The scene that is written is also a pack: `{"use": [{"from": "./ana_scene.json", "rigs": ["ana"]}]}` takes the figure without its layer.
- `height` is the size in the scene. `"faces": "left"` turns a figure that looks left, because rigs face right. `points` (100 to 20000, 1500 when left out) is about how many points the mesh gets: more bend more finely and draw more slowly.
- `bm key` and `bm rig` accept up to 16,777,216 pixels per picture (4096 by 4096, for example). The main picture, `pictures`, `layers` and `whole` together can have at most 32 pictures and 268,435,456 pixels.
- `pictures` are alternatives of the same size in which the figure stands the same and only one bone and what hangs on it look different. Each becomes an attachment of a slot with the name of the bone, here `"slots": {"hand_l": {"attachment": "fist"}}`. The first picture is `relaxed` for hands and `rest` for others. When both hands have pictures, the names that `hands` knows change them, also in actions.
- For another creature, write `bones` in place of a person's joints: `"bones": [{"id": "tail", "parent": "trunk", "from": "a", "to": "b"}]`, where `from` and `to` name `joints`. `ik` and `roles` are as in a rig, and `"groups": [{"slot": "front", "bones": ["tail"], "behind": false}]` gives bones a slot of their own.

- `layers` are pictures of the same size that each hold one group whole, with what the rest of the figure hides of it: `"layers": {"arm_l": "arm_l.png"}`. The picture of the command then shows the figure without them. An arm can so cross the chest, and a leg pass the other.
- Give each group a distinct slot other than `body` and at least one bone. Name each bone in at most one group, counting a person's built-in arm and leg groups. Leave at least one bone outside the layers for the main picture.
- `whole` is the picture that the layers were made from. Every layer is put back on it in size and place, by the part that both show, and is written beside the scene.
- `whole` allows up to 2.5 billion comparisons across all pictures, counting the search grids around the bones and every possible refinement pass. If the estimate is over that, use smaller pictures or fewer alternatives, or omit `whole` for parts already in place.
- `more` are bones that hang on a person's, such as a ponytail, written like `bones`; `groups` give them slots. Write `locks` and `springs` as in a rig, using the figure's bone names. For example, `"locks": [{"bone":"tail_1","space":"actor","angle":-173.157}]` holds a ponytail's root steady when the head bows. `order` names all slots from back to front, with `body` for the picture of the command.
- A picture can have 64 bones. Write up to 47 in `more` for a person (17 built in), or put them all in `bones` for another creature. Do not mix `bones` and `more`.
- An elbow, knee, wrist or ankle that lies more than a fifth of the limb's width off its middle is moved there, with a warning.
- A picture on one flat colour loses it, without a rim. `bm key prop.png -o prop_clear.png` does that alone. `examples/mary/` was made with all of this.
- `bm key` and `bm rig` replace `-o`, never an input. `bm rig` replaces a generated picture only if the previous scene at `-o` lists its bare filename as an asset or you pass `--force`. Rig output filenames must fit in 255 bytes and differ even after Unicode normalization, ignoring case and changing `/` to `_`.

What the picture needs: arms and legs held away from the body, with some clear pixels between; and all of the trunk to be seen, because a picture has nothing behind the arm that lies on it. A joint outside of the figure is an error that names the nearest pixel, and limbs that touch are taken apart there, with a warning that names the place. Draw the picture up to four times as large as it is shown; a larger one only costs time. `examples/painted.json` was made this way: `bm render examples/painted/picture.json` drew the picture, and `examples/painted/joints.json` has its joints.

## Hair, cloth and ropes

A spring lets a chain of bones follow through by itself, so it needs no keys. It goes on the rig, with the bones from root to tip:

```json
{
  "springs": [{"id": "scarf", "bones": ["scarf_1", "scarf_2", "scarf_3"], "stiffness": 0.15, "ground": 640}]
}
```

- `stiffness` pulls back to the keyed pose. Keep the default 0.3 for hair, use 0.15 to 0.2 for a scarf and 0 for a rope. At 1 the chain is rigid. At 0.1 and below, a short chain hangs almost straight down whatever its pose.
- `bend` (0.5) keeps each link at its keyed angle to the one before. `drag` (0.06) is the share of its speed that the chain loses in a tick.
- `air` (0.72) is the share of the body's speed that the air round the chain has, up to the pace of a walk. So a plait hangs on someone who walks and streams behind someone who runs. 0 drags it behind any movement.
- `gravity` (0.25) is in canvas pixels per square tick and does not grow with the actor. `ground` is a canvas `y` that the bones cannot pass; leave room for the width of the art.
- A chain starts at rest. Only long ones do not: 64 links keyed sideways at a stiffness of 0.1 or less still move after tick 0.
- A cut carries the chain along instead of whipping it: a `hold` key or a first key that moves the actor, a flip, a hidden actor, or a move too far for one tick.

`wind` goes on the scene and blows on every spring, in the units of `gravity`:

```json
{
  "wind": {"x": -0.35, "gust": 0.6, "keys": [{"t": 48, "x": -0.35}, {"t": 72, "x": 0.5, "ease": "inout"}]}
}
```

`gust` (0.3) makes it swell and sends ripples from root to tip; 0 is steady. Another `seed` gives other gusts. A spring's own `wind`, 0 to 4, is its share.

# Error codes, warnings and findings

Read this when `bm check` or `bm critique` reports something, when a command fails, or when you want to know how far to trust the critic.

Contents: [Where to start](#where-to-start) · [Errors and warnings from `bm check`](#errors-and-warnings-from-bm-check) · [Command errors](#command-errors) · [Findings from `bm critique`](#findings-from-bm-critique) · [Full critique: `--full`](#full-critique---full)

## Where to start

1. Run `bm check` until it reports nothing. An unknown field or word stops it at once (`bad_json`), so those come one at a time; after that it lists every error in one run. `no_voice` is only a warning.
2. Run `bm critique scene.json --full --strips look`. Fix every `fault`. Read every `warning` and decide.
3. Look at a contact sheet, then at the strips, then at one full-size still for each text and each contact. The critic measures defects, not taste: only your eyes can tell whether a frame is empty, a pose is weak or a joke falls flat.
4. Change the scene and start again at 1. Two or three rounds are normal. Stop when a round changes nothing a viewer would see.

The most common findings, and the first fix to try:

| Finding | Usual cause | First fix |
|---|---|---|
| `foot_slide` | `x` keys under a walking clip | use a `move` action |
| `pop` | two things move the same limb at once, or a key follows directly after an action | start the second one 4 to 8 ticks later, or remove the key |
| `overreach` | the target of a hand or foot is too far away | move the actor closer; use `contacts` only for things within reach |
| `float` | a `y` key on a figure that acts | remove the `y`; use `jump` |
| `backward_joint`, `stiff_legs`, `bent_knees` | bone keys on the legs | use actions, or keys on the `ik` feet |
| `frozen`, `still` | a held pose or title card | push the camera in to 1.05, or add `idle` |
| `text_brief` | the entrance animation uses up the reading time | start earlier, or use fewer words |
| `text_cut` | the camera zooms in, or the line is too long | `"space": "screen"`, a smaller size, or `width` to wrap the text |
| `text_covered` | a figure or card is in front of the text | put the text on its own layer at the end of `layers` |
| `text_contrast` | light text on a light background | a darker colour, or a plain shape behind the text |
| `merged` | figure and background have the same colour | another `palette`, or an `outline` |
| `flicker`, `flash` | two keys one or two ticks apart, or an intended one-frame flash | hold it for 4 ticks; keep it if it is the frame of an impact |
| `blank` | nothing on screen at the start or between two scenes | start earlier, or overlap by 4 ticks |
| `masked` | the music is too loud | `music.volume` 0.3 |
| `off_sync` | a sound starts at a fixed tick | tie it to the moment: `"start": "jab.contact"` |
| `loudness`, `silence` | there is no background sound | add `music`, or `auto` |

Three findings you can ignore or silence:

- A `pop` or `unread` on something fully transparent or hidden at that tick is harmless. Set `"visible": false` there to silence it. The same goes for `foot_slide` on a figure that hangs in the air.
- `low coverage` means that most of a movement was too short to judge. This is normal in fights: look at the strips there.
- A shadow or outline copy that you put behind a text is reported as `text_covered`, because it sits behind its own letters.

A rig made entirely of solids, without `roles` or `beast`, counts as a prop. `bm critique` checks its motion, but not its edges for sliding feet or its controls for overreaching limbs.

To judge movement from stills:

```sh
bm render scene.json -o p.png --frame 52                                  # one still at full size
bm render scene.json -o sheet.png --sheet 6x4                             # 24 moments
bm render scene.json -o arc.png --frame 40 --onion 3:6 --trail ana/hand_l # an arc and its spacing
bm pose scene.json --frame 52 --actor ana                                 # numbers: bones, bounds, drawing order
```

`--frame` takes a number. `python3 scripts/moment.py scene.json jab.contact` prints the tick of a named moment.

## Errors and warnings from `bm check`

Each entry has a `level`, a `code`, a `path` (a JSON pointer such as `/actors/0/keys/3/bones/arm_l`), a `message` and often a `hint`. Errors block rendering; warnings do not.

| Code | Meaning | Fix |
|---|---|---|
| `unknown_ref` | unknown reference: nothing in the scene has this name. On `actions`, the rig has no `roles` | use the name in the hint, which is the closest match, or define the missing layer, rig, beat or asset |
| `duplicate_id` | duplicate id: two things share a name, possibly across two packs | rename one; for packs, use `as` or `override` |
| `cycle` | circular dependency: something is attached to itself, uses or extends itself, or has a start time that depends on itself | break the loop at `path`: give one of the two a fixed tick or another parent |
| `out_of_range` | a number is outside its limits, two fields contradict each other, or the scene needs too much memory: 268 million pixels of pictures, an hour of stereo sound at 48 kHz (345.6 million samples) or 1 GiB of files. Assets with the same content count once, as long as no more than 2 GiB have to be read to compare them | use a value within the range in the message; `bm features PART.FIELD` prints it. Do not make pictures larger than they appear on screen |
| `missing_attachment` | the name is not in the `default` skin, nor in every list of skins that an actor wears | add a part with that name for the slot to the `default` skin, or correct the name |
| `bad_path` | invalid SVG path data; the message gives the byte offset | correct the data at that byte: a command letter first, then its numbers |
| `bad_color` | invalid colour: not `#rrggbb`, `#rrggbbaa` or a `$name` from the palette | write all six or eight digits; names such as `red` and short forms such as `#f00` are not accepted |
| `bad_weights` | the mesh weights of a vertex do not add up to 1 | divide each weight by their sum |
| `bad_limit` | the minimum is greater than the maximum | swap them |
| `ik_chain_too_long` | `length` is greater than the number of bones that lead to `tip` | reduce `length` |
| `ik_overlap` | two IK chains share a bone | shorten or remove one of them |
| `spring_overlap` | a spring uses a bone that another spring, an IK chain, a lock or a connector already moves | remove that bone from the spring's `bones` |
| `key_order` | the keys are not in order of `t` | sort them by time |
| `duplicate_key` | one property has two keys at the same tick | merge the keys, or move one by a tick |
| `bad_asset` | the file cannot be read, does not match its `type`, or lies outside the folder of its pack | correct `path`, which is relative to the scene file |
| `unsupported_font` | the font has no TrueType outlines | use a `.ttf` file, or `lib:round`, `lib:serif`, `lib:sans` or `lib:poster` |
| `empty_scene` | warning: the scene has nothing to show | add an actor, `words` or an effect |
| `no_voice` | warning: a line has no recording yet, so it is silent and its length is an estimate | run `bm voice scene.json`; without Vois you can leave it |
| `dropped` | warning: a setting has no effect here, or a file of another program cannot hold it | remove it, or accept the loss |
| `rasterized` | in an export: a shape or brush stroke was turned into a picture | nothing, if a picture will do; `--allow-lossy` writes the file |
| `heavy` | warning: a frame paints so much area that it is expected to take over 2 seconds to draw at full size. The estimate is based on a few ticks | make the actor or effect named in the hint smaller, or draw fewer of them |

## Command errors

The exit code tells you what kind of failure it was. With `--json`, the command prints one JSON object to standard output: a word in `error`, a `message`, and for scenes the list in `notes`.

| Exit code | Meaning | Who can fix it |
|---|---|---|
| `0` | success; there may still be warnings | |
| `1` | invalid scene or file; with `critique --strict`, also a fault or low coverage | you: read `notes` and change the scene |
| `2` | wrong usage: an unknown flag, format or path | you: run `bm COMMAND --help` |
| `3` | reading or writing failed | you, or whoever owns the folder |
| `4` | the video encoder failed: `ffmpeg` is missing or stopped | whoever can install `ffmpeg`; stills, GIF and APNG work without it |
| `5` | the export would lose something | you: accept it with `--allow-lossy`, or change the scene |
| `6` | the voice service failed | usually the owner of the Vois account |

A command writes all of its files or none. If it fails, existing files stay as they were and nothing is left behind. The exception is `bm voice`, which keeps the recordings it already has, because they may have cost money.

| `error` | Exit | Meaning | Fix |
|---|---|---|---|
| `invalid_scene` | 1 | the scene has errors | `notes` lists all of them: fix them in one go |
| `invalid_figure` | 1 | `bm rig` cannot build a rig from the picture | compare `joints` with the picture; `notes` names the joint |
| `bad_json` | 1 | the file is not valid JSON, or it contains an unknown field or word, such as `"ease": "springy"`. `bm` stops at the first one, so there may be more | the message gives the field and its position. Look for an extra comma, or look up the words that the field accepts in [every field](../skills/bloodymary/references/fields.md). Then check again |
| `bad_file` | 1 | a file from another program cannot be read, for one of [these reasons](#import-errors) | save it again in that program |
| `bad_patch` | 1 | a step of the patch does not match the scene | compare its `path` with the scene; nothing was changed |
| `bad_id` | 1 | the name is not allowed for a library item | rename it, or add the whole file as one item with `--name` |
| `bad_lock` | 1 | `lock.json` in the voice folder is damaged | repair it by hand; deleting it loses the record of what was paid for |
| `duplicate_output` | 1 | `bm rig` would write two things to the same file | give them different ids |
| `no_audio` | 1 | you asked for a `.wav`, but the scene has no sound | add `"audio": {"auto": true}` |
| `not_found` | 1 | `bm features` found nothing for the word | try one of the words that it suggests |
| `nothing` | 1 | the file contains no rig, motion, path or asset to add to the library | add another file |
| `in_doubt` | 1 | the library contains something unreadable, so `bm lib gc` removed nothing | repair or remove that item |
| `usage` | 2 | an argument is missing, unknown or wrong | the message says which one |
| `gif_fps` | 2 | the scene has more than 50 frames a second, which GIF does not support | render `.apng` or `.webm`, or lower `fps` |
| `outside_root` | 2 | the path is outside the folder given to `bm mcp --root` | keep all files of the scene in that folder |
| `too_long` | 2 | the answer would be too large | ask for fewer ticks, or for one `actor` |
| `io` | 3 | a file or folder could not be read or written | check the path and the permissions; `bm` does not create folders |
| `input_is_output` | 3 | the output would overwrite a file that the command reads | choose another output |
| `changed` | 3 | `bm skill --install` found files that someone has edited | `--force` overwrites them |
| `linked` | 3 | a library folder is a symbolic link | use the real folder |
| `mcp` | 3 | the MCP server lost its input or output | restart it |
| `encoder` | 4 | `ffmpeg` is missing or reported an error | read its output in the message; `ffmpeg -version` shows whether it is installed |
| `png` | 4 | a picture could not be encoded | render at a smaller size |
| `lossy` | 5 | the target format cannot hold everything in the scene | `notes` lists the losses; `--allow-lossy` accepts them |
| `no_vois` | 6 | Vois Studio was not found | install it, set `$BM_VOIS` to its program, or work [without it](#without-vois) |
| `vois` | 6 | Vois Studio returned an error | the message contains it |
| `bad_take` | 6 | the recording that came back is not a WAV file | request it again with `--again ID` |
| `held` | 6 | the line was requested before and may already have been charged | let the user decide; `--again ID` requests it once more |
| `unsettled` | 6 | a charge at Vois is still open | wait until it is settled, then use `--settled` |

### Import errors

When `bm import` cannot read a file, it gives one of these reasons and the byte offset: `truncated` (the file ends too early), `too_large`, `bad_magic` (wrong file type), `unsupported` (unknown version), `bad_value`, `count_limit` (too many parts), `cycle` and `bad_reference` (parts that refer to themselves or to nothing), `trailing_bytes`, `bad_compression` and `bad_checksum` (damaged file). Save the file again in its own program, or ask for another copy.

## Findings from `bm critique`

`bm critique scene.json` checks the motion at every tick. Each finding names the actor, the part and the ticks (`to` is exclusive) and gives a hint. There are three levels:

- `fault`: an error that a viewer will see;
- `warning`: possibly a choice of style;
- `note`: something that is probably intended, such as a held title card, a sign that keeps blinking, or a foot that shifts between two poses.

`bm` finds legs, spine and head from the shape of the rig, never from bone names. Draw the rest pose standing, and give each leg an `ik` entry with its `foot`.

| Code | Meaning | Fix |
|---|---|---|
| `foot_slide` | a planted foot slides along the ground, or along the surface that its contact names | move the actor at the speed of the clip, or pin the foot with `contacts` |
| `pop` | something jumps, turns or changes size within one tick, or the body drops and recovers within a quarter of a second, without a `hold` key, a swap or a camera cut to explain it | spread the change over 3 ticks, fade the clip, or use a `hold` key |
| `overreach` | an IK target is farther away than the limb is long | move the target or the body closer |
| `float` | no foot touches the ground for longer than a jump would explain | put a foot down, shorten the gap, or jump higher |
| `slouch` | the figure leans too far: over 20 degrees from hip to head for a whole walk or nearly all the time it stands, or 22 to 48 degrees for 1.6 s while standing. A deeper lean counts as a bow | bring the spine closer to upright |
| `bent_knees` | the supporting knee never gets straighter than 12 degrees, or both knees stay bent by 45 degrees while the figure stands with its feet together | raise the hip over the supporting foot. If a `cast` figure is old, sad or sneaking, the bend is intended: ignore the warning |
| `stiff_legs` | no knee bends while the leg swings forward | lift the swinging foot |
| `no_flight` | the figure moves at running speed, but one foot is always on the ground | shorten the time each foot is down, or slow the actor |
| `frozen` | a large figure does not move for 24 ticks, or something stops halfway or mid-turn while the rest goes on | loop a breathing clip or add a blink; give the thing its next key |
| `linear` | a long turn at constant speed that stops dead | put an `ease` on its first key |
| `off_screen` | the camera misses the figure, its head or its feet, a thing comes to rest partly outside the frame, or a close shot cuts at the neck. A shot from the waist up is fine | move the camera or the actor |
| `tiny` | the figure stays below 3% of the frame's height | zoom in, or hide it |
| `unread` | an attachment, expression or skin is visible for less than 3 ticks, or less than an eighth of a second below 24 fps | hold it longer |
| `backward_joint` | a leg joint bends the wrong way compared with its rest pose, or a knee bends against the way a turning figure faces | set `bend` on the leg's `ik`, or give its bones a `limit` |
| `footfall` | a four-legged animal puts its feet down in the wrong order, such as both hind feet in a row | land a hind foot, then the front foot of the same side, then the other two, a quarter of the cycle apart; or use `move` |
| `legs_unknown` | no legs were found, so feet, walk and posture were not checked | add `ik` for the legs, or ignore it if the figure has none |

`--strict` exits with 1 on a fault or low coverage. `--actor ID` limits the report to one actor, `--frames A:B` to a range of ticks. The report lists at most 200 findings, the worst first; `dropped` counts the rest. Walking on the spot over a moving background is reported as `foot_slide`.

`--json` adds `metrics` for each character. Lengths are measured in leg lengths, so you can compare rigs. A value that the scene does not show is null.

| Field | Meaning |
|---|---|
| `legs`, `leg_length` | the number of legs found, and their length in pixels |
| `stride`, `cadence` | the distance between two landings of one foot, and the steps per minute |
| `contact` | the share of time that a foot is down while the actor travels: about 0.6 in a walk, below 0.5 in a run |
| `mean_speed`, `top_speed` | leg lengths per second |
| `hip_rise` | how far the hip moves up and down within a step |
| `lean` | the average angle from hip to head off the vertical, positive to the right |
| `in_frame` | the share of its visible ticks that the actor is on screen |

### Coverage

A report without faults only tells you about what was checked. Every report therefore ends with its `coverage`: for each check, how many ticks it judged out of those it should have, and which stretches it skipped and why. Without `--full`, it states that picture and sound were not checked. If most of an actor's movement was not judged, the report says `low coverage`, and `--strict` fails. Skips with a reason in the scene, such as a sneaking walk, are listed but do not count.

In JSON, `coverage` contains `checks` (`check`, `judged`, `due`), `skipped` (`check`, `actor`, `from`, `to`, `why`), `more` (how many skips are not listed) and `weak` (the actors with low coverage).

## Full critique: `--full`

`bm critique scene.json --full` also draws every frame at a small size, draws texts and figures again with and without them, and listens to the finished mix. It needs no other program. The findings have the same form, plus a `place` in canvas pixels where that applies.

| Code | Meaning | Fix |
|---|---|---|
| `flicker` | part of the picture changes and changes back within 1 to 3 ticks | remove the key named in the hint, or hold it for 4 ticks |
| `flash` | most of the picture, or the camera, changes and changes back within 1 to 3 ticks | remove the key named in the hint, or hold it for 4 ticks |
| `blank` | only the background is visible | bring something in earlier, or shorten the gap |
| `still` | not a single pixel changes for 2 s | keep something moving, or shorten the hold |
| `threads` | separate drops of a liquid are briefly joined by threads | lower `smoothing`, or raise `threshold` |
| `text_cut` | a text is partly or never inside the frame | move it, make it smaller, or wrap it |
| `text_covered` | a text is behind something, or overlaps another text | move it, or raise its layer or `z` |
| `text_small` | the letters are smaller than 1.6% of the frame's height | enlarge them |
| `text_contrast` | the contrast between the letters and what is really behind them is below 3 to 1 | change a colour, or put a plain shape between them |
| `caption_lost` | a spoken line has no text on screen, or its text disappears more than half a second before the voice ends, although other lines have one | show the text as long as the line lasts, or set `captions: true` |
| `text_brief` | a text is on screen for less than 0.25 s plus 1 s for every 25 characters, or a caption is pushed off by the next one | hold it longer, or use fewer words |
| `merged` | over 60% of a figure has the same colour as what is behind it | change the palette, or add an `outline` or `glow` |
| `clipped` | a recording is distorted: its peaks are cut flat. `part` names the track | export the file again at a lower level |
| `dropout` | a recording has a gap | export the file again |
| `click` | a sound starts, ends, loops or breaks off abruptly and clicks | add a short fade |
| `loudness` | the mix is far from -14 LUFS | raise `volume` |
| `silence` | nothing is heard for 3 s | let a sound or the music continue |
| `masked` | speech is less than 6 dB above the other sounds in the frequency range of the voice | use `duck` under `lines`, or lower the music |
| `off_sync` | a sound or voice comes more than 45 ms before or 90 ms after its blow, footfall, bounce or landing, or the mouth does not open and close with the voice | move it by the ticks in the hint, or tie it to a beat |
| `unheard` | a blow, an explosion, a bounce or most footfalls have no sound, or a mouth moves while nobody speaks | set `auto`, or add a sound there |

`--strips DIR` writes up to 6 pictures, each with 12 consecutive frames around the worst findings and the fastest movements. The report names each file with its ticks. **Look at them**: they show what one still per second misses. The MCP tool `critique` takes `"full": true` and returns the same JSON together with the pictures. In Blood, the same checks are available as `bm.critique.watch`, `bm.look` and `bm.listen`.

### What the critic misses

**It measures defects, not taste.** It cannot tell whether a pose is strong, a joke lands or the music fits. It also misses defects, so a clean report does not replace a look at the strips.

In one test, another agent planted faults in scenes unknown to the author of these checks (build `2e7d95b`, 31 December 2026). `bm critique` found 26 of 57 clear faults and 12 of 30 borderline ones, and reported nothing on 27 of 30 clean scenes. "0 faults" means that it found none of the faults it knows, not that the video is good.

- **Mostly found:** sliding feet, bent knees, slouching, flicker, flashes, blank frames, small, faint or brief texts, missing captions, clicks, gaps, clipping, a voice drowned by music, mouths out of sync.
- **Mostly missed:** sounds that come early, late or not at all; threads between liquid drops; single parts that jump; partly covered text; a figure that floats above the ground; a prop that leaves the hand; juddering motion; a jerky camera; jumps in loudness; a voice that is cut off; a caption that differs from the spoken words.

Known limits:

- **Flicker** is not found behind something that moves there too, unless the actor's own `visible`, `opacity`, `tint` or `z` causes it, nor under sparks, puffs, bolts and beams, nor below 0.1% of the picture.
- **Flicker during camera moves:** small things, thin lines and fine patterns are missed. When the camera moves faster than about 1/300 of the frame's width per tick (1/180 in a 9:16 frame), larger things that blink are still found, but the tick does not count as judged. In slower moves, things narrower than about 3% of the width (6% in 9:16) may be missed, and stripes 3 px wide with 1 px gaps can be reported as flicker by mistake. A thing that changes only by `trim` for one tick is also reported as `flicker`.
- **Figures and props:** a prop that blends into the background, and a slump shorter than 1.6 s, are not reported.
- **Sound:** a gap under other sounds, a sound that belongs to nothing in the scene (such as a hit within a song), a blade or hand that strikes by keys without a sound, and two mouths or sounds that are less than about 200 ms out of sync are not reported.
- **Mouths** are only checked in a slot called `mouth` or the one named in `speech`.
- **Texts** of the same actor that overlap each other are not reported.
- **Threads** are only checked in a `liquid`, and short thin ones are missed. A splash that breaks up can be reported as `threads` by mistake.

# Installation, commands and output

Read this to install `bm`, choose an output format, run the commands in the right order, connect it over MCP, or import and export files.

Contents: [Install](#install) · [Output formats](#output-formats) · [Commands](#commands) · [MCP server](#mcp-server) · [Rendering](#rendering) · [Import and export](#import-and-export)

## Install

Run `bm --version` to check whether `bm` is installed. If it is not, https://bloodymary.dev/llms.txt says how to get it. `bm` is a single file without dependencies. Some features need other programs:

- **`ffmpeg`** on the `PATH` for MP4, WebM and any sound file that is not WAV, such as an MP3 track. Stills, GIF, APNG and SVG work without it.
- **[Vois Studio](https://vois.so)** for spoken lines: see `sound.md`.

If you cannot get `bm`, say so and use another tool. Do not write a scene that nobody can render.

To install the skill, run `npx skills add bloodymary.dev`. Without a network, `bm skill` prints it, and `bm skill --install DIR` writes it into the folder where your agent keeps its skills. `bm features WORD` looks up a feature or the fields of a part.

- **Symbolic links:** the skills folder itself can be a link. `bm skill --install` refuses links at `bloodymary` or at any path inside it, even with `--force`.
- **Updates** replace only files that you have not changed; the hashes are in `.bm-skill.json`, so keep that file. Use `--force` to overwrite changed or unknown files and the record itself.

`bm` is free, and your videos are yours for any purpose. Only a commercial application that contains or runs `bm` needs a commercial licence: see [licence.md](../skills/bloodymary/references/licence.md).

## Output formats

| For | Render | |
|---|---|---|
| a finished video | `.mp4` | quality 18 is good; 14 for further editing, 24 for a small file |
| an overlay for an editor or a page | `.webm` without a `background` | Premiere and Final Cut do not read its transparency: PNG frames, or ProRes as below |
| a chat, a mail | `.gif` | 600 px and 15 to 24 fps, no gradients; `.apng` for clean edges |
| a thumbnail, a slide | `.png` with `--frame` | |
| art for the web | `.svg` with `--frame` | shapes and lines stay vector; meshes, filters and solids with several faces in view use embedded pictures |
| only the sound | `.wav` | |
| frames for another program | `frames/%04d.png` | |

```sh
ffmpeg -framerate 30 -i frames/%04d.png -c:v prores_ks -pix_fmt yuva444p10le overlay.mov
ffmpeg -i video.mp4 -c:v libvpx-vp9 -i overlay.webm -filter_complex "[0][1]overlay" -c:a copy out.mp4
```

`-framerate` is the `fps` of the scene. In the second line the decoder has to be named, or the transparency is lost. `--frames 48:96` renders a part, `--mute` leaves out the sound, `--jobs` limits how many frames are drawn at once. For Remotion, HyperFrames or a page, a transparent WebM is a video element like any other.

## Commands

A scene is one JSON file. `bm` checks it, tells you where everything is, and renders it. You never need a window.

```sh
bm new explainer -o scene.json         # or fight, story, promo, talk: a short scene of that kind, to change
bm new teacher -o scene.json           # or anybody that `cast` knows: woman, robot, puppy, tabby, horse and so on
bm new humanoid -o scene.json          # a character with its whole rig written out; also stick, bird, spider
bm rig ana.png --joints ana.json -o ana_scene.json   # a rig from one picture of a whole figure
bm lib list                            # what a scene can use without writing it
bm check scene.json --json             # the problems, each with a JSON pointer and often a hint
bm pose scene.json --frame 12          # where bones, slots and IK ended up, in canvas pixels
bm pose scene.json --frames 0:132      # the same for each of these ticks, in one answer
bm critique scene.json                 # what is wrong with the motion, and which key to change
bm critique scene.json --full --strips look   # also every frame and the mix, and pictures of the moments to look at
bm render scene.json -o sheet.png --sheet 6x4   # 24 moments in one picture
bm render scene.json -o out.mp4
```

Work in that order: **check, pose, critique, critique --full, look at the strips, render**. `bm schema --part Bone` prints the schema of one thing with all that it needs, `bm schema --list` names the parts, and `bm schema` alone prints everything, which is long.

`bm pose` also lists `order`: every slot and effect that the frame draws, from back to front, across layers, actor `z` and `attach.under`. Slots that show nothing are not in it.

`bm pose --frames A:B` prints `{"fps", "width", "height", "from", "to", "trail", "frames": [...], "next"}`, where each of `frames` is what `--frame` prints for that tick. The scene is read and prepared once, so a program that draws the figure itself asks once and not for each tick. `--actor ID` leaves out all other actors, which makes the answer of a full scene much shorter. As a tool of an agent, one answer holds about a megabyte: `next` is then the tick to ask on from, and null when the range is whole.

Units are pixels, degrees and ticks (one tick is one frame). x points right, y points **down**, angle 0 points right, and positive angles turn clockwise. Unknown fields are errors.

## MCP server

`bm mcp --root DIR` serves the commands over standard input and output by the Model Context Protocol:

```json
{"mcpServers": {"bm": {"command": "bm", "args": ["mcp", "--root", "/path/to/scenes"]}}}
```

The tools are `features` (this map, or a file of the skill), `schema`, `new`, `patch`, `check`, `critique`, `pose`, `sheet`, `render`, `import`, `export`, `lib_search` and `lib_show`. `sheet` answers with the picture itself: evenly spaced frames, or one still with `frame`, `onion` and `trail`. Paths count from the root, and nothing outside of it is read or written, not even a picture or a pack that a scene names. The library is `.bm/lib` in the root, then the one beside the scene; `$BM_LIB` and `~/.bm/lib` count only when they lie inside the root.

## Rendering

The name chooses the format: `.mp4`, `.webm` (keeps transparency), `.gif` (up to 50 frames a second), `.apng`, `.png`, `.jpg`, `.svg`. `%04d` in the name of a still writes a numbered sequence. `--size` stretches to fit. MP4, WebM and sounds that are not WAV need `ffmpeg` on the `PATH`; nothing else does. A `.wav` holds the sound alone.

Two marks help you judge motion from one still (`.png` or `.jpg`):

```sh
bm render scene.json -o arc.png --frame 40 --onion 3:6 --trail hero/hand_r --frames 10:80
```

- `--onion N[:STEP]` lays N earlier poses (blue) and N later ones (orange), STEP ticks apart, behind the actors that move. N is at most 24.
- `--trail ACTOR/BONE` draws the path of the bone's tip as the still's camera sees it. There is a dot for each tick, so wide gaps are fast and dense dots are slow. Every tenth tick has a larger dot, and the still's own tick a white one. `--frames` limits the path.

The same scene always gives the same pixels on the same kind of processor.

## Import and export

`bm import` reads Pivot `.piv` (versions 2 to 5) and `.stk`, and Stick Nodes `.nodes`, `.nodemc`, `.stknds` and zips of them. `bm export` writes `.piv`, `.stk`, `.nodes` and `.stknds`. An export that would lose anything stops with exit code 5 and lists the losses; `--allow-lossy` writes it anyway.

It also reads StykAnimate's `.stkz`, `.styk` and `.stykmov`, as far as their layout is known: figures, their poses and keys, joins, images and the camera. Everything else is a note, among it text, clip frames, layers with their own timeline, rigs and styles. An image has no known place on its bone and holds the bone by its bottom corners. No file made by StykAnimate itself has been tried yet.

A Stick Nodes project holds shapes, brush strokes and images as pictures in front of or behind the lines of their actor. A `.nodes` figure has no pictures.

Files for Stick Nodes have only been read back by `bm` itself. No Stick Nodes app has confirmed them yet.
