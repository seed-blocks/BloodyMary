# Turn a picture into a puppet

Read it when a painted, drawn or photographed figure should move: a mascot, a character from a picture model, a child's drawing.

Contents: [The picture](#the-picture) · [The joints](#the-joints) · [The rig](#the-rig) · [Let it act](#let-it-act) · [What goes wrong](#what-goes-wrong)

<!-- clip examples/painted.json: A painted man in a teal jumper walks to a stool, takes the lantern from it and holds it up. The figure is one picture. -->

First ask whether it has to be that picture. A `cast` figure turns, talks and grips better, and costs one line ([guide-character.md](guide-character.md)).

## The picture

A PNG with one whole figure, standing, its arms and legs clear of the body, on a transparent ground or one flat colour. When it has to be painted first, [sprites.md](sprites.md#the-picture-to-ask-for) has a prompt to copy.

## The joints

Lay a grid over the picture, or open it and read off the pixels. Save them as `joints.json`:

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

`_l` is the side that is nearer to us, `_r` the far one. `height` is how tall the figure is in the film, in pixels. An animal and the parts of the file that are optional: [rigs.md](rigs.md#a-rig-from-a-picture).

## The rig

```sh
bm rig figure.png --joints joints.json -o walker.json      # a scene that holds the rig
bm render walker.json -o rest.png --frame 0                # compare it with the picture
```

## Let it act

Use the rig in a scene of your own. Bones and roles have the usual names, so every action works at once:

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

`bm check` says what is missing, and `bm critique --full --strips look` where the picture tears.

## What goes wrong

| You see | Do |
|---|---|
| the trunk tears when an arm lifts | the arm touched the body in the picture: ask for the arm as a layer of its own ([sprites.md](sprites.md#layers)) |
| a coloured rim | the ground was not flat: `bm key in.png -o out.png` before the rig |
| the elbow bends beside the elbow | the joint is off the middle of the limb: read it again on the grid |
| the hand does not close | one more picture of that hand, under `pictures` ([rigs.md](rigs.md#a-rig-from-a-picture)) |
| `invalid_figure` | the message names the joint |
