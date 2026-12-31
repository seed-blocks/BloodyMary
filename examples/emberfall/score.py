#!/usr/bin/env python3
"""The score of EMBERFALL, synthesised from nothing: python3 score.py out/emberfall.wav

It is older than the `audio` of scenes, so ffmpeg joins the two afterwards. Times are the ticks of make.py.
"""
import sys
import wave

import numpy as np
from scipy.signal import butter, fftconvolve, sosfilt

SR, FPS, END = 48000, 30, 1155
RISE, DRAW, SLAM, LAND, LEAP, CUT, BURST, DAWN, SHOW = 300, 418, 532, 550, 612, 700, 806, 912, 996
N = int(END / FPS * SR)
dry, wet = np.zeros((N, 2)), np.zeros((N, 2))
rng = np.random.default_rng(5)


def at(tick): return int(tick / FPS * SR)
def secs(n): return np.arange(int(n * SR)) / SR
def note(m): return 440 * 2 ** ((m - 69) / 12)
def band(x, lo, hi): return sosfilt(butter(2, [lo, hi], "band", fs=SR, output="sos"), x)
def low(x, hz): return sosfilt(butter(2, hz, "low", fs=SR, output="sos"), x)
def high(x, hz): return sosfilt(butter(2, hz, "high", fs=SR, output="sos"), x)


def put(x, tick, gain=1.0, pan=0.0, room=.3):
    i = at(tick)
    x = x[:max(0, N - i)]
    lr = np.stack([x * np.sqrt((1 - pan) / 2), x * np.sqrt((1 + pan) / 2)], 1) * gain * 1.414
    dry[i:i + len(x)] += lr
    wet[i:i + len(x)] += lr * room


def swell(n, rise, fall):
    t = np.linspace(0, n, int(n * SR))
    return np.clip(t / rise, 0, 1) ** 1.5 * np.clip((n - t) / fall, 0, 1) ** 1.5


def pad(notes, start, end, gain, bright=900, rise=2., fall=2.):
    n = (end - start) / FPS
    t = secs(n)
    for k, m in enumerate(notes):
        for d in (-.11, .0, .12):
            f = note(m + d)
            vib = np.cumsum(2 * np.pi * f * (1 + .0016 * np.sin(2 * np.pi * 4.7 * t + k))) / SR
            x = sum(np.sin(vib * h) / h ** 1.25 for h in range(1, 9))
            put(low(x, bright) * swell(n, rise, fall)[:len(t)], start, gain / len(notes), pan=d * 5, room=.8)


def pluck(m, tick, gain=.3, pan=0., decay=.996):
    """A plucked string: noise in a loop that loses its edge."""
    p = int(SR / note(m))
    n = int(3.2 * SR)
    x = np.zeros(n)
    x[:p] = low(rng.uniform(-1, 1, p), 5000)
    for i in range(p, n, p):
        j = min(i + p, n)
        a = x[i - p:j - p]
        x[i:j] = decay * (.5 * a + .5 * np.concatenate([[x[i - p - 1] if i > p else 0], a[:-1]]))
    put(x * np.exp(-secs(3.2) * .9), tick, gain, pan, .7)


def drum(tick, gain=1., f=62, drop=70, length=1.1, pan=0., room=.35):
    t = secs(length)
    body = np.sin(2 * np.pi * (f * t + drop / 28 * (1 - np.exp(-28 * t)))) * np.exp(-t * 4.2 / length)
    skin = band(rng.normal(size=len(t)), 180, 1700) * np.exp(-t * 38)
    put(np.tanh(1.6 * (body + .35 * skin)), tick, gain, pan, room)


def boom(tick, gain, length=4.):
    t = secs(length)
    x = np.sin(2 * np.pi * (30 * t + 5 * (1 - np.exp(-9 * t)))) * np.exp(-t * 1.3) * 1.2
    x += low(rng.normal(size=len(t)), 420) * np.exp(-t * 2.2) * 2.2 + band(rng.normal(size=len(t)), 400, 5000) * np.exp(-t * 9) * .7
    put(np.tanh(x * 1.4), tick, gain, 0, .7)


def air(start, end, lo, hi, gain, rise, fall, room=.3):
    n = (end - start) / FPS
    x = band(rng.normal(size=int(n * SR)), lo, hi)
    put(x * swell(n, rise, fall)[:len(x)], start, gain, 0, room)


def whoosh(tick, length, gain, lo=300, hi=3800, pan=0.):
    t = np.linspace(0, 1, int(length * SR))
    x = rng.normal(size=len(t))
    k = np.sin(np.pi * t ** .8) ** 3
    put((band(x, lo, hi / 3) * (1 - k) + band(x, hi / 3, hi) * k) * k, tick - length * FPS / 2, gain, pan, .4)


def ring(tick, gain, f=2100, length=3.):
    t = secs(length)
    x = sum(a * np.sin(2 * np.pi * f * r * t) * np.exp(-t * d) for r, a, d in ((1, 1, 1.6), (1.503, .7, 2.2), (2.31, .5, 3), (3.07, .35, 4.2), (4.63, .2, 7)))
    put(x + high(rng.normal(size=len(t)), 5000) * np.exp(-t * 30) * .5, tick, gain, .15, .9)


# The valley: wind, a low drone, a few strings, her steps.
air(0, 480, 160, 700, .10, 2, 3)
air(0, 300, 1800, 5200, .012, 3, 3)
pad([26, 38, 45], 0, 330, .20, 420, 3, 2)
pad([57, 62, 65], 20, 300, .07, 900, 3, 2)
for tick, m in [(38, 62), (53, 69), (68, 65), (98, 67), (113, 64), (128, 62), (158, 69), (173, 70), (188, 69), (203, 65), (218, 67), (233, 62), (248, 57)]: pluck(m, tick, .30, pan=.3 * np.sin(tick))
x = 0
for k in range(1, 40):
    tick = (k * 66 - 210 % 66) / 3.3
    if tick < 285: put(band(rng.normal(size=int(.09 * SR)), 500, 3200) * np.exp(-secs(.09) * 45), tick, .045 + .05 * (tick > 150), pan=.1 * (-1) ** k)
