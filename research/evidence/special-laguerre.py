"""Monic Laguerre tests.  Every comparison uses rational enclosures, not floats."""
from fractions import Fraction as Q
from math import factorial, lcm


def step(prev, cur, a, t=Q(1)):
    n = len(cur)-1
    p = [Q(0)] + cur
    for i, x in enumerate(cur):
        p[i] -= (2*n+a+1)*x
    for i, x in enumerate(prev):
        p[i] -= n*(n+a)*t*t*x
    return p


def family(a, m):
    rows = [[Q(1)], [-a-1, Q(1)]]
    while len(rows) <= m:
        rows.append(step(rows[-2], rows[-1], a))
    # Moments normalised to moment zero = 1.
    moments = [Q(1)]
    for i in range(1, 2*m+1):
        moments.append((i+a)*moments[-1])
    for n, p in enumerate(rows):
        for j in range(n+1):
            value = sum(c*moments[i+j] for i, c in enumerate(p))
            assert value == (0 if j < n else factorial(n)*moments[n])
        for i, c in enumerate(p[:-1]):
            assert (i-n)*c == n*(n+a)*rows[n-1][i]
            assert (i+1)*(i+a+1)*p[i+1] + (n-i)*c == 0
    return rows


def value(p, x):
    y = Q(0)
    for c in reversed(p):
        y = y*x+c
    return y


def isolate(p, old):
    # Find one sign change in each gap between the preceding enclosures.
    # The degree then counts ALL roots.  Raise rather than guess on overlap.
    assert len(p) == len(old)+2 and p[-1] == 1
    scale = lcm(*(c.denominator for c in p))
    coef = [int(c*scale) for c in p]

    def signed(x):
        u, v = x.numerator, x.denominator
        y, d = coef[-1], v
        for c in reversed(coef[:-1]):
            y = y*u + c*d
            d *= v
        return y

    lefts = [Q(0)] + [hi for lo, hi in old]
    rights = [lo for lo, hi in old] + [Q(1)-p[-2]]
    ans = []
    for lo, hi in zip(lefts, rights):
        first = signed(lo)
        assert 0 <= lo < hi and first*signed(hi) < 0
        while hi-lo > Q(1, 2**38):
            mid = (lo+hi)/2
            r = signed(mid)
            if not r:
                lo = hi = mid
            elif r*first > 0:
                lo = mid
            else:
                hi = mid
        assert lo > 0 and signed(lo)*signed(hi) <= 0
        ans.append((lo, hi))
    return ans


def pair(roots, j=1):
    return tuple(x*y for x, y in zip(roots[j-1], roots[-j]))


def less(a, b):
    return a[1] < b[0]


def show(interval):
    scale = 10**7
    lo, hi = interval
    return f'[{int(lo*scale)/scale:.7f},{(int(hi*scale)+1)/scale:.7f}]'


def hermite(n):
    # Physicists' H_n divided by 2**n, no Laguerre input.
    v, w = [Q(1)], [Q(0), Q(1)]
    for k in range(1, n):
        t = [Q(0)] + w
        for i, x in enumerate(v):
            t[i] -= Q(k, 2)*x
        v, w = w, t
    return w


def test():
    checked = 0
    scores = {}
    for a in map(Q, ('-9/10', '-1/2', '0', '1/2', '1', '50')):
        rows = family(a, 10)
        old = []
        for m, p in enumerate(rows[1:], 1):
            roots = isolate(p, old)
            for j in range(1, m//2+1):
                assert less(pair(old, j), pair(roots, j))
                checked += 1
            if 2*abs(a) == 1:
                n = 2*m + int(a > 0)
                h = hermite(n)
                assert h[n%2::2] == p and not any(h[1-n%2::2])
                scores[n] = pair(roots)
            if a == 0 and m <= 6:
                print('degree', m, 'extremes product', show(pair(roots)),
                      'inner pair', show(pair(roots, 2)) if m >= 3 else '-')
            old = roots
    assert checked == 150
    assert less(scores[6], scores[5]) and less(scores[4], scores[6])
    print('certified comparisons:', checked, 'squared Hermite products:',
          [show(scores[n]) for n in (4, 5, 6)])
    rows = family(Q(0), 6)
    old = []
    for p in rows[1:6]:
        old = isolate(p, old)
    start = sorted(old + [(Q(11), Q(11))])
    assert start[-2][0] == 11
    samples = [start]
    for t in map(Q, ('1/2', '3/4', '9/10', '1')):
        samples.append(isolate(step(rows[4], rows[5], Q(0), t), old))
    for t, roots in zip(('0','1/2','3/4','9/10','1'), samples):
        print('t', t, 'outer and inner products:', show(pair(roots)), show(pair(roots, 2)))
    assert less(pair(samples[0]), pair(samples[-1]))
    assert less(pair(samples[-1]), pair(samples[2]))
    assert less(pair(samples[-1], 2), pair(samples[0], 2))
    assert less(pair(old, 2), pair(samples[-1], 2))
    # Hold-out: insertion now lies inside the second pair.
    rows10 = family(Q(0), 11)
    old10 = []
    for polynomial in rows10[1:11]:
        old10 = isolate(polynomial, old10)
    assert old10[1][1] < 21 < old10[-2][0]
    start10 = sorted(old10 + [(Q(21), Q(21))])
    assert pair(start10, 2) == pair(old10, 2)
    mid10 = isolate(step(rows10[9], rows10[10], Q(0), Q(3, 4)), old10)
    end10 = isolate(rows10[11], old10)
    assert less(pair(start10, 2), pair(end10, 2))
    print('n=10 inner pair products at 0, 3/4, 1:',
          [show(pair(r, 2)) for r in (start10, mid10, end10)])
    # Ordinary normalisation L_k=(-1)^k p_k/k!.  Test the old sign at x=0.
    ordinary = [(-1)**i*value(p, Q(0))/factorial(i) for i, p in enumerate(rows)]
    assert -11*ordinary[5]-25*ordinary[4] == -36
    assert -11*ordinary[5]+5*ordinary[4] == -6*ordinary[6] == -6


if __name__ == '__main__':
    test()
