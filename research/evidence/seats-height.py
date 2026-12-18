"""分席树：对所有小型有序二叉树和几棵高分叉树逐席检查。

叶子写正整数，分叉写元组。以通向节点的下标元组为键，不合并等重的节点。
本程序独立于 seats.py，所有比较均为整数或分数。
"""
from fractions import Fraction as Q
from itertools import product


def shapes(n):
    if n == 1:
        yield 1
    for k in range(1,n):
        yield from product(shapes(k),shapes(n-k))


def fill(shape, numbers):
    return next(numbers) if shape == 1 else tuple(fill(c,numbers) for c in shape)


def check(tree):
    weight, children, blocks = {}, {}, {}

    def visit(tr,v):
        while isinstance(tr,tuple) and len(tr)==1:
            tr = tr[0]
        if isinstance(tr,int):
            weight[v] = tr
            children[v] = []
        else:
            children[v] = [v+(i,) for i in range(len(tr))]
            for row,c in zip(tr,children[v]):
                visit(row,c)
            weight[v] = sum(weight[c] for c in children[v])

    visit(tree,())
    t = max(map(len,weight))
    two_b = t.bit_length()  # ceil(log2(t+1))
    a = dict.fromkeys(weight,0)

    def chain(top):
        v = top
        packs = []
        while children[v]:
            big = [c for c in children[v] if 2*weight[c]>weight[v]]
            light = [c for c in children[v] if c not in big]
            packs.append(light)
            for c in light:
                chain(c)
            if not big:
                break
            v = big[0]
        else:
            packs.append([v])  # 最后一片叶，不再开子链
        w = [sum(weight[c] for c in pack) for pack in packs]
        assert len(w)<=t+1 and sum(w)==weight[top]
        blocks[top] = (packs,w)

    def choose(w,n):
        if len(w)==1:
            return 0
        k = len(w)//2
        def left(m):
            return (2*m*sum(w[:k])+sum(w))//(2*sum(w))
        x = left(n)
        if x>left(n-1):
            return choose(w[:k],x)
        return k+choose(w[k:],n-x)

    def issue(v):
        if not children[v]:
            return v
        packs,w = blocks[v]
        j = choose(w,a[v]+1)
        pack = packs[j]
        n = sum(a[c] for c in pack)+1
        c = min((c for c in pack if a[c]*w[j]<weight[c]*n),
                key=lambda c: Q(a[c]+1,weight[c]))
        return issue(c)

    chain(())
    worst = Q(0)
    for h in range(1,weight[()]+1):
        leaf = issue(())
        assert not children[leaf]
        for i in range(len(leaf)+1):
            a[leaf[:i]] += 1
        assert a[()]==h
        for v in weight:
            if children[v]:
                assert a[v]==sum(a[c] for c in children[v])
            for i in range(len(v)):
                u = v[:i]
                d = abs(a[v]*weight[u]-weight[v]*a[u])
                assert d<=(3*two_b+4)*weight[u]
                if d>worst*weight[u]:
                    worst = Q(d,weight[u])
        for v,(packs,w) in blocks.items():
            tail = 0
            for j,pack in enumerate(packs):
                n = sum(a[c] for c in pack)
                assert all(abs(a[c]*w[j]-n*weight[c])<w[j] for c in pack)
                delta = n*weight[v]-a[v]*w[j]
                tail += delta
                assert 2*max(abs(tail),abs(delta))<=two_b*weight[v]
            assert tail==0
    assert a==weight
    return worst


if __name__ == '__main__':
    tested, worst = 0,Q(0)
    for d in range(1,7):
        for tree in shapes(d):
            for weights in product([1,3],repeat=d):
                worst = max(worst,check(fill(tree,iter(weights))))
                tested += 1
    print('binary cases, worst actual ancestor gap:',tested,worst)
    assert tested == 2+4+16+80+448+2688
    assert worst == Q(8,7)
    assert check((((15,12,10),23),30,10)) == Q(21,20)
    assert check(((1,1),(1,1)))<1
    for t in [(1,)*31,(1,),((37,23),30,10),(((15,12,10),23),30,10),
              (1,(1,(1,(1,(80,(1,)*7))))),((1,(2,)),((5,3,7),),(4,2,3,8))]:
        print('tree and largest gap:', t,check(t))
