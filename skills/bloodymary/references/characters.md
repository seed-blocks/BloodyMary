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
- A figure from your own art, in parts or as a sheet of sprites: [sprites.md](sprites.md), from cutting to the rig. The brief for an image model that paints it: [prompts.md](prompts.md). From one whole picture: `bm rig`, [rigs.md](rigs.md).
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
| `reach` | `at` a place, with `busy` for work there (cutting, painting) or `take` for a thing; `"give": "boy"` hands over what is held |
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

<!-- try {"canvas":{"width":1920,"height":1080},"duration":140,"use":["lib:humanoid"],"layers":[{"id":"main"}],"actors":[{"id":"hero","rig":"humanoid","layer":"main","keys":[{"t":0,"x":300,"y":600}]},{"id":"bob","rig":"humanoid","layer":"main","keys":[{"t":0,"x":900,"y":600}]},{"id":"a","rig":"humanoid","layer":"main",@}]} -->
<!-- clip: A tired figure looks at someone, brightens up, opens a hand and ends in a hero pose. -->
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

<!-- stills {"of": ["proud", "tired", "sad", "happy", "angry", "scared", "sneaky", "drunk"], "frame": 40, "alt": "The eight moods on one figure that only stands there."} {"canvas": {"width": 480, "height": 640, "background": {"type": "solid", "color": "#dfe9d8"}}, "duration": 42, "layers": [{"id": "m"}], "actors": [{"id": "a", "cast": {"as": "teen", "seed": 6}, "layer": "m", "view": "side", "size": 560, "keys": [{"t": 0, "x": 240, "y": 610, "mood": {"type": "@", "amount": 1}}], "actions": [{"type": "idle", "duration": 42}]}]} -->

<!-- stills {"of": ["stand", "hero", "ready", "contrapposto", "sit_floor", "slump", "triumph", "think", "cross_arms", "hands_on_hips", "salute", "kneel", "guard", "cower", "dance", "facepalm"], "frame": 12, "alt": "Sixteen of the poses, written as @NAME."} {"canvas": {"width": 640, "height": 640, "background": {"type": "solid", "color": "#dfe9d8"}}, "duration": 13, "layers": [{"id": "m"}], "actors": [{"id": "a", "cast": {"as": "hero", "seed": 2}, "layer": "m", "view": "side", "size": 500, "keys": [{"t": 0, "x": 320, "y": 600}], "actions": [{"type": "pose", "name": "@", "duration": 12}]}]} -->

A gesture is an action. While a `move` runs, only the upper body acts and the feet go on. Give it a `start` inside the move.

<!-- try {"canvas":{"width":1920,"height":1080},"duration":400,"use":["lib:humanoid"],"layers":[{"id":"main"}],"actors":[{"id":"hero","rig":"humanoid","layer":"main","keys":[{"t":0,"x":300,"y":600}]},{"id":"a","rig":"humanoid","layer":"main","keys":[{"t":0,"x":300,"y":600}],@}]} -->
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

<!-- try {"canvas":{"width":1920,"height":1080},"duration":400,"use":["lib:humanoid"],"layers":[{"id":"main"}],"rigs":[{"id":"v","extends":"humanoid",@}],"actors":[{"id":"a","rig":"v","layer":"main","keys":[{"t":0,"face":{"joy":0.5}}]}]} -->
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

<!-- clip: A woman stands with her back to the viewer, looks back over her shoulder, turns round and waves. -->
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

Hold the old direction with a second key, as at tick 50, or the turn starts at tick 0. Allow at least twelve ticks for a large turn. `"gaze": {}` releases the look. A rig from `lib:humanoid` needs `"turnaround": {}` to do this; for your own drawings, see [sprites.md](sprites.md#turnarounds).

## Attach one actor to another

<!-- try {"canvas":{"width":1920,"height":1080},"duration":400,"use":["lib:humanoid"],"layers":[{"id":"main"}],"rigs":[{"id":"sword","bones":[{"id":"b","length":50}],"slots":[{"id":"s","bone":"b","shape":{"type":"shape","parts":[{"d":"M0 0 H90 V90 H0 Z","fill":{"type":"solid","color":"#ffffff"}}]}}]}],"actors":[{"id":"hero","rig":"humanoid","layer":"main","keys":[{"t":0,"x":300,"y":600}]},@]} -->
```json
{"id": "sword", "rig": "sword", "layer": "main",
 "attach": {"actor": "hero", "point": "hand_l", "under": "fingers_l"}}
```

`under` draws the sword just below that slot of the hero, so it sits between palm and fingers. A `point` must be in the parent's `default` skin. The child follows position, turn, mirror and scale unless you switch the last two off.

## Keep feet from sliding

Use a `move` action. Or key the foot targets in world space, or use a clip with actor-space targets and move the actor at the clip's own speed. The starter's `walk` covers 8.054 pixels a tick, and its `run` 25.53. To test it, `bm pose scene.json --frame 0 --trail hero/shin_l` prints that tip at every tick: x must not change while the foot is down.

### Contacts

A contact pins the end of an IK chain to a place for a while, whatever the keys say. It goes on the actor:

<!-- try {"canvas":{"width":1920,"height":1080},"duration":400,"use":["lib:humanoid"],"layers":[{"id":"main"}],"rigs":[{"id":"t","extends":"humanoid","bones":[{"id":"forearm","parent":"chest","length":40}]}],"actors":[{"id":"titan","rig":"t","layer":"main","keys":[{"t":0,"x":600,"y":600}]},{"id":"a","rig":"humanoid","layer":"main","keys":[{"t":0,"x":300,"y":600}],@}]} -->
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
