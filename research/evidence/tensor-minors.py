"""Exact finite checks for tensor-minors.md. All entries stored after scaling."""

from itertools import combinations, product
from math import gcd, log2, sqrt


def det(a):
    b, c, d, e, f, g, h, i, j = a
    return b*(f*j-g*i) - c*(e*j-g*h) + d*(e*i-f*h)


def cofactor(a, k):
    row, col = divmod(k, 3)
    b, c, d, e = [x for i, x in enumerate(a) if i//3 != row and i % 3 != col]
    return (-1)**(row+col) * (b*e-c*d)


def count(n):
    possible = mod_only = total = 0
    for locs in combinations(range(9), n):
        for signs in product([-1, 1], repeat=n):
            total += 1
            a = [4*int(i % 4 == 0) for i in range(9)]
            for p, x in zip(locs, signs):
                a[p] -= x
            # det(a + 32H) = det(a) + 32 sum(cofactor * H) mod 32^2.
            cs = [cofactor(a, k) for k in range(9)]
            mod_only += det(a) % 32 == 0
            if det(a) % (32*gcd(32, *cs)):
                continue
            # Only for these survivors: construct an honest rank-two lift.
            k = next(k for k, c in enumerate(cs) if c and det(a) % (32*c) == 0)
            delta = -det(a) // cs[k]
            assert delta % 32 == 0
            a[k] += delta
            assert det(a) == 0 and cofactor(a, k) != 0
            possible += 1
    return total, mod_only, possible


def main():
    for n, want in enumerate([0, 0, 24]):
        total, mod_only, possible = count(n)
        print(n, 'entries:', total, 'det mod 32:', mod_only, 'actual lifts:', possible)
        assert possible == want
    for q in (1, 3, 8):
        for d in (2, 3, 5):
            m = 2**q
            b = (d-1)*q
            z = [[m**(d-1+j-i) for j in range(d)] for i in range(d)]  # scaled
            assert all(z[i][j] == z[i][0]*z[-1][j] for i, j in product(range(d), repeat=2))
            assert all(z[i][j] % 2**(b+q) == 0 for i, j in combinations(range(d), 2))
            loss = sum(z[i][j]**2 for j, i in combinations(range(d), 2))
            assert loss == sum((d-h)*m**(2*(d-1-h)) for h in range(1, d))
            eps = sqrt(loss/d)/2**b
            assert (1-eps**2)*(q-log2(1+eps))/(q+b) <= 1/d
    eps = 0.9
    old = (1-eps**2)*(1-log2(1 + eps/sqrt(1-eps**2)))
    new = (1-eps**2)*(1-log2(1 + eps))
    assert old < 0 < new
    print('rank fractions, q=1, b=0, eps=.9:', round(old, 6), round(new, 6))


if __name__ == '__main__':
    main()
