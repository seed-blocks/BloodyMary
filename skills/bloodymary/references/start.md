# Your first video

Read this before anything else: it takes you from an empty folder to a finished video in five commands.

Contents: [What `bm` is](#what-bm-is) · [Get `bm`](#get-bm) · [Make the video](#make-the-video) · [The loop](#the-loop) · [Which page to read next](#which-page-to-read-next)

## What `bm` is

`bm` (BloodyMary) turns one JSON file, the **scene**, into a finished video: MP4, transparent WebM, GIF, APNG, still images or sound. It is a single command-line program. It draws the figures, keeps their feet on the ground, syncs their mouths, moves the camera and mixes the sound. You describe what happens and when.

It is built for AI agents. Every error points to its place in the file, commands can answer in JSON, and `bm critique` reports what a viewer would notice.

To find out whether it suits a request, read [limits.md](limits.md).

## Get `bm`

```sh
# is it installed?
bm --version
# install the skill for your agents
npx skills add bloodymary.dev
```

If `bm --version` finds nothing, ask your user, then install it. On macOS 15 or newer with Apple silicon, and on Linux. For Linux put `linux-x86_64` (Intel, AMD) or `linux-arm64` in the first line:

```sh
P=macos-arm64
curl -fL https://github.com/seed-blocks/BloodyMary/releases/download/v0.2.3/bm-0.2.3-$P.tar.gz | tar xz
mkdir -p ~/.local/bin && install -m 755 bm-0.2.3-$P/bm ~/.local/bin/bm
export PATH="$HOME/.local/bin:$PATH"
```

To keep it, add the last line to `~/.zshrc` or `~/.bashrc`.

On Windows on Intel or AMD, in PowerShell:

```powershell
curl.exe -fLO https://github.com/seed-blocks/BloodyMary/releases/download/v0.2.3/bm-0.2.3-windows-x86_64.zip
Expand-Archive bm-0.2.3-windows-x86_64.zip "$env:LOCALAPPDATA\Programs\bm" -Force
$env:Path += ";$env:LOCALAPPDATA\Programs\bm"
```

To keep it, add that folder to your user `Path`. The Windows program is not signed, so Windows can warn you when you open it. If it misses `VCRUNTIME140.dll`, install the runtime of Microsoft: `winget install Microsoft.VCRedist.2015+.x64`.

On another system, for example an Intel Mac, or to change the program, build it from the public source. That needs [Blood](https://github.com/anomalyco/blood) 0.0.28. Only the systems above are tested:

```sh
git clone https://github.com/seed-blocks/BloodyMary
cd BloodyMary
blood build bmcli.main --release -o bm
mkdir -p ~/.local/bin && install -m 755 bm ~/.local/bin/bm
export PATH="$HOME/.local/bin:$PATH"
```

MP4, WebM and sounds that are not WAV need `ffmpeg`.

If that is not possible, say so and use another tool. Do not write a scene that nobody can render. You can install the skill without the program.

**Licence:** `bm` is free to use, also at work, and your videos are yours. Only a commercial application that contains or runs `bm` needs a commercial licence: see [licence.md](licence.md).

MP4, WebM and any sound file that is not WAV also need `ffmpeg` on the `PATH`. Voices need [Vois Studio](https://vois.so) and are optional. For details, see [setup.md](setup.md).

## Make the video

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

Run these commands in the same folder:

```sh
bm check scene.json                             # lists every error with its place
bm critique scene.json --full --strips look     # reports what a viewer would notice
bm render scene.json -o sheet.png --sheet 4x3   # 12 moments in one picture
bm render scene.json -o video.mp4                # the video with its sound
```

`check` answers `scene.json is ok`. Open `sheet.png` and the pictures in `look/` to see the result.

What the fields mean:

- `canvas` sets the size in pixels, and `fps` the frames per second. All times are in **ticks**; one tick is one frame. At 24 `fps`, a `duration` of 96 is four seconds.
- `place` draws the background, and `look` sets the drawing style ([studio.md](studio.md)).
- An `actor` is a person, animal or thing in the scene. `cast` says who it is, and `size` how tall in pixels. The key at `t` 0 puts it at `x` 250. It stands on the ground by itself.
- `actions` say what it does ([actions.md](actions.md)). `move` walks to `x` 820 at a natural pace. Each action starts when the previous one ends.
- `words` appear on screen from `start` on. `audio` adds footsteps and music ([sound.md](sound.md)).

Now change one thing, such as `"cast": "corgi"` or `"time": "night"`, and run the commands again. All four together take seconds.

## The loop

1. **Check** until there are no errors. Unknown fields and words are reported one at a time, all other errors together. [notes.md](notes.md) explains every code.
2. **Critique.** Fix every `fault`. A `warning` can be a choice of style, so read it and decide. Without `--full`, only the motion is checked, not the picture or the sound.
3. **Look** at the result yourself: the contact sheet, the strips in `look/`, and one full-size still for each text (`--frame 60`).
4. **Render**, and hand over the file with one line about what is not perfect.

Two or three rounds are normal. Stop when a round changes nothing a viewer would see.

You do not have to start from an empty file: `bm new presenter -o scene.json` writes one of the [recipes](recipes.md). `bm features WORD` prints the syntax and limits of any feature. Do not guess field names: unknown ones are errors.

## Which page to read next

| You want to make | Read |
|---|---|
| a character who does something, a short story | [guide-character.md](guide-character.md) |
| someone who explains something | [guide-explainer.md](guide-explainer.md) |
| a chart or a counter | [guide-chart.md](guide-chart.md) |
| a logo, a title or a promo | [guide-logo.md](guide-logo.md) |
| a fight or a chase | [guide-fight.md](guide-fight.md) |
| a figure from a picture that moves | [guide-puppet.md](guide-puppet.md) |
| voices, captions, music or sound effects | [guide-voice.md](guide-voice.md) |
| a vertical clip for Shorts, Reels or TikTok | [guide-vertical.md](guide-vertical.md) |
| something from a Pivot, Stick Nodes or StykAnimate file | [guide-import.md](guide-import.md) |
| a transparent overlay, a lower third or a loop | [recipes.md](recipes.md#lower_third), [setup.md](setup.md#output-formats) |
| water, smoke or sparks | [effects.md](effects.md) |

To look up a single field, command or error, use [fields.md](fields.md), [setup.md](setup.md#commands) and [notes.md](notes.md).
