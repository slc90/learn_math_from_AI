"""Exact character checks for tiny symmetric groups.  No tables or downloads."""
from collections import Counter
from functools import lru_cache
from math import factorial


@lru_cache(None)
def partitions(n, bound):
    if not n:
        return ((),)
    return tuple((i,) + rest for i in range(min(n, bound), 0, -1)
                 for rest in partitions(n - i, i))


def diagram(shape):
    return {(r, c) for r, width in enumerate(shape) for c in range(width)}


@lru_cache(None)
def strips(shape, size):
    """All remainders after removing a connected skew strip without a 2x2."""
    outer = diagram(shape)
    result = []
    for inner in partitions(sum(shape) - size, shape[0]):
        cells = outer - diagram(inner)
        if len(cells) != size:
            continue
        if any({(i+1, j), (i, j+1), (i+1, j+1)} <= cells for i, j in cells):
            continue
        todo = [next(iter(cells))]
        seen = set(todo)
        while todo:
            i, j = todo.pop()
            for pos in ((i-1, j), (i+1, j), (i, j-1), (i, j+1)):
                if pos in cells and pos not in seen:
                    todo.append(pos)
                    seen.add(pos)
        if seen == cells:
            result.append((inner, (-1)**(len({i for i, j in cells}) - 1)))
    return result


@lru_cache(None)
def chi(shape, cycles):
    if not cycles:
        return int(not shape)
    return sum(sign * chi(rest, cycles[1:])
               for rest, sign in strips(shape, cycles[0]))


def class_size(cycles):
    size = factorial(sum(cycles))
    for length, count in Counter(cycles).items():
        size //= length**count * factorial(count)
    return size


def squared(cycles):
    parts = []
    for length in cycles:
        parts.extend([length] if length % 2 else [length // 2] * 2)
    return tuple(sorted(parts, reverse=True))


def test(shape):
    n = sum(shape)
    types = partitions(n, n)
    order = factorial(n)
    weights = list(map(class_size, types))
    assert sum(weights) == order
    rows = {s: [chi(s, c) for c in types] for s in types}

    def dot(x, y):
        return sum(a*b*w for a, b, w in zip(x, y, weights))

    for i, s in enumerate(types):
        for t in types[:i+1]:
            assert dot(rows[s], rows[t]) == order * (s == t)
    assert rows[n-1, 1] == [c.count(1)-1 for c in types]
    assert rows[(1,)*n] == [(-1)**(n-len(c)) for c in types]
    dims = {s: rows[s][-1] for s in types}
    d = dims[shape]
    print('shape', shape, 'dim', d, 'classes', len(types))
    if n <= 6:
        print('cycles, class size, character:', list(zip(types, weights, rows[shape])))
    out = {}
    for sign in (1, -1):
        twice = [a*a + sign*chi(shape, squared(c)) for a, c in zip(rows[shape], types)]
        assert all(x % 2 == 0 for x in twice)
        mult = {}
        for s in types:
            q, r = divmod(dot(twice, rows[s]), 2*order)
            assert q >= 0 and not r
            mult[s] = q
        assert sum(mult[s]*dims[s] for s in types) == d*(d+sign)//2
        out[sign] = mult
        print('sym' if sign == 1 else 'alt', 'missing', [s for s in types if not mult[s]])
    total = [out[1][s]+out[-1][s] for s in types]
    assert all(dot([a*a for a in rows[shape]], rows[s]) == order*m
               for s, m in zip(types, total))
    print('tensor', total)
    if shape == (2, 1):
        assert total == [1, 1, 1] and out[-1][1, 1, 1] == 1
    elif shape == (3, 1):
        assert total == [1, 1, 1, 1, 0]
    else:
        assert min(total) > 0
    if shape == (3, 2, 1):
        assert chi((5, 1), (5, 1)) == 0 and total[1] == 2
        assert out[-1][2, 2, 2] == 0 and d == 16


if __name__ == '__main__':
    for seed in ((2, 1), (3, 1), (3, 2, 1), (4, 3, 2, 1)):
        test(seed)
