"""用有理数核对两种求积、反例及一维取样。仅 Python 标准库；不是史料或证明。"""

from fractions import Fraction as Q


def area(coefficients, a=0, b=1):
    # 升幂排列；用现代幂函数积分独立验算，不参与古法中猜测面积。
    return sum(Q(c, k) * (b**k - a**k) for k, c in enumerate(coefficients, 1))


def arch(x):
    return 4 * x * (1 - x)


def lever(n):
    def tangent(x):
        return 4 * (1 - x)

    # 以两个相似三角形之差算力矩，与曲线下的面积独立。
    def moment_to_right(x):
        return (1 - x) * tangent(x) / 2 * (2 * x + 1) / 3

    lo = hi = weight = 0
    pieces = []
    for i in range(n):
        a, b = Q(i, n), Q(i + 1, n)
        slab = (b - a) * (tangent(a) + tangent(b)) / 2
        p = moment_to_right(a) - moment_to_right(b)
        assert a * slab < p < b * slab
        lo += a * slab
        hi += b * slab
        weight += p
        pieces.append(slab)
    assert lo < weight < hi and hi - lo == Q(2, n)
    return lo, weight, hi, pieces


def layer(f, k):
    n = 2**k
    result = 0
    for i in range(n):
        a, b = Q(i, n), Q(i + 1, n)
        rise = f((a + b) / 2) - (f(a) + f(b)) / 2
        result += (b - a) * rise / 2
    return result


def check():
    def polygon(heights):
        step = Q(1, len(heights) - 1)
        return sum(step * (a + b) / 2 for a, b in zip(heights, heights[1:]))

    readings = [arch(Q(i, 4)) for i in range(5)]
    valley = [Q(1, 4) if i % 2 else readings[i // 2] for i in range(9)]
    assert polygon(readings) == Q(5, 8) and polygon(valley) == Q(7, 16)
    points = [(Q(i, 4), y) for i, y in enumerate(readings)]
    points.insert(3, (Q(9, 16), Q(17, 16)))
    slopes = [(v-y)/(u-x) for (x, y), (u, v) in zip(points, points[1:])]
    assert slopes == [3, 1, 1, Q(-5, 3), -3] and points[3][1] > max(readings)
    for i in range(65):
        a = Q(i, 64)
        assert area([a*a/2, -a, Q(1, 2)]) == Q(1, 24) + (a-Q(1, 2))**2/2
    print('windows:', polygon(readings), polygon(valley))

    target = area([0, 4, -4])
    assert target == Q(2, 3)
    for n in range(1, 65):
        lo, weight, hi, pieces = lever(n)
        assert weight == target
        if n == 4:
            assert (lo, hi) == (Q(7, 16), Q(15, 16))
            print('slabs:', *(str(g) for g in pieces), ' | bounds:', lo, weight, hi)
        # 归一化二阶类中的 x²/2；中点误差恰好到上界。
        midpoint = sum(Q(2 * i + 1, 2 * n)**2 for i in range(n)) / (2 * n)
        assert area([0, 0, Q(1, 2)]) - midpoint == Q(1, 24 * n**2)

    total = 0
    for k in range(10):
        extra = layer(arch, k)
        total += extra
        assert extra == Q(1, 2 * 4**k) and total + extra / 3 == target
        if k < 3:
            print('layer', k, '| new, total, gap:', extra, total, target - total)

    def quartic(x):
        return 1 - (2 * x - 1)**4

    assert all(arch(x) == quartic(x) for x in [0, Q(1, 2), 1])
    assert layer(quartic, 1) == Q(7, 32)
    quartic_area = area([0, 8, -24, 32, -16])
    assert quartic_area == Q(4, 5)
    print('quartic | second layer, area:', layer(quartic, 1), quartic_area)

    # 两次在 1/4、3/4 取值；把零值零斜率零二阶导的鼓包塞进三个空隙。
    bump = [0, 0, 0, 1, -3, 3, -1]
    unit = area(bump)
    assert unit == Q(1, 140)
    for _ in range(3):
        assert bump[0] == sum(bump) == 0
        bump = [k * c for k, c in enumerate(bump[1:], 1)]
    hidden = sum(h**3 * unit for h in [Q(1, 4), Q(1, 2), Q(1, 4)])
    assert hidden == Q(1, 896)
    print('hidden signed areas:', -hidden, hidden)


if __name__ == '__main__':
    check()
