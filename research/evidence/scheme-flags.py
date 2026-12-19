"""Graffeo–Lella v2, Examples 3.2 and 4.6. Degree -1 tangents only, over Q."""

from fractions import Fraction
from itertools import combinations, combinations_with_replacement, product


def reduce_rows(rows):
    """Reduced row echelon basis, keyed by pivot column."""
    pivots = {}
    for row in rows:
        row = list(map(Fraction, row))
        for j, old in pivots.items():
            if row[j]:
                row = [a - row[j]*b for a, b in zip(row, old)]
        if not any(row):
            continue
        k = next(i for i, a in enumerate(row) if a)
        row = [a / row[k] for a in row]
        for j, old in pivots.items():
            if old[k]:
                pivots[j] = [a - old[k]*b for a, b in zip(old, row)]
        pivots[k] = row
    return pivots


def mon(*indices):
    return tuple(sorted(indices))


X = range(4)  # x_1,...,x_4 in the article
Q = list(combinations_with_replacement(X, 2))
C = list(combinations_with_replacement(X, 3))
# Each quadratic is a dictionary from monomials to coefficients.
H = [{mon(i, (j-1) % 4): 1, mon(j, (i-1) % 4): -1}
     for i, j in combinations(X, 2)]
H += [{mon(3, i): 1, mon(3, 2): 1} for i in (0, 1)]
pivots = reduce_rows([h.get(q, 0) for q in Q] for h in H)
free = [i for i in range(len(Q)) if i not in pivots]
assert len(pivots) == 8 and len(free) == 2
# Coordinates of each quadratic modulo H.
beta = {q: [-pivots[i][j] if i in pivots else int(i == j) for j in free]
        for i, q in enumerate(Q)}
cubics = [{mon(i, *q): a for q, a in h.items()} for i, h in product(X, H)]
assert len(reduce_rows([g.get(c, 0) for c in C] for g in cubics)) == len(C) == 20


def system(middle):
    # A = (x_3,x_4) + m^2, B = (H), M = m^2. For each map record
    # (layer, input, output coordinate), only where the output can survive.
    cols = [('A', i, 0) for i in (2, 3)]
    cols += list(product('A', Q, range(2)))
    cols += list(product('B', range(len(H)), X))
    cols += list(product('B', C, range(2)))
    if middle:
        cols += list(product('M', Q, X))
    rows = []

    def equation(terms):
        row = [0]*len(cols)
        for col, a in terms:
            row[cols.index(col)] += a
        rows.append(row)

    # phi(x_i g) = x_i phi(g). Higher products vanish by degree.
    for i, j, k in product(X, (2, 3), range(2)):
        equation([(('A', mon(i, j), k), 1), (('A', j, 0), -int(i == k))])
    for i, j, k in product(X, range(len(H)), range(2)):
        equation([(('B', mon(i, *q), k), a) for q, a in H[j].items()]
                 + [(('B', j, t), -beta[mon(i, t)][k]) for t in X])

    # Compatibility with the quotient onto the next smaller subscheme.
    target = 'M' if middle else 'A'
    for j, k in product(range(len(H)), X if middle else range(2)):
        equation([((target, q, k), a) for q, a in H[j].items()]
                 + [(('B', j, k), -1)])
    if middle:
        for q, k in product(Q, range(2)):
            equation([(('A', q, k), 1), (('M', q, k), -1)])
    rank = len(reduce_rows(rows))
    return len(rows), len(cols), rank, len(cols) - rank


for insert, expected in [(False, (96, 94, 90, 4)), (True, (132, 134, 126, 8))]:
    result = system(insert)
    print('middle:', insert, 'rows, columns, rank, nullity:', result)
    assert result == expected
