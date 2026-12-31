# Characters, gestures, fights, animals

Contents: [Make one](#make-one) · [Move](#move) · [Gestures](#gestures) · [Face, gaze, mood, hands](#face-gaze-mood-hands) · [Props](#props) · [Fights](#fights) · [Animals](#animals) · [Moments](#moments) · [A figure from a picture](#a-figure-from-a-picture) · [Rigs of your own](#rigs-of-your-own)

## Make one

```json
"place": {"name": "room", "time": "night"}, "look": "soft3d",
"actors": [{"id": "ana", "cast": {"as": "teacher", "seed": 3, "hair": "bun"}, "keys": [{"t": 0, "face": {"joy": 0.5}}]},
           {"id": "rex", "cast": "beagle", "size": 300, "ahead": 20, "keys": [{"t": 0, "x": -80}], "actions": [{"type": "move", "to": 700, "style": "trot"}, {"type": "sit"}]}]
```

- `cast` draws somebody from a kind and a seed; `docs/scene.md`, The short way, lists kinds, hair, clothes, builds, places, looks and shots. Keep the seed to have the same person in the next film.
- **Age and build make the person.** `"age": "old"` on any kind, `"build": "round"`, `"wear": "overcoat"`, `"extra": ["beanie", "peg_leg"]`, `"hair": "plait"`, `"big_beard"`: ask for them before you draw anything by hand. A part drawn by hand breaks in motion.
- Whoever talks to us and stays is built from the front (`"view": "front"`), close when alone. `"view": "side"` for profile.
- `"prop": "chair"` makes an actor a thing, `"holds": "book"` puts one in the hand, and `ahead` starts an actor in the middle of what it does.
- A ball, a cup, a hat in the air: `"flights"` on the thing and the shot `flight`; `examples/studio/trick.json` has a flick, a volley and a goal.
- Shots in one line: `{"type": "two", "on": ["ana", "rex"]}`, `close`, `push_in`, `follow`, `eyes`, `impact`, `slow`.

The older way, for a figure whose every part you want to change:

```json
"use": ["lib:humanoid"],
"rigs": [{"id": "ana", "extends": "humanoid", "scale": 2.3, "bones": {"head": {"scale": 1.1}},
          "palette": {"top": "#2a9d8f", "sleeve": "#2a9d8f", "shade": "#1f7a70", "trim": "#14524b", "sole": "#2a9d8f"}}],
"actors": [{"id": "ana", "rig": "ana", "layer": "main", "skins": ["short"], "keys": [{"t": 0, "x": 500, "y": 900}]}]
```

- Palette names of `humanoid`: `skin skinshade skinline lid blush blushline`, `hair hairlight hairdark brow`, `iris irisdark`, jacket `top sleeve shade trim`, `shirt`, `scarf scarfshade`, `pants pantshade`, `shoe shoetoe shoeline sole`, `mouth tongue lip ink white whiteshade`. Change a colour with its shades, or the shading looks dirty.
- The skin `short` is short hair; without it there is a ponytail. `scale` on the head bone and the rig makes children (rig 0.6, head 1.45) and giants.
- `bm new humanoid --look mint|noir|rose` writes the whole 100 KB rig in other colours. Keep it as a pack or `bm lib add` it, never inside the scene.
- To keep a character for later videos, put its `use`, `assets` and `rigs` into `ana.json` and run `bm lib add ana.json`. Then every scene in the folder says `"use": ["lib:ana"]`. `--global` keeps it for all folders.

## Move

```json
"actions": [{"type": "move", "start": 0, "to": 700},
            {"type": "wave", "start": 14},
            {"type": "move", "to": 1500, "style": "run"},
            {"type": "jump", "to_x": 1800, "height": 160, "air": "tuck"}]
```

`style`: `walk run sneak march sprint`. Feet are planted for you. Prefer `move` to the clips `walk` and `run`, which slide unless the actor goes at their speed. `"face": "right"` walks backwards to the left, and `path` follows uneven ground. Also: `dash {to}`, `land`, `crouch`, `fall`, `get_up`, `idle`, `freeze`. A walk covers about 1.5 leg lengths a second (a leg is 134 px at scale 1), so 1000 px at scale 2 takes nearly 3 s; set `duration` when it must be shorter, or let the figure start in the picture.

## Gestures

They go on top of a `move` when their `start` lies inside it.

| | |
|---|---|
| `wave point beckon` | `hand` `f` (near) or `b`; `point` takes `at`: `{"actor": "card"}` or `{"x", "y"}` |
| `nod shake_head look` | `look` needs `at` |
| `shrug stop clap think facepalm salute present cross_arms hands_on_hips pray plead` | `duration` holds them |
| `count` | `n` 1 to 5 fingers |
| `talk phone type` | go on for `duration`; `talk` beats time with the hands |
| `laugh cry gasp tremble` | bring their face along |
| `bow cheer push pull throw catch drink carry` | whole body |
| `reach` | `at` a place, with `busy` for work there (cutting, painting) or `take` for a thing; `"give": "boy"` hands over what is held |
| `read stare` | reads what is in the hand; stops and looks at us |
| `hang climb` | leap to an edge and hold on, `slip` for a fright; pull up over it |
| `sit kneel lean pose` | stay until the next move; the seat is 0.45 leg lengths behind and half a leg high |

`intensity` 0 to 2 sets the size. For someone who explains, alternate `talk` with one clear gesture for each sentence, and bind it: `{"type": "point", "start": "price+4", "at": {"actor": "card"}}`. A gesture on every word looks nervous.

Who faces the camera should `wave` with `"hand": "b"`: the near hand crosses in front of the face.

## The decisive moment

- Show the act itself: the hand on the handle (`reach`), the cut, the catch (`hang`). Never put smoke, a dissolve or a cut in its place.
- Time what follows by the act: `"start": "open.contact+8"`.
- After a surprise hold everybody still for a second (`stare`, or a face alone). The laugh is there, not in the next gag.
- Three beats read better than one long one: see it, do it, feel it. Give each its own face key.
- Things hidden by the dark must be `visible: false`, or a dark layer shows them faintly and gives the joke away.

## Face, gaze, mood, hands

In the actor's `keys`; they blend over time and stay until changed.

```json
{"t": "hello", "gaze": {"camera": true}, "face": {"joy": 0.7}},
{"t": "problem", "face": {"joy": 0, "fear": 0.4}, "gaze": {"actor": "card"}, "hands": {"f": "open"}},
{"t": 90, "ease": "inout", "pose": "@hero", "mood": {"type": "proud", "amount": 0.6}}
```

- `face`: `joy sad anger fear surprise disgust smirk focus closed`, 0 to 1. Write `"joy": 0` to end one. From about 0.6 on, `joy` is an open grin, also in the pauses of speech: use 0.3 to 0.4 while someone talks. With no feeling at all a silent face stares; give it a little.
- `gaze`: `{"actor"}`, `{"x","y"}`, `{"camera": true}`, `{}` to end. Whoever talks to the viewer needs `camera`.
- `mood`: `proud tired sad happy angry scared sneaky drunk`; it also changes the walk.
- `hands`: `open relaxed fist point grip flat thumb_up peace claw three four`.
- Poses with `@`: `stand hero contrapposto ready lunge crouch fall sit_floor sit_chair lean_wall slump triumph think cross_arms hands_on_hips salute bow kneel kneel_both pray point wave shrug run walk jump land throw punch guard kick push pull reach_up cower sneak stretch relax lie star dance present phone facepalm`; `"mirror": true` swaps sides.

Blinks, breath and eye darts happen by themselves.

## Props

```json
{"id": "cup", "rig": "cup", "layer": "main", "attach": {"actor": "ana", "point": "hand_l", "under": "fingers_l"}}
```

`hand_l` is the near hand (`f`), `hand_r` the far one; `head_top` takes a hat. Draw the prop along +x from its grip. Set `hands: {"f": "grip"}`. The child scales with its parent.

## Fights

`"fight": {"between": ["kai", "ren"], "blows": [..]}` works out distances, timing, stops and camera; `bm new fight` shows it. Written by hand, a blow lands with:

1. **Distance.** Fists and kicks reach 135 to 140 px x scale (a leg is 134), a sword adds its own length. Closer than 100 px x scale the bodies run into each other, and a `jump` with `flip` needs clear air: go over the other one with `height`, never through. `dash` to the right distance first; `x` counts from hip to hip. Then measure each blow, because a gap shows most in the frozen frame:
   `python3 $S/scripts/moment.py scene.json jab.contact ash/hand_l bo/chest` prints the tick and the gap. Under 50 px x scale it lands. Look at a still of that tick too.
   At the contact, `slash` `across` and `thrust` have the blade in the chest; `down` has already passed to the hip, and `up` stands over the head. `across`, `heavy` is the one to finish with.
2. **One clock.** Give each blow an `id`. The victim reacts at its contact: `{"type": "hit", "start": "jab.contact"}`, and `block` 6 ticks before it.
3. **Weight.** `"stop": 3, "stops": ["bo"]` freezes both for a moment, 2 for a jab and 6 for the last blow. Add `camera.motion` `impact` and one effect at the same moment, and save the largest for the end. Put the effect at the point of contact and keep it smaller than the body (`size` 0.4 to 0.7): a burst over both figures hides the very blow it should sell.
4. **Rhythm.** Do not trade evenly: wait, two quick blows, wait, the big one. Change sides at least once. Hold the last pose for 1 to 2 seconds.
5. **Shots.** A close-up of the eyes or the blade before the exchange and one before the finish (`camera.shots`, `zoom` 2.5 on the head) makes it a film. Keep heads inside the frame on the wide ones.

`punch {hand}`, `kick {foot}`, `slam`, `slash {direction down|up|across, hand, heavy}`, `thrust`, `block`, `draw`, `sheathe`, `hit {from, force}`, `fall`, `get_up`, `jump {air: "flip"}`.

## Animals

`bm new dog -o scene.json` writes a whole scene. In a scene of your own an animal is one line, with its height in pixels, the seed that keeps it the same, and colours if you want others:

```json
"actors": [{"id": "rex", "cast": {"as": "dog", "seed": 3, "palette": {"coat": "#8d99ae", "dark": "#5c677d"}}, "size": 300,
            "keys": [{"t": 0, "x": -100}], "actions": [{"type": "move", "to": 640, "style": "gallop"}, {"type": "sit"}]}]
```

Kinds: `dog cat horse fox wolf bird spider`, and breeds such as `beagle husky corgi tabby ginger bay pinto`; `docs/scene.md`, The short way, lists all.

- `move` with `style` `walk trot canter gallop stalk bound`; a bird has `walk hop` and `fly {to, height, glide}`; a spider `walk run`. In leg lengths a second: walk 1.75, trot 4.1, canter 5, gallop 9. For a run that slows down, write two or three moves in a row: gallop, trot, then `sit`.
- `sit lie get_up jump pounce look {at} bark {times} howl sniff shake scratch stretch eat idle peck`. `sit` and `lie` keep their posture.
- **For a cute one** cast a `puppy`. Try a few seeds with `--frame`.
- They face right; a `move` to the left turns them. Dogs, cats, foxes and wolves look at us with the key `"gaze": {"camera": true}`, and `face` works on them too. Horses, birds and spiders have no face for that: `look` at a point, or cut to a closer shot.
- **Barks and howls make no sound by themselves.** Footfalls do. Bring a sound file as a `track` at `bark.start`, or tell the owner that it is missing.
- Colours of dogs, cats, foxes, wolves and horses: `coat dark light muzzle ear inner paw`. A name that the animal does not have changes nothing and gives no note, so look at a still.

## Moments

`"id": "cut"` on an action names `cut.start`, `cut.end` and, by kind, `wind`, `contact`, `settle`, `takeoff`, `apex`, `land`, `arrive`. Ticks from the start to the contact at 24 fps: punch 10, kick 10, thrust 14, slash 18, heavy slash 24, slam 31, fall 13, jump lands at 27. `throw` lets go at 16.

## A figure from a picture

`bm rig ana.png --joints ana.json -o ana_scene.json` turns one whole figure on a transparent background into a rig that takes the actions above. (Builds without `rig` in `bm --help` cannot: use a `sprite`.) Look at the picture and write where the joints are, in its pixels; `_l` is the near side:

```json
{"id": "ana", "height": 300, "joints": {
  "hip": [320, 690], "neck": [320, 300], "crown": [326, 52],
  "shoulder_l": [222, 352], "elbow_l": [120, 496], "wrist_l": [64, 656], "shoulder_r": [418, 352], "elbow_r": [520, 496], "wrist_r": [576, 656],
  "thigh_l": [270, 715], "knee_l": [259, 915], "ankle_l": [250, 1130], "toe_l": [320, 1175],
  "thigh_r": [372, 715], "knee_r": [385, 905], "ankle_r": [392, 1112], "toe_r": [462, 1152]}}
```

The picture needs arms and legs held away from the body with clear pixels between, and the whole trunk in sight: nothing is painted behind an arm that lies on it. When you order the picture from an image model, ask for exactly that, in a relaxed A pose on a plain ground, and cut the ground away.

## Rigs of your own

Only for things that no starter covers: a robot, a mascot, a machine. A bone starts at its parent's tip and its `angle` counts from the parent; slots hang on bones, back to front; the skin `default` holds a part for each name.

```json
{"id": "lamp", "bones": [{"id": "arm", "angle": -60, "length": 200}, {"id": "head", "parent": "arm", "angle": 100, "length": 90}],
 "slots": [{"id": "arm", "bone": "arm", "attachment": "a"}, {"id": "head", "bone": "head", "attachment": "a"}],
 "skins": [{"id": "default", "parts": [
   {"slot": "arm", "name": "a", "shape": {"type": "capsule", "width": 18, "color": "#264653"}},
   {"slot": "head", "name": "a", "shape": {"type": "shape", "parts": [{"d": "M0 -20 L90 -60 V60 L0 20 Z", "fill": {"type": "solid", "color": "#e9c46a"}}]}}]}]}
```

`capsule` lines, `shape` SVG paths, `sprite` images, `text`. Hair, scarves and ropes: `"springs": [{"id": "s", "bones": ["s1", "s2", "s3"], "stiffness": 0.2}]`, and `wind` on the scene. With `roles` the rig takes every action above; see `bm schema --part Roles`.
