"""两块全表、三块排除：有理数精算；不推断任意长度。"""
from fractions import Fraction as F


def total(*ds):
    return sum((F(1, d) for d in ds), F(0))


def last(u, previous):
    assert u > 0
    return max(previous + 1, 1 // u + 1)


def check(r, best, count):
    a0, b0, c0 = best
    assert 1 // r + 1 == 7 and total(13, 14) < total(a0, b0) < r
    rows = []
    for a in range(7, 13):
        b = last(r - total(a), a)
        rows.append((r - total(a, b), a, b))
    print(r, [(a, b, str(gap)) for gap, a, b in rows])
    assert [row[1:] for row in rows if row[0] == min(rows)[0]] == [(a0, b0)]
    assert c0 == last(r - total(a0, b0), b0)

    # 若 1/a+1/b+1/c >= s，必有 3/a >= s、2/b >= s-1/a。
    # 给定前两项，最大的可行第三项胜过同一开头的所有其他选择。
    s = total(*best)
    seen, rivals = 0, []
    for a in range(last(r, 1), 3 // s + 1):
        assert s > total(a)
        for b in range(last(r - total(a), a), 2 // (s - total(a)) + 1):
            c = last(r - total(a, b), b)
            seen += 1
            if total(a, b, c) >= s:
                rivals.append((a, b, c))
    print('prefixes:', seen, 'winners:', rivals, 'gap:', r - s)
    assert rivals == [best] and seen == count


if __name__ == '__main__':
    assert total(8, 52, 104) == total(7, 91) == total(12, 26, 52, 78) == F(2, 13)
    assert total(8, 26) == total(8, 52, 104, 104) == F(9, 55) - F(1, 5720)
    assert total(8, 26) - total(7, 49) == F(1, 5096)
    assert total(8, 26) < F(9, 55) < total(7, 48)
    assert total(7, 48) - total(8, 26) == F(1, 4368)
    check(F(2, 13), (7, 92, 8373), 239)
    check(F(9, 55), (8, 26, 5721), 162)
