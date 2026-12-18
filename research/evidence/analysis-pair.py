"""Independent slices for analysis-pair.md; standard library only.

The first computation uses antiderivatives. The second re-integrates the
two pieces by Simpson's rule after a sine substitution at the round end.
Floating-point checks do not prove the minimization or the error bound.
"""
from math import asin, asinh, cos, fsum, gamma, isclose, pi, sin, sqrt


def ball(d):
    return pi ** (d/2) / gamma(d/2 + 1)


def primitive(d, a, b, sign):
    # integral (a + sign*x^2)^((d-1)/2) on [0,b], a > 0
    if d == 0:
        fn = asinh if sign == 1 else asin
        return fn(min(1., b/sqrt(a)) if sign == -1 else b/sqrt(a))
    if d == 1:
        return b
    return (b * max(0., a+sign*b*b) ** ((d-1)/2)
            + (d-1)*a * primitive(d-2, a, b, sign)) / d


def stationary(d):
    p = (d-1)/2
    def H(k):
        return primitive(d, k-.5, .5, 1) - (k-.25)**(p+1)/(p+1)

    left, right = .5, 1.
    while H(right) > 0:
        right *= 2
    for _ in range(54):
        mid = (left+right)/2
        if H(mid) > 0:
            left = mid
        else:
            right = mid
    k = (left+right)/2
    # half of the volume at u = 1, without any sphere-end cancellation
    half = (ball(d-1)*(primitive(d, k-.5, .5, 1) + primitive(d, k, .5, -1))
            + ball(d)*k**(d/2)/2)
    u = (2*half)**(-1/d)
    c = u*u*k/2
    return k, u, c


def integrate(f, a, b, count=2048):
    h = (b-a)/count
    return h/3 * fsum((1 if j in (0, count) else 2+2*(j%2))*f(a+j*h)
                     for j in range(count+1))


def independently(d, k):
    # Work at half-separation 1, then rescale volume and second moments.
    p = (d-1)/2
    def integral(test):
        def neck(s):
            radius2 = k-.5+s*s
            return radius2**p * test(s, .25-.5*s*s, radius2)

        def cap(theta):
            r = sqrt(k)*sin(theta)
            return (sqrt(k)*cos(theta))**d * test(1+r, .5*r*r, k*cos(theta)**2)

        return 2*ball(d-1)*(integrate(neck, 0, .5)
                            + integrate(cap, -asin(.5/sqrt(k)), pi/2))
    m = integral(lambda s, g, r: 1)
    u = m**(-1/d)
    cost = integral(lambda s, g, r: g + r*(d-1)/(2*(d+1))) * u*u/m
    switch = integral(lambda s, g, r: max(0, s-.5))/m - .5
    return u, cost/d, switch


if __name__ == '__main__':
    print(' d        k           u        E2      two separated balls')
    for d in (1, 2, 3, 4, 5, 8, 12, 16, 32):
        k, u, c = stationary(d)
        u2, err, switch = independently(d, k)
        apart = (2*ball(d))**(-2/d)/(2*(d+2))
        assert c <= d/8 and err < apart and k > .5
        assert isclose(u, u2, rel_tol=2e-10)
        assert isclose(err, c/(d+2), rel_tol=2e-10)
        assert abs(switch) < 2e-10
        if d == 1:
            assert isclose(err, 1/(8*(2+sqrt(3))**2), abs_tol=1e-12)
        if d == 3:
            assert isclose(1/(4*k-1), (3-sqrt(3))/4, abs_tol=1e-12)
        for shift in (-.03, .03):
            assert independently(d, k+shift)[1] > err
        print(f'{d:2}  {k:10.7f}  {u:10.7f}  {err:10.7f}  {apart:10.7f}')
