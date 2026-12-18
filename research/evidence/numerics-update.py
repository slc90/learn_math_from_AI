"""两支路算例。每步十进制、最近舍入、平分取偶；用分数事后验算。仅需 Python 3。"""

from decimal import Decimal as D, ROUND_HALF_EVEN, localcontext
from fractions import Fraction as Q


def replay(a, digits):
    # A = diag(1,a)，b=(1,1)，u=v=(0,1)。第一分量恒为 1，只算第二分量。
    with localcontext() as ctx:
        ctx.prec = digits
        ctx.rounding = ROUND_HALF_EVEN
        direct = 1 / (1 + a)
        y, z = 1 / a, 1 / a
        beta = 1 + z
        theta = y / beta
        sm = y - z * theta

        # SM-IR：残差分两次减，复用 z 和 beta，解一次校正方程。
        r = (1 - a * sm) - sm
        yr = r / a
        ir = sm + (yr - z * (yr / beta))

        # Hashemi & Nakatsukasa, arXiv:2609.12266v1, Algorithm 3.2。
        w = (1 - theta) / a
        delta = (w - theta) / beta
        msm = w - z * delta
        return direct, sm, ir, msm


def backward(a, x):
    """用未舍入的 B 与 b 计算范数型后向误差（无穷范数）。"""
    a, x = Q(a), Q(x)
    return abs(1 - (1 + a) * x) / ((1 + a) * max(1, abs(x)) + 1)


if __name__ == '__main__':
    for s, expected in [('1', ('0.5',) * 4),
                        ('0.03', ('0.971', '1', '0.972', '0.971')),
                        ('0.001', ('1', '0', '0', '1'))]:
        a = D(s)
        values = replay(a, 3)
        assert values == tuple(map(D, expected))
        print(f'a={s}, exact={1 / (1 + Q(a))}')
        for name, x in zip(('direct', 'SM', 'SM-IR', 'MSM'), values):
            print(f'  {name:6} {x:f}   eta_inf={float(backward(a, x)):.6g}')

    # 同样的三位数反例随精度平移。不是对一般矩阵的稳定性检验。
    for p in (3, 4, 8, 16):
        a = D(f'1e-{p}')
        assert replay(a, p) == (1, 0, 0, 1)
        assert backward(a, 0) == 1 / (2 + Q(a))
    assert replay(D('0.001'), 4)[1] == 1
