"""Offline checks for the paper-grid examples only. Run with Python 3 (no -O)."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import product


def dot(a, b):
    return sum(i * j for i, j in zip(a, b))


def lines(board):
    # n=1 in Rim (2)-(3): column j uses row h + j*s; zero outside.
    return tuple(sum(board[2 * i + j] for j in range(2)
                     for i in [h + j * s] if 0 <= i < 2)
                 for s in range(2) for h in range(-s, 2))


def left(m):
    r, t, b, _, c = m
    return r - b, b, c, t - c


normal = (1, 1, -1, -1, -1)
groups = defaultdict(list)
for board in product((0, 1), repeat=4):
    a, b, c, d = board
    groups[a + b, c + d, a + c, b + d].append(board)
    m = lines(board)
    assert m == (a + b, c + d, b, a + d, c)
    assert left(m) == board and dot(m, normal) == 0
assert len(groups) == 15
assert groups[1, 1, 1, 1] == [(0, 1, 1, 0), (1, 0, 0, 1)]

# Deliberately inconsistent reading. Correct all five in the least-squares sense.
bad = (1, 1, 0, 3, 0)
correction = tuple(Q(dot(bad, normal) * j, dot(normal, normal)) for j in normal)
best = left(tuple(x - y for x, y in zip(bad, correction)))
assert left(bad) == (1, 0, 0, 1)
assert best == (Q(7, 5), Q(-1, 5), Q(-1, 5), Q(7, 5))
assert tuple(x - y for x, y in zip(bad, lines(best))) == correction
assert dot(correction, correction) == Q(1, 5)

# Duplicate and swap: four points versus four, three full sets of projections.
even = [(0, 0), (1, 1), (4, 3), (3, 4)]
odd = [(1, 0), (0, 1), (3, 3), (4, 4)]
assert len(set(even + odd)) == 8
for n in ((1, 0), (0, 1), (1, -1)):
    assert Counter(dot(n, p) for p in even) == Counter(dot(n, p) for p in odd)
assert sum(dot((1, 1), p) == 0 for p in even) == 1
assert sum(dot((1, 1), p) == 0 for p in odd) == 0
print('16 boards; 15 margins; 16 digital profiles; residual^2=1/5; 3 directions tied.')


def six(a, b):
    # Lester & Sørensen, arXiv:2611.06470v4, Lemma 3.3. Own identity check.
    points = [(a*b-a+b, a-b-1), (b, -1), (a*b, -b),
              (b-a, a-b), (a*b-a, 0), (0, a-1)]
    c = points[0]
    reflected = [(c[0]-x, c[1]-y) for x, y in points]
    assert Counter(points) != Counter(reflected)
    directions = [(1, 0), (0, 1), (1, 1), (1, a), (1, b)]
    patterns = ['162534', '152436', '142356', '132645', '123546']
    for u, pairing in zip(directions, patterns):
        assert sorted(pairing) == list('123456')
        t = [dot(u, p) for p in points]
        for i, j in zip(pairing[::2], pairing[1::2]):
            assert t[int(i)-1] + t[int(j)-1] == dot(u, c)
        assert Counter(t) == Counter(dot(u, p) for p in reflected)


# The pair sum differences have degree <= 2 in each variable. A 3x3 grid
# checks these identities, not the inequality between the multisets in general.
for a, b in product((2, 4, 6), (3, 5, 7)):
    six(a, b)
six(2, Q(2, 3))  # special case c[0] == 0
print('15 pair identities on 3x3 grid and the exceptional x=0 column checked.')
