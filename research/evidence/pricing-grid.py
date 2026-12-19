"""Eight fictitious paths: enumerate exact laws and independently check hedges."""

from fractions import Fraction as Q
from itertools import combinations, product


PATHS = list(product((1, 2), range(4)))


def row(f):
    return tuple(Q(f(x, y)) for x, y in PATHS)


R = row(lambda x, y: x == 1)
J = [row(lambda x, y: y == j) for j in range(4)]
F = row(lambda x, y: (x == 1) * (y - x))
K = row(lambda x, y: x == 1 and y in (0, 3))
D = row(lambda x, y: x == 1 and y == 3)
H = row(lambda x, y: abs(y - x))


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def vertices(equations):
    """For independent rows, a vertex is supported by some column basis."""
    n = len(equations)
    found = set()
    rank_ok = False
    for basis in combinations(range(8), n):
        mat = [[r[j] for j in basis] + [p] for r, p in equations]
        for i in range(n):
            k = next((j for j in range(i, n) if mat[j][i]), None)
            if k is None:
                break
            mat[k], mat[i] = mat[i], mat[k]
            mat[i] = [v / mat[i][i] for v in mat[i]]
            for j in range(n):
                if j != i:
                    mat[j] = [a - mat[j][i] * b for a, b in zip(mat[j], mat[i])]
        else:
            rank_ok = True
            q = [Q(0)] * 8
            for j, line in zip(basis, mat):
                q[j] = line[-1]
            assert all(dot(r, q) == p for r, p in equations)
            if min(q) >= 0:
                found.add(tuple(q))
    assert rank_ok
    return found


def laws(extra, shift=0):
    # Keep mass and first moment fixed while changing the column sums.
    cols = (6 - shift, 6 + 2 * shift, 6 - shift, 6)
    eq = [(R, Q(1, 2))] + [(j, Q(n, 24)) for j, n in zip(J, cols)]
    return vertices(eq + extra)


def interval(vs, payoff=H):
    values = [dot(payoff, q) for q in vs]
    return min(values), max(values)


def check_hedges():
    for i, (x, y) in enumerate(PATHS):
        g, r, f, k, d, h = abs(y - 2), R[i], F[i], K[i], D[i], H[i]
        u = g - r + 2 * f + 2 * J[0][i]
        l = g - r / 3 + Q(2, 3) * (f - J[1][i])
        assert g - r <= h <= g + r
        assert u - h == 2 * (d + (x == 2 and y == 0))
        assert h - l == Q(2, 3) * ((x, y) in ((1, 2), (2, 1)))
        assert (u - 2 * d) - h == 2 * (x == 2 and y == 0)
        assert h - (g - J[1][i] + f - d) == (x == 2 and y == 1)
        assert h - (g - r + 2 * d) == 2 * (x == 1 and y == 2)
        assert h == g - r + 2 * f + 2 * k - 4 * d


def main():
    for s in (1, 2, 3):
        assert Q(s - 1, 2) - max(0, s - 2) == Q(s == 2, 2)
    check_hedges()
    mart = [(F, Q(0))]
    k, d = (K, Q(1, 4)), (D, Q(1, 24))
    cases = [
        ('marginals', [], 6, (Q(1, 2), Q(3, 2))),
        ('martingale', mart, 4, (Q(2, 3), Q(1))),
        ('+K', mart + [k], 2, (Q(2, 3), Q(1))),
        ('+D', mart + [d], 2, (Q(17, 24), Q(11, 12))),
        ('+K+D', mart + [k, d], 1, (Q(5, 6), Q(5, 6))),
    ]
    for name, extra, count, expected in cases:
        vs = laws(extra)
        lo, hi = interval(vs)
        assert len(vs) == count and (lo, hi) == expected
        assert all(max(col) > 0 for col in zip(*vs))  # barycenter has full support
        for q in vs:
            if extra:
                assert dot(row(lambda x, y: (x == 2) * (y - x)), q) == 0
            assert dot(H, q) == Q(1, 2) + 2 * (q[2] + q[3])
        print(f'{name}: vertices={count}, [{lo}, {hi}]')
    assert interval(laws(mart), K) == (Q(1, 8), Q(3, 8))
    assert laws(mart + [k]) < laws(mart)  # here both cut endpoints are old vertices
    assert laws(mart + [k, d]) == {tuple(Q(v, 24) for v in (5, 3, 3, 1, 1, 3, 3, 5))}
    for j in range(13):  # include the kink s=1/12 and both end prices
        s = Q(j, 96)
        assert interval(laws(mart + [(D, s)])) == (
            max(Q(1, 2) + 2 * s, Q(3, 4) - s), 1 - 2 * s)
    for t in (0, 1, 2):
        base = laws(mart, t)
        assert all(max(col) > 0 for col in zip(*base)) and base
        exact = laws(mart + [k, d], t)
        assert len(exact) == int(t < 2)
        if exact:
            assert min(next(iter(exact))) == Q(1 - t, 24)
        print(f'shift {t}/24: base feasible, joint quote laws={len(exact)}')


if __name__ == '__main__':
    main()
