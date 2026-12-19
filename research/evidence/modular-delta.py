"""Test Delta coefficients by a finite product, Hecke action and matrix powers."""
from math import comb


def delta(limit):
    a = [0, 1] + [0] * (limit-1)
    for m in range(1, limit):
        # Descend so that all lower inputs still refer to the previous product.
        for n in range(limit, m, -1):
            a[n] += sum((-1)**j * comb(24, j) * a[n-m*j]
                        for j in range(1, min(24, (n-1)//m)+1))
    return a


def hecke(a, p, k):
    return [a[p*n] + (p**(k-1) * a[n//p] if n % p == 0 else 0)
            for n in range((len(a)-1)//p + 1)]


def traces(t, d, r):
    # Powers of [[t,-d],[1,0]] computed by matrix multiplication.
    a, b, c, e = 1, 0, 0, 1
    for _ in range(r):
        a, b, c, e = a*t+b, -a*d, c*t+e, -c*d
    assert a*e-b*c == d**r
    return a+e


if __name__ == '__main__':
    limit = 128
    a = delta(limit)
    assert a[1:7] == [1, -24, 252, -1472, 4830, -6048]
    assert hecke(a, 2, 12)[1:4] == [-24, 576, -6048]
    square = [sum(a[i]*a[n-i] for i in range(n+1)) for n in range(limit+1)]
    assert square[1] == 0 and hecke(square, 2, 24)[1] == 1
    for p in (2, 3, 11):
        t, d = a[p], p**11
        assert all(v == t*a[n] for n, v in enumerate(hecke(a, p, 12)))
        r = 2
        while p**r <= limit:
            assert traces(t, d, r) == a[p**r] - d*a[p**(r-2)]
            r += 1
        roots = [x for x in range(p) if (x*x-x-1) % p == 0]
        assert roots == ([] if p in (2, 3) else [4, 8])
        degree = 2 if not roots else 1
        value = traces(t, d, degree)
        if degree == 2:
            assert 2*d - t*t == -value  # coefficient in H(X)H(-X)
        assert value == {2: -3520, 3: -290790, 11: 534612}[p]
        print('p, T_p^2, T_(p^2), roots, degree, base change:',
              p, t*t, a[p*p], roots, degree, value)
