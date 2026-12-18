"""复演一维校准：有理数断言 + 七步银比例表的浮点示意。仅需 Python 3。"""

from fractions import Fraction as Q
from math import isclose, sqrt


def walk(steps, right=Q(1), left=None):
    """从误差 1 出发，斜率是所在半轴的系数乘当前误差。"""
    if left is None:
        left = right
    errors = [Q(1)]
    for h in steps:
        x = errors[-1]
        errors.append(x * (1 - h * (right if x >= 0 else left)))
    return errors


def silver(k):
    # Altschuler & Parrilo（期刊版）式 (3)，L=1，长度 2**k - 1。
    rho = 1 + sqrt(2)
    steps = []
    for j in range(k):
        steps = steps + [1 + rho ** (j - 1)] + steps
    return steps


if __name__ == '__main__':
    assert walk([Q(1, 2)] * 2) == [1, Q(1, 2), Q(1, 4)]
    for h in ([4, 1], [1, 4]):
        for lam in (1, Q(1, 4)):
            assert walk(h, lam)[-1] == 0
        trace = walk(h, left=Q(1, 4))
        print('asymmetric:', h, ' -> '.join(map(str, trace)))
        assert trace[-1] == (Q(-9, 4) if h[0] == 4 else 0)

    # 只抽检最不利的允许步长 2；对所有步长的论证见路线。
    for n in (1, 2, 7, 31, 127):
        lam = Q(1, 4 * n)
        e = walk([2] * n, lam)[-1]
        assert lam * e**2 / 2 >= Q(1, 32 * n)

    # 12 月 PL 支线：两个例子的函数差比例与定理 3.1 给出的中段上界。
    h, mu = Q(8, 5), Q(1, 4)
    assert walk([h], mu)[-1]**2 == walk([h], 1)[-1]**2 == Q(9, 25)
    assert 1 - h * mu * (3 - h - mu) == Q(27, 50)

    steps = silver(3)
    assert len(steps) == 7
    print('silver:', ', '.join(f'{x:.5f}' for x in steps))
    for lam in (1, Q(1, 16)):
        e = walk(steps, lam)
        fixed = walk([1] * 7, lam)[-1]
        print(f'lambda={lam}: e3={e[3]:.6f}, e4={e[4]:.6f}, '
              f'e7={e[7]:.6f}, fixed e7={float(fixed):.6f}')
        if lam == 1:
            assert isclose(abs(e[4] / e[3]), 1 + sqrt(2))
            assert 0 == fixed < abs(e[-1]) < abs(e[3])
        else:
            assert 0 < e[-1] < fixed
