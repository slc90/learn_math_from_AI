"""Three sites only. Finite checks for routes/tensor.md; no asymptotic claim."""

from collections import Counter
from fractions import Fraction
from itertools import combinations_with_replacement, product
from math import prod


def rank(rows):
    basis = {}
    for row in rows:
        v = list(map(Fraction, row))
        for j in range(len(v)):
            if not v[j]:
                continue
            if j not in basis:
                basis[j] = [x / v[j] for x in v]
                break
            v = [x - v[j] * y for x, y in zip(v, basis[j])]
    return len(basis)


def path(d):
    # A, B, C see i, (i,j), j.  B may output the zero vector.
    return Counter((i, i, j) for i, j in product(range(d), repeat=2) if i == j)


def cheap(d):
    # Sort the dimensions of AB, AC, BC. Only the smallest pair matters here.
    for a, b, c in combinations_with_replacement(range(1, d*d), 3):
        if a*b*c < d*d and a*b >= d:
            yield a, b, c


def contract(r, t):
    # A sees (i,k), B sees (i,j), C sees (k,j').  AB=AC=2, BC=r.
    return [[int(j == h) * t**(2*i + k) for k, h in product(range(2), range(r))]
            for i, j in product(range(2), range(r))]


def coeff(triple):
    # Coefficients in increasing powers of t of a monic cubic.
    x, y, z = triple
    return [-x*y*z, x*y+x*z+y*z, -x-y-z, 1]


def experiment():
    for d in (2, 4):
        assert path(d) == Counter((j,)*3 for j in range(d))
        print(f'{d} labels: path product {d*d}; cheaper cut survivors: {list(cheap(d))}')
    assert not list(cheap(2)) and list(cheap(4)) == [(2, 2, 2), (2, 2, 3)]

    # A deliberately bad basis: every one of the first twelve tests fails.
    basis = [coeff(range(3*j, 3*j+3)) for j in range(4)]
    assert rank(basis) == 4
    wins = []
    for t in range(13):
        diag = [sum(c*t**j for j, c in enumerate(row)) for row in basis]
        if all(diag):
            wins.append(t)
        for r in (2, 3):
            assert rank(contract(r, t)) == r
    assert wins == [12]
    print('nonzero in all four coordinates:', wins, 'diagonal:', diag)
    # A sum of two path networks, each using only two labels.
    blocks = sum((Counter((a+u, b+u, c+u) for a, b, c in path(2))
                  for u in (0, 2)), Counter())
    assert blocks == path(4)
    assert prod((1, 4, 4)) == 16


if __name__ == '__main__':
    experiment()
