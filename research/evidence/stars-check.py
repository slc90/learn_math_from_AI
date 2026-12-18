"""复算纸面实验、论文表值和图形坐标。只读本地 SVG；不处理望远镜原始数据。"""
from decimal import Decimal
from fractions import Fraction as Q
from math import asin, hypot, isclose, pi, sqrt
from pathlib import Path
import re
from xml.etree import ElementTree as ET


def grid():
    # 160 亮格，40 格按滤镜赋值。亮格为 1。两张黑纸分别放。
    assert 200 * Q(9, 10) == 180 and Q(10, 9) * Q(9, 10) == 1
    depths = []
    for dark, moved in [(Q(1, 2), Q(2, 3)), (Q(3, 4), Q(4, 7))]:
        total = 160 + 40 * dark
        de = 1 / total
        db = 2 / total
        db_moved = (1 + dark) / total
        assert de / db == Q(1, 2) and de / db_moved == moved
        depths.append(de)
    blue, red = depths
    assert blue == Q(1, 180) and red == Q(1, 190)
    print('一格三次 (ppm):', [round(d * 10**6) for d in (Q(1, 200), blue, blue/2)])
    print('蓝减红 (ppm):', float((blue - red) * 10**6))
    assert (1 - Q(999, 1000) * Q(995, 1000)) * 10**6 == 5995
    assert round(5000 / Q(101, 100)) == 4950


def white_light():
    # Gillon 表 1 的百分数，Espinoza 表 1 依次为中心、下误差、上误差（ppm）。
    assert [Q(x) * 10000 for x in ('0.519', '0.026')] == [5190, 260]
    rows = [(5626, 90, 90), (4850, 66, 73), (5150, 99, 99), (4907, 88, 78)]
    d1, lo1, _ = rows[0]
    d2, _, hi2 = rows[1]
    print('半径比：旧表与四次', [round(sqrt(d / 10**6), 6) for d in [5190] + [r[0] for r in rows]])
    print('差 (ppm)、独立近似尺度、半径比之比：', d1-d2, hypot(lo1, hi2), sqrt(d1/d2))
    assert d1-d2 == 776 and round(hypot(lo1, hi2)) == 116
    assert round(100*(sqrt(d1/d2)-1), 1) == 7.7

    path = Path(__file__).resolve().parents[1] / 'figures' / 'stars-depths.svg'
    root = ET.parse(path).getroot()
    dots = list(root.iter('{http://www.w3.org/2000/svg}circle'))
    bars = []
    for element in root.iter('{http://www.w3.org/2000/svg}path'):
        match = re.match(r'M([\d.]+) ([\d.]+)H([\d.]+)', element.get('d', ''))
        if match:
            bars.append(tuple(map(Q, match.groups())))
    assert len(dots) == len(bars) == len(rows)
    for (d, lo, hi), point, (left, y, right) in zip(rows, dots, bars):
        assert y == Q(point.get('cy'))
        assert [left, Q(point.get('cx')), right] == [120 + Q(2, 5)*(x-4600) for x in (d-lo, d, d+hi)]
    print('SVG 四个点、八个端点与原表换算一致。')


def pairs():
    # Allen 表 2，用十进制保留表上有效位；图 6 左侧逐行读数不是五次观测。
    visits = [('2460496.637930', '2460496.872697'), ('2460502.738577', '2460502.916128'),
              ('2460655.257098', '2460655.512395')]
    hours = [str(24*(Decimal(b)-Decimal(e))) for e, b in visits]
    assert hours == ['5.634408', '4.261224', '6.127128']
    print('编号 1、3、15 的中点差 (h):', hours)
    scores = [(13.0, 20.7), (2.9, 16.5), (-3.0, 21.1), (21.3, 22.0), (8.5, 24.9)]
    assert all(b > a for a, b in scores) and sum(a < 0 < b for a, b in scores) == 1


def area():
    # Glidden 附录 A。另用等宽中点条带逼近圆盘中带，独立检查积分式。
    def H(u):
        return 2*(asin(u) + u*sqrt(1-u*u))/pi

    for u in (0.259, 0.4039, 0.4040, 0.6):
        width = u/10000
        estimate = 4*width*sum(sqrt(1-((j+0.5)*width)**2) for j in range(10000))/pi
        assert isclose(H(u), estimate, rel_tol=0, abs_tol=1e-9)
        print(f'H({u:.4f}) = {H(u):.9f}')
    lo, hi = 0, 1
    for _ in range(45):
        mid = (lo+hi)/2
        if H(mid) < 0.5:
            lo = mid
        else:
            hi = mid
    assert 0.4039 < lo < hi < 0.4040 and H(lo) <= 0.5 <= H(hi)
    print('两带等面积分界：', (lo+hi)/2)


if __name__ == '__main__':
    grid()
    white_light()
    pairs()
    area()
