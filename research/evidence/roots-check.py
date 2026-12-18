"""Small cyclic cubic counts. Exact arithmetic except the Lagrange demo."""
from cmath import exp
from fractions import Fraction as Q
from itertools import permutations
from math import gcd, isqrt, pi


def D(s, a, b):
    # t^3 - s*t^2 + a*t + b. Two forms of the discriminant.
    delta = s*s*a*a - 4*a**3 + 4*s**3*b - 27*b*b - 18*s*a*b
    n = s*s - 3*a
    j = 2*s**3 - 9*s*a - 27*b
    assert 27*delta == 4*n**3 - j*j
    return delta


def has_root(s, a, b):
    if not b:
        return True
    # A rational root of a monic integral cubic must be an integer dividing b.
    for d in range(1, isqrt(abs(b))+1):
        if b % d == 0:
            for r in (d, -d, b//d, -b//d):
                if ((r-s)*r+a)*r+b == 0:
                    return True
    return False


def fibre(s, a):
    n, j0 = s*s-3*a, 2*s**3-9*s*a
    if n <= 0:
        return []
    w = isqrt(4*n**3 - 1)
    result = []
    for b in range(-((w-j0)//27), (j0+w)//27 + 1):
        disc = D(s, a, b)
        assert disc > 0
        if isqrt(disc)**2 == disc and not has_root(s, a, b):
            result.append(b)
    return result


def aE(m):
    # v2 p. 27, only at m coprime to 3. Count ideals by the local rules.
    assert m > 0 and gcd(m, 3) == 1
    count, p = 1, 2
    while p <= m:
        if p*p > m:
            p = m
        k = 0
        while m % p == 0:
            k += 1
            m //= p
        if p % 3 == 1:
            count *= k+1
        elif k % 2:
            return 0
        p += 1
    return count


def v1(n):
    # v1 Theorem 2: divisor sum and points on the ellipse (not its interior).
    def weight(d):
        w, p = 1, 2
        while p <= d:
            if p*p > d:
                p = d
            if d % p == 0 and p % 3 == 1:
                w *= 3
            while d % p == 0:
                if p % 3 == 2:
                    w = -w
                d //= p
            p += 1
        return w
    u = sum(weight(d) for d in range(1, n+1) if not n % d)
    # 2*n = 3*(x^2+y^2+z^2)-1 for trace one; include all possible x,y.
    bound = isqrt((2*n+1)//3)
    points = sum(1 for x in range(-bound,bound+1) for y in range(-bound,bound+1)
                 if 3*(x*x+y*y+x*y-x-y) == n-1)
    assert 3*u >= points and (3*u-points) % 6 == 0
    return (3*u-points)//6


def v2(n):
    # v2 Theorem 3.
    both, split = aE(n**3), aE(n)
    assert both >= split and (both-split) % 2 == 0
    return (both-split)//2


def norm_pairs(a):
    # Independent construction: w=i+j*omega with N(w)=n^3 and w=1 mod 3R.
    # Thus j=3d and (2i-j)^2+27d^2=4n^3. Include the double-root case.
    n = 1 - 3*a
    m = n**3
    pairs = set()
    bound = isqrt((4*m)//27)
    for d in range(-bound, bound+1):
        j = 3*d
        t = 4*m - 3*j*j
        r = isqrt(t)
        if r*r != t:
            continue
        for J in {r, -r}:
            assert (J+j) % 2 == 0
            i = (J+j)//2
            if i % 3 != 1:
                continue
            assert i*i-i*j+j*j == m
            b, rem = divmod(2-9*a-J, 27)
            assert rem == 0 and D(1, a, b) == d*d
            pairs.add((b, d))
    split = {(b, d) for b, d in pairs if has_root(1, a, b)}
    assert len(pairs) == aE(m) and len(split) == aE(n)
    return pairs - split


def reduced_T(v):
    # coefficients in the basis 1, r, r^2; T(r)=2-r^2, r^3=r^2+2r-1.
    z = [2,0,0,0,0]
    for i, u in enumerate(v):
        for j, w in enumerate(v):
            z[i+j] -= u*w
    for j in (4,3):
        z[j-1] += z[j]
        z[j-2] += 2*z[j]
        z[j-3] -= z[j]
    return tuple(z[:3])


def compare_printed_coefficients():
    # Only a spot check on Euler factors, not a proof about a limiting count.
    assert Q(1,2) + Q(9,8) - Q(7,8) - Q(1,8) == Q(5,8)  # log 3
    for p in (7, 13, 19, 31, 37, 43, 61, 67, 73, 79, 97):
        assert (1 - Q(3,p**2) + Q(2,p**3))/(1-Q(1,p**2)) == 1-Q(2,p*(p+1))
        old = Q(27*(p+1), 4*(p**3-3*p+2))
        new = Q(1,p*p-1) + Q(2*p+1, (p*p-1)*(p+2))
        assert old - new == Q(15*p+39, 4*(p-1)**2*(p+2)) > 0


def roots(a):
    n, j = 1-3*a, 2-9*a-27
    assert D(1, a, 1) > 0 and not has_root(1, a, 1)
    cube = (j+1j*(27*D(1, a, 1))**.5)/2
    omega = exp(2j*pi/3)
    u = cube**(1/3)
    def f(x): return ((x-1)*x+a)*x+1
    r = []
    for power in range(3):
        w = u*omega**power
        x = (1+w+n/w)/3
        assert abs(x.imag) < 1e-12 and abs(f(x)) < 1e-12
        r.append(x.real)
    assert len({round(t,8) for t in r}) == 3
    cubes = [(x+omega*y+omega**2*z)**3 for x,y,z in permutations(r)]
    assert sum(abs(t-cube) < 1e-10 for t in cubes) == 3
    assert sum(abs(t-cube.conjugate()) < 1e-10 for t in cubes) == 3
    invalid = (1+u+omega*n/u)/3
    assert abs(f(invalid)) > 1e-4
    print(f'a={a}: D={D(1,a,1)} J={j}, roots={sorted(round(t,8) for t in r)},',
          f'wrong pairing residual={abs(f(invalid)):.6f}')


if __name__ == '__main__':
    compare_printed_coefficients()
    roots(-2)
    roots(-3)
    assert [D(1, -2, b) for b in range(3)] == [36, 49, 8]
    assert D(4, -32, 64) == 4**6 * 49 and not has_root(4, -32, 64)
    assert fibre(1, -2) == [1] and not fibre(1, -3)
    assert fibre(1, -16) == [-13, 29]
    r = (0,1,0)
    assert reduced_T(r) == (2,0,-1)
    assert reduced_T(reduced_T(r)) == (-1,-1,1)
    assert reduced_T(reduced_T(reduced_T(r))) == r
    for a in range(0, -101, -1):
        n = 1-3*a
        bs = fibre(1, a)
        assert len(bs) == v1(n) == v2(n)
        assert norm_pairs(a) == {(b, sign*isqrt(D(1, a, b))) for b in bs for sign in (-1,1)}
        if a in (0, -2, -3, -16, -30):
            print(f'trace 1: a={a}, n={n}, b={bs}, aE(n^3)={aE(n**3)}, aE(n)={aE(n)}')
    print('101 fixed coefficients: original cubic count = v1 = v2; signed norm pairs agree')
    # H_BS <= 300^3: each orbit has exactly one representative with s=-1,0,1.
    by_trace = {s: sum(len(fibre(s, a)) for a in range(-100, 1)
                       if 0 < s*s-3*a <= 300) for s in (-1,0,1)}
    print('Translation classes at I<=300:', by_trace, sum(by_trace.values()))
    assert by_trace == {-1: 76, 0: 120, 1: 76} and sum(by_trace.values()) == 272
