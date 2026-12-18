"""独立复演：各包独立同分布；有限枚举与容斥交叉检查。仅用 Python 标准库。"""

from fractions import Fraction as F
from itertools import combinations, product
from math import prod


def uniform(packs):
    return dict.fromkeys(packs, F(1, len(packs)))


def check(law, k, enumerate_all=True):
    """包名是单字符标签组成的串，所有标签都有正概率。返回 P(T<=k), E[T]。"""
    assert all(w > 0 for w in law.values()) and sum(law.values()) == 1
    labels = set().union(*law)
    done, mean = F(1), F(0)
    for j in range(1, len(labels) + 1):
        for absent in combinations(labels, j):
            q = sum((w for d, w in law.items() if set(d).isdisjoint(absent)), F(0))
            done += (-1)**j * q**k
            mean -= (-1)**j / (1 - q)
    if enumerate_all:
        brute = sum(prod(law[t] for t in word) for word in product(law, repeat=k)
                    if set().union(*word) == labels)
        assert done == brute
    print(k, 'draws:', done, float(done), 'mean:', mean, float(mean))
    return done, mean


def cycle_code(word, cycle):
    """Zderzhikov–Shabanov v1 引理 5.2 在六环上的特例。保留颜色内序号。"""
    remaining, unused = set('123456'), list(cycle)
    tickets = [c + str(i) for c in 'RBG' for i in (1, 2)]
    table = {}
    for color in 'RBG':
        first = min(remaining)
        for edge in unused.copy():
            if first not in edge:
                continue
            ticket = next(t for t in tickets if t[0] == color)
            table[edge] = ticket
            unused.remove(edge)
            tickets.remove(ticket)
            if edge in word:
                remaining.difference_update(edge)
                break
        else:
            raise AssertionError('uncovered label')
    table.update(zip(unused, tickets))
    return tuple(table[t] for t in word)


if __name__ == '__main__':
    die = uniform('123456')
    assert check(die, 12, False)[0] < F(1, 2) < check(die, 13, False)[0]
    assert check(uniform('12 13 14 23 24 34'.split()), 2) == (F(1, 6), F(19, 5))
    assert check(uniform('12 23 34 14'.split()), 2) == (F(1, 4), F(11, 3))
    assert check(uniform('12 34'.split()), 2) == (F(1, 2), F(3))

    cycle = '12 16 23 34 45 56'.split()
    covered = [w for w in product(cycle, repeat=4) if len(set().union(*w)) == 6]
    codes = {cycle_code(w, cycle) for w in covered}
    assert len(codes) == len(covered)
    assert cycle_code(('16', '23', '34', '45'), cycle) == ('R2', 'B1', 'G1', 'B2')
    assert all({t[0] for t in c} == set('RBG') for c in codes)
    print('codes:', len(codes), 'without ticket numbers:',
          len({tuple(t[0] for t in c) for c in codes}))
    assert F(len(codes), 6**4) == check(uniform(cycle), 4)[0]
    assert check(uniform('12 34 56'.split()), 4)[0] == F(576, 6**4)

    # 七种卡、每包三张，比较候选而非求全局最优。
    check(uniform([''.join(t) for t in combinations('1234567', 3)]), 3)
    for p in (F(5, 32), F(1, 6)):
        law = dict.fromkeys(['123', '124', '134', '234'], p)
        law['567'] = 1 - 4*p
        assert check(law, 3)[0] == 36*p*p*(1 - 4*p)
