# Animate a figure from a picture

Read this when a painted, drawn or photographed figure should move: a mascot, a generated character, a child's drawing.

Contents: [The picture](#the-picture) · [The joints](#the-joints) · [The rig](#the-rig) · [The scene](#the-scene) · [Troubleshooting](#troubleshooting)

<!-- clip examples/painted.json: A painted man in a teal jumper walks to a stool, takes the lantern from it and holds it up. The figure is a single picture. -->

First check that you really need this picture. A figure from `cast` turns, talks and grips better, and takes a single line ([guide-character.md](guide-character.md)).

## The picture

Use a PNG of one whole, standing figure on a transparent or single-colour background. Arms and legs must not touch the body. If the picture does not exist yet, [sprites.md](sprites.md#the-picture-to-ask-for) has a prompt that you can copy.

## The joints

Measure the pixel position of each joint in the picture; a grid laid over it helps. Save them as `joints.json`:

<!-- shown: the joints file of `bm rig`, not a scene -->
```json
{
  "id": "walker",
  "height": 300,
  "joints": {
    "hip": [320, 690], "neck": [320, 300], "crown": [326, 52],
    "shoulder_l": [222, 352], "elbow_l": [120, 496], "wrist_l": [64, 656],
    "shoulder_r": [408, 346], "elbow_r": [509, 488], "wrist_r": [570, 642],
    "thigh_l": [270, 715], "knee_l": [259, 915], "ankle_l": [250, 1130], "toe_l": [320, 1175],
    "thigh_r": [372, 715], "knee_r": [385, 905], "ankle_r": [392, 1112], "toe_r": [462, 1152]
  }
}
```

`_l` is the side closer to the viewer, `_r` the far side. `height` is the height of the figure in the video, in pixels. For animals and the optional fields, see [rigs.md](rigs.md#a-rig-from-a-picture).

## The rig

```sh
bm rig figure.png --joints joints.json -o walker.json      # writes a scene that contains the rig
bm render walker.json -o rest.png --frame 0                # compare this with the picture
```

## The scene

Use the rig in your own scene. Its bones and roles have the standard names, so all actions work:

<!-- shown: it uses the file walker.json from the step before -->
```json
{
  "use": [{"from": "./walker.json", "rigs": ["walker"]}],
  "canvas": {"width": 1280, "height": 720, "background": {"type": "solid", "color": "#f3e3c6"}},
  "duration": 110,
  "layers": [{"id": "main"}],
  "actors": [
    {"id": "w", "rig": "walker", "layer": "main", "keys": [{"t": 0, "x": 250, "y": 640}],
     "actions": [{"type": "move", "to": 620}, {"type": "wave"}]}]
}
```

Then run `bm check` and `bm critique --full --strips look`, and look for places where the picture tears.

## Troubleshooting

| Problem | Fix |
|---|---|
| the body tears when an arm lifts | the arm touched the body in the picture: get the arm as a separate layer ([sprites.md](sprites.md#layers)) |
| the figure has a coloured edge | the background was not a single colour: run `bm key in.png -o out.png` before `bm rig` |
| the arm bends in the wrong place | the joint is not in the middle of the limb: measure it again |
| the hand does not close | add another picture of the hand under `pictures` ([rigs.md](rigs.md#a-rig-from-a-picture)) |
| `invalid_figure` | the message names the joint to correct |
