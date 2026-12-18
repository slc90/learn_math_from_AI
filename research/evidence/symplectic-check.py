"""Our checks for the paired windows. No packages or data files needed."""
from fractions import Fraction as Q
from itertools import product
from math import asin, cos, pi, sin, sqrt


def disk_to_rectangle(x, y, a, b):
    r2 = 4*a*b/pi
    h = sqrt(r2-x*x)
    assert abs(y) < h
    return (x*h + r2*asin(x/sqrt(r2)))/(2*b), y*b/h


def boxes():
    # Width theorem, applied to boxes. The code does not prove nonsqueezing.
    for momentum, expected in [((1, 3), 4), ((3, 1), 8)]:
        windows = list(zip((1, 2), momentum))
        areas = [4*a*b for a, b in windows]
        assert areas[0]*areas[1] == 96 and min(areas) == expected
        assert (6 <= min(areas)) == (momentum == (3, 1))
        print('Momentum half-sides', momentum, 'areas', areas, 'width', min(areas))
        for a, b in windows:
            r = sqrt(4*a*b/pi)
            for i, j in product(range(-8, 9), repeat=2):
                if i*i + j*j >= 81:
                    continue
                x, y = r*i/10, r*j/10
                f = lambda x, y: disk_to_rectangle(x, y, a, b)
                u, v = f(x, y)
                assert abs(u) < a and abs(v) < b
                # Finite differences on a compact subset of the disk.
                e = 1e-5
                du = (f(x+e,y)[0] - f(x-e,y)[0])/(2*e)
                dv = (f(x,y+e)[1] - f(x,y-e)[1])/(2*e)
                assert abs(du*dv - 1) < 1e-7


def diagonal():
    # Both Young functions are Phi. Inverse of Phi* at 1/2 is Phi'(z)
    # where z*Phi'(z)-Phi(z) = 1/2. On [0,1] both inversion problems
    # have increasing left-hand sides. All bounds here are rational.
    f = lambda x: x*x*(1+(x-1)**2)
    df = lambda x: 4*x-6*x*x+4*x**3
    g = lambda x: x*df(x)-f(x)
    half = Q(1, 2)
    assert f(1) == g(1) == 1 and df(1) == 2
    a, b, z = Q(27,40), Q(73,50), Q(4,5)
    assert f(a) > half and z*b-f(z) > half
    assert 8*a*b == Q(1971,250) < Q(79,10) < 8

    def bracket(h):
        lo, hi = Q(0), Q(1)
        for _ in range(50):
            mid = (lo+hi)/2
            if h(mid) < half:
                lo = mid
            else:
                hi = mid
        assert h(lo) <= half <= h(hi)
        return lo, hi

    x0, x1 = bracket(f)
    z0, z1 = bracket(g)
    lower, upper = 8*x0*df(z0), 8*x1*df(z1)
    assert Q('7.82752402') < lower <= upper < Q('7.82752403')
    print('Axes 8, rational bound', 8*a*b, 'diagonal projection', float(upper))


def pentagon():
    # Two-dimensional vectors written as complex numbers. Use floating point
    # to spot-check the symbolic proof of the two directed lower bounds.
    v = [complex(cos(2*pi*j/5), sin(2*pi*j/5)) for j in range(5)]
    w = [-1j*x for x in v]
    dot = lambda x, y: (x*y.conjugate()).real
    h = lambda u: max(dot(u, p) for p in w)
    target = 2*sin(2*pi/5)*(1+cos(pi/5))
    area = 5*sin(2*pi/5)/2
    eps = 1e-12
    extra = w[0]+w[3]-w[4]
    assert abs(extra) < cos(pi/5)
    hits = 0
    for shift in range(5):
        delta = v[shift] - v[(shift+2) % 5]
        assert abs(h(delta)+h(-delta)-target) < eps
        for edges, prices in [((1,4,3), [w[0], w[4], w[3]]),
                              ((1,3,4), [w[0], extra, w[3]])]:
            p = [v[shift]*x for x in prices]
            sides = [(v[(i+shift)%5],v[(i+shift+1)%5]) for i in edges]
            lower = 0
            for j, (a,b) in enumerate(sides):
                n = p[j-1]-p[j]
                assert abs(dot(n,a-b)) < eps and dot(n,a) > 0
                lower += dot(n,a)
            assert abs(lower-target) < eps
            for t in product(range(11), repeat=3):
                q = [a + (b-a)*k/10 for k,(a,b) in zip(t,sides)]
                d = [q[(i+1)%3]-q[i] for i in range(3)]
                assert abs(sum(dot(x,y) for x,y in zip(d,p))-target) < eps
                assert sum(h(x) for x in d) >= target-eps
                hits += 1
    ratio = target**2/(2*area**2)
    assert abs(ratio-(3+sqrt(5))/5) < eps and hits == 13310
    print('Pentagon trial triples', hits, 'action', target, 'ratio', ratio)


if __name__ == '__main__':
    boxes()
    diagonal()
    pentagon()
