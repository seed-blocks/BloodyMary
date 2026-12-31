# How the engine thinks

A short map for whoever changes the engine. `docs/scene.md` is the guide for those who write scenes.

## From a file to pixels

`spec` holds a scene as it is written. `check.compile` is the only way to make a `model`: it resolves every name, bounds every number and collects all mistakes. `eval.prepare` walks once through what has a memory (springs, contacts, follows). `eval.frame` then makes any tick alone, `draw` turns it into a list of steps, and `raster` and `svgout` draw the same list.

So a frame depends on the scene and the tick and on nothing else. Keep it that way: no state between frames, no clock, no random numbers but those of `chance`.

## Rig

- A **bone** starts at its parent's tip, and its angle counts from the parent's end. Its length stretches only itself. A bend turns it into an arc of the same length.
- A **slot** hangs on a bone and has a place in the drawing order. What it shows is a separate choice (key, expression, view, default), and a **skin** says what each name looks like. Costume, face and pose therefore change apart from each other.
- A stick figure is a rig like any other. No code asks what kind of figure it is.
- **IK** solves two bones as a triangle and longer chains by FABRIK. Limits and lengths win over reaching the target, and what is missing is reported.
- **Depth** divides by `1 - strength * z / distance`, about the root of the actor, and never enlarges more than ten times.

## Time

- One tick is one frame. Each property has its own track, and a key owns the time up to the next key of the same property. Tracks are the only storage: poses, clips, actions and shots all become keys.
- The curves `in`, `out` and `inout` are those of CSS. `auto` is a cubic that never overshoots (Fritsch and Butland). `pivot` is a cubic through the neighbouring keys, for files from Pivot.
- Angles go the short way unless a key asks for exact numbers. Two tints mix byte by byte.
- A path is travelled by its length, measured on pieces of a tenth of a pixel.

## Camera

`x, y` is the point in the middle, and zoom moves straight in `1 / zoom`. The order is keys, follows, parallax, shakes, so a shake never moves the layers against each other. A follow is a critically damped spring, solved exactly tick by tick, that trails a steady walk by `lag` ticks. Shakes are sums of smooth noise, and impacts are damped swings.

## Drawing

- Every shape is filled by coverage, then shaded: paint, clip, blend. Strokes become outlines first, at 0.005 pixels, because a coarser one shows on round caps.
- Colours mix as sRGB bytes, premultiplied.
- An actor that fades is one group, so its overlapping parts do not darken.
- A blur of `radius` has half of it as its deviation, as in CSS. Growing a shape uses its exact distance (Felzenszwalb and Huttenlocher).
- A brush stroke is a row of round marks along a smoothed line. Marks add up toward the stroke's opacity and never pass it.

## Effects and chance

A particle is a function of its emitter, its number and the tick. Its numbers come from SplitMix64, with a seed that branches by effect, emitter, particle and purpose, so adding one effect does not stir another. Too many particles are thinned by a chance that belongs to each one, not to the tick.

## Limits

Every limit is there because something would run out: memory, time or the reach of a number. State the reason beside it. A canvas has at most 67,108,864 pixels, because the rasteriser holds 256 MiB of them at once.
