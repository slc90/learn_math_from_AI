"""十二格转盘。颜色与近似周期用整数准确判定；余弦才用浮点数。"""

from cmath import exp
from fractions import Fraction
from math import gcd, isqrt, pi, sqrt


def turns(j, start=0, d=1000, scale=1):
    """floor(scale * (start + j*(4+sqrt(2)/d)) / 12)，含负下标。"""
    t = scale * j
    root = isqrt(2*t*t)
    if t < 0:  # 非零整倍的 sqrt(2) 不是整数
        root = -root-1
    return (d*scale*(start+4*j) + root) // (12*d)


def hit(j, start, d=1000):
    return turns(j, start, d, 4) % 4 == 0


def check_clock():
    for step, wants in [(4, (4, 0)), (5, (3, 3))]:
        assert tuple(sum((start+j*step) % 12 < 3 for j in range(12))
                     for start in (1, 3)) == wants
    for start in (1, 3):
        assert all(hit(j, start) == ((start+4*j) % 12 < 3) for j in range(600))
    for n in (600, 900, 1800, 2828, 2829, 6000, 28280, 60000):
        counts = [sum(hit(j, start) for j in range(n)) for start in (1, 3)]
        print(n, counts, [str(h-Fraction(n, 4)) for h in counts])


def check_blocks():
    # q*omega - p 属于 (-1/q, 0)，化为两个根号不等式，平方精确比较。
    q, p, d = 2828, 943, 1000
    assert gcd(q, p) == 1
    k = (12*p-4*q)*d*q
    assert 0 < (k-12*d)**2 < 2*q**4 < k*k and k > 12*d
    assert 0.14 < (k-q*q*sqrt(2))/(12*d) < 0.15
    for start in range(12):
        for offset in (0, 19, q):
            count = sum(hit(offset+j, start) for j in range(q))
            assert abs(count - q//4) <= 1
    # 检查步长本身作红区长度时，次数恰等于过零次数。
    for d in (1, 10, 1000):
        for start in (0, 1, 3, 11):
            hits = 0
            for j in range(4096):
                # (start + (4 + sqrt(2)/d)*j) mod 12 < 4 + sqrt(2)/d
                # 把整数移到右边，单独比较 (j-1)*sqrt(2)。
                right = (12*turns(j, start, d) + 4 - start - 4*j)*d
                if j == 0:
                    inside = right >= 0 or right*right < 2
                else:
                    inside = right > 0 and 2*(j-1)**2 < right*right
                hits += inside
                assert hits == turns(j, start, d) - turns(-1, start, d)


def check_wave():
    # 实部、虚部分别是余弦、正弦；去掉固定的初相位。
    theta = 2*pi*sqrt(2)/4000
    for n in (600, 2828, 2829, 6000):
        direct = sum(exp(1j*theta*j) for j in range(n))/n
        closed = (1-exp(1j*theta*n))/(1-exp(1j*theta))/n
        assert abs(direct-closed) < 1e-11
        print(n, '三重波平均的模', f'{abs(direct):.8f}')


if __name__ == '__main__':
    check_clock()
    check_blocks()
    check_wave()
