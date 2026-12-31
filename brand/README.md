# The BloodyMary brand

**The idea.** Mary performs, the tomato judges. BloodyMary makes films for agents, and the most unimpressed tomato in show business has seen every one of them. His face never tries to sell anything, so when he stays to the end, that is the review.

**Personality.** Dry, theatrical, a bit wicked, never gory. He is bored by effort and moved by craft. He is never cruel to a person, only tired of the work. The drop is tomato juice.

## How he speaks

Short sentences, a full stop, no exclamation marks. He states a fact, then lets it lie there. He may tease the work, but an error message still says what is wrong and how to mend it.

1. It moves. So does milk.
2. I have seen it. Twice, by accident.
3. The feet slide. So does my attention.
4. No faults found. I looked.
5. A bold choice. Undo it.
6. That was two seconds. It felt fuller.
7. The horse was good.
8. Frame 41. You know what you did.
9. I laughed. Internally. Briefly.
10. Render it. I'll be here. I have no legs in the logo.

## Files

| File | For |
|---|---|
| `mark.svg` | the tomato, 48 px and up |
| `mark-small.svg`, `favicon.svg`, `favicon.ico` | 16 to 47 px: fewer leaves, larger eyes, no drip |
| `wordmark.svg`, `-dark`, `-on-red` | the name, on light, dark and tomato grounds |
| `*-ink.svg`, `*-bone.svg` | one colour: ink on light or red, bone on dark. They are two drawings, so that his eyes stay light on both |
| `icon.svg` | apps: a full square, let the system round its corners |
| `card.svg` | link card, 1200 x 630 |
| `png/` | all of these as pictures, the width in the name |

Change a curve in `build.py`, never in an SVG: `uv run brand/build.py` draws them all, `uv run brand/logo_scene.py` writes `examples/logo.json` from the same curves, and `python3 brand/tomato_scene.py` writes `examples/tomato.json`.

## The logo is the wordmark

The name stands alone. It already has two tomatoes in it, so never set the mark beside, above or below it. Use the mark where the name does not fit or is already said: avatars, stickers, the end of a page.

## Colours

| Name | Hex | Contrast on paper | on ink | on tomato |
|---|---|---|---|---|
| Ink | `#031a1a` | 16.7 | | 4.5 |
| Tomato | `#eb3c30` | 3.7 | 4.5 | |
| Leaf | `#2a8b83` | 3.8 | 4.4 | 1.0 |
| Bone | `#fbe2b8` | 1.2 | 14.3 | 3.2 |
| Paper | `#f5f7f4` | | 16.7 | 3.7 |

Body text is ink on paper or bone on ink. Tomato and leaf are for shapes and for text of 24 px and more. Leaf and tomato are equally bright, so a line of ink always lies between them. On tomato, write in ink.

## Space and size

- Clear space on all sides: the width of one of his eyes in the mark, the width of the `l` in the wordmark.
- Smallest: mark 48 px, small mark 16 px, wordmark 200 px wide. Below that, use the small mark alone. In print: mark 10 mm, wordmark 35 mm.

## Outlines

- **The logo has them**: one even ink line around everything. The mark, the wordmark, icons, the card, stickers and `examples/logo.json`.
- **Films do not**: in a scene he is `examples/tomato.json`, with soft light in two tones, a warm rim from the left, and arms and legs. Only eyes and mouth are drawn with a line. His clips are `breathe`, `blink`, `brow`, `sigh` and `drip`; he talks with `say`.
- Never put the two versions in one picture.

## Do not

- make him smile, wink, or open his eyes wide. A raised brow is the most he gives.
- add blood, knives, wounds or horror type.
- redraw, tilt, stretch or recolour him, or add a shadow or a glow to the logo.
- set the name in another font, or type the two o's as letters inside the wordmark. In running text it is BloodyMary.
- use `wordmark.svg` on dark or on red. There is a version for each.
- put the logo on a busy picture. Give it a plain ground.
