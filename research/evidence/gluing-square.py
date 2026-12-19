"""船班：逐个数延拓，再在有向简单图里检查一次立方体。仅用标准库。"""

from collections import Counter
from itertools import product


def maps(n, edges, k):
    # 源只有两个顶点及 k 班同向船，目标顶点为 range(n)，边以位置为编号。
    # 映射允许两端落到同一点；此时每条源边都必须落到环上。
    for ends in product(range(n), repeat=2):
        choices = [i for i, edge in enumerate(edges) if edge == ends]
        for image in product(choices, repeat=k):
            yield ends, image


def audit(n, edges):
    one = list(maps(n, edges, 1))
    pairs = {(u, e[0], f[0]) for u, e in one for v, f in one if u == v}
    rows = []
    for k in (1, 2, 3):
        # 合成原来两张图到候选的映射，比较限制纤维，不能只比较总数。
        fibers = Counter((u, im[0], im[min(1, k - 1)]) for u, im in maps(n, edges, k))
        assert set(fibers) <= pairs
        rows.append(Counter(fibers[p] for p in pairs))
    assert rows[1] == ({1: len(pairs)} if pairs else {})
    if len(set(edges)) == len(edges):  # 目标简单：一班也完全够用
        assert rows[0] == rows[1]
    return rows


targets = 0
for n in range(3):
    for size in range(3):
        for edges in product(product(range(n), repeat=2), repeat=size):
            audit(n, edges)
            targets += 1
assert targets == 25
test = audit(2, [(0, 1), (0, 1)])
assert test == [{0: 2, 1: 2}, {1: 4}, {2: 4}]
print('带编号的目标图数:', targets, '红蓝目标 {延拓数: 相容对数}:', [dict(d) for d in test])


# 简单图立方体。固定顶点：K={1,2}, A={0,1,2}, B={1}, P={0,1}。
# 底面把 1,2 折到 1，顶面只改变 A 的边集。下列都是集合层面的计算。
slots = [(0, 1), (0, 2)]
bottom = set(slots)
total = {(0, 1)}
q = (0, 1, 1)
counterexamples = []
for mask in product((0, 1), repeat=2):
    top = {e for e, keep in zip(slots, mask) if keep}
    pushed = {(q[i], q[j]) for i, j in top}
    # K,B 都无边，沿两条接口边的侧面自动拉回，B 端前面也是。
    assert not {(i, j) for i, j in top if i in (1, 2) and j in (1, 2)}
    pulled = {(i, j) for i, j in bottom if (q[i], q[j]) in total}
    if (pushed == total) != (top == pulled):
        counterexamples.append(mask)
assert counterexamples == [(0, 1), (1, 0)]
print('顶面推出但靠 A 的侧面不是拉回:', counterexamples)
