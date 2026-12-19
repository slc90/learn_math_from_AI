"""Exact finite checks: edge signs versus random sets of faces. No sampling."""

from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import prod


def boundary(corners):
    return frozenset(tuple(sorted(e)) for e in zip(corners, corners[1:] + corners[:1]))


plane = tuple(map(boundary, ('ABED', 'BCFE')))
cube = tuple(map(boundary, ('ABCD', 'EFGH', 'ABFE', 'BCGF', 'CDHG', 'DAEH')))


def direct(faces, paid):
    edges = sorted(set.union(set(), *faces))
    counts = Counter()
    for values in product((-1, 1), repeat=len(edges)):
        u = dict(zip(edges, values))
        signs = tuple(prod(u[e] for e in face) for face in faces)
        counts[signs] += 1
    weights = {row: n * 3 ** sum(row[i] > 0 for i in paid) for row, n in counts.items()}
    avg = lambda f: F(sum(f(row) * w for row, w in weights.items()), sum(weights.values()))
    a, b, ab = (avg(lambda row: prod(row[i] for i in indices))
                for indices in ((0,), (1,), (0, 1)))
    return counts, (a, b, ab, ab - a*b)


def fillings():
    # An open face may be used once or not at all. Record all possible boundaries.
    outcome = Counter()
    total = 0
    a, b = cube[:2]
    for mask in product((False, True), repeat=6):
        generated = {frozenset()}
        for take, face in zip(mask, cube):
            if take:
                generated |= {x ^ face for x in generated}
        # Each independent + constraint halves the number of allowed edge assignments.
        weight = F(2 ** sum(mask), len(generated))
        total += weight
        x, y, together = a in generated, b in generated, (a ^ b) in generated
        outcome['x'] += weight * x
        outcome['y'] += weight * y
        outcome['both'] += weight * (x and y)
        outcome['tube'] += weight * (together and not x and not y)
    assert total == 65 and outcome == dict(x=34, y=34, both=19, tube=1)
    return outcome['tube']/total, outcome['both']/total - outcome['x']*outcome['y']/total**2


if __name__ == '__main__':
    counts, flat = direct(plane, range(2))
    assert len(counts) == 4 and set(counts.values()) == {32}
    assert flat == (F(1, 2), F(1, 2), F(1, 4), 0)
    counts, solid = direct(cube, range(6))
    assert len(counts) == 32 and set(counts.values()) == {128}
    assert all(prod(row) == 1 for row in counts)
    assert solid == (F(34, 65), F(34, 65), F(20, 65), F(144, 4225))
    parts = fillings()
    assert parts == (F(1, 65), F(79, 4225)) and sum(parts) == solid[-1]
    _, open_box = direct(cube, (0, 2, 3, 4, 5))
    assert open_box == (F(1, 2), F(1, 32), F(1, 16), F(3, 64))
    for label, row in [('plane', flat), ('cube', solid), ('split', parts), ('lid only', open_box)]:
        print(label, *row)
