"""小棋盘和 13 对固定二次域。推导与适用范围见 routes/ideal.md。"""

from collections import Counter
from itertools import product
from math import gcd, isqrt


def multiply(m, a, b):
    x, y = a
    u, v = b
    return x*u - m*y*v, x*v + y*u


def index(vectors):
    """二维满秩整数列生成的格的指数：二阶子式的最大公因数。"""
    return gcd(*(x*v - y*u for x, y in vectors for u, v in vectors))


def verify_span(gens, basis):
    # 先查每个生成元在给定基里有整坐标，再核对指数，排除真子格。
    (x, y), (u, v) = basis
    det = abs(x*v - y*u)
    assert det and index(gens) == det
    for a, b in gens:
        assert (a*v - b*u) % det == (x*b - y*a) % det == 0


def board(m):
    if m in (1, 5):
        # 图中的小窗：给定 (x,y)，由 x=u-mv, y=u+v 反求 v。
        window = {(x, y) for x, y in product(range(-3, 4), repeat=2) if (x-y) % 2 == 0}
        marked = {(x, y) for x, y in window if (y-x) % (m+1) == 0}
        assert len(window) == 25 and len(marked) == (25 if m == 1 else 9)
        if m == 5:
            assert marked == {(x, x) for x in range(-3, 4)} | {(-3, 3), (3, -3)}
    points = list(product(range(4), repeat=2))
    black = {p for p in points if (p[0] - p[1]) % 2 == 0}
    assert black == {p for p in points if all(t % 2 == 0 for t in multiply(m, p, p))}
    assert all((x-y) % 2 == 0 for a in black for b in points
               for x, y in [multiply(m, a, b)])
    # 不能把“所有单次乘积”当作理想积：由加法生成其模 4 的像。
    sums = {(0, 0)}
    for a, b in product(black, repeat=2):
        u, v = multiply(m, a, b)
        sums = {((x+j*u) % 4, (y+j*v) % 4) for x, y in sums for j in range(4)}
    even = {(0, 0), (0, 2), (2, 0), (2, 2)}
    assert sums == (even if m in (1, 5) else {(0, 0), (2, 2)})
    basis = [(2, 0), (1, 1)]
    square = [multiply(m, a, b) for a, b in product(basis, repeat=2)]
    verify_span(square, [(4, 0), (2, 2)] if m == 3 else [(2, 0), (0, 2)])
    print('m, black mod 4, square mod 4, square index:', m, len(black), sorted(sums), index(square))


def shapes(m):
    # 这里只用预先指定的无平方因子 m = 1, 2 (mod 4)，不处理一般二次整环。
    assert m % 4 in (1, 2)
    result = []
    for n in range(1, isqrt(4*m//3) + 1):
        for a in range(-n, n+1):
            if not -n < 2*a <= n:
                continue
            c, rem = divmod(m+a*a, n)
            if rem or c < n or (c == n and a < 0):
                continue
            assert gcd(n, 2*a, c) == 1
            # 与共轭的乘积恰为 (n)，不仅检查其指数。
            elems = [multiply(m, p, q) for p in [(n, 0), (a, 1)]
                     for q in [(n, 0), (a, -1)]]
            verify_span(elems, [(n, 0), (0, n)])
            result.append((n, a, c))
    return result


def summary(m):
    reps = shapes(m)
    fixed = 0
    for n, a, c in reps:
        if a == 0 or 2*a == n or n == c:
            fixed += 1
        else:
            assert (n, -a, c) in reps
    squares, rem = divmod(len(reps), fixed)
    assert not rem
    # 本样本中平方像的阶只为 1、2、3、4、5。若为 4，只在 2-秩为 1 时使用。
    assert squares in (1, 2, 3, 5) or (squares == 4 and fixed == 2)
    return len(reps), fixed, int(squares % 2 == 0)


if __name__ == '__main__':
    for m in (1, 5, 3):
        board(m)
    for m in (5, 17, 21):
        print('m, representatives (n, a, c):', m, shapes(m))
    assert shapes(5) == [(1, 0, 5), (2, 1, 3)]
    assert summary(17) == (4, 2, 1) and summary(21) == (4, 4, 0)
    q = [(3, 0), (1, 1)]
    verify_span([multiply(17, a, b) for a, b in product(q, repeat=2)], [(1, 1), (-8, 1)])
    counts = Counter()
    for d in range(1, 66, 4):
        if d in (9, 25, 45, 49):
            continue
        left, right = summary(d), summary(2*d)
        assert left[1] == right[1]
        counts[left[2], right[2]] += 1
        print('d, (h, self-inverse, r4) for d and 2d:', d, left, right)
    assert counts == {(0, 0): 8, (1, 1): 2, (0, 1): 2, (1, 0): 1}
    print('joint counts', sorted(counts.items()))
