# 从一叠线上的总数，能定出纸上每一点吗？

[试走](../../routes/shadows.md) · [推导与六点挑战](../evidence/shadows-abel.md) · [离线复算](../evidence/shadows-check.py) · [MSC 2020](https://msc2020.org/MSC_2020.pdf#page=115) 44A12、45E10（只取 Radon 变换与 Abel 型第一类方程）。

**亲试，非发现史。** 四格先填空列就能定图；枚举 16 张只得 15 种行列读数，两条对角互换便撞车。补一条斜线能拆开这一对，不能保证任意图。已知同心两层时两条弦就能由外往里剥，反而胜过全角反演；未知层界和任意墨色不再给这套消元法一个起点。下列史料不能串成「数格失败，才有积分」。

## 三次不同的问法

- **哪些线数据有原图、如何找回？** J. Radon，1917，[Über die Bestimmung von Funktionen durch ihre Integralwerte längs gewisser Mannigfaltigkeiten](https://archiv.saw-leipzig.de/saw-archive/publikationen-quellen/publikationen/berichte-ueber-die-verhandlungen-der-koeniglich-saechsischen-gesellschaft-der-wissenschaften-zu-leipzig-mathematisch-physische-klasse-bd-1/berichte-ueber-die-verhandlungen-der-koeniglich-saechsischen-gesellschaft-der-wissenschaften-zu-leipzig-mathematisch-physische-klasse-bd-69/ueber-die-bestimmung-von-funktionen-durch-ihre-integralwerte-laengs-gewisser-mannigfaltigkeiten)，[德文原文 pp.262–263，A，Sätze I–III](https://ebsd.info/pdf/Radon-1917.pdf#page=1) 定直线、切线均值及 Stieltjes 反演；[pp.264–266](https://ebsd.info/pdf/Radon-1917.pdf#page=2) 给平方换元与 Abel 思路，顾及正则性，转而直接验证 (III′)；[p.275](https://ebsd.info/pdf/Radon-1917.pdf#page=7) 明谢 Funk 的球面解法。原文在线抽取的 (2) 疑漏因子 $r$，据紧随的代入式与弦长自推，不断言原印有误。本线只取连续紧支撑图，另证两遍积分法，不用 [Satz IV](https://ebsd.info/pdf/Radon-1917.pdf#page=3) 的线数据充分条件代替这一类图的完整刻画。
- **需要多少方向？** A. Rényi，[On projections of probability distributions (1952)，p.133](https://static.renyi.hu/renyi_cikkek/1952_on_projections_of_probability_distributions.pdf#page=3) 明记有限点猜想由 G. Hajós 证明；[pp.137–138，定理 2、3](https://static.renyi.hu/renyi_cikkek/1952_on_projections_of_probability_distributions.pdf#page=7)：平面连续紧支撑图任意无穷多不同方向足够；$n$ 个正质量点任意 $n+1$ 向足够，$n$ 向不总够。每向都要全部位置的精确数据。复算页改用矩与多项式，不冒充原文特征函数证明。
- **行列和相同的图到底差在哪？** H. J. Ryser，[Combinatorial Properties of Matrices of Zeros and Ones (1957)，§3 p.375 定理 3.1](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/S0008414X00044734#page=5)：同行列和的 0–1 矩阵可经有限次换对角互达，选的两行两列不必相邻。这是完整的离散说明，不是连续图的反演定理。

## 2026 · 哪些难处还在？

**方向少：先把能重影的图做小。** C. G. Lester、R. H. Sørensen，[How many sorted projections determine any n points in k dimensions? 版本史](https://arxiv.org/abs/2611.06470v4)。同看 p.7 定理 1.3，平面等重点允许重合：[11-04 v1](https://arxiv.org/pdf/2611.06470v1#page=7) 每四向分组，[11-14 v2](https://arxiv.org/pdf/2611.06470v2#page=11) 改每五向，[11-24 v4 引理 3.3](https://arxiv.org/pdf/2611.06470v4#page=12) 保留。代五向，反例每图点数上界由 10 降到 6。要点是让两张图互为半转，每一向的投影各自重新配对，而非逐向翻倍。核十五个配对等式和退化列；没重跑注 3.4 穷搜。**任选五向均有反例**不等于一对图骗过所有方向。[p.21](https://arxiv.org/pdf/2611.06470v4#page=21) 追问任意七向对每图 16 点是否也必有反例。

**读数不自洽：还原规则怎么选？** 回到实数格子。ADRT 沿递归拼出的数字线每列取一个格，越界补零，非弦长积分。[Rim，§2 (2)–(6)](https://arxiv.org/pdf/2610.23363v2#page=5) 取 $N=2$ 的第三组恰得路线五个数。保留了冗余和左逆的选择，删去了四组配合和随尺度变坏的误差。五个读数不相容时，正交投回可行读数的残差平方为 $1/5$，只改一条为 1，后者却可能正好猜对原图。

- W. Li、K. Otness、K. Ren、D. Rim，[An explicit spectral decomposition of the ADRT 版本史](https://arxiv.org/abs/2412.11151v3)，2024-12-15 首稿 → [2026-01-07 v3 定理 5.2](https://arxiv.org/pdf/2412.11151v3#page=22) → [BIT 66:37，2026-05-26 刊本，定理 4 (5.8)、§6](https://link.springer.com/article/10.1007/s10543-026-01134-8)。边长 $N=2^n$，逐层谱分解倒推，精确算术、数据在值域内时 $O(N^2\log^2 N)$ 次运算。不要由「伪逆」一词推成对所有输入都给全局最小二乘解；浮点误差也会逐层放大。
- D. Rim，[Explicit Oblique Inverses of the Approximate Discrete Radon Transform](https://arxiv.org/abs/2610.23363v2)，[10-16 v1](https://arxiv.org/pdf/2610.23363v1#page=10) → [12-08 v2 定理 4.1 (14)](https://arxiv.org/pdf/2610.23363v2#page=10)。各组先筛掉容易放大误差的分量，再合起来校正；阈值为正且合成矩阵 $E^\top F E$ 可逆才有左逆恒等式。它约束正确数据，不能替任意误差兜底。[两版都有的表 12](https://arxiv.org/pdf/2610.23363v2#page=27) 中，三团高斯、直接插值、$N=128$，未加噪、模型相差 0.7%，多项式版误差相对最小二乘误差随参数由 $0.2N$ 改为 $5N$ 从 10.4 倍降到 1.33 倍。v2 [增 §7.8](https://arxiv.org/pdf/2610.23363v2#page=29) 测演化后不自洽的数据。仍是实验；[§§8–9](https://arxiv.org/pdf/2610.23363v2#page=35) 明说最小奇异值约按 $N^{1/4}$ 增长未证，不能把由此代出的复杂度指数当定理。

**反查台阶。** 数格 → 弦长 → 转角平均 → 换元换序、基本定理；无穷方向证明另要多项式逼近。五数例不靠微积分，往大图才要矩阵投影、奇异值、离散傅里叶与多项式近似。只由「加起来」不能推出可逆：缩小墨滴说明即使所有方向齐全，在图和数据都比最大误差时，连续图的逆在零点也不连续；它没给固定矩阵的误差界。

**2026-12-18 二次滚查。** 重开三份 arXiv 版本栏及 BIT 刊页，按题名、编号、七向 16 点与 ADRT 最小奇异值追后版、勘误、撤回和发表。可核到上列版本；未检出会改变这两项判断的后文或订正，Lester–Sørensen 与 Rim 独著均只按预印本。Rim 列的[代码存档](https://doi.org/10.5281/zenodo.23406686)未能读到，未复现大图基准；未把通讯或作者数表当独立证明。
