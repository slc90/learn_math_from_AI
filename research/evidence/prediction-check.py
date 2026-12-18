"""有限复查；Python 3.10+ 标准库。只读脚本自身，不需数据、网络或求解器。

题源和证明见 prediction-stable.md。六列原始数据来自 Zhou–Rong–Lin
arXiv:2612.25536v2 第 18 页；不输入其第 19 页答案表，另求一套编码。
"""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import comb


def subsets(s):
    return (frozenset(u) for n in range(len(s) + 1)
            for u in combinations(sorted(s), n))


def grid():
    board = set(product(range(1, 5), repeat=2))
    target = set(product(range(2, 5), repeat=2))

    def box(p):
        if not p:
            return set()
        xs, ys = zip(*p)
        return {(x, y) for x, y in board
                if min(xs) <= x <= max(xs) and min(ys) <= y <= max(ys)}

    # 固定目标。按已见的不同正格集合分组；抽样串有序，允许重复。
    def histogram(m, rule):
        counts = Counter()
        for p in subsets(target):
            k = len(p)
            ways = sum((-1)**(k-j) * comb(k, j) * (7+j)**m for j in range(k+1))
            assert ways >= 0 and p <= rule(p) <= target
            counts[len(target - rule(p))] += ways
        assert sum(counts.values()) == 16**m
        return +counts

    def fail(m, rule):
        return F(sum(v for k, v in histogram(m, rule).items() if k > 4), 16**m)

    direct = Counter(len(target - box(set(s) & target))
                     for s in product(board, repeat=4))
    assert direct == histogram(4, box)
    assert fail(4, box) == F(10565, 16384)
    print('box 4:', sorted(direct.items()), 'tail:', fail(4, box),
          'mean risk:', F(sum(k*v for k, v in direct.items()), 16**5))
    for rule, n in ((box, 11), (lambda p: p, 18)):
        assert fail(n-1, rule) > F(1, 10) >= fail(n, rule)
        print('m:', n-1, n, 'tails:', float(fail(n-1, rule)), float(fail(n, rule)))

    q = F(3, 4)
    for m, bound in ((25, lambda n: 101*q**n),
                     (58, lambda n: 4*F(15, 16)**n),
                     (57, lambda n: sum(comb(n, j)*q**(n-j) for j in range(5))),
                     (48, lambda n: comb(8, 4)*q**(4*(n//8)))):
        assert bound(m-1) > F(1, 10) >= bound(m)


COLS = 'a01234'
WORDS = '000111 001100 011100 010011 010001 100110 101110 111011 111001 100010 111000'
ROWS = [frozenset(zip(COLS, w)) for w in WORDS.split()]


def fmt(s):
    return ''.join(dict(s).get(c, '-') for c in COLS)


def intervals(samples):
    # 一列对应一个待覆盖样本；一个候选是 [t,w]，t 为一对，w 为其可实现扩展。
    # 用整数的第 i 位表示候选 i。每一步优先处理剩余选择最少的样本。
    large = sorted((s for s in samples if len(s) >= 2), key=lambda s: (-len(s), sorted(s)))
    options = []
    cover = {s: 0 for s in large}
    for w in large:
        for pair in combinations(sorted(w), 2):
            t = frozenset(pair)
            block = {t | u for u in subsets(w - t)}
            for s in block:
                cover[s] |= 1 << len(options)
            options.append((t, w, block))
    assert len(options) == 1989
    conflict = [0] * len(options)
    for i, (_, _, block) in enumerate(options):
        for s in block:
            conflict[i] |= cover[s]

    def solve(todo, available):
        if not todo:
            return []
        pivot = min(todo, key=lambda s: (cover[s] & available).bit_count())
        choices = cover[pivot] & available
        while choices:
            bit = choices & -choices
            choices -= bit
            i = bit.bit_length() - 1
            t, w, block = options[i]
            tail = solve([s for s in todo if s not in block], available & ~conflict[i])
            if tail is not None:
                return [(t, w)] + tail
        return None

    found = solve(large, (1 << len(options)) - 1)
    assert found is not None and len(found) == len(dict(found)) == 60
    return dict(found)


def compatible(family):
    union = frozenset().union(*family)
    return len(dict(union)) == len(union)


def six_columns():
    samples = {s for h in ROWS for s in subsets(h)}
    assert [sum(len(s) == i for s in samples) for i in range(7)] == [1, 12, 60, 130, 129, 60, 11]
    traces = {d: {tuple(dict(h)[x] for x in sorted(d)) for h in ROWS} for d in subsets(COLS)}
    assert max(len(d) for d in traces if len(traces[d]) == 2**len(d)) == 2
    assert len(traces[frozenset('234')]) == 7

    # 独立于求解器，直接核对区间唯一性、解码一致性和所有中间删法。
    table = intervals(samples)
    table.update({s: s for s in samples if len(s) < 2})
    decode = {t: next(h for h in ROWS if w <= h) for t, w in table.items()}
    encode = {}
    for s in samples:
        (t,) = [t for t, w in table.items() if t <= s <= w]
        assert len(t) <= 2 and s <= decode[t]
        encode[s] = t
    for s, t in encode.items():
        assert all(encode[t | u] == t for u in subsets(s - t))
    print('partial samples:', len(samples), 'stable pair keys:', len(table)-13)
    print('intervals:', ' '.join(f'{fmt(t)}:{fmt(w)}' for t, w in table.items() if len(t) == 2))

    # 三十个可实现的部分样本：每个在其中出现的短消息都有冲突扩展。
    family = {frozenset([('a', b), (str(i), u), (str((i+1) % 5), v)])
              for b in '01' for i in range(5) for u, v in ('00', '01', '11')}
    assert len(family) == 30 and family <= samples
    keys = {t for s in family for t in subsets(s) if len(t) <= 2}
    assert all(not compatible([s for s in family if t <= s]) for t in keys)

    # 另造一张固定顺序表；允许解码到类外。每轮删除可共用一个解码的样本。
    todo = set(samples)
    ordered = []
    while todo:
        for t in sorted((s for s in samples if len(s) <= 3), key=lambda s: (len(s), fmt(s))):
            batch = {s for s in todo if t <= s}
            if batch and compatible(batch):
                ordered.append((t, frozenset().union(*batch)))  # 未定列任填 0
                todo -= batch
                break
        else:
            raise AssertionError('no compatible key')
    assert max(len(t) for t, _ in ordered) == 3
    assert all(s <= next(w for t, w in ordered if t <= s) for s in samples)
    print('conflicting keys:', len(keys), 'priority list length:', len(ordered), 'max key size: 3')


if __name__ == '__main__':
    grid()
    six_columns()
