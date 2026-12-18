"""三条分席规则、梳形小树。标准库，整数或分数；不把有限表当渐近证明。"""

from fractions import Fraction as Q
from itertools import permutations, product


def remainders(p, h, minimum=0, scale=None):
    # 默认按精确份额；历史表可传每席的整人数。最低一席只在复查那三列时用。
    units = [Q(x, scale) if scale else Q(x*h, sum(p)) for x in p]
    a = [max(minimum, int(q)) for q in units]
    order = sorted(range(len(p)), key=lambda i: (a[i] - units[i], i))
    assert 0 <= h-sum(a) <= len(p)
    for i in order[:h-sum(a)]:
        a[i] += 1
    return tuple(a)


def seat_order(p, count, cap, minimum=0):
    a = [minimum]*len(p)
    for h in range(sum(a)+1, count+1):
        possible = (i for i, x in enumerate(p) if not cap or a[i]*sum(p) < h*x)
        winner = max(possible, key=lambda i: Q(p[i], a[i]+1))
        a[winner] += 1
        yield tuple(a)


def inside(S, d):
    """S 是前 h 次收到座位的不同叶子。每个前缀组均满足相对根的配额吗？"""
    return all(abs(d*sum(i <= m for i in S) - m*len(S)) < d for m in range(1,d))


def count(d):
    # 两条发席序列若已选的集合相同，此后的选择完全一样。
    layer = {frozenset(): 1}
    for _ in range(d):
        nxt = {}
        for S, number in layer.items():
            for i in range(1, d+1):
                if i not in S:
                    T = S | {i}
                    if T in nxt or inside(T, d):
                        nxt[T] = nxt.get(T, 0) + number
        layer = nxt
    return sum(layer.values())


def valid(order):
    d = len(order)
    return all(inside(order[:h], d) for h in range(1,d+1))


def historical():
    # Walker 给 Cox 的信，1881-01-17；Serial Set 1968, Table A pp.6,8。
    # 南卡和西弗吉尼亚的人口另用第 299 列的整商和余数反推校读。
    p = (1262794,802564,864686,194649,622683,146654,267351,1539048,
         3078769,1978362,1624620,995966,1648708,940103,648945,934632,
         1783012,1636331,780806,1131592,2168804,452433,62265,346984,
         1130983,5083810,1400047,3198239,174767,4282786,276528,995622,
         1542463,1592574,332286,1512806,618443,1315480)
    assert len(p) == 38 and sum(p) == 49369595
    assert p[31] == 6*165116+4926 and p[36] == 3*165116+123095
    first = (8,5,5,1,4,1,1,9,18,12,10,6,10,6,4,6,11,10,5,
             7,13,3,1,2,7,31,8,19,1,26,2,6,9,9,2,9,4,8)
    seats = list(seat_order(p, 301, False, 1))
    for h, scale, expected in [(299,165116,(8,18,9)), (300,164565,(7,19,10)),
                               (301,164018,(8,19,10))]:
        def trio(row):
            return tuple(row[i] for i in [0,8,33])
        got = remainders(p,h,1,scale)
        row = list(first)
        row[0], row[8], row[33] = expected
        assert got == remainders(p,h,1) == tuple(row)
        assert trio(seats[h-39]) == (8,19,10)
        print(h, 'residues', tuple(q % scale for q in trio(p)),
              'remainder vs priorities', trio(got), trio(seats[h-39]))


def by_range(d):
    """第二种计数：对每个前缀组找出下一名获席者的号码上下限。"""
    layer = {0: 1}
    for h in range(1,d+1):
        nxt = {}
        for S,c in layer.items():
            lo,hi = 1,d
            for m in range(1,d):
                diff = d*(S & ((1<<m)-1)).bit_count() - h*m
                if diff >= 0:
                    lo = m+1  # 不许再给前 m 家
                if diff <= -d:
                    hi = min(hi,m)  # 必须给前 m 家
            for k in range(lo,hi+1):
                bit = 1<<(k-1)
                if not S & bit:
                    nxt[S|bit] = nxt.get(S|bit,0)+c
        layer = nxt
    return sum(layer.values())


def split(weights, h):
    """对折的是叶子数，分的是权重；恰半向左。"""
    if len(weights) == 1:
        return (h,)
    k = len(weights)//2
    p = sum(weights)
    left = (2*h*sum(weights[:k])+p)//(2*p)
    return split(weights[:k], left) + split(weights[k:], h-left)


def check_splits(w):
    p = sum(w)
    height = (len(w)-1).bit_length()
    prev = (0,)*len(w)
    for h in range(1,p+1):
        a = split(w, h)
        assert sum(a)==h and all(y>=x for x,y in zip(prev,a))
        err = [0]
        for x,y in zip(w,a):
            err.append(err[-1]+p*y-h*x)
        assert 2*max(map(abs,err)) <= p*height
        assert max(err)-min(err) <= p*height
        prev = a
    assert prev == w


if __name__ == '__main__':
    historical()
    p = (5,3,1)
    assert [remainders(p,h) for h in [4,5]] == [(2,1,1),(3,2,0)]
    assert list(seat_order(p,5,False))[-2:] == [(3,1,0),(3,2,0)]
    assert list(seat_order((1,2,6),6,False))[-1] == (0,1,5)
    assert list(seat_order((1,2,6),6,True))[-1] == (1,1,4)
    assert inside([4],6) and inside([4,3],6)
    assert not any(inside([4,3,i],6) for i in (1,2,5,6))
    assert valid([1,4,5,2,3,6])
    values = [count(d) for d in range(2,13)]
    for d, expected in enumerate(values[:7],2):
        assert sum(map(valid, permutations(range(1,d+1)))) == expected
    assert values == [2,6,16,80,128,1280,2176,10496,17408,363776,67584]
    print('orders passing every root-relative test, D=2..12:', values)
    counts = [by_range(d) for d in range(2,25)]
    assert counts[:11] == values and min(counts)>0 and counts[-1]==510525440
    print('by constraints, D=13..24:', counts[11:])
    for d in range(1,8):
        for w in product(range(1,4),repeat=d):
            check_splits(w)
    print('checked the split construction on weights 1..3 and 1..7 leaves')
