"""圆周与圆片：核查可测的量和两种核。浮点采样不代替能量下界。"""

from math import asin, cos, exp, fsum, hypot, isclose, log, pi, sin, sqrt


def mean(f, n=1024):
    """整圈等距中点。"""
    return fsum(f(2 * pi * (i + 0.5) / n) for i in range(n)) / n


def annulus():
    # 独立地对每个环层积分 dr/r，再按串联电阻分压。
    n = 8192
    radii = [1, 2, 4, 8, 16]
    resistances = []
    for a, b in zip(radii, radii[1:]):
        h = (b - a) / n
        resistances.append(h * fsum(1 / (a + (i + 0.5) * h) for i in range(n)))
    c = 1 / fsum(resistances)
    volts = [c * fsum(resistances[k:]) for k in range(5)]
    assert all(abs(v - (1 - k / 4)) < 1e-12 for k, v in enumerate(volts))
    assert abs(16 * exp(-1 / c) - 1) < 2e-9
    print('volts', *(f'{v:.2f}' for v in volts), f'c={c:.8f}')


def wire():
    # 仅作去对角的诊断量。每个点质量 1/n；真原子能量是无穷。
    prev = 0
    for n in (16, 256, 4096, 65536):
        distances = [2 * sin(pi * j / n) for j in range(1, n)]
        log_sum = -fsum(map(log, distances)) / n
        newton = fsum(1 / d for d in distances) / n
        assert abs(log_sum + log(n) / n) < 1e-13
        assert newton > prev
        prev = newton
        print(f'n={n:5d} off-diagonal: {log_sum:.6f} {newton:.6f}')


def ellipse(a, b):
    # 参数角平均对数距离（取中心）；Szegő §12 (11) 用四象限对称。
    def r(t):
        return hypot(a * cos(t), b * sin(t))

    c0 = exp(mean(lambda t: log(r(t))))
    c1 = 2 / (pi * mean(lambda t: 1 / r(t)))
    assert isclose(c0, (a + b) / 2, abs_tol=1e-13, rel_tol=0)
    # 换一条算法：Gauss 算术几何平均迭代。
    x, y = a, b
    for _ in range(10):
        x, y = (x + y) / 2, sqrt(x * y)
    assert abs(c1 - 2 * x / pi) < 1e-13
    # Deng (3.6)：X=(0,0,1)，对称性令水平分量为零，极小点 b*=0。
    g = mean(lambda t: log(hypot(1, r(t)))) - log(c0)
    j = mean(lambda t: r(t)**2 / (1 + r(t)**2))
    slack = j - exp(-2 * g)
    assert abs(-log(sin(asin(exp(-g)))) - g) < 1e-13
    if a == b:
        assert abs(c1 / c0 - 2 / pi) < 1e-13 and abs(slack) < 1e-13
    else:
        assert c1 / c0 < 2 / pi and slack > 1e-9
    print(f'axes={a:g},{b:g} C0={c0:.6f} C1={c1:.6f} slack={slack:.6f}')


if __name__ == '__main__':
    annulus()
    wire()
    # 均匀面电荷在边缘的势：以边缘为极点，向内的弦长为 2 cos(t)。
    rim = 2 * mean(lambda t: max(0, 2 * cos(t)), 65536)
    assert abs(rim - 4 / pi) < 1e-9 and rim < 2
    print(f'uniform disk: center=2 rim={rim:.6f}')
    for major in (1, 1.5, 1.9):
        ellipse(major, 2 - major)
