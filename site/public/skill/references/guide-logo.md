# Bring in a logo or a title

Read it when a mark, a name or a title should arrive: a logo sting, the end of a promo, an opening.

Contents: [The scene](#the-scene) · [How it is built](#how-it-is-built) · [Change it](#change-it) · [What goes wrong](#what-goes-wrong)

## The scene

<!-- clip: A red mountain line draws itself on cream paper, then the name Highfell rises letter by letter below it. -->
```json
{
  "canvas": {"width": 1920, "height": 1080, "fps": 30, "background": {"type": "solid", "color": "#f3ead9"}},
  "duration": 90,
  "beats": {"name": 26},
  "assets": [{"id": "font", "type": "font", "path": "lib:round"}],
  "layers": [{"id": "main"}],
  "rigs": [
    {"id": "mark", "bones": [{"id": "b"}], "slots": [{"id": "line", "bone": "b", "shape": {"type": "shape", "parts": [
      {"d": "M-150 90 L-60 -90 L20 40 L80 -40 L150 90", "stroke": {"type": "solid", "color": "#c8281c"}, "stroke_width": 34, "cap": "round", "join": "round"}]}}]},
    {"id": "name", "bones": [{"id": "b"}], "slots": [{"id": "t", "bone": "b", "shape": {"type": "text", "asset": "font", "text": "Highfell", "size": 170, "align": "center",
      "fill": {"type": "solid", "color": "#1d2b26"}, "animate": {"by": "char", "mask": true, "start": "name", "in": {"from": {"y": 170}, "ease": "expo", "each": 1.5, "duration": 16}}}}]}],
  "actors": [
    {"id": "mark", "rig": "mark", "layer": "main", "keys": [
      {"t": 0, "x": 960, "y": 440, "ease": "inout", "slots": {"line": {"trim": {"to": 0}}}},
      {"t": 24, "slots": {"line": {"trim": {"to": 1}}}}]},
    {"id": "name", "rig": "name", "layer": "main", "keys": [{"t": 0, "x": 960, "y": 760}]}],
  "camera": {"shots": [{"start": 0, "to": {"zoom": 1.05}}]},
  "audio": {"sounds": [{"start": 0, "type": "whoosh", "volume": 0.5, "length": 30}, {"start": "name+4", "type": "chime"}, {"start": "name+4", "type": "drone", "volume": 0.4}]}
}
```

## How it is built

- **A graphic is a small rig:** one bone, one slot, one `shape`. Paste the path data (`d`) of the owner's SVG file; keep its colours. The bone is the origin of the path, so centre the path on 0, 0.
- **A line draws itself** when `trim` goes from `{"to": 0}` to `{"to": 1}`. Filled marks have no line to draw: let them grow with `scale`, or `morph` from a simple form ([graphics.md](graphics.md#shapes-that-turn-into-others), recipe [logo](recipes.md#logo)).
- **The name** rises by letters behind its own edge: `animate` with `by` `char` and `mask`. It starts at the beat `name`, and so does the sound.
- **The hold:** the finished logo stands for 1.5 to 2 seconds. The push to 1.05 keeps it alive.

## Change it

- The owner's font: `{"id": "font", "type": "font", "path": "brand.ttf"}`. TrueType only.
- On another film: leave out `background` and render `logo.webm`, which is transparent.
- A whole promo around it: the recipes [promo](recipes.md#promo) and [product](recipes.md#product).
- Depth: a `solid` with `form` `prism` ([graphics.md](graphics.md#solids)).

## What goes wrong

| You see | Do |
|---|---|
| the mark sits off the middle | the path is not centred on 0, 0: move it with `x`, `y` of the shape |
| `unsupported_font` | an `.otf` with CFF outlines: ask for the `.ttf` |
| the name is written wrongly | copy it from the owner, capitals too |
| letters jolt | `each` 1 to 1.5, `duration` 14 to 16, `ease` `expo` |
