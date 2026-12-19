"""小图全列举、固定二分的两阶矩与 Fano 补法；不抽样猜渐近阈值。"""

from collections import Counter
from fractions import Fraction
from itertools import combinations, permutations
from math import comb, log, log1p, exp, sqrt


def pentagon():
    cycle = {(1, 2), (2, 3), (3, 4), (4, 5), (1, 5)}
    graph = cycle | {(1, 3)}
    triangles = [set(combinations(t, 2)) for t in combinations(range(1, 6), 3)]
    assert sum(face <= graph for face in triangles) == 1

    def proper(edges, red):
        return all((i in red) != (j in red) for i, j in edges)

    alternative = graph - {(1, 2)}
    for edges in (cycle, alternative):
        assert len(edges) == 5 and not any(face <= edges for face in triangles)
    assert proper(alternative, {1, 2, 4})
    assert not any(proper(cycle, {i for i in range(1, 6) if mask >> (i-1) & 1})
                   for mask in range(32))


def exhaustive(n):
    edges = list(combinations(range(n), 2))
    bit = {e: 1 << i for i, e in enumerate(edges)}
    triangles = [sum(bit[e] for e in combinations(t, 2))
                 for t in combinations(range(n), 3)]
    cuts = [sum(b for (i, j), b in bit.items() if ((s >> i) ^ (s >> j)) & 1)
            for s in range(1 << (n - 1))]
    opt = []
    types, covered, by_size = Counter(), Counter(), Counter()
    left = (1 << (n // 2)) - 1
    first = second = 0
    for g in range(1 << len(edges)):
        b = max((g & c).bit_count() for c in cuts)
        ts = [t for t in triangles if t & g == t]
        if not ts:
            t = g.bit_count()
            bad = t > b
        else:
            # 任一无三角形子图至少删去第一个三角形的一条边。
            # 字典序先取最多边数，平手时保留「存在非二分解」。
            t, bad = max(opt[g ^ e] for e in bit.values() if ts[0] & e)
        opt.append((t, bad))
        assert t >= b and (t == b or bad)
        kind = 'strict' if t > b else ('tie' if bad else 'all')
        types[kind] += 1
        if bad:
            by_size[g.bit_count(), kind] += 1
        union = 0
        for triangle in ts:
            union |= triangle
        if g and union == g:
            covered[kind] += 1
        # 固定左岸，只数其中没有对岸见证的边。
        z = sum(1 for (i, j), e in bit.items() if e & g and (left >> j) & 1
                and not any(g & bit[i, k] and g & bit[j, k]
                            for k in range(n // 2, n)))
        first += z
        second += z * z
    print(n, dict(types), 'covered (nonempty)', dict(covered))
    if n == 5:
        assert by_size == {(5, 'strict'): 12, (6, 'tie'): 60, (7, 'tie'): 60}
    else:
        assert types == {'all': 22544, 'strict': 972, 'tie': 9252}
        assert covered == {'all': 4122, 'tie': 1992}
        # n=6 平分；任意两个不同左岸候选边相交。
        p = Fraction(1, 2)
        mu = 3 * p * (1 - p**2)**3
        m2 = mu + 6 * p**2 * (1 - 2 * p**2 + p**3)**3
        assert mu == Fraction(first, len(opt)) and m2 == Fraction(second, len(opt))
        print('fixed left: E[Z], E[Z²] =', mu, m2)


def strict_example():
    # x=0, u,v,w=1,2,3，各有一对私有邻居；共三个去掉一条边的 K4。
    pairs = [(4, 5), (6, 7), (8, 9)]
    cross = {(i, j) for k, pair in enumerate(pairs, 1) for i in (0, k) for j in pair}
    center = {(1, 2), (2, 3), (1, 3)}
    g = cross | center | set(pairs)
    allowed = cross | {(1, 2), (2, 3)}
    triangles = [set(combinations(t, 2)) for t in combinations(range(10), 3)]
    assert set.union(*(t for t in triangles if t <= g)) == g
    assert not any(t <= allowed for t in triangles)
    b = max(sum(((s >> i) ^ (s >> j)) & 1 for i, j in g) for s in range(512))
    # 互不共边的中心三角与三个 0ab 至少要各删一条。
    assert b == 13 and len(allowed) == len(g) - 4 == 14
    print('all covered on 10 vertices: b, t =', b, len(allowed))


def scales():
    for n in (10**4, 10**6, 10**8):
        p = 1.5 * sqrt(log(n) / n)
        u = comb(n, 2) * p * exp((n - 2) * log1p(-p*p))
        z = comb(n // 2, 2) * p * exp((n // 2) * log1p(-p*p))
        print(f'n={n} E[U]={u:.6f} E[Z]={z:.6f}')


def fano():
    points = range(7)
    lines = [(0, 1, 2), (0, 3, 4), (0, 5, 6), (1, 3, 5),
             (1, 4, 6), (2, 3, 6), (2, 4, 5)]
    assert len({p for e in lines for p in combinations(e, 2)}) == 21
    images = {frozenset(frozenset(s[i] for i in e) for e in lines)
              for s in permutations(points)}
    root = frozenset((0, 1, 2))
    lines_as_sets = list(map(set, lines))
    assert all(any(e <= set(a) or e.isdisjoint(a) for e in lines_as_sets)
               for k in range(8) for a in combinations(points, k))
    counts = []
    for j in range(5):
        a = set(range(3 + j))
        counts.append(sum(root in copy and all(e & a and e - a for e in copy - {root})
                          for copy in images))
    assert counts == [6, 6, 0, 0, 0]
    pi = (counts[0] + 4 * counts[1]) * Fraction(1, 24)
    print('Fano:', counts, 'pi =', pi, 'theta^6 =', Fraction(7, 3) * 16 / pi)


if __name__ == '__main__':
    pentagon()
    exhaustive(5)
    exhaustive(6)
    strict_example()
    scales()
    fano()
