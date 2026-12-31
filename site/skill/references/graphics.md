# Type, charts, shapes, liquids, solids, camera

Contents: [Helpers](#two-small-rigs) · [Moving text](#moving-text) · [A promo](#a-promo) · [Charts](#charts) · [Lines and morphs](#lines-and-morphs) · [Copies and masks](#copies-and-masks) · [Liquids](#liquids) · [Solids](#solids) · [Camera](#camera) · [Effects and filters](#effects-and-filters)

## Two small rigs

Everything on screen is an actor with a rig. For graphics, a rig is one bone and one slot:

```json
{"id": "title", "bones": [{"id": "b"}], "slots": [{"id": "t", "bone": "b", "attachment": "t"}],
 "skins": [{"id": "default", "parts": [{"slot": "t", "name": "t", "shape": {"type": "text", "asset": "font", "text": "HELLO", "size": 200, "align": "center", "fill": {"type": "solid", "color": "#ffffff"}}}]}]}
```

Swap the `shape` for `{"type": "shape", "parts": [{"d": "M0 0 H400 V200 H0 Z", "fill": ...}]}` and it is a card. Move the actor by keys `x, y, scale, rotation, opacity`. When there are more than about ten of them, write the JSON with a short script: the rigs differ only in text and size. The font comes from `"assets": [{"id": "font", "type": "font", "path": "fonts/Anton-Regular.ttf"}]`; pick one that fits the subject, any TrueType file will do (macOS: `/System/Library/Fonts/Supplemental/*.ttf`).

## Moving text

```json
"animate": {"by": "char", "mask": true, "start": "one", "end": "two-2",
  "in": {"from": {"y": 160}, "ease": "expo", "each": 1, "duration": 14},
  "out": {"to": {"y": -160}, "ease": "expo_in"}}
```

- `by` `char word line`; `from`/`to` `x y rotation scale blur opacity`; `order` `forward backward center random`; `mask` makes letters rise from behind an edge. `start` is when the first piece sets off, `end` when the last has gone. Leave the entry (`each` x pieces + `duration`) plus a second for reading.
- `spans` colours some words: `"spans": [{"match": "FAST", "fill": {...}}]`. `tracking`, `leading`, `width` (wraps), `stroke`.
- `type_on {"start", "each"}` types with a caret.
- `count` replaces `text`: `{"from": 0, "to": 1284.5, "decimals": 1, "group": ",", "prefix": "$", "suffix": "M", "start": 0, "duration": 60, "ease": "expo"}`.
- Eases: `expo` for entries, `expo_in` for exits, `back`, `spring`, `elastic` and `bounce` for a landing with character, `inout` for moves.

Anton at size 230 is about 1100 px wide for 14 letters. Check with a still.

## A promo

Say what hurts, show the product doing its one thing, end on the name. The product itself has to be on screen, as a drawn phone or card with the real words in it, for at least a third of the time; type alone could sell anything. Make the picture carry the idea (coins that stack up for a savings app) and let it run through the cut into the logo. Write names exactly as the owner does, capitals too. Let the old words leave before the new ones arrive, and do not hold one word for longer than 1.5 s without something moving.

## Charts

Read `assets/chart.json`. A bar is a thick stroke that draws itself, so its height is exact and it grows from the base:

```json
{"slot": "jan", "name": "bar", "shape": {"type": "shape", "parts": [{"d": "M0 0 H240", "stroke": {"type": "solid", "color": "$bar"}, "stroke_width": 130, "cap": "butt"}]}}
```

on a bone with `"angle": -90`; key `"slots": {"jan": {"trim": {"to": 0}}}` with `"ease": "expo"`, then `{"trim": {"to": 1}}` 20 ticks later. A line chart is one path with `"join": "round"` and the same `trim`. (A `capsule` with square ends grows past its bone by half its width: do not use it for bars.)

Tell the story, not the table: one headline for each part of the story, one colour for the point that matters and grey or one hue for the rest, the numbers on the bars instead of a grid, and a `beat` for each turn. Work out heights with one scale from zero, and check two bars against the data. Generate the scene with a script when there are more than five values.

What went wrong in our tests: numbers that count up while the bar grows show false values for a moment (fade the true number in when the bar lands); a moving prop runs over a label (keep props off the text, look at the strips); and the last frame, the one people photograph, no longer says why the line fell and rose. Leave a small label at each event until the end.

## Lines and morphs

- `trim {from, to, offset}` on strokes, capsules and rings draws lines on; `dash` and `dash_offset` make them march.
- Morph: give the slot several named shapes, then `{"t": 10, "ease": "inout", "slots": {"icon": {"morph": {"to": "star"}}}}, {"t": 34, "slots": {"icon": {"morph": {"at": 1}}}}`. Use the same number of parts in the same order. Texts morph into texts.

## Copies and masks

- `"repeat": {"count": 24, "x": 60, "rows": {"count": 12, "y": 60, "delay": 1.5}, "center": true, "delay": 1.5, "order": "center"}` on an actor or slot: grids, rings (`rotation`, `radius`), waves out of one set of keys.
- `"matte": {"by": "title"}` shows an actor, slot or layer only where another is: a picture inside letters, wipes (`mode` `alpha luma invert`).

## Liquids

An effect of kind `liquid`: `surface` (a level that rises, with `waves` and `splashes`), `emitters` (drops), `slots` (a text or shape that melts), `smoothing`, `rim`. `bm schema --part Effect` has the fields. To fill a glass, put the liquid on a layer and matte that layer by one with the shape of the glass.

```json
{"id": "sea", "layer": "main", "start": 0, "duration": 120, "target": {"x": 960, "y": 820}, "kind": {
  "type": "liquid", "fill": {"type": "solid", "color": "#2563ff"}, "smoothing": 0.5,
  "surface": {"y": 300, "to": 0, "duration": 50, "waves": [{"height": 14, "length": 520, "speed": 5}, {"height": 8, "length": 260, "speed": -3}]}}}
```

## Solids

`{"type": "solid", "form": {"type": "box", "width": 300, "height": 600, "depth": 40}, "fill": ..., "picture": "screen", "shine": 0.3}` with `"perspective": {"strength": 0.5}` on the rig; turn the bone by `yaw` and `pitch`. Forms: `box prism cylinder sphere lathe mesh`. One `light` for the scene. Good for a phone, a card, thick letters; not for a room.

## Camera

```json
"camera": {"shots": [
  {"start": 0, "to": {"zoom": 1.08}},
  {"start": "price", "x": 1300, "y": 480, "zoom": 1.6},
  {"start": "end", "track": {"actor": "ana", "bone": "head", "y": 60, "lag": 4}, "zoom": 2, "handheld": 0.3}],
 "motion": [{"type": "impact", "start": "cut.contact", "duration": 12}]}
```

A shot is a hard cut; `to` moves within it (`duration` for how long). `x, y` is the point in the middle. `keys` and `follow` make one continuous move instead. Layers take `parallax {x, y}`. The camera moves type too: put titles over a zoom only if they should grow with it, or give their layer `"space": "screen"` (see `bm schema --part Layer`).

## Effects and filters

`{"id", "layer", "start", "duration", "target": {"actor", "bone"} or {"x","y"}, "kind": {"type": ...}}` with `explosion {style: fireball|cartoon|electric|dust, size}`, `aura {style: fire|electric|ice|shadow}`, `beam {style: energy|laser|lightning, aim}`, `smoke {style: soft|cartoon|dust}`, `emitter`, `echo {copies, every}`, `liquid`, `filter`. A filter (`blur glow shadow outline tint`) on an actor wraps the actor, on a place its whole layer:

```json
{"id": "sh", "layer": "main", "start": 0, "duration": 120, "target": {"actor": "card"}, "kind": {"type": "filter", "filter": {"type": "shadow", "radius": 24, "offset_y": 12, "opacity": 0.35}}}
```
