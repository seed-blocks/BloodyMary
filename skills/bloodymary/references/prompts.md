# Image prompts for artwork

Read this when the video needs painted artwork that does not exist yet: prompts for characters, backgrounds, logos and hands.

[Exact prompts and input order](prompt-originals.md) · [Choose a model](prompt-models.md) · [Cut and rig sprites](sprites.md)

**Choose the picture you need.** To animate a character, start with the [line-up](#style-line-up) or go straight to the [A-pose](#cut-ready-a-pose). For a setting, approve [one composition](#mixed-media-key-art) before asking for [individual pieces](#background-in-depth-layers). A beautiful poster is not a parts sheet.

**Evidence.** The linked originals were run and inspected on **2027-01-01** with GPT Image 2 (`gpt-image-2-codex`), except the separately identified layer edit. The fill-ins below generalize those runs. The keeper, five views and nautical chart are a second worked example. Repairs are suggested edits, not additional tested runs. Never promise pixel registration or exact colours.

Replace brackets, including the brackets themselves. Attach the named pictures, not their filenames. Keep the best source unchanged. For every edit return to that source rather than accumulating changes. Pick a key colour absent from the subject. Inspect the **decoded alpha** before keying: our modern sheets requested green but arrived with transparent corners. Use [sprites](sprites.md) for `bm key`, cleanup, registration and joints.

## Mark

For an icon that must read small. Square, no reference. [Exact: tomato A](prompt-originals.md#mark).

> One centred character icon for [name] on plain [field]. Generous margin. [Simple silhouette] with [one expression], [one identifying detail] and [one motion cue]. Bold flat geometry in [up to four colours]. No gradients, texture, ground shadow, letters, frame or mock-up. Readable at 16 pixels.

The half-lids, leaf tuft and chin drip survived; the requested glossy drip became a flat shape. Shrink to 16 px: do the eyes still read? If not: “Merge the small highlights into one broad lid per eye. Keep the outside contour.” Use as a sprite or redraw as `shape`; for a walking mascot, [add limbs in a turnaround](prompt-originals.md#ink-mascot), then [match the cast style](prompt-originals.md#mascot-turn).

## Wordmark

For an animated title. 1536×1024, no reference required. [Exact: heavy serifs](prompt-originals.md#wordmark).

> Horizontal wordmark spelling exactly “[title]”, centred, sharp, legible. [Letterform and weight] in [palette] on [field]. Replace [specific repeated letters] with [motif] while preserving their counters. One [accent] under [letter]. No other text or mock-up.

Both tomato o’s appeared, with a drop under the y; the word gap is tight. Check every glyph and space. “Keep both o faces; move the second word right by half a letter. Change nothing else.” If spelling still fails, typeset it. Put the title on a separate layer and animate the drop independently.

## Style line-up

For choosing silhouettes, scale and a common finish. 1536×1024, no references. [Exact: modern cast](prompt-originals.md#line-up).

> Original 2D animation line-up. [Count] full bodies, three-quarter view, one baseline, different weight-bearing poses and distinct silhouettes, daylight between them. From left: [role, proportions, wardrobe, expression and action for each]. Expressive eyelids, tapered limbs, folds following the body. [Style]. Plain warm white, no labels.

Keep the cast text fixed when comparing styles. Our modern line-up kept five distinct designs but the jumping child broke the baseline and hands approached neighbours. “Plant both feet of figure four. Leave one hand-width between silhouettes.” Choose a single figure for the rig; save the row as the style reference, not as one sprite.

## Cut-ready A-pose

For the master body. 1024×1536. Use a text description alone or attach the line-up, then optionally a pose drawing. [Exact: modern Mary](prompt-originals.md#a-pose) · [new keeper](prompt-originals.md#keeper).

> [Character, distinguishing features, outfit and colours]. [Style and field]. One full body from crown to soles, three-quarter facing right, relaxed A-pose for cut-out animation. Arms 35 degrees from body, elbows slightly bent, open relaxed hands with all fingers visible. Clear background between legs and between wrists and torso. Keep accessories clear of the joints. Margin on all sides.

For the keeper we used this **style and field**; reuse it for the turn:

> Modern vector animation, no outlines, clean rounded shapes, soft two-tone shading, warm rim light. Flat pure magenta #FF00FF background, no spill, floor shadow, text or labels.

With references add “Image 1 fixes the design of [position in row]. Use Image 2 only for the pose.” Mary’s ponytail clears the shoulder but the scarf overlaps the jacket. The keeper had separated wrists, four buttons and whole boots. One option had alpha, another a near-magenta field (corner RGB 242,13,239). Check elbows, fingertips and hems. “Move only the far arm out until background runs continuously from armpit to cuff.” Save the full frame as the registration master; request [layers](#separate-layers) before building bones.

## Five-view turnaround

For yaw changes and hidden costume details. 1536×1024. Attach the master, or the cast plus a layout-only turn. [Exact: modern turn](prompt-originals.md#turnaround) · [keeper turn](prompt-originals.md#keeper-turn).

> Image 1 fixes identity, proportions and style: [character]. [Style and field]. Five full-body views side by side on one ground line, identical height, wide gaps: front, three-quarter front facing right, side profile facing right, three-quarter back, back. Relaxed A-pose in all, arms away from the body, legs slightly apart with background between them, calm face, head pointing the same way as the body.

Both sheets gave the requested order. The keeper’s first two hands nearly touch; profile hides the far boot and arm. Never infer a missing limb from a profile cut. “Return only the strict right profile at the same head-to-heel ratio, far foot half a boot forward.” Align soles and hips; use slot `views` for yaw-selected images. Cut separate parts per angle if limbs must move.

## Mixed-media key art

For deciding what touches, what moves and where copy can go. 1536×1024. Attach a master or one turn per character. [Exact: pop-up city](prompt-originals.md#key-art) · [nautical chart](prompt-originals.md#chart).

> Wide editorial poster. Several animation techniques visibly layered in ONE scene and touching each other, each in its own material. Warm paper white, soft greys, ink black and a single accent of [colour]; the character keeps muted versions of [their] own colours. Leave [area] quiet. No text, letters or UI. Use Image 1 only for [character]’s design. A huge open [surface] seen slightly from above. Cut-paper [landmarks] stand up from the page with shadows. [Colour] ink runs from a tipped bottle and turns into a [moving liquid creature]. [Character] in modern vector style steps out of a pencil outline of [themselves] onto [support].

The city kept the sketch, horse, solids and leaning mascot, but the roofs picked up extra colour. The keeper’s chart connected bottle, pier and whale and left the upper left quiet; the pencil hand touches the painted hand. Check the intended crop and every contact. “Keep the scene; move the pencil echo one step behind the figure. Leave the upper left bare paper.” List each moving element as a `bm` actor or layer; don't pan the flattened poster if objects need to pass each other.

## Head turn

For gaze direction without redrawing the body. 1536×1024. Attach the master or line-up and a layout sketch. [Exact](prompt-originals.md#head-turn).

> Head turnaround of [subject in Image 1], same face, hair, palette and finish. [Field]. Eight same-size heads, generous gaps, calm expression. Top: front, slightly right, three-quarter right, right profile. Bottom: rear three-quarter, back, three-quarter looking up, three-quarter looking down.

All eight angles appeared, but scarf and shoulders came too. Check ears, crown and neck anchor, not just eye height. “Keep the hair intact; stop each drawing at the same neck seam, without clothing.” Register at the neck. Use `views` for horizontal turns, explicit attachment keys for up/down.

## Expressions

For acting changes at a fixed angle. 1536×1024. Attach one neutral face or the line-up and a face grid. [Exact](prompt-originals.md#expressions).

> Expression sheet of [subject], [style and field]. Eight equally sized heads in two rows of four, wide gaps, identical [angle]. Keep hair, ears, lighting and neck still. In reading order: calm, laugh, surprise, anger, sadness, sly glance, closed eyes, talking.

The emotions read, but laughing and blinking also changed mouth shape. Check a neutral-to-blink overlay. “Start from neutral. Lower only both eyelids; keep brows, cheeks and mouth unchanged.” Use named expressions to swap face slots; split eyelids out for independent blinking.

## Mouth shapes

For speech rather than a single talking expression. 1536×1024. Attach the neutral master. [Exact: keeper](prompt-originals.md#mouths).

> Use Image 1 for [face, identifying details, lighting and angle]. Speech reference sheet: eight identical lower-face crops in two rows of four, matching nose-tip position within each cell and identical scale. Change only the lips, teeth and jaw. Reading order: lips together M, upper teeth on lower lip F, tongue behind upper teeth L, narrow teeth S, wide smile EE, open jaw AH, round OH, small pursed OO. Plain [key] gaps. No letters or labels.

The keeper gave eight distinct shapes including closed M and two rounds; the L tongue sits low. “Edit only cell three: lift the tongue tip to touch behind the upper incisors.” Align by nose, extract just the changing region, then key mouth attachments at sound changes. Don't animate the whole beard just to open a lip.

## Hands

For gesture and grip swaps. 1536×1024. Attach the master or line-up plus a hand-pose sheet. [Exact](prompt-originals.md#hands).

> Ten separate [anatomical side] hands of [subject], ending at [cuff], two rows of five, wide gaps, equal scale. [Style and field]. Relaxed, open palm, fist, pointing, thumbs up, gripping [object], pinch, wave, hand on hip, reach.

Ten hands came back with striped cuffs, but the grip included a stick. Check thumb side, finger count and cuff rotation individually. “Erase only the stick. Keep the fingers curled around an empty cylindrical gap.” Register at the wrist and swap in the hand slot; keep the held prop separate.

## Separate layers

For parts that rotate independently. Edit the **same whole master** once per layer at its original size (here 1024×1536), never the previous isolated part. [Exact: sleeve](prompt-originals.md#arm-edit). **TESTED 2027-01-01, Codex built-in image tool; model not reported.**

> Keep only [part on viewer’s left/right, including details]. Erase everything else. Continue [part] up to [joint] and end it there in a full closed round shape as wide as [limb], with the same [material] and shading right to its edge, no opening, no hole, no line. Everything that stays is exactly where it is in the source: same position, same size, same canvas of [width×height], same colours, same soft shading, no outlines. Isolated on a fully transparent background, no shadow.

“Round” alone left an open trouser top; insist on **closed** and continuous cloth. If the cap balloons: “Continue the existing side seams straight to a semicircle tangent to both; no ball or rim.” The head aligned; a leg needed scale 0.896 and a shift of 78,199 px. Scarf ends changed shape. Fit by the visible overlap, not the canvas bounds. Follow [sprites](sprites.md) before attaching to bones.

## Prop

For pickup or release. Square 1024×1024. Attach the key art. [Exact: pencil](prompt-originals.md#pencil) · [bottle](prompt-originals.md#bottle).

> Use the reference for design, material and light. Show ONLY [object], whole, [direction and tilt], large and centred. No hand, character or [detachable effect]. Isolate on flat [key], visible in every gap. No cast shadow, reflected key, cropping or text. Generous margin.

The pencil came whole and angled; the bottle kept the open neck without a stream, but the field shows through the glass. Check both ends and internal holes. “Keep the rim and highlights; replace the coloured reflection with neutral glass.” Set the grip point or bottle mouth as pivot. Attach the prop to the hand; draw fingers above it with `attach.under`.

## Background in depth layers

For camera moves. Attach the same key art to each edit. 1536×1024 landscape, 1024×1536 for a separate portrait composition. [Exact: empty plate](prompt-originals.md#sheet-wide) · [far town](prompt-originals.md#town-back) · [front ridges](prompt-originals.md#ridges).

> Match [reference material, palette and light direction]. Show ONLY [one depth plane]. Remove [everything in front and behind]; continue [grain or silhouette] through formerly hidden areas. [For the base: fill the frame edge to edge. For a moving plane: one connected piece with a straight lower edge on flat key colour, visible through every opening.] No lettering or baked cast shadows.

The deckled sheet came clean, the arches stayed open and the two ridges separated, but the ridges stop short of the frame. Check at both camera extremes. “Extend the strip past both sides of the intended crop; keep the upper contour unchanged.” Place oversized sprites back to front with different layer `parallax` values. For a replaceable opening ask for “one flat pure magenta rectangle touching the floor”; measure the actual hole before placing artwork behind it.

## Papercraft

For scenery that folds up separately. 1536×1024, key art attached. [Exact: four house pieces](prompt-originals.md#town-houses).

> Match the reference paper, colours and soft light from [direction]. Show ONLY [set] as exactly [count] separate pieces standing side by side with wide gaps: [numbered list of pieces, grouping deliberately]. Straight horizontal lower edges on one line. [Fold, wall and roof materials]. Flat [key] in every gap, no ground shadows or colour spill, generous margin, no text.

Four pieces appeared, including a paired house group. Check the count of independently movable bases, not windows or roofs. “Separate only the joined pair; finish both hidden side walls and leave one roof-width between them.” Pivot each sprite at its lower edge; stagger the rise and put contact shadows on a separate layer.

## Liquid

For a moving ink silhouette. Use the [key art](prompt-originals.md#key-art) to establish the pour, then attach it to make a 1024×1024 [texture](prompt-originals.md#wash). Request the [bottle](prompt-originals.md#bottle) separately.

> Fill the whole square edge to edge with ONLY the [colour and medium] texture of [liquid subject in reference]: [pigment], soft blooms, granulation, lighter and darker pools. A flat abstract texture, no shape, no edge, no object, no border, no text.

The wash carried the horse’s pigment without a horse outline. It is painted paper, not a transparent fluid simulation. Check for hard borders and recognisable objects. “Continue pigment to all four edges. Remove only the object contour.” Use a `clip` slot through the texture sprite to define the silhouette; animate the reveal and keep droplets separate. Check that the pour starts at the bottle mouth.

For every route, run `bm check scene.json`, inspect a critical tick with `bm pose scene.json --frame 0`, then render `bm render scene.json -o sheet.png --sheet 4x3`. Look for seams at maximum bend, jumps at swaps and uncovered edges in camera moves.
