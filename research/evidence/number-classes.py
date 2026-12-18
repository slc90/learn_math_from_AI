"""从仓库根目录运行 python research/evidence/number-classes.py，无第三方依赖。"""

from collections import Counter


def parts(n, cap):
    """每次取下一个最大加数；限制不递增以排除重复。"""
    if n == 0:
        yield ()
    for k in range(min(cap, n), 0, -1):
        for rest in parts(n-k, k):
            yield (k,) + rest


def crank(p):
    if not p:
        return 0
    ones = p.count(1)
    return p[0] if not ones else sum(x > ones for x in p) - ones


def ordinary(n, m):
    rank_bins, crank_bins = [0]*m, [0]*m
    for p in parts(n, n):
        rank_bins[(p[0]-len(p)) % m] += 1
        crank_bins[crank(p) % m] += 1
    print(n, 'rank:', rank_bins, 'crank:', crank_bins)
    return rank_bins, crank_bins


def coloured(n, colours):
    """直接生成有序的各色分拆；允许空色。"""
    if colours == 1:
        for p in parts(n, n):
            yield (p,)
        return
    for k in range(n+1):
        for p in parts(k, k):
            for rest in coloured(n-k, colours-1):
                yield (p,) + rest


def product_bins(n, weights):
    """另一条路：按大小、颜色依次乘几何级数；分数只留模 5 的余数。"""
    rows = [[0]*5 for _ in range(n+1)]
    rows[0][0] = 1
    for size in range(1, n+1):
        for w in weights:
            for total in range(size, n+1):  # 递增，故同一大小、颜色可重复取
                for r, count in enumerate(rows[total-size]):
                    rows[total][(r+w) % 5] += count
    return rows


def check_six():
    # 次序是 (正8, 负8, 正4, 负4, 正2, 负2)，三对不同颜色。
    weights = (8, -8, 4, -4, 2, -2)
    expanded = product_bins(19, weights)
    assert [expanded[i] for i in (4, 9, 14, 19)] == [
        [count]*5 for count in (63, 7256, 319545, 8330010)]
    for n in (4, 9):
        by_parts, by_crank = [0]*5, [0]*5
        for p in coloured(n, 6):
            by_parts[sum(w * len(c) for w, c in zip(weights, p)) % 5] += 1
            # 刊本式 (1.7) 后文字的一种直读：只给前三色普通 crank 加权。
            by_crank[sum(w * crank(c) for w, c in zip((8, 4, 2), p[:3])) % 5] += 1
        assert by_parts == expanded[n]
        assert by_crank == {4: [91, 64, 56, 57, 47], 9: [8132, 7439, 7076, 6958, 6675]}[n]
        print(n, 'six colours:', sum(by_parts), 'part counts:', by_parts, 'ordinary cranks:', by_crank)

    # 补余数；枚举的是指数的余数，非依靠前面四项外推。
    assert Counter(w % 5 for w in weights + (0, 0, 1, -1)) == Counter(list(range(5))*2)
    pairs = [(m, v) for m in range(5) for v in range(5)
             if (m*(m+1)//2 + v*(3*v+1)//2) % 5 == 4]
    assert pairs == [(2, 4)]


if __name__ == '__main__':
    for n, m, count in ((4, 5, 1), (5, 7, 1), (6, 11, 1), (9, 5, 6), (17, 11, 27)):
        rank, score = ordinary(n, m)
        assert score == [count]*m
        assert (rank == score) == (m != 11)
        if n == 6:
            assert rank == [1, 2, 1, 1, 0, 1, 1, 0, 1, 1, 2]
    check_six()
