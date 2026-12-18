"""Small exact SO(3) examples. Offline standard library only; run without -O."""
from fractions import Fraction as Q
from itertools import permutations, product
from math import sin


def matrix(f):
    return tuple(tuple(f(i, j) for j in range(3)) for i in range(3))


def times(a, b):
    return matrix(lambda i, j: sum(a[i][h] * b[h][j] for h in range(3)))


def T(a):
    return tuple(zip(*a))


def minus(a, b):
    return matrix(lambda i, j: a[i][j] - b[i][j])


def bracket(a, b):
    return minus(times(a, b), times(b, a))


def axis(i, c, s):
    # Right-handed rotation in the cyclic plane (i+1, i+2).
    return matrix(lambda j, k: int(j == k) if i in (j, k) else
                  c if j == k else s if (j-k) % 3 == 1 else -s)


def conjugate(r, q):
    return times(times(r, q), T(r))


O = matrix(lambda i, j: 0)
I = matrix(lambda i, j: int(i == j))
A, B, C = [axis(i, 0, 1) for i in range(3)]
X, Y, Z = [matrix(lambda i, j: 0 if i == j else r[i][j]) for r in (A, B, C)]
assert T(times(A, B))[0] == (0, 1, 0)
assert T(times(B, A))[0] == (0, 0, -1)
assert times(times(A, A), times(B, B)) == times(C, C)
assert times(times(B, B), times(A, A)) == times(C, C)
assert bracket(X, Y) == Z and bracket(Y, Z) == X and bracket(Z, X) == Y
assert bracket(bracket(X, Y), Y) == minus(O, X) and bracket(X, bracket(Y, Y)) == O
for t in (0.2, 0.1, 0.05):
    print('angle, score difference, ratio to t^2:', t, sin(t)**2, (sin(t)/t)**2)

# Quadratic harmonics: the action on the symmetric trace-free matrix of p^T Q p.
q = ((1, 0, 0), (0, -1, 0), (0, 0, 0))
p = ((0, 1, 0), (1, 0, 0), (0, 0, 0))
assert bracket(Z, q) == matrix(lambda i, j: 2*p[i][j])
assert bracket(Z, p) == matrix(lambda i, j: -2*q[i][j])
assert conjugate(times(C, C), q) == q and conjugate(times(C, C), p) == p
for k in range(1, 8):
    t = Q(1, k)
    c, s = (1-t*t)/(1+t*t), 2*t/(1+t*t)
    Rz = axis(2, c, s)
    assert conjugate(Rz, q) == matrix(lambda i, j: (c*c-s*s)*q[i][j] + 2*c*s*p[i][j])
    assert conjugate(B, Rz) == axis(0, c, s)
    assert conjugate(T(B), Rz) == axis(0, c, -s)
    W = times(axis(0, c, s), axis(1, c, s))
    assert W[1][0] == s*s and times(axis(1, c, s), axis(0, c, s))[1][0] == 0

# Uniform 24 orientations of a cube; only a second-moment surrogate for Haar.
def cubic_group():
    for perm in permutations(range(3)):
        inv = sum(perm[i] > perm[j] for i in range(3) for j in range(i+1, 3))
        for signs in product((-1, 1), repeat=3):
            if signs[0]*signs[1]*signs[2] == (-1)**inv:
                yield matrix(lambda i, j: signs[i] if perm[i] == j else 0)


G = tuple(cubic_group())
assert len(set(G)) == 24
pairs = tuple(product(range(3), repeat=2))
for i, j in pairs:
    for k, l in pairs:
        assert sum(r[i][j]*r[k][l] for r in G) == 8*int((i, j) == (k, l))
for S in G:
    pieces = [(r, times(T(r), S)) for r in G]
    for i, j in pairs:
        for k, l in pairs:
            lhs = sum(9*r[i][j]*v[k][l] for r, v in pieces)
            assert lhs == 24*3*int(j == k)*S[i][l]
print('Bracket, degree 2, 81 moments and 1944 convolution identities passed.')

# Endpoint appendix, g_1 / sqrt(3): Fourier coefficients and sign test at
# (alpha, beta, gamma) = (pi/2, pi/2, 0). Integrate the squared polynomial
# in cos beta using E[cos beta]=0 in both measures and their second moments.
coeff = {-1: Q(1, 4), 0: Q(1, 2), 1: Q(1, 4)}
assert 3 * sum(x*x for x in coeff.values()) == Q(9, 8)
for second, expected in ((Q(1, 3), 1), (Q(1, 2), Q(9, 8))):
    assert 3 * (1 + second) / 4 == expected
for sign in (1, -1):
    assert sum(float(a)*1j**(sign*(j-1)) for j, a in coeff.items()) == -0.5j*sign
print('g_1: squared means 1 (group), 9/8 (torus); frequency sign test passed.')
