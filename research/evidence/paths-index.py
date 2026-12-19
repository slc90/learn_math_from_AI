"""Two finite tests of the sphere's fixed-end index, and a torus length check."""

from math import acos, cos, fsum, isclose, log, pi, sin


def cost(length, y, eps):
    # Stations on prescribed meridians. Consecutive stations joined at constant
    # speed by the short great-circle arc. Time horizon = one.
    d = length / (len(y) - 1)
    assert 0 < d < pi and y[0] == y[-1] == 0
    p = [a * eps for a in y]
    return fsum(acos(cos(d)*cos(a)*cos(b) + sin(a)*sin(b))**2
                for a, b in zip(p, p[1:])) * length / (2*d)


def second(length, y):
    d = length / (len(y) - 1)
    return length * fsum((cos(d)*(a*a + b*b) - 2*a*b) / sin(d)
                for a, b in zip(y, y[1:]))


def inertia(length, n, use_jacobi):
    # eigenvalues in the nodal basis: interpolate by Jacobi fields or lines
    d = length / n
    assert d < pi
    values = []
    for k in range(1, n):
        c = cos(k*pi/n)
        values.append(2*(cos(d)-c)/sin(d) if use_jacobi else
                      2*(1-c)/d - d*(2+c)/3)
    return (sum(x < -1e-10 for x in values),
            sum(abs(x) <= 1e-10 for x in values))


def check():
    length = 4*pi/3
    for y in ([0, 1, 0, 0, 0], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0],
              [0, 1, 1, 1, 0], [0, 1, -1, 1, 0]):
        delta = cost(length, y, 0.05) - length**2/2
        numerical = 2*(cost(length, y, 0.0005) - length**2/2) / 0.0005**2
        form = second(length, y)
        print(y, f'delta={delta:.9f} Q={form:.8f}')
        assert isclose(numerical, form, rel_tol=2e-6)
        assert (form < 0) == (delta < 0) == (y[1:4] == [1, 1, 1])
    for ratio in (2/3, 1, 1.01, 4/3, 2, 8/3):
        expected = (sum(k < ratio for k in range(1, 4)), int(ratio in (1, 2)))
        for n in (4, 8, 16):
            exact = inertia(pi*ratio, n, True)
            linear = inertia(pi*ratio, n, False)
            assert exact == expected
            if ratio == 1.01:
                assert linear == (int(n >= 8), 0)
            if ratio == 1:
                assert linear == (0, 0)
            print(f'L/pi={ratio} n={n}  broken geodesic {exact}  linear {linear}')
    for k in (2, 4, 8, 16):
        # Appendix 5.1: cylinder length T, circumference 2 pi. Avoid exp(-T).
        T, speed = 2*pi*k*k, 1/(2*pi*k)
        energy = 0.5*T*2*pi*speed**2
        eta = 0.5
        collar = (T + 2*log(eta))*speed
        assert isclose(energy, 0.5) and isclose(collar, k+log(eta)/(pi*k))
        print(f'k={k} E={energy:.5f} average length={collar:.7f}')


if __name__ == '__main__':
    check()
