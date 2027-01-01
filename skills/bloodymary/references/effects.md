# Effects, particles, liquids and filters

Read this for fire, smoke, sparks, beams, petals, water and drops, and for the filters blur, glow, shadow, outline and tint.

Contents: [Where to start](#where-to-start) · [Effect types](#effect-types) · [Liquids](#liquids)

## Where to start

| I want | Take | Starting values |
|---|---|---|
| a blow to be felt | the shot `impact`, not an explosion | `camera.md` |
| something blows up | `explosion` `fireball`; `cartoon` for jokes, `dust` for a fall, `electric` for machines | `size` 0.5 to 1 beside a person, 24 to 40 ticks |
| power around someone | `aura` | `intensity` 0.6 to 1; `embers` for fire |
| a ray | `beam` with `aim` at the target | `charge` 12, `travel` 4 to 6, an explosion of `size` 0.4 where it lands |
| fire smoke, steam, breath | `smoke` `soft` | `amount` 1 to 3, `opacity` 0.3 to 0.5 |
| snow, petals, rain, sparks, dust in light | `emitter` | below |
| speed after an actor | `echo` | `copies` 3, `every` 2 to 3, `opacity` 0.3 |
| water, paint, slime | `liquid` | `smoothing` 0.4 to 0.6 |
| a card that lifts off its ground | filter `shadow` | `radius` 1 to 2% of the frame, `offset_y` half of it, `opacity` 0.3 |
| a figure that gets lost before its background | filter `outline`, `width` 3 to 6, or `glow` | cures `merged` |
| depth of field | filter `blur` on a place in the far layer | `radius` 4 to 10 |

- **One large effect in a video, at the moment it is for, and never over it.** "A cloud of white smoke hides the actual transformation" lost a joke. Put smoke `behind`, or let it clear 6 ticks before what it reveals.
- **Particles do not loop.** For a seamless loop, draw flames and sparks as shapes and move them with keys: [basics.md](basics.md#make-a-seamless-loop).
- A filter on an actor wraps the actor; on `x, y` it wraps the whole layer.
- `add` needs a dark ground: fire and beams before a white wall are pale.
- `heavy` from `bm check` means over 2 s for a frame: fewer pieces, smaller `radius`, or a smaller area.

- **Order:** effects of one layer are drawn in the order of the list, in front of its actors, or behind them with `"place": "behind"`. There is no `z`.
- **Nesting of a filter:** `"kind": {"type": "filter", "filter": {"type": "shadow", "radius": 12}}`.
- **Rain, snow over the whole frame:** an emitter has one place, so its drops fan out from a point. For even rain take an actor with a short stroke and `repeat` with `rows`, larger than the frame, and move it by one row's distance in a loop: 30 to 80 px a tick, `opacity` 0.3 to 0.5, two or three layers.
- **Ripples:** one ellipse as a `shape` stroke for each ring, `scale` 0.1 to 1 with `out`, `opacity` to 0, a new ring every 5 ticks. Bones have no `scale` in keys; actors have.
- **Water in letters:** the liquid on a layer whose `matte` is the layer with the text or brush. A liquid stays level when its target turns. `prefill` gives emitters their run-up; waves do not need it.
- `auto` gives particles a sound too: `spark` and `streak` in a `burst` sound like metal. For water or leaves turn `auto` off and write the sounds.

### Custom particles

`rate` for something that goes on (0.3 to 3 a tick), `burst` for something that happens (10 to 60, `jitter` 0 to 4 ticks). `life`, `speed` and `size` are `[least, most]`; `size` runs from birth to end. `direction` -90 is up.

<!-- try {"duration":90,"canvas":{"width":1920,"height":1080},"place":"forest","actors":[{"id":"ana","cast":"woman","keys":[{"t":0}]}],"effects":[@]} -->
<!-- clip: Pink petals drift down over a woman in a forest. -->
```json
{"id": "petals", "layer": "stage", "start": 0, "duration": 90, "target": {"x": 960, "y": -40}, "kind": {"type": "emitter", "emitters": [
  {"rate": 0.6, "look": "petal", "life": [120, 180], "speed": [2, 4], "direction": 100, "spread": 50, "turbulence": 1.5, "size": [16, 14], "colors": ["#ffb7c5", "#ffd6e0"], "opacity": 0.9}]}, "prefill": true}
```

`look`: `disc` dots, snow; `puff` soft clouds; `smoke` thick ones; `streak` rain, sparks that fly; `spark` glitter; `ring` waves; `shard` splinters; `bolt` lightning; `petal` leaves, petals, paper. `gravity` pulls down, `drag` brakes, `turbulence` swirls. With a `floor` they land there, hop by `bounce` and slide by `friction`; `spin` turns them. `"source": "bones"` lets a whole figure give them off.

## Effect types

`effects` are `explosion`, `aura`, `beam`, `smoke`, `emitter` (your own particles) and `filter` (`blur`, `glow`, `shadow`, `outline`, `tint`). The target is an actor with a `bone` or `point`, or `x, y`. A filter on an actor wraps that actor; a filter on a place wraps its whole layer.

## Liquids

An effect of the kind `liquid` lets drops, bodies and a surface run into each other. Everything counts from the target.

<!-- try {"canvas":{"width":1920,"height":1080},"duration":120,"layers":[{"id":"main"}],"effects":[@]} -->
<!-- clip: A blue sea rises with waves, and drops splash from it. -->
```json
{"id": "sea", "layer": "main", "start": 0, "duration": 120, "target": {"x": 960, "y": 820}, "kind": {
  "type": "liquid", "fill": {"type": "solid", "color": "#2563ff"}, "smoothing": 0.5, "rim": {"width": 8, "angle": -110},
  "surface": {"y": 300, "to": 0, "duration": 50,
    "waves": [{"height": 14, "length": 520, "speed": 5}, {"height": 8, "length": 260, "speed": -3}],
    "splashes": [{"t": 60, "x": 0, "strength": 120}]},
  "emitters": [{"burst": 24, "delay": 60, "speed": [10, 24], "spread": 50, "gravity": 0.9, "life": [24, 40], "size": [40, 8]}]}}
```

- **`emitters`** give drops as wide as their `size`. Their colours and looks do not count.
- **`bones`** wraps every bone of the target actor in liquid that thick, and **`slots`** makes the shapes or the text of its slots liquid.
- **`surface`** fills what is below `y`, between `left` and `right` and down to `depth`. It rises to `to`, and adds up its `waves` and `splashes`.
- `smoothing` is how far things reach for each other, `threshold` makes the whole swell (below 1) or draw back, and `rim` lights the edge that looks toward its `angle`.
- `time_scale`, `delay`, `step` and `prefill` act on the whole liquid. The `t` of a splash stays a tick of the scene, and only what follows it runs faster or slower. `prefill` gives the drops and the waves their run-up, while the level still starts at `y`.

Every effect takes `strength` (0 to 1), `fade_in` and `fade_out` (ticks at its two ends).

All but filters also take `time_scale` (0.05 to 8), `delay` (ticks to the first particle), `step` (1 to 4: move on every tick, on twos, on threes or on fours), `unique` (copies with other ids or actors look different) and `prefill` (in full swing on the first tick; not for explosions). An `echo` takes `delay` of these: its trail starts that many ticks after `start`.

| Effect | Pieces to switch, and counts |
|---|---|
| `explosion` | `flash`, `ring`, `fireball` (its puffs, discs or bolts), `sparks` and `dust` (dust and smoke puffs), all true. `debris` and `smoke` are amounts |
| `aura` | `flames`, `glow` and `trail` (false: particles go along with the actor), all true; `embers` and `dust`, false. `width` sizes the particles, `height` says how far they rise |
| `beam` | `arcs` 4, the strands of `lightning` |
| `smoke` | `amount` 2.5 puffs a tick, and `count` 0 more at once at the start |

In your own emitters, `jitter` spreads the birth of a `burst` over ticks and `trail` works as for an aura. Particles start where the target is when they are born. An explosion stays where it went off.

| Filter | Fields and defaults |
|---|---|
| `blur` | `radius` 5, `mode` `gaussian`, `directional` (with `angle`), `zoom` or `radial` (round `center_x`, `center_y`, shares of the canvas, 0.5; pixels half a canvas away move by `radius`) |
| `glow` | `color`, `radius` 14, `intensity` 1, `spread` 0, `falloff` 1, `blend`, `mode` `outer`, `inner` or `both`, `source` `color` or `artwork` (the art's own colours), `core_mix` 0 toward `core_color` where the glow is strongest |
| `shadow` | `color`, `radius` 10, `offset_x` 5, `offset_y` 10, `opacity` 0.4, `spread` 0, `mode` `outer` or `inner` |
| `outline` | `color`, `width` 4, `opacity` 1, `mode` `outside`, `inside` or `center`, `rounded` true, `only` false (leave out the art), `softness` 0 pixels |
| `tint` | `color`, `mix` 0.6, `blend` `normal`, `multiply`, `screen`, `overlay`, `add` or `color` (keeps the brightness of the art) |
