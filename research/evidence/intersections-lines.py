"""Clebsch 三次曲面。只用 Python 3 标准库，离线；没有调用论文代码。

几何端用 Basak §5.5 的两行坐标；组合端按定理 5.6(2) 写换位。
检查几何相交、Artin 关系、Allcock–Basak–Looijenga 式 (1.1) 的置换像。
不假定这 27 条穷尽，也不判定基本群中任意两条路径是否等价。
"""
from itertools import combinations, permutations

# 用整数对 (x,y) 精确表示 x+y*b；b=(1-sqrt(5))/2，b*b=1+b。
O, I, B = (0, 0), (1, 0), (0, 1)


def mul(u, v):
    x, y = u
    a, b = v
    return x*a + y*b, x*b + y*a + y*b


def add(seq):
    x, y = 0, 0
    for a, b in seq:
        x, y = x+a, y+b
    return x, y


def neg(u):
    return -u[0], -u[1]


def det(rows):
    if len(rows) == 1:
        return rows[0][0]
    return add(mul(neg(v) if j % 2 else v,
                   det([r[:j] + r[j+1:] for r in rows[1:]]))
               for j, v in enumerate(rows[0]))


D = (1, 2, 3, 4, 5)
vertices = [frozenset(v) for v in combinations(D, 2)]
edge = lambda a,b,c,d: frozenset((frozenset((a,b)), frozenset((c,d))))
pentagon = lambda seq: frozenset(frozenset((seq[i-1], seq[i])) for i in range(5))

# 以五个坐标写两条基向量。边用 e_i-e_j，五边形用论文中 A 的逆置换列。
lines = {}
for seq in permutations(D):
    i, j, k, p, q = seq
    for key, rows in [(edge(i, j, k, p), ((I,neg(I),O,O,O), (O,O,I,neg(I),O))),
                      (pentagon(seq), ((I,O,neg(I),B,neg(B)), (O,I,neg(B),B,neg(I))))]:
        if key not in lines:
            lines[key] = [[r[seq.index(t)] for t in D] for r in rows]
names = list(lines)
assert len(names) == 27
for u, v in lines.values():
    assert add(u) == add(v) == O
    assert any(det([[u[j] for j in cols], [v[j] for j in cols]]) != O
               for cols in combinations(range(4), 2))
    for a, b in [(u,u), (u,v), (v,u), (v,v)]:
        assert add(mul(mul(x,x),y) for x,y in zip(a,b)) == O

# 删去由前四个坐标决定的末坐标。秩 4 表示不交，3 表示交一点，2 表示重名。
meet = set()
for i, j in combinations(range(27), 2):
    rows = [r[:4] for r in lines[names[i]] + lines[names[j]]]
    if det(rows) == O:
        assert any(det([[r[c] for c in cols] for r in triple]) != O
                   for triple in combinations(rows, 3) for cols in combinations(range(4), 3))
        meet.update(((i,j),(j,i)))
assert all(sum(x == i for x,y in meet) == 10 for i in range(27))
print('lines:', len(names), 'intersecting pairs:', len(meet)//2)


def compose(g, h):
    return tuple(g[x] for x in h)  # 先 h 后 g


unit = tuple(range(27))
gen = {}
for vertex in vertices:
    p, q = sorted(vertex)
    g = list(unit)
    pairs = []
    for i,j,k in permutations(sorted(set(D)-vertex)):
        x = names.index(edge(i,p,k,q))
        y = names.index(pentagon((i,j,k,p,q)))
        g[x], g[y] = y, x
        pairs.append((x,y) if (j-i)*(k-j)*(k-i) > 0 else (y,x))
    assert sum(i != j for i,j in enumerate(g)) == 12 and compose(g,g) == unit
    assert all((g[i],g[j]) in meet for i,j in meet)
    # Cayley 1869 §36：同排互不相交，异排只在相同列不交。
    for x,y in pairs:
        for z,w in pairs:
            assert (x,z) not in meet and (y,w) not in meet
            assert ((x,w) in meet) == (x != z)
    gen[vertex] = tuple(g)

for a,b in combinations(vertices,2):
    g,h = gen[a],gen[b]
    if a & b:
        assert compose(g,h) == compose(h,g)
    else:
        assert compose(g,compose(h,g)) == compose(h,compose(g,h))

rho = {1:2, 2:3, 3:1, 4:5, 5:4}
rot = tuple(names.index(frozenset(frozenset(rho[x] for x in v) for v in n)) for n in names)
rhs = unit
for v in [(1,4),(2,5),(3,4),(1,5),(2,4)]:
    rhs = compose(rhs, gen[frozenset(v)])
assert compose(rot,gen[frozenset((4,5))]) == rhs

# 只在 27 个名字上复合，穷尽所有不同的置换。
seen, todo = {unit}, [unit]
while todo:
    h = todo.pop()
    for g in gen.values():
        k = compose(g,h)
        if k not in seen:
            seen.add(k)
            todo.append(k)
print('generators:', len(gen), 'permutations:', len(seen))
assert len(seen) == 51840
