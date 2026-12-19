"""Audit three drawings. Run with plain Python, no network or input files.

D is the outside diameter, x and y are the two axial cap heights. For the
centred construction they equal the diameters of the two inserted circles.
Lengths use sun throughout. No drawing dimensions are inferred from a print.
"""
from fractions import Fraction as Q
from math import sqrt


def rule(x, gap):
    return (Q(gap) / 2) ** 2 / x


def check(D, x, y, gap):
    R = Q(D, 2)
    assert 0 < x < y < R
    top, bottom = R - x, y - R
    h = top - bottom
    # Half-chords from circle coordinates; use only their squares for now.
    P, B = R*R - top*top, R*R - bottom*bottom
    assert 0 < P < B and h > 0
    # c,d are diagonal and leg.  Their squares are A +/- 2 sqrt(P B).
    A = h*h + P + B
    product2 = A*A - 4*P*B
    assert product2 > 0 and A > 0
    # Check c*d = D*h by squaring, knowing both sides are positive.
    assert product2 == (D*h)**2
    assert 2*A - 2*D*h == gap**2 and gap > 0
    assert rule(x, gap) == y
    # Independent numerical check: join actual coordinates of the vertices.
    p, b = sqrt(P), sqrt(B)
    c, d = sqrt((p+b)**2 + h*h), sqrt((p-b)**2 + h*h)
    assert abs(c-d-gap) < 1e-12
    print(f'D={D} x={x} y={y} h={h} halves^2={P},{B} '
          f'c={c:.6f} d={d:.6f} gap={c-d:.6f}')


def displaced():
    # Keep the D=10 trapezoid. Put the lower centre at (sqrt(6), -5/2).
    R, chord, cx2, cy, r = 5, -1, 6, Q(-5, 2), Q(3, 2)
    assert cy + r == chord                 # tangent from below
    assert cx2 < R**2 - chord**2           # point on the chord segment
    assert cx2 + cy**2 == (R-r)**2 and 0 < r < R
    assert 2*r != rule(1, 4)
    print('off axis: same chords, both tangencies, lower diameter', 2*r)


if __name__ == '__main__':
    check(10, 1, 4, 4)
    check(16, 1, 4, 4)
    check(20, 1, 9, 6)
    displaced()
    # An answer, by itself, cannot test whether the diameter was copied.
    assert rule(1, 4) == 4 and rule(1, 6) == 9 != 6
    assert Q(4**2, 2) == 8 != rule(1, 4)
    print('order: halve then square = 4; square then halve = 8')
