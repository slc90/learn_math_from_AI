"""穷举小模型，精确复核 Kothari (2026) 式 (21)；仅 Python 标准库。"""

from fractions import Fraction as F
from itertools import combinations, product
from math import log


def or_trial(n, promised=False):
    inputs = list(product((0, 1), repeat=n))
    if promised:
        inputs = [x for x in inputs if not any(x) or 2*sum(x) >= n]
    r = 1 if promised else (n+1)//2
    choices = list(combinations(range(n), r))
    errors = []
    for x in inputs:
        # 先定输入，再平均所有等可能的抽法和三面签；0 号签报“有”。
        wrong = sum((any(x[i] for i in sample) or ticket == 0) != any(x)
                    for sample in choices for ticket in range(3))
        errors.append(F(wrong, 3*len(choices)))
    assert max(errors) == F(1, 3)
    if n == 4:
        print('promise', promised, 'inputs', len(inputs), 'probes', r,
              'max error', max(errors), 'per input, lexicographic:', *errors)
    if not promised:
        cost = sum(x.index(1)+1 if any(x) else n for x in inputs)
        assert F(cost, len(inputs)) == 2-F(2, 2**n)


def one_query():
    # 四位中全零权重 3，四个只有一张红的输入权重各 1。
    support = [(0, 0, 0, 0)]*3 + [tuple(i == j for i in range(4)) for j in range(4)]
    scores = []
    for i, a, b in product(range(4), range(2), range(2)):
        scores.append(sum((b if x[i] else a) == any(x) for x in support))
    assert len(scores) == 16 and max(scores) == 4
    print('one-query rules including duplicated constants:', len(scores),
          'best success on weighted inputs', F(max(scores), len(support)))


def half_red_row():
    # 全黑局：只要某一行有两个未看位置，仍可完成为只有那两张红。
    alternatives = [sum(1 << pos for pos in pair) for row in range(4)
                    for pair in combinations(range(4*row, 4*row+4), 2)]
    minimum = min(mask.bit_count() for mask in range(1 << 16)
                  if all(mask & alt for alt in alternatives))
    assert minimum == 12
    print('4 by 4: minimum hitting all', len(alternatives), 'two-red alternatives:', minimum)


def exp_upper(t, terms=12):
    # exp(-t) = 1/exp(t)，正项级数截断后取倒数，只会放大。
    assert t > 0
    part = total = F(1)
    for k in range(1, terms + 1):
        part *= t / k
        total += part
    return 1/total


def check_shrinkage():
    B, g = F('1.52'), F('0.5148')
    # T = A ? B_card : C_card。叶深的对数势只打印数值演示。
    original = (2, 2, 2, 2)
    restricted = ((1, 1), (1, 2, 2), (1, 2, 2))
    def phi(depths):
        return log(sum(B**d for d in depths), 2*B)
    avg_depth = F(sum(map(max, restricted)), 3)
    avg_phi = sum(map(phi, restricted))/3
    target = (1-g/3)*max(original)
    assert avg_depth > target and avg_phi < (1-g/3)*phi(original)
    print('address: depth', avg_depth, 'target', float(target), 'potential', avg_phi)
    for base, gamma, exponent in [(B, g, F('2.943')),
                                   (F('1.51930'), F('0.514833'), F('2.94238'))]:
        c = 1-1/base
        upper = base*(exp_upper(c/gamma, 24) + exp_upper(1/gamma, 24))
        print('B', float(base), 'gamma', float(gamma), 'upper approx',
              float(upper), 'D-exponent', float(1+1/gamma))
        assert upper < 1 and 1+1/gamma < exponent


if __name__ == '__main__':
    for size in range(2, 9):
        or_trial(size)
        or_trial(size, True)
    one_query()
    half_red_row()
    check_shrinkage()
