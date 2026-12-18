"""独立复算两段有限检查。Python 3 标准库；不用网络、结库或作者程序。

1. 有理缠结的分子闭合；分类定理是输入，算术本身不证明它。
2. Lee arXiv:2609.09861v2 §5.1, Appendix H Tables 9–10 的末端筛选。
   输入是论文表格，不从结图推 Floer 校正项，也不验证邻居枚举的完备性。
"""
from collections import Counter
from itertools import combinations, product
from math import gcd


def fraction(twists):
    """从右到左递推连分数；中间分母为零也允许。"""
    p, q = 1, 0
    for a in reversed(twists):
        p, q = a * p + q, p
    return (-p, -q) if p < 0 else (p, q)


def switches(diagram, r):
    """按交叉逐个选点，保留同一扭区里不同选择的重数。"""
    sites = [i for i, a in enumerate(diagram) for _ in range(abs(a))]
    for chosen in combinations(range(len(sites)), r):
        changed = list(diagram)
        for j in chosen:
            i = sites[j]
            changed[i] -= 2 if diagram[i] > 0 else -2
        yield fraction(changed)[0]


def check_diagrams():
    small, large = (5, 1, 4), (5, 1, 2, 1, -2)
    assert fraction(small) == fraction(large) == (29, 5)
    assert fraction((5, -1, 4)) == fraction((3, 1, 2)) == (11, 3)
    assert fraction((3, -1, 2)) == fraction((5, -1, 2, -1, -2)) == (1, 1)
    for diagram, cost in [(small, 3), (large, 2)]:
        for r in range(cost + 1):
            counts = Counter(switches(diagram, r))
            print(diagram, r, dict(sorted(counts.items())))
            assert (counts[1] > 0) == (r == cost)


def candidates():
    # 原表只列半圈，d[k] = d[-k]。下一行依次是 69*d[0] 到 69*d[34]。
    yield 69, [0, 76, 28, -6, -26, -32, -24, -2, 34, 84, 10, 88,
               42, 10, -8, -12, -2, 22, 60, -26, 40, -18, 76, 46,
               30, 28, 40, 66, 106, 22, 90, 34, -8, -36, -50]
    # 33*d[7]、33*d[12] 各有三种候选，一律保留。
    for x, y in product((-32, 1, 34), (-24, 9, 42)):
        yield 33, [0, -2, 58, 48, 34, 16, -6, x, 4, 36, 64, 22, y, -8, 4, 12, 16]


def lens(p, i):
    # 8p * d(L(p,2),i)；Ozsváth–Szabó math/0110170v2, Prop. 4.8，注意取向。
    return (2 * i - p - 1) ** 2 - (4 * p if i % 2 == 0 else 0)


def test_labels(p, vector, sign, a, b):
    # Ni–Wu 1009.4720, Remark 2.10；Lee 式 (16)。只查两条必要条件。
    values = {}
    for i in range(p):
        k = (a * i + b) % p
        diff = lens(p, i) - sign * 8 * vector[min(k, p - k)]
        if diff < 0 or diff % (16 * p):
            return 'not_even_or_negative'
        j = min(i // 2, (p + 1 - i) // 2)
        if values.setdefault(j, diff) != diff:
            return 'inconsistent'
    return 'passes'


def check_obstruction():
    # 正对照：若校正项直接取透镜空间那一列（并移到自共轭标号 0），
    # 逆向移回后所有差为零，应当通过；不能把「一律拒绝」当成证据。
    center = 17
    baseline = [lens(33, (k + center) % 33) // 8 for k in range(17)]
    assert test_labels(33, baseline, 1, 1, -center) == 'passes'
    tally = {69: Counter(), 33: Counter()}
    for p, vector in candidates():
        assert len(vector) == (p + 1) // 2
        for sign in (-1, 1):
            for a in range(p):
                if gcd(a, p) == 1:
                    for b in range(p):
                        tally[p][test_labels(p, vector, sign, a, b)] += 1
    for p, expected in [(69, 6072), (33, 11880)]:
        print(p, sum(tally[p].values()), dict(tally[p]))
        assert sum(tally[p].values()) == expected and not tally[p]['passes']


if __name__ == '__main__':
    check_diagrams()
    check_obstruction()
