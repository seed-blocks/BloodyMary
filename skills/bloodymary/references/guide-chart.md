# Make a chart film

Read it when numbers should tell something: bars that grow, a line that draws itself, a large number that counts up.

Contents: [The scene](#the-scene) · [Which way](#which-way) · [Change it](#change-it) · [What goes wrong](#what-goes-wrong)

Write the sentence that the numbers prove, and make it the title: *We bake three times as many loaves as on Monday.*

## The scene

<!-- clip: Four bars grow one after the other on a light card, from 120 to 410. The last value is larger and coloured. -->
```json
{
  "canvas": {"width": 1920, "height": 1080, "fps": 30, "background": {"type": "solid", "color": "#10241f"}},
  "duration": 150,
  "chart": {"title": "Loaves a day", "values": [120, 180, 260, 410], "labels": ["Mon", "Tue", "Wed", "Thu"], "start": 12, "each": 10,
    "x": 360, "y": 120, "width": 1200, "height": 840},
  "camera": {"shots": [{"start": 0, "to": {"zoom": 1.04}}]},
  "audio": {"auto": true, "auto_volume": 0.4, "music": {"mood": "calm", "volume": 0.6}}
}
```

## Which way

| You need | Take |
|---|---|
| 3 to 8 bars, quickly | `chart` on the scene, as above |
| each number on its bar, one bar in another colour, gridlines, a line | strokes with `trim`: the recipe [chart_bars](recipes.md#chart_bars) |
| one large number | a text with `count`: [graphics.md](graphics.md#moving-text) |
| somebody who explains the chart | an actor with `lines` beside it; the actor is framed so that the chart has room |

`start` is the tick of the first bar and `each` the distance to the next. `x`, `y`, `width` and `height` place the card; without them it stands on the right, with room for a speaker on the left. Every field: [fields.md](fields.md#chart).

## Change it

- Units: `"prefix": "$"`. With a `base` a counter shows the sum, and each bar names its gain.
- A turn in the story: a `beat`, and everything about that turn bound to it.
- An own look: colours and type by hand, from [chart_bars](recipes.md#chart_bars).

## What goes wrong

| You see | Do |
|---|---|
| a counter shows false values on its way | let the number fade in when the bar has landed |
| the camera cuts off the labels | no push beyond `"zoom": 1.05` |
| `still` in the report | right for a card that is read; otherwise a push to 1.04 |
| two bars do not fit their numbers | one scale from zero for all; check two bars by hand |
