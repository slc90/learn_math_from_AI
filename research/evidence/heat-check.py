"""Exact checks for the four-cell ring and a single sine mode. Python 3, stdlib only."""
from fractions import Fraction as F
from itertools import product


def mix(*terms):
    return tuple(sum(c * v[j] for c, v in terms) for j in range(4))


def rate(u, ab=1):
    # Edge fluxes clockwise. A,B,C,D have the same heat capacity.
    flow = [w * (u[j] - u[(j + 1) % 4]) for j, w in enumerate((ab, 1, 1, 1))]
    return tuple(flow[j - 1] - flow[j] for j in range(4))


def tick(u):
    return mix((1, u), (F(1, 4), rate(u)))


def sense(u):
    a, b = u[:2]
    a1, b1 = tick(u)[:2]
    return a, b, 4 * b1 - 2 * b - a, 4 * a1 - 2 * a - b


def steer(u):
    # Act on A,B only, just after each exchange. Signed deviations allowed.
    a, b, c, d = tick(u)
    v = -2 * d - c, -2 * c - d, c, d
    p, q, r, s = tick(v)
    assert (r, s) == (0, 0)
    return (v[0] - a, v[1] - b), (-p, -q)


M, X, Y, Z = (1, 1, 1, 1), (1, 0, -1, 0), (0, 1, 0, -1), (1, -1, 1, -1)
for v, k in zip((M, X, Y, Z), (0, -2, -2, -4)):
    assert rate(v) == mix((k, v))
    assert tick(v) == mix((1 + F(k, 4), v))
assert rate(X, ab=2) == (-3, 1, 2, 0)

start = (4, 0, 0, 0)
assert start == mix((1, M), (2, X), (1, Z))
u, left, right = start, (1, 2, 1, 0), (1, 0, 1, 2)
for n in range(1, 21):
    u, left, right = tick(u), tick(left), tick(right)
    assert u == mix((1, M), (F(2, 2**n), X))
    assert left == mix((1, M), (F(1, 2**n), Y))
    assert right == mix((1, M), (F(-1, 2**n), Y))
    if n in (1, 2, 20):
        print(f'tick {n}:', *u)

# Continuous equation, time log(2)/2, using its exact modal factors.
exact = mix((1, M), (1, X), (F(1, 4), Z))
assert exact == (F(9, 4), F(3, 4), F(1, 4), F(3, 4))
print('continuous:', *exact)
for u in product(range(5), repeat=4):
    assert sense(u) == u
    steer(u)
assert steer(start) == ((-4, -2), (1, 1))
print('625 starts checked; controls for pulse:', steer(start))
for k in (1, 2, 4, 10):
    print('sine mode', k, 'inverse gain at log(2):', 2 ** (k * k))
