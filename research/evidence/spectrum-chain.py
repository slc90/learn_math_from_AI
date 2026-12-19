"""双谱试验：从排列展开算出正向数据，从多项式除法倒查。只用标准库。"""

from fractions import Fraction as F
from itertools import permutations, product
from math import cos, pi, sin


def chain(diag, links):
    """相邻弹簧以外，允许每颗珠子另有一根接到固定支架的弹簧。"""
    n = len(diag)
    assert len(links) == n - 1
    edges = (0, *links, 0)
    assert all(a >= edges[j] + edges[j+1] for j, a in enumerate(diag))
    h = [[0] * n for _ in diag]
    for j, a in enumerate(diag):
        h[j][j] = a
    for j, b in enumerate(links):
        h[j][j+1] = h[j+1][j] = -b
    return h


def charpoly(h, pin=None):
    """删指定行列后求 det(zI-H)，系数按常数项在前排列，不用三项递推。"""
    rows = [i for i in range(len(h)) if i != pin]
    result = [0] * (len(rows)+1)
    for perm in permutations(rows):
        inv = sum(x > y for i, x in enumerate(perm) for y in perm[i+1:])
        p = [(-1)**inv]
        for i, j in zip(rows, perm):
            q = [-h[i][j]*v for v in p] + [0]
            if i == j:
                for k, v in enumerate(p):
                    q[k+1] += v
            p = q
        for k, v in enumerate(p):
            result[k] += v
    return result


def recover(p, q):
    """输入整链与左端夹住后的首一多项式。输出对角与邻接强度的平方。"""
    diag, squares = [], []
    p, q = list(map(F, p)), list(map(F, q))
    while len(q) > 1:
        assert len(p) == len(q) + 1 and p[-1] == q[-1] == 1
        a = q[-2] - p[-2]
        r = [v + a*t - u for v, t, u in zip(p, q+[0], [0]+q)]
        assert r[-2:] == [0, 0]
        b2 = -r[-3]
        if b2 <= 0:
            raise ValueError('非正的耦合平方，无法按连通链继续')
        diag.append(a)
        squares.append(b2)
        p, q = q, [-t/b2 for t in r[:-2]]
    assert len(p) == 2 and p[-1] == 1 and q == [1]
    return diag + [-p[0]], squares


def check_chains():
    for h, slow, fast, c in [(chain([10, 10], [5]), (1, 1), (1, -1), 10),
                             (chain([13, 7], [4]), (1, 2), (2, -1), 7)]:
        for v, lam in [(slow, 5), (fast, 15)]:
            assert [sum(a*b for a, b in zip(row, v)) for row in h] == [lam*x for x in v]
        assert charpoly(h) == [75, -20, 1] and charpoly(h, 0) == [-c, 1]
    cases = [(l, b, r) for l, b, r in product(range(1, 10), repeat=3)
             if charpoly(chain([l+b, b+r], [b])) == [75, -20, 1]]
    assert cases == [(3, 4, 9), (5, 5, 5), (9, 4, 3)]
    print('1..9 的 729 组有序弹簧，匹配者:', cases)
    h, g = [chain([12]*3, edges) for edges in ([1, 8], [4, 7])]
    assert charpoly(h) == charpoly(g) == [-948, 367, -36, 1]
    assert charpoly(h, 1) == charpoly(g, 1) == [144, -24, 1]
    assert charpoly(h, 0) == [80, -24, 1] and charpoly(g, 0) == [95, -24, 1]
    for matrix, result in [(h, [1, 64]), (g, [16, 49])]:
        assert recover(charpoly(matrix), charpoly(matrix, 0)) == ([12]*3, result)
    # 夹在断点外边，两条不同的尾链既有相同的谱，也有相同的第二张表。
    h, g = chain([8, 10, 10], [0, 5]), chain([8, 13, 7], [0, 4])
    assert all(charpoly(h, j) == charpoly(g, j) for j in (None, 0))
    try:
        recover(charpoly(h), charpoly(h, 0))
    except ValueError:
        pass
    else:
        raise AssertionError('把断链误判为连通')
    count = 0
    for n in range(1, 5):
        for diag in product([6, 7], repeat=n):
            for links in product([1, 2, 3], repeat=n-1):
                h = chain(diag, links)
                assert recover(charpoly(h), charpoly(h, 0)) == (list(diag), [b*b for b in links])
                count += 1
    print('正反算一致的连通链数:', count)


def check_derivative():
    """中点求积复算零势处两个边界各取前两项的导数。未训练网络。"""
    m = 256
    xs = [(j + 0.5)/m for j in range(m)]
    error = 0.0
    for k in (2, 4, 1, 3):  # DD1, DD2, DN1, DN2
        row = [sum(2*sin(k*pi*x/2)**2*cos(j*pi*x) for x in xs)/m for j in range(5)]
        expected = [1] + [-0.5 if i == k else 0 for i in range(1, 5)]
        error = max(error, *(abs(a-b) for a, b in zip(row, expected)))
        assert abs(row[0] + 2*sum(row[1:])) < 1e-12
    assert error < 1e-12
    print('4×5 一阶响应与闭式逐项之差小于 1e-12')


if __name__ == '__main__':
    check_chains()
    check_derivative()
