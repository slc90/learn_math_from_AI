"""Three-site price checks. All matrix ranks below are over the rationals."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import ceil, dist, log2, prod


def rank(rows):
    pivots = {}
    for row in rows:
        v = list(map(Q, row))
        for i in range(len(v)):
            x = v[i]  # v is the current remainder, not the original row
            if not x:
                continue
            if i not in pivots:
                pivots[i] = [y/x for y in v]
                break
            v = [y-x*z for y, z in zip(v, pivots[i])]
    return len(pivots)


def direct_splits():
    # Row = (C, A), column = B. Disjoint subsets of identity entries.
    full = (1 << 16)-1
    opt = []
    for mask in range(1 << 16):
        costs = []
        for block in (mask, full ^ mask):
            n = block.bit_count()
            nc = sum(bool(block & (15 << (4*j))) for j in range(4))
            assert n <= 4*nc
            costs.append(n*nc)  # lower bound on 2**price for this block
        assert max(costs) >= 16
        if max(costs) == 16:
            opt.append(mask)
    assert opt == sorted((15 << (4*j)) | (15 << (4*k))
                         for j, k in combinations(range(4), 2))
    print('ordered identity splits:', 2**16, 'optimal cut bounds:', len(opt))


def noisy():
    # Local dimensions A=4, B=16, C=4. For either half, A outputs i,
    # C outputs 2*t+u and the vector at B is the corresponding row of Z.
    z = [[Q(i == j) for j in range(16)] for i in range(16)]
    for i in range(3):
        z[i][i+1] -= Q(1, 2)
    z[3][0] -= 8
    z[4][4] -= Q(1, 2)
    alpha = (1-1/16)*(3-log2(1.25))/4
    assert ceil(8*alpha) == 6 and ceil(6/4) == 2
    assert rank(z) == 15
    matrices = []
    pairs = []
    for t in (0, 1):
        out = [[0]*16 for _ in range(16)]
        for i, u in product(range(4), range(2)):
            j = 2*t+u
            for k, x in enumerate(z[4*j+i]):
                out[4*j+i][k] += x
        c_rows = [[x for row in out[4*j:4*j+4] for x in row] for j in range(4)]
        pairs.append((rank(out), rank(c_rows)))
        matrices.append(out)
    assert pairs == [(7, 2), (8, 2)]
    assert all(matrices[0][i][j]+matrices[1][i][j] == z[i][j]
               for i, j in product(range(16), repeat=2))
    print('two-error ranks (B, C):', pairs, 'unrounded coefficient:', alpha)


def moving_cut():
    # All binary 2 x 4 x 2 tables.  Cut ranks are computed two ways:
    # integer elimination for the middle cut, distinct nonzero rows for
    # two-row binary matrices (different nonzero rows cannot be proportional).
    for n, w in enumerate(product(range(2), repeat=16)):
        rows = [list(w[4*i:4*i+4]) for i in range(4)]
        mid = 0
        for col in range(4):
            p = next((k for k in range(mid, 4) if rows[k][col]), None)
            if p is None:
                continue
            rows[p], rows[mid] = rows[mid], rows[p]
            for k in range(mid+1, 4):
                a, b = rows[mid][col], rows[k][col]
                rows[k] = [a*x-b*y for x, y in zip(rows[k], rows[mid])]
            mid += 1
        if n % 97 == 0:
            assert rank([w[4*i:4*i+4] for i in range(4)]) == mid
        for two in ((w[:8], w[8:]), (w[:4]+w[8:12], w[4:8]+w[12:])):
            outer = len(set(two)-{(0,)*8})
            assert mid <= 2*outer and outer <= 2*mid
    print('cut transfers on 2 x 4 x 2:', 2**16)


def heights():
    points = [(0, 0), (3, 0), (0, 4), (-3, 4)]
    exponents = [1, 2, 3]
    f = [int(dist(x, points[0])) for x in points]
    assert f == [0, 3, 4, 5] and sum(a*b for a, b in zip(f[1:], exponents)) == 26
    assert all(abs(f[i]-f[j]) <= dist(points[i], points[j])
               for i, j in combinations(range(4), 2))
    dims = [64, 2, 4, 8]
    # Move sites away from the initial cut, retaining integer ranks.
    bounds = [ceil(21/prod(dims[i] for i in range(1, 4) if f[i] <= t))
              for t in range(5)]
    assert bounds == [21, 21, 21, 11, 3]
    print('radial heights, price bound:', sum(map(log2, bounds)))
    diag = (((0, 0), (1, 1)), ((0, 1), (1, 0)))
    for a, b in product((0, 1), repeat=2):
        x, y = diag[0][a], diag[1][b]
        u, v = diag[0][1-a], diag[1][1-b]
        assert dist(x, v)+dist(y, u) == 2 < dist(x, u)+dist(y, v)


if __name__ == '__main__':
    direct_splits()
    noisy()
    moving_cut()
    heights()
