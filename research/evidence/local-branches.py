"""小素数、固定方程的有限层核对。标准库；不拿层数充当无限延拓的证明。"""

from fractions import Fraction as Q
from itertools import product
from math import exp, log, log1p


def layers(p, f, depth):
    old = [0]
    modulus = 1
    for _ in range(depth):
        candidates = sorted(x + j * modulus for x in old for j in range(p))
        modulus *= p
        old = [x for x in candidates if f(x) % modulus == 0]
        # 低层另用全表，既验没漏，也验筛掉的分枝不会复活。
        if modulus <= 4000:
            assert old == [x for x in range(modulus) if f(x) % modulus == 0]
        yield old


def digits():
    for k in range(1, 10):
        m = 5**k
        assert sum(4*5**j for j in range(k)) == (-1) % m == m-1
        # Hensel 第 65 页：3/8 自低位起为 1,3,0,3,0,...
        r = 1 + sum(3*5**j for j in range(1, k, 2))
        assert (8*r-3) % m == 0
    roots = list(layers(5, lambda x: x*x+1, 7))
    assert roots[:4] == [[2, 3], [7, 18], [57, 68], [182, 443]]
    branch = [next(x for x in row if x % 5 == 2) for row in roots]
    assert branch[:5] == [2, 7, 57, 182, 2057]
    assert (2+branch[1]) % 5 and (2-branch[1]) % 25 == 20
    for k, (a, b) in enumerate(zip(branch, branch[1:]), 1):
        m = 5**k
        assert b % m == a and ((a*a+1)//m + 2*a*(b//m)) % 5 == 0
    print('5 : x^2=-1, starts with 2:', branch)
    assert list(layers(2, lambda x: x*x+1, 3)) == [[1], [], []]
    tree = list(layers(2, lambda x: x*x-1, 10))
    for k in range(3, 10):
        m = 2**k
        assert tree[k-1] == [1, m//2-1, m//2+1, m-1]
        assert {x % m for x in tree[k]} == {1, m-1}
    print('2 : x^2=1, mod 2,4,8,16,32:', tree[:5])
    assert next(layers(2, lambda u: 2*u*u+u-2, 1)) == [0]
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31):
        by_factor = []
        for c in (-1, 17, -17):
            row = list(layers(p, lambda x: x*x-c, 5))[-1]
            if row:
                by_factor.append(c)
        assert by_factor and (p not in (2, 3, 5) or by_factor == {2: [17], 3: [-17], 5: [-1]}[p])
        print('p, square candidates surviving mod p^5:', p, by_factor)


def kernels():
    for det, s2, s3 in ((54, 1, 3), (216, 3, 3)):
        for p, s in ((2, s2), (3, s3)):
            assert det % p**s == 0 and det % p**(s+1) != 0
    matrices = (((2, 6), (4, 0)), ((2, 0), (0, 12)), ((2, 0), (0, 8)), ((4, 0), (0, 4)))
    for p in (2, 3):
        rows = []
        for matrix in matrices:
            row = []
            for k in (1, 2, 3, 4):
                m = p**k
                row.append(sum(all((a*x + b*y) % m == 0 for a, b in matrix)
                               for x, y in product(range(m), repeat=2)))
            rows.append(row)
        assert rows[0] == rows[1] == ([4, 8, 8, 8] if p == 2 else [3]*4)
        if p == 2:
            assert rows[2:] == [[4, 8, 16, 16], [4, 16, 16, 16]]
        print('p, kernel sizes for T, diag(2,12), diag(2,8), diag(4,4):', p, rows)


def haar_windows():
    # 固定二次项为 1，穷举 c0,c1；期望的分母是样本数，不乘候选根数。
    for p, top in ((2, 2), (5, 1)):
        for s in range(top+1):
            m = p**(2*s+1)
            residues = [a for a in range(p**(s+1)) if a % p]
            count = 0
            for b, c in product(range(m), repeat=2):
                for a in residues:
                    if (2*a+b) % p**(s+1) and (2*a+b) % p**s == 0 and (a*a+b*a+c) % m == 0:
                        count += 1
            assert Q(count, m*m) == Q((p-1)**2, p**(2*s+2))
            print('p, derivative order, certificates, samples, mean:', p, s, count, m*m, Q(count, m*m))


def rare():
    # Shen 例 4.5 的两根版。位顺序：常数、一次、二次。每个系数独立地以 1/4 加一。
    totals = [Q(0)] * 4
    for bits in product((0, 1), repeat=3):
        c, b, a = (old + bit for old, bit in zip((6, -7, 1), bits))
        d = b*b - 4*a*c
        # 本表只出现五进阶 0、1、2；5 不整除 a,c，存在的根都是单位。
        assert a % 5 and c % 5 and d % 125
        unit_count = 2 if d % 5 in (1, 4) or (d % 25 == 0 and d//25 % 5 in (1, 4)) else 0
        rows = list(layers(5, lambda x: a*x*x+b*x+c, 5))
        assert len(rows[-1]) == (10 if d == 25 else unit_count)
        weight = 3**(3-sum(bits))
        record = [len(row) for row in rows[:3]] + [unit_count]
        print('bits, D, weight/64, counts mod 5,25,125 and in Z5:', ''.join(map(str, bits)), d, weight, record)
        totals = [u + Q(weight, 64)*v for u, v in zip(totals, record)]
    assert totals == [1, Q(171, 64), Q(153, 32), Q(45, 32)]
    print('weighted means:', *(str(a) for a in totals))
    for n in (10, 100, 10000, 1000000):
        # 最后只示范渐近尺度，打印近似值；不在这里造高次多项式。
        p0 = exp((n+1)*log1p(-log(n)/n))
        print(f'n={n}: P(no changes)={p0:.9g}, nP={n*p0:.6f}, (n-2)P={(n-2)*p0:.6f}')


if __name__ == '__main__':
    digits()
    kernels()
    haar_windows()
    rare()
