"""Integer arithmetic after the topological input; no Agda and no homotopy tests."""

from itertools import combinations, product


def det(u, v):
    return u[0]*v[1] - u[1]*v[0]


def counts(steps):
    terms = [-det(u, v) for u, v in combinations(steps, 2)]
    x = y = twice_area = 0
    for dx, dy in steps:
        twice_area += det((x, y), (x + dx, y + dy))
        x, y = x + dx, y + dy
    # The implicit segment back to (0,0) adds zero. It does NOT normalize a torus.
    assert sum(terms) == -twice_area
    return terms, (x, y)


def check():
    a, b, ai, bi = (1, 0), (0, 1), (-1, 0), (0, -1)
    for label, steps, expected in [
            ('Hopf', (bi, (-1, 1), a), [1, -1, 1]),
            ('square', (bi, a, b, ai), [-1, 0, 1, -1, 0, -1]),
            ('raw (not HI)', (a, b), [-1]),
            ('split diagonal', (bi, ai, b, a), [1, 0, -1, 1, 0, 1]),
            ('other split', (bi, b, ai, a), [0, 1, -1, -1, 1, 0])]:
        terms, end = counts(steps)
        assert terms == expected
        print(label, terms, 'sum =', sum(terms), 'end =', end)
    closed = 0
    for n in range(1, 9):
        for steps in product((a, b, ai, bi), repeat=n):
            terms, end = counts(steps)
            if end == (0, 0):
                closed += 1
                assert sum(terms) % 2 == 0
    print('closed unit grid walks of 1 to 8 steps:', closed)
    assert closed == 4 + 36 + 400 + 4900


if __name__ == '__main__':
    check()
