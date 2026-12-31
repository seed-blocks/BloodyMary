"""Renders the clips of clips.json with bm and packs them for the page, into site/public/media/can.

    python3 film.py              every clip whose scene changed since the last time
    python3 film.py dog cat      these, in any case

A clip takes `frames` of its `scene`, or shows the scene once for each `change` of a few fields, one stretch after the other.
Every clip gets a still. One with `options` of `bm render` is only that. One with `sound` keeps it, and one with `alpha` becomes a transparent picture that moves.
"""
import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
OUT = ROOT / "site/public/media/can"
BM = os.environ.get("BM", str(ROOT / "out/bm"))


def run(*args):
    subprocess.run([str(a) for a in args], check=True, stdout=subprocess.DEVNULL)


def put(data, pointer, value):
    *way, last = pointer.strip("/").split("/")
    for step in way:
        data = data[step]
    data[last] = value


def film(name, clip, tmp):
    scene, (w, h) = ROOT / clip["scene"], clip["size"]
    data = json.loads(scene.read_text())
    end, fps = data["duration"], data["canvas"].get("fps", 24)
    parts = []
    if "change" in clip:
        each = end // len(clip["change"])
        for i, change in enumerate(clip["change"]):
            for pointer, value in change.items():
                put(data, pointer, value)
            copy = scene.with_name(f".try_{name}_{i}.json")  # beside the scene, so that its pictures are found
            copy.write_text(json.dumps(data))
            parts.append((copy, i * each, (i + 1) * each))
    else:
        parts.append((scene, *clip.get("frames", [0, end])))
    still = tmp / f"{name}.png"
    try:
        source = next(p for p, a, b in parts if a <= clip["still"] < b)
        run(BM, "render", source, "-o", still, "--frame", clip["still"], "--size", f"{w}x{h}", *clip.get("options", []))
        run("cwebp", "-quiet", "-q", 62, "-m", 6, still, "-o", OUT / f"{name}.webp")
        if "options" in clip:
            return  # what it shows is one picture
        if clip.get("alpha"):
            run(BM, "render", scene, "-o", tmp / f"{name}_%04d.png", "--size", f"{w}x{h}")
            run("img2webp", "-loop", 0, "-lossy", "-q", 55, "-m", 4, "-d", round(2000 / fps), *sorted(tmp.glob(f"{name}_*.png"))[::2], "-o", OUT / f"{name}_moves.webp")
            return
        for i, (p, a, b) in enumerate(parts):
            run(BM, "render", p, "-o", tmp / f"{name}_{i}.mp4", "--frames", f"{a}:{b}", "--size", f"{w}x{h}", "--quality", 8, *([] if clip.get("sound") else ["--mute"]))
    finally:
        for p, _, _ in parts:
            if p != scene:
                p.unlink()
    listing = tmp / f"{name}.txt"
    listing.write_text("".join(f"file '{tmp / f'{name}_{i}.mp4'}'\n" for i in range(len(parts))))
    sound = ["-c:a", "aac", "-b:a", "80k"] if clip.get("sound") else ["-an"]
    run("ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", 0, "-i", listing, "-c:v", "libx264", "-preset", "veryslow", "-crf", clip.get("crf", 28), "-pix_fmt", "yuv420p", *sound, "-movflags", "+faststart", OUT / f"{name}.mp4")


if __name__ == "__main__":
    clips = json.loads((HERE / "clips.json").read_text())
    OUT.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as folder:
        for name, clip in clips.items():
            made = OUT / f"{name}.webp"
            if name in sys.argv[1:] or not sys.argv[1:] and (not made.exists() or made.stat().st_mtime < (ROOT / clip["scene"]).stat().st_mtime):
                print(name, flush=True)
                film(name, clip, Path(folder))
