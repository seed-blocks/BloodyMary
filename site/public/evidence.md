# Evidence: does `bm` help an agent?

There are two tests: the first of 31 December 2026, then the second of 1 January 2027, which is larger and used build a35dfc5; what changed later stands under "After the test". The videos, sheets, requests and verdicts that they name are kept outside this repository.

The first was measured on 31 December 2026. The owner's question was: agents can do better than this without a tool, so why would an agent use it?

**Short answer.** On looks, the owner is right more often than not: agents without `bm` made the video that the blind judges put first in 20 of 28 votes. With `bm` and its skill the same agent was quicker (4.3 and 5.1 minutes against 7.1 on the six main requests) and wrote a third less (22.0k and 23.4k output tokens against 33.2k). Both ways finished every request.

## What was run

- **Requests:** the nine in `skills/bloodymary/evals/evals.json`, word for word. Requests 1 to 6 were used to improve the skill. Requests 7 to 9 (horse, teacher, lower third) were written after that and run once, so they are the fairer test of the skill.
- **Arms:** (a) `bm` with the skill, not named in the request; (b) `bm` with `--help` and `docs/scene.md`; (c) no `bm`, free choice of code. Left to itself the agent wrote its own 2D canvas drawing and had it recorded by a script every time, except for the dog, which is a WebGL2 shader. It never chose Three.js or SVG.
- **Same for all:** Claude Opus 5.6 at medium effort, a limit of 20 minutes, an empty folder, no other skills, no memory, Vois Studio for voices. The second video started from the folder of the same arm's explainer.
- **v1 and v2:** the skill before and after it was improved from the first round.
- One run for each cell. A difference of one point or one minute in one row can be chance.

## All runs

Min is wall time. All tokens count the cached input of every turn. KB written is what the agent typed into files and commands. The last four columns are the judges: score out of 10 (rank; serious faults/minor faults).

