"""数学推理试验读表。只用组级公开汇总和自拟四校例；不拟合原研究模型。"""

from fractions import Fraction as F
from itertools import combinations
from math import comb, isclose, sqrt


def schools(hits):
    """四校各 8 人，观测分组为 AB 对 CD；假定换组不改变任何答案。"""
    assert sum(hits[:2]) == 12 and sum(hits[2:]) == 4
    differences = []
    for a, b in combinations(range(4), 2):
        yes = hits[a] + hits[b]
        differences.append(yes - (sum(hits) - yes))
    print('各校答对', hits, '六种人数差', differences)
    return F(sum(abs(d) >= abs(differences[0]) for d in differences), len(differences))


def individuals():
    """假若从 32 人等概率选 16 人；这不是上面实验的抽签方式。"""
    counts = [comb(16, k) * comb(16, 16 - k) for k in range(17)]
    assert sum(counts) == comb(32, 16)
    tail = sum(ways for k, ways in enumerate(counts) if abs(2 * k - 16) >= 8)
    assert tail == 2 * sum(counts[:5])
    return F(tail, sum(counts))


def read_tables():
    # Flemons 等（2026），表 9、11、12。按表列先记录入组、前测、后测、主分析。
    rows = [(3281, 3121, 2862, 2786), (3010, 2846, 2688, 2587)]
    totals = tuple(map(sum, zip(*rows)))
    assert totals == (6291, 5967, 5550, 5373)
    for start, pre, post, both in rows:
        parts = (both, pre - both, post - both, start - pre - post + both)
        assert min(parts) >= 0 and sum(parts) == start
        print('齐全、仅前、仅后、皆缺（表列差算）:', *parts)
    n, _, end, both = totals
    print('主分析未纳入、无后测、仅有后测:', n - both, n - end, end - both)
    assert (n - both, n - end, end - both) == (918, 741, 177)

    # 以百分之一分为单位，避免十进小数的舍入影响加减法。
    diffs = [a - b for a, b in zip((441, 845, 121, 1125), (433, 821, 124, 1081))]
    assert sum(diffs) == 2532 - 2459 == 73  # 表 14 分项合计对照表 12
    assert sum(diffs) - (1590 - 1610) == 93  # 前后两种测验，不能当成同一把尺
    print('按表中均分相减:', *(d / 100 for d in diffs), '合计:', sum(diffs) / 100)

    # 附录 D 表 1：调整差来自报告，不能从两组均分还原。
    between, within, adjusted = 17.43, 64.91, .84
    sd = sqrt(between + within)
    rho = between / (between + within)
    effect = adjusted / sd
    assert round(sd, 2) == 9.07 and round(effect, 3) == .093 and round(rho, 2) == .21
    print(f'空模型总标准差 {sd:.5f}，组内相关 {rho:.5f}，标准化调整差 {effect:.5f}')
    # 自拟等校规模对照，不是报告的模型标准误。
    for m in (23, 46):
        v = between + within / m
        factor = v / ((between + within) / m)
        assert isclose(factor, 1 + (m - 1) * rho)
        print(f'每校 {m} 人：校均分方差 {v:.4f}，比独立近似大到 {factor:.4f} 倍')

    # 进一步附录 E 表 1：问题解决四项 Q1d、Q3d、Q5c、Q10c 的下三角。
    rs = (12, 16, 9, 24, 10, 13)
    assert len(rs) == comb(4, 2)
    r = F(sum(rs), 100 * len(rs))
    assert r == F(14, 100)
    print('问题解决项内平均相关:', float(r))
    print('旧报告表 7：小样本修正前的标准化差', round(1.181 / sqrt(242.80), 5))


if __name__ == '__main__':
    a = schools((6, 6, 2, 2))
    b = schools((8, 4, 4, 0))
    c = individuals()
    assert a == F(1, 3) and b == F(2, 3) and c < F(1, 20)
    print('按校两例和假想逐人抽签:', a, b, c, f'({float(c):.4%})')
    read_tables()
