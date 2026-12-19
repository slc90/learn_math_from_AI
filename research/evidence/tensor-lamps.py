"""Finite checks for the one-lamp example. No spectral point is evaluated."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from math import dist, isclose


def overlap(a, b, sign=-1):
    """x at one position; y flags are represented by two bits 10 and 01."""
    left = set(range(a+2))
    right = {0, 1} | set(range(a+2, a+b+2))
    full = Counter()
    for i, j in product(left, right):
        choices = [(1, 0, 0)]
        for z in left | right:
            flag = (2, 1)[z] if z < 2 else 0
            beta = sign if z == 1 else 1
            bit = 1 << z
            if i == j == z:
                terms = [(beta, bit, flag)]
            elif i == z and flag:
                terms = [(1, bit, 0), (1, 0, flag)]
            elif j == z and flag:
                terms = [(beta, 0, flag)]
            elif z in (i, j):
                terms = [(1, bit, 0)]
            else:
                continue
            choices = [(t*u, x | r, y | s) for t, x, y in choices for u, r, s in terms]
        for t, x, y in choices:
            full[x, y] += t
    if sign == 1:
        assert full[0, 3] == 2  # highest degree now kills all useful records
        return
    assert full[0, 3] == 0
    expected = Counter({((1 << i) | (1 << j), 0): 1 for i in left for j in right-left})
    final = Counter()
    for i in left | right:
        expected[1 << i, 2] = 1
        expected[1 << i, 1] = -1 if i in left else 1
    assert full == expected
    for (x, y), t in full.items():
        if y.bit_count() == 1:
            color = y ^ 1  # flip the auxiliary bit at the second point
            assert color in (0, 3)
            if color == 0 and x & sum(1 << i for i in left):
                t = -t
            final[x, color] += t
    assert final == {(1 << i, color): 1 for i in left | right for color in (0, 3)}


def points_minus(a, b):
    return a[0]-b[0], a[1]-b[1]


def det(a, b):
    return a[0]*b[1]-a[1]*b[0]


def hull(data):
    points = sorted(set(data))
    if len(points) <= 2:
        return tuple(points)

    def chain(seq):
        keep = []
        for p in seq:
            while len(keep) >= 2 and det(points_minus(keep[-1], keep[-2]),
                                         points_minus(p, keep[-1])) <= 0:
                keep.pop()
            keep.append(p)
        return keep[:-1]
    return tuple(chain(points)+chain(reversed(points)))


def half(poly):
    return sum(dist(x, y) for x, y in zip(poly, poly[1:]+poly[:1]))/2


def corners(poly):
    # Try every adjacent pair, not just the first admissible one.
    count = 0
    for j in range(len(poly)):
        a, b, c, d = (poly[i % len(poly)] for i in range(j-1, j+3))
        u, v, z = points_minus(b, a), points_minus(d, c), points_minus(c, b)
        if det(u, v) <= 0:
            continue
        s, t = Q(det(z, v), det(u, v)), Q(det(u, z), det(u, v))
        assert s > 0 and t > 0
        p = tuple(b[i]+s*u[i] for i in range(2))
        assert p == tuple(c[i]-t*v[i] for i in range(2)) and p not in poly
        new = hull(poly+(p,))
        assert set(new) == (set(poly)-{b, c}) | {p}
        assert len(new) == len(poly)-1
        assert isclose(half(poly)+half((b, c, p)), half(new)+dist(b, c), rel_tol=1e-12)
        count += 1
    if not count:
        assert len(poly) == 4
        a, b, c, d = poly
        assert points_minus(b, a) == points_minus(c, d)
    return count


def polynomials():
    # Work in Z[t] / (t^2 - N), multiplying pairs (constant, linear part).
    def power(k, n, sign):
        a, b = 1, 0
        for _ in range(k):
            a, b = sign*n*b, sign*a
        return a, b
    for n in range(-5, 6):
        for k in range(11):
            a, b = power(k, n, 1)
            c, d = power(k, n, -1)
            coeff = n**((k-1)//2) if k % 2 else 0
            assert (a-c, b-d) == (0, 2*coeff)
    # e0 -> e0+e1 at each position in characteristic two.
    for size in range(2, 11):
        # Expand each original row by actually applying the local maps.
        rows = {1 << i for i in range(size)}
        for i in range(size):
            bit = 1 << i
            rows ^= {mask | bit for mask in rows if not mask & bit}
        assert rows == {mask for mask in range(2**size) if mask.bit_count() % 2}
    # Direct enumeration of every sum of two simple tensors over F2 in format 2x2x2.
    simple = set()
    for vecs in product(range(4), repeat=3):
        simple.add(sum(1 << k for k in range(8)
                       if all((v >> ((k >> i) & 1)) & 1 for i, v in enumerate(vecs))))
    assert len(simple) == 28
    sums = {x ^ y for x, y in product(simple, repeat=2)}
    w = sum(1 << k for k in (1, 2, 4))
    odd = w | (1 << 7)
    assert w not in sums and odd not in sums
    assert all(any((x ^ z) in sums for z in simple) for x in (w, odd))
    assert ((1 << 7) | 1) in sums
    print('binary simple tensors including zero:', len(simple), 'sums of at most two:', len(sums))


def two_limits():
    # Both inputs can be copied inside their own intervals, even when the
    # destination is outside the interval on which their parity is recorded.
    sites = ({0, 1, 3}, {0, 1, 4})
    assert max(set.intersection(*sites)) < 2
    assert all(min(s) < 2 < max(s) for s in sites)
    tagged = {(m, n, (m + n) % 2) for m, n in product(range(2), repeat=2)}
    assert {(m, n, i, m ^ n) for m, n, i in tagged} == {(m, n, i, i) for m, n, i in tagged}

    def lamps(h):
        return ((0, h), (0, -h), (1, -h), (1, 0), (1, h))

    def coeff(row):
        return int(row.count('1') in (1, 5))

    h = Q(1, 4)
    assert len(set(lamps(0))) == 2 and half(hull(lamps(h))) == 1.5
    perm = (1, 0, 4, 3, 2)
    assert tuple(lamps(h)[i] for i in perm) == lamps(-h)
    for row in product('01', repeat=5):
        assert coeff(row) == coeff(tuple(row[i] for i in perm))
    sub = [[coeff(u+v) for v in ('100', '000', '111')] for u in ('00', '10', '11')]
    assert sub == [[1, 0, 0], [0, 1, 0], [0, 0, 1]]
    print('five lamps, merged projection:', sub)


def check():
    two_limits()
    for a, b in product(range(9), repeat=2):
        overlap(a, b)
        overlap(a, b, 1)
    print('81 joins and 81 missing-sign tests')
    sample = ((6, 0), (3, 0), (0, 4), (0, 8))
    p = (0, 0)
    assert half(sample) == 11 and half((sample[1], sample[2], p)) == 6
    assert half(hull(sample+(p,))) == 12 and dist(*sample[1:3]) == 5
    grid = list(product(range(4), repeat=2))
    polygons = {hull(pts) for k in range(4, 9) for pts in combinations(grid, k)}
    tests = [corners(p) for p in polygons if len(p) >= 4]
    assert tests.count(0) and max(tests) >= 5
    print('distinct convex hulls with 4+ vertices:', len(tests),
          'parallelograms:', tests.count(0), 'outward extensions:', sum(tests))
    polynomials()


if __name__ == '__main__':
    check()
