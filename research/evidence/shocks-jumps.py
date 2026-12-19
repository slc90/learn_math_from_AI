"""Exact tests at selected jumps, entropy levels and waiting times, not a PDE solver."""
from fractions import Fraction as F
from itertools import permutations


def sign(u):
    return (u > 0) - (u < 0)


def jump(left, right, speed, density, flux):
    return flux(right)-flux(left) - speed*(density(right)-density(left))


def entropy(left, right, speed, f, k):
    return jump(left, right, speed, lambda u: abs(u-k),
                lambda u: sign(u-k)*(f(u)-f(k)))


def burgers():
    labels = (-1, 0, 1)
    assert [a+(1-a)*F(1, 2) for a in labels] == [0, F(1, 2), 1]
    assert {a+(1-a) for a in labels} == {1}
    f = lambda u: u*u/2
    levels = [F(i, 2) for i in range(-6, 7)]
    count = 0
    for l, r in permutations(levels, 2):
        s = (l+r)/2
        assert jump(l, r, s, lambda u: u, f) == 0
        d = jump(l, r, s, f, lambda u: u**3/3)
        assert d == (r-l)**3/12
        for k in levels + [s]:
            residual = entropy(l, r, s, f, k)
            expected = sign(r-l)*max(0, (k-min(l, r))*(max(l, r)-k))
            assert residual == expected
            count += 1
        if {l, r} == {0, 2}:
            print(f'{l}->{r}: speed={s}, quadratic={d}, k=1: {entropy(l,r,s,f,F(1))}')
    # Nonconvex flux: the symmetric jump passes the quadratic test but not k=1/2.
    cube = lambda u: u**3
    assert jump(F(-1), F(1), 1, f, lambda u: 3*u**4/4) == 0
    assert entropy(F(-1), F(1), 1, cube, F(1, 2)) == F(3, 4)
    print(count, 'Burgers level checks; cubic flux counterexample: 3/4')


def emission():
    # In y = +/- a^2, the incoming and outgoing fronts both have speed a.
    for a in [F(1, 4), F(1, 2), F(1), F(2)]:
        for y, left in [(-a*a, -1/a), (a*a, 1/a)]:
            f = lambda u: y*u*u
            assert jump(left, 0, a, lambda u: u, f) == 0
            for k in (left/2, F(-5), F(0), F(5)):
                assert entropy(left, 0, a, f, k) <= 0
    # At x=+/-1/n^2 the ordinary fluxes differ by 2. The two entropy fluxes
    # coincide for each fixed |k|<n, including the x-dependent correction f(x,k).
    for n in (5, 10, 100):
        for k in range(-4, 5):
            q = [sign(side*n-k)*F(side, n*n)*(n*n-k*k) for side in (-1, 1)]
            assert q[0] == q[1] == 1-F(k*k, n*n)
    for tau in (2, 3, 5):
        a = F(max(4-tau, 0), 2)
        print(f't=4, wait until {tau}: position={a*a}, mass on right={2*a}')


if __name__ == '__main__':
    burgers()
    emission()
