"""P1 Poisson checks on actual triangles, with exact rational arithmetic.

Sources of the two stagnation examples: Morin, Nochetto & Siebert (2000),
Example 3.5, and Yuwen Li (arXiv:2611.03387v3), Appendix A. Assemble from
coordinates, not from either paper's nodal values or difference equations.
"""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import combinations, product


def point(x, y):
    return Q(x), Q(y)


def sub(a, b):
    return a[0] - b[0], a[1] - b[1]


def dot(a, b):
    return a[0]*b[0] + a[1]*b[1]


def midpoint(a, b):
    return (a[0]+b[0])/2, (a[1]+b[1])/2


def edge(a, b):
    return tuple(sorted((a, b)))


# Cell: (newest vertex, ends of the reference edge, constant load).
def children(cell):
    c, a, b, load = cell
    m = midpoint(a, b)
    return (m, c, a, load), (m, b, c, load)


def refine(cells, marks, depth):
    work = list(cells)
    for _ in range(depth):
        work = [child for t in work for child in (children(t) if t in marks else (t,))]
        marks = set(work) - set(cells)
    # Restore conformity. These examples have matching reference edges.
    while True:
        vertices = {v for t in work for v in t[:3]}
        hanging = {t for t in work if any(midpoint(a, b) in vertices
                                           for a, b in combinations(t[:3], 2))}
        if not hanging:
            return work
        work = [child for t in work for child in (children(t) if t in hanging else (t,))]


def geometry(t):
    a, b, c, _ = t
    x, y = sub(b, a)
    u, v = sub(c, a)
    det = x*v - u*y
    gradients = ((y-v, u-x), (v, -u), (-y, x))
    return abs(det)/2, [(r/det, s/det) for r, s in gradients]


def eliminate(rows, rhs):
    # Sparse elimination, positive definite stiffness matrix on free nodes.
    for i, row in enumerate(rows):
        assert row[i] > 0
        for j in range(i+1, len(rows)):
            if not rows[j].get(i):
                continue
            m = rows[j].pop(i)/row[i]
            for k, a in row.items():
                if k > i and a:
                    rows[j][k] -= m*a
            rhs[j] -= m*rhs[i]
    x = [Q(0)]*len(rows)
    for i in reversed(range(len(rows))):
        x[i] = (rhs[i] - sum(a*x[j] for j, a in rows[i].items() if j > i))/rows[i][i]
    return x


def solve(cells, lo, hi):
    nodes = sorted({p for t in cells for p in t[:3]})
    ids = {p: i for i, p in enumerate(p for p in nodes if lo < min(p) and max(p) < hi)}
    rows = [defaultdict(Q) for _ in ids]
    rhs = [Q(0) for _ in ids]
    geom = {t: geometry(t) for t in cells}
    assert len(geom) == len(cells) and sum(area for area, _ in geom.values()) == (hi-lo)**2
    for t, (area, g) in geom.items():
        for p, gp in zip(t, g):
            if p not in ids:
                continue
            i = ids[p]
            rhs[i] += t[3]*area/3
            for q, gq in zip(t, g):
                if q in ids:
                    rows[i][ids[q]] += area*dot(gp, gq)
    x = eliminate(rows, rhs[:])
    sol = {p: x[ids[p]] if p in ids else Q(0) for p in nodes}
    energy = sum(a*b for a, b in zip(rhs, x))  # ||grad u_h||^2
    interior = defaultdict(list)
    scores = {}
    grad = {}
    residual = dict.fromkeys(ids, Q(0))
    for t, (area, g) in geom.items():
        grad[t] = tuple(sum(sol[p]*gp[k] for p, gp in zip(t, g)) for k in (0, 1))
        scores[t] = area**2*t[3]**2  # Li v3 (2.3), h_T^2 = area
        for p, gp in zip(t, g):
            if p in ids:
                residual[p] += area*(Q(t[3], 3) - dot(grad[t], gp))
        for a, b in combinations(t[:3], 2):
            interior[edge(a, b)].append(t)
    assert not any(residual.values())
    assert sum(geom[t][0]*dot(g, g) for t, g in grad.items()) == energy
    data = sum(scores.values())
    for (a, b), pair in interior.items():
        if len(pair) == 1:
            assert any(a[i] == b[i] and a[i] in (lo, hi) for i in (0, 1))
            continue
        s, t = pair
        dx, dy = sub(a, b)
        jump_times_length = dot(sub(grad[s], grad[t]), (-dy, dx))
        for cell in pair:
            scores[cell] += jump_times_length**2/2
    return {p: sol[p] for p in ids}, energy, data, scores


