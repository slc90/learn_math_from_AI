"""Exact path counts. Run offline with Python 3.8+; no files, packages or random draws."""
from collections import Counter
from fractions import Fraction as F
from math import comb


def walk(weights, N):
    # Per sign and axis i there are weights[i] equally likely tickets.
    origin = (0,) * len(weights)
    den = 2 * sum(weights)
    active = Counter({origin: 1})
    free = active.copy()
    p, q, r = [F(0)], [F(1)], [F(1)]

    def advance(current):
        nex = Counter()
        for loc, count in current.items():
            for i, w in enumerate(weights):
                for inc in (-1, 1):
                    z = loc[:i] + (loc[i] + inc,) + loc[i+1:]
                    nex[z] += count * w
        return nex

    for k in range(1, 2*N + 1):
        free, active = advance(free), advance(active)
        ret = active.pop(origin, 0)  # Only free paths may continue after a return.
        if k % 2:
            assert ret == free[origin] == 0
            continue
        n = k // 2
        q.append(F(free[origin], den**k))
        p.append(F(ret, den**k))
        r.append(F(sum(v for loc, v in active.items() if sum(loc) == 0), den**k))
        assert q[n] == sum(p[j]*q[n-j] for j in range(1, n+1))
        assert r[n] == C[n] - sum(p[j]*C[n-j] for j in range(1, n+1))
    return p, q, r


def verify(A, B):
    a, u, r = A
    b, v, s = B
    for n in range(1, N+1):
        diff = sum((u[i]-v[i])*r[j]*s[n-i-j]
                   for i in range(n+1) for j in range(n+1-i))
        assert sum(a[:n+1])-sum(b[:n+1]) == diff > 0


N = 8
C = [F(comb(2*n, n), 4**n) for n in range(N+1)]
weights = [(1,), (3, 1), (1, 1), (3, 2, 1), (1, 1, 1)]
results = [walk(w, N) for w in weights]
for A, B in zip(results, results[1:]):
    verify(A, B)
assert results[0][1] == C and results[2][1] == [x*x for x in C]
print('axis weights : first2 first4 at4 by4 projected_only2')
for w, (p, q, r) in zip(weights, results):
    print(w, ':', p[1], p[2], q[2], sum(p[:3]), r[1])
