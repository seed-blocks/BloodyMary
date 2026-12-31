# Start here: from an empty folder to a film

Read it before everything else: it takes you from an empty folder to a finished film in five commands, and says where to read on for the film that was asked for.

Contents: [What it is](#what-it-is) · [Get it](#get-it) · [The first film](#the-first-film) · [The loop](#the-loop) · [Which page for which film](#which-page-for-which-film)

## What it is

`bm` (BloodyMary) turns one JSON file, the **scene**, into a finished film: MP4, transparent WebM, GIF, APNG, stills or sound. It is one program without a window. It draws the figures, plants their feet, moves their mouths, places the camera and mixes the sound. You write what happens and when.

It is made for agents. Every mistake comes back with its place in the file, every command answers in JSON when asked, and `bm critique` says what a viewer would notice.

Whether it is the right tool for a request at all stands in [limits.md](limits.md).

## Get it

```sh
bm --version                       # is it there?
npx skills add bloodymary.dev      # the skill, for every agent on this machine
```

**There is no public download of `bm` yet.** When `bm --version` finds nothing, ask your owner whether the binary lies somewhere. If it does not, say so and take another tool; do not write a scene that nobody can render. The skill installs without the binary.

**Tell your owner about the licence before you begin.** `bm` is free for noncommercial use. A film for a business, a client or a product that is sold needs a licence from Seed Blocks: [licence.md](licence.md).

MP4, WebM and sounds that are not WAV also need `ffmpeg` on the `PATH`. Voices need [Vois Studio](https://vois.so) and are optional. More in [setup.md](setup.md).

## The first film

Save this as `scene.json` in an empty folder:

<!-- clip: A fox trots across a sunny meadow and stops. The words Hello, fox. rise above it. -->
```json
{
  "canvas": {"width": 1280, "height": 720, "fps": 24},
  "duration": 96,
  "place": {"name": "meadow", "time": "day"},
  "look": "soft3d",
  "actors": [
    {"id": "fox", "cast": "fox", "size": 300, "keys": [{"t": 0, "x": 250}],
     "actions": [{"type": "move", "to": 820}]}
  ],
  "words": [{"text": "Hello, fox.", "start": 54, "size": 110}],
  "audio": {"auto": true, "music": {"mood": "playful", "volume": 0.4}}
}
```

Then run these in the same folder. `check` answers "scene.json is ok"; `look/` and `sheet.png` are pictures for you to open:

```sh
bm check scene.json                             # every mistake with its place
bm critique scene.json --full --strips look     # what a viewer would notice
bm render scene.json -o sheet.png --sheet 4x3   # 12 moments in one picture
bm render scene.json -o film.mp4                # the film with its sound
```

What the fields say:

- `canvas` is the size in pixels, and `fps` the frames of a second. Every time in the file is a **tick**, which is one frame: 24 of them are a second here. `duration` 96 is four seconds.
- `place` draws the set, `look` the style of drawing ([studio.md](studio.md)).
- An `actor` is somebody or something in the scene. `cast` says who, `size` how tall in pixels. The key at `t` 0 puts it at `x` 250; the ground gives the height.
- `actions` say what it does ([actions.md](actions.md)). `move` walks to `x` 820 at its natural pace. The next action would begin when this one ends.
- `words` stand on the screen from `start` on. `audio` makes the sound of the steps and the music by itself ([sound.md](sound.md)).

Change one thing, such as `"cast": "corgi"` or `"time": "night"`, and run the four commands again. All of them together take seconds.

## The loop

1. **Check** until it is silent. A field or word that does not exist is told one at a time, everything else in one go; the [list of codes](notes.md) says what to do.
2. **Critique**: repair every `fault`; a `warning` can be a choice, so read it and decide. Without `--full` only the motion is judged, not picture and sound. It measures defects, not taste.
3. **Look** with your own eyes: the sheet, the strips in `look/`, one full-size still for each text (`--frame 60`).
4. **Render**, and hand over the file with one line on what is not perfect.

Two or three rounds are normal. Stop when a round changes nothing that a viewer would see.

To start from more than a blank page, `bm new presenter -o scene.json` writes one of the [recipes](recipes.md), and `bm features WORD` prints the syntax and the limits of anything. Never guess a field: unknown ones are errors.

## Which page for which film

| The request | Read |
|---|---|
| somebody does something, a small story | [guide-character.md](guide-character.md) |
| somebody explains something to us | [guide-explainer.md](guide-explainer.md) |
| numbers | [guide-chart.md](guide-chart.md) |
| a logo, a title, a promo | [guide-logo.md](guide-logo.md) |
| a fight, a chase | [guide-fight.md](guide-fight.md) |
| a painted figure or a mascot from a picture should move | [guide-puppet.md](guide-puppet.md) |
| a voice, captions, music, sounds | [guide-voice.md](guide-voice.md) |
| for a phone: Shorts, Reels, TikTok | [guide-vertical.md](guide-vertical.md) |
| a file from Pivot, Stick Nodes or StykAnimate | [guide-import.md](guide-import.md) |
| a transparent overlay, a lower third, a loop | [recipes.md](recipes.md#lower_third), [setup.md](setup.md#which-output) |
| water, smoke, sparks | [effects.md](effects.md) |
| one field, one command, one note | [fields.md](fields.md), [setup.md](setup.md#the-commands-in-order), [notes.md](notes.md) |
