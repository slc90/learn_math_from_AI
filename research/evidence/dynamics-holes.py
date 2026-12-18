"""从仓库根目录运行 python research/evidence/dynamics-holes.py。只用整数与分数。"""

from fractions import Fraction as F


def count(checks, hole_index):
    # 等分段的左端点；每次进洞判断在整段上相同，连右端点都不取。
    n = 2 ** (checks + 1)
    survivors = 0
    for x in range(n):
        for _ in range(checks):
            if 4 * x // n == hole_index:
                break
            x = 2 * x % n
        else:
            survivors += 1
    return survivors


def negative(x):
    assert x != F(1, 2)  # 两个算例的开洞都含间断点
    return (1 if x < F(1, 2) else 2) - 2 * x


def live_graph(a, b):
    # 各端点的轨道切出分段；只计算避开所有切点及其前像的轨道。
    cuts = {F(0), F(1)}
    for x in a, b:
        while x not in cuts:
            cuts.add(x)
            x = negative(x)
    points = sorted(cuts)
    cells = [(u, v) for u, v in zip(points, points[1:]) if v <= a or u >= b]
    edges = {i: [j for j, (s, t) in enumerate(cells)
                 if negative(v) <= s < t <= negative(u)]
             for i, (u, v) in enumerate(cells)}
    alive, removed = list(edges), []
    while True:
        next_alive = [i for i in alive if any(j in alive for j in edges[i])]
        if alive == next_alive:
            break
        removed.extend(i for i in alive if i not in next_alive)
        alive = next_alive
    graph = [[alive.index(j) for j in edges[i] if j in alive] for i in alive]
    return cells, removed, graph


if __name__ == '__main__':
    # 独立于按末位的递推，直接迭代所有等分段。
    a0, a1 = b0, b1 = 1, 1
    for m in range(1, 15):
        a0, a1 = a1, a0 + a1
        b0, b1 = b0 + b1, b1
        counts = [count(m, h) for h in range(4)]
        assert counts == [a0+a1, b0+b1, b0+b1, a0+a1]
        if m in (1, 2, 3, 10, 14):
            print('checks, cells, counts (00,01,10,11):', m, 2**(m+1), counts)

    for b in F(5, 9), F(4, 7):
        cells, dead, graph = live_graph(F(4, 9), b)
        print('b =', b, 'cells:', ' '.join(f'({s},{t})' for s,t in cells))
        print('removed (zero-based):', dead, 'graph:', graph)
        assert dead == ([] if b == F(5, 9) else [6, 1, 4])
        assert graph == [[4, 5], [3], [1, 2], [3, 4], [2], [0, 1]]
        # 分别记录权重在基 (1, φ) 上的系数。φ²=1+φ。
        phi, one = (0, 1), (1, 0)
        weights = [phi, one, phi, phi, one, phi]
        for (u, v), targets in zip(weights, graph):
            assert tuple(map(sum, zip(*(weights[j] for j in targets)))) == (v, u+v)
