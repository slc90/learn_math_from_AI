# 交付前复查 · 局部与整体

2026-12-18 按五线所引题名、作者和具体问题复查原稿、arXiv 版本史、期刊与公开项目；下列预印本均只见 v1，未查到勘误或撤回，未重跑计算证书或 Lean。

**[复分析 · 共同覆盖圆](../cases/complex.md)。** [Ziegler 12-03 在线，定理 1.1](https://link.springer.com/article/10.1007/s13324-026-01294-4)给复三次上界，不是最优值；精确值见 [Solyanik 11-17 稿](https://arxiv.org/abs/2611.22764v1)。其[12-07 稿](https://arxiv.org/abs/2612.10241v1)和 [Gushchin 12-08 稿，定理 1–2](https://arxiv.org/pdf/2612.13098v1#page=1)比较的是次数至多 $N$ 的两类标准化单叶多项式的**共同**半径，$N\ge3$ 时复侧严格更小，并非每个复系数例子都更小。三稿未见刊版；未查到一般复侧精确式或四次全局排除的新证书。

**[空间 · 唯一最近点](../cases/spaces.md)。** Bardamov、Skvortsov [12-08 稿定理 1.1、推论 5.1](https://arxiv.org/pdf/2612.13653v1#page=7)未见刊版或取代它的后续证明。保留原区分：每个无限维实 Hilbert 空间都有反例，但直和构造若正交补非零，补集就含整条直线，不能照搬两个原例的有界性。[可分版 Expected.lean 第 11–14 行](https://github.com/iuraskvortsov/chebyshev-hilbert-lean/blob/a7a0463c98894ca0bcd0fe574656a623c6e8c254/separable/Audit/Expected.lean#L11-L14)确实要求对每个中心恰有一个最近点，未要求补集有界。

**[求积](../cases/quadrature.md)／[分析路线](../../routes/analysis.md)。** 订正「未核实到发表」：Zhang 的 *Domain-uniform integration lower bounds and local information* 已列入 [Journal of Complexity 99，102111](https://www.sciencedirect.com/journal/journal-of-complexity/vol/99/suppl/C)（[DOI](https://doi.org/10.1016/j.jco.2026.102111)，卷标 2027-04；[Scilit](https://www.scilit.com/sources/019f25de51a1702c96d3af505b3c745d) 记 2026-12-04，未从原刊核得首发日）。未比对刊稿全文；[11-02 稿定理 1.1](https://arxiv.org/pdf/2611.08524v1#page=2)对归一化二阶光滑类给出的下界适用于所有体积为一的开集，允许确定性自适应取值，不含随机算法。未在所查文献中找到最佳统一常数的定值。本项目另有[立方体上的候选上界](../evidence/analysis-constant.md)，尚待外部审查。

**[测度 · 换尺](../cases/measure.md)。** Behmanush、Küçükaslan [04-15 稿定义 4、定理 3–4](https://arxiv.org/pdf/2604.13626v1#page=7)给充分性；未见同题刊版或后续必要性原稿。复核[本地反向例 §2](../evidence/measure-windows.md)：否定 (A) 后先固定同一个 $\varepsilon_0>0$，再逐层选 $t_n\to0$；全长 $t_n$ 的窗恰跨一周期，故所有中心在同一列窗长上的**换尺后**缺口比均至少为 $\varepsilon_0$，而剩余集长至少 $3/4$。因此 (A) 对「**每个**可测集在全尺度下几乎处处判对」也必要，对单个给定的集未必必要。[11-17 刊文](https://link.springer.com/article/10.1007/s40590-026-00983-1)另看指定尺度列，摘要不足以认定 (C) 就是 (A)。

**[凸性 · 不交圆盘](../cases/convex.md)。** Bundo、Nakai [12-08 稿定理 1、3](https://arxiv.org/pdf/2612.13642v1#page=7)报开盘 $12\le\sigma\le42$，十二点只需平移固定朝向的点阵。新增 Perrault [12-10 稿定理 1.1](https://arxiv.org/pdf/2612.16399v1#page=1)：还允许旋转；[TwelveCover.lean 末两命题](https://github.com/p2perrault/cover12points/blob/974ad4a0fe941606d7906a8b29919541098594b3/TwelveCover.lean#L13822-L13832)写的是距离 $\le1$、盘内互不交，不能直接替代要求 $<1$ 的证明。两稿未见刊版，未查到更紧的开盘界。
