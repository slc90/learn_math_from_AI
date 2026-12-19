"""五点、四指标：真的排出每个单位块，另用投影的分段积分复核价格。"""

from fractions import Fraction as F
from itertools import combinations, product
from math import atan2, cos, isclose, log2, pi, sin, sqrt


POINTS = dict(A=(0, 0), B=(0, 1), C=(1, 1), D=(1, 0), O=(.5, .5))
LABELS = [('ABCDO', 4), ('AB', 2), ('CD', 4), ('AC', 2)]


def price(points):
    # 投影次序只在两点投影重合时改变。每段上直接积最大与最小点之差。
    angles = {0., pi}
    for (x, y), (u, v) in combinations(points, 2):
        angles.add(atan2(u-x, y-v) % pi)
    total = 0.
    cuts = sorted(angles)
    for a, b in zip(cuts, cuts[1:]):
        mid = (a+b)/2
        def project(pt):
            return pt[0]*cos(mid) + pt[1]*sin(mid)
        x, y = max(points, key=project)
        u, v = min(points, key=project)
        total += (x-u)*(sin(b)-sin(a)) - (y-v)*(cos(b)-cos(a))
    return total/2


def rank(rows):
    pivots = {}
    for row in rows:
        a = list(map(F, row))
        for j in sorted(pivots):
            if a[j]:
                a = [x-a[j]*y for x, y in zip(a, pivots[j])]
        for j, x in enumerate(a):
            if x:
                pivots[j] = [y/x for y in a]
                break
    return len(pivots)


def check(inside):
    left = set(inside)
    right = set(POINTS) - left
    # 依次记录真实行列坐标，另算跨线号码与两边内部号码，核对二者一一对应。
    rows, cols, entries = {}, {}, {}
    for ticket in product(*(range(d) for _, d in LABELS)):
        def record(side):
            return tuple(value for x in sorted(side)
                         for value, (group, _) in zip(ticket, LABELS) if x in group)
        def private(side):
            return tuple(value for value, (group, _) in zip(ticket, LABELS)
                         if set(group) <= side)
        shared = tuple(value for value, (group, _) in zip(ticket, LABELS)
                       if left.intersection(group) and right.intersection(group))
        i, j = record(left), record(right)
        assert rows.setdefault((private(left), shared), i) == i
        assert cols.setdefault((private(right), shared), j) == j
        loss = F(1, 2) if ticket[1] == 1 and ticket[2] < 2 else F(0)
        large = 8 if ticket[0] == 0 else 0
        assert (i, j) not in entries
        entries[i, j] = (1, 1-loss-large, large, loss)
    assert len(entries) == 64
    assert len(set(rows.values())) == len(rows) and len(set(cols.values())) == len(cols)
    local_a = sorted({a for a, _ in rows})
    local_b = sorted({b for b, _ in cols})
    tags = sorted({key for _, key in rows})
    r = len(tags)
    assert r*len(local_a)*len(local_b) == 64
    row_order = [rows[a, u] for a in local_a for u in tags]
    col_order = [cols[b, v] for b in local_b for v in tags]
    zero = (0, 0, 0, 0)
    table = [[entries.get((i, j), zero) for j in col_order] for i in row_order]
    assert rank([[cell[0] for cell in row] for row in table]) == r
    errors = []
    for a, b in product(local_a, local_b):
        err = 0
        for u, v in product(tags, repeat=2):
            y, z, g, loss = entries.get((rows[a, u], cols[b, v]), zero)
            assert y == (u == v) and y == z + g + loss
            assert g % 8 == 0 and (2*z) % 1 == 0
            err += loss**2
        errors.append(err)
    assert sum(errors) == 4 and min(errors) <= F(r, 16)
    if inside == 'AB':
        assert (r, len(local_a), len(local_b)) == (8, 2, 4)
        assert sorted(errors) == [0]*6 + [2]*2
        print('AB: rank', r, 'block errors squared:', list(map(str, errors)))


if __name__ == '__main__':
    prices = [price([POINTS[x] for x in who])*log2(d) for who, d in LABELS]
    assert all(isclose(x, y) for x, y in zip(prices, [4, 1, 2, sqrt(2)]))
    assert price([(0, 0)]) == 0 and isclose(price([(-1, 0), (0, 0), (2, 0)]), 3)
    alpha = (1-1/16)*(3-log2(1.25))/4
    print('w = %.8f, lower bound = %.8f' % (sum(prices), sum(prices)+2*log2(alpha)))
    for mask in range(15):
        check('A' + ''.join(x for i, x in enumerate('BCDO') if (mask >> i) & 1))
    print('15 unordered cuts verified')
