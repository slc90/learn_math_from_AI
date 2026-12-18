# Erdős #260：论文、程序、题库各自保证了什么？

[研究卡](../cases/revisions.md) · [分段试走](../../routes/formalization.md) · 核查 2026-12-18。下列日期按 UTC；预印本记提交日，Git 记提交记录，不当作期刊发表日。以下为抽读和局部复算，未在本机重编译 Lean。

## 先分清四份稿件

[arXiv:2606.24972 版本页](https://arxiv.org/abs/2606.24972) 的 v1–v3 题为 *Positive dyadic density for rational weighted binary expansions*，v4 改为 *Sparse Polynomial-Weighted Expansions*。旧版的署名和证明路线不能自动套在新版上。

| 2026 | 实际对到哪里 | 影响判断的区别 |
|---|---|---|
| [06-23 · v1](https://arxiv.org/html/2606.24972v1) | Han Wang、José María Grau Ribas，摘要、§§1–2、§6 目录 | 定理 2.1 为二倍区间密度；摘要用加权停止时刻估计上界。不能据新版程序倒推这一版的论证也已核验。 |
| [07-15 · v2](https://arxiv.org/html/2606.24972v2) | Han Wang，§1.1–1.2、§5.1–5.2 | 定理 1.1 保留密度结论，改看重复间距的格点共线，按斜率在区间内外分别计数。推论 1.2 才是原题。 |
| [07-17 · v3](https://arxiv.org/abs/2606.24972v3) | Han Wang，摘要、Comments、[正文目录与附录 E 标题](https://arxiv.org/html/2606.24972v3) | 仍为二进制线性权；增加 Lean 链接，附录列两个局部例子。不推测署名变化原因。 |
| [08-24 · v4](https://arxiv.org/html/2606.24972v4) | Han Wang，定理 1.1、推论 1.2、引理 2.1–2.4、§3 内外计数及末尾披露 | 任意整数底、非零有理多项式权、幂次宽度窗口。文末披露 AI 辅助，并明确指向 `e708b58` 的主密度结论、推论及编号估计的有限形式。 |

**修订判断。** 只读 [08-23 的 README](https://github.com/Hanziwww/erdos260/blob/e708b584c9a3b54857f050d6b7efbecb8a5ea27a/README.md#L3-L39) 会把推广记为「手稿未公开」。v4 次日提交并反向固定这份代码；应改记「已有公开预印本」。反过来，也不能把 README 对二倍区间稿的说明理解为已逐字覆盖 v4。

## 亲自对照的两段

**一、每次到底数哪些格？** [07-17 提交](https://github.com/Hanziwww/erdos260/commit/ba33ea2d16682e5811f15549018795307b97be08) 的[入口](https://github.com/Hanziwww/erdos260/blob/ba33ea2d16682e5811f15549018795307b97be08/Erdos260.lean)只导入 `DeepMind`；[08-23 提交](https://github.com/Hanziwww/erdos260/commit/e708b584c9a3b54857f050d6b7efbecb8a5ea27a) 的[入口](https://github.com/Hanziwww/erdos260/blob/e708b584c9a3b54857f050d6b7efbecb8a5ea27a/Erdos260.lean)多导入 `PolynomialWindow.Completion`。[差异](https://github.com/Hanziwww/erdos260/compare/ba33ea2d16682e5811f15549018795307b97be08...e708b584c9a3b54857f050d6b7efbecb8a5ea27a)显示新证明另加，旧证明未被替换。

- 旧 [Basic 63–73](https://github.com/Hanziwww/erdos260/blob/ba33ea2d16682e5811f15549018795307b97be08/Erdos260/Basic.lean#L63-L73) 与 [Completion 609–617](https://github.com/Hanziwww/erdos260/blob/ba33ea2d16682e5811f15549018795307b97be08/Erdos260/Completion.lean#L609-L617)：`thm_main_density` 先固定最简分母 $Q$，再给 $c>0$，然后才任取无限集合 $S$ 与和 $\eta$；对充分大的 $L$，取 $X=2^L$，数 $(X,2X]$。
- 新 [Basic 23–34、58–63](https://github.com/Hanziwww/erdos260/blob/e708b584c9a3b54857f050d6b7efbecb8a5ea27a/Erdos260/PolynomialWindow/Basic.lean#L23-L63) 与 [Completion 9978–10018](https://github.com/Hanziwww/erdos260/blob/e708b584c9a3b54857f050d6b7efbecb8a5ea27a/Erdos260/PolynomialWindow/Completion.lean#L9978-L10018)：`thm_main` 已给 $b,p,S,\eta,\theta$ 后，才给 $c>0$ 和统一下限 $N_0$，再任取 $N,W$。核到左开右闭、$N^\theta\le W\le N$ 和求和假设 `HasSum`。允许自然数 0 只添有限有理项；对原文集合直接排除 0 即可。
- **不能偷换的量词**：v4 还说 $c$ 只需依赖 $b,p,\theta$ 和清掉多项式系数分母后，所得和的最简分母中与 $b$ 互素的部分。上面公开签名保证同一个 $c$ 管所有合格窗口，单看它不能推出这条跨集合的一致性。[内部 `thm_main_uniform` 9697–9710](https://github.com/Hanziwww/erdos260/blob/e708b584c9a3b54857f050d6b7efbecb8a5ea27a/Erdos260/PolynomialWindow/Completion.lean#L9697-L9710) 对正次数、固定的正规化整数多项式及互素分母先给 $c$，再选进位数据。公开层另有平移及常数权分支。**待查**：把平移后权的依赖追溯到原始参数，另核零次分支。尚未核到不等于已找到错误；[研究卡](../cases/revisions.md)的单个反例并不需要更强的统一性。

**二、直线为何能换成多项式？** v2 §5 式 (5) 与 [AffineLocking 267–277](https://github.com/Hanziwww/erdos260/blob/ba33ea2d16682e5811f15549018795307b97be08/Erdos260/AffineLocking.lean#L267-L277) 给归一化斜率 $\mu\mapsto 2^g\mu-1$；v4 §2 式 (7) 与 [Locking 1285–1291](https://github.com/Hanziwww/erdos260/blob/e708b584c9a3b54857f050d6b7efbecb8a5ea27a/Erdos260/PolynomialWindow/Locking.lean#L1285-L1291) 变成 $b^g\mu-1$。不只换了底：

1. [试走中的三点](../../routes/formalization.md)是次数 1 的小模型。一般情形，每段相同间距串总长 $G$，递推给出 $R_y+QF(y)$ 被 $b^G$ 整除。若 $F$ 次数至多为 $d$，以 $d+2$ 个终点作行，最后一列放 $R_y$，前面放常数到 $d$ 次的基函数。把 $QF$ 加入最后一列不改行列式，却让它被 $b^G$ 整除。**还须证明绝对值比这个数小**，才得到零，进而用 $d+1$ 个不同横坐标插值。[Lean 引理的大小、互异及整除条件](https://github.com/Hanziwww/erdos260/blob/e708b584c9a3b54857f050d6b7efbecb8a5ea27a/Erdos260/PolynomialWindow/Locking.lean#L1876-L1888)。
2. 设此时 $R_y=P(y)$，再跨同一个间距 $g$，新图是 $b^gP(y-g)-Qw(y)$。平移不改 $d$ 次项系数；把该系数除以非零的 $Q[w]_d$ 就得更新式。原文用二项式基，代码[用普通幂的系数](https://github.com/Hanziwww/erdos260/blob/e708b584c9a3b54857f050d6b7efbecb8a5ea27a/Erdos260/PolynomialWindow/Locking.lean#L1231-L1233)，两者最高次的换算因子 $d!$ 在比值中抵消。偶数格例 $\mu=3/9$，$g=1,2,3$ 分别变为 $-1/3,1/3,5/3$；只有 2 留在 $(0,1)$。
3. 还差的不是再算几个点。v4 引理 2.3 把每个起点往后 $m$ 个间距的跨度加总，邻项消去后约为 $mW$。若窗口稀疏，短串和罕见前缀的贡献不足；重复前缀才可用上面两步。§3 在区间外利用系数膨胀，在区间内利用保留的互素分母约束延续数。未独立复证总上界。式 (4) 里有 $N^{\varepsilon+o(1)}\log N/W$，固定 $\varepsilon<\theta$ 能压下去；若 $W=(\log N)^k$，这条估计不够，**并非**得到了反例。

## 有人检查过，与我们检查过

- [Formal Conjectures 题面 43–50](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/260.lean#L43-L50) 标 `research solved`，本文件留 `sorry`，外链[实际证明 92–132](https://github.com/Hanziwww/erdos260/blob/1f2baf4547f2c2805cdd160611b0b983f43941aa/Erdos260/DeepMind.lean#L92-L132)。对读两端，都是严格递增的整数值序列、比值趋向无穷、级数有和则该和无理。证明先取最终为正的尾部，有限前缀只加上有理数。[另一题库 4860 起](https://github.com/teorth/erdosproblems/blob/18cb92a53c57916bdff8621190fd6ef642ac58e7/data/problems.yaml#L4860-L4874) 标 `open (Lean)`，非形式化栏更新于 2025-08-31，形式化栏更新于 2026-11-29。二者指向**同一份**七月代码，不能算两次复核，也不能替代 v4 的核验。
- GitHub 运行记录 [七月](https://github.com/Hanziwww/erdos260/actions/runs/29584785288)、[八月](https://github.com/Hanziwww/erdos260/actions/runs/32637764698) 查询时均为 `success`。八月[工作流 26–112](https://github.com/Hanziwww/erdos260/blob/e708b584c9a3b54857f050d6b7efbecb8a5ea27a/.github/workflows/lean.yml#L26-L112) 检查五个结论的公理依赖不超出 `propext`、`Classical.choice`、`Quot.sound`，另设 leanchecker 与 Nanoda 检查。依赖：[Lean 4.32.0](https://github.com/Hanziwww/erdos260/blob/e708b584c9a3b54857f050d6b7efbecb8a5ea27a/lean-toolchain)、[Mathlib 锁定版本 81a5d257…](https://github.com/Hanziwww/erdos260/blob/e708b584c9a3b54857f050d6b7efbecb8a5ea27a/lake-manifest.json#L4-L13)。这是项目提供的运行证据，不是本地独立验证，更不是无公理证明。
- 查了 arXiv 版本记录、作者仓库 10 条提交与 Issues、Releases；按新旧题名、编号及 `polylogarithmic windows` 查后续，另以新题名与作者查 Crossref。未核到更晚版本、期刊刊发、撤稿或单列勘误；检索未命中不保证不存在。1990 年文献 [P. B. Borwein、T. A. Loring，*Some Questions of Erdös and Graham on Numbers of the Form* $\sum g_n/2^{g_n}$，Math. Comp. 54，377–394](https://www.jstor.org/stable/2008700) 只采用摘要所述条件，未声称复原其算法。未把聚合站的解题标签当结论。

## 可复算的小检查

以下 Python 3 只核对试走数字和分组边界。已运行；没有调用作者代码，也不验证无限结论。

```python
from fractions import Fraction
from math import isqrt

tail, carry = Fraction(8, 9), [8]
for n in range(1, 17):
    term = n if n % 2 == 0 else 0
    tail -= Fraction(term, 2**n)
    carry.append(2 * carry[-1] - 9 * term)
    assert carry[-1] == 9 * 2**n * tail
assert carry[12:17:2] == [44, 50, 56]
for y in (12, 14, 16):
    f = sum(2**j * (y - j) for j in range(0, 10, 2))
    assert carry[y] + 9*f == 1024 * carry[y - 10]
for L in range(1, 17):
    m = 2 + isqrt(L)
    picks = [j + 1 for j in range(2**L) if j % m < 2]
    q, r = divmod(2**L, m)
    assert len(picks) == 2*q + min(r, 2)
    assert 2**L + 1 - picks[-1] <= m  # 跨到下一块的首格
```
