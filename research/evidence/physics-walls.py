"""从仓库根目录运行 python research/evidence/physics-walls.py。穷举无外场方格。"""

from collections import Counter
from fractions import Fraction as F
from itertools import product


def configurations(rows, cols, plus_frame):
    grid = set(product(range(rows), range(cols)))
    frame = {p for p in grid if p[0] in (0, rows-1) or p[1] in (0, cols-1)}
    edges = {((i, j), q) for i, j in grid for q in [(i+1, j), (i, j+1)] if q in grid}
    free = sorted(grid - frame if plus_frame else grid)
    for bits in product([1, -1], repeat=len(free)):
        spins = dict.fromkeys(grid, 1)
        spins.update(zip(free, bits))
        length = sum(spins[p] != spins[q] for p, q in edges)
        yield bits, length


if __name__ == '__main__':
    # 固定外框，内部两个自旋。翻转指定小圈/长方形，各回到全正。
    micro = dict(configurations(3, 4, True))
    assert micro == {(1, 1): 0, (-1, 1): 4, (1, -1): 4, (-1, -1): 6}
    q = F(1, 2)
    z = sum(q**l for l in micro.values())
    print('3x4 fixed +:', {s: q**l/z for s, l in micro.items()})

    # 自由边界，旧估计与一项概率的下界都用分数比较。
    q = F(249999, 1000000)
    lattice = dict(configurations(3, 3, False))
    witness = (1,)*4 + (-1,) + (1,)*4
    assert len(lattice) == 512 and lattice[witness] == 4
    z = sum(q**l for l in lattice.values())
    old = (4*q)**4 * (1-4*q)
    assert old < q**4/512 <= q**4/z <= q**4
    print('3x3 free, length: multiplicity:', sorted(Counter(lattice.values()).items()))
    print('old estimate, lower bound, one configuration (rounded):',
          float(old), float(q**4/512), float(q**4/z))

    # 只给出沿内九格外围的一层完整方圈，不给出更深的圈。
    q = F(1, 2)
    inside = {s[4]: l for s, l in configurations(5, 5, True)
              if s[:4] + s[5:] == (-1,)*8}
    assert inside == {-1: 12, 1: 16}
    p = q**inside[1] / sum(q**l for l in inside.values())
    assert p == F(1, 17)
    print('5x5, given outer square, P(+ at center), P(two draws disagree):', p, 2*p*(1-p))
