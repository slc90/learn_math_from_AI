"""未见概率：Good 表格合计、有限枚举、均匀模型的风险。只用 Python 标准库。"""

from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import exp, log1p, prod


def risks(m, n):
    """均匀 m 种，逐串计算经验零估计、Good–Turing 估计的均方风险。"""
    zero = gt = bias = F(0)
    for word in product(range(m), repeat=n):
        counts = Counter(word)
        mass = 1 - F(len(counts), m)
        estimate = F(sum(c == 1 for c in counts.values()), n)
        zero += mass**2
        gt += (estimate - mass)**2
        bias += estimate - mass
    assert bias / m**n == F(1, m) * (1 - F(1, m))**(n - 1)
    return zero / m**n, gt / m**n


def predict(word):
    """三种开局，一种概率 1/2，另两种各 1/4。较常见者事前等可能。"""
    weights = []
    for frequent in 'ABC':
        probs = {i: F(1, 2) if i == frequent else F(1, 4) for i in 'ABC'}
        weights.append((prod(probs[i] for i in word), probs['C']))
    return sum(w*m for w, m in weights) / sum(w for w, _ in weights)


def scaled(m, n):
    """n 乘以均匀模型下 GT 风险；使用闭式，不枚举大样本。m>2，n>=2。"""
    u = n / m
    diag = exp((n - 1)*log1p(-1/m)) + u * exp(n*log1p(-1/m))
    cross = (1 - 1/m) * (4*n/m**2 - 1) * exp((n - 2)*log1p(-2/m))
    return diag + cross


if __name__ == '__main__':
    # Good (1953), p.262, §8(iv)，原始频次栏中非零项。
    freq = {1: 126, 2: 22, 3: 5, 4: 4, 5: 3, 6: 4, 8: 3, 9: 1, 10: 1,
            13: 1, 14: 1, 16: 1, 23: 1, 36: 1}
    n = sum(r * f for r, f in freq.items())
    assert (n, sum(freq.values())) == (385, 174)
    print('new:', F(freq[1], n), 'seen:', 1 - freq[1]/n)
    assert predict('AAAB') == F(3, 11) and predict('AABB') == F(5, 18)
    for m, n in ((2, 2), (8, 2), (3, 4), (5, 5)):
        r0, r1 = risks(m, n)
        print(m, n, 'MSE(0):', r0, 'MSE(GT):', r1)
        if m > 2:
            assert abs(n*r1 - scaled(m, n)) < 1e-12

    # Yi–You v1 §2.2：两组分布，比较均值而不是把均值当作实际样本。
    n = 10000
    for groups in ([(5000, 1.2/n), (5000, 0.8/n)], [(9726, 1/9726)]):
        d = sum(size * (1 - exp(n*log1p(-p))) for size, p in groups)
        mass = sum(size * p * exp(n*log1p(-p)) for size, p in groups)
        print('E[D], E[M]:', d, mass)

    # 数值复核，不是对所有分布的风险下界证明。
    lo, hi = 0.0, 1.0
    for _ in range(60):
        u = (lo + hi) / 2
        if u * exp(u) < 2:
            lo = u
        else:
            hi = u
    print('u and K:', u, (1 + u)*exp(-u) - exp(-2*u))
    for n in (100, 1000, 100000):
        m = round(n/u)
        print('m, n, n*MSE(GT):', m, n, scaled(m, n))
