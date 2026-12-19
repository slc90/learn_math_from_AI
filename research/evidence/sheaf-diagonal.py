"""Two-chart Laurent bases and multiplication by (v-z)^r; exact small examples."""

from fractions import Fraction
from itertools import product
from math import comb


def bases(n):
    # For n >= 0 the overlap of the two exponent rays; for n < 0 the gap.
    span = set(range(min(0, n), max(0, n)+1))
    left = {i for i in span if i >= 0}
    right = {i for i in span if i <= n}
    return sorted(left & right), sorted(span - left - right)


def matrix(r, a, b):
    # H^1 of O(a-r,b-r) -> H^1 of O(a,b), only first factor contributes H^1.
    assert a <= -2 and b >= r >= 1
    src = list(product(bases(a-r)[1], bases(b-r)[0]))
    dst = list(product(bases(a)[1], bases(b)[0]))
    mat = [[0]*len(src) for _ in dst]
    for col, (i, j) in enumerate(src):
        for k in range(r+1):
            t = (i+k, j+r-k)
            if t in dst:
                mat[dst.index(t)][col] += (-1)**k * comb(r, k)
    return mat


def rank(mat, p):
    # p=0 uses Q, otherwise p is prime. No floating-point tolerances.
    rows = [[x % p if p else Fraction(x) for x in row] for row in mat]
    n = 0
    for col in range(len(rows[0])):
        idx = next((i for i in range(n, len(rows)) if rows[i][col]), None)
        if idx is None:
            continue
        rows[n], rows[idx] = rows[idx], rows[n]
        pivot = rows[n][col]
        for i in range(n+1, len(rows)):
            c = rows[i][col]
            vals = [pivot*x - c*y for x, y in zip(rows[i], rows[n])]
            rows[i] = [x % p for x in vals] if p else vals
        n += 1
    return n


for d in range(-12, 13):
    h0, h1 = map(len, bases(d))
    assert (h0, h1) == (max(d+1, 0), max(-d-1, 0))
assert bases(-2) == ([], [-1]) and bases(-1) == ([], [])
for params in [(2, -2, 2), (5, -3, 6)]:
    m = matrix(*params)
    assert len(m) == len(m[0]) == (3 if params[0] == 2 else 14)
    ranks = {p: rank(m, p) for p in (0, 2, 3, 5, 7)}
    print(params, 'size:', len(m), 'rank by characteristic:', ranks)
    assert ranks[0] == len(m)
    if params[0] == 2:
        assert ranks[2] == 2 and ranks[3] == 3
    else:
        assert ranks == {0: 14, 2: 12, 3: 12, 5: 8, 7: 14}
        # In characteristic 5, v^5-z^5 leaves only 8 distinct unit columns (up to sign).
        nonzero = [[i for i, c in enumerate(col) if c % 5] for col in zip(*m)]
        assert sum(not rows for rows in nonzero) == 6
        assert all(len(rows) <= 1 for rows in nonzero)
        assert len({i for rows in nonzero for i in rows}) == 8
