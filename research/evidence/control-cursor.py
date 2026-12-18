"""Exact arithmetic for routes/control.md. Run with ordinary Python, not -O."""

from fractions import Fraction as F
from itertools import permutations, product
from math import prod


def move(state, u):
    q, v = state
    return q + v + F(u, 2), v + u


def stop(q, v):
    return -q - F(3 * v, 2), q + F(v, 2)


def delayed(q, v, error=0, lag=0):
    # At times 1, 2, 3 the pointer is still coasting. The two active
    # intervals read samples aged 2 and 3. Our gains are piecewise constant,
    # not the Gramian-based gains in Zhang and Fridman, arXiv:2610.38417v2.
    y1, y2, y3 = (q + (i - lag) * v for i in (1, 2, 3))
    y2 += error
    a, b = F(-9 * y2 + 7 * y1, 2), F(5 * y3 - 3 * y2, 2)
    end = move(move((q + 4 * v, v), a), b)
    return (a, b), end


def cursor():
    for q, v in ((0, 1), (0, -1), (1, 0), (F(1, 3), F(-2, 5))):
        a, b = stop(q, v)
        assert move(move((q, v), a), b) == (0, 0)
        assert delayed(q, v)[1] == (0, 0)
        lag = F(1, 3)
        state = delayed(q, v, lag=lag)[1]
        assert state == (lag * v, 0)
        assert delayed(*state, lag=lag)[1] == (0, 0)
        print(f"({q}, {v}) -> inputs {a}, {b}; delayed {delayed(q, v)[0]}")
    assert move((0, 1), -2) == (0, -1)
    eps = F(1, 100)
    residual = delayed(0, 1, error=eps)[1]
    assert residual == (-15 * eps / 2, -6 * eps)
    print("sample 2 + 1/100 ->", residual)


def det4(rows):
    def term(p):
        inv = sum(p[i] > p[j] for j in range(4) for i in range(j))
        return (-1)**inv * prod(row[j] for row, j in zip(rows, p))
    return sum(map(term, permutations(range(4))))


def signs():
    # Eremenko, gpolep.pdf (2026-10-03), pp. 3-4; Ferudun, Remark 3.3.
    # Five points determine each quartic. The identity is at most affine in
    # each of a,b,c,d, so a two-point grid in each variable suffices too.
    for e in (-1, 1):
        for a, b, c, d in product((0, 1), repeat=4):
            for z in range(-2, 3):
                det = det4(((z*z, 1, z, 0), (z+e, z*z, 1, z),
                            (a, b, 1, 0), (c, d, 0, 1)))
                assert det == (z**4 - (a+d)*z**3 + (a*d-b*c)*z**2
                               + (e*b+c-1)*z + a-e)
                if e == -1:
                    # Directly from F,G,H in Byrnes & Anderson, Example 4.
                    assert det == det4(((z-a, -b, 0, -1), (-c, z-d, -1, 0),
                                        (-1, 0, z, 1), (0, 1, 0, z)))
    for z in range(-2, 3):
        assert det4(((z, 2, 0, -1), (-3, z+4, -1, 0),
                     (-1, 0, z, 1), (0, 1, 0, z))) == (z+1)**4
    print("two signs verified; e=-1, K=((0,-2),(3,-4)) -> (z+1)^4")


if __name__ == '__main__':
    cursor()
    signs()
