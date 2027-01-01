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

<!-- clip: Two fighters before a gate at sunset, in ink: a slash, a kick, a broken sword and the last punch. -->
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

<!-- stills {"of": ["meadow", "street", "room", "forest", "stage", "sky", "studio", "temple"], "frame": 0, "alt": "The eight places by day."} {"canvas": {"width": 1280, "height": 720}, "duration": 2, "place": {"name": "@", "time": "day"}, "look": "soft3d", "actors": [{"id": "a", "cast": {"as": "girl", "seed": 4}, "view": "side", "size": 330, "keys": [{"t": 0, "x": 640}]}], "shots": [{"type": "wide"}]} -->

The looks, on one and the same figure:

<!-- stills {"of": ["flat", "soft3d", "ink", "night", "paper", "print"], "frame": 0, "alt": "The six looks: one scene, one word changed."} {"canvas": {"width": 720, "height": 720}, "duration": 2, "place": {"name": "street", "time": "day"}, "look": "@", "actors": [{"id": "a", "cast": {"as": "woman", "seed": 4}, "view": "side", "size": 520, "keys": [{"t": 0, "x": 360}]}], "shots": [{"type": "wide"}]} -->

- **`look`** on the scene, a layer or an actor: `flat`, `soft3d` (rounded, with rim light and a shadow on the ground), `ink` (outlines, one hard shade), `night`, `paper` (cut sheets), `print` (dots) or `none`. As an object it takes `style` and amounts that multiply what the style has, 0 to 4: `volume`, `rim`, `shadow`, `line`, `grain`, `haze`, `vignette`; and the colours `air`, `ground` and `grade`. The scene's `light` says where the light is; a `yaw` past 90 puts it behind the figures. Figures are rigs with `roles`; liquids take the light too, without a shadow; texts and layers of the `screen` stay as they are.
- **`cast`** on an actor, in place of `rig`: a kind, or `{"as", "seed", "age", "hair", "wear", "build", "extra", "palette"}`. What you leave out is drawn by lot from the `seed`, or from the actor's id. Keep the seed to have the same person again.
  - People, and a machine: `robot`, `woman`, `man`, `girl`, `boy`, `teen`, `teacher`, `scientist`, `grandma`, `grandpa`, `fighter`, `swordsman`, `hero`, `boss`.
  - `age`: `child`, `teen`, `adult` or `old`. It sets the proportions, the face, how bent someone stands and how fast they go, for any kind: `{"as": "man", "age": "old", "build": "round"}`. Without it, the kind says it.
  - `hair`: `plait`, `ponytail`, `bob`, `long`, `bun`, `curly`, `spiky`, `short`, `swept`, `buzz`, `bald`, `pigtails`, `wisps`, `topknot`. `wear`: `jacket`, `cardigan`, `tee`, `hoodie`, `suit`, `dress`, `gi`, `coat`, `lab`, `vest`, `overcoat`, `apron`, `pyjamas`. `build`: `slim`, `broad`, `round`, `tall`, `small`, `old`. `extra`: `glasses`, `beard`, `moustache`, `headband`, `earrings`, `scarf`, `cap`, `beanie`, `nightcap`, `big_beard`, `backpack`, `peg_leg`. Key the `length` of the bones `beard_1` to `beard_3` down to trim a `big_beard`.
  - Animals: `dog`, `cat`, `horse` (a breed by lot), `fox`, `wolf`, `bird`, `spider`; `puppy`, `beagle`, `golden`, `husky`, `corgi`, `terrier`, `dalmatian`, `shepherd`, `spaniel`; `ginger`, `tabby`, `tuxedo`, `siamese`, `blackcat`; `bay`, `chestnut`, `blackhorse`, `grey`, `palomino`, `pinto`. Dogs, cats, foxes and wolves turn to the viewer with `"gaze": {"camera": true}`.
- **`view`** `front` or `side`. To show someone from behind or turn them round, key `turn` ([characters.md](characters.md#turn-round-and-look-back)). Someone who has a line or talks, presents, counts, waves or shrugs, and stays where they are, is built from the front and looks at the viewer; everybody else is in profile. A single one without `size`, shots or a camera of your own is close, from the waist up, and leaves room for a `chart` or `words`. From the front, `present` opens the arm to the right (`"facing": "left"` turns that round), `point` takes the arm on the side of its mark, and `count` holds the hand beside the head.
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

- **Fonts** that need no file: an asset with the path `lib:round`, `lib:serif`, `lib:sans` or `lib:poster`. What they hold: [basics.md](basics.md#files-fonts-paint).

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
