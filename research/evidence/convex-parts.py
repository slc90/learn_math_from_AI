"""First stage ONLY of Bundo & Nakai, arXiv:2612.13642v1, §3.1.

Count candidate partitions of 43 marks, NOT feasible placements. Python 3.10+,
standard library. No input files, no downloading, no third-party verifier.
"""
from itertools import combinations

# Coordinates multiplied by 8 (radius 8, adjacent points separated by 2).
R = 8
P = ([(x, y) for x in range(-8, 9, 2) for y in (-2, 0, 2)] +
     [(x, y) for x in range(-7, 8, 2) for y in (-4, 4)])


def sign(a):
    return (a > 0) - (a < 0)


def compare(a, b, c, d):
    """Sign of a-b*sqrt(c/d), with c>=0 and d>0; square only like signs."""
    if not c or not b:
        return sign(a)
    if sign(a) != sign(b):
        return -sign(b)
    return sign(a) * sign(a*a*d - b*b*c)


def candidates():
    rows = set()
    touched = set()
    for (x, y), (u, v) in combinations(P, 2):
        dx, dy = u-x, v-y
        d = dx*dx + dy*dy
        c = 4*R*R-d
        if c < 0:
            continue
        touched.update(((x, y), (u, v)))
        for s in (-1, 1):
            # Vertex = midpoint + s*(-dy,dx)*sqrt(c/d)/2. Subtract R^2
            # from the squared distance from (i,j) to this vertex.
            inside = on = 0
            for k, (i, j) in enumerate(P):
                a = (i-x)*(i-u) + (j-y)*(j-v)
                b = s*((j-y)*dx-(i-x)*dy)
                rel = compare(a, b, c, d)
                if rel < 0:
                    inside |= 1 << k
                elif rel == 0:
                    on |= 1 << k
            # All subsets of boundary marks: an overestimate is allowed.
            rows.add(inside)
            sub = on
            while sub:
                rows.add(inside | sub)
                sub = (sub-1) & on
    assert touched == set(P)
    rows.discard(0)
    return sorted(rows)


def bits(m):
    while m:
        bit = m & -m
        yield bit.bit_length()-1
        m ^= bit


def count(rows):
    # One column per mark. Bit j of incident[i] indicates row j contains i.
    incident = [0]*len(P)
    for j, row in enumerate(rows):
        for i in bits(row):
            incident[i] |= 1 << j
    conflicts = []
    for row in rows:
        clash = 0
        for i in bits(row):
            clash |= incident[i]
        conflicts.append(clash)

    # Available rows depend only on the uncovered columns.
    memo = {0: 1}

    def solve(uncovered, available):
        if uncovered not in memo:
            pick = min((incident[i] & available for i in bits(uncovered)),
                       key=int.bit_count)
            memo[uncovered] = sum(solve(uncovered ^ rows[j], available & ~conflicts[j])
                                  for j in bits(pick))
        return memo[uncovered]

    return solve((1 << len(P))-1, (1 << len(rows))-1)


if __name__ == '__main__':
    assert len(set(P)) == len(P) == 43
    rows = candidates()
    partitions = count(rows)
    print('candidates:', len(rows), 'partitions:', partitions, '(geometry not tested)')
    assert partitions == 90493
