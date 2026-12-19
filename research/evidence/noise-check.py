"""Two noisy cells, then Dirichlet modes in (0, pi)^d, t=1. No sampling."""

from fractions import Fraction as F
from itertools import product
from math import exp, expm1, fsum, isclose, log, pi, sqrt


def cells():
    obs = []
    for a, b, c, d in product((-1, 1), repeat=4):
        x = F(3*a + b, 4) + c
        y = F(a + 3*b, 4) + d
        obs.append(((x+y)/2, (x-y)/2, x))
    variance = []
    for col in zip(*obs):
        assert sum(col) == 0
        variance.append(sum(v*v for v in col) / len(col))
    assert variance == [1, F(5, 8), F(13, 8)]
    print('16 outcomes: mean mode, contrast, first cell (variances):', *variance)


def v(lam, t=1.0):
    return -expm1(-2*lam*t)/(2*lam)


def sensors(n):
    # Even indices vanish at the centre and under uniform spatial averaging.
    odd = range(1, n+1, 2)
    rod = 2/pi * fsum(v(k*k) for k in odd)
    plate, avg, colored = [], [], []
    for j in odd:
        for k in odd:
            lam = j*j + k*k
            term = (2/pi)**2 * v(lam)
            plate.append(term)
            avg.append(term * (4/(pi*pi*j*k))**2)
            colored.append(term / sqrt(lam))
    return rod, fsum(plate), fsum(avg), fsum(colored)


if __name__ == '__main__':
    cells()
    # Independent check: two-step variance update vs. integrating in one go.
    for lam in (1, 2, 10, 1000):
        assert isclose(exp(-2*lam*.75)*v(lam, .25) + v(lam, .75), v(lam))
    print('N     rod         plate       plate avg   colored plate   plate increment')
    prev = (0.,)*4
    for n in (4, 8, 16, 32, 64, 128, 256, 512):
        row = sensors(n)
        assert all(a > b for a, b in zip(row, prev))
        inc = row[1] - prev[1]
        print(f'{n:3d}', *(f'{x:.9f}' for x in row), f'{inc:.9f}' if n > 4 else '-')
        prev = row
    assert abs(inc - log(2)/(4*pi)) < 1e-6
    assert 0 < pi/8 - fsum(1/(pi*k*k) for k in range(1, n+1, 2)) < 1/(pi*n)
