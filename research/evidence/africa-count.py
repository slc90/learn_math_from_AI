"""A modern count, not an inference of anyone's drawing order.

Source of observed rows: African Music 6(2), 1982, front cover, Vamphulu.
Source of the two crossing pairs of rows: G. Kubik, ibid. 6(4), p. 82.
No facsimile, image analysis, or reconstruction of the curves.
"""
from itertools import product

# Manual transcription of the cover. Each tuple gives the occupied x positions
# in a row, from top to bottom. Use the shorter horizontal spacing as one unit.
observed_rows = (
    (-1, 1), (0,), (-1, 1), (0,),
    (-5, -3, -1, 1, 3, 5), (-4, -2, 0, 2, 4), (-5, -3, -1, 1, 3, 5),
    (0,), (-1, 1), (0,), (-1, 1),
)
observed = {(x, 5-i) for i, row in enumerate(observed_rows) for x in row}


def centres(rectangle):
    # Only test the small squares within each individual rectangle.
    return {(x+1, y+1) for x, y in rectangle
            if {(x+2, y), (x, y+2), (x+2, y+2)} <= rectangle}


h = set(product(range(-5, 6, 2), (-1, 1)))
v = {(y, x) for x, y in h}
base = h | v
between = centres(h) | centres(v)
assert (len(h)+len(v), len(h & v), len(base)) == (24, 4, 20)
assert centres(h) & centres(v) == {(0, 0)} and len(between) == 9
assert not (base & between) and base | between == observed
print('rows:', *(len(row) for row in observed_rows))
print('basic with repetitions:', len(h)+len(v), 'distinct:', len(base),
      'inserted:', len(between), 'cover:', len(observed))

# A counterexample: even the exact same row totals need not give this layout.
wrong = (observed - {(0, 4)}) | {(1, 4)}
assert sorted(y for x, y in observed) == sorted(y for x, y in wrong)
assert wrong != base | between

# Permutations of four positions, not rotations of the actual sheet or strokes.
# Starting at the bottom and moving counterclockwise: bottom, right, top, left.
places = ((0, -1), (1, 0), (0, 1), (-1, 0))
counts = [0, 0, 0]
for mirror, turns in product((False, True), range(4)):
    def transform(p):
        x, y = p
        if mirror:
            x = -x
        for _ in range(turns):
            x, y = -y, x
        return x, y

    assert set(map(transform, observed)) == observed
    order = tuple(places.index(transform(p)) for p in places)
    same_direction = all((order[(i+1) % 4]-order[i]) % 4 == 1 for i in range(4))
    counts[0] += 1
    counts[1] += same_direction
    counts[2] += same_direction and order[0] == 0
assert counts == [8, 4, 1]
print('preserve layout / also direction / also start:', *counts)
