# Recipes: scenes to start from

Read it when you want to change a finished scene rather than begin with nothing: fourteen short films, each one JSON file that passes `check` and `critique`.

`bm new NAME -o scene.json` writes the recipe itself; for `dog`, `fight` and `promo` it writes a variant, so take the file `recipes/NAME.json` of the skill for the one shown here. Change one thing at a time, and look again after each: `bm render scene.json -o sheet.png --sheet 4x3`.

| The request | Recipe |
|---|---|
| numbers | [chart](#chart), [chart_bars](#chart_bars) |
| a person who talks to us | [presenter](#presenter), [vertical](#vertical) |
| people who talk with each other | [dialogue](#dialogue) |
| an animal, a creature | [dog](#dog), [creature](#creature) |
| a fight | [fight](#fight) |
| words, a name, a product | [promo](#promo), [logo](#logo), [product](#product) |
| an overlay, a sticker | [lower_third](#lower_third), [loop](#loop) |
| water | [liquid](#liquid) |

## chart

<!-- clip recipes/chart.json: Eight light blue bars grow on a cream card. The title changes from The street was dug up in June to Delivery brought us back. -->
One line of `chart` for the bars, two `words` for the story, one `beat` for the turn. Take it for 3 to 8 numbers that need no colour of their own.

Change first:

1. `values` and `labels`, in the order of time
2. the two texts in `words`: the first says what went wrong, the second what came of it
3. the beat `best`, the tick at which the story turns
4. `prefix` and `suffix` for the unit

Read on: [guide-chart.md](guide-chart.md), [graphics.md#a-chart](graphics.md#a-chart)

## chart_bars

<!-- clip recipes/chart_bars.json: Five bars grow with their numbers. The third, Wednesday, is short and red, and the headline above says so. -->
Bars drawn by hand as thick strokes with `trim`: every bar has its number, one has another colour, and three headlines follow each other. Take it when `chart` is not enough.

Change first:

1. the length of each bar in its path (`H` in `d`), by one scale from zero for all: here 1.7 px for one
2. the number above each bar, and its `y`
3. the beats `rise`, `dip` and `back`, and the headlines on them
4. the colours `bar` and `low` in `palette`

Read on: [guide-chart.md](guide-chart.md), [graphics.md#lines-that-draw-themselves](graphics.md#lines-that-draw-themselves)

## creature

<!-- clip recipes/creature.json: A snail with a red shell crawls over a meadow, stops and stretches its eyes. Almost there. stands above it. -->
A creature that `cast` does not have, drawn from a few shapes on bones, with a crawling clip and two springs for the eyes.

Change first:

1. the paths in `slots`: body, shell, mouth and eyes are one `shape` each
2. `palette`
3. the clip `crawl`: how it moves on the spot
4. the keys of the actor `sam`: from where to where it goes
5. the text in `words`

Read on: [rigs.md](rigs.md), [rigs.md#hair-cloth-and-ropes](rigs.md#hair-cloth-and-ropes)

## dialogue

<!-- clip recipes/dialogue.json: A woman and a man stand on a street at dusk and talk. She holds up her hand, and he covers his face. -->
Two people, three lines, four shots. The camera shows both, then who speaks, then both for the silence after the joke.

Change first:

1. `text` of the three `lines`; keep them short
2. `cast` of both, with the age and clothes that the story needs
3. the gesture on the main word: `present`, `nod`, `facepalm`
4. `gap` before the last line: it is the pause before the joke
5. `place` and its `time`

Read on: [guide-character.md](guide-character.md), [camera.md#shots-of-the-scene-by-name](camera.md#shots-of-the-scene-by-name)

## dog

<!-- clip recipes/dog.json: A brown and white puppy gallops over a meadow, sits down, looks at us and barks. The camera comes closer. -->
An animal that runs in, sits and looks at us. `bm new dog` writes it.

Change first:

1. `cast`: a breed such as `corgi` or `husky`, or `cat`, `fox`, `wolf`; for horses take `move` and no `sit`
2. `to` of the two `move`s: where it slows down and where it stops
3. the last action: `bark`, `sniff`, `shake`, `scratch`
4. a file of a real bark for the sound: there is none built in

Read on: [animals.md](animals.md), [sound.md#sound](sound.md#sound)

## fight

<!-- clip recipes/fight.json: Before a red gate at sunset a fighter dodges a sword, kicks and knocks the swordsman down. -->
Two fighters, three blows and a finish, filmed by the engine. `bm new fight` writes another one of this kind.

Change first:

1. `blows`: who, with what, and what `then` happens
2. `cast`, `holds` and `size` of the two
3. `after` and `strength` of the last blow
4. `place`, `time` and `look`

Read on: [guide-fight.md](guide-fight.md), [actions.md#a-blow-by-hand](actions.md#a-blow-by-hand)

## liquid

<!-- clip recipes/liquid.json: Turquoise water rises in a glass and settles with small waves. -->
A surface that rises, cut by the inside of a glass. The matte keeps it in; the glass is a line on a layer above.

Change first:

1. the paths of `inside` and `glass`: the vessel
2. `surface`: from `y` to `to` is how full it gets
3. `waves`: their `height` is how wild it is
4. `fill`: the colour, or a gradient

Read on: [effects.md](effects.md), [graphics.md#mattes](graphics.md#mattes)

## logo

<!-- clip recipes/logo.json: A turquoise drop falls in and becomes a white disc. The name Tidepool rises below it. -->
A mark that falls in and morphs, then the name by letters, with a sound on each.

Change first:

1. the paths `drop` and `disc`: first form and mark, with the same count of parts
2. the name, its font and its size
3. the beats `turn` and `name`
4. the background, or none for a transparent overlay

Read on: [guide-logo.md](guide-logo.md), [graphics.md#shapes-that-turn-into-others](graphics.md#shapes-that-turn-into-others)

## loop

<!-- clip recipes/loop.json: A yellow sun with twelve rays turns and swells slowly, without a seam. -->
A sticker that repeats without a seam: twelve rays by `repeat`, one step of the pattern for each round.

Change first:

1. the paths of `ray` and `disc`
2. `count` and `rotation` of `repeat`: 360 divided by the count
3. the `rotation` of the last key: one step of the pattern, or the loop jumps
4. `duration`: the length of one round

Read on: [basics.md](basics.md), [setup.md#which-output](setup.md#which-output)

## lower_third

<!-- clip recipes/lower_third.json: A green plate slides in at the lower left. The name Dana Reyes and her job rise on it, and later all of it leaves. -->
A name for somebody in a filmed video. It has no background, so `.webm` keeps it transparent. Premiere and Final Cut do not read that: give them ProRes or PNG frames ([setup.md](setup.md#which-output)). For a broadcaster or a business it needs a [licence](licence.md).

Change first:

1. the two texts
2. the width of the plate (`H820` in `d`), so that the longer text fits: `bm pose scene.json --frame 60` prints the `bounds` of each actor
3. the beat `out`: when it leaves
4. the colours of the owner

Read on: [setup.md](setup.md), [graphics.md#moving-text](graphics.md#moving-text)

## presenter

<!-- clip recipes/presenter.json: A teacher in a dark suit counts on her fingers and points at a list: Flour, Water, Salt, Time. -->
Somebody explains a list to us, and the words stand beside the speaker.

Change first:

1. `text` of the `lines`, first of all
2. `cast`: the person whom the request names
3. the `words`: the list with `\n` between the lines, then the one word that stays
4. `count` with the right `n`

Read on: [guide-explainer.md](guide-explainer.md), [sound.md#voices](sound.md#voices)

## product

<!-- clip recipes/product.json: A phone turns in from below. A counter on its screen runs to 7 beside the words One tap. Seven happy plants. -->
A phone as a `solid`, flat art on its front, a counter that runs, a claim beside it.

Change first:

1. the art in the slot `screen`, and the text on the button: the real words of the product
2. the claim, three short lines
3. `count`: from, to, and the beat `tap` where it starts
4. the colours of `body` and background

Read on: [guide-logo.md](guide-logo.md), [graphics.md#solids](graphics.md#solids)

## promo

<!-- clip recipes/promo.json: STOP SCROLLING in large letters. An orange field wipes over it with START MAKING, then MAKERS CLUB and its address. -->
Three claims with a wipe between them: what hurts, what to do, the name.

Change first:

1. the three texts: at most four words each
2. the beats `one`, `two`, `logo`: a second for three words
3. the address in `url`
4. the two colours

Read on: [guide-logo.md](guide-logo.md), [graphics.md#a-promo](graphics.md#a-promo)

## vertical

<!-- clip recipes/vertical.json: A woman in a living room shakes her head, then holds up her hand. Not thirsty, then Drowning! stands above her. -->
Somebody talks to us in 9:16, with two loud texts and a sound on the turn.

Change first:

1. the two `lines`: a claim, and the turn
2. the two `words`, two or three each
3. `cast` and `place`
4. the face at the turn: `surprise`, `joy`, `anger`

Read on: [guide-vertical.md](guide-vertical.md), [characters.md#acting-with-the-face-hands-and-body](characters.md#acting-with-the-face-hands-and-body)
