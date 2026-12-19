"""修灯：用分数枚举短程方案，核对长期决策和学习的反例。无随机抽样。"""

from fractions import Fraction as F
from itertools import product
from math import comb

g, candle = F(1, 2), F(1, 3)
low, high = F(1, 4), F(3, 4)


def play(plan, p):
    """逐夜累计期望；plan 只指定灯尚未亮时的动作，已亮则一直用灯。"""
    dark, total = F(1), F(0)
    for t, action in enumerate(plan):
        total += g**t * ((1 - dark) + dark * (action == '烛') * candle)
        if action == '修':
            dark *= 1 - p
    return total


def finite(p, nights):
    dark = light = F(0)
    for k in range(1, nights + 1):
        choices = (candle + g * dark, g * (p * light + (1 - p) * dark))
        dark, light = max(choices), 1 + g * light
        plans = {''.join(a): play(a, p) for a in product('烛修', repeat=k)}
        for i, action in enumerate('烛修'):
            assert choices[i] == max(v for a, v in plans.items() if a[0] == action)
        if p == high:
            print(k, '烛/修:', *choices, '最优:', *(a for a, v in plans.items() if v == dark))
    return choices


def backup(table, p):
    """三格依次是暗处点烛、暗处修灯、亮处用灯。"""
    dark, light = max(table[:2]), table[2]
    return candle + g * dark, g * ((1 - p) * dark + p * light), 1 + g * light


def best(p):
    fixed = max(candle / (1 - g), 2 * p / (1 + p))
    q = backup((fixed, fixed, F(2)), p)
    assert max(q[:2]) == fixed and backup(q, p) == q
    assert (q[1] > q[0]) == (p > g) and (q[1] == q[0]) == (p == g)
    return q


def update(q, index, observed_next, rate):
    values = list(q)
    tail = q[2] if observed_next == '亮' else max(q[:2])
    target = (candle, F(0), F(1))[index] + g * tail
    values[index] += rate * (target - values[index])
    return tuple(values)


def vote_error(p, n):
    assert n % 2 and p != g
    return sum(comb(n, k) * p**k * (1 - p)**(n - k) for k in range(n + 1)
               if (2 * k > n) != (p > g))


def repeated_exits():
    # Xi–Xie §3.5 的局部核。检验两次独立转移是否共用同一个隐藏离开率。
    rates = (F(1, 8), F(1, 2))
    same = sum(p * p for p in rates) / 2
    different = sum(p * q for p, q in product(rates, repeat=2)) / 4
    assert (same, different) == (F(17, 128), F(25, 256))
    print('两次都离开，同一处/不同处:', same, different)


def main():
    assert finite(high, 3) == (F(7, 12), F(5, 8))
    assert play('修修烛', high) == F(59, 96)
    for i in range(13):
        p = F(i, 12)
        if p != high:
            a, b = finite(p, 3)
            assert b - a == (3 * p - 2) / 6
        best(p)
    left, right = best(low), best(high)
    print('长期三格:', *left, '/', *right)
    assert left == (F(2, 3), F(1, 2), 2) and right == (F(16, 21), F(6, 7), 2)
    assert backup(left, high) == (F(2, 3), F(5, 6), 2)
    a, b = left[0] - left[1], right[1] - right[0]
    mix = b / (a + b)
    assert a * mix == b * (1 - mix) == F(2, 33)
    print('错第一步的代价:', a, b, '两边打平的修灯概率:', mix)
    init = (F(2, 3), F(2, 3), F(2))
    failed = update(init, 1, '暗', g)
    assert failed == left and failed[0] > failed[1]
    for i in range(1, 101):
        assert update(failed, 0, '暗', F(1, i + 1)) == failed
    for n in (1, 5, 9, 21):
        error = vote_error(low, n)
        assert error == vote_error(high, n)
        if n <= 9:
            direct = sum(high**sum(bits) * low**(n - sum(bits))
                         for bits in product((0, 1), repeat=n) if 2 * sum(bits) < n)
            assert direct == error
        print(n, '次独立试修，选错:', error, f'{float(error):.3%}')
    repeated_exits()


if __name__ == '__main__':
    main()
