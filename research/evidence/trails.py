"""只检验有向图的局部规则，不实现或计时整套压缩算法。Python 3 标准库。"""

from itertools import combinations, permutations


def trails(start, edges):
    # 边按位置区分，缩点后即使成了平行边也不合并。
    if not edges:
        yield start
    for i, (u, v) in enumerate(edges):
        if u == start:
            for word in trails(v, edges[:i] + edges[i+1:]):
                yield start + word


def reachable(start, goal, edges):
    seen, todo = {start}, [start]
    while todo:
        x = todo.pop()
        for u, v in edges:
            if u == x and v not in seen:
                seen.add(v)
                todo.append(v)
    return goal in seen


def check_path(word):
    arcs = list(zip(word, word[1:]))
    wrong = []
    for i, (u, v) in enumerate(arcs):
        # 由当前余图可达性直接判定：是否跨越两个强连通分量？
        crossing = not reachable(v, u, arcs[i:])
        last = u not in word[i+1:-1]
        literal = last and not (word[0] == word[-1] == u)
        if literal != crossing:
            wrong.append(i)
        assert crossing == (last and u != word[-1])
    return wrong


def contract(edges, u):
    (v,) = [b for a, b in edges if a == u]
    return tuple((a, v if b == u else b) for a, b in edges if a != u)


def check_small():
    arcs = tuple(permutations('ABCD', 2))
    tested = mismatch = guarded = split = 0
    for m in range(1, 7):
        for edges in combinations(arcs, m):
            # 其余起点由顶点改名得到；允许出现无边的孤点。
            paths = list(trails('A', edges))
            if not paths:
                continue
            tested += len(paths)
            mismatch += sum(bool(check_path(p)) for p in paths)
            # 接一个仅能到达、不能离开的新终点。切去末边应一一还原。
            extended = edges + ((paths[0][-1], '#'),)
            more = list(trails('A', extended))
            assert sorted(more) == sorted(p + '#' for p in paths)
            assert all(not check_path(p) for p in more)
            split += len(more)
            for u in 'BCD':
                if sum(a == u for a, b in edges) == sum(b == u for a, b in edges) == 1:
                    guarded += 1
                    assert len(paths) == len(list(trails('A', contract(edges, u))))
    assert (tested, mismatch, guarded, split) == (498, 276, 372, 498)
    print('paths / literal mismatches / guarded contractions / with sink:',
          tested, mismatch, guarded, split)


if __name__ == '__main__':
    assert check_path('STXT') == [1]
    single = ('ST', 'TW', 'WA', 'AT', 'WB', 'BW')
    assert list(trails('S', single)) == ['STWBWAT']
    assert sorted(trails('S', contract(single, 'T'))) == ['SWAWBW', 'SWBWAW']
    check_small()
    for k in (2, 3, 5):
        petals = tuple(e for c in 'ABCDE'[:k] for e in ('S' + c, c + 'S')) + ('ST',)
        paths = list(trails('S', petals))
        prefixes = {p[:j] for p in paths for j in range(1, len(p)+1)}
        print('petals / paths / prefixes / written edges:', k, len(paths),
              len(prefixes), len(paths) * len(petals))
