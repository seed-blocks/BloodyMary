"""Renders the clips of clips.json with bm and packs them for the page, into site/public/media/can.

    python3 film.py              every clip whose scene changed since the last time
    python3 film.py dog cat      these, in any case

A clip takes `frames` of its `scene`, or shows the scene once for each `change` of a few fields, one stretch after the other.
Every clip gets a still. One with `options` of `bm render` is only that. One with `sound` keeps it, and one with `alpha` becomes a transparent picture that moves.
"""
import contextlib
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


JOBS = os.environ.get("JOBS")  # how many processors to take; without it, all


def run(*args):
    if JOBS and args[:2] == (BM, "render"):
        args += ("--jobs", JOBS)
    if JOBS and args[0] == "ffmpeg":
        args = (*args[:-1], "-threads", JOBS, args[-1])
    subprocess.run([str(a) for a in args], check=True, stdout=subprocess.DEVNULL)


def put(data, pointer, value):
    *way, last = pointer.strip("/").split("/")
    for step in way:
        data = data[step]
    data[last] = value


def wall(name, clip, tmp):
    """Many of the clips at once, on one sheet: [clip, from which second, x, y, width, height], and "torn" for a patch with a torn edge."""
    (w, h), long, tiles = clip["size"], clip["seconds"], clip["tiles"]
    run("dwebp", "-quiet", OUT / "torn.webp", "-o", tmp / "torn.png")
    inputs = [x for t in tiles for x in ("-stream_loop", -1, "-i", OUT / f"{t[0]}.mp4")] + ["-loop", 1, "-i", tmp / "torn.png"]
    torn = [i for i, t in enumerate(tiles) if "torn" in t[6:]]
    steps, last = [f"color=0xfce9d4:s={w}x{h}:r=24:d={long}[p0]", f"[{len(tiles)}:v]alphaextract,split={len(torn)}{''.join(f'[a{i}]' for i in torn)}"], "p0"
    for i, (_, start, x, y, tw, th, *_) in enumerate(tiles):
        steps.append(f"[{i}:v]fps=24,trim={start}:{start + long},setpts=PTS-STARTPTS,scale={tw}:{th}:flags=lanczos{',format=rgba' if i in torn else ''}[t{i}]")
        if i in torn:
            steps.append(f"[a{i}]scale={tw}:{th}[m{i}];[t{i}][m{i}]alphamerge[t{i}m]")
        steps.append(f"[{last}][t{i}{'m' if i in torn else ''}]overlay={x}:{y}:shortest=0[p{i + 1}]")
        last = f"p{i + 1}"
    run("ffmpeg", "-v", "error", "-y", *inputs, "-filter_complex", ";".join(steps), "-map", f"[{last}]", "-t", long, "-an", "-c:v", "libx264", "-preset", "veryslow", "-crf", clip.get("crf", 30), "-pix_fmt", "yuv420p", "-movflags", "+faststart", OUT / f"{name}.mp4")
    run("ffmpeg", "-v", "error", "-y", "-ss", 1, "-i", OUT / f"{name}.mp4", "-frames:v", 1, tmp / f"{name}.png")
    run("cwebp", "-quiet", "-q", 55, "-m", 6, tmp / f"{name}.png", "-o", OUT / f"{name}.webp")


def strip(name, clip, tmp):
    """A few scenes as small stills with torn edges on one sheet: [scene, x, y] and one size for all."""
    (w, h), (tw, th) = clip["size"], clip["each"]
    run("dwebp", "-quiet", OUT / "torn.webp", "-o", tmp / "torn.png")
    parts = []
    for i, (scene, x, y) in enumerate(clip["strip"]):
        small = tmp / f"{name}_{i}.png"
        run(BM, "render", ROOT / scene, "-o", small, "--frame", clip["still"], "--size", f"{tw * 2}x{th * 2}")
        parts += ["(", small, "(", tmp / "torn.png", "-alpha", "extract", "-resize", f"{tw * 2}x{th * 2}!", ")", "-alpha", "off", "-compose", "CopyOpacity", "-composite", "-resize", "50%", ")", "-compose", "over", "-geometry", f"+{x}+{y}", "-composite"]
    run("magick", "-size", f"{w}x{h}", "xc:none", *parts, tmp / f"{name}.png")
    run("cwebp", "-quiet", "-q", 66, "-m", 6, tmp / f"{name}.png", "-o", OUT / f"{name}.webp")


