"""Exact finite checks for a two-coordinate coexistence example. No trajectory fitting."""
from fractions import Fraction as F
from itertools import product


def field(x, y, a, b):
    return x * (3 - a*x - b*y), y * (3 - a*y - b*x)


def deterministic():
    grid = tuple(F(i, 10) for i in range(1, 31))
    count = 0
    for a in (F(2), F(1), F(3, 2)):
        b = 3 - a
        assert field(1, 1, a, b) == (0, 0)
        r = 3 - b*3/a
        assert r == {2: F(3, 2), 1: -3, F(3, 2): 0}[a]
        for x, y in product(grid, repeat=2):
            dx, dy = field(x, y, a, b)
            s = x + y
            p = x/s
            dp = (y*dx - x*dy) / s**2
            k = a + 2*(b-a)*p*(1-p)
            assert 1 <= k <= 2 and -(dx + dy)/s**2 == -3/s + k
            assert dp == (b-a)*s*p*(1-p)*(2*p-1)
            v = (1-1/x)*dx + (1-1/y)*dy
            assert v == -a*((x-1)**2 + (y-1)**2) - 2*b*(x-1)*(y-1)
            if a == 2 and x != y:
                assert v < 0 and (p-F(1, 2))*dp < 0
            if a == 1 and x != y:
                assert (p-F(1, 2))*dp > 0
            count += 1
        print(f'a={a}, b={b}: field at (11/10,9/10) =',
              tuple(map(str, field(F(11, 10), F(9, 10), a, b))), f'rare={r}')
    print('state checks:', count)


def reduced_growth(z, beta):
    x, y = z
    return beta[0]-2*x-y, beta[1]-x-2*y


def dot(x, y):
    return sum(a*b for a, b in zip(x, y))


def show(z):
    return '(' + ','.join(map(str, z)) + ')'


def stationary():
    zero = (F(0), F(0))
    for variance in (2, 4, 5):
        beta = (F(2), 3 - F(variance, 2))
        u, v = beta
        m = ((2*u-v)/3, (2*v-u)/3)
        assert reduced_growth(m, beta) == zero
        boundary = [zero, (u/2, F(0)), (F(0), v/2)]
        saturated = []
        for z in boundary + [m]:
            rate = reduced_growth(z, beta)
            assert all(t*r == 0 for t, r in zip(z, rate))
            if min(z) >= 0 and max(rate) <= 0 and z not in saturated:
                saturated.append(z)
        assert saturated == [m if variance == 2 else (1, 0)]
        z = saturated[0]
        rate = reduced_growth(z, beta)
        assert rate == (0, -F(max(variance-4, 0), 2))
        print(f'variance={variance}: m={show(m)}, saturated={show(z)}, rate={show(rate)}')
        if variance == 5:
            clipped = tuple(max(0, t) for t in m)
            assert reduced_growth(clipped, beta)[0] == -F(1, 3)
        if variance != 2:
            continue
        scores = []
        for w in boundary:
            d = tuple(a-b for a, b in zip(w, m))
            score = dot(m, reduced_growth(w, beta))
            assert score == -dot(d, reduced_growth(d, zero)) > 0
            scores.append(score)
        assert scores == [F(8, 3), F(2, 3), F(2, 3)]
        print('boundary scores:', show(scores))
        # Each weight vector is a convex combination of the three boundary laws.
        count = 0
        for i in range(11):
            for j in range(11-i):
                weights = (F(10-i-j, 10), F(i, 10), F(j, 10))
                avg = tuple(dot(weights, col) for col in zip(*boundary))
                rates = reduced_growth(avg, beta)
                assert dot(m, rates) == dot(weights, scores) >= F(2, 3)
                assert max(rates) > 0
                count += 1
        print('mixture checks:', count)


if __name__ == '__main__':
    deterministic()
    stationary()
