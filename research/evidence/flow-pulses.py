"""python research/evidence/flow-pulses.py；只用标准库，不下载原始波形。

Liu & Higuera (2022), doi:10.1017/jfm.2022.840, 表 1：站号、大圆距离(km)、
两次到时(min)、先行压力等效高度(cm)、后续负波幅(cm)、表列理论间隔(min)。
Cronin et al. (2026), doi:10.1126/sciadv.aed4934, pp.4,8：近似距离、时刻。
"""
from fractions import Fraction as Q
from math import isclose


STATIONS = (
    (32411, 9633, 510, 794, 1.38, -1.96, 285),
    (32401, 10385, 554, 875, 2.13, -3.36, 307),
    (32404, 9833, 525, 779, 1.96, -3.46, 291),
)


def stations():
    for key, distance, early, late, first, second, printed in STATIONS:
        air, water = 60*distance/1100, 60*distance/713
        assert round(water-air) == printed
        ratio = late/early  # 同一路程、同一零时刻，假定两列波同时出发
        sea = first/ratio**2
        print(key, 'predicted min:', round(air, 2), round(water, 2),
              'gaps predicted vs recorded:', round(water-air, 2), late-early,
              'F, corrected cm, ratio corrected vs theory:',
              *(round(v, 4) for v in (ratio, sea, sea/second, -2/(ratio+1))))
        if key == 32404:
            assert late-early == 254 and round(sea, 2) == 0.89
            # 若只将第二个源延后，保持同样传播速度，差距反而扩大。
            assert (water-air+60)-(late-early) > 96
            assert isclose((late-early)/late, 1-1/ratio)


def coefficients(f):
    return 1/(f*f-1), -1/(2*(f-1)), 1/(2*(f+1))


def pulse(z):
    # 半宽 1，峰高 1；端点也有连续的二阶导数
    return max(1-z*z, 0)**3


def surface(x, t, f):
    # 无量纲 x,t 令 c=1。与移动气压同行，向右自由，向左自由。
    a, b, d = coefficients(f)
    return a*pulse(x-f*t) + b*pulse(x-t) + d*pulse(x+t)


def channel():
    for f in (Q(1, 2), Q(3, 2), Q(2)):
        a, b, d = coefficients(f)
        assert a+b+d == 0 and f*a+b-d == 0  # 起初水面平，速度零
        assert (f*f-1)*a == 1  # 受迫波动方程
        assert a/(a+1) == 1/(f*f)
        if f == 2:
            # 照 JFM 刊本式 (2.21) 印出的三项取值，静止条件不成立。
            assert -f*a+b+d == -1
    f = Q(3, 2)
    values = [5*surface(x, 6, f) for x in (-6, 6, 9)]
    assert values == [1, -5, 4] and values[-1]+5 == 9
    print('three pulse centres, sea:', list(map(int, values)), 'leading sensor: 9')
    # 速度趋于相同，分项发散但总和有极限。取 x-t=1/2，t=2。
    x, t = Q(5, 2), 2
    z = x-t
    dp = -6*z*(1-z*z)**2
    exact = (pulse(x+t)-pulse(z))/4-t*dp/2
    assert exact == Q(405, 256)
    for eps in (Q(1, 100), Q(1, 10000), Q(1, 10**8)):
        value = surface(x, t, 1+eps)
        print('F-1, sum, limiting value:', eps, float(value), float(exact))
    assert abs(value-exact) < Q(1, 10**6)


def backtrack():
    # 05:38 左右到站；非论文逐站表 S1 的精读到时。仅核数量级。
    seconds = 750/1.49
    minute = 38-seconds/60
    print('MSVF approximate transit (s), inferred minutes after 05:00 UTC:',
          round(seconds, 2), round(minute, 2))
    assert 29 < minute < 30


if __name__ == '__main__':
    stations()
    channel()
    backtrack()
