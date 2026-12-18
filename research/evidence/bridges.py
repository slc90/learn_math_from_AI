"""七桥复演：只用标准库。桥有编号；不同起点、反向路线不合并。"""

from collections import Counter
from itertools import permutations


def enumerate_walks(edges, start):
    # 相同的字符串仍占不同位置；每次只删去这一次所走的那座桥。
    prefixes = [0] * (len(edges) + 1)
    words = Counter()

    def visit(path, left):
        prefixes[len(path) - 1] += 1
        if not left:
            words[path] += 1
        for i, edge in enumerate(left):
            if path[-1] in edge:
                visit(path + edge.replace(path[-1], ''), left[:i] + left[i+1:])

    visit(start, edges)
    return prefixes, words


def check_order(start, order):
    for u, v in order:
        if start not in (u, v):
            return False
        start = v if u == start else u
    return True


def compare(edges, witness=None):
    counts = [0] * (len(edges) + 1)
    total = Counter()
    for start in sorted(set(''.join(edges))):
        visits, words = enumerate_walks(edges, start)
        counts = [a+b for a, b in zip(counts, visits)]
        # 用真正的全排列独立核对末层。平行桥即使同名，也按位置计数。
        assert visits[-1] == sum(check_order(start, p) for p in permutations(edges))
        total.update(words)
    if witness is None:
        assert not total
    else:
        assert witness in total
    print(' '.join(edges), 'prefixes:', counts, 'total:', sum(counts),
          'full (edges/words):', counts[-1], len(total))
    return counts, total


if __name__ == '__main__':
    compare(['AB'] * 2, 'ABA')
    compare(['AB'] * 3, 'ABAB')
    six = 'AB AB AC AC BD CD'.split()
    compare(six, 'BABDCAC')
    compare(six + ['AD'])
    compare(six + ['AD', 'AD'], 'BDCABADAC')
    # 直接删去一对平行桥，余图可能无法一笔走完。
    triangles = 'AB BC CA DE EF FD'.split()
    compare(triangles + ['CD', 'CD'], 'ABCDEFDCA')
    compare(triangles)
