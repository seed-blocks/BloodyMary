# Limits and alternatives

Read this before you choose `bm` for a request: what it does well, what it cannot do, and how it performed in tests.

Contents: [When to use another tool](#when-to-use-another-tool) · [What it does well](#what-it-does-well) · [Test results](#test-results) · [Known gaps](#known-gaps) · [Hard limits](#hard-limits)

## When to use another tool

- **Photorealistic** images or footage.
- **Video editing.** `bm` does not read video files. It can make titles and overlays for an edited video, as transparent WebM.
- **Interactive pages**, or animation inside a web page. `bm` writes files, not browser code.
- **3D worlds** that a camera flies through. Figures and backgrounds are drawn in layers with depth. Solids are lit objects, not a full 3D scene.
- **Songs, crowds, splashes or barks.** The built-in sounds are simple synthesis. A video for a brand deserves its own music.
- **A computer without `bm`.** There are downloads for macOS 15 or newer on Apple silicon, for Linux and for Windows on Intel or AMD ([start.md](start.md#get-bm)). On other systems, for example an Intel Mac, it must be built with Blood 0.0.28, and that is not tested.

## What it does well

Videos that a program should write, check and change: explainers with a speaker, short stories, animals, animated type, charts, logos, overlays, many versions of one video, and new videos with the same character. One JSON file holds the whole video. The same scene gives the same pixels on the same kind of processor. Every error has a place and a hint.

## Test results

AI agents made the same videos with and without `bm`, and other agents judged them without knowing which was which. **The videos made without `bm` were at least as good.**

| Test | Result |
|---|---|
| 31 December 2026: six requests | judges ranked the video from the agent's own code first in 20 of 28 votes. With `bm`, the agent took 4.3 to 5.1 minutes instead of 7.1 and wrote about a third less |
| 1 January 2027: ten requests, 80 votes | the agent's own code won 52 to 28. By the rule set before the test, this just misses being a significant difference |

`bm` was faster, and it won the request with animals. It lost most clearly when one character had to appear in two videos. These numbers do not include later changes to the engine. For the full report and its weaknesses, see [evidence.md](https://bloodymary.dev/docs/evidence/).

## Known gaps

- `bm critique` misses faults. In a test it found 26 of 57 clear planted faults and reported nothing on 27 of 30 clean scenes. Always look at the strips yourself.
- Captions appear at the bottom and cannot be moved.
- `push`, `pull` and `carry` move the figure, not the object.
- You cannot time single words within a line. Write one line for each thing that something else has to wait for.
- Fonts need TrueType outlines. The built-in ones cover Latin letters, but no Greek, Cyrillic, Arabic or Asian scripts and no emoji.
- Exported Stick Nodes files have not been tested in the app, and no file made by StykAnimate itself has been tried.
- Until version 1.0, a scene may look different after an update. Keep the version of `bm` that made a video.

## Hard limits

| What | Limit |
|---|---|
| canvas | 16,384 px per side, 64 million pixels |
| frames per second | 1 to 240; GIF up to 50 |
| pictures in one scene | 268 million pixels |
| sound in one scene | one hour of stereo at 48 kHz |
| files in one scene | 1 GiB |
| actions | 60,000 ticks per actor, 240,000 per scene |
| bones in an IK chain | 64 |

If you exceed one of these, `bm check` reports `out_of_range`. For the range of every field, see [fields.md](fields.md).
