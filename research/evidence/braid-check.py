"""Finite checks for braid.md. Python 3 standard library only, no external data."""
from itertools import permutations, product
from collections import defaultdict

S, N = 'ab', '012'
X = S + N
p = {'a': dict(zip(N, '102')), 'b': dict(zip(N, '021'))}


def rule(mode, x, y):
    if x in S and y in N:
        return (p[x][y], x)
    if x in N and y in S:
        return (y, p[y][x])
    if mode == 'freeze':
        return (x, y)
    if mode == 'repair' and x in S:
        return ('ba'[S.index(y)], 'ba'[S.index(x)])
    return (y, x)


def tables(A, f):
    return {(x, y): f(x, y) for x, y in product(A, repeat=2)}


def failures(A, B):
    for x, y, z in product(A, repeat=3):
        u, v = B[x, y]
        s, t = B[v, z]
        j, k = B[y, z]
        l, m = B[x, j]
        if (*B[u, s], t) != (l, *B[m, k]):
            yield (x, y, z)


def nondegenerate(A, B):
    return all(len({B[i, j][0] for j in A}) == len(A) ==
               len({B[j, i][1] for j in A}) for i in A)


def autos(A, B):
    for names in permutations(A):
        h = dict(zip(A, names))
        if all(B[h[x], h[y]] == (h[s], h[t]) for (x, y), (s, t) in B.items()):
            yield ''.join(names)


def weighted(B, xyz, ops):
    states = {xyz: 1}
    for i, t in reversed(ops):  # matrix products act from the right
        out = defaultdict(int, states)
        for k, c in states.items():
            out[k[:i] + B[k[i:i+2]] + k[i+2:]] += t*c
        states = {k: c for k, c in out.items() if c}
    return states


def completions():
    # An involution with bijective first-output rows fixes the second output.
    for rows in product(*(permutations(S if i in S else N) for i in X)):
        L = {s: dict(zip(S, row), **p[s]) if s in S else dict(zip(X, (*S, *row)))
             for s, row in zip(X, rows)}
        inv = {s: {v: u for u, v in L[s].items()} for s in X}
        B = tables(X, lambda x, y: (L[x][y], inv[L[x][y]][x]))
        if nondegenerate(X, B) and not any(failures(X, B)):
            yield B


# Additive group C2 x C3 x (C2)^2, the last coordinate coded by two bits.
A = tuple(product(range(2), range(3), range(4)))


def plus(x, y):
    return ((x[0]+y[0]) % 2, (x[1]+y[1]) % 3, x[2] ^ y[2])


def lam(x, y):
    h, c, _ = x
    k, d, v = y
    # vector codes 1,2,3 have indices -1,0,+1 modulo 3
    w = 0 if v == 0 else (((-1)**h * (v-2) + c + 1) % 3) + 1
    return (k, ((-1)**h * d) % 3, w)


def check_extension():
    circle = tables(A, lambda x, y: plus(x, lam(x, y)))
    inv = {x: {lam(x, y): y for y in A} for x in A}
    assert all(len(row) == 24 for row in inv.values())
    for x, y, z in product(A, repeat=3):
        assert lam(x, plus(y, z)) == plus(lam(x, y), lam(x, z))
        assert lam(circle[x, y], z) == lam(x, lam(y, z))
        assert circle[circle[x, y], z] == circle[x, circle[y, z]]
    C = tables(A, lambda x, y: (lam(x, y), inv[lam(x, y)][x]))
    assert nondegenerate(A, C) and all(C[C[q]] == q for q in C)
    assert not any(failures(A, C))
    g = dict(zip(X, [(1, 2, 0), (1, 1, 0), (0, 0, 1), (0, 0, 2), (0, 0, 3)]))
    for x, y in product(X, repeat=2):
        u, v = rule('repair', x, y)
        assert C[g[x], g[y]] == (g[u], g[v])
    print('extension: 24^3 triples, restriction 5^2 OK')


def check_eight():
    # Militaru 2612.11635v2, Thm 3.12, m=1. Two rows of four symbols each.
    E = tuple(product(range(4), range(2)))
    def L(x, y):
        n = 2*x[0] if x[1] == 0 else 1-2*x[0]
        return ((y[0]+n*y[1]) % 4, y[1])
    B = tables(E, lambda x, y: (L(x, y), L(y, x)))
    assert nondegenerate(E, B) and all(B[B[q]] == q for q in B)
    assert not any(failures(E, B))
    assert [sum(L(x, y) == y for y in E) for x in E] == [8, 4, 4, 4, 8, 4, 4, 4]
    assert [x for x in E if all(B[x, y] == (y, x) and B[y, x] == (x, y)
                                for y in E)] == [(0, 0), (2, 0)]
    print('eight-symbol example: 8^3 triples, fixed and neutral symbols OK')


if __name__ == '__main__':
    for mode in ('old', 'freeze', 'repair'):
        B = tables(X, lambda x, y: rule(mode, x, y))
        assert all(B[B[q]] == q for q in B)
        bad = list(failures(X, B))
        print(mode, len(bad), 'failures; nondegenerate:', nondegenerate(X, B), list(autos(X, B)))
        if mode == 'old':
            assert tuple('ab0') in bad
            continue
        assert not bad
        for u, v, w in [(2, 3, 5), (1, 1, 2), (2, 2, 2)]:
            mismatches = [k for k in product(X, repeat=3)
                          if weighted(B, k, [(0, u), (1, w), (0, v)]) !=
                          weighted(B, k, [(1, v), (0, w), (1, u)])]
            assert bool(mismatches) == (u+v != w)
    assert list(completions()) == [tables(X, lambda x, y: rule('repair', x, y))]
    print('864 row choices: unique involutive nondegenerate completion')
    check_extension()
    check_eight()
