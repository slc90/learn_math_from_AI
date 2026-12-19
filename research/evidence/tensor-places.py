"""Integer traces and nonlogarithmic local loss factors; see tensor-places.md."""

from fractions import Fraction as F
from math import isqrt, prod


def compare(a, b):
    """Sign of a + b sqrt(5), without evaluating the irrational number."""
    if a < 0:
        return -compare(-a, -b)
    if b >= 0:
        return int(a > 0 or b > 0)
    return (a*a > 5*b*b) - (a*a < 5*b*b)


def traces():
    u, t = 2, 6
    a, c = 3, 1
    for n in range(1, 101):
        # (3+sqrt(5))^n = a + c sqrt(5).
        assert 2*a == t and a*a-5*c*c == 4**n and t % 2**n == 0
        m = (t-1) // 4**n
        assert compare(1-m*a, m*c) > 0
        assert compare((m+1)*a-1, -(m+1)*c) > 0
        if n >= 16:
            b = isqrt(n)
            g = m*t
            z = F(1-g) - F(1, 2**b)
            # z < -m*(a+c sqrt(5)) < z+2^(-b)
            assert compare(-m*a-z, -m*c) > 0
            assert compare(1-g+m*a, m*c) > 0
            assert 1-z-g == F(1, 2**b) and g % 2**n == 0
            if n == 16:
                print('trace at 16:', m, t, g, z, 1-z-g)
        u, t = t, 6*t-4*u
        a, c = 3*a+5*c, a+3*c


def size(d, p):
    assert d > 0 and p in (2, 3)
    val = F(1)
    while d % p == 0:
        d //= p
        val /= p
    return val


def main():
    traces()
    rows = ((2, 6), (4, 0))
    assert sum(x*x for row in rows for x in row) == 56
    x, y = rows[0]
    a, c = rows[1]
    assert a-2*x == y-3*x == 0
    diag = (x, 2*y-c)
    assert diag == (2, 12)
    for scale in (1, 2, 5):
        factors = [2 / sum(size(d, p)**scale for d in diag) for p in (2, 3)]
        total = prod(factors)
        assert total**2 <= 24**scale < 56**scale
        assert prod(size(24, p)**(-scale) for p in (2, 3)) == 24**scale
        if scale == 1:
            assert total == 4
        if scale == 2:
            assert total == F(288, 25)
        print('scale', scale, 'factors', *factors, 'product', total)


if __name__ == '__main__':
    main()
