"""离线核算。角秒用整数；几何模型用浮点，非实地数据或高维证明。"""

from fractions import Fraction
from math import acosh, asin, cos, cosh, degrees, isclose, pi, sin, sinh, sqrt


def near(a, b):
    assert isclose(a, b, abs_tol=2e-10, rel_tol=2e-10), (a, b)


# 高斯 1827 §28 的扣角绝对值，以十万分之一角秒为单位。
angles = [495113, 495104, 495131]
excess = 1485348
assert sum(angles) == excess and excess % 3 == 0
print('split (arcsec)', excess / 3 / 1e5,
      'differences (1e-5 arcsec)', [x - excess // 3 for x in angles])

# 球面上的等腰三角：固定两腰和顶角，算出底边，再照旧规反推顶角。
for r in [0.05, 0.5, pi / 2]:
    base = 2 * asin(sin(r) / 2)  # 两底点的空间弦长 = sin(r)
    complement = asin(cos(r) * 0.5 / cos(base / 2))  # 底角的余角
    excess = pi / 3 - 2 * complement
    old = pi / 3 - excess / 3
    exact = 2 * asin(base / (2 * r))
    print(f'r={r:.6f}  planar apex (deg) split={degrees(old):.9f}'
          f'  from sides={degrees(exact):.9f}  error={3600*degrees(old-exact):.6f} arcsec')
near(base, pi / 3)
near(old, 2 * pi / 9)
near(sin(exact / 2), 1 / 3)

# 圆盘：只把积分上限定在目标面积对应的半径。用辛普森法累加圆周，
# 不以等周式计算面积；再分别检查斜率和等周式。
def integral(f, r, count=1024):
    step = r / count
    return step * (f(0) + f(r) + sum((2 + 2 * (j % 2)) * f(j * step)
                                      for j in range(1, count))) / 3


for k, s, ds, r in [(1, sin, cos, pi/3), (0, lambda t: t, lambda t: 1, 1),
                    (-1, sinh, cosh, acosh(1.5))]:
    length = 2 * pi * s(r)
    area = 2 * pi * integral(s, r)
    near(area, pi)
    near(2 * pi * ds(r), 2 * pi - k * area)
    near(length**2 - 4 * pi * area, -k * area**2)
    print(f'K={k:2d}  A/pi={area/pi:.9f}  L^2/pi^2={(length/pi)**2:.9f}')

for t in (0.2, 0.1, 0.05):
    print(f'unit sphere r={t}: K estimate {6*(t-sin(t))/t**3:.9f}')

# 柱面带：边界有两条圈，不能只算一条。
c, height = 2 * pi, 3
near(((2 * c)**2 - 4 * pi * c * height) / pi**2, -8)

# 2610.37817v1，式 (3.3)-(3.4)：四维双曲球，P、V 都除以单位三球面面积。
def p(t):
    return sinh(t)**3


r = acosh(1.5)
h = 1e-6
volume = integral(p, r)
slope = (p(r + h) - p(r - h)) / (integral(p, r + h) - integral(p, r - h))
H = cosh(r) / sinh(r)
near(volume, 7/24)
near(p(r), 5 * sqrt(5) / 8)
near(slope, 3 * H)
near(H**2 - 1, p(r)**(-2/3))
print(f'H4  V/omega={volume:.9f}  P/omega={p(r):.9f}  dP/dV={slope:.9f}  H^2-1={H**2-1:.9f}')

# Dekster (1981), §3.8, p=2, q=1, x=sinh(r)^2。只检公式，不声称已构造光滑近似。
for x in (Fraction(1, 100), Fraction(1, 10000)):
    P, Q2, y = 1 + 2*x, 1 + x, Fraction(2, 3)
    left = 1-P+P*y
    right2 = 1-Q2+y*y*Q2
    assert left > 0 and left**2 - right2 == x*(4*x-3)/9 < 0
    assert 0 < right2 < y*y  # G1/(2*pi) > 1-y+P(1+y) > 2
    g0, g1 = 2*P, 1-sqrt(right2)+float(P*(1+y))
    print(f'cone x={x}  G0/(2pi)={float(g0):.9f}  G1/(2pi)={g1:.9f}')
