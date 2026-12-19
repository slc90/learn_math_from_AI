"""用两个整数枚举独立检查射影平面中有有理提升的点。"""

from collections import Counter
from itertools import product
from math import gcd, isqrt


def points(dim, bound):
    for p in product(range(-bound, bound + 1), repeat=dim + 1):
        if gcd(*p) == 1 and next(x for x in p if x) > 0:
            yield p


def height(p):
    return max(map(abs, p))  # 只喂本原整坐标


def lookup(bound):
    size = 0
    lifts = {}
    for x, y, z in points(2, bound):
        size += 1
        delta = y*y - 4*x*z
        if delta >= 0 and isqrt(delta)**2 == delta:
            lifts[x, y, z] = 1 if delta == 0 else 2
    return size, lifts


def sweep(bound):
    shells = [[] for _ in range(2*bound + 1)]
    for p in points(1, 2*bound):
        shells[height(p)].append(p)
    hits = Counter()
    guesses = set()
    pairs = 0
    for m in range(1, 2*bound + 1):
        for n in range(1, 2*bound//m + 1):
            for (a, b), (c, d) in product(shells[m], shells[n]):
                pairs += 1
                p = a*c, a*d + b*c, b*d
                assert gcd(*p) == 1
                assert m*n <= 2*height(p) <= 4*m*n
                x, y, z = p
                assert y*y - 4*x*z == (a*d - b*c)**2
                if next(i for i in p if i) < 0:
                    p = tuple(-i for i in p)
                if height(p) <= bound:
                    hits[p] += 1
                if m*n <= bound:
                    guesses.add(p)
    return pairs, hits, guesses


if __name__ == '__main__':
    print('B plane image branch lifts pairs false_pos false_neg')
    for B in (1, 2, 3, 4, 8, 16, 32):
        plane, exact = lookup(B)
        pairs, hits, guesses = sweep(B)
        assert hits == exact
        branch = sum(v == 1 for v in hits.values())
        assert sum(hits.values()) == 2*len(exact) - branch
        print(B, plane, len(hits), branch, sum(hits.values()), pairs,
              len(guesses - exact.keys()), len(exact.keys() - guesses))
