"""六点 Rips 双过滤和 Bjerkevik 例 5.2；只用 Python 标准库。"""

from itertools import combinations, permutations, product


def basis(columns):
    """F_2 列消元。每个整数按位记录一个向量；同时保留导致消零的链。"""
    pivots, kernel = {}, []
    for col, chain in columns:
        while col:
            lead = col.bit_length()
            if lead not in pivots:
                pivots[lead] = col, chain
                break
            v, w = pivots[lead]
            col ^= v
            chain ^= w
        else:
            kernel.append(chain)
    return len(pivots), kernel


def rank(chains):
    return basis((x, 0) for x in chains)[0]


points = 'uvabcd'
edge_id = {frozenset(pair): 1 << i for i, pair in enumerate(combinations(points, 2))}


def rips(extra):
    dist = {p: 6 for p in edge_id}
    for pole, x in product('uv', 'abcd'):
        dist[frozenset((pole, x))] = 3 if x in 'ad' else 4
    for pair, t in extra.items():
        dist[frozenset(pair)] = t
    # 不同点的距离都在 [3,6]，所以三角不等式成立。
    assert min(dist.values()) * 2 >= max(dist.values())
    states = {}
    for t, s in product((0, 3, 4, 5, 6), (0, 1)):
        active = points if s else 'uvab'
        edges = {e for e, d in dist.items() if d <= t and e.issubset(active)}
        boundary = [(sum(1 << points.index(x) for x in e), edge_id[e]) for e in edges]
        cycles = basis(boundary)[1]
        filled = []
        for tri in combinations(active, 3):
            sides = {frozenset(e) for e in combinations(tri, 2)}
            if sides <= edges:
                filled.append(sum(edge_id[e] for e in sides))
        states[t, s] = cycles, filled
    return states


def ranks(states):
    # 同一套边坐标中，H1(x)→H1(y) 的像是 (Z_x + B_y)/B_y。
    result = {}
    for x, y in product(states, repeat=2):
        if x[0] <= y[0] and x[1] <= y[1]:
            z, b = states[x][0], states[y][1]
            result[x, y] = rank(z + b) - rank(b)
    return result


def check_data():
    p, q, j, k = (4, 0), (3, 1), (4, 1), (5, 1)
    a = rips({'bd': 4, 'cd': 5})
    b = rips({'cd': 4, 'bd': 5})
    c = rips({'cd': 4, 'ad': 5})
    ra, rb, rc = map(ranks, (a, b, c))
    assert ra == rb and len(ra) == 45
    assert all(ra[x, x] == rc[x, x] for x in a)
    top = [x for x in a if x[1] == 1]
    assert all(rb[e] == rc[e] for e in zip(top, top[1:]))
    assert (rb[q, k], rc[q, k]) == (1, 0)
    print('A,B: all', len(ra), 'comparable pairs agree; B,C: rank Q -> K', rb[q, k], rc[q, k])
    for s in (0, 1):
        dims = [ra[x, x] for x in a if x[1] == s]
        print('s =', s, 'dimensions', dims)
        assert dims == ([0, 1, 2, 1, 0] if s else [0, 0, 1, 1, 0])
    for data, expected in ((a, 1), (b, 2)):
        r = ranks(data)
        assert r[p, j] == r[q, j] == r[j, k] == r[p, k] == r[q, k] == 1
        boundaries = data[j][1]
        total = rank(data[p][0] + data[q][0] + boundaries) - rank(boundaries)
        assert total == expected
        print('dimension of sum of images at J:', total)


def check_rectangles():
    # Bjerkevik (2021), Example 5.2. 座标为左下角、右上角；开矩形。
    left = [(0, 1, 10, 11), (0, -1, 12, 11), (2, 1, 10, 9)]
    right = [(1, 0, 11, 10), (1, 0, 9, 12), (-1, 2, 11, 10)]
    f = [[1, 1, 1], [1, 1, 0], [1, 0, 1]]
    g = [[-1, 1, 1], [1, 0, -1], [1, -1, 0]]
    for source, target, forward, back in ((left, right, f, g), (right, left, g, f)):
        for i, j in product(range(3), repeat=2):
            if forward[i][j]:
                x, y = source[i], target[j]
                assert all(y[u] - 1 <= x[u] < y[u+2] - 1 <= x[u+2] for u in (0, 1))
            assert sum(forward[i][h]*back[h][j] for h in range(3)) == (i == j)
    assert min(min(x[2]-x[0], x[3]-x[1]) for x in left + right) >= 8
    cost = [[max(abs(a-b) for a, b in zip(x, y)) for y in right] for x in left]
    best = min(max(cost[i][p[i]] for i in range(3)) for p in permutations(range(3)))
    assert best == 3
    print('rectangle costs', cost, 'best matching', best)


if __name__ == '__main__':
    check_data()
    check_rectangles()
