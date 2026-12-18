"""Exact piecewise-quadratic checks for analysis-sharp.md (Python 3, offline).

The integration uses Simpson's identity on individual quadratic pieces only.
The irrational node checks work in Q[sqrt(3)], not floating point.
"""
from fractions import Fraction as Q
from itertools import combinations


def simp(f, a, b):
    return (b - a) * (f(a) + 4 * f((a + b) / 2) + f(b)) / 6


def rise(s, w):
    if 4 * s <= w:
        return s * s / 2
    if 2 * s <= w:
        return w * w / 16 - (w / 2 - s) ** 2 / 2
    return w * w / 16


def outside(s):
    if s <= 1:
        return s * s / 2
    return 1 - max(2 - s, Q(0)) ** 2 / 2


def split_area(f, a, b, joints):
    x = [a] + sorted(set(t for t in joints if a < t < b)) + [b]
    return sum(simp(f, s, t) for s, t in zip(x, x[1:]))


def interior(m, length):
    w = min(length, Q(2))
    return 2 * split_area(lambda s: rise(s, w), Q(0), m/2, [w/4, w/2])


def check_rearrangement():
    # On a grid keep any subset of cells; compare with the cheapest ends.
    count = 0
    for unit in (Q(1, 12), Q(1, 6), Q(1, 4)):
        for k in range(1, 11):
            length = k * unit
            w = min(length, Q(2))
            inside = lambda s: rise(min(s, length - s), w)
            joints = [w/4, w/2, length/2, length-w/2, length-w/4]
            cell = [split_area(inside, i*unit, (i+1)*unit, joints) for i in range(k)]
            side = [split_area(outside, i*unit, (i+1)*unit, [Q(1), Q(2)]) for i in range(k)]
            for r in range(min(k, int(1/unit)) + 1):
                m = r*unit
                cheap = interior(m, length)
                assert cheap - m**3/32 == (m**3 - max(Q(0), 2*m-w)**3)/96
                assert (cheap == m**3/32) == (m == 0 or length == m)
                for kept in combinations(range(k), r):
                    delta = unit * sum(i >= r for i in kept)
                    assert sum(cell[i] for i in kept) >= cheap
                    assert sum(side[i] for i in kept) >= m**3/6 + m*delta**2/3
                    count += 1
    return count


def plus(*pairs):
    return tuple(map(sum, zip(*pairs)))


def scale(p, q):
    return (p[0]*q, p[1]*q)


def mul(p, q):
    a, b = p
    c, d = q
    return (a*c + 3*b*d, a*d + b*c)


def inv(p):
    a, b = p
    return scale((a, -b), Q(1)/(a*a - 3*b*b))


def check_kernel(n):
    h = inv((n-1, Q(1, 2)))
    a = mul(h, (0, Q(1, 4)))
    end = plus(a, scale(h, Q(1, 2)))
    weight = [(1, 0)] if n == 1 else [end] + [h]*(n-2) + [end]
    nodes = [plus(a, scale(h, j)) for j in range(n)]
    assert plus(*weight) == (1, 0)
    assert plus(*(mul(x, p) for x, p in zip(nodes, weight))) == (Q(1, 2), 0)
    assert scale(mul(a, a), Q(1, 2)) == scale(mul(h, h), Q(3, 32))
    # Integrate |K| on a unit interior gap, then scale by h^3.
    gap = split_area(lambda t: abs((t-Q(1, 2))**2/2-Q(1, 32)),
                     Q(0), Q(1), [Q(1, 4), Q(3, 4)])
    out = simp(lambda t: t*t/2, Q(0), Q(1))
    error = plus(scale(mul(mul(a, a), a), 2*out),
                 scale(mul(mul(h, h), h), (n-1)*gap))
    assert error == scale(inv(mul((2*n-2, 1), (2*n-2, 1))), Q(1, 8))
    if n == 1:
        assert error == (Q(1, 24), 0) and nodes == [(Q(1, 2), 0)]
    if n == 2:
        assert a == (-Q(3, 2), 1)
        assert error == (Q(7, 8), -Q(1, 2))
        assert (Q(7, 8)-Q(1, 96))**2 < Q(3, 4)


if __name__ == '__main__':
    assert __debug__, 'Run without -O'
    for n in range(1, 65):
        check_kernel(n)
    print('n=1..64: weights, moments, joins and exact L1 norm OK')
    print('kept cell patterns, including gaps > 2:', check_rearrangement())
