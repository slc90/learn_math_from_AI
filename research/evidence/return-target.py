"""Two fresh measurements. Use the original spectral and path equations."""
from fractions import Fraction as Q
from itertools import product


def springs():
    # l+2b+r=32 bounds all three positive integers. Also test nearby real solutions
    # through the rational parametrization of the semicircle of radius 10.
    good = set()
    for left, middle, right in product(range(1, 32), repeat=3):
        a, c = left + middle, right + middle
        if a+c == 32 and a*c-middle**2 == 156:
            good.add((left, middle, right))
    assert (6, 10, 6) in good and (8, 8, 8) not in good
    assert {x for x in good if x[0]+x[2] == 16} == {(2, 8, 14), (14, 8, 2)}
    growth = []
    for i in range(1, 13):
        t = Q(1, 2**i)
        x, b = 20*t/(1+t*t), 10*(1-t*t)/(1+t*t)
        a, c = 16+x, 16-x
        left, right = a-b, c-b
        h = left+right-12
        assert min(left, b, right, h) > 0 and a*c-b*b == 156
        assert b == (32-left-right)/2 and (left-right)**2 == 40*h-h*h
        growth.append((left-right)/h)
    assert growth == [2**i for i in range(1, 13)]
    print('springs:', sorted(good), 'error ratios:', growth[0], '..', growth[-1])


def grids():
    # Try half-units, independently imposing both row averages.
    before, after = {}, {}
    for raw in product(range(13), repeat=4):
        if sum(raw) != 24:
            continue
        row = tuple(Q(x, 2) for x in raw)
        grid = (row, tuple(6-x for x in row))
        if any(sum(y*v for y, v in enumerate(r)) != 12*x
               for x, r in enumerate(grid, 1)):
            continue
        p = sum(abs(y-x)*v for x, r in enumerate(grid, 1)
                for y, v in enumerate(r))/24
        u = sum(row[:2])
        assert p == (36-2*u)/24
        before[row] = p
        if u == 8:
            assert p == Q(5, 6)
            d = row[3]
            assert row == (4+d, 4-d, 4-d, d)
            assert d not in after
            after[d] = min(min(r) for r in grid) > 0
    # An infeasible example must fail even when it never reaches the loop body.
    sample = tuple(Q(x, 2) for x in (11, 3, 9, 1))
    assert before[sample] == Q(11, 12) and (5, 2, 3, 2) not in before
    assert after == {Q(i, 2): 0 < i < 4 for i in range(5)}
    print('grids: score 5/6; last cell from 0 to 2, strict inside')


if __name__ == '__main__':
    springs()
    grids()
