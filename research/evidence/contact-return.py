"""Exact arithmetic for the rectangle and the two clocks in routes/contact.md.

Angles are measured in turns, time in multiples of pi. The proof that the
fast axis realizes the global shortest period is in research/cases/contact.md;
the iteration here only sees an orbit through the knot.
"""

from fractions import Fraction as F
from math import cos, pi, sin


def lift(vertices):
    """Integrate y dx exactly on each straight segment."""
    heights = [F(0)]
    for (x, y), (u, v) in zip(vertices, vertices[1:]):
        heights.append(heights[-1] + F(y + v, 2) * (u - x))
    return heights


def clocks(m):
    # On |w1| = |w2| = 1, the angular speeds (turns per pi) are a and b.
    a, b = F(1) / (1 + m), m / (1 + m)
    assert a + b == 1  # Hence positive return times to the knot are integers.
    u = v = F(0)
    for k in range(1, a.denominator + 1):
        u, v = (u + a) % 1, (v + b) % 1
        assert (u + v) % 1 == 0
        if k == 1:
            first = u, v
        if u == v == 0:
            break
    else:
        raise AssertionError('no return to the starting point')
    assert k == a.denominator
    assert (first == (0, 0)) == (m == 0)
    axis_period = 1 / a
    assert (axis_period > 1) == (m > 0)
    print(f'{str(m):>5}   ({first[0]}, {first[1]})   {k}   {axis_period}')


def main():
    box = [(0, 0), (2, 0), (2, 1), (0, 1), (0, 0)]
    assert lift(box) == [0, 0, 0, -2, -2]
    assert lift(box[::-1])[-1] == 2
    print('box:', *lift(box), ' reverse:', lift(box[::-1])[-1])

    # Independent check of the double point; floating samples are not a proof.
    pts = [(cos(t), sin(2*t), -2*sin(t)**3/3) for t in (pi/2, 3*pi/2)]
    assert all(abs(p) < 1e-14 for x, y, _ in pts for p in (x, y))
    gap = pts[1][2] - pts[0][2]
    assert abs(gap - 4/3) < 1e-14
    print(f'crossing: dz = {gap:.12f}')
    print('m   turns at first knot return   point period/pi   axis period/pi')
    for m in [F(1), F(1, 3), F(1, 999), F(0)]:
        clocks(m)


if __name__ == '__main__':
    main()
