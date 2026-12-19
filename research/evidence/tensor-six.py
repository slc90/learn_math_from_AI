"""Two order-six groups: matrix entries, inversion pairing, and two thresholds."""

from fractions import Fraction as F
from itertools import permutations, product


def mul(g, h):
    return tuple(g[i] for i in h)


def sign(g):
    return (-1)**sum(g[i] > g[j] for i in range(len(g)) for j in range(i + 1, len(g)))


def det(matrix):
    total = 0
    for perm in permutations(range(len(matrix))):
        term = sign(perm)
        for i, j in enumerate(perm):
            term *= matrix[i][j]
        total += term
    return total


def valuation(a, p):
    assert a != 0
    count = 0
    while a % p == 0:
        count += 1
        a //= p
    return count


def column(g):
    # g sends e_i to e_{g(i)}. In the zero-sum plane use e_0-e_2 and e_1-e_2.
    return (1, sign(g)) + tuple(int(g[j] == i) - int(g[2] == i)
                                for i in range(2) for j in range(2))


def threshold(degrees, prime):
    d = sum(t*t for t in degrees)
    loss = sum(t*t * valuation(t, prime) for t in degrees)
    return (valuation(d, prime) - F(loss, d)) / 2


def s3():
    group = list(permutations(range(3)))
    c = {g: column(g) for g in group}
    matrix = list(zip(*(c[g] for g in group)))
    det_f = det(matrix)
    assert abs(det_f) == 54
    for g, h in product(group, repeat=2):
        x, y = c[g], c[h]
        z = c[mul(g, h)]
        assert z[1] == x[1]*y[1]
        assert z[2:] == tuple(sum(x[2+2*i+a]*y[2+2*a+j] for a in range(2))
                              for i, j in product(range(2), repeat=2))
        transposed = (0, 1, 2, 4, 3, 5)
        pairing = sum(x[i]*y[j]*(1 if i < 2 else 2) for i, j in enumerate(transposed))
        assert pairing == 6 * (mul(g, h) == group[0])
        for k in group:
            # Six times the reconstructed tensor entry from the three blocks.
            w = c[k]
            triple = 1 + x[1]*y[1]*w[1] + 2*sum(
                x[2+2*i+a]*y[2+2*a+j]*w[2+2*j+i] for i, a, j in product(range(2), repeat=3))
            assert triple == 6 * (mul(mul(g, h), k) == group[0])
    print('S3: |det F| =', abs(det_f), '36 pairs and 216 triples')
    return abs(det_f)


def c6():
    # 1, w, ..., w^5 in the basis (1,w), w^2 = w - 1. No floating point.
    powers = [(1, 0)]
    for _ in range(5):
        a, b = powers[-1]
        powers.append((-b, a+b))
    for g, h in product(range(6), repeat=2):
        terms = [powers[((g+h)*r) % 6] for r in range(6)]
        assert tuple(map(sum, zip(*terms))) == (6 * ((g+h) % 6 == 0), 0)
    det_squared = (-1)**2 * 6**6  # g -> -g swaps 1,5 and 2,4.
    print('C6: (det F)^2 =', det_squared, '36 pairs')
    return det_squared


if __name__ == '__main__':
    first, second = s3(), c6()
    for p in (2, 3, 5):
        a, b = threshold((1, 1, 2), p), threshold((1,)*6, p)
        assert a == F(valuation(first, p), 6)
        assert b == F(valuation(second, p), 12)
        assert (a, b) == {2: (F(1, 6), F(1, 2)), 3: (F(1, 2), F(1, 2)), 5: (0, 0)}[p]
        print(f'p={p}: {a}, {b}')
