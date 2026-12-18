"""棋盘、代表、翻圈：三个独立检查。只用 Python 标准库。"""
from collections import Counter, deque
from functools import cache
from itertools import combinations


def grid(h,w):
    return {i: {j for j in (i-1,i+1,i-w,i+w) if 0<=j<h*w and
                abs(i//w-j//w)+abs(i%w-j%w)==1} for i in range(h*w)}


def elements(mask):
    while mask:
        b = mask & -mask
        yield b.bit_length()-1
        mask -= b


def boards():
    g = grid(4,4)
    black = sum(1<<i for i in g if (i//4+i%4)%2==0)
    neighbors = [0]*(1<<16)
    for s in range(1,1<<16):
        i = (s&-s).bit_length()-1
        neighbors[s] = neighbors[s^(1<<i)] | sum(1<<v for v in g[i])

    @cache
    def by_bricks(s):
        if not s:
            return 1
        b = s&-s
        return sum(by_bricks(s^b^(1<<i)) for i in elements(neighbors[b]&s))

    def deficiency(b,w):
        sub = b
        while sub:
            if (neighbors[sub]&w).bit_count()<sub.bit_count():
                return sub
            sub = (sub-1)&b
        return 0

    def connected(s):
        seen = s&-s
        while neighbors[seen]&s&~seen:
            seen |= neighbors[seen]&s
        return seen==s and bool(s)

    def augment(s,b):
        mate = {}
        for start in elements(b):
            reached = set()

            def attempt(i):
                if i in reached:
                    return False
                reached.add(i)
                for j in g[i]:
                    if s>>j&1 and (j not in mate or attempt(mate[j])):
                        mate[j] = i
                        return True
                return False

            if not attempt(start):
                blocked = sum(1<<v for v in reached)
                assert (neighbors[blocked]&s).bit_count()==len(reached)-1
                return False
        return True

    balanced = possible = 0
    bad = Counter()
    for s in range(1<<16):
        b,w = s&black,s&~black
        result = by_bricks(s)
        if b.bit_count()!=w.bit_count():
            assert not result
            continue
        balanced += 1
        assert bool(result)==(not deficiency(b,w))==augment(s,b)
        possible += bool(result)
        if not result and connected(s):
            bad[s.bit_count()] += 1
    print('balanced, tileable (incl empty), connected balanced failures:',balanced,possible,sorted(bad.items()))
    assert (balanced,possible)==(12870,5700) and bad=={6:8,8:48,10:64}
    assert by_bricks(65535)==36


def rings(a,b):
    d = {}
    for u,v in a^b:
        d.setdefault(u,[]).append(v)
        d.setdefault(v,[]).append(u)
    assert all(len(s)==2 for s in d.values())
    sizes = []
    while d:
        n = len(d)
        q = [next(iter(d))]
        while q:
            q.extend(d.pop(q.pop(),[]))
        sizes.append(n-len(d))
    return sorted(sizes)


def matchings(graph):
    # 给剩下选择最少的点找搭档；也用于核实换成长链后没有漏配法。
    def go(S):
        if not S:
            yield frozenset()
            return
        u = min(S,key=lambda i:len(graph[i]&S))
        for v in graph[u]&S:
            for m in go(S-{u,v}):
                yield m|{(min(u,v),max(u,v))}
    return list(go(set(graph)))


def distances(items,short=False):
    moves = {a:[] for a in items}
    for a,b in combinations(items,2):
        c = rings(a,b)
        if (c==[4] if short else len(c)==1):
            moves[a].append(b)
            moves[b].append(a)
    d = {}
    for start in items:
        q = deque([start])
        d[start,start] = 0
        while q:
            v = q.popleft()
            for w in moves[v]:
                if (start,w) not in d:
                    d[start,w] = d[start,v]+1
                    q.append(w)
    return d


def stretch(g):
    # Livanos–Ma Lemma 3.1: 端口与连接点交替，返回外部边的逆像。
    h,ports,original = {},{},{}
    for v in g:
        offset = len(h)
        for k,w in enumerate(sorted(g[v])):
            ports[v,w] = offset+2*k
        for i in range(offset,offset+2*len(g[v])-1):
            h[i] = set()
            if i>offset:
                h[i].add(i-1)
                h[i-1].add(i)
    for (v,w),i in ports.items():
        j = ports[w,v]
        h[i].add(j)
        if i<j:
            original[i,j] = (min(v,w),max(v,w))
    assert len(h)==2*sum(map(len,g.values()))-len(g) and max(map(len,h.values()))<=3
    return h,original


def family(k):
    w = 2*k
    a = frozenset((i,i+1) for i in range(0,3*w,2))
    b = frozenset((i,i+w) for i in range(w))|{e for e in a if e[0]>=2*w}
    c = (frozenset(e for e in a if e[0]<w)|{(w,2*w),(2*w-1,3*w-1)}|
         {(i,i+1) for v in (w,2*w) for i in range(v+1,v+w-1,2)})
    assert rings(a,b)==[4]*k and rings(a,c)==[2*w] and rings(c,b)==[3*w]
    return a,b,c


def moves():
    g = grid(3,6)
    a,b,c = family(3)
    ms = matchings(g)
    assert len(ms)==41 and {a,b,c}<=set(ms)
    d = distances(ms)
    short = distances(ms,True)
    assert d[a,b]==2 and short[a,b]==3
    via = [m for m in ms if d[a,m]==d[m,b]==1]
    assert via==[c] and all(not a&b<=m for m in via)
    assert max(d.values())==3 and max(short.values())==10
    print('3x6: via, diameter (all/short):',len(via),max(d.values()),max(short.values()))
    h,external = stretch(g)
    lifted = matchings(h)
    back = {m:frozenset(external[e] for e in m if e in external) for m in lifted}
    assert len(ms)==len(lifted) and set(back.values())==set(ms)
    dl = distances(lifted)
    assert len(dl)==len(ms)**2 and len(h)==90 and sum(map(len,h.values()))==198
    for (u,v),t in dl.items():
        assert d[back[u],back[v]]==t
        assert len(rings(back[u],back[v]))==len(rings(u,v))
    print('expanded graph: vertices, edges, pairs',len(h),sum(map(len,h.values()))//2,len(dl))
    # 中间挖空的 3×3 板。两个模型的「一步」确实不同。
    ring = matchings({i:N-{4} for i,N in grid(3,3).items() if i!=4})
    assert len(ring)==2 and len(distances(ring))==4 and len(distances(ring,True))==2
    for k in range(2,51):
        family(k)


if __name__ == '__main__':
    boards()
    moves()
