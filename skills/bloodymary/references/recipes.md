# Recipes

Read this when you would rather change a finished scene than start from nothing: fourteen short videos, each in one JSON file that passes `check` and `critique`.

`bm new NAME -o scene.json` writes a recipe into your folder. For `dog`, `fight` and `promo` it writes a variant; the version shown here is `recipes/NAME.json` in the skill. Change one thing at a time and look at the result: `bm render scene.json -o sheet.png --sheet 4x3`.

| You want | Recipe |
|---|---|
| a chart | [chart](#chart), [chart_bars](#chart_bars) |
| someone who talks to the viewer | [presenter](#presenter), [vertical](#vertical) |
| a conversation | [dialogue](#dialogue) |
| an animal or a creature | [dog](#dog), [creature](#creature) |
| a fight | [fight](#fight) |
| a promo, a logo or a product | [promo](#promo), [logo](#logo), [product](#product) |
| an overlay or a sticker | [lower_third](#lower_third), [loop](#loop) |
| a liquid | [liquid](#liquid) |

## chart

<!-- clip recipes/chart.json: Eight light blue bars grow on a cream card. The title changes from The street was dug up in June to Delivery brought us back. -->
Bars from a single `chart`, with two headlines from `words` and one `beat` for the turning point. Use it for 3 to 8 numbers that do not need their own colours.

What to change first:

1. `values` and `labels`, in order of time
2. the two texts in `words`: the first states the problem, the second the result
3. the beat `best`: the tick where the story turns
4. the units in `prefix` and `suffix`

See also: [guide-chart.md](guide-chart.md), [graphics.md#a-chart](graphics.md#a-chart)

## chart_bars

<!-- clip recipes/chart_bars.json: Five bars grow with their numbers. The third, Wednesday, is short and red, and the headline above says so. -->
Bars drawn by hand as thick strokes with `trim`. Every bar shows its number, one has another colour, and three headlines follow each other. Use it when `chart` is not flexible enough.

What to change first:

1. the length of each bar in its path (`H` in `d`), with one scale from zero for all bars: here 1.7 px per unit
2. the number above each bar, and its `y`
3. the beats `rise`, `dip` and `back`, and the headlines tied to them
4. the colours `bar` and `low` in `palette`

See also: [guide-chart.md](guide-chart.md), [graphics.md#lines-that-draw-themselves](graphics.md#lines-that-draw-themselves)

## creature

<!-- clip recipes/creature.json: A snail with a red shell crawls over a meadow, stops and stretches its eyes. Almost there. stands above it. -->
A creature that `cast` does not include, drawn from a few shapes on bones, with a crawling clip and two springs for the eye stalks.

What to change first:

1. the paths in `slots`: body, shell, mouth and eyes are one `shape` each
2. the colours in `palette`
3. the clip `crawl`, which defines the movement on the spot
4. the keys of the actor `sam`, which move it across the scene
5. the text in `words`

See also: [rigs.md](rigs.md), [rigs.md#hair-cloth-and-ropes](rigs.md#hair-cloth-and-ropes)

## dialogue

<!-- clip recipes/dialogue.json: A woman and a man stand on a street at dusk and talk. She holds up her hand, and he covers his face. -->
Two people, three lines, four shots. The camera shows both, then each speaker, then both again for the silence after the joke.

What to change first:

1. the `text` of the three `lines`; keep them short
2. the `cast` of both, with the age and clothes that the story needs
3. the gesture on the main word: `present`, `nod`, `facepalm`
4. the `gap` before the last line, which is the pause before the joke
5. `place` and its `time`

See also: [guide-character.md](guide-character.md), [camera.md#named-shots](camera.md#named-shots)

## dog

<!-- clip recipes/dog.json: A brown and white puppy gallops over a meadow, sits down, looks at the viewer and barks. The camera comes closer. -->
A puppy that runs in, sits down and looks at the viewer.

What to change first:

1. `cast`: a breed such as `corgi` or `husky`, or `cat`, `fox`, `wolf`. For horses, use `move` without `sit`
2. `to` in the two `move` actions: where it slows down and where it stops
3. the last action: `bark`, `sniff`, `shake`, `scratch`
4. the sound: there is no built-in bark, so add your own audio file

See also: [animals.md](animals.md), [sound.md#sound](sound.md#sound)

## fight

<!-- clip recipes/fight.json: Before a red gate at sunset a fighter dodges a sword, kicks and knocks the swordsman down. -->
Two fighters, three blows and a knockdown, positioned and recorded by `bm`.

What to change first:

1. the `blows`: who strikes, how, and what `then` happens
2. `cast`, `holds` and `size` of the fighters
3. `after` and `strength` of the last blow
4. `place`, `time` and `look`

See also: [guide-fight.md](guide-fight.md), [actions.md#choreograph-a-blow-by-hand](actions.md#choreograph-a-blow-by-hand)

## liquid

<!-- clip recipes/liquid.json: Turquoise water rises in a glass and settles with small waves. -->
A liquid that rises inside a glass. A matte keeps it within the shape; the outline of the glass is on a layer above.

What to change first:

1. the paths of `inside` and `glass`, which draw the container
2. the `surface`: `y` and `to` set how full it gets
3. the `height` of the `waves`: how rough the surface is
4. `fill`: a colour or a gradient

See also: [effects.md](effects.md), [graphics.md#mattes](graphics.md#mattes)

## logo

<!-- clip recipes/logo.json: A turquoise drop falls in and becomes a white disc. The name Tidepool rises below it. -->
A shape that drops in and morphs into the logo, followed by the name letter by letter, each with a sound.

What to change first:

1. the paths `drop` and `disc`: the first shape and the logo, with the same number of parts
2. the name, its font and its size
3. the beats `turn` and `name`
4. the background; remove it for a transparent overlay

See also: [guide-logo.md](guide-logo.md), [graphics.md#morphing-shapes](graphics.md#morphing-shapes)

## loop

<!-- clip recipes/loop.json: A yellow sun with twelve rays turns and swells slowly, without a seam. -->
A seamless sticker: `repeat` draws twelve rays, and each loop turns them by one step of the pattern.

What to change first:

1. the paths of `ray` and `disc`
2. `count` and `rotation` in `repeat`: the rotation is 360 divided by the count
3. the `rotation` of the last key: exactly one step of the pattern, or the loop jumps
4. `duration`: the length of one loop

See also: [basics.md](basics.md), [setup.md#output-formats](setup.md#output-formats)

## lower_third

<!-- clip recipes/lower_third.json: A green plate slides in at the lower left. The name Dana Reyes and her job rise on it, and later all of it leaves. -->
A name and job title for someone in a recorded video. The scene has no background, so `.webm` keeps it transparent. Premiere and Final Cut do not read transparent WebM: give them ProRes or PNG frames ([setup.md](setup.md#output-formats)).

What to change first:

1. the two texts
2. the width of the plate (`H820` in `d`), so that the longer text fits: `bm pose scene.json --frame 60` prints the `bounds` of each actor
3. the beat `out`: when it leaves
4. the brand colours

See also: [setup.md](setup.md), [graphics.md#animated-text](graphics.md#animated-text)

## presenter

<!-- clip recipes/presenter.json: A teacher in a dark suit counts on her fingers and points at a list: Flour, Water, Salt, Time. -->
A speaker who explains a list while the words appear next to her.

What to change first:

1. the `text` of the `lines`; do this first
2. `cast`: the person in the request
3. the `words`: the list with `\n` between the items, then the one word that stays
4. `n` in `count`

See also: [guide-explainer.md](guide-explainer.md), [sound.md#voices](sound.md#voices)

## product

<!-- clip recipes/product.json: A phone turns in from below. A counter on its screen runs to 7 beside the words One tap. Seven happy plants. -->
A phone built as a `solid`, with flat artwork on its front, a running counter and a claim next to it.

What to change first:

1. the artwork in the slot `screen` and the text on the button: use the real words of the product
2. the claim: three short lines
3. `count`: the start and end values, and the beat `tap` where it begins
4. the colours of `body` and the background

See also: [guide-logo.md](guide-logo.md), [graphics.md#solids](graphics.md#solids)

## promo

<!-- clip recipes/promo.json: STOP SCROLLING in large letters. An orange field wipes over it with START MAKING, then MAKERS CLUB and its address. -->
Three statements with a wipe between them: the problem, the solution, the name.

What to change first:

1. the three texts, with at most four words each
2. the beats `one`, `two` and `logo`: allow a second for three words
3. the address in `url`
4. the two colours

See also: [guide-logo.md](guide-logo.md), [graphics.md#a-promo](graphics.md#a-promo)

## vertical

<!-- clip recipes/vertical.json: A woman in a living room shakes her head, then holds up her hand. Not thirsty, then Drowning! stands above her. -->
A person who talks to the viewer in 9:16, with two large texts and a sound at the turning point.

What to change first:

1. the two `lines`: a claim, then the surprise
2. the two `words`, two or three words each
3. `cast` and `place`
4. the facial expression at the turn: `surprise`, `joy` or `anger`

See also: [guide-vertical.md](guide-vertical.md), [characters.md#acting-with-the-face-hands-and-body](characters.md#acting-with-the-face-hands-and-body)
