# Evidence: does `bm` help an agent?

Measured on 31 December 2026. The owner's question was: agents can do better than this without a tool, so why would an agent use it?

**Short answer.** On looks, the owner is right more often than not: agents without `bm` made the film that the blind judges put first in 20 of 28 votes. With `bm` and its skill the same agent was quicker (4.3 and 5.1 minutes against 7.1 on the six main requests) and wrote a third less (22.0k and 23.4k output tokens against 33.2k). Both ways finished every request.

## What was run

- **Requests:** the nine in `skills/bloodymary/evals/evals.json`, word for word. Requests 1 to 6 were used to improve the skill. Requests 7 to 9 (horse, teacher, lower third) were written after that and run once, so they are the fairer test of the skill.
- **Arms:** (a) `bm` with the skill, not named in the request; (b) `bm` with `--help` and `docs/scene.md`; (c) no `bm`, free choice of code. Left to itself the agent wrote its own 2D canvas drawing and had it filmed by a script every time, except for the dog, which is a WebGL2 shader. It never chose Three.js or SVG.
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

Ada and Ben ranked the first round, three films for each request. Cyd and Dov ranked all four films of requests 1 to 6 and both films of 7 to 9.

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
- **`bm` is quicker and lighter to write**, most of all when a character returns: 2.2 and 3.8 minutes for the second video against 5.4. In (c) Nora was drawn from the waist up and slid in instead of walking, which one judge counted as a serious fault; the other judge still put that film first.
- **`bm` does not save tokens in total.** It takes more, smaller turns, and each one reads the cache again: 693k and 930k against 533k. In money it was about level: US$1.06 and 1.21 against 1.25.
- **The skill matters more than the guide.** With the guide alone `bm` took 1265k tokens and US$1.55, the most of all arms, and was hardly quicker than (c).
- **v2 of the skill is not clearly better than v1.** Cyd and Dov gave it 0.2 points more, and it took 0.8 minutes longer. The dog, explainer and Dov's second video improved; the fight took 3 minutes longer and got worse with Dov.
- **Rebuilding is no reason to choose `bm`.** The explainer rendered in 19 s with `bm` and in 28 s from (c)'s script, on a busy machine, and both came out bit for bit the same as before.

**Use `bm`** when time counts, when a character or style returns, when many versions or changes are due, and for charts, titles, overlays and explanations. **Do not use it** for one film that has to charm by its drawing.

## How it was judged, and what weakens it

- The films were re-encoded to 30 frames a second, stripped of metadata and given random letters. Four fresh agents judged them from sheets, stills, strips of consecutive frames, spectrograms, loudness and a speech recogniser, without the key. Ada and Cyd run on GPT-6.3 Astra; Ben and Dov on Claude Opus 5.6, the model that made the films.
- The author of the skill looked at the films too, but had seen run data that gave the arms away, so that opinion is not counted.
- **Nobody listened.** Voices, music and mix were judged from pictures of the sound and from transcripts.
- The starter characters of `bm` can be recognised by who knows them, so a judge may have grouped films by look.
- **Two builds of `bm`.** Runs that began before 20:15 used the build of `f797837`. At 20:15 a newer build appeared in `~/.local/bin`, which came first in the agents' shells, so most `bm` runs used that one. No run of (c) called `bm`.
- **Starter scenes help (a).** The skill brings starters for talking, type, charts, animals and fights, so only the lower third had none that fits closely. Part of the time saved is that.
- **Other folders.** The runs of (b) for promo, explainer, chart and fight listed or searched `/tmp/bmeval`, the folder above their guide, which held test files. The log shows no other run whose commands left its own folder and its own copy of the skill.
- **Load.** The Mac was busy with other work and the cells did not run at the same moment: the skill cells of the first round ran after most others. Minutes are rough; tokens are not affected.
- **Thrown away:** the first two skill cells (explainer and promo), stopped because the test program had not shown the skill to the agent, and the first seconds of round two, restarted because a line of the skill gave away the promo request.
- After the last run the skill got more changes, which no run has tested: figures from a picture, "never cut away from the action", and the advice on when not to use `bm`.

## Does the skill trigger?

`evals/triggers.json` has 20 requests, 10 that should and 10 that should not lead to the skill, with nine patterns of rival video and design skills in view. The description got 20 of 20 right, each asked once, and was not changed. This was measured with omp, not Claude Code, and with omp's setting `skillful: true`. With the owner's present setting, `skillful: false`, omp does not list the skill to the agent at all, so there it triggers never.
