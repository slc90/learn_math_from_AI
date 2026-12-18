"""Reproduce the small tables with exact arithmetic; no files or external packages."""
from fractions import Fraction as F
from itertools import product


def dot(x, y):
    return sum(a*b for a, b in zip(x, y))


def apply(M, x):
    return tuple(dot(row, x) for row in M)


def power(M, x, n):
    for _ in range(n):
        x = apply(M, x)
    return x


# Halley, p. 600: subtotals, recomputing the ambiguous 57--63 group.
group = sum([272, 262, 252, 242, 232, 222, 212])
assert group == 1694
print('Halley', sum([5547, 4584, 4270, 3964, 3604, 3178, 2709,
                     2194, group, 1204, 692, 253, 107]))
tail = ((F(1, 2), 0, 0), (0, F(1, 3), 0))
A = ((0, 0, 6),) + tail
B = ((0, 1, 3),) + tail
w = (6, 3, 1)
v = (1, 2, 3)
assert apply(A, w) == apply(B, w) == w
assert apply(zip(*B), v) == v
for table in (A, B):
    print('school', *[power(table, (60,)*3, t) for t in range(4)])
    print('Leslie: totals', *[sum(power(table, (1000,)*3, t)) for t in range(4)])
print('Leslie: second reading, t=23', *power(B, (1000,)*3, 23))
for x in product(range(5), repeat=3):
    assert power(A, x, 3) == x
    proj = tuple(F(dot(v, x)*wi, dot(v, w)) for wi in w)
    # B^4 - projection = -(I - projection)/4 (exact damping).
    assert power(B, x, 4) == tuple(p-(a-p)/4 for a, p in zip(x, proj))
    if any(x):
        assert min(power(B, x, 5)) > 0

# One generation, column = origin. Count only paths avoiding 0 before the end.
for c, weight in [(F(1, 2), 1), (F(1, 4), 2)]:
    K = ((F(1, 2), F(1, 2)), (c, 1-c))
    u = (1, weight)
    assert apply(K, (1, 1)) == (1, 1) and apply(zip(*K), u) == u
    P = tuple(tuple(K[i][j]*u[i]/u[j] for j in range(2)) for i in range(2))
    assert tuple(map(sum, zip(*P))) == (1, 1)
    means = []
    for M in [K, P]:
        alive = (1, 0)
        mass = mean = 0
        for m in range(1, 17):
            returned, away = apply(M, alive)
            alive = (0, away)
            assert returned == (F(1, 2) if m == 1 else c*(1-c)**(m-2)/2)
            mass += returned
            mean += m*returned
        # Conditional on T>16, remaining wait is geometric with parameter c.
        means.append(mean + (1-mass)*(16+1/c))
    assert means == [sum(u)]*2
    print('K21, mean, derivative', c, means[0], 1/means[0])
    # Stationary edge frequencies, then independently condition on the first step.
    e00 = P[0][0]*u[0]/sum(u)
    for start in (0, 1):
        other = 1-start
        mean_length = 1 + P[other][start]/P[start][other]
        count00 = (P[0][0] if start == 0 else P[0][1]*P[0][0]/P[1][0])
        assert count00/mean_length == e00
        print('start, E[N00], E[T], ratio', start, count00, mean_length, e00)
for base, level, total in [(539024, 577000, 1753049), (507063, 530131, 1531254)]:
    print('Fig.6', f'{100*(level-base)/base:.2f}%', f'{100*(total-level)/total:.1f}%')
