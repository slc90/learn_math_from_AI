"""Check rank loss using integer minor gcds, independently of graph pruning."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from math import gcd


def rank(matrix):
    rows = [list(map(Q, row)) for row in matrix]
    r = 0
    for j in range(len(rows[0])):
        i = next((u for u in range(r, len(rows)) if rows[u][j]), None)
        if i is None:
            continue
        rows[r], rows[i] = rows[i], rows[r]
        for u in range(r+1, len(rows)):
            factor = rows[u][j]/rows[r][j]
            if factor:
                rows[u] = [a-factor*b for a, b in zip(rows[u], rows[r])]
        r += 1
    return r


def smith3(x):
    # Return the three Smith factors, including any zeros.
    a, b, c, d, e, f, g, h, i = x
    det = a*(e*i-f*h) - b*(d*i-f*g) + c*(d*h-e*g)
    s = gcd(*x)
    minor = gcd(*(x[3*r+u]*x[3*t+v]-x[3*r+v]*x[3*t+u]
                  for r, t in combinations(range(3), 2)
                  for u, v in combinations(range(3), 2)))
    if not minor:
        assert not det
        return s, 0, 0
    assert minor % (s*s) == 0 and det % minor == 0
    ans = (s, minor//s, abs(det)//minor)
    assert ans[2] % ans[1] == 0
    return ans


def census(b):
    # ell = mL. Adding arbitrary m*2^q multiples to the entries is possible
    # both before and after unimodular integral row and column operations.
    m = 2**b
    counts = {q: Counter() for q in range(1, 3*b+1)}
    for ell in product((-1, 0, 1), repeat=9):
        cost = sum(x*x for x in ell)
        sf = smith3([m*(k % 4 == 0)-x for k, x in enumerate(ell)])
        for q, count in counts.items():
            drop = sum(x % (m << q) == 0 for x in sf)
            assert q*drop <= b*cost
            count[drop] += 1
    assert all(sum(c.values()) == 3**9 for c in counts.values())
    print('grid', m, 'maximal rank-loss censuses:',
          {q: dict(sorted(cnt.items())) for q, cnt in counts.items()})


def sharp(m, r, repeat, size, spare=False):
    # Diagonal sum of identity and cycle blocks, with an optional spare cell.
    assert repeat*(r+1) + int(spare) <= size
    l = [[Q(0)]*size for _ in range(size)]
    g = [[0]*size for _ in range(size)]
    for j in range(repeat):
        start = (r+1)*j
        for i in range(start, start+r):
            l[i][i+1] = Q(1, m)
        g[start+r][start] = m**r
    if spare:
        l[repeat*(r+1)][repeat*(r+1)] = Q(1, m)
    z = [[int(i == j)-l[i][j]-g[i][j] for j in range(size)] for i in range(size)]
    energy = sum(x*x for row in l for x in row)
    assert m*m*energy == r*repeat + int(spare)
    assert rank(z) == size-repeat
    return z


def check():
    for b in (1, 2):
        census(b)
    for m, r, n in product((2, 4, 8, 16), range(1, 4), range(1, 5)):
        sharp(m, r, n, n*(r+1)+1)
    z = sharp(2, 3, 1, 16, True)
    assert [rank(z[i:i+8]) for i in (0, 8)] == [7, 8]
    print('16 by 16: rank', rank(z), 'two row blocks: 7, 8')
    # If the deletion threshold were 4 instead of 3, this mask would survive.
    assert rank([[Q(1, 2), Q(-1, 2)], [Q(-1, 2), Q(1, 2)]]) == 1


if __name__ == '__main__':
    check()
