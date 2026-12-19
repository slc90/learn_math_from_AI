"""Finite checks only: signed sums, Gaussian moments, midpoint masks on a bridge."""

from fractions import Fraction as F
from itertools import product
from math import fsum, isclose, prod, sqrt


def scores(x):
    steps = [(a, b - a) for a, b in zip(x, x[1:])]
    q = sum(d * d for a, d in steps)
    left = sum(a * d for a, d in steps)
    middle = sum((a + d * F(1, 2)) * d for a, d in steps)
    assert 2 * middle == 2 * left + q == x[-1] ** 2 - x[0] ** 2
    return left, middle, q


def moments():
    # Four independent half-steps. Each coordinate is 0 or +/-sqrt(3)
    # with weights 4,1,1 over 6. Exact through degree four per coordinate.
    # Working unit sqrt(3/10), so all quadratic quantities are rational.
    total = [F(0)] * 5
    for signs in product((-1, 0, 1), repeat=4):
        weight = F(prod(4 if s == 0 else 1 for s in signs), 6**4)
        a, b, c, d = [s * u for s, u in zip(signs, (1, 1, 2, 2))]
        x = (0, a+b, a+b+c+d)
        left, mid, q = [F(3, 10) * v for v in scores(x)]
        clock = F(3, 10) * (a * (a+b) + (a+b+c) * (c+d))
        values = (left, mid, q, (q-1)**2, (clock-mid)**2)
        total = [t + weight * v for t, v in zip(total, values)]
    assert total == [0, F(1, 2), 1, F(34, 25), F(17, 100)]
    print('E L, E M, E Q, E (Q-1)^2, E (clock-M)^2:', *total)


def bridge():
    # Independently build values on eighths and sweep all 16 midpoint masks.
    results = []
    for signs in product((-1, 1), repeat=7):
        x = [0.0] * 9
        for level in range(3):
            half = 4 >> level
            for k in range(2**level):
                i = half * (2*k+1)
                x[i] = (x[i-half] + x[i+half] + signs[2**level-1+k] * 2**(-level/2)) / 2
        sums = []
        for mask in product((0, 1), repeat=4):
            y = [v for i, v in enumerate(x) if not i % 2 or mask[i//2]]
            sums.append(fsum((a-b)**2 for a, b in zip(y, y[1:])))
        assert isclose(sums[0], 3/4) and isclose(sums[-1], 7/8)
        results.append((min(sums), max(sums)))
    lo, hi = results[0]
    assert all(isclose(a, lo) and isclose(b, hi) for a, b in results)
    assert isclose(lo, (13-2*sqrt(2))/16) and isclose(hi, (13+2*sqrt(2))/16)
    print(f'{len(results)} sign arrays x 16 masks: min {lo:.9f}, max {hi:.9f}')


if __name__ == '__main__':
    assert scores((0, 1, 0)) == (-1, 0, 2)
    assert scores((0, F(1, 2), 1, F(1, 2), 0)) == (F(-1, 2), 0, 1)
    moments()
    bridge()
