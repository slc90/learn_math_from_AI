"""Exact checks for labelled uniform matchings and one hard-sphere collision."""

from collections import Counter
from fractions import Fraction as F
from math import prod


def matchings(ids):
    if not ids:
        yield ()
        return
    for j in range(1, len(ids)):
        for rest in matchings(ids[1:j] + ids[j+1:]):
            yield ((ids[0], ids[j]),) + rest


def collide(state, pairs):
    out = list(state)
    for i, j in pairs:
        if {state[i], state[j]} == {'E', 'W'}:
            out[i], out[j] = 'N', 'S'
        elif {state[i], state[j]} == {'N', 'S'}:
            out[i], out[j] = 'E', 'W'
    return ''.join(out)


def check_pairs():
    m4 = list(matchings(tuple(range(4))))
    starts = [collide('EEWW', p) for p in m4]
    assert Counter(s.count('N') for s in starts) == {0: 1, 2: 2}
    second = [collide(s, p).count('N') for s in starts for p in m4]
    assert Counter(second) == {0: 5, 2: 4}
    assert all(Counter(collide(s, p)) == Counter('EEWW') for s, p in zip(starts, m4))
    print('four, mean N after reshuffling:', F(sum(second), len(second)))
    # No balance condition in the gain-minus-loss identity.
    for n in (2, 4, 6, 8, 10):
        pairs = list(matchings(tuple(range(n))))
        assert len(pairs) == prod(range(1, n, 2)) == len(set(pairs))
        for e in range(n + 1):
            for w in range(n - e + 1):
                for u in range(n - e - w + 1):
                    s = n - e - w - u
                    z = 'E'*e + 'W'*w + 'N'*u + 'S'*s
                    mean = F(sum(collide(z, p).count('N') for p in pairs), len(pairs))
                    assert mean == u + F(e*w - u*s, n-1)
                    if e == w and u == s:
                        assert mean == F(n, 4) - (u - F(n, 4))/(n-1)
        print('n, matchings:', n, len(pairs))


def check_sphere():
    # Unit normal (1,-1)/sqrt(2); use (1,-1) with squared length 2 instead.
    a, b = (1, 0), (-1, 0)
    normal = (1, -1)
    k = F(sum((x-y)*v for x, y, v in zip(a, b, normal)), sum(v*v for v in normal))
    c = tuple(x - k*v for x, v in zip(a, normal))
    d = tuple(y + k*v for y, v in zip(b, normal))
    assert c == (0, 1) and d == (0, -1)
    assert sum(x*x for x in a+b) == sum(x*x for x in c+d)
    assert tuple(map(sum, zip(a, b))) == tuple(map(sum, zip(c, d)))


if __name__ == '__main__':
    check_pairs()
    check_sphere()
