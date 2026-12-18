"""Offline re-encounter: labelled trails, tilings, and the smallest deficient group."""

from collections import Counter
from functools import cache
from itertools import combinations, pairwise


def verify_trail(edges, vertices):
    def counts(pairs):
        return Counter(tuple(sorted(pair)) for pair in pairs)
    assert counts(edges) == counts(pairwise(vertices))


def rooms(n, row):
    # zero-based, one horizontal corridor of length two
    return frozenset((i, j) for i in range(n) for j in range(2*n+2)
                     if j not in (n, n+1) or i == row)


def near(p):
    i, j = p
    return {(i+1, j), (i-1, j), (i, j-1), (i, j+1)}


@cache
def tile(board):
    if not board:
        return 1
    p = min(board)
    return sum(tile(board - {p, q}) for q in near(p) & board)


def first_defect(board, parity):
    side = sorted(p for p in board if sum(p) % 2 == parity)
    for k in range(1, len(side)+1):
        fail = [s for s in combinations(side, k)
                if len(board.intersection(set().union(*(near(p) for p in s)))) < k]
        if fail:
            return fail
    return []


def snake(n, offset):
    return [(i, offset + (j if i % 2 == 0 else n-1-j))
            for i in range(n) for j in range(n)]


def pairs(seq):
    assert len(seq) % 2 == 0
    return list(zip(seq[::2], seq[1::2]))


def check(board, bricks):
    assert all(q in near(p) for p, q in bricks)
    assert Counter(p for brick in bricks for p in brick) == Counter(board)


def check_family(n, row):
    board = rooms(n, row)
    left, right = (snake(n, off) for off in (0, n+2))
    if row % 2 == 0:
        tiling = pairs([(row, j) for j in range(2*n+2)])
        for j in range(2*n+2):
            if j not in (n, n+1):
                for side in [range(row), range(row+1, n)]:
                    tiling.extend(pairs([(i, j) for i in side]))
        check(board, tiling)
    else:
        for path in [left, right]:
            neighbors = board & set().union(*(near(p) for p in path[::2]))
            assert neighbors == set(path[1::2])
            for i in range(0, n*n, 2):
                check(set(path)-{path[i]}, pairs(path[:i])+pairs(path[i+1:]))
        check(board - set(left+right), [((row, n), (row, n+1))])


if __name__ == '__main__':
    rings = ['AB', 'BC', 'CA', 'DE', 'EF', 'FD']
    verify_trail(['AB', 'BC', 'CD', 'DE', 'EF', 'FA'], 'ABCDEFA')
    assert all(set(e) <= set('ABC') or set(e) <= set('DEF') for e in rings)
    verify_trail(rings + ['CD'], 'CABCDEFD')
    verify_trail(rings + ['CD', 'CD'], 'CABCDEFDC')
    counts = []
    for r in range(3):
        b = rooms(3, r)
        assert min(len(near(x) & b) for x in b) >= 2
        counts.append(tile(b))
        for c in [0, 1]:
            expect = sorted(snake(3, 5*c)[::2])
            assert first_defect(b, c) == ([tuple(expect)] if r == 1 else [])
    assert counts == [16, 0, 16]
    for n in range(3, 16, 2):
        for r in range(n):
            check_family(n, r)
    print('3x3 rooms, corridor at top/middle/bottom:', counts)
    print('Smallest defect: 5. Odd-sided constructions checked through side 15.')