def square():
    a, b, c, d = point(0, 0), point(1, 0), point(1, 1), point(0, 1)
    origin = midpoint(a, c)
    for load in ((1, 1, 1, 1), (0, 4, 0, 0)):
        base = [(origin, p, q, f) for p, q, f in zip((a,b,c,d), (b,c,d,a), load)]
        sol, old, _, scores = solve(base, 0, 1)
        assert sol == {origin: Q(1, 12)}
        print('load', load, 'scores^2 bottom/right/top/left:', *(scores[t] for t in base))
        runs = [('coarse', base), ('right', refine(base, {base[1]}, 2)),
                ('left', refine(base, {base[3]}, 2)), ('top', refine(base, {base[2]}, 2)),
                ('all', refine(base, set(base), 2))]
        for label, cells in runs:
            u, energy, data, local = solve(cells, 0, 1)
            assert energy >= old
            if load[0]:
                assert energy == old
            else:
                assert energy-old == dict(coarse=0, right=Q(1,252), left=Q(1,252),
                                          top=Q(1,288), all=Q(1,144))[label]
            if load[0] and label == 'all':
                assert len(cells) == 16 and len(u) == 5
                assert all(z == (Q(1,12) if p == origin else Q(1,24)) for p,z in u.items())
            print(label, len(cells), len(u), 'gain', energy-old, 'D', data,
                  'eta^2', sum(local.values()), 'center', u[origin])


def strips():
    cells = []
    for i, j in product(range(-8, 8), repeat=2):
        load = int(j in (-1, 0)) - int(i in (-1, 0))
        a, b = point(i, j), point(i+1, j+1)
        cells.extend(((point(i+1, j), a, b, load), (point(i, j+1), a, b, load)))
    u, energy, data, scores = solve(cells, -8, 8)
    c = u[1, 0]
    threshold = Q(99, 100)**2*max(scores.values())
    marks = {t for t in cells if scores[t] >= threshold}
    other = max(scores[t] for t in cells if t not in marks)
    assert other < Q(607, 1000) < threshold and max(scores.values()) == 4*c*c
    assert len(marks) == 2 and {t[0] for t in marks} == {(0, 0)}
    assert {midpoint(t[1], t[2]) for t in marks} == {point(-Q(1,2),Q(1,2)), point(Q(1,2),-Q(1,2))}
    print('strips: c =', c, 'max^2', float(4*c*c), 'threshold^2', float(threshold))
    print('next score^2 =', other, 'approx', float(other))
    fine = refine(cells, marks, 1)
    v, new_energy, new_data, new_scores = solve(fine, -8, 8)
    assert len(fine) == 516 and len(v) == 227
    assert all(v[p] == z for p, z in u.items()) and all(v[p] == 0 for p in v.keys()-u.keys())
    assert new_energy == energy and new_data == data and sum(new_scores.values()) == sum(scores.values())
    print('cells',len(cells),len(fine),'free',len(u),len(v),'gain', new_energy-energy,
          'D decrease',data-new_data,'eta^2 decrease',sum(scores.values())-sum(new_scores.values()))


if __name__ == '__main__':
    square()
    strips()
