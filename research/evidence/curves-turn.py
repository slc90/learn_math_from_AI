"""Initial data only: polygonal checks of area and tangent turning. No flow solver."""

from fractions import Fraction
from math import atan2, cos, fsum, pi, sin, sqrt, tau


def det(u, v):
    return u[0] * v[1] - u[1] * v[0]


def area(points):
    return fsum(det(p, q) for p, q in zip(points, points[1:] + points[:1])) / 2


def turns(points):
    edges = [(x2 - x1, y2 - y1) for (x1, y1), (x2, y2) in
             zip(points, points[1:] + points[:1])]
    return fsum(atan2(det(u, v), u[0] * v[0] + u[1] * v[1])
                for u, v in zip(edges, edges[1:] + edges[:1])) / tau


def dimple(t):
    radius = 4 / 3 * (1 + cos(2 * t) / 2)
    return radius * cos(t), radius * sin(t)


def eight(t, shear=0):
    x = sin(t)
    return x, x * cos(t) + shear * (x*x + x**3)


def check():
    a, b = Fraction(2), Fraction(1)
    adot, bdot = -a / b**2, -b / a**2
    assert adot * b + a * bdot == Fraction(-5, 2) != -2
    print('ellipse ansatz: (ab)\' =', adot * b + a * bdot)
    previous = {}
    for n in (64, 256, 1024, 4096):
        print('n =', n)
        for label, f in [('circle', lambda t: (sqrt(2)*cos(t), sqrt(2)*sin(t))),
                         ('ellipse', lambda t: (2*cos(t), sin(t))),
                         ('dimple', dimple), ('eight', eight),
                         ('shear', lambda t: eight(t, 0.25))]:
            points = [f(tau * j / n) for j in range(n)]
            total, w = area(points), turns(points)
            print(f'{label:8} A = {total: .8f}  turning = {w: .5f}', end='')
            if label in ('eight', 'shear'):
                # Duplicate crossing belongs to both lobes, but is not a stop.
                right, left = area(points[:n//2+1]), area(points[n//2:] + points[:1])
                assert abs(w) < 1e-10 and abs(total) < 1e-10
                error = max(abs(right + 2/3), abs(left - 2/3))
                # Compare meshes; the coefficient of n**(-2) is not assumed known.
                if label in previous:
                    assert 15 < previous[label] / error < 17
                if n == 4096:
                    assert error < 1e-6
                previous[label] = error
                print(f'  right/left = {right:.8f}, {left:.8f}; err = {error:.9g}')
            else:
                assert abs(w - 1) < 1e-10 and abs(total - tau) < 120 / n**2
                print()


if __name__ == '__main__':
    check()
