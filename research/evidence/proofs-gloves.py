"""核对分箱的证明；仅用 Python 标准库。公式是原子名或二叉元组。"""

from collections import Counter
from functools import lru_cache, reduce
from itertools import product
from math import inf


def times(x, y):
    return ('*', x, y)


def either(x, y):
    return ('+', x, y)


def context(xs):
    # 多重集：只准重排，绝不去重。
    return tuple(sorted(xs, key=repr))


def problem(n, same=False):
    pairs, left, right = [], [], []
    for i in range(1, n + 1):
        a, b, c, d = (ch + str(i) for ch in 'abcd')
        if same:
            c, d = a, b
        pairs.append(either(times(a, b), times(c, d)))
        left.append(either(a, c))
        right.append(either(b, d))
    labels = [times(x, y) for x, y in zip(left, right)]
    return pairs, labels, times(reduce(times, left), reduce(times, right))


@lru_cache(None)
def best(xs, goal):
    """倒试每一种无切末步。缓存只省搜索时间，相同子树仍重复收费。"""
    if xs == (goal,):
        return 1
    if not xs:
        return inf  # 没有单位常元，没有规则能从空清单交货
    costs = [inf]
    for i, f in enumerate(xs):
        if isinstance(f, str):
            continue
        op, x, y = f
        rest = xs[:i] + xs[i+1:]
        if op == '*':
            costs.append(best(context(rest + (x, y)), goal))
        else:
            costs.append(sum(best(context(rest + (a,)), goal) for a in (x, y)))
    if not isinstance(goal, str):
        op, x, y = goal
        if op == '+':
            costs.extend(best(xs, a) for a in (x, y))
        else:
            for mask in product((0, 1), repeat=len(xs)):
                u, v = (tuple(a for a, j in zip(xs, mask) if j == t) for t in (0, 1))
                cost = best(u, x)
                if cost < inf:
                    costs.append(cost + best(v, y))
    return 1 + min(costs)


# 显式造树；每个结点记规则、左清单、右目标和前提树。
def line(rule, xs, goal, *children):
    return rule, context(xs), goal, children


def pack(goal, stock):
    if goal in stock:
        return line('id', [goal], goal)
    op, x, y = goal
    if op == '+':
        a = x if x in stock else y
        return line('choose', [a], goal, pack(a, stock))
    p, q = pack(x, stock), pack(y, stock)
    return line('split', p[1] + q[1], goal, p, q)


def direct(xs, goal):
    for i, f in enumerate(xs):
        if not isinstance(f, str):
            op, x, y = f
            before, after = xs[:i], xs[i+1:]
            if op == '+':
                return line('cases', xs, goal,
                            *(direct(before + [a] + after, goal) for a in (x, y)))
            return line('open', xs, goal, direct(before + [x, y] + after, goal))
    return pack(goal, xs)


def with_cuts(pairs, labels, goal):
    atoms = [z for label in labels for z in label[1:]]
    proof = pack(goal, atoms)
    for i in reversed(range(len(labels))):
        proof = line('open', atoms[:2*i] + labels[i:], goal, proof)
    for i in reversed(range(len(labels))):
        small = direct([pairs[i]], labels[i])
        proof = line('cut', labels[:i] + pairs[i:], goal, small, proof)
    return proof


def check(proof, xs, goal):
    """逐节点验算前提；共享计费按完全相同的子树合并。"""
    assert proof[1:3] == (context(xs), goal)
    distinct, tally = set(), Counter()

    def visit(node):
        tag, stock, out, children = node
        distinct.add(node)
        tally[tag] += 1
        for child in children:
            visit(child)
        if tag == 'id':
            assert not children and stock == (out,)
        elif tag == 'split':
            p, q = children
            assert out == times(p[2], q[2]) and stock == context(p[1] + q[1])
        elif tag == 'choose':
            p, = children
            assert out[0] == '+' and p[2] in out[1:] and stock == p[1]
        elif tag == 'cut':
            p, q = children
            rest = list(q[1])
            rest.remove(p[2])
            assert stock == context(rest + list(p[1])) and q[2] == out
        else:
            assert tag in ('open', 'cases')
            for i, f in enumerate(stock):
                if isinstance(f, str) or (f[0] == '*') != (tag == 'open'):
                    continue
                rest = stock[:i] + stock[i+1:]
                added = [f[1:]] if tag == 'open' else [(f[1],), (f[2],)]
                if [(context(rest + a), out) for a in added] == [p[1:3] for p in children]:
                    break
            else:
                raise AssertionError((tag, stock, out))

    visit(proof)
    return sum(tally.values()), len(distinct), tally


if __name__ == '__main__':
    print('n  direct-tree  cut-tree  distinct-splits  same-colour-DAG  search-min')
    for n in (1, 2, 3, 4, 8):
        pairs, labels, goal = problem(n)
        tree = direct(pairs, goal)
        size, _, rules = check(tree, pairs, goal)
        assert size == (6*n + 2)*2**n - 3
        assert rules['cases'] == 2**n - 1 and rules['open'] == 2**(n+1) - 2
        small, _, cut_rules = check(with_cuts(pairs, labels, goal), pairs, goal)
        assert small == 19*n - 1 and cut_rules['cut'] == n
        splits = set()

        def first_split(node):
            if node[0] == 'split':
                splits.add(node[1])
            else:
                for child in node[3]:
                    first_split(child)

        first_split(tree)
        assert len(splits) == 2**n
        twin, _, target = problem(n, same=True)
        bigger, dag, _ = check(direct(twin, target), twin, target)
        assert bigger == size and dag == 8*n - 1
        minimum = '-'
        if n <= 3:
            minimum = best(context(pairs), goal)
            assert minimum == best(context(twin), target) == size
            assert best(context(labels), goal) == (5*n - 1 if n > 1 else 1)
        print(n, size, small, len(splits), dag, minimum)
    pairs, labels, goal = problem(1)
    assert best((goal,), pairs[0]) == inf
    assert best(('a',), times('a', 'a')) == best(('a', 'b'), 'a') == inf
    print('reverse, copy, discard: all impossible')
