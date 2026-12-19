"""Check actual local rules, including false positives if a sum wraps."""

from collections import Counter, defaultdict
from itertools import product
from math import log2


def outputs(m, steps, take=None):
    assert m % 2 == 1
    half = (m + 1) // 2
    allowed = set(sorted(product(range(m), steps))[:take])
    out = Counter()
    for i, j, k in product(range(m), repeat=3):
        a = (i, (k-i)*half % m)  # A does not see j
        b = (i, (j-i) % m)       # B does not see k
        c = ((2*j-k) % m, (k-j) % m)  # C does not see i
        if a in allowed and b in allowed and c in allowed:
            out[a, b, c] += 1
    return out, Counter((w, w, w) for w in allowed)


def layer(r, k):
    by_norm = defaultdict(list)
    for v in product(range(k), repeat=r):
        by_norm[sum(x*x for x in v)].append(sum(x*(2*k-1)**i for i, x in enumerate(v)))
    return max(by_norm.values(), key=len)


def main():
    steps = [0, 1, 3, 4]
    for m in (9, 7):
        got, target = outputs(m, steps)
        print('m', m, 'diagonal', len(target), 'extra', sum((got-target).values()))
        assert not target-got
        assert (got == target) == (m == 9)
        if m == 7:
            assert got[(0, 4), (0, 0), (6, 1)] == 1
    got, target = outputs(9, steps, 32)
    assert got == target and len(got) == 32 and 9**3 < 2**10
    print('5 bits:', 3*log2(9), 'instead of 10')
    for r, k in [(2, 3), (3, 4), (4, 5)]:
        m = (2*k-1)**r
        s = layer(r, k)
        assert len(s)*(1+r*(k-1)**2) >= k**r
        assert 2*max(s) < m
        assert all(x == y or (x+y) % 2 or (x+y)//2 not in s for x in s for y in s)
        if r == 2:
            got, target = outputs(m, s)
            assert got == target
    # Large r: compute only guaranteed counts. Never enumerate all triples here.
    for r in [8, 32, 128]:
        k = 2**r
        m = (2*k-1)**r
        lower = m*k**r // (1+r*(k-1)**2)
        bits = lower.bit_length()-1
        print('r', r, 'guaranteed bits', bits, 'price/bit at most', round(3*log2(m)/bits, 6))


if __name__ == '__main__':
    main()
