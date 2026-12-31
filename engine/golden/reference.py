#!/usr/bin/env python3
"""Prints the expected numbers of the solver, easing and camera tests, without the engine.

Every input is our own. The three-bone chains are FABRIK as Aristidou and Lasenby published it in 2011,
the eases are cubic Bezier curves solved by bisection, and the camera is a critically damped spring in
closed form. Run it with `python3 engine/golden/reference.py`; it needs nothing but Python.
"""
from math import dist, exp, hypot


def fabrik(lengths, target, side):
    """A chain that starts straight along x from the origin. Returns its joints and the passes it took."""
    n, reach = len(lengths), sum(lengths)
    far = hypot(*target)
    ux, uy = target[0] / far, target[1] / far
    # Our rule for the start: a chain on the line to its target cannot bend, so it gets a parabola of an
    # arch to the asked side, 0.08 of its length high. A chain on the other side of that line is mirrored over it first.
    joints, along = [], 0.0
    for i in range(n + 1):
        if uy == 0:
            joints.append((along, 0.32 * along * (1 - along / reach) * side))
        elif -uy * side > 0:
            joints.append((along, 0.0))
        else:
            joints.append((2 * along * ux * ux - along, 2 * along * ux * uy))
        along += lengths[i] if i < n else 0.0

    def pull(fixed, free, length):
        d = dist(fixed, free)
        return tuple(f + (p - f) * length / d for f, p in zip(fixed, free))

    for count in range(1, 49):
        joints[n] = target
        for i in range(n - 1, -1, -1):
            joints[i] = pull(joints[i + 1], joints[i], lengths[i])
        joints[0] = (0.0, 0.0)
        for i in range(n):
            joints[i + 1] = pull(joints[i], joints[i + 1], lengths[i])
        if dist(joints[n], target) <= 5e-6:
            break
    return joints, count


def bezier(x1, y1, x2, y2, t):
    def at(a, b, u):
        return 3 * (1 - u) ** 2 * u * a + 3 * (1 - u) * u * u * b + u ** 3
    low, high = 0.0, 1.0
    for _ in range(200):
        u = (low + high) / 2
        low, high = (u, high) if at(x1, x2, u) < t else (low, u)
    return at(y1, y2, low)


def gap(speed, lag, stop, t):
    """How far a critically damped spring is behind a figure that goes a step a tick for `stop` ticks.

    Each step alone leaves (1 + ws) exp(-ws) of itself after s ticks, and a spring is linear, so they add up.
    """
    w = 2 / lag
    return sum(speed * (1 + w * (t - i)) * exp(-w * (t - i)) for i in range(min(stop, t)))


if __name__ == "__main__":
    for target, side in [((30, 35), 1), ((30, 35), -1), ((36, 0), 1)]:
        joints, passes = fabrik([24, 18, 33], target, side)
        print("chain", target, side, passes, " ".join(f"({x:.6f}, {y:.6f})" for x, y in joints[1:3]))
    for name, curve, t in [("in", (.42, 0, 1, 1), .3), ("out", (0, 0, .58, 1), .8), ("inout", (.42, 0, .58, 1), .35)]:
        print("ease", name, t, f"{bezier(*curve, t):.12f}")
    for stop, t in [(60, 6), (60, 24), (60, 60), (25, 25), (25, 40), (25, 58)]:
        print("gap", stop, t, f"{gap(15, 12, stop, t):.3f}")
