"""Independent check of Proposition 2, arXiv:2612.25952v1 (Zeping Hao).

Pass a local plain-text copy of the two integer tables of Appendix A as a
single file or via stdin (-). Never accesses the network or loads other code.
Does not check the realization or the open-neighborhood argument.
"""

from fractions import Fraction
from itertools import combinations
from pathlib import Path
import sys


def tables(source):
    text = sys.stdin.read() if source == '-' else Path(source).read_text(encoding='utf-8')
    numbers = list(map(int, text.split()))
    values, weights = numbers[:105], numbers[105:]
    assert len(values) == 105 and max(map(abs, values)) == 218
    assert len(weights) == 140 and max(map(abs, weights)) <= 1000
    return values, weights


def columns(values, triples):
    # Evaluate the polynomial matrix at one large positive integer. Recover
    # each coefficient by balanced radix expansion; no digits can overflow.
    base = 1 << 36
    assert 6 * 5**3 * 218**3 < base // 2
    rows = [[sum(values[21*k + 7*i + j] * base**k for k in range(5))
             for j in range(7)] for i in range(3)]
    for triple in triples:
        (a,b,c), (d,e,f), (g,h,i) = ([row[j] for j in triple] for row in rows)
        number = a*(e*i-f*h) - b*(d*i-f*g) + c*(d*h-e*g)
        digits = []
        for _ in range(13):
            number, r = divmod(number + base // 2, base)
            digits.append(r - base // 2)
        assert number == 0
        yield digits


def matrix(values, weights):
    triples = list(combinations(range(7), 3))
    pos = {triple: i for i, triple in enumerate(triples)}
    cols = list(columns(values, triples))
    assert (cols[0][0], cols[0][12]) == (-1989162, -4893720)
    # H starts as 2 D^T D - I. Add 2 Q from signed Pluecker relations.
    H = [[2 * sum(a*b for a,b in zip(u[:12], v[:12])) - (i == j)
          for j,v in enumerate(cols)] for i,u in enumerate(cols)]
    k = 0
    for I in combinations(range(7), 2):
        for J in combinations(range(7), 4):
            if min(set(I) ^ set(J)) not in I:  # also skips I contained in J
                continue
            for t, j in enumerate(J):
                if j in I:
                    continue
                a = pos[tuple(sorted(I + (j,)))]
                b = pos[J[:t] + J[t+1:]]
                value = 2 * weights[k] * (-1)**(t + sum(r > j for r in I))
                H[a][b] += value
                H[b][a] += value
            k += 1
    assert k == len(weights)
    assert H[0][0] == 336559001699807
    return H


def verify(source):
    H = matrix(*tables(source))
    # Positive pivots of successive rational Schur complements. Their
    # product, not the last Schur pivot alone, is the full determinant.
    det = Fraction(1)
    for i in range(len(H)):
        pivot = H[i][i]
        assert pivot > 0
        det *= pivot
        for j in range(i+1, len(H)):
            ratio = Fraction(H[i][j]) / pivot
            for k in range(j, len(H)):
                H[j][k] -= ratio * H[i][k]
    assert det.denominator == 1
    mod = det.numerator % 1_000_000_007
    assert mod == 642150018
    assert 2 * 36 * 218**3 * (2**12 - 1) < 10**13 - 1  # Lemma 3
    print(f'{len(H)} positive pivots; det(H) mod 1000000007 = {mod}')


if __name__ == '__main__':
    if len(sys.argv) == 1:
        print('Pass a local text file containing both integer tables of Appendix A, or - for stdin.')
    elif len(sys.argv) == 2 and __debug__:
        verify(sys.argv[1])
    else:
        raise SystemExit('Use ordinary Python without -O, with FILE.txt or -')
