"""两段图像上的有限有理点；用正数的整数次幂等式查指数段。"""

from fractions import Fraction as Q
from math import gcd, isqrt


def scan(t):
    # 所有 [0,1] 内合格的数及所有 [1,t] 内合格的数。
    small = {Q(a, b) for b in range(1, t + 1) for a in range(b + 1)}
    large = {1 / r for r in small if r}
    arc = {(x, x*x) for x in small if x*x in small}
    tail = set()
    for x in large:
        p, q = x.as_integer_ratio()
        target = 2 ** (p - q)
        for y in large:
            a, b = y.as_integer_ratio()
            if a**q == target * b**q:
                tail.add((x, y))
    return len(large)**2, arc, tail


def check(t):
    tests, arc, tail = scan(t)
    assert arc == {(Q(a, b), Q(a*a, b*b)) for b in range(1, isqrt(t) + 1)
                   for a in range(b + 1) if gcd(a, b) == 1}
    assert tail == {(k + 1, 2**k) for k in range(t.bit_length())}
    assert arc & tail == {(1, 1)}
    # 单独的直线 y=x，交指数段至多两点；二次曲线 y=x² 包住整段 A。
    assert {x for x, y in tail if y == x} == ({1, 2} if t >= 2 else {1})
    assert all(y == x*x for x, y in arc)
    print(t, tests, len(arc), len(tail), len(arc | tail), len(tail - arc))


if __name__ == '__main__':
    print('T tail_trials A E union E_minus_A')
    for bound in (1, 2, 3, 4, 8, 9, 16, 25, 64):
        check(bound)
