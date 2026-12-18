# 五份、七份都分匀了，十一份呢？

把一个正整数写成若干正整数之和，不计顺序。一张纸上只写一种拆法。**只看手里这一张纸，不知道它排第几，能把所有纸条恰好分成一样多的几堆吗？**

**从总数表到这个问题｜2026-12-18 核。** [Ramanujan，*Some properties of p(n)*，1919，§1 (1)–(3)、§§2–3](https://ramanujan.sirinudi.org/Volumes/published/ram25.pdf#page=1) 说他从 MacMahon 算到 200 的表看到几串规律。选其中三串：$5n+4,7n+5,11n+6$ 的拆法数分别是 5、7、11 的倍数。这篇给前两串证明，不把第三串也算进去。[Dyson，*Some guesses in the theory of partitions*，1944，pp.10–11 (4)–(11)](https://qseries.org/fgarvan/references/dyson/dyson-1944.pdf#page=1) 明说，总数的证明没告诉他怎样直接分。他猜最大项减项数（rank）能分前两串，也点明照搬到第三串不行。[pp.14–15 的两张余数表](https://qseries.org/fgarvan/references/dyson/dyson-1944.pdf#page=3) 给了他继续猜的理由：模 7 时别的几串余数也有规律，模 11 时相似的规律还在。他给期待中的另一条规则起名 crank，未给算法。

**复演，非作者试算记录。** 4 的五张纸依次是 `4, 31, 22, 211, 1111`（每个数字是一项）。rank 依次为 `3, 1, 0, −1, −3`，除以 5 的余数不重不漏。5 的七张纸同样能分匀。到 6 却有 `411` 和 `33` 都得 1。共 11 张，已不可能每堆一张。到 17 有 297 张，余数 0 一堆有 29 张、余数 5 只有 25 张。对总数取余一次比逐张打分省事，只是答不了新的问题。

**区分反例和一条证明没做通。** rank 的 5、7 两条由 Atkin、Swinnerton-Dyer 证明（[1954 刊录](https://doi.org/10.1112/plms/s3-4.1.84)，原证明未通读，依据下文 p.2 及 1988 文 p.167）。[Garvan，*A new approach to the Dyson rank conjectures*，§1、§3、§5 末](https://arxiv.org/pdf/2012.06676v1#page=18) 另试一种级数法，做出了 5 的证明，对 7 却没找到需要的第四个方程。这和 11 的失败不同。

**换规则。** [Andrews、Garvan，*Dyson’s crank of a partition*，1988，pp.167–169 (1.4)–(1.15)、定义、定理 1](https://doi.org/10.1090/S0273-0979-1988-15637-6)（[作者上传原文](https://www.researchgate.net/publication/245990167_Dyson%27s_crank_of_a_partition)）先回顾有正负权的三份拆法，再证明对总和大于 1，每个分数的带符号总计都等于普通拆法按新规得这个分数的张数。新规：没 1 取最大项；有 $a$ 个 1 就数**严格大于 $a$** 的项，再减 $a$。于是 `411` 得 −1，`33` 得 3。这一步给出分类，不是堆与堆之间的直接配对法。论文间有明确引用；下面的六色比较是我们的复核。

[试走：为什么多记一个数？](../../routes/number.md) · [试算：列纸条与乘积展开相互校验](../evidence/number-classes.py)
