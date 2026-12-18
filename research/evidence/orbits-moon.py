"""从仓库根目录运行 python research/evidence/orbits-moon.py；不联网。

数据出处和版本见 research/cases/orbits.md、routes/orbits.md。
不模拟三体系统，也不把数值轨线当作存在性证明。
"""

from fractions import Fraction as F
from math import pi, sin


def historical_comparison():
    # 《原理》1726 版，卷三命题 III 系、IV。单位：巴黎尺、分或秒。
    earth = 123249600 / (2 * pi)
    minutes = 27 * 24 * 60 + 7 * 60 + 43
    solar = F(178725, 177725)
    raw = 60 * earth * 2 * sin(pi / minutes)**2  # 避免 1 - cos(小角)
    printed = 15 + F(1, 12) + (1 + F(4, 9)) / 144
    pendulum = (3 + F(17, 2 * 144)) * pi**2 / 2
    print('minutes:', minutes, 'one-minute normal displacement:', raw)
    print('with correction, printed, pendulum:', raw * solar, float(printed), pendulum)
    assert 0 < raw * solar - printed < 0.00009  # 不完全重合
    for radii in (59, 60, 120):
        # 先按半径缩放弓高，再按反平方及 60 秒 -> 1 秒折回地面。
        predicted = raw * radii / 60 * solar * radii**2 / 60**2
        print('r/R, predicted one-second ground fall:', radii, predicted)


def ephemeris():
    # Espenak, NASA RP 1349 网页 Planetary Phenomena for 2001, TDT；非原始观测。
    near1, far, near2 = 357132, 406565, 356853  # 1 月 10、24 日，2 月 7 日；km
    a = F(near1 + far, 2)
    e = F(far - near1, far + near1)
    assert a * (1-e) == near1 and a * (1+e) == far
    print('best constant radius, max error on first pair:', float(a), float(a * e))
    print('ellipse e and next perigee error (km):', float(e), a * (1-e) - near2)


def one_step():
    # 单位圆的 q=(1,0), v=(0,1)。角动量是两个向量的行列式。
    h = F(1, 10)
    new_v = (-h, 1)
    for name, x, y in [('simultaneous', 1, h), ('velocity first', 1-h*h, h)]:
        radius2 = x*x + y*y
        angular = x*new_v[1] - y*new_v[0]
        print(name, 'r^2, L:', radius2, angular)
        assert radius2 != 1
        assert angular == (1+h*h if name == 'simultaneous' else 1)


def excursions():
    # 一族互不相同的两体椭圆：近距 1、周期 2πk。只验转向点处的守恒量。
    for c in (2, 3, 10, 100):
        k, a = c**3, c**2
        far = 2*a - 1
        speed2 = 2 - F(1, a)
        energy = speed2/2 - 1
        assert a**3 == k**2 and energy == -F(1, 2*a)
        assert speed2/(2*far**2) - F(1, far) == energy  # 远点处速度为近点的 1/far
        print('k, max radius, periapsis speed^2:', k, far, speed2)


if __name__ == '__main__':
    historical_comparison()
    ephemeris()
    one_step()
    excursions()
