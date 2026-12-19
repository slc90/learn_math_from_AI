"""Three ways to slice a three-dimensional table. Standard library only."""

from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement, permutations, product
from math import log2


def det(matrix):
    """Fraction-free elimination, with exact divisions checked."""
    a = [list(row) for row in matrix]
    sign = previous = 1
    for i in range(len(a) - 1):
        pivot = next((j for j in range(i, len(a)) if a[j][i]), None)
        if pivot is None:
            return 0
        if pivot != i:
            sign *= -1
            a[i], a[pivot] = a[pivot], a[i]
        for j in range(i + 1, len(a)):
            for k in range(i + 1, len(a)):
                value = a[i][i] * a[j][k] - a[j][i] * a[i][k]
                a[j][k], rem = divmod(value, previous)
                assert rem == 0
        previous = a[i][i]
    return sign * a[-1][-1]


def mod_two_rank(points, axis, d):
    rows = [0] * d
    for point in points:
        i, j, k = point[axis:] + point[:axis]
        rows[i] ^= 1 << (j * d + k)
    pivots = {}
    for row in rows:
        while row:
            col = row.bit_length() - 1
            if col not in pivots:
                pivots[col] = row
                break
            row ^= pivots[col]
    return len(pivots)


def wires():
    d = 64
    target = {(j, j, j) for j in range(d)}
    other = {p for j in range(1, d) for p in permutations((0, j, j))}
    assert len(other) == 3 * (d - 1) and not other & target
    for tab in (target, other):
        # Full row rank modulo 2 already implies full row rank over C.
        assert [mod_two_rank(tab, a, d) for a in range(3)] == [d] * 3

    # At most four half-units of nonzero error. Three networks must provide 60 slices.
    options = []
    for a in range(1, 101):
        for b in range(a, 101):
            for c in range(b, 100 // (a * b) + 1):
                if 3 * min(a * b, a * c, b * c) >= 60:
                    options.append((a, b, c))
    assert options == [(4, 5, 5)]
    print('three full cut ranks: 64; least dimension product passing:', options[0], log2(100))


def contraction(x):
    a, b, c = x
    return ((a, 2*c, 2*b), (2*c, b, 2*a), (2*b, 2*a, c))


PAIRS = list(combinations(range(3), 2))


def minors(basis):
    return tuple(det([basis[i], basis[j]]) for i, j in PAIRS)


def equations(uvw):
    u, v, w = uvw
    return (u*u - 4*(v-w)**2, v*v - 4*(u+w)**2, w*w - 4*(v-u)**2)


def three_colors():
    counts = [0, 0]
    for entries in product((-1, 0, 1), repeat=6):
        basis = list(zip(entries[::2], entries[1::2]))
        uvw = minors(basis)
        values = equations(uvw)
        for index, (i, j) in enumerate(PAIRS):
            (a, b), (c, d) = basis[i], basis[j]
            # X times adj(X_I) times the all-ones column, even for a singular pivot.
            x = tuple(p*(d-b) + q*(a-c) for p, q in basis)
            assert x[i] == x[j] == uvw[index]
            mat = contraction(x)
            assert det([[mat[p][q] for q in (i, j)] for p in (i, j)]) == values[index]
        counts[bool(any(uvw))] += 1
        assert any(uvw) == any(values)
    print('rank < 2 / rank 2 for 729 matrices:', counts)

    # Recover the quadratics from evaluations, not from a list of their coefficients.
    unit = [tuple(int(i == j) for i in range(3)) for j in range(3)]
    terms = list(combinations_with_replacement(range(3), 4))
    rows = []
    for monomial in terms:
        i = next(j for j in range(3) if monomial.count(j) >= 2)
        rest = list(monomial)
        rest.remove(i)
        rest.remove(i)
        row = [0] * len(terms)
        for a, b in PAIRS + [(j, j) for j in range(3)]:
            coef = equations(unit[a])[i]
            if b != a:
                together = tuple(x+y for x, y in zip(unit[a], unit[b]))
                coef = equations(together)[i] - coef - equations(unit[b])[i]
            row[terms.index(tuple(sorted(rest + [a, b])))] += coef
        assert all(coef % 2 == (j == len(rows)) for j, coef in enumerate(row))
        rows.append(row)
    assert len(rows) == 15 and det(rows) % 2 == 1
    print('degree-four equations:', len(rows), 'determinant:', det(rows))


def two_colors():
    for i, j, k in product(range(2), repeat=3):
        z = ((1, 0), (0, -4))[i][j] * (1, -F(1, 4))[k]
        g = 4 if (i, j, k) == (1, 1, 0) else 0
        l = F(1, 4) if (i, j, k) == (0, 0, 1) else 0
        assert z + g + l == (i == j == k)


if __name__ == '__main__':
    two_colors()
    three_colors()
    wires()
