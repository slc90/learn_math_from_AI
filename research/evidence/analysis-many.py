"""Rational checks for the two-centre envelope, saddle identities and re-centring.

Only finite algebra is tested here, not any convergence or continuum optimum.
"""
from fractions import Fraction as F
from itertools import product


def solve(a, b):
    a = [list(map(F, row)) + [F(v)] for row, v in zip(a, b)]
    for i in range(len(a)):
        j = next(j for j in range(i, len(a)) if a[j][i])
        a[i], a[j] = a[j], a[i]
        a[i] = [t / a[i][i] for t in a[i]]
        for j, row in enumerate(a):
            if j != i:
                a[j] = [s - row[i]*t for s, t in zip(row, a[i])]
    return [row[-1] for row in a]


def mean(p, w):
    return sum(t*y for t, y in zip(p, w))


def cost(x, p, w):
    return (mean([(t-x)**2 for t in p], w) + (mean(p, w)-x)**2)/4


def pair():
    for i in range(-100, 201):
        x = F(i, 100)
        b = min(F(1), max(F(0), 2*x-F(1, 2)))
        val = cost(x, (0, 1), (1-b, b))
        z = 2*x-b
        assert val == min(z*z, (1-z)**2)/4-(x-z)**2/2
        expected = F(1, 16)-(x-F(1, 2))**2/2 if 0 < b < 1 else (x-b)**2/2
        assert val == expected
        for j in range(101):
            w = F(j, 100)
            assert val <= cost(x, (0, 1), (1-w, w))
    assert cost(F(3, 10), (0, 1), (F(9, 10), F(1, 10))) == F(17, 400)


def triangle():
    # Circumcentre of (0,0),(2,0),(0,2) is (1,1). Interior active face.
    points = [(F(0), F(0)), (F(2), F(0)), (F(0), F(2))]
    for i in range(21):
        for j in range(21-i):
            w = [F(20-i-j, 20), F(i, 20), F(j, 20)]
            xy = [F(10+i, 20), F(10+j, 20)]
            q = sum(cost(x, p, w) for x, p in zip(xy, zip(*points)))
            assert q == F(1, 2)-sum((x-1)**2 for x in xy)/2
            # Include a fourth, strictly more distant point (4,4).
            for shift in product(range(-2, 3), repeat=2):
                z = [1+F(t, 10) for t in shift]
                rho2 = min(sum((a-b)**2 for a, b in zip(z, v))
                           for v in points+[(4, 4)])
                assert rho2/4 - sum((a-x)**2 for a, x in zip(z, xy))/2 <= q


def move():
    # A finite integration measure. Old points service one, two or three clients per row.
    xs = [F(i, 20) for i in range(21)]
    old = [F(1, 4), F(1, 2), F(3, 4)]
    weights = []
    for x in xs:
        live = [abs(x-p) <= F(3, 10) for p in old]
        weights.append([F(h, sum(live)) for h in live])
    cols = list(zip(*weights))
    a = [[mean(c, d) + (sum(c) if i == j else 0) for j, d in enumerate(cols)]
         for i, c in enumerate(cols)]
    new = solve(a, [2*mean(xs, c) for c in cols])
    assert sum(cost(x, new, w) for x, w in zip(xs, weights)) < sum(
        cost(x, old, w) for x, w in zip(xs, weights))
    residuals = [0]*len(new)
    for x, w in zip(xs, weights):
        b = mean(new, w)
        ys = [x+(p-b)/2 for p in new]
        assert mean(ys, w) == x
        assert mean([(y-x)**2+(y-p)**2 for y, p in zip(ys, new)], w)/2 == cost(x, new, w)
        for i, (y, p) in enumerate(zip(ys, new)):
            residuals[i] += w[i]*(y-p)
    assert not any(residuals)
    assert max(abs(p-u) for p, u in zip(old, new)) <= 3*F(3, 10)


def speed_limit():
    for L, H in product((F(1, 3), F(2), F(5)), repeat=2):
        for j in range(-80, 81):
            v = F(j, 10)
            g = max(-L, min(L, H*v/2))
            h = H*v*v/4 if abs(v) <= 2*L/H else L*abs(v)-L*L/H
            assert h == g*g/H+L*abs(v-2*g/H)


def cube_bounds():
    """只代入证明中的有限维上下界，不生成 d^(4d) 个点，也不靠浮点数证明极限。"""
    from math import e, exp, expm1, lgamma, log, log1p, pi
    target = 1/(8*pi*e)
    for d in (10, 100, 1000, 10000, 1000000):
        log_v = d*log(pi)/2-lgamma(1+d/2)
        m, delta = d**4, d**-2
        r = exp((2*log(d)-log_v)/d)/m
        h = max(r, d**.5/(2*m))
        assert (d+1)*h < delta
        shell = -expm1(d*log1p(-2*delta))
        assert 0 < shell <= 2/d
        lower = exp(-2*log_v/d)/(4*(d+2))
        upper = 2**(2/d)*((m*r)**2*(1+1/d)/(4*d)+1/(8*(d-1)**2)+shell/24)
        assert target < lower < upper
        print(f'd={d:7d} [{lower:.10f}, {upper:.10f}]')


if __name__ == '__main__':
    pair()
    triangle()
    move()
    speed_limit()
    cube_bounds()
    print('pair: 301 x 101; triangle: 231 x 25; centring: 21 x 3; speed: 9 x 161')
