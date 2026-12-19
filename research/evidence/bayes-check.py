"""两张纸条：枚举有限样本，另算渐近公式；不生成伪随机数。"""

from fractions import Fraction as F
from itertools import product
from math import fsum, isclose, prod, sqrt
from statistics import NormalDist

SLOW, FAST = F(1, 4), F(3, 4)
GAUSS = NormalDist()
Z = GAUSS.inv_cdf(0.975)


def weight(x, q):
    return prod(q / 2 if y else 1 - q for y in x)


def infer(x, prior=F(1, 2)):
    def joint(y):
        return (1 - prior) * weight(y, SLOW) + prior * weight(y, FAST)

    post = prior * weight(x, FAST) / joint(x)
    prediction = {y: joint(x + (y,)) / joint(x) for y in (-2, 0, 2)}
    assert sum(prediction.values()) == 1
    assert sum(y * w for y, w in prediction.items()) == 0
    jump = 1 - prediction[0]
    assert jump == (1 - post) * SLOW + post * FAST
    twice = sum(joint(x + pair) for pair in product((-2, 2), repeat=2)) / joint(x)
    assert twice - jump**2 == post * (1 - post) * (FAST - SLOW)**2
    return post, jump, twice


def mixture(x):
    # Huggins–Miller §3.1，先验和模型方差均取 1，重抽长度等于原样本量。
    n = len(x)
    conditional = F(1, n + 1)
    centers = [F(sum(sample), n + 1) for sample in product(x, repeat=n)]
    center = sum(centers) / len(centers)
    extra = sum((u - center)**2 for u in centers) / len(centers)
    assert center == F(sum(x), n + 1)
    assert extra == sum((y - F(sum(x), n))**2 for y in x) / (n + 1)**2
    return conditional + extra


def coverage(n):
    # 真发生器每次等概率吐 ±2；给定 k 个正号，所有记录的区间相同。
    # 用分位数的两侧近似重算一遍，验证判边没有受舍入影响。
    def count(z):
        mean_radius = z / sqrt(n + 1)
        pred_radius = z * sqrt(1 + 1 / (n + 1))
        mean_hits, pred_hits, ways, total = 0, 0, 1, 0
        for k in range(n + 1):
            m = (4 * k - 2 * n) / (n + 1)
            mean_hits += ways * (abs(m) <= mean_radius)
            pred_hits += ways * ((abs(2 - m) <= pred_radius) + (abs(-2 - m) <= pred_radius))
            total += ways
            ways = ways * (n - k) // (k + 1)
        assert total == 2**n
        return F(mean_hits, total), F(pred_hits, 2 * total)

    result = count(Z)
    assert count(1.95996398453) == result == count(1.95996398455)
    if n <= 10:
        records = list(product((-2, 2), repeat=n + 1))
        a = b = 0
        for *x, y in records:
            a += sum(x)**2 <= Z**2 * (n + 1)
            b += (sum(x) - (n + 1) * y)**2 <= Z**2 * (n + 1) * (n + 2)
        assert result == (F(a, len(records)), F(b, len(records)))
    return result


def limit(ratio):
    return 2 * GAUSS.cdf(Z * sqrt(ratio)) - 1


def main():
    a, b = (0, 0), (-2, 2)
    assert infer(a) == (F(1, 10), F(3, 10), F(9, 80))
    assert infer(b) == (F(9, 10), F(7, 10), F(41, 80))
    assert infer(b, F(1, 10))[:2] == (F(1, 2), F(1, 2))
    assert infer(a + b)[:2] == (F(1, 2), F(1, 2))
    assert (mixture(a), mixture(b)) == (F(1, 3), F(11, 9))
    for x in (a, b):
        print(x, '快档后验、下笔跳、连续两跳、混合后验方差:', *infer(x), mixture(x))
    print('实际为 ±2：样本数、均值覆盖、下一笔覆盖')
    for n in (2, 10, 100, 1000, 10000):
        mean, pred = coverage(n)
        print(n, f'{float(mean):.4%}', f'{float(pred):.4%}')
    for q in (SLOW, FAST, F(1)):
        print('跳的概率', q, '覆盖极限:', f'{limit(1 / (4 * q)):.4%}', f'{float(1 - q):.4%}')
    assert isclose(limit(1), .95)
    # Wang–Fong–Frazier §3.2；核对归一化增量方差，及推论 1 的数字。
    n, end = 1000, 100000
    factor = n * fsum(1 / t**2 for t in range(n + 1, end + 1))
    assert n / (n + 1) - n / (end + 1) <= factor <= 1 - n / end
    print('递推方差因子:', f'{factor:.6f}')
    for kappa in (.25, .5, 1):
        print('κ =', kappa, '直接起步、重抽起步覆盖极限:',
              f'{limit(kappa):.4%}', f'{limit(1 + kappa):.4%}')


if __name__ == '__main__':
    main()
