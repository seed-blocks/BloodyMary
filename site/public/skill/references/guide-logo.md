# Animate a logo or title

Read this when a logo, a name or a title should appear: a logo sting, an opening, or the end of a promo.

Contents: [The scene](#the-scene) · [How it works](#how-it-works) · [Change it](#change-it) · [Troubleshooting](#troubleshooting)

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

## How it works

- **A graphic is a small rig** with one bone, one slot and one `shape`. Paste the path data (`d`) from the SVG file of the logo and keep its colours. The bone is the origin of the path, so centre the path on 0, 0.
- **A line draws itself** when `trim` goes from `{"to": 0}` to `{"to": 1}`. A filled logo has no line to draw: let it grow with `scale`, or `morph` it from a simple shape. See [graphics.md](graphics.md#morphing-shapes) and the recipe [logo](recipes.md#logo).
- **The name rises letter by letter** from behind an edge: `animate` with `"by": "char"` and `mask`. It starts at the beat `name`, and so do its sounds.
- **The finished logo stays on screen** for 1.5 to 2 seconds. A slow camera push to 1.05 keeps the picture alive.

## Change it

- **Your font:** `{"id": "font", "type": "font", "path": "brand.ttf"}`. It has to be TrueType.
- **An overlay for another video:** remove `background` and render `logo.webm`, which is transparent.
- **A full promo:** see the recipes [promo](recipes.md#promo) and [product](recipes.md#product).
- **A 3D look:** use a `solid` with the form `prism` ([graphics.md](graphics.md#solids)).

## Troubleshooting

| Problem | Fix |
|---|---|
| the logo is off-centre | the path is not centred on 0, 0: move it with `x` and `y` of the shape |
| `unsupported_font` | the font is an `.otf` with CFF outlines: ask for the `.ttf` |
| the name is spelled wrong | copy it exactly from the user, including capitals |
| the letters move unevenly | `each` 1 to 1.5, `duration` 14 to 16, `ease` `expo` |
