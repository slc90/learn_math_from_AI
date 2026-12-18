"""从仓库根目录运行 python research/evidence/algebra-growth.py；仅用标准库。"""

from fractions import Fraction as Q


def subtract(row, scale, pivot, multiplier):
    return [scale * x - multiplier * y for x, y in zip(row, pivot)]


def eliminate(rows, *, last=False):
    """精确列主元消去；并列默认取最上行。返回上三角表及两种增长量。"""
    a = [list(map(Q, row)) for row in rows]
    n = len(a)  # 若有第 n+1 列，它是常数，不参与选主元和增长量计算。
    original = max(abs(x) for row in a for x in row[:n])
    peak = original
    for j in range(n):
        r = max(range(j, n), key=lambda i: (abs(a[i][j]), i if last else -i))
        a[j], a[r] = a[r], a[j]
        assert a[j][j] != 0
        for i in range(j + 1, n):
            a[i] = subtract(a[i], 1, a[j], a[i][j] / a[j][j])
            peak = max(peak, max(map(abs, a[i][:n])))
    top = max(abs(x) for row in a for x in row[:n])
    return a, peak / original, max(Q(1), top / original)


def grain():
    r, m, left = [3, 2, 1, 39], [2, 3, 1, 34], [1, 2, 3, 26]
    m1, l1 = subtract(m, 3, r, 2), subtract(left, 3, r, 1)
    l2 = subtract(l1, 5, m1, 4)
    assert (m1, l1, l2) == ([0, 5, 1, 24], [0, 4, 8, 39], [0, 0, 36, 99])
    z = Q(l2[3], l2[2])
    y = (m1[3] - m1[2] * z) / m1[1]
    x = (r[3] - r[2] * z - r[1] * y) / r[0]
    assert all(a*x + b*y + c*z == d for a, b, c, d in [r, m, left])
    u, peak, growth = eliminate([r, m, left])
    assert [3*t for t in u[1]] == m1 and [15*t for t in u[2]] == l2
    assert peak == growth == 1
    print('Grain:', x, y, z, 'growth:', growth)


def growth_examples():
    witness = [[1, 0, 1], [0, 1, 1], [-1, 1, 1]]
    assert eliminate(witness)[1:] == (2, 1)
    w = [[1 if j == 4 or i == j else -int(i > j) for j in range(5)] for i in range(5)]
    assert eliminate(w)[1:] == (16, 16)
    # 例 2.4 的末列为 1, φ−1, 0, … 。分别算常数项和 φ 项，再逐项相加。
    def sparse(second):
        return [[1 if i == j else -int(1 <= i-j <= 2) for j in range(5)]
                + [([1, second] + [0]*4)[i]] for i in range(6)]

    def tail(second):
        return [row[-1] for row in eliminate(sparse(second))[0]]

    # 前五列与第二行末项无关，主元位置固定，故可用差分提取 φ 的系数。
    constant, shifted = tail(-1), tail(0)
    pairs = [(a, b-a) for a, b in zip(constant, shifted)]
    assert pairs == [(1, 0), (0, 1), (1, 1), (1, 2), (2, 3), (3, 5)]
    assert tail(1) == [1, 2, 3, 5, 8, 13]
    print('Example 2.4 (constant, phi):', [(int(a), int(b)) for a, b in pairs])
    first, last = eliminate(sparse(1))[2], eliminate(sparse(1), last=True)[2]
    assert (first, last) == (13, 2)
    print('Integer variant, first vs last tie:', first, last)


if __name__ == '__main__':
    grain()
    growth_examples()
