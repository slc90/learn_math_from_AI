"""Exact moment tests for a fictitious water tank; no simulated observations."""

from fractions import Fraction as F
from itertools import product


def mean(xs):
    return sum(xs, F(0)) / len(xs)


def cov(xs, ys):
    x0, y0 = mean(xs), mean(ys)
    return mean([(x - x0) * (y - y0) for x, y in zip(xs, ys)])


def variance(xs):
    return cov(xs, xs)


def filter_pair(y1, y2, common):
    first = F(y1, 2)
    if common:
        change = y2 - y1
        return first + change, F(change, 2), first
    innovation = y2 - first
    return (first + F(3, 5) * innovation, innovation / 5,
            first + innovation / 5)


def replay(common):
    # Independent signs match the linear model's first two moments, not its law.
    rows = []
    for a, b, u, w, z, c, d, e, f in product((-1, 1), repeat=9):
        t1 = a + b
        t2 = t1 + u + w
        t3 = t2 + u + z
        y1 = t1 + c + d
        y2 = t2 + (c + d if common else e + f)
        m, rate, smooth = filter_pair(y1, y2, common)
        naive = filter_pair(y1, y2, False)[0]
        rows.append((y1, y2, t2 - m, u - rate, t1 - smooth,
                     t3 - m - rate, t2 - naive))
    old, new, t, r, s, future, wrong = zip(*rows)
    for residual in (t, r, s, future):
        assert mean(residual) == cov(residual, old) == cov(residual, new) == 0
    observed = variance(t), variance(r), cov(t, r), variance(future), variance(wrong)
    if common:
        assert filter_pair(2, 6, True) == (5, 2, 1)
        assert observed == (1, F(1, 2), 0, F(5, 2), F(42, 25))
    else:
        assert filter_pair(2, 6, False) == (4, 1, 2)
        assert observed == (F(6, 5), F(4, 5), F(2, 5), F(19, 5), F(6, 5))
    print('shared' if common else 'independent', 'P_T, P_U, cross, P3, naive MSE:',
          *observed)


def spread():
    # Centered forecasts and independent synthetic instrument perturbations.
    rows = []
    for a, u, w, b, c in product((-1, 1), repeat=5):
        x = 1 + a + u + w
        fixed = x + F(3, 5) * (6 - x)
        perturbed = fixed + F(3, 5) * (b + c)
        rows.append((x, u, a * u, fixed, perturbed))
    x, u, shuffled, fixed, perturbed = zip(*rows)
    assert sorted(u) == sorted(shuffled)
    assert (variance(x), cov(x, u), cov(x, shuffled)) == (3, 1, 0)
    assert mean(fixed) == mean(perturbed) == 4
    assert (variance(fixed), variance(perturbed)) == (F(12, 25), F(6, 5))
    print('same mean:', mean(fixed), 'two spreads (variance):',
          variance(fixed), variance(perturbed))


def exact(p):
    return 3 * p / (1 + 2 * p)


def ed(p):
    return min(F(1), p + F(1, 4))


def distance2(p, q):
    # Two masses at 1 and 2. Compute by pairwise distances, not the reduced loss.
    def cross(a, b):
        return sum(abs(x - y) * wx * wy
                   for x, wx in ((1, 1 - a), (2, a))
                   for y, wy in ((1, 1 - b), (2, b)))
    return 2 * cross(p, q) - cross(p, p) - cross(q, q)


def nonlinear():
    u, high = zip(*[(x, int(i < (3 if abs(x) == 2 else 1)))
                    for x, i in product((-2, -1, 1, 2), range(4))])
    after = [x for x, flag in zip(u, high) if flag]
    assert mean(u) == mean(after) == cov(u, high) == 0
    assert variance(u) == F(5, 2) and variance(after) == F(13, 4)
    grid = [F(i, 16) for i in range(17)]
    for p, q in product(grid, repeat=2):
        assert distance2(p, q) == 2 * (p - q) ** 2
        assert distance2(ed(p), ed(q)) <= distance2(p, q)
        assert distance2(p, q) - q >= distance2(p, ed(p)) - ed(p)
    assert ed(F(1, 2)) == exact(F(1, 2)) == F(3, 4)
    assert ed(F(0)) == F(1, 4) and exact(F(0)) == 0
    assert 8 * exact(F(1, 8)) == F(12, 5)
    for n in (1, 2, 4, 8):
        errors = [distance2(ed(F(sum(bits), n)), ed(F(1, 2)))
                  for bits in product((0, 1), repeat=n)]
        bound = F(1, 2 * n)
        assert mean(errors) <= bound
        if n == 4:
            assert mean(errors) == F(13, 128)
        print(f'N={n}, mean squared energy distance={mean(errors)}, bound={bound}')


if __name__ == '__main__':
    replay(False)
    replay(True)
    spread()
    nonlinear()
