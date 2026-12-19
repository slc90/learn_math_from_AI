"""Affine scans on rectangles; rational lengths and separate real/imaginary sums."""
from fractions import Fraction as Q
from itertools import product


def box(values):
    return [(Q(i), Q(i+1), value) for i, value in enumerate(values) if value]


def affine(pieces, b, a):
    # No amplitude normalisation here; divide squared measurements by |a|.
    assert a
    return sorted((*sorted((b+a*left, b+a*right)), value)
                  for left, right, value in pieces)


def energy(pieces):
    return sum((r-l)*(int(z.real)**2+int(z.imag)**2) for l, r, z in pieces)


def intensity(signal, probe, b, a=1):
    re = im = Q(0)
    for l, r, z in signal:
        for lo, hi, w in affine(probe, b, a):
            width = max(0, min(r, hi)-max(l, lo))
            # Values in this test are small Gaussian integers, exactly represented.
            v = z * w.conjugate()
            re += width * int(v.real)
            im += width * int(v.imag)
    return (re*re+im*im)/abs(a)


def phi(bands, h):
    """Constant positive height bands in frequency, with h>0."""
    assert h > 0
    result = []
    for l, r, p in bands:
        for u, v, q in bands:
            low, high = max(l, u-h), min(r, v-h)
            if low < high:
                result.append((low/h, high/h, p*q))
    return sorted(result)


if __name__ == '__main__':
    real = box([1, -1])
    probe = box([1, 1, 1j, -2-1j])
    g, gc = box([1, 1j]), box([1, -1j])
    assert sum(z for _, _, z in probe) == 0
    assert energy(probe) == 8
    assert affine(affine(probe, 3, 2), 1, -4) == affine(probe, -11, -8)
    scales = [Q(sign*k, 4) for sign in (-1, 1) for k in range(1, 17)]
    count = 0
    for a, j in product(scales, range(-24, 25)):
        b = Q(j, 4)
        assert energy(affine(probe, b, a)) / abs(a) == 8
        assert intensity(g, real, b, a) == intensity(gc, real, b, a)
        count += 1
    print('real-probe collisions tested:', count)
    readings = lambda s: tuple(intensity(s, probe, b) for b in (-3, 1, 0, -1))
    assert readings(g) == (5, 1, 2, 4) and readings(gc) == (5, 1, 2, 0)
    count = 0
    for i, j, k, l in product(range(-2, 3), repeat=4):
        x, y = complex(i, j), complex(k, l)
        s = box([x, y])
        p, q, r, t = readings(s)
        X, Y = p / 5, q
        realpart = (r-X-Y) / 2
        imagpart = (X+Y-t) / 2
        assert (X, Y, realpart, imagpart) == (i*i+j*j, k*k+l*l, i*k+j*l, j*k-i*l)
        assert readings(box([1j*x, 1j*y])) == (p, q, r, t)
        count += 1
    print('two-cell outer products checked:', count)
    far = [box([1, 0, 0, 0, 0, 0, sign]) for sign in (1, -1)]
    for j in range(-25, 33):
        assert intensity(far[0], probe, Q(j, 4)) == intensity(far[1], probe, Q(j, 4))
    assert [intensity(s, probe, 0, 6) for s in far] == [Q(2, 3), 0]
    first = [(Q(2), Q(17, 8), Q(1)), (Q(3), Q(25, 8), Q(1))]
    second = [(Q(-48), Q(-40), Q(1, 16)), (Q(16), Q(24), Q(1, 16))]
    before = phi(first, 1)
    after = phi(first + second, 1)
    target = phi(first + second, 64)
    assert before == first[:1]
    assert target == [(Q(-3, 4), Q(-5, 8), Q(1, 256))]
    assert before[0] in after
    err = sum((r-l)*p*p for l, r, p in after if (l, r, p) not in before)
    assert err == Q(14, 16**4)
    print('two-stage squared error at h=1:', err)
