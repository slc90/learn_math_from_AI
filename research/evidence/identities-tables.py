"""Run: python -I -B research/evidence/identities-tables.py

Finite checks for routes/identities.md. No inference about bases from sampling.
Sources: Shannon, Fig. 5–6; Zhao et al., Prop. 7; Yue–Ren–Gao, §3;
Ma–Yue, arXiv:2610.21605v2, pp. 15, 23, 25–26.
"""
from functools import reduce
from itertools import combinations, product


def rows(size, length):
    return product(range(size), repeat=length)


def relay():
    short = [max(x, min(x, y)) for x, y in rows(2, 2)]
    assert short == [0, 0, 1, 1]
    for w, x, y, z, s, v in rows(2, 6):
        last = min(max(x, z), max(s, 1-w, z), max(1-z, y, min(1-s, v)))
        old = max(w, min(1-w, max(x, y)), last)
        new = max(w, x, y, min(z, 1-s, v))
        assert old == new
    print('relay:', short, 'and 64/64, 13 -> 6 contacts')


def h(x, y):
    # H has labels 1, a, infinity. Internally store 0, 1, 2 marks.
    return min(x + y, 2)


def laws(size, add, mul):
    for x, y, z in rows(size, 3):
        assert add(x, x) == x and add(x, y) == add(y, x)
        assert mul(x, y) == mul(y, x)
        for op in add, mul:
            assert op(op(x, y), z) == op(x, op(y, z))
        assert mul(x, add(y, z)) == add(mul(x, y), mul(x, z))


def factors():
    for size, mul in [(2, min), (3, h), (2, max)]:
        laws(size, max, mul)
    for x, y, z in rows(3, 3):
        assert max(h(x, y), h(y, y)) == max(x, h(y, y))
        assert max(x, h(x, y)) == h(x, y)
        assert max(h(x, y), h(y, z), h(x, z)) == h(h(x, y), z)
    assert max(0, h(0, 1)) != 0 and max(1, min(1, 0)) != min(1, 0)
    for mul in min, max:
        for x, y, z in rows(2, 3):
            assert max(x, mul(y, z), mul(x, y)) == max(x, mul(y, z))
    print('D, H, M: laws OK; the two opposite deletions do not transfer')


def accepted(n, merged=False):
    # Index z by 0, x by 1..n, y by n+1..2n. No star word repeats a letter.
    count = 1 + n + (1 if merged else n)
    p = frozenset(range(1, n+1))
    base = {p} | {frozenset((0, i, n+(1 if merged else i))) for i in p}
    target = p | {0}
    candidates = {frozenset(s) for k in range(1, count+1)
                  for s in combinations(range(count), k)}
    for size, mul in [(2, min), (3, h)]:
        for assignment in rows(size, count):
            def val(word):
                return reduce(mul, (assignment[i] for i in word))
            u = max(map(val, base))
            assert max(u, val(target)) == u
            if u < size-1:
                candidates = {word for word in candidates if val(word) <= u}
    extra = candidates - base
    print('star', n, 'merged' if merged else 'distinct', 2**count + 3**count,
          'rows, extra supports:', sorted(sorted(w) for w in extra))
    if merged:
        assert p | {n+1} in extra
    elif n >= 2:
        assert extra == {target}
    else:
        assert p | {n+1} in extra


# Ma–Yue's C10: Q and B have separate c,w labels, and only top is shared.
# Q: 0,1,2,3 are subsets on two points; 4=w. B: 5=a,6=b,7=c,8=w.
TOP = 9


def plus(x, y):
    if x <= 4 and y <= 4:
        return 4 if 4 in (x, y) else x | y
    if min(x, y) >= 5:
        table = ('55999', '56889', '98789', '98889', '99999')
        return int(table[x-5][y-5])
    return TOP


def times(x, y):
    if x <= 3 and y <= 3:
        return TOP if (x & 1 and y & 2) or (x & 2 and y & 1) else 4
    return 8 if sorted((x, y)) in ([5, 7], [6, 7]) else TOP


def odd(x, y, *cycle, add=plus, mul=times):
    u = mul(x, y)
    for i, t in enumerate(cycle):
        u = add(u, mul(t, cycle[i-1]))
    return u, add(u, x)


def reverse():
    laws(10, plus, times)
    for size, add, mul in [(10, plus, times), (2, max, min)]:
        for a, b, c, x, y in rows(size, 5):
            r, xx = mul(mul(a, b), c), mul(x, x)
            assert add(x, xx) == xx
            assert add(r, xx) == add(r, x)
            assert add(r, mul(y, xx)) == add(r, mul(y, x))
            assert add(add(r, x), mul(x, y)) == add(r, x)
            if size == 10:
                assert r == TOP
                u, v = odd(a, b, c, x, y)
                assert u == v
    assert odd(5, 7, 5, 7, 5, 7) == (8, TOP)
    assert odd(1, 0, 0, 0, 0, add=max, mul=min) == (0, 1)
    print('C10: triangle 100000/100000; square fails; D rejects triangle; (28)-(32) OK')


if __name__ == '__main__':
    relay()
    factors()
    for n in range(1, 5):
        accepted(n)
    accepted(2, merged=True)
    reverse()
