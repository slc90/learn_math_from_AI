"""有界 Ramsey 和三元块模型的有限检查。只用 Python 3 标准库，不证明无穷结论。"""

from itertools import combinations


def greedy(n, red):
    kept = []
    checks = 0
    for x in range(n):
        for y in kept:
            checks += 1
            if (y, x) in red:
                break
        else:
            kept.append(x)
    return kept, checks


def insert(n, red):
    """孩子按入树次序扫描；键是从空根起到父节点的整条路径。"""
    children = {(): []}
    checks = 0
    for x in range(n):
        path = ()
        while True:
            for y in children[path]:
                checks += 1
                if (y, x) in red:
                    path += (y,)
                    break
            else:
                children[path].append(x)
                children[path + (x,)] = []
                break
    return children, checks


def check_tree():
    n = 6
    star = {(0, y) for y in range(1, n)}
    tree, checks = insert(n, star)
    assert greedy(n, star) == ([0], 5)
    assert (tree[(0,)], checks) == ([1, 2, 3, 4, 5], 15)
    print('star: greedy', greedy(n, star), 'children of 0', tree[(0,)], checks)

    edges = list(combinations(range(n), 2))
    triangles = [set(combinations(t, 2)) for t in combinations(range(n), 3)]
    tested = 0
    missed_three = 0
    for mask in range(1 << len(edges)):
        red = {e for i, e in enumerate(edges) if mask >> i & 1}
        if any(t <= red for t in triangles):
            continue
        tested += 1
        tree, _ = insert(n, red)
        assert sorted(x for siblings in tree.values() for x in siblings) == list(range(n))
        for path, siblings in tree.items():
            assert len(path) <= 2
            assert all(e in red for e in combinations(path, 2))
            assert all(e not in red for e in combinations(siblings, 2))
        # 有无限多个兄弟不等于在任意有限前缀已能找到最大的蓝团。
        if max(map(len, tree.values())) < 3:
            assert any(t.isdisjoint(red) for t in triangles)
            missed_three += 1
    print('all colorings', 1 << len(edges), 'no red triangle', tested,
          'no three siblings but has a blue triangle', missed_three)


def forced_collisions(size, count):
    """假设不同边 p、q 同色；能否固定一条边、用块内一次交换移动另一条？"""
    edges = list(map(frozenset, combinations(range(size * count), 2)))
    swaps = [t for t in edges if len({x // size for x in t}) == 1]
    unforced = []
    for p, q in combinations(edges, 2):
        # 交换 t 的两个端点，恰当且仅当边与 t 交于一点时这条边移动。
        if not any((len(t & p) == 1) != (len(t & q) == 1) for t in swaps):
            unforced.append((p, q))
    print('blocks', count, 'size', size, 'edge pairs', len(edges)*(len(edges)-1)//2,
          'not forced to have a third edge of this color by one swap', len(unforced))
    return unforced


if __name__ == '__main__':
    check_tree()
    exceptions = forced_collisions(3, 4)  # 两条边至多涉及四块。
    assert not exceptions
    exceptions = forced_collisions(4, 1)
    assert len(exceptions) == 3 and all(p.isdisjoint(q) for p, q in exceptions)