# The titan wakes.
air(RISE - 36, DRAW + 10, 28, 120, 1.0, 1.6, .8)
pad([26, 27, 38], RISE - 20, DRAW + 6, .34, 520, 2.5, .4)
for i, tick in enumerate(np.linspace(RISE + 4, DRAW - 10, 7)): boom(tick, .16 + .05 * i, 1.8)
whoosh(RISE + 52, 1.2, .25, 100, 900)
t = secs(3)
growl = np.tanh(3 * np.sin(2 * np.pi * np.cumsum(46 + 14 * np.sin(np.pi * t / 3) + 2 * np.sin(2 * np.pi * 23 * t)) / SR)) * band(rng.normal(size=len(t)) * .5 + 1, 60, 900)
put(growl * swell(3, .5, 1.4)[:len(t)], DRAW - 62, .75, 0, .8)
# Steel.
whoosh(DRAW + 18, .35, .30, 1500, 9000)
ring(DRAW + 18, .16)
air(DRAW + 18, 508, 900, 5000, .035, .1, .5)
pad([38, 50, 57], DRAW + 20, SLAM, .16, 700, .5, .6)
for i in range(4): drum(DRAW + 32 + i * 15, .34 + .06 * i)
# The fight, at 120 beats a minute: 15 ticks a beat.
for i in range(9): drum(490 + i * 3.75, .15 + .05 * i, 90, 40, .4)
whoosh(SLAM - 5, 1.0, .5, 90, 1600)
boom(SLAM, 1.0)
beat = 547
for i in range(18):
    drum(beat + i * 3.75, .62 if i % 4 == 0 else .3 if i % 2 == 0 else .2, 62 if i % 4 == 0 else 100, 70 if i % 4 == 0 else 40, .8 if i % 4 == 0 else .35, pan=.35 * (-1) ** i)
for i, m in enumerate([38, 38, 41, 38, 43, 41, 45, 46, 50]):
    t = secs(.24)
    put(low(np.sign(np.sin(2 * np.pi * note(m) * t)) + np.sign(np.sin(2 * np.pi * note(m + .1) * t)), 900) * np.exp(-t * 9), beat + i * 7.5, .22, 0, .3)
pad([50, 57, 62, 65], LAND, LEAP + 4, .22, 1500, 1, .3)
# The leap: everything holds its breath.
whoosh(LEAP + 2, .7, .4)
pad([57, 62, 65, 69, 76], LEAP, CUT + 1, .26, 2200, 1.2, .06)
for i in range(4): drum(LEAP + 24 + i * 16, .28, 48, 30, 1.2)
air(CUT - 42, CUT, 1200, 8000, .13, 1.3, .03)
# The cut, and the silence after it.
whoosh(CUT + 1, .3, .8, 900, 12000)
ring(CUT, .34, 2600, 4)
boom(CUT + 14, .45, 2.2)
air(CUT + 20, BURST, 160, 700, .06, 1, 1)
pluck(50, 742, .3)
pluck(57, 757, .26)
# It breaks.
pad([26, 38, 45, 50, 57, 62], 756, BURST, .42, 2600, 1.6, .03)
air(762, BURST, 500, 7000, .22, 1.45, .03)
for i in range(12): drum(761 + i * 3.75, .08 + .035 * i, 75, 45, .5)
boom(BURST, 1.35, 6)
ring(BURST, .10, 1300, 5)
air(BURST, BURST + 110, 300, 3000, .16, .05, 3.2, .7)
# Morning, in the major.
pad([38, 50, 57, 62, 66], BURST + 40, DAWN + 64, .30, 1300, 2.4, 2)
pad([43, 50, 59, 62, 67], DAWN + 34, DAWN + 134, .28, 1500, 2, 2)
pad([38, 50, 57, 66, 69, 74], DAWN + 104, END, .32, 1700, 2, 2.6)
for tick, m in [(888, 62), (903, 66), (918, 69), (933, 74), (948, 73), (963, 69), (978, 67), (993, 71), (1008, 74), (1023, 78), (1038, 76), (1053, 74), (1083, 69), (1098, 74), (1113, 78)]: pluck(m, tick, .34, pan=.3 * np.sin(tick))
for tick in (DAWN, SHOW, SHOW + 60): drum(tick, .28, 52, 30, 1.8)
ring(SHOW, .035, 1568, 4)

# A hall: noise that dies away.
t = secs(3.4)
hall = np.stack([high(low(rng.normal(size=len(t)), 5200), 160) * np.exp(-t * 1.9) for _ in range(2)], 1)
hall[:int(.018 * SR)] = 0
hall /= np.sqrt((hall ** 2).sum(0))
mix = dry + .9 * np.stack([fftconvolve(wet[:, c], hall[:, c])[:N] for c in range(2)], 1)
mix = np.tanh(mix / np.percentile(np.abs(mix), 99.7) * .85) * .93
fade = int(.7 * SR)
mix[-fade:] *= np.linspace(1, 0, fade)[:, None] ** 1.5
with wave.open(sys.argv[1] if len(sys.argv) > 1 else "out/emberfall.wav", "wb") as f:
    f.setnchannels(2)
    f.setsampwidth(2)
    f.setframerate(SR)
    f.writeframes((mix * 32767).astype("<i2").tobytes())
