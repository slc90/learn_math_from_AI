"""Exact checks for routes/information.md. Python 3, standard library only.

All decisions use integers or fractions, not the displayed decimal approximations.
The examples in the last two sections are our own, not figures from a paper.
"""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import log2, sqrt


def first_examples():
    def encode(text, table):
        return ''.join(table['ABCD'.index(x)] for x in text)

    assert encode('AB', ('0', '00')) == encode('BA', ('0', '00')) == '000'
    weights = (4, 2, 1, 1)  # eighths
    table, total = [], 0
    for weight in weights:
        length = 3 - (weight.bit_length() - 1)
        table.append(format(total, '03b')[:length])
        total += weight
    assert table == ['0', '10', '110', '111']
    assert not any(a != b and b.startswith(a) for a, b in product(table, repeat=2))
    assert encode('AAAABBCD', table) == '00001010110111'
    for code in [table, ('00', '01', '10', '11')]:
        lengths = list(map(len, code))
        mean = F(sum(w * d for w, d in zip(weights, lengths)), 8)
        excess = F(sum(w for w, d in zip(weights, lengths) if d > 2), 8)
        print(code, 'mean, excess(2):', mean, excess)


def histograms():
    # counts[d] counts strings of probability 2^-d, NOT their probability mass.
    counts = Counter({0: 1})
    n = 0
    while True:
        n += 1
        new = Counter()
        for d, count in counts.items():
            for length in (1, 2, 3, 3):
                new[d + length] += count
        counts = new
        assert sum(counts.values()) == 4**n
        assert sum(c << (3*n - d) for d, c in counts.items()) == 8**n
        if n <= 6:  # independent direct enumeration including tied probabilities
            assert counts == Counter(map(sum, product((1, 2, 3, 3), repeat=n)))
        yield n, counts


def overflow(n, counts, b, prefix):
    if b < 0:
        return F(1)
    if b >= 2*n:  # all strings fit: no need for an escape branch
        return F(0)
    slots = (1 << (b if prefix else b + 1)) - 1
    missed = 8**n
    for d, count in sorted(counts.items()):
        take = min(slots, count)
        missed -= take << (3*n - d)
        slots -= take
        if not slots:
            break
    return F(missed, 8**n)


def compression():
    # b=0 represents the infimum as R -> 0+; no reported minimum uses R=0.
    first = {}
    for n, counts in histograms():
        if n == 1:
            for prefix in (False, True):
                assert overflow(n, counts, 1, prefix) >= F(1, 8)
                assert overflow(n, counts, 2, prefix) == 0
        if n in (2, 4, 5):
            b = (16*n)//9
            literal = sum(F(c, 2**d) for d, c in counts.items() if d > b)
            best = overflow(n, counts, b, True)
            print('n, b, literal, prefix, framed:', n, b, literal, best,
                  overflow(n, counts, b, False))
            assert best == {2: F(1, 4), 4: F(63, 512), 5: F(67, 256)}[n]
        if n == 2:
            # Compare a fixed-size shortlist test against summing smaller masses.
            p = [F(1, 2**d) for d, c in counts.items() for _ in range(c)]
            assert sum(min(x, F(1, 16)) for x in p) == F(11, 16)
            assert min(1 - sum(p[:i]) + F(i, 16) for i in range(17)) == F(11, 16)
        for prefix, beta in [(False, F(0)), (True, F(0)), (False, F(1, 16)), (False, F(1, 8))]:
            if (prefix, beta) in first:
                continue
            b = ((2 - beta)*n - 4) // 1
            err = overflow(n, counts, b, prefix)
            if err <= F(1, 16):
                first[prefix, beta] = n
                print('prefix, beta, n, b, overflow:', prefix, beta, n, b, float(err))
        if len(first) == 4 or n >= 100:
            break
    assert first == {(False, 0): 21, (True, 0): 27,
                     (False, F(1, 16)): 39, (False, F(1, 8)): 78}
    gap = 2 - 2*log2(sum(sqrt(p/8) for p in (4, 2, 1, 1)))
    print('D_1/2, lower, upper(framed), upper(prefix):', gap, 1/gap, 8/gap+1, 10/gap+1)


def channel():
    # Four equiprobable messages on a binary symmetric channel, p=1/6.
    def error(code, n):
        # For each received y maximize the likelihood over sent words x.
        correct = sum(max(5**(n - bin(x ^ y).count('1')) for x in code)
                      for y in range(2**n))
        return 1 - F(correct, len(code) * 6**n)

    for n in (2, 3, 4):
        errors = [error(code, n) for code in combinations(range(2**n), 4)]
        print('channel n, #codebooks, best average error:', n, len(errors), min(errors))
        assert min(errors) == (F(11, 36) if n < 4 else F(37, 162))
    assert error((0b0000, 0b0011, 0b1101, 0b1110), 4) == F(37, 162)
    cutoff = -log2((1+sqrt(5)/3)/2)
    print('cutoff rate, upper:', cutoff, 4/cutoff+1)


if __name__ == '__main__':
    first_examples()
    compression()
    channel()
