"""Cross-check color selection, dyadic rescaling and the block obstruction."""

from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import factorial


def independent_bound(n, edges):
    vertices = range(n)
    degree = [sum(i in e for e in edges) for i in vertices]
    expected = sum(F(1, d + 1) for d in degree)
    assert expected >= F(n*n, n + 2*len(edges))
    return expected


def by_order(n, edges):
    total = 0
    for order in permutations(range(n)):
        # order[i] is vertex i's position. An earlier neighbor always rules i out,
        # even if that neighbor was itself ruled out by a third vertex.
        kept = set(range(n))
        for i, j in edges:
            kept.discard(i if order[i] > order[j] else j)
        assert not any(i in kept and j in kept for i, j in edges)
        total += len(kept)
    assert F(total, factorial(n)) == independent_bound(n, edges)


def small_graphs():
    n = 5
    all_edges = list(combinations(range(n), 2))
    for mask in range(1 << len(all_edges)):
        edges = {e for j, e in enumerate(all_edges) if mask & (1 << j)}
        by_order(n, edges)


def odd_diagonal():
    # The diagonal test concerns odd INTEGERS in L, not every nonzero L.
    for b in range(4):
        scale = 2**b
        for t in range(-3*scale, 3*scale + 1):
            error = F(t, scale)
            if error.denominator == 1 and error.numerator % 2:
                continue
            for g in (-16, -2, 0, 4, 10):
                diag = 1 - g - error
                assert diag.numerator % 2 and scale % diag.denominator == 0
                assert all((diag.denominator * other) % 2 == 0 for other in (-4, 0, 6))


def blocks(d, h, b):
    assert d % h == 0
    unit = F(1, 2**b)
    pairs = {(i, j) for i, j in combinations(range(d), 2) if i//h == j//h}
    errors = {(i, i, j): unit for i, j in pairs}
    energy = sum(x*x for x in errors.values())
    assert energy * 4**b == len(pairs) == d * (h-1) // 2
    best = max(sum(kept) for kept in product((0, 1), repeat=d)
               if not any(kept[i] and kept[j] and kept[k] for i, j, k in errors))
    assert independent_bound(d, pairs) == best == d//h

    # Column i of T is the new output vector at the third site for common label i.
    t = [[int(i == j) - errors.get((i, i, j), 0) for i in range(d)] for j in range(d)]
    for i, j, k in product(range(d), repeat=3):
        assert int(i == j)*t[k][i] + errors.get((i, j, k), 0) == int(i == j == k)
    for i in range(d):
        assert t[i][i] == 1 and not any(t[i][i+1:])
    print(f'd={d}, h={h}, b={b}: entries={len(errors)}, eps^2={energy/d}, keep={best}')


if __name__ == '__main__':
    odd_diagonal()
    small_graphs()
    for args in [(4, 4, 2), (8, 2, 3), (8, 4, 3), (8, 8, 3), (12, 3, 2)]:
        blocks(*args)