def film(name, clip, tmp):
    scene, (w, h) = ROOT / clip["scene"], clip["size"]
    data = json.loads(scene.read_text())
    end, fps = data["duration"], data["canvas"].get("fps", 24)
    parts = []
    with contextlib.ExitStack() as cleanup:
        if "change" in clip:
            each = end // len(clip["change"])
            for i, change in enumerate(clip["change"]):
                for pointer, value in change.items():
                    put(data, pointer, value)
                # Beside the scene, so that its pictures are found.
                with tempfile.NamedTemporaryFile("w", dir=scene.parent, prefix=".try_", suffix=".json", delete=False) as file:
                    copy = Path(file.name)
                    cleanup.callback(copy.unlink)
                    json.dump(data, file)
                parts.append((copy, i * each, (i + 1) * each))
        else:
            parts.append((scene, *clip.get("frames", [0, end])))
        still = tmp / f"{name}.png"
        source = next(p for p, a, b in parts if a <= clip["still"] < b)
        run(BM, "render", source, "-o", still, "--frame", clip["still"], "--size", f"{w}x{h}", *clip.get("options", []))
        run("cwebp", "-quiet", "-q", 62, "-m", 6, still, "-o", OUT / f"{name}.webp")
        if "options" in clip:
            return  # what it shows is one picture
        if clip.get("alpha"):
            run(BM, "render", scene, "-o", tmp / f"{name}_%04d.png", "--size", f"{w}x{h}")
            animation = tmp / f"{name}_moves.webp"
            run("img2webp", "-loop", 0, "-lossy", "-q", 55, "-m", 4, "-d", round(2000 / fps), *sorted(tmp.glob(f"{name}_*.png"))[::2], "-o", animation)
            animation.replace(OUT / animation.name)
            return
        for i, (p, a, b) in enumerate(parts):
            run(BM, "render", p, "-o", tmp / f"{name}_{i}.mp4", "--frames", f"{a}:{b}", "--size", f"{w}x{h}", "--quality", 8, *([] if clip.get("sound") else ["--mute"]))
    listing = tmp / f"{name}.txt"
    listing.write_text("".join(f"file '{tmp / f'{name}_{i}.mp4'}'\n" for i in range(len(parts))))
    sound = ["-c:a", "aac", "-b:a", "80k"] if clip.get("sound") else ["-an"]
    video = tmp / f"{name}.mp4"
    run("ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", 0, "-i", listing, "-c:v", "libx264", "-preset", "veryslow", "-crf", clip.get("crf", 28), "-pix_fmt", "yuv420p", *sound, "-movflags", "+faststart", video)
    video.replace(OUT / video.name)


def stale(name, clip):
    poster = OUT / f"{name}.webp"
    outputs = [poster]
    if "options" not in clip:
        outputs.append(OUT / (f"{name}_moves.webp" if clip.get("alpha") else f"{name}.mp4"))
    if not all(path.is_file() for path in outputs):
        return True
    scene = ROOT / clip["scene"]
    changed = scene.stat().st_mtime_ns
    older = [path for path in outputs if path.stat().st_mtime_ns < changed]
    if not older:
        return False
    # Checkout order says nothing about the age of files committed together.
    if not (ROOT / ".git").exists():
        return True
    state = subprocess.check_output(["git", "status", "--porcelain", "--ignored", "--untracked-files=all", "--", scene, *older], cwd=ROOT)
    if state:
        return True
    # A clean scene can still have been committed without regenerating its outputs.
    for path in older:
        latest = subprocess.check_output(["git", "log", "-1", "--format=", "--name-only", "--", scene, path], cwd=ROOT, text=True)
        if path.relative_to(ROOT).as_posix() not in latest.splitlines():
            return True
    return False


if __name__ == "__main__":
    clips = json.loads((HERE / "clips.json").read_text())
    OUT.mkdir(parents=True, exist_ok=True)
    scratch = ROOT / "out"
    scratch.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(dir=scratch) as folder:
        for name, clip in clips.items():
            if "tiles" in clip:
                if not sys.argv[1:] or name in sys.argv[1:]:
                    print(name, flush=True)
                    wall(name, clip, Path(folder))
                continue
            if "strip" in clip:
                if not sys.argv[1:] or name in sys.argv[1:]:
                    print(name, flush=True)
                    strip(name, clip, Path(folder))
                continue
            if name in sys.argv[1:] or not sys.argv[1:] and stale(name, clip):
                print(name, flush=True)
                film(name, clip, Path(folder))
