"""Offline arithmetic for routes/convex.md, not the authors' verification code.

Run with Python 3.10+ (no dependencies, no -O).  All comparisons are exact;
only printed decimals are approximate. Data: Bundo & Nakai, arXiv:2612.13642v1, §4.1
and Appendix C.  No claim to check all 37 LP certificates or Theorem 1.
"""

from fractions import Fraction
from itertools import product
from math import isqrt, sqrt


def section_min(n):
    """Enclose (8) for n equal shifts by integer square roots, outward."""
    scale = 10**12
    den = isqrt(3 * scale**2)
    num = sum(isqrt((4*n*n - j*j) * scale**2) for j in range(1, 2*n, 2))
    return (n - Fraction(num + n, n * den),
            n - Fraction(num, n * (den + 1)))


def toy_weights():
    # A pair at (0,0), (1/10,0). Other marks: h+B/2, h+C/2, h+D/2.
    # Units below are (1, sqrt(3))/120, so adding (120,120) or
    # (240,0) is a period.  Overflow across the seam is allowed.
    tests = [(0, 0), (36, 0), (-18, 18), (-18, -18)]
    centers = [(0, 0), (12, 0)] + [(120+x//2, 40+y//2) for x, y in tests[1:]]
    masks = []
    for a, b in centers:
        mask = ''
        for name, (x, y) in zip('ABCD', tests):
            # Two rectangular grids, one displaced by (120,120).
            def dsq(d):
                dx = (x - a - d + 120) % 240 - 120
                dy = (y - b - d + 120) % 240 - 120
                return dx*dx + 3*dy*dy
            if min(dsq(0), dsq(120)) >= 120**2:
                mask += name
        masks.append(mask)
    assert masks == ['', '', 'AB', 'AC', 'AD']
    for weights, total, cap in [((1, 1, 1, 1), 4, 2), ((0, 1, 1, 1), 3, 1)]:
        assert sum(weights) == total
        assert max(sum(w for k, w in zip('ABCD', weights) if k in m)
                   for m in masks) == cap
    return masks


# Each pair represents (x, sqrt(3)*y)/1000. These are points, not centers.
SEEDS = [(709, 0), (0, 397), (0, 460), (305, 156), (936, 292), (554, 405)]
MARKS = sorted({(s*x, t*y) for x, y in SEEDS for s, t in product((-1, 1), repeat=2)})


def grid_min():
    """Exact minimum in Appendix C on G_2000. Return numerator and a minimizer.

    In units (1, sqrt(3))/2000, grid shifts (u,v) have u+v even. A period
    cell is [-2000,2000] x [-1000,1000] with a half-row offset at the seam.
    Both lattice and marks are invariant under each axis reflection; keep
    the first quadrant including its edges.  For dx<=4000, dy<=2000 the
    nearest center is on the rectangular grid (4000i,4000j) or its translate
    by (2000,2000).  Reject a shift as soon as one mark rules it out.
    """
    points = [(2*x, 2*y) for x, y in MARKS]
    best, witness = 10**10, None
    for v in range(1001):
        row = [(a, 3*(v-b)**2, 3*(2000 - abs(v-b))**2) for a, b in points]
        for u in range(v % 2, 2001, 2):
            worst = 0
            for a, even_y, odd_y in row:
                dx = abs(u-a)
                d = min(dx, 4000-dx)
                r2 = min(d*d + even_y, (2000-dx)**2 + odd_y)
                if r2 >= best:
                    break
                worst = max(worst, r2)
            else:
                best, witness = worst, (u, v)
    return best, witness


def rotated_check():
    # Without translation, the 14 central marks are inside B(0,1).
    outer = [(abs(x), abs(y)) for x, y in MARKS if x*x+3*y*y >= 10**6]
    assert outer == [(936, 292)] * 4
    # In the original orientation no other center covers these four:
    # (+936,+292) is closest to the origin or one of the six neighbors.
    assert min((936-i)**2+3*(292-j)**2 for i, j in
               [(0, 0), (2000, 0), (-2000, 0), *product((-1000, 1000), repeat=2)]) > 10**6
    # At 30 degrees use (+/-sqrt(3),+/-1) with the same signs. Bound
    # sqrt(3) between 1.732 and 1.733 to certify the largest distance.
    assert 1732**2 < 3*1000**2 < 1733**2
    bound = (1733-936)**2 * 1000**2 + (1000**2-292*1732)**2
    assert bound < 88 * 10**10  # squared distance < 0.88
    return Fraction(bound, 10**12)


def main():
    for n, floor8 in [(11, 99430754), (12, 108866178)]:
        lo, hi = section_min(n)
        assert floor8 < lo*10**8 <= hi*10**8 < floor8+1
        print('section', n, float(lo), float(hi))
    assert max(abs(2*j+1) for j in range(12)) == 23  # horizontal error in 1/24 units
    print('test masks:', toy_weights())
    centers = [(i, j) for i in range(33) for j in range(i+1)
               if 12*(i*i+i*j+j*j) <= 34**2]
    assert len(centers) == 37 and (4, 4) in centers
    assert 3*97**2 > 4*84**2
    assert len(MARKS) == 18
    bound = rotated_check()
    print('neighborhoods:', len(centers), 'rotated outer d^2 at most', float(bound))
    best, witness = grid_min()
    assert best == 4_008_316
    # sqrt(best)>2002, 2/sqrt(3)<2. This certifies the strict comparison.
    assert best > 2002**2
    print('grid min squared:', best, '/ 2000^2 at', witness)
    print('continuous lower bound ~', (sqrt(best)-2/sqrt(3))/2000)


if __name__ == '__main__':
    main()