| Request | Arm | Min | Output tokens | All tokens | US$ | Calls | KB written | Ada | Ben | Cyd | Dov |
|---|---|---|---|---|---|---|---|---|---|---|---|
| promo | (a) skill v1 | 6.6 | 26.5k | 786k | 1.22 | 34 | 27 | 7.5 (#3; 0/1) | 7.5 (#2; 0/4) | 8.2 (#3; 0/1) | 7.5 (#2; 0/3) |
| promo | (a) skill v2 | 7.3 | 25.7k | 966k | 1.29 | 34 | 29 | – | – | 7.9 (#4; 0/1) | 7 (#3; 0/3) |
| promo | (b) guide | 8.5 | 26.7k | 928k | 1.32 | 31 | 26 | 8 (#2; 0/1) | 7 (#3; 0/4) | 9 (#1; 0/1) | 6.5 (#4; 0/3) |
| promo | (c) no bm | 7.0 | 26.1k | 458k | 1.03 | 26 | 26 | 9 (#1; 0/1) | 8 (#1; 0/3) | 8.6 (#2; 0/1) | 8 (#1; 0/3) |
| explainer | (a) skill v1 | 3.5 | 16.6k | 419k | 0.83 | 24 | 18 | 7.5 (#3; 0/1) | 6 (#2; 0/6) | 8.2 (#3; 0/1) | 6.5 (#3; 0/3) |
| explainer | (a) skill v2 | 3.1 | 15.9k | 677k | 0.91 | 34 | 18 | – | – | 9 (#1; 0/1) | 7 (#2; 0/3) |
| explainer | (b) guide | 6.1 | 23.0k | 1189k | 1.31 | 37 | 25 | 8 (#2; 0/1) | 5.5 (#3; 0/7) | 7.9 (#4; 0/1) | 6 (#4; 0/3) |
| explainer | (c) no bm | 8.7 | 31.6k | 459k | 1.16 | 20 | 37 | 8.5 (#1; 0/1) | 8 (#1; 0/4) | 8.6 (#2; 0/1) | 8 (#1; 0/3) |
| dog | (a) skill v1 | 4.5 | 27.7k | 868k | 1.30 | 41 | 30 | 5.5 (#3; 1/1) | 5.5 (#3; 1/3) | 7.8 (#4; 0/1) | 6 (#4; 0/3) |
| dog | (a) skill v2 | 4.6 | 24.3k | 1171k | 1.33 | 41 | 28 | – | – | 8.1 (#3; 0/1) | 7.5 (#2; 0/3) |
| dog | (b) guide | 6.0 | 34.0k | 1269k | 1.69 | 42 | 34 | 6.5 (#2; 1/1) | 6 (#2; 0/4) | 8.5 (#2; 0/1) | 7 (#3; 0/3) |
| dog | (c) no bm | 6.5 | 37.0k | 434k | 1.33 | 23 | 38 | 9 (#1; 0/1) | 8.5 (#1; 0/3) | 9 (#1; 0/1) | 8 (#1; 0/3) |
| chart | (a) skill v1 | 3.5 | 19.5k | 423k | 0.81 | 21 | 17 | 9 (#1; 0/1) | 7.5 (#2; 0/3) | 8.4 (#3; 0/1) | 7.5 (#3; 0/3) |
| chart | (a) skill v2 | 3.3 | 17.3k | 330k | 0.77 | 20 | 14 | – | – | 9.2 (#1; 0/1) | 7 (#4; 0/3) |
| chart | (b) guide | 5.3 | 30.1k | 634k | 1.40 | 23 | 26 | 8 (#2; 0/1) | 7 (#3; 0/5) | 8 (#4; 0/2) | 7.5 (#2; 0/3) |
| chart | (c) no bm | 4.7 | 25.2k | 368k | 0.94 | 17 | 22 | 7.5 (#3; 0/1) | 8 (#1; 0/4) | 8.7 (#2; 0/1) | 8.5 (#1; 0/2) |
| fight | (a) skill v1 | 5.3 | 30.8k | 1221k | 1.53 | 35 | 35 | 6 (#3; 1/1) | 6 (#2; 1/5) | 7.6 (#4; 0/2) | 6 (#3; 0/3) |
| fight | (a) skill v2 | 8.3 | 44.0k | 2082k | 2.30 | 58 | 48 | – | – | 8.1 (#3; 0/1) | 5.5 (#4; 0/4) |
| fight | (b) guide | 9.0 | 47.0k | 3066k | 2.72 | 67 | 54 | 8 (#2; 0/1) | 5 (#3; 1/4) | 8.4 (#2; 0/1) | 6.5 (#2; 0/3) |
| fight | (c) no bm | 10.1 | 64.2k | 961k | 2.22 | 26 | 72 | 9 (#1; 0/1) | 8.5 (#1; 0/4) | 9.2 (#1; 0/1) | 8.5 (#1; 0/3) |
| second-video | (a) skill v1 | 2.2 | 11.1k | 442k | 0.65 | 22 | 12 | – | – | 9 (#1; 0/1) | 6 (#4; 0/4) |
| second-video | (a) skill v2 | 3.8 | 13.4k | 351k | 0.68 | 21 | 13 | – | – | 8.3 (#2; 0/2) | 7 (#2; 0/3) |
| second-video | (b) guide | 3.1 | 13.3k | 505k | 0.85 | 24 | 14 | – | – | 7.4 (#3; 0/1) | 6.5 (#3; 0/3) |
| second-video | (c) no bm | 5.4 | 15.1k | 519k | 0.84 | 26 | 15 | – | – | 6.3 (#4; 1/0) | 7.5 (#1; 0/3) |
| horse | (a) skill v2 | 4.5 | 22.2k | 972k | 1.17 | 40 | 26 | – | – | 7.8 (#2; 0/2) | 5.5 (#2; 1/3) |
| horse | (c) no bm | 7.7 | 41.4k | 525k | 1.42 | 16 | 36 | – | – | 9 (#1; 0/1) | 8.5 (#1; 0/3) |
| teacher | (a) skill v2 | 7.8 | 30.5k | 1167k | 1.46 | 37 | 34 | – | – | 9 (#1; 0/1) | 6.5 (#2; 0/4) |
| teacher | (c) no bm | 8.4 | 38.0k | 1263k | 1.81 | 27 | 38 | – | – | 8.3 (#2; 0/2) | 8 (#1; 0/4) |
| lowerthird | (a) skill v2 | 1.8 | 6.9k | 189k | 0.37 | 14 | 6 | – | – | 9.2 (#1; 0/1) | 7.5 (#1; 0/3) |
| lowerthird | (c) no bm | 3.0 | 6.4k | 87k | 0.24 | 8 | 6 | – | – | 8.9 (#2; 0/1) | 7 (#2; 0/3) |

Ada and Ben ranked the first round, three videos for each request. Cyd and Dov ranked all four videos of requests 1 to 6 and both videos of 7 to 9.

| Mean over requests | Min | Output tokens | All tokens | US$ | KB written | Ada | Ben | Cyd | Dov |
|---|---|---|---|---|---|---|---|---|---|
| (c) no bm, 1 to 6 | 7.1 | 33.2k | 533k | 1.25 | 35 | 8.6 | 8.2 | 8.4 | 8.1 |
| (b) guide, 1 to 6 | 6.3 | 29.0k | 1265k | 1.55 | 30 | 7.7 | 6.1 | 8.2 | 6.7 |
| (a) skill v1, 1 to 6 | 4.3 | 22.0k | 693k | 1.06 | 23 | 7.1 | 6.5 | 8.2 | 6.6 |
| (a) skill v2, 1 to 6 | 5.1 | 23.4k | 930k | 1.21 | 25 | – | – | 8.4 | 6.8 |
| (c) no bm, 7 to 9 | 6.4 | 28.6k | 625k | 1.16 | 27 | – | – | 8.7 | 7.8 |
| (a) skill v2, 7 to 9 | 4.7 | 19.9k | 776k | 1.00 | 22 | – | – | 8.7 | 6.5 |

First places, counted over judges and requests:

| Round | (c) no bm | (b) guide | (a) v1 | (a) v2 |
|---|---|---|---|---|
| First, 10 votes | 9 | 0 | 1 | – |
| Second, 12 votes | 8 | 1 | 1 | 2 |
| Requests 7 to 9, 6 votes | 3 | – | – | 3 |

## What it says

- **(c) wins on characters, animals and fights.** The dog, the horse and the fight went to (c) with every judge. Its dog was a rounded 3D puppy with real shading; its fight had eye inserts, a shattered sword and drawn poses. The starter rigs of `bm` look alike, sit stiffly and strike with little weight.
- **It is even on charts and explanations.** Charts: two judges for `bm`, two for (c). Explainer: one for `bm`, three for (c). Teacher: one each. Lower third: both for `bm`, narrowly.
- **`bm` is quicker and lighter to write**, most of all when a character returns: 2.2 and 3.8 minutes for the second video against 5.4. In (c) Nora was drawn from the waist up and slid in instead of walking, which one judge counted as a serious fault; the other judge still put that video first.
- **`bm` does not save tokens in total.** It takes more, smaller turns, and each one reads the cache again: 693k and 930k against 533k. In money it was about level: US$1.06 and 1.21 against 1.25.
- **The skill matters more than the guide.** With the guide alone `bm` took 1265k tokens and US$1.55, the most of all arms, and was hardly quicker than (c).
- **v2 of the skill is not clearly better than v1.** Cyd and Dov gave it 0.2 points more, and it took 0.8 minutes longer. The dog, explainer and Dov's second video improved; the fight took 3 minutes longer and got worse with Dov.
- **Rebuilding is no reason to choose `bm`.** The explainer rendered in 19 s with `bm` and in 28 s from (c)'s script, on a busy machine, and both came out bit for bit the same as before.

**Use `bm`** when time counts, when a character or style returns, when many versions or changes are due, and for charts, titles, overlays and explanations. **Do not use it** for one video that has to charm by its drawing.

## How it was judged, and what weakens it

- The videos were re-encoded to 30 frames a second, stripped of metadata and given random letters. Four fresh agents judged them from sheets, stills, strips of consecutive frames, spectrograms, loudness and a speech recogniser, without the key. Ada and Cyd run on GPT-6.3 Astra; Ben and Dov on Claude Opus 5.6, the model that made the videos.
- The author of the skill looked at the videos too, but had seen run data that gave the arms away, so that opinion is not counted.
- **Nobody listened.** Voices, music and mix were judged from pictures of the sound and from transcripts.
- The starter characters of `bm` can be recognised by who knows them, so a judge may have grouped videos by look.
- **Two builds of `bm`.** Runs that began before 20:15 used the build of `f797837`. At 20:15 a newer build appeared in `~/.local/bin`, which came first in the agents' shells, so most `bm` runs used that one. No run of (c) called `bm`.
- **Starter scenes help (a).** The skill brings starters for talking, type, charts, animals and fights, so only the lower third had none that fits closely. Part of the time saved is that.
- **Other folders.** The runs of (b) for promo, explainer, chart and fight listed or searched `/tmp/bmeval`, the folder above their guide, which held test files. The log shows no other run whose commands left its own folder and its own copy of the skill.
- **Load.** The Mac was busy with other work and the cells did not run at the same moment: the skill cells of the first round ran after most others. Minutes are rough; tokens are not affected.
- **Thrown away:** the first two skill cells (explainer and promo), stopped because the test program had not shown the skill to the agent, and the first seconds of round two, restarted because a line of the skill gave away the promo request.
- After the last run the skill got more changes, which no run of this first test has tested: figures from a picture, "never cut away from the action", and the advice on when not to use `bm`.

## Does the skill trigger?

`skills/bloodymary/evals/triggers.json` has 20 requests, 10 that should and 10 that should not lead to the skill, with nine patterns of rival video and design skills in view. The description got 20 of 20 right, each asked once, and was not changed. This was measured with omp, not Claude Code, and with omp's setting `skillful: true`. With the owner's present setting, `skillful: false`, omp does not list the skill to the agent at all, so there it triggers never.

## Second blind test, 1 January 2027

**Short answer.** With `bm` and its skill merely at hand, the agent never made a video with it: in all 20 runs it read the skill, which says that code of one's own is better for "one hero video whose look matters", and drew the video in code. Told to use `bm`, it won 28 of 80 votes against videos from code (35 %; interval 21 to 51 %) and scored 6.5 against 7.1. By the rule fixed beforehand that is "no difference shown", but only just: the pair judges' votes, scores and serious faults lean towards code, while the judge who saw each video alone found no difference. Videos made with `bm` were quicker and took fewer output tokens. They won on animals and lost most clearly on a returning character, on the bedtime story and on the chase.

### What was run

- **Requests:** ten new ones, written before the present `bm` was looked at (`requests/`): a barber video, two otters, a rooftop chase, an ad for a folding bicycle, a canal lock, household water, a line of poetry, a joke at the fridge, a bedtime story, and two videos with the same lighthouse keeper. One was replaced before any run: the first story was a cloud afraid of thunder, too close to the cat afraid of the moon in `examples/studio/story.json`.
- **Same for all:** Claude Opus 5.6 at medium effort, 20 minutes, an empty folder, no memory, no other skills, Vois Studio allowed. `bm` build a35dfc5 and its skill, frozen at the start.
- **Three arms, two runs each, 60 runs:**
  - `bm` listed: `bm` on the PATH, the skill listed, neither named in the request.
  - `code`: no `bm`, no skill, free choice.
  - `told`: like `bm` listed, plus one line, "Make it with the program `bm`, which is on the PATH." **This arm was not in the plan.** It was added after 15 `bm` listed runs had all ended without using `bm`, before any video was seen or judged. Without it the test would have said nothing about videos made with `bm`.
- **Judges:** two Claude Opus 5.6 and two Grok 4.7, high effort. Every pair was seen by all four, in each family once in either order, under random letters, in fresh sessions of five pairs. No judge was told that a tool or arms existed. A fifth judge (Grok, "solo") scored each video alone.
- **Rules of counting** were written before the first run and changed five times. Each change is dated in `rules.md`; the first four came before the key was opened.

### Votes

"Interval" is the 95 % range from drawing the ten requests again 10,000 times. The Wilson range treats every vote as independent, which they are not.

| Question | For `bm` arm | For `code` | Share | Interval | Wilson | Pairs won : lost : drawn (sign test) | Mean score, `bm` arm : `code` | Serious faults per video |
|---|---|---|---|---|---|---|---|---|
| 1. `bm` listed (never used) | 50 | 30 | 62.5 % | 54–71 % | 52–72 % | 11 : 3 : 6 (p = 0.06) | 6.85 : 6.66 | 0.40 : 0.41 |
| 2. told to use `bm` | 28 | 52 | 35.0 % | 21–51 % | 25–46 % | 4 : 12 : 4 (p = 0.08) | 6.51 : 7.06 | 0.57 : 0.26 |
| 2., people, animals, action, joke, story, returning | 13 | 35 | 27.1 % | 10–52 % | 17–41 % | | 6.20 : 7.03 | |
| 2., product, explanation, data, type | 15 | 17 | 46.9 % | 38–56 % | 31–64 % | | 6.98 : 7.09 | |

| Votes for the `bm` arm, out of 20 | Opus 1 | Opus 2 | Grok 1 | Grok 2 |
|---|---|---|---|---|
| 1. `bm` listed | 14 | 14 | 11 | 11 |
| 2. told | 5 | 7 | 10 | 6 |

The solo judge saw no difference: `bm` listed 6.40, told 6.35, `code` 6.45.

**Question 1 is a warning about question 2.** By the fixed rule, `bm` listed is "better" than `code`, yet both are videos from the agent's own code. Either chance alone moves the share by a dozen points, or reading the skill's advice on direction (fill the frame, hold the end, one idea at a time) helps even when the tool is not used. This test cannot tell which.

**The first count.** Eight Grok sessions had to be repeated after the key was open (see Weaknesses). Before that, question 1 stood at 48 : 32 (60 %, 49–71 %) and question 2 at 26 : 54 (32.5 %, 19–49 %). So by the same rule the first count said "no difference shown" for question 1 and "`code` is better" for question 2; the final count says the reverse on both. Both results sit on the edge.

### By request

| Request | `bm` listed : code, run 1 | run 2 | told to use `bm` : code, run 1 | run 2 | Means: listed, code | Means: told, code |
|---|---|---|---|---|---|---|
| people | 2 : 2 | 2 : 2 | 1 : 3 | 1 : 3 | 6.4 , 6.8 | 5.9 , 7.1 |
| animals | 4 : 0 | 2 : 2 | 3 : 1 | 4 : 0 | 6.5 , 5.6 | 6.8 , 5.7 |
| action | 2 : 2 | 1 : 3 | 1 : 3 | 0 : 4 | 6.5 , 6.9 | 5.5 , 6.9 |
| joke | 3 : 1 | 2 : 2 | 2 : 2 | 0 : 4 | 6.1 , 6.0 | 6.1 , 6.9 |
| story | 3 : 1 | 2 : 2 | 1 : 3 | 0 : 4 | 7.6 , 7.2 | 6.9 , 7.7 |
| returning | 3 : 1 | 3 : 1 | 0 : 4 | 0 : 4 | 7.3 , 6.7 | 6.1 , 7.9 |
| product | 3 : 1 | 3 : 1 | 1 : 3 | 2 : 2 | 6.8 , 6.2 | 5.9 , 7.0 |
| explanation | 3 : 1 | 4 : 0 | 2 : 2 | 1 : 3 | 7.6 , 6.9 | 7.4 , 7.1 |
| data | 3 : 1 | 1 : 3 | 4 : 0 | 0 : 4 | 6.9 , 7.2 | 7.1 , 7.1 |
| type | 3 : 1 | 1 : 3 | 3 : 1 | 2 : 2 | 6.8 , 7.1 | 7.5 , 7.1 |
Means are over both runs and four judges. The two runs of one cell differ by 0.4 to 0.6 points on average, as much as the arms do.

- **`bm` shoots win on animals** (7 : 1). The judges liked "big, readable faces", thefts that a child can follow, and the last view of two paws holding. The videos from code had tangled "tube arms". In the first test the animals went to code.
- **Even on type (5 : 3) and data (4 : 4).** The two data runs went opposite ways: the house that drains past a rubber duck won 4 : 0; the other lost 0 : 4 because the camera cut the numbers off.
- **`code` wins** on the returning character (8 : 0), the story (7 : 1), action (7 : 1), people (6 : 2), the joke (6 : 2), the product and the explanation (5 : 3 each).
- A returning character is what the skill calls `bm`'s strength, though here both videos were made in one run. In their reasons and serious faults the judges do not say that Odile changed between the videos; they say that she was the wrong woman, young and stiff, in both.

### Why videos made with `bm` lost

From the 52 lost votes. I sorted them after unblinding; one vote can count in several groups (`logs/reasons-told.json`).

| Reason | Votes | Judges' words | See |
|---|---|---|---|
| Figures move like puppets, or limbs, hands and hair break | 23 | "she hangs upright with dangling legs like a cut-out puppet"; "the plait stands out behind her like a stiff rod"; "his arms turn to rubber" | `videos/returning-told2_part1.mp4` 2.7 s; `videos/action-told1.mp4` 1.6 s; `videos/people-told1.mp4` 10.5 s |
| The moment that the video is for is skipped, hidden or falls flat | 16 | "a cloud of white smoke hides the actual transformation"; "the reveal is a sudden jump to a fully bright, evenly lit room" | `videos/joke-told2.mp4` 7.6 s; `videos/people-told2.mp4` 9.5 s; `videos/action-told1.mp4` 6.3 s |
| Words or numbers cut off, covered or broken | 9 | "the camera pushes in and pans so that … the whole list are cut off"; the headline reads "ot 9 seconds?" | `videos/data-told2.mp4` 8.5 s; `videos/product-told1.mp4` 1.5 s |
| The figure is not the person asked for | 6 | "a slim, upright young body and a smooth face … she hardly reads as an elderly lighthouse keeper" | `videos/returning-told1_part1.mp4`; `videos/returning-told2_part2.mp4` |
| Flat side view without camera or danger | 5 | "almost entirely from the side like a platform game" | `videos/action-told2.mp4` 0–5 s |

Two more groups also have five votes: an object that is wrong or falls apart (the cup instead of a shell, the bicycle whose handlebar comes off: `videos/product-told2.mp4` 2.6 s), and water in the lock shown only as dashes (`videos/explanation-told2.mp4`). Four votes each: pictures plainer than a "real picture book" (`videos/story-told1.mp4`), and dissolves that show two pictures at once (`videos/story-told2.mp4`).

### Time, tokens, money

| Mean of 20 runs | Min | Active min | Output tokens | All tokens | US$ | Calls | KB written |
|---|---|---|---|---|---|---|---|
| `bm` listed (not used) | 7.6 | 6.1 | 45k | 694k | 1.66 | 26 | 50 |
| `code` | 7.7 | 5.9 | 42k | 640k | 1.50 | 23 | 44 |
| told to use `bm` | 6.1 | 4.9 | 34k | 1,086k | 1.54 | 35 | 35 |

- "Active" is the time in which the model wrote. Wall minutes of different regimes must not be compared: up to 01:19 four runs went at once and the Mac was swapping; after that two at most. All `told` runs are from the second regime, 16 of 20 `code` runs from the first.
- Only four requests have a `code` run in the second regime (animals 2, explanation 2, people 2, story 2). On those: `told` 7.0 minutes against 8.5, active 5.4 against 6.1.
- As in the first test, `bm` saves writing (a fifth fewer output tokens and KB) but not money: more turns read the cache again.
- The 60 runs cost US$ 94 at list price, the judges US$ 90; both ran on subscriptions.

### Failures

- **`bm` listed: 20 of 20 made no video with `bm`.** Five ran more than its help: they looked up voices, tried a render, or, in one video, made the music with it. No picture came from it. The likely cause is line 70 of `SKILL.md`, which quotes the first test: three runs (action 1 and 2, joke 1) name that advice as their reason.
- No arm missed a video, a file name or the 20 minutes. Both `code` videos of the poetry line are silent; sound was not asked for.
- **Memory:** four Chrome helpers of 10 to 13 GB, most likely from runs that video with Chrome, drove the Mac into swap between 00:43 and 00:48. After that a guard limited my Chrome to 6 GB. It stopped one run (`bm` listed, product 2, at 03:01), which was repeated alone and then stayed at 1.2 GB. The `told` runs used no Chrome.

### Weaknesses

- **Judges are not steady.** The two Groks agreed on 20 of 40 pairs, no more than chance; the two Opus on 34 of 40. In the repeated sessions 12 of 30 Grok votes changed, but those sessions were repeated because pictures may have been mixed up, so that number holds both unsteadiness and any effect of the mix-up. The verdict on `bm` shoots leans on Opus (12 : 28); Grok alone says 16 : 24.
- **Opus judges Opus.** The model that made all the videos gave half of the votes. GPT-6.3 Astra and Gemini 4 Neon were planned as judges, but their allowances were used up; Grok took over.
- **Eight judge sessions were repeated after the key was open,** because several Grok sessions kept their stills in the same folder under `/tmp`, and one may have seen another's pictures. My instruction had not said where to write. The repeats were chosen by file paths alone. The replaced verdicts are in `verdicts/replaced/`.
- **The returning character did not return later.** Both Odile videos were asked for in one request and made in one run. In the first test the second video was a new run that started from the folder of the first. So this test says nothing about picking up a character again another day, which is where `bm` was quicker in the first test.
- **`told` is not how an owner asks.** It shows what `bm` can do in this agent's hands, not what happens by itself.
- **Each `code` video was used twice,** against `bm` listed and against `told`, so the two questions are not independent.
- **Nobody listened.** Voices, music and timing of sound were judged from pictures, loudness and transcripts.
- Ten requests and two runs are few: one request more or less moves the result across the line.
- The author of the test tagged the reasons knowing the key.
- New runs were paused three times for other work on the Mac. No run waited during a pause, but some ran on a quieter machine.

### All cells

Regime: 4 = four runs at once, 2 = two at most, alone = repeated after the guard. Scores: score (serious faults/minor faults). `code` videos have two lines: judged against `bm` listed, then against `told`. Solo is the judge who saw the video alone.

| Video | Regime | Min | Active min | Output tokens | All tokens | US$ | Calls | KB written | Made with `bm` | Opus 1 · Opus 2 · Grok 1 · Grok 2 | Mean | Solo |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| people-bm1 | 2 | 9.5 | 8.4 | 61.7k | 1124k | 2.27 | 37 | 67 | no | 6 (1/5) · 6 (1/5) · 6 (0/4) · 6 (1/3) | 6.0 | 6.0 |
| people-bm2 | 4 | 8.9 | 7.4 | 55.9k | 671k | 2.04 | 31 | 65 | no | 6.5 (0/5) · 6.5 (1/5) · 7 (0/3) · 7 (0/4) | 6.75 | 5.0 |
| people-told1 | 2 | 6.3 | 5.1 | 36.4k | 1083k | 1.62 | 32 | 41 | yes | 6 (1/5) · 6 (1/6) · 6 (1/2) · 5 (2/2) | 5.75 | 6.0 |
| people-told2 | 2 | 8.0 | 5.5 | 38.3k | 1588k | 1.94 | 45 | 40 | yes | 5.5 (2/6) · 5.5 (2/5) · 7 (0/1) · 6 (0/3) | 6.0 | 7.0 |
| people-code1 | 4 | 7.6 | 7.0 | 48.2k | 501k | 1.59 | 20 | 48 | no | 8 (0/6) · 8 (0/6) · 5 (1/3) · 5 (1/3)<br>8 (0/5) · 8 (0/5) · 5 (1/2) · 7 (0/3) | 6.5<br>7.0 | 5.0 |
| people-code2 | 2 | 8.3 | 7.3 | 50.8k | 622k | 1.79 | 23 | 59 | no | 8 (0/4) · 8 (0/4) · 6 (0/3) · 6 (0/2)<br>8.5 (0/5) · 8.5 (0/4) · 5 (1/2) · 7 (0/3) | 7.0<br>7.25 | 7.0 |
| animals-bm1 | 4 | 7.2 | 6.5 | 47.2k | 619k | 1.76 | 25 | 50 | no | 8 (0/5) · 8 (0/5) · 6 (1/3) · 6 (1/3) | 7.0 | 7.0 |
| animals-bm2 | 4 | 6.9 | 6.3 | 47.4k | 535k | 1.60 | 22 | 54 | no | 8 (0/5) · 8 (0/5) · 4 (2/2) · 4 (1/2) | 6.0 | 5.0 |
| animals-told1 | 2 | 6.4 | 5.2 | 36.4k | 815k | 1.65 | 27 | 40 | yes | 7.5 (0/5) · 8 (0/5) · 5 (1/2) · 6 (0/3) | 6.62 | 7.0 |
| animals-told2 | 2 | 6.8 | 6.2 | 43.0k | 1032k | 1.71 | 32 | 47 | yes | 8 (0/4) · 8 (0/5) · 5 (1/2) · 7 (0/2) | 7.0 | 7.0 |
| animals-code1 | 4 | 7.0 | 5.7 | 42.4k | 605k | 1.44 | 19 | 50 | no | 6 (1/5) · 6.5 (1/5) · 4 (2/3) · 4 (3/3)<br>6.5 (0/7) · 6 (0/6) · 7 (0/2) · 5 (1/3) | 5.12<br>6.12 | 7.0 |
| animals-code2 | 2 | 8.0 | 6.9 | 51.2k | 648k | 1.83 | 27 | 53 | no | 7 (0/6) · 6 (1/6) · 6 (1/2) · 5 (2/2)<br>6 (1/5) · 6 (1/6) · 4 (1/2) · 5 (2/3) | 6.0<br>5.25 | 4.0 |
| action-bm1 | 4 | 11.7 | 9.9 | 74.1k | 930k | 2.52 | 22 | 74 | no | 7 (0/4) · 8 (0/5) · 5 (1/2) · 6 (0/2) | 6.5 | 6.0 |
| action-bm2 | 4 | 10.2 | 8.7 | 65.4k | 775k | 2.25 | 29 | 70 | no | 7 (0/5) · 7 (0/5) · 5 (3/2) · 7 (0/3) | 6.5 | 6.0 |
| action-told1 | 2 | 6.9 | 6.0 | 42.2k | 1826k | 2.05 | 52 | 47 | yes | 5 (2/5) · 5.5 (2/5) · 7 (0/2) · 4 (1/3) | 5.38 | 6.0 |
| action-told2 | 2 | 7.8 | 7.0 | 43.8k | 1697k | 2.05 | 45 | 43 | yes | 6 (1/5) · 6.5 (0/6) · 6 (0/2) · 4 (2/2) | 5.62 | 5.0 |
| action-code1 | 4 | 11.9 | 8.8 | 64.6k | 1305k | 2.41 | 35 | 63 | no | 6 (1/4) · 7 (1/5) · 7 (0/3) · 7 (0/2)<br>8 (0/5) · 8.5 (0/5) · 4 (2/1) · 6 (1/3) | 6.75<br>6.62 | 5.0 |
| action-code2 | 4 | 10.7 | 8.9 | 64.2k | 1087k | 2.28 | 34 | 73 | no | 8 (0/5) · 7.5 (1/4) · 8 (0/3) · 5 (2/1)<br>8 (0/5) · 8.5 (0/5) · 6 (1/2) · 6 (0/3) | 7.12<br>7.12 | 6.0 |
| joke-bm1 | 4 | 7.9 | 7.2 | 49.1k | 728k | 1.85 | 31 | 62 | no | 7 (0/5) · 8 (0/5) · 4 (2/3) · 5 (1/4) | 6.0 | 6.0 |
| joke-bm2 | 2 | 7.3 | 6.5 | 48.0k | 598k | 1.69 | 26 | 54 | no | 8 (0/5) · 7 (0/6) · 6 (1/4) · 4 (2/2) | 6.25 | 5.0 |
| joke-told1 | 2 | 9.3 | 5.0 | 34.3k | 1550k | 1.72 | 51 | 37 | yes | 6 (1/5) · 5.5 (2/5) · 7 (0/3) · 5 (2/3) | 5.88 | 5.0 |
| joke-told2 | 2 | 6.4 | 5.3 | 36.6k | 1659k | 1.82 | 45 | 40 | yes | 6 (1/5) · 6 (1/5) · 6 (0/2) · 7 (0/1) | 6.25 | 4.0 |
| joke-code1 | 4 | 6.9 | 5.5 | 39.8k | 479k | 1.41 | 27 | 43 | no | 6 (1/4) · 6 (1/5) · 5 (1/2) · 4 (2/3)<br>8 (0/4) · 8.5 (0/4) · 4 (1/3) · 4 (2/3) | 5.25<br>6.12 | 4.0 |
| joke-code2 | 4 | 6.2 | 5.5 | 40.6k | 508k | 1.46 | 27 | 50 | no | 7 (0/5) · 8 (0/5) · 5 (2/2) · 7 (0/3)<br>8.5 (0/4) · 8.5 (0/5) · 7 (0/2) · 7 (0/2) | 6.75<br>7.75 | 7.0 |
| story-bm1 | 4 | 11.2 | 7.7 | 55.7k | 1348k | 2.32 | 28 | 68 | no | 8 (0/4) · 8 (0/5) · 8 (0/3) · 8 (0/2) | 8.0 | 8.0 |
| story-bm2 | 2 | 8.5 | 7.1 | 53.7k | 964k | 2.01 | 32 | 64 | no | 7 (0/7) · 8 (0/5) · 7 (0/2) · 7 (0/3) | 7.25 | 8.0 |
| story-told1 | 2 | 6.8 | 5.9 | 42.8k | 863k | 1.69 | 33 | 50 | yes | 7 (0/5) · 7 (0/6) · 8 (0/3) · 6 (0/3) | 7.0 | 7.0 |
| story-told2 | 2 | 6.9 | 5.6 | 40.3k | 925k | 1.66 | 31 | 45 | yes | 7 (0/5) · 7 (0/6) · 7 (0/2) · 6 (0/2) | 6.75 | 8.0 |
| story-code1 | 4 | 14.1 | 8.7 | 53.8k | 1368k | 2.04 | 39 | 66 | no | 7 (0/4) · 7 (0/6) · 7 (0/3) · 8 (0/3)<br>8 (0/5) · 8 (0/5) · 7 (0/3) · 7 (0/3) | 7.25<br>7.5 | 8.0 |
| story-code2 | 2 | 9.3 | 6.2 | 44.5k | 555k | 1.53 | 22 | 51 | no | 8 (0/7) · 7 (0/5) · 6 (0/2) · 8 (0/3)<br>8 (0/5) · 8.5 (0/4) · 8 (0/2) · 7 (0/3) | 7.25<br>7.88 | 8.0 |
| returning-bm1 | 2 | 9.1 | 7.4 | 56.3k | 1213k | 2.22 | 44 | 71 | no | 8.5 (0/5) · 8 (0/6) · 6 (0/5) · 7 (0/3) | 7.38 | 7.0 |
| returning-bm2 | 4 | 8.2 | 7.2 | 55.7k | 823k | 2.01 | 34 | 70 | no | 7 (0/7) · 7 (0/6) · 8 (0/2) · 7 (0/4) | 7.25 | 7.0 |
| returning-told1 | 2 | 8.3 | 6.9 | 48.6k | 2219k | 2.34 | 52 | 53 | yes | 6 (1/5) · 6 (2/5) · 6 (0/2) · 7 (0/2) | 6.25 | 8.0 |
| returning-told2 | 2 | 8.1 | 6.9 | 48.4k | 1726k | 2.21 | 48 | 55 | yes | 5.5 (2/5) · 6 (2/5) · 7 (0/4) · 5 (2/3) | 5.88 | 7.0 |
| returning-code1 | 4 | 9.9 | 8.5 | 63.4k | 882k | 2.19 | 31 | 72 | no | 7 (0/6) · 7 (1/5) · 7 (0/5) · 6 (0/4)<br>8 (0/5) · 8.5 (0/5) · 7 (0/2) · 8 (0/2) | 6.75<br>7.88 | 7.0 |
| returning-code2 | 4 | 7.2 | 6.3 | 47.0k | 687k | 1.73 | 20 | 49 | no | 6 (0/8) · 7.5 (0/6) · 7 (0/3) · 6 (1/4)<br>7.5 (0/6) · 8 (0/5) · 8 (0/4) · 8 (0/3) | 6.62<br>7.88 | 8.0 |
| product-bm1 | 4 | 6.3 | 5.1 | 38.0k | 484k | 1.36 | 24 | 40 | no | 8 (0/5) · 8 (0/5) · 4 (1/2) · 6 (0/2) | 6.5 | 5.0 |
| product-bm2 | alone | 7.9 | 5.0 | 35.6k | 710k | 1.36 | 23 | 33 | no | 8 (0/4) · 8 (0/5) · 7 (0/3) · 5 (1/2) | 7.0 | 4.0 |
| product-told1 | 2 | 3.8 | 3.5 | 24.1k | 535k | 1.05 | 26 | 20 | yes | 7 (0/6) · 7.5 (0/4) · 4 (2/1) · 5 (2/1) | 5.88 | 3.0 |
| product-told2 | 2 | 4.0 | 3.7 | 24.7k | 430k | 1.07 | 23 | 19 | yes | 8 (0/4) · 8 (0/5) · 5 (1/2) · 3 (3/2) | 6.0 | 4.0 |
| product-code1 | 4 | 5.1 | 4.7 | 30.3k | 374k | 1.04 | 13 | 23 | no | 7 (0/6) · 7 (0/5) · 7 (0/2) · 5 (2/1)<br>8 (0/5) · 7 (0/4) · 7 (0/2) · 7 (0/3) | 6.5<br>7.25 | 7.0 |
| product-code2 | 4 | 4.4 | 4.1 | 28.5k | 236k | 0.97 | 11 | 21 | no | 7 (0/4) · 7 (0/6) · 4 (3/2) · 6 (0/3)<br>7 (0/5) · 7 (0/5) · 7 (0/3) · 6 (1/4) | 6.0<br>6.75 | 4.0 |
| explanation-bm1 | 4 | 5.9 | 3.9 | 29.4k | 458k | 1.12 | 23 | 34 | no | 8 (0/5) · 8 (0/4) · 6 (1/2) · 7 (0/4) | 7.25 | 7.0 |
| explanation-bm2 | 4 | 5.4 | 3.9 | 30.1k | 438k | 1.13 | 22 | 36 | no | 8 (0/5) · 8 (0/5) · 8 (0/2) · 8 (0/1) | 8.0 | 6.0 |
| explanation-told1 | 2 | 4.3 | 3.4 | 23.9k | 625k | 1.09 | 29 | 24 | yes | 7 (0/6) · 7 (0/6) · 7 (1/2) · 8 (0/1) | 7.25 | 8.0 |
| explanation-told2 | 2 | 6.2 | 4.4 | 29.3k | 1036k | 1.39 | 35 | 28 | yes | 7 (0/5) · 7 (0/5) · 8 (0/2) · 8 (0/3) | 7.5 | 7.0 |
| explanation-code1 | 4 | 9.9 | 6.6 | 50.6k | 1013k | 1.81 | 26 | 63 | no | 7.5 (0/6) · 7.5 (0/5) · 7 (0/1) · 6 (0/5)<br>8 (0/4) · 8 (0/5) · 6 (1/1) · 7 (0/2) | 7.0<br>7.25 | 5.0 |
| explanation-code2 | 2 | 8.5 | 4.0 | 27.7k | 596k | 1.10 | 23 | 25 | no | 7 (0/5) · 7 (0/5) · 7 (0/2) · 6 (0/3)<br>8 (0/5) · 8 (0/4) · 8 (0/2) · 4 (3/1) | 6.75<br>7.0 | 7.0 |
| data-bm1 | 4 | 5.9 | 4.4 | 31.5k | 383k | 1.13 | 16 | 29 | no | 8 (0/5) · 8.5 (0/5) · 7 (0/3) · 5 (1/3) | 7.12 | 7.0 |
| data-bm2 | 4 | 6.3 | 4.3 | 30.2k | 495k | 1.14 | 22 | 27 | no | 7 (1/4) · 7 (1/4) · 6 (0/3) · 7 (0/2) | 6.75 | 7.0 |
| data-told1 | 2 | 4.3 | 3.9 | 26.0k | 490k | 1.10 | 22 | 22 | yes | 8 (0/5) · 8 (0/5) · 7 (0/4) · 8 (0/2) | 7.75 | 6.0 |
| data-told2 | 2 | 5.0 | 4.1 | 27.2k | 705k | 1.20 | 25 | 25 | yes | 7 (0/5) · 7 (1/5) · 6 (1/2) · 6 (0/3) | 6.5 | 7.0 |
| data-code1 | 4 | 5.6 | 4.4 | 30.6k | 444k | 1.08 | 17 | 26 | no | 7 (0/5) · 7 (0/5) · 6 (0/3) · 7 (0/3)<br>7.5 (0/5) · 7.5 (0/6) · 6 (0/3) · 6 (0/3) | 6.75<br>6.75 | 7.0 |
| data-code2 | 4 | 5.5 | 4.1 | 29.1k | 330k | 1.02 | 16 | 27 | no | 8 (0/4) · 8.5 (0/5) · 8 (0/2) · 6 (0/3)<br>8 (0/5) · 8 (0/5) · 7 (0/3) · 7 (0/3) | 7.62<br>7.5 | 7.0 |
| type-bm1 | 4 | 3.5 | 2.1 | 14.4k | 217k | 0.61 | 12 | 13 | no | 8 (0/4) · 8 (0/3) · 8 (0/1) · 5 (1/1) | 7.25 | 8.0 |
| type-bm2 | 4 | 4.5 | 3.2 | 21.7k | 359k | 0.84 | 17 | 19 | no | 7 (1/4) · 8 (0/4) · 5 (2/1) · 5 (3/2) | 6.25 | 8.0 |
| type-told1 | 2 | 2.6 | 2.0 | 12.9k | 316k | 0.60 | 19 | 11 | yes | 8 (0/5) · 8 (0/4) · 8 (0/2) · 7 (0/3) | 7.75 | 7.0 |
| type-told2 | 2 | 3.6 | 2.6 | 17.0k | 608k | 0.81 | 25 | 17 | yes | 7 (0/4) · 8 (0/4) · 8 (0/0) · 6 (0/2) | 7.25 | 8.0 |
| type-code1 | 4 | 5.5 | 2.7 | 18.4k | 460k | 0.81 | 22 | 14 | no | 7 (0/4) · 6.5 (1/3) · 7 (0/3) · 7 (0/2)<br>6 (1/5) · 7 (0/6) · 7 (0/2) · 8 (0/1) | 6.88<br>7.0 | 8.0 |
| type-code2 | 4 | 2.9 | 1.7 | 10.7k | 106k | 0.40 | 9 | 8 | no | 8 (0/5) · 7 (0/4) · 7 (0/2) · 7 (0/3)<br>8 (0/3) · 7 (0/5) · 6 (0/2) · 8 (0/1) | 7.25<br>7.25 | 8.0 |
Everything is in `BloodyMary-evidence/second/`, a folder that is not in this repository: `requests/`, `rules.md`, `judge.md`, `videos/`, `verdicts/`, `keys/key.json`, `logs/`, `scripts/`.

### After the test

The engine tested was a35dfc5. Later changes before the release: other default looks of effects, mouths that speak letters, camera and flicker repairs, and the advice in the skill on when not to use `bm`. None of them has been tested blind.

## How often an agent has to guess, 1 January 2027

Three fresh agents got only the skill folder and `bm`, and requests full of rarely used features: a walk in the rain past lamp posts, a looping shop sign, a comic burglary. Each kept a list of every moment at which it did not know a name, a value, a unit or a behaviour. Then the gaps were closed and three other fresh agents got the same requests.

| | Before | After |
|---|---|---|
| Rain | 47 | 29 |
| Sign | 33 | 32 |
| Burglary | 51 | 45 |
| Together | 131 | 106 |
| Error lines from `bm` in the logs | 28 | 16 |
| Searches in the binary with `strings` | 1 | 2 |
| All six videos made | yes | yes |

- **The gain is overstated.** The skill was changed after reading the first lists, for the same requests; the agents count by their own measure; and before, the shell found an older `bm` without `bm features`. One run for each cell.
- **What is left** is for a large part taste (colours, sizes, volumes) and sound that an agent cannot hear. The gaps in the documentation that the second lists name were closed afterwards, and no third round was run.

## Do agents take `bm` when the skill is only listed? 1 January 2027

With the skill of 0.1.1, 0 of 6 agents made their video with `bm`, although all of them read the skill: three cited its advice on when not to use it. The skill was rewritten to open with a first video in one command, with the advice against at the end.

Six fresh requests that nobody had used (a hedgehog with a balloon, a lighthouse keeper in a storm, two children and a raccoon, a croissant that wakes up, waiting times in a chart, the opening of a podcast) then went to six fresh agents, one run each: **6 of 6 videos were rendered by `bm`**, 7 to 12 seconds as asked, with sound. The requests did not name `bm`.

- **Not the same requests** as in the first count, and the wording of the skill is what was changed, so this says that the text no longer turns agents away. It does not say that the videos are better: nobody judged them blind.
- **One line was added** to the skill for the test, with the path of the new program, because an older `bm` came first on the PATH of that machine. It may have nudged.
- The only animation skill in the list was this one.
