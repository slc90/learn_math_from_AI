"""Exact counts and areas for three strips. Only the standard library is used."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations


def dots(h):
    counts = Counter((x, m*x+b) for x in range(-2, 3)
                     for m, b in [(1, 0), (-1, 0), (0, h)])
    return len(counts), sum(counts.values()), sum(c*c for c in counts.values())


def common(strips):
    # Vertical sections of strips have length 1. Their intersection has length
    # (1 - max(center) + min(center))_+. Split at every possible change of slope.
    knots = {F(-2), F(2)}
    for (m, b), (n, a) in combinations(strips, 2):
        for d in (-1, 0, 1):
            x = F(d+a-b, m-n)
            if -2 < x < 2:
                knots.add(x)

    def section(x):
        centers = [m*x+b for m, b in strips]
        return max(F(0), 1-max(centers)+min(centers))

    xs = sorted(knots)
    return sum((b-a)*(section(a)+section(b))/2 for a, b in zip(xs, xs[1:]))


def measure(h):
    strips = [(1, 0), (-1, 0), (0, h)]
    total = sum(common([s]) for s in strips)
    pairs = [common(p) for p in combinations(strips, 2)]
    triple = common(strips)
    union = total - sum(pairs) + triple
    square = total + 2*sum(pairs)
    assert union*square >= total**2
    return pairs, triple, union, square


if __name__ == '__main__':
    for h in (0, 1):
        counts = dots(h)
        assert counts == (13-h, 15, 21)
        pairs, triple, area, square = measure(h)
        assert pairs == [F(1, 2), 1, 1]
        assert (triple, area, square) == (F(1-h, 2), 10-F(h, 2), 17)
        print(f'h={h}: dots={counts}, triple={triple}, area={area}, second={square}')
    for i in range(17):
        h = F(i, 16)
        assert measure(h)[2] == measure(-h)[2]
    print('17 reflected shifts checked; common area lower bound:', F(144, 17))
