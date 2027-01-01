# Make a chart video

Read this when numbers should tell a story: growing bars, a line that draws itself, or a counter.

Contents: [Bars](#bars) · [A counter with a progress bar](#a-counter-with-a-progress-bar) · [Which method to use](#which-method-to-use) · [Change it](#change-it) · [Troubleshooting](#troubleshooting)

First write down the point that the numbers make, and use it as the headline: *We bake three times as many loaves as on Monday.*

## Bars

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

`start` is the tick of the first bar, and `each` the delay between bars. `x`, `y`, `width` and `height` place the card. Without them it stands on the right and leaves room for a speaker on the left. For every field, see [fields.md](fields.md#chart).

## A counter with a progress bar

The counter is a text with `count` instead of `text`. The bar is a thick line that draws itself with `trim`. Both use the same start, length and ease, so they finish together. Here the bar fills to 0.8, because the goal is 60,250.

<!-- clip: Under the headline RAISED SO FAR a number runs up to €48,200 while a red bar below it fills to four fifths. -->
```json
{
  "canvas": {"width": 1080, "height": 1080, "fps": 30, "background": {"type": "solid", "color": "#10241f"}},
  "duration": 150,
  "assets": [{"id": "font", "type": "font", "path": "lib:poster"}],
  "layers": [{"id": "main"}],
  "rigs": [{
    "id": "board",
    "bones": [{"id": "head", "x": 540, "y": 330}, {"id": "sum", "x": 540, "y": 600}, {"id": "bar", "x": 140, "y": 740}],
    "slots": [
      {"id": "head", "bone": "head", "shape": {"type": "text", "asset": "font", "text": "RAISED SO FAR", "size": 110, "align": "center", "fill": {"type": "solid", "color": "#f3ead9"}}},
      {"id": "sum", "bone": "sum", "shape": {"type": "text", "asset": "font", "size": 210, "align": "center", "fill": {"type": "solid", "color": "#ffd166"},
        "count": {"from": 0, "to": 48200, "group": ",", "prefix": "€", "start": 15, "duration": 80, "ease": "out"}}},
      {"id": "track", "bone": "bar", "shape": {"type": "shape", "parts": [{"d": "M0 0 H800", "stroke": {"type": "solid", "color": "#2c4a42"}, "stroke_width": 60}]}},
      {"id": "fill", "bone": "bar", "shape": {"type": "shape", "parts": [{"d": "M0 0 H800", "stroke": {"type": "solid", "color": "#e2583e"}, "stroke_width": 60}]}}]
  }],
  "actors": [{"id": "board", "rig": "board", "layer": "main", "keys": [
    {"t": 0, "x": 0, "y": 0, "slots": {"fill": {"trim": {"to": 0}}}},
    {"t": 15, "ease": "out", "slots": {"fill": {"trim": {"to": 0}}}},
    {"t": 95, "slots": {"fill": {"trim": {"to": 0.8}}}}]}],
  "camera": {"shots": [{"start": 0, "to": {"zoom": 1.04}}]},
  "audio": {"auto": true, "music": {"mood": "calm", "volume": 0.6}, "sounds": [{"start": 95, "type": "chime"}]}
}
```

## Which method to use

| You need | Use |
|---|---|
| 3 to 8 bars, quickly | `chart` on the scene, as shown first |
| a number on every bar, one bar in another colour, gridlines or a line chart | strokes with `trim`, as in the recipe [chart_bars](recipes.md#chart_bars) |
| one large running number, or progress towards a goal | [a counter with a progress bar](#a-counter-with-a-progress-bar) |
| someone who explains the chart | an actor with `lines`; the framing leaves room for the chart |

## Change it

- **Units:** `"prefix": "$"`. With a `base`, a counter shows the total and each bar shows its gain.
- **A turning point:** define a `beat` and tie everything about the turn to it.
- **Your own design:** set colours and type by hand, starting from [chart_bars](recipes.md#chart_bars).

## Troubleshooting

| Problem | Fix |
|---|---|
| a counter shows wrong values while its bar grows | fade the final number in once the bar has stopped |
| the camera cuts off the labels | keep `zoom` at 1.05 or less |
| `still`: nothing moves | acceptable for a chart that has to be read; otherwise push the camera in to 1.04 |
| bars do not match their numbers | use one scale for all bars, starting at zero, and check two bars by hand |
