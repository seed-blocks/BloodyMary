# Make an explainer

Read this when someone should explain a topic, a how-to or a product to the viewer, with a voice and a few words on screen.

Contents: [The scene](#the-scene) · [How it works](#how-it-works) · [Change it](#change-it) · [Troubleshooting](#troubleshooting)

Write the script first and read it aloud. Spoken English runs at about 2.5 words a second, so 30 seconds hold about 65 words. Put one thought in each line.

## The scene

<!-- clip: A scientist in a white coat talks to the viewer, shakes her head and opens her arm toward the words Same moon, then Other light. -->
```json
{
  "canvas": {"width": 1920, "height": 1080, "fps": 24},
  "duration": "end.end+30",
  "place": {"name": "studio", "color": "#dfe9d8"},
  "look": "soft3d",
  "voice": {"provider": "vois", "voice": "narrators_ai_voices/morgan_vale", "engine": "fast", "language": "English"},
  "lines": [
    {"id": "ask", "start": 10, "text": "Why does the moon change its shape?", "actor": "ada"},
    {"id": "why", "gap": 14, "text": "It does not. We only see the side that the sun lights.", "actor": "ada"},
    {"id": "end", "gap": 12, "text": "The rest is still there.", "actor": "ada"}],
  "actors": [
    {"id": "ada", "cast": {"as": "scientist", "seed": 4},
     "keys": [{"t": 0, "face": {"joy": 0.3}, "gaze": {"camera": true}}, {"t": "end", "face": {"joy": 0.5}}],
     "actions": [{"type": "shake_head", "start": "why+4"}, {"type": "present", "start": "why+30"}]}],
  "words": [
    {"text": "Same moon", "start": "why+6", "end": "end-4", "style": "title", "color": "#1d2b26"},
    {"text": "Other light", "start": "end", "style": "title", "color": "#a3341c"}],
  "audio": {"auto": true, "music": {"mood": "calm", "volume": 0.35}}
}
```

## How it works

- **The lines set the timing.** `ask`, `why` and `end` can be used as times: `"start": "why+6"`, `"end": "end-4"`. A line without `start` follows the previous one after `gap` ticks. When the recorded voice is longer or shorter, everything shifts with it.
- **The speaker is framed automatically:** from the front, from the waist up, with room for text. Leave out `size`, `x` and `shots`.
- **Use one gesture per sentence,** on its main word. The hands also move by themselves while a line is spoken.
- **Keep on-screen `words` shorter than the speech:** two or three words. Remove the old text before the new one appears.
- **The voice:** `bm voice scene.json` records the lines with Vois Studio, once each. Until then, `check` warns with `no_voice` and line lengths are estimates, but captions and mouth movements already work. If you do not have Vois, see [sound.md](sound.md#without-vois).

## Change it

- **A list:** use `{"type": "count", "n": 3}` and one text with `\n` between the items, as in the recipe [presenter](recipes.md#presenter).
- **An object next to the speaker:** add an actor with a `prop`, or a `chart` ([guide-chart.md](guide-chart.md)).
- **Captions for phones:** `"captions": true`. They appear at the bottom and cannot be moved.
- **Another style:** `"place": {"name": "room"}`, `"look": "paper"`.

## Troubleshooting

| Problem | Fix |
|---|---|
| `text_brief`: a text disappears before it can be read | start it earlier, or use fewer words. A text needs 0.25 s plus 1 s for every 25 characters |
| the speaker stares | add `"face": {"joy": 0.3}` and `"gaze": {"camera": true}` at tick 0 |
| the hands never rest | remove gestures; the line already moves the hands |
| the video stops on the last word | `"duration": "end.end+30"` |
