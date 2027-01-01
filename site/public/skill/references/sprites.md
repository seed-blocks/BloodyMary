# Characters from pictures

Read this when a figure comes from pictures: what to ask an image model for, and how to cut, layer and rig the result.

Contents: [Which method to use](#which-method-to-use) · [The picture to ask for](#the-picture-to-ask-for) · [Layers](#layers) · [Build the rig](#build-the-rig) · [Cutting by hand](#cutting-by-hand) · [Measurements](#measurements) · [Drawing order](#drawing-order) · [Faces, mouths, hands](#faces-mouths-hands) · [Turnarounds](#turnarounds) · [Troubleshooting](#troubleshooting) · [Sources](#sources)

## Which method to use

1. **`cast` first.** A person or animal in one line, with face, hands, voice and every action. Take a picture only when the look itself is the point.
2. **One whole picture with `bm rig`** when the arms and legs stand clear of the body and move less than about 40 degrees at shoulder and hip: a mascot that waves, a figure that breathes and nods. Elbows and knees are good to 130 degrees.
3. **Whole picture plus layers** (`"whole"` and `"layers"`) for everything that walks, reaches or turns its arms over the chest. This is the way for a main character. In profile there is no other: the near arm hides the trunk, and behind it the picture has nothing.
4. **Parts cut hard** (`sprite` on a bone, round ends) only for robots, armour and dolls, whose parts are stiff.

A mesh keeps lines and folds whole through a bend. A hard cut shows its edge as soon as there is a line, a fold or a shade across the joint.

## The picture to ask for

One figure, whole, 1024x1536, drawn two to three times as tall as it is shown. Nothing may touch: background between each arm and the body, and between the legs.

Copy, and change the first two lines:

```text
One full-body character for cut-out animation, seen in three-quarter view, turned to the right, whole figure inside the frame with a wide margin.
Subject: <who, hair, clothes, shoes, colours>. Style: <for example flat vector illustration, two tones per colour, no outlines, no texture>.
Pose: neutral A-pose, standing straight. Both arms straight and held 40 degrees away from the body, elbows not bent, hands open and relaxed. Legs straight and apart, with a clear gap between them from the crotch to the feet. Clear background is visible between each arm and the body, and between the legs. No limb crosses another or the trunk. Hair does not touch the shoulders.
Light: flat and even, no cast shadow, no contact shadow, no glow.
An isolated figure on a fully transparent background. No text, no props, no second figure.
```

- **For a walk**, draw the figure from the side. A three-quarter A-pose has shoes that point apart, and no rig turns them. Replace the pose by:

```text
View: faces RIGHT. Hips, legs and shoes in side view, trunk about 60 degrees from the front, head in three-quarter view to the right.
Pose: neutral stance, upright, NOT walking. Both legs straight, like a pair of compasses: the near leg 14 degrees back, the far leg 14 degrees forward, clear background between them from the crotch down. Both toes point RIGHT, soles flat on the same ground line. Both arms bent 30 degrees at the elbow and clear of the body, one back, one forward. Hands relaxed, thumb to the front. The ponytail flows back and touches neither shoulder nor arm.
```

- **An animal**: "exact side view, facing right, all four legs straight down and apart, clear background between every pair of legs, the far legs a little darker, the tail held away from the hind legs".
- **No transparent output?** Ask for "one perfectly flat solid pure magenta #ff00ff, the same in every pixel, no floor, no gradient; no magenta anywhere in the figure". Green for figures without green, blue for orange and brown ones. Never white: eyes, teeth and shirts are white too. `bm rig` takes that colour away by itself, and `bm key in.png -o out.png` does it for a prop or a hand. Do not use a "replace this colour" tool: it leaves a coloured rim (see [Measurements](#measurements)).
- Never write "checkerboard" or "white background" when you want transparency; the model may paint it.
- Another picture of the same figure is always an **edit of the first picture**, never a new prompt.

## Layers

Ask for each part as an edit of the whole picture, one edit a part, with the whole picture attached:

```text
Keep only the arm on the left of the picture: its sleeve, cuff, forearm and hand. Erase everything else. Continue the sleeve up to the shoulder and end it there in a full closed round shape as wide as the sleeve, with the same cloth and shading right to its edge, no opening, no hole, no line.
Everything that stays is exactly where it is in the source: same position, same size, same canvas of 1024x1536, same colours, same soft shading, no outlines. Isolated on a fully transparent background, no shadow.
```

| Layer | First sentence of its prompt |
|---|---|
| legs | "Keep only the near leg: trouser leg, cuff, ankle and shoe. Erase everything else. Continue the trouser leg up to the hip and end it there in a full closed round shape as wide as the thigh, …" |
| trunk | "Keep only the trunk: jacket without sleeves, shirt, belt, and below the belt the trousers only as a narrow rounded hip, 110 pixels deep, that gets narrower downward and ends round. Erase the head, the neck, all hair, both arms, both legs. Paint what they hid, as closed shapes with no armholes and no openings, and a round stump of skin at the neck." |
| head | "Keep only the head with its fringe, ears and face, and the neck. Erase the ponytail, the scarf and everything below. Paint the back of the head whole. Continue the neck downward by 60 pixels and end it there round." |
| hair, tail, cape | "Keep only the ponytail. Erase everything else. Paint it whole, also where the head hid it, up to where it is tied; it ends there round." |

- **What nothing hides** (a scarf over the chest) you cut out of the whole picture itself. Asked for alone, it came back in another shape.
- A sheet with all parts beside each other is a poor source: size, angle and place are lost.
- **The model says yes and moves the part.** In 16 edits, most were within 1 to 3%, but one leg came back 10% larger and 199 pixels off, and one head 18%. Your eye does not see it on a single layer. `"whole"` puts every layer back by the part that can be seen in both.
- Look at each layer on grey before rigging: closed round end, nothing missing, nothing of the neighbour left.

## Build the rig

<!-- shown: the joints file of `bm rig` -->
```json
{
  "id": "mary", "height": 640, "points": 5000, "whole": "whole.png",
  "joints": {"hip": [495, 730], "neck": [500, 400], "crown": [530, 110], "…": [0, 0], "tie": [455, 110], "t1": [330, 95], "t2": [265, 220]},
  "layers": {"arm_l": "arm_l.png", "arm_r": "arm_r.png", "leg_l": "leg_l.png", "leg_r": "leg_r.png", "head": "head.png", "tail": "tail.png"},
  "more": [{"id": "tail_1", "parent": "head", "from": "tie", "to": "t1"}, {"id": "tail_2", "parent": "tail_1", "from": "t1", "to": "t2"}],
  "groups": [{"slot": "head", "bones": ["neck", "head"]}, {"slot": "tail", "bones": ["tail_1", "tail_2"], "behind": true}],
  "springs": [{"id": "tail", "bones": ["tail_2"], "stiffness": 0.3, "gravity": 0.12}],
  "order": ["tail", "arm_r", "body", "leg_r", "leg_l", "arm_l", "head"]
}
```

`bm rig trunk.png --joints joints.json -o mary.json`. The picture in the command shows the figure **without** the layers.

- `joints` are pixels of `whole`. Lay a grid over the picture (a line every 50 pixels, numbers every 100) and read them off; a guess without a grid was up to a quarter of the limb's width off.
- `arm_l`, `arm_r`, `leg_l`, `leg_r` are there for a person. `groups` makes more slots, `more` adds bones to a person, `springs` let hair and cloth follow.
- `order` names every slot once, back to front, with `body` for the picture in the command.
- The rig works with every action at once: `"actions": [{"type": "move", "to": 1200}]`.
- **Then look**: `bm render mary.json -o rest.png --frame 0` beside the source, and every frame of a walk with `--sheet 8x9`. `examples/mary/mary.json` is a finished one.

**A second look on the same mesh** (a pencil sketch, a night coat): edit every fitted layer, put the edits back on their outline, and give the rig a skin with one part a slot, `{"slot": "arm_l", "name": "arm_l", "shape": {"type": "piece", "of": "arm_l", "asset": "sketch_arm_l"}}`. An actor wears it with `"skins": ["sketch"]`. A layer that you cut by its alpha alone still has the whole figure under its clear pixels, and the model draws all of it: clear their colour first.

## Cutting by hand

```text
        upper arm                     the forearm keeps a full disc
   ______________________             about the joint; it lies on top
  |                  .-"-.________
  |                 (  +  )       |   + pivot: middle of the disc,
  |__________________`-.-'________|     middle of the limb
                       forearm
```

- Cut **at the joint, across the limb**, and leave a full round end about the pivot on one of the two parts, the upper one. Both is fine; neither gives a gap at the first degree.
- The radius is half the width of the limb **at that place**. The overlap past the joint is then half a width.
- With an outline, draw it around neither end where the parts lie over each other, or the line crosses the joint.
- Shoulder: the arm ends round, the trunk is whole behind it. Hip: the thigh ends round and lies **over** a trunk that gets narrower below the belt; a wide hip shows as a corner when the legs pass each other. Neck: the neck goes 60 pixels down behind collar or scarf.
- Put the shoulder joint at the real shoulder, under the corner where the sleeve starts to hang, not near the neck. It is the **middle of the sleeve's round end**, and that end is as wide as the sleeve: then the shoulder keeps its corner at every angle. `bm rig` names a joint that lies elsewhere.
- Shoulders are wider than a slope from neck to elbow: about as wide as the hips or a little more, with the line from collar to shoulder at 20 to 40 degrees. The far shoulder of a three-quarter view sits no higher than the near one.
- At rest the arms hang 10 to 20 degrees out from the trunk and the elbows bend about 10. Straight down they stick to the ribs. In a turnaround write this in `rest`, for each view.
- The trunk has no sleeve stripes below the shoulder, or they show twice when the arm swings.

## Measurements

Elbow, knee and hip of a flat, a painted and an outlined figure, every 10 degrees from 0 to 130 both ways, as shares of the limb's width. Gap and bump are counted against a limb with a **round** joint, so the table says how far a cut is from that shape, and a round end of half the width comes out best by its nature. That it also looks right was judged by eye, in strips of every step. Shoulder and neck gave no numbers that can be trusted, because the trunk lies beside them: look at them.

| Cut at elbow, knee, hip | Largest gap | Largest bump |
|---|---|---|
| straight, no overlap | 45 to 47% | 0 |
| straight, overlap 25% | 20 to 21% | 7 to 8%, hip 22% |
| straight, overlap 50% | 2 to 4% | 22 to 26%, hip 34% |
| round, radius 40% of the width | 8 to 10% | 0 |
| **round, radius 50%** | **2 to 4%** | **1 to 2%** |
| round, radius 55% | 2 to 4% | 6 to 7% |
| round, radius 65% | 2 to 4% | 16 to 17% |

- **Pivot**: at 15% of the width beside the middle, a ball already sticks out at the joint. In a mesh, 22% off gave a spur outside and a thin bend inside. `bm rig` moves an elbow, knee, wrist or ankle that is more than 20% off and says so.
- **Rim after taking a background away** (share of edge pixels with over a quarter of the background's colour in them): colour replace at 10% tolerance 46 to 50%, at 20% 31 to 34%, at 35% 4 to 16%; `bm key` 0.1 to 3%, the 3% on fur.
- **Gap between limbs**: 10 pixels at 1024x1536.
- **Points**: 2000 for one mesh, 5000 for nine layers.
- **Clear border** in an atlas: 2 pixels between the parts. `bm` blends with premultiplied colours, so clear pixels do not darken an edge; other engines need the edge colour bled outward.

## Drawing order

From the side: hair, far arm, trunk, far leg, near leg, near arm, head, scarf. In a three-quarter A-pose: hair, near arm, trunk, both legs, the other arm, head, scarf. The near arm goes **under** the head and the scarf, or its round end looks out at the neck. A part that has to be before and behind another is two parts.

## Faces, mouths, hands

- `"pictures": {"head": {"a": "head_a.png"}}` gives a bone more pictures: edits of the head layer, "Change only the mouth: wide open as when she says AH. Change nothing else at all."
- A slot called `mouth` with the attachments `rest a e o m f` follows the voice. Those six are enough.
- Keep the head the same and change the mouth **or** the eyes in one edit. Faces: rest, blink, happy, worried, angry, surprised.
- Hands: `relaxed fist point grip open` first. All from the same side, with the cuff, cut at the wrist.
- Not tried in motion: mouths and eyes from pictures of this kind. Look at every change of picture at full size.

## Turnarounds

A turnaround needs front, three-quarter, side, three-quarter back and back, in one sheet or as edits of one picture, all of the same height on one ground line. The left side is the right one mirrored, so give the figure nothing that is on one side only.

- Cut **the same parts with the same names** in every view, and write the same joints for each.
- Put `turnaround` on the rig, and `turn` in degrees on the actor's keys. `examples/turn.json` has five drawings on one skeleton. Use the same names for the parts of the `default` skin as for the views. A slot with no view parts keeps its usual drawing. A slot with some, but not all, holds its nearest drawing for a missing view; `bm check` reports it.
- For a **smooth turn**, use one mesh layout per slot: in every view use the same vertex numbers for the same landmarks (eyes, mouth, cuff, toes), and the same triangles in the same order. Give each view its own vertices, weights, picture and UVs. The corners travel continuously. The picture switches at the halfway shape so the eyes, hands and prints never double. Only for plain areas, put e.g. `"blend":["cloth","hair_mass"]` under `turnaround` to mix their colours as well. Other layouts slide and swap at the middle; `bm check` names those slots. This use of keyed views follows Rivers, Igarashi and Durand, [2.5D Cartoon Models](https://people.csail.mit.edu/alecr/cartoon/), 2010.
- Keying the attachment or selecting it by expression takes precedence. `views` **on a slot** still follows bone yaw, not the direction of the whole body.

<!-- try {"canvas":{"width":360,"height":360},"duration":32,"layers":[{"id":"main"}],"rigs":[{"id":"mary","bones":[{"id":"hip"},{"id":"nose"},{"id":"hair_back"},{"id":"upper_arm_l"}],"slots":[{"id":"arm_r","bone":"hip"},{"id":"leg_r","bone":"hip"},{"id":"leg_l","bone":"hip"},{"id":"trunk","bone":"hip"},{"id":"head","bone":"hip"},{"id":"arm_l","bone":"upper_arm_l"}],"skins":[{"id":"default"}],@}],"actors":[{"id":"mary","rig":"mary","layer":"main","keys":[{"t":0,"turn":90},{"t":30,"turn":20}]}]} -->
```json
{
  "turnaround": {
    "views": [{"id":"front","at":0},{"id":"quarter","at":40},{"id":"side","at":90},{"id":"reverse","at":140},{"id":"back","at":180}],
    "mirror": true,
    "depth": {"nose":31,"hair_back":-26},
    "rest": {"side":{"upper_arm_l":{"y":4}}},
    "order": {"quarter":["arm_r","leg_r","leg_l","trunk","head","arm_l"]}
  }
}
```

Angles run from -180 to 180 for the drawings. With `mirror`, negative angles reflect the right view and exchange bones and slots ending in `_l` and `_r`. Name an explicit left view at the opposite angle for a part that is different. `rest` adds bone offsets, interpolated between views. `order` names slots from back to front; it changes halfway to the next drawing. Unlisted slots come last in their usual array order.

On a `turnaround` rig with `roles`, set `ik.bend` in the right profile (usually `-1` for knees and `1` for elbows). The bend turns with the hips, into depth at front and back. Without `turnaround`, `bend` keeps its usual meaning.

For an independent look give `turnaround` a `head`: `{"bone":"head","slots":["head","hair"],"eyes":["pupil_l","pupil_r"],"range":65}`. List the slots that really exist. If the eyes are painted into the face, omit `eyes`: only separate eye drawings can look first. With the body at 40, try `{"t":12,"gaze":{"camera":true}}`, then `{"t":44,"gaze":{"turn":180}}`. The second number is the direction to look, not an angle to add. Eyes lead, then the head turns up to its range. The chest takes the remaining angle and the feet follow. `{"gaze":{}}` releases the look.

For a close shot, cut holes inside the eyelids and put a second mesh behind the face, with whites extending past those holes. Name its slot in `eyes` and set `"eye_travel":5` on `head`. This keeps the eye mesh registered with the head view but lets the pupils move up to five rig pixels before the nose turns. Reduce the travel if an iris leaves its eye.

### A turnaround from five drawings

1. **Ask for one sheet.** “The same woman in five full-length standing drawings in one row: front, three-quarter facing right, right profile, three-quarter back, back. Identical height and proportions, one ground line. Arms away from the jacket, feet apart, no props, transparent background. Soft shapes, one tomato-red jacket, no outlines.” For other expressions, edit this sheet rather than drawing a different person.
2. **Cut.** In each view separate `trunk`, `head`, `arm_l`, `arm_r`, `leg_l`, `leg_r`. The `_l` arm stays the same arm, even when it passes behind the trunk. Fill in what was hidden, complete shoulder and thigh caps, and continue the neck into the collar. Keep a transparent border around every crop.
3. **Mark joints once.** Use the front drawing for the skeleton. Mark shoulder, elbow, wrist, hip, knee and ankle in each crop. Make identical grids through those landmarks in every drawing, with UVs measured as fractions of the cropped picture. Put mesh vertices in the front skeleton's rest space. Weight each joint across a band, not on a single line.
4. **Name views.** Use the `turnaround` above. Put each mesh in the same skin under its slot and the view id as `name`. Keep prints, scarf, face and hands out of `blend`. Look at both sides of every change with `bm render examples/turn.json -o out/%04d.png` and `bm critique examples/turn.json --full`.
5. **Move.** A `move` on a turnaround rig looks along the trip at 90 degrees either way; add `"three_quarter":true` on the move to use 60 when a quarter drawing exists. A reversal takes about ten ticks through the front. A keyed `turn` wins. Allow at least twelve ticks and leave the feet free for a large turn in place: each foot lifts while the other bears weight.

This is not a reconstruction of the hidden side of a face. A print can visibly change at the middle, an asymmetric haircut can change sides across the mirror line, and a foot cannot reach beyond the length of the leg. Supply real left views for asymmetry and a closer drawing for a large gap.

## Troubleshooting

| What you see | Cause | Repair |
|---|---|---|
| a gap at the outside of a bend | straight cut, or a round end that is too small | radius = half the limb's width |
| a ball at the joint | round end too large, or pivot off the middle | trim it, or move the joint to the middle |
| a spur at the elbow | joint at the side of the limb | read it again with a grid |
| shreds at the armpit or crotch | one picture, moved more than 40 degrees | layers |
| a hole in the trunk | the arm lay on it in the picture | layers |
| a limb that is too large or beside its place | the edit moved it | `"whole"` |
| a corner at the hip | trunk too wide below the belt, or drawn over the thighs | narrow it, thighs in front |
| specks that fly along | crumbs in the picture, or a part without a bone | clear them, or add a bone with `more` |
| a coloured rim | background replaced, not keyed | `bm key` from the first picture |
| shoes point apart in a walk | three-quarter or front view | the picture for a walk |
| a flat face on a turned body | one view only | another head as an edit |
| soft or grainy | picture smaller than it is shown | twice to three times the height |

Before you hand over: first frame beside the source · every frame of a walk · an arm over the head · `bm critique --full`.

## Sources

Read for this page: Esoteric Software, [How to cut your assets](https://esotericsoftware.com/blog/How-to-cut-your-assets-for-animation) (hidden parts, round ends, straight limbs, outlines) and [Texture packer](http://esotericsoftware.com/spine-texture-packer) (padding 2, bleed, premultiplied alpha) · Toon Boom, [Classical articulations](https://docs.toonboom.com/help/harmony-24/premium/rigging/create-classical-articulation.html) (half-circle joint, pivot in its middle, its limits) · Live2D, [Material separation](https://docs.live2d.com/en/cubism-editor-manual/divide-the-material) (paint what a moving part uncovers) · Moho forum, [Joints of image layers](https://lostmarble.net/forum/viewtopic.php?t=31122) (circles with one centre, smooth joints for bitmaps) · Adobe, [Mouth shapes](https://www.adobe.com/learn/adobe-character-animator/web/lip-sync-mouth-shapes) and [Turner views](https://helpx.adobe.com/adobe-character-animator/desktop/behaviors/learn-more-about-behaviors/body-directly-controlled.html) · Rive, [Bones](https://rive.app/docs/editor/manipulating-shapes/bones) (weights that add to 100%) · OpenAI, [Image prompting guide](https://developers.openai.com/cookbook/examples/multimodal/image-gen-models-prompting-guide) (change only X, keep the rest) · Google, [Image generation](https://ai.google.dev/gemini-api/docs/image-generation) (views from earlier pictures) · [Keying order and unmixing](https://dev.to/shu_jing_915fa287b22539ad/put-despill-before-chromakey-and-the-green-screen-stops-keying-10ln). DragonBones has no guide of its own on cutting that we found. The numbers are our own.
