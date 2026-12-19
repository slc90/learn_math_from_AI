"""换系数前后：循环群与两张乘法表。穷举只给有限检查，周期另见正文。"""

from itertools import product
from math import gcd


def cyclic(r, s):
    # 0 -> Z --r--> Z -> Z/r -> 0，张量 Z/s。
    kernel = {a for a in range(s) if r * a % s == 0}
    image = {r * a % s for a in range(s)}
    g = gcd(r, s)
    assert len(kernel) == g == s // len(image)
    assert image == {a for a in range(s) if a % g == 0}
    # 另从 Z/r 中 s 杀掉的类计算连接映射：s*b = r*a。
    source = {b for b in range(r) if s * b % r == 0}
    delta = {s * b // r % s for b in source}
    assert delta == kernel and len(source) == len(kernel)


for r, s in product(range(1, 13), repeat=2):
    cyclic(r, s)
print('循环群：144 对，核、余核大小与连接映射通过')


def verify(p, graded):
    # 基 1,x,y,y²,y³；唯一开关是 x² 在原环为 y³，在伴随分次环为 0。
    ring = list(product(range(p), repeat=5))
    zero, x, y, y3 = (0,) * 5, (0, 1, 0, 0, 0), (0, 0, 1, 0, 0), (0, 0, 0, 0, 1)

    def by_x(a):
        return (0, a[0], 0, 0, 0 if graded else a[1])

    def by_y(a):
        return (0, 0, a[0], a[2], a[3])

    def by_y3(a):
        return by_y(by_y(by_y(a)))

    assert by_y(by_y(y)) == y3 != zero and by_y(y3) == zero
    assert all(by_x(by_y(a)) == by_y(by_x(a)) == zero for a in ring)
    assert all(by_x(by_x(a)) == (zero if graded else by_y3(a)) for a in ring)
    assert by_x(x) == (zero if graded else y3)
    # 最先的两个自由微分：乘 y，随后乘 x 或行矩阵 [x,y³]。
    ker_y = {a for a in ring if by_y(a) == zero}
    if not graded:
        assert ker_y == set(map(by_x, ring))
        assert {a for a in ring if by_x(a) == zero} == set(map(by_y, ring))

    def d2(a, b):
        return tuple((u + v) % p for u, v in zip(by_x(a), by_y3(b)))

    # 原环第二个坐标只是占位。D3 取 D2 的全部关系作为列，非极小也可。
    free = list(product(ring, ring if graded else [zero]))
    assert {d2(a, b) for a, b in free} == ker_y
    relations = [(a, b) for a, b in free if d2(a, b) == zero]

    # N=R/(x-y) 有基 1,t。x,y 都变成 t，乘 t 的核恰是像。
    N = list(product(range(p), repeat=2))
    t = lambda a: (0, a[0])
    reduce = lambda a: (a[0], (a[1] + a[2]) % p)
    assert all(reduce(by_x(a)) == reduce(by_y(a)) == t(reduce(a)) for a in ring)
    pairs = list(product(N, N if graded else [(0, 0)]))
    ker1 = {a for a in N if t(a) == (0, 0)}
    im2 = {t(a) for a, b in pairs}
    ker2 = {(a, b) for a, b in pairs if t(a) == (0, 0)}
    # 所有关系组成子模，其在商模中的集合像已经是完整的边界子模。
    im3 = {(reduce(a), reduce(b)) for a, b in relations}
    assert im2 == ker1 and im3 <= ker2
    witness = ((0, 0), (1, 0))
    if graded:
        assert witness in ker2 - im3
    sizes = (len(N) // len(set(map(t, N))), len(ker1) // len(im2), len(ker2) // len(im3))
    assert sizes == (p, 1, p if graded else 1)
    print('F', p, 'gr' if graded else 'R', 'Tor 0,1,2 群阶:', sizes)


for prime in (2, 3):
    for mode in (False, True):
        verify(prime, mode)
