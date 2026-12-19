# 「算术张量几何」是哪篇？先拿两个小张量验一验

初查 **2026-12-18**。当时是备选题；12 月 19 日复对两篇主稿、发布史、两份形式化说明和讲解稿的依赖范围，已另写[接线问题](../../routes/tensor.md)与[研究卡](../cases/tensor.md)。以下保留初查时的版本记录，不把一般结论当成其他题的先修。这里的 *arithmetic tensor geometry* 指 OpenAI 把张量各指标放在平面上、研究逐点线性变换的代价，并追问**通常意义下的小误差与整除意义下的小误差同时出现时，代价下界还剩多少**。平面上的点决定哪些指标可以一起操作；数域的「位」决定怎样量大小。两者不是同一种点。

## 先分稿，再谈依赖

下列仓库稿署名均为 OpenAI。核对的是仓库原文 `build/main.tex`、各稿说明及[发布史](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/history.md#L3-L24)，不是据文件名推断正文。以下日期均在 2026 年。

1. **上游，11 月 24 日版**：[Euclidean geometry in the asymptotic spectrum of tensors](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/README.md)。后面原稿 §1.1 引其定理 1.1、5.3 的平面情形，处理**精确**变换。这里核到的是被引版及引用位置，未逐版比对上游证明。
2. **原稿，family 382**：[Arithmetic tensor geometry，PDF](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Arithmetic-tensor-geometry-December-11-2026/paper.pdf)。[正文署期](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L30-L32) 12 月 9 日，[目录与引文版](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Arithmetic-tensor-geometry-December-11-2026/README.md) 12 月 11 日，[PR #8](https://github.com/openai/math/pull/8) 于 12 月 12 日合入 [0a7d702](https://github.com/openai/math/commit/0a7d702ba75db81ba09de7600adeefcd637588c1)。三个日期不等于三次修订。新增难点在两种误差下的稳定性，见下。
3. **同批伴随稿**：[Adelic comparison for tensors and Hodge filtrations](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/README.md)，同为 12 月 11 日版。[引言及定理 A.1 概述](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L161-L203)：用原稿的几何，在固定全虚数域上，对每个正尺度在各位取局部泛函的分布，以张量的高度控制加权期望差额；标量情形回到乘积公式。这是另一篇论文，不是原稿副标题。
4. **新稿，family 385**：[Simultaneous adelic comparison and arithmetic tensor geometry，PDF](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/paper.pdf)，[版次及发布史](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/README.md)记 12 月 14 日；[PR #9](https://github.com/openai/math/pull/9) 于 12 月 15 日合入 [d8a83e9](https://github.com/openai/math/commit/d8a83e95f2784780115951f4e26343f0de305676)。[定理 1.3 及其后说明](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L187-L254)明确回指伴随稿 A.1。新意在量词：同一个几何泛函、每个素数一份概率律，经缩放同时服务于所有非零代数整数系数张量及一切正尺度，可在取期望前用同一次实现比较不同张量。**不是 12 月 11 日原稿的 v2 或勘误。**

## 不靠大定理，可以验到哪里？

先看原稿 [§1.1](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L125-L204)。每个点可对自己手里的指标合在一起做线性变换，不可把别处的指标拿来一起算。两点距离 1，共享一个二值指标是 $e_1\otimes e_1+e_2\otimes e_2$，也就是矩阵 $I_2$。再让单位正三角形的第三点共享**同一个**指标，得到 $Y=e_{111}+e_{222}$，其中 $e_{ijk}=e_i\otimes e_j\otimes e_k$。按「凸包半周长 × 指标取值数的以 2 为底的对数」定义，线段按长度计，费用从 1 变成 $3/2$。这一步只是代定义，未证明任何下界。

**试过最便宜的检验：把三阶数组摊成矩阵。** 取原稿 [§1.2 末的例子](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L310-L334) 的 $d=2$，另一张量 $U=e_{122}+e_{212}+e_{221}$。按第一指标分行，列按 $11,12,21,22$ 排：

$$
Y_{1|23}=\begin{pmatrix}1&0&0&0\\0&0&0&1\end{pmatrix},\qquad
U_{1|23}=\begin{pmatrix}0&0&0&1\\0&1&1&0\end{pmatrix}.
$$

两者都秩 2，且对指标置换对称，所以三种切法全相同。秩是必要检验，因为逐点变换在每种展开下都变成左右乘矩阵。但能否据此断定 $U$ 可变成 $Y$？

**独立补验，限单份、精确、复数线性变换。** 若能，三处的 $2\times2$ 矩阵必须都可逆，否则在相应切法下输出秩至多 1。把第一指标的两个切片按 $a,b$ 线性组合，所得矩阵的行列式分别是

$$
\det\begin{pmatrix}a&0\\0&b\end{pmatrix}=ab,\qquad
\det\begin{pmatrix}0&b\\b&a\end{pmatrix}=-b^2.
$$

第一处可逆变换只会给 $(a,b)$ 做可逆换元，另两处只把行列式乘以非零常数。两条不同的零直线不能由一条重线变来。故**所有展开秩都相同仍不足以判定可转换**。这个反例不依赖论文的谱泛函，也没有声称 $d=2$ 时论文给的谱上界已严格分离二者。

**同价仍不能替代换元检验。** [单灯表与补角](tensor-lamps.md)从这里反方向发问。按同时比较稿的相容计价条件，两张表都能恰好取到半周长乘 $\log 2$（自然对数）。沿三点预印本的合并思路，还能试到任意有限平面灯集。这里不据同价断言存在转换。

**真正跨出去的一步。** 在上述三角形上，每条「线」只在两点间共享一个指标。取若干独立的线做张量积，再逐点线性变换，算一项。原稿 [§1.2 定理 1.1 及其推论](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L217-L301) 给出以下主张。设 $Y^{\otimes n}=Z_n+G_n+L_n$，其中：

- $Z_n$ 是 $2^{o(n)}$ 个这样的项之和，且每个坐标属于 $2^{-b_n}\mathbb Z$；
- $G_n$ 每个坐标属于 $2^{q_n}\mathbb Z$，整数 $b_n\ge0,q_n\ge1$ 满足 $b_n/q_n\to0$；
- $\|L_n\|_F/\|Y\|_F^n\to0$，这里用所有坐标的欧氏范数。

那么**至少一项**的加权线长不低于 $3n/2-o(n)$。这不是单份恰花 1.5 比特、不是每项都有此下界，也不是任意通信模型的上界。上一段行列式证明不能处理张量幂、求和和两种误差。若继续读，先追问[域迹怎样同时产生这两种误差](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L336-L366)，不要直接跳到下游猜想。

## 同名、质疑和核验边界

- **相关但不是原稿。** Pengbin Feng，[Arithmetic Tensor Geometry and the Cost of Sharing Information](https://arxiv.org/abs/2612.21913v1)，2026-12-14，arXiv:2612.21913v1。其 [§§4–5、附录 B.1–B.3](https://arxiv.org/html/2612.21913v1) 讲解并使用上述工作。附录说明自己的引理 14.3a 用到原稿定理 5.8、8.1 的论证，而所列形式检查并未确立这两个中间结果。这是对证据范围的提醒，不是数学反例或独立验完原稿的报告。
- **误线索。** [arXiv:2607.06798v1](https://arxiv.org/abs/2607.06798v1) 是 Robert Barish、Kam Hang Cheng、Hoi Ping Luk 于 2026-07-07 提交的 *Dihedral Tilings of the Sphere by Kites and Regular Polygons*，研究球面铺砌。未核到与这里的稿件有依赖关系，不能用作原文或勘误编号。
- **仓库给出的核验范围。** [仓库自述](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/README.md#L1-L10)把内部模型产出定位为研究原始材料；[382 范围说明](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/docs/382.md#L12-L19)明确说本组 Comparator 的陈述不覆盖一般张量界和 Hodge 滤过的 adelic 比较；[385 范围说明](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/docs/385.md#L8-L12)说明 Beal 的形式证明走不同路线，另三篇（含同时比较）主结果不在覆盖范围。两次发布 PR 都注明准备 PR 时未运行或未重跑 Lean 和 Comparator。本次没有重放。不能由同组别的终点形式化倒推每个中间引理已核验。
- **截至核查日**，可见发布史和两份主稿的版本说明未列这两稿的勘误、撤回或替换；在限定的官方仓库、原文与 arXiv 中未核到指向具体证明步骤的公开反驳。两次 PR 的讨论均限协作者，沉默不是认可。仓库以预印本引用；期刊录用、独立同行评议和一般张量界的完整独立验证均未知。这不否定论文，也不构成对其下游结论的背书。
