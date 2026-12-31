# Limits, and when not to use it

Read it before you choose `bm` for a request: what it is good at, what it cannot do, and what was measured, also where it lost.

Contents: [Take something else for](#take-something-else-for) · [Good at](#good-at) · [Measured](#measured) · [Known gaps](#known-gaps) · [Hard limits](#hard-limits)

## Take something else for

- **photoreal** pictures or footage;
- **cutting filmed video**: `bm` reads no video files. It can make the titles and overlays for it, as transparent WebM;
- **pages that a viewer clicks**, and animation inside a web page: `bm` writes files, not code for a browser;
- **true 3D worlds** that a camera flies through: figures and sets are drawn, with depth between layers. Solids are lit bodies, not a scene;
- **songs, crowds, splashes, barks**: the built-in sounds are simple synthesis. A brand film deserves its own music;
- **a machine without `bm`**: there is no public download yet.

## Good at

Films that a program should write, check and change again: explainers with somebody who talks, small stories, animals, moving type, charts, logos, overlays, many versions of one film, a second film with the same person. One JSON file holds all of it, the same scene gives the same pixels on the same kind of processor, and every mistake has a place and a hint.

## Measured

Agents made the same films with and without `bm`, and other agents judged them blind. **The films without `bm` were not worse.**

| Test | Result |
|---|---|
| first test, 31 December 2026: six requests | the film of an agent's own code was put first in 20 of 28 votes. With `bm` the agent took 4.3 to 5.1 minutes instead of 7.1, and wrote about a third less |
| second test, 1 January 2027: ten requests, 80 votes | own code won 52 to 28. By the rule fixed beforehand that shows no difference, but only just |

`bm` won the request with animals, and it was quicker. It lost most clearly with one character in two films. Later changes to the engine are not in these numbers. The whole report with its weaknesses: [evidence.md](https://bloodymary.dev/docs/evidence/).

## Known gaps

- `bm critique` misses faults. On planted ones it caught 26 of 57 clear faults, and said nothing about 27 of 30 clean scenes. No fault in the report does not mean a good film: look at the strips.
- Captions stand at the bottom and cannot be moved.
- `push`, `pull` and `carry` move the figure, not the thing.
- Single words of a line have no time of their own. Make one line for each thing that something waits for.
- Fonts need TrueType outlines. The built-in ones have Latin letters, no Greek, Cyrillic, Arabic or Asian ones and no emoji.
- Files for Stick Nodes have not been confirmed by its app, and no file made by StykAnimate itself has been tried.
- A scene may look different after an update of `bm`, until version 1.0. Keep the `bm` that made a film.

## Hard limits

| What | Limit |
|---|---|
| canvas | 16,384 px a side, 64 million pixels |
| frames a second | 1 to 240; GIF up to 50 |
| pictures of one scene | 268 million pixels |
| sound of one scene | an hour of stereo at 48 kHz |
| files of one scene | 1 GiB |
| actions | 60,000 ticks for an actor, 240,000 for a scene |
| bones in an IK chain | 64 |

`bm check` says when one is passed (`out_of_range`). The range of every field: [fields.md](fields.md).
