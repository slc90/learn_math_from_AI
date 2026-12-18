"""Dimensionless model checks, not structural calculations. Python stdlib only."""
from decimal import Decimal as D, localcontext
from math import cos, fsum, pi, sin, sqrt


def chain(angles, p):
    n = len(angles)
    assert abs(fsum(map(sin, angles))) < 1e-10
    bend = n * fsum((a - b)**2 for a, b in zip(angles, angles[1:])) / 2
    return bend - p * fsum(1 - cos(a) for a in angles) / n


def check_modes():
    for p in (7, 8, 9):
        a = .1
        value = chain([a, -a], p)
        assert abs(value - (4*a*a - p*(1-cos(a)))) < 1e-14
        print(f'p={p}: two links {value:+.9f}')
    print(f'p=9: four links {chain([.1,.04,-.04,-.1],9):+.9f}')
    lo, hi = .01, pi/2
    for _ in range(55):
        mid = (lo+hi)/2
        if 8*mid < 9*sin(mid):
            lo = mid
        else:
            hi = mid
    assert abs(8*mid-9*sin(mid)) < 1e-13
    print(f'p=9: two-link stationary angle {mid:.9f}')
    for n in (2, 3, 4, 16, 64):
        # Independently apply each row of the end-corrected difference operator.
        v = [cos((i+.5)*pi/n) for i in range(n)]
        w = [v[0], *v, v[-1]]
        lam = 4*n*n*sin(pi/(2*n))**2
        err = max(abs(n*n*(2*w[j]-w[j-1]-w[j+1])-lam*w[j]) for j in range(1,n+1))
        assert err < 1e-10
        print(f'n={n:2}: threshold={lam:.9f}')
    for p in (9, pi*pi, 11):
        # Composite midpoints for the continuum trial, not the discrete energy.
        def density(x):
            return .5*(.1*pi*sin(pi*x))**2 - p*(1-cos(.1*cos(pi*x)))
        de = fsum(density((j+.5)/4096) for j in range(4096))/4096
        assert (de < 0) == (p > pi*pi)
        print(f'p={p:.6f}: smooth trial {de:+.9f}')


def layer(ratio, direction):
    # Bigoni, Misseroni & Piccolroaz (2026), (13)/(14): tau<0; wavelength=2L.
    # Return a nonzero sign-changing root, not a proof of root count.
    z = D('3.1415926535897932384626433832795028841971693993751')/ratio
    euler = z*z/3
    def residual(compression):
        t = -compression
        y = z*((2+direction*t)/(2-direction*t)).sqrt()
        c = (32-16*t+4*t**3-t**4)/(8*(2-t)*(4-t*t).sqrt())
        a, b = z.exp(), y.exp()
        return 1-(a+1/a)*(b+1/b)/4+c*(a-1/a)*(b-1/b)/4
    left, right = euler/10, euler*14/10
    assert 0 < left < right < 2 and residual(left) > 0 > residual(right)
    for _ in range(80):
        mid = (left+right)/2
        if residual(mid) > 0:
            left = mid
        else:
            right = mid
    assert residual(left) > 0 >= residual(right)
    return (left+right)/2, euler


def check_layer():
    for r in (2, 4, 12, 40):
        values = []
        with localcontext() as ctx:
            for ctx.prec in (48, 64):
                axial, approx = layer(r, 1)
                transverse, _ = layer(r, -1)
                values.append((axial, transverse, approx))
        assert max(abs(a-b) for a,b in zip(*values)) < D('1e-19')
        print(f'L/h={r:2}: axial={axial:.9f} transverse={transverse:.9f} limit={approx:.9f}')


def check_cells():
    # Ye, Piccolroaz & Bigoni, model (i), (193), m=1, (Fig. 11; Fig. 8 parameters).
    for chi, delta, h in ((.08, .02, 0), (.0001, .1, .01)):
        disc = 1+16*h*delta-pi*pi*chi
        for sign in (1, -1):
            eff = (-1+sign*sqrt(disc))/2
            p = eff-2*h
            if 1+eff <= 2*delta:
                continue
            assert abs(eff*(1+eff)-4*h*delta+pi*pi*chi/4) < 1e-14
            print(f'chi={chi}: p={p:+.9f}, p_eff={eff:+.9f}')
            # Model (ii), eqs. (114), (116), for the same continuum mode.
            d2 = 1-pi*pi*chi-32*h*h*delta*(1-2*delta)
            p2 = (-1-4*h*(1-2*delta)+sign*sqrt(d2))/2
            f2 = (1-2*delta)*(p2+2*h)*(1+p2+2*h)+2*delta*p2*(1+p2)
            assert abs(f2+pi*pi*chi/4) < 1e-14
            assert (abs(p2-p) < 1e-14) == (h == 0)
            print(f'model (ii) p={p2:+.9f}')


if __name__ == '__main__':
    check_modes()
    check_layer()
    check_cells()
