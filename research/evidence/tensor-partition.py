"""四人两色：七种切法、六阶系数表和三项退化式。全用整数。"""

from collections import Counter
from itertools import product
from math import ceil, comb

WORDS = tuple(product((1, 2), repeat=4))
CUTS = tuple((1,) + w for w in product((1, 2), repeat=3) if 2 in w)


def det(a):
    # Bareiss 无分数消元，允许遇到零主元。
    a = [row[:] for row in a]
    n, last, sign = len(a), 1, 1
    for i in range(n-1):
        pos = next((j for j in range(i, n) if a[j][i]), None)
        if pos is None:
            return 0
        if pos != i:
            a[pos], a[i] = a[i], a[pos]
            sign = -sign
        for j in range(i+1, n):
            for k in range(i+1, n):
                val = a[i][i]*a[j][k] - a[i][k]*a[j][i]
                a[j][k], rem = divmod(val, last)
                assert not rem
        last = a[i][i]
    return sign*a[-1][-1]


def witness(table):
    # 第 i 个三次式按 y 的次数排；前后三行各向右错开 0、1、2 格。
    g = [[0]*4 for _ in (1, 2)]
    for key, value in table.items():
        g[key[-1]-1][key[:3].count(2)] += value
    matrix = [[0]*shift + row + [0]*(2-shift) for row in g for shift in range(3)]
    return det(matrix)


def shapes():
    edge_pairs = {w: int(w[0] == w[1] and w[2] == w[3]) for w in WORDS}
    for cut in CUTS:
        # 矩阵单位块：一侧全 1 / 全 2，另一侧也只取这两种记录。
        minor = 1 - edge_pairs[cut]*edge_pairs[tuple(3-x for x in cut)]
        assert minor == int(cut != (1, 1, 2, 2))
    assert witness(edge_pairs) == 0
    diag = {(1, 1, 1, 1): 1, (2, 2, 2, 2): 1}
    assert witness(diag) == 1
    test = {**diag, (2, 2, 2, 1): 2, (1, 1, 1, 2): 2}
    assert witness(test) == -27
    missed = {**diag, (1, 1, 2, 1): -1, (1, 1, 2, 2): -1}
    assert witness(missed) == 0
    for cut in CUTS:
        assert 1 - missed.get(cut, 0)*missed.get(tuple(3-x for x in cut), 0) == 1
    # 对七种切法各造 32 个分割秩一的非零例，不要求某一方是单人。
    for cut in CUTS:
        for seed in range(32):
            def value(w, side):
                code = sum(1 << i for i, x in enumerate(w) if cut[i] == side and x == 1)
                return ((code+1)*(seed+side)+side) % 37 - 18
            table = {w: value(w, 1)*value(w, 2) for w in WORDS}
            assert any(table.values()) and witness(table) == 0
    # 四次式一层不够：只有 4 个一次倍式，五次则恰够。
    assert comb(5, 1) > 2*2 and comb(6, 1) == 2*3
    print('7 cuts; det = 1, -27, 0; 224 products')


def count():
    # 两色每格改 0 或 2；试遍 2^16 张表。按改动格数查枚举有无遗漏。
    ways = Counter()
    for shift in product(range(2), repeat=len(WORDS)):
        table = {w: int(len(set(w)) == 1) + 2*b for w, b in zip(WORDS, shift)}
        assert witness(table) % 2
        ways[sum(shift)] += 1
    assert all(ways[j] == comb(16, j) for j in range(17))
    print('odd determinants:', sum(ways.values()))
    # 只有颜色 1 与 2 不能同留；最坏名单也可通过取整得到八个分割项。
    u, e = 16, 1
    good = ceil(u*u/(u+2*e))
    assert good == 15 and ceil(good/2) == 8
    assert sum(mask & 3 != 3 for mask in range(1 << 16)) == 3*(1 << 14)
    assert max(mask.bit_count() for mask in range(1 << 16) if mask & 3 != 3) == good


def relation():
    # 把引理 4.9 的三个乘积展开为 t 的 Laurent 多项式，p_ij 仍当独立符号。
    lhs, rhs = Counter(), Counter()
    def add(poly, deg, sign, a, b):
        poly[deg, tuple(sorted(a+b))] += sign
    for i, j, h in [(1, 2, 3), (2, 3, 1), (3, 1, 2)]:
        x, y = lambda u: 'x'+str(u), lambda u: 'y'+str(u)
        p = lambda a, b: 'p'+str(min(a,b))+str(max(a,b))
        wedge = [(0, 1, (x(i), y(j))), (0, -1, (x(j), y(i)))]
        first = wedge + [(1, 1, (p(i, j),))]
        second = [(0, 1, (p(h, 4),)), (-1, 1, (x(h), y(4))), (-1, 1, (y(h), x(4)))]
        for (d, s, a), (e, z, b) in product(first, second):
            add(lhs, d+e, s*z, a, b)
        for d, s, a in wedge:
            add(rhs, 0, s, a, (p(h, 4),))
        for a in [(x(h), y(4)), (y(h), x(4))]:
            add(rhs, 0, 1, a, (p(i, j),))
        add(rhs, 1, 1, (p(i, j),), (p(h, 4),))
    assert lhs == rhs  # Counter 比较计入负的系数，缺项视为零。
    terms = Counter(d for (d, _), c in lhs.items() if c)
    assert terms == {0: 12, 1: 3}
    print('surviving Laurent terms:', sorted(terms.items()))


if __name__ == '__main__':
    shapes()
    count()
    relation()
