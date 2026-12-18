# 一个洞没了，另一个刚好出现，能从每张图的洞数看出来吗？

只给两两距离，先画短边，再放宽距离，凑齐三条边便铺面。边可以一直增加，洞却能消失。若对输入点还要分批放行，多试几种加边和放点的顺序，能拼回整个变化过程吗？[先走四点与六点例子](../../routes/persistence.md)。

## 原文究竟想省掉哪一步

- Herbert Edelsbrunner、David Letscher、Afra Zomorodian，[*Topological Persistence and Simplification*，2002-11-01](https://doi.org/10.1007/s00454-002-2885-2)，[原刊 §§1、3，尤其 pp.517–518 式 (3) 与图 5](https://math.uchicago.edu/~shmuel/AAT-readings/Data%20Analysis%20/Edelsbrunner-Letscher-Zomordian.pdf#page=7)。作者想给几何简化排优先次序，用特征的寿命来衡量。只记当前有几个，与配对谁生谁死不同。p.518 先按中间隔了几步算，再讨论用实际参数差；路线用后者，不把先后插入同长边的细碎过程算成新洞。长寿也不自动等于统计显著。
- **原文的一处阅读陷阱**：p.517 写到单射，紧接着却取前后同调间自然映射的**像**。四边圈随后被铺平时，此映射会从一维送到零维，不可能总是单射。式 (3) 把早期的圈模掉后来成为边界的那些，恰给出这个像，能照用。这里是据反例辨读措辞，不是正式勘误，也不据此断言算法有误。
- Afra Zomorodian、Gunnar Carlsson，[*Computing Persistent Homology*，2004-11-19 发布，2005 卷](https://doi.org/10.1007/s00454-004-1146-y)，[§§3.1–3.3，pp.259–261，推论 3.1](https://link.springer.com/content/pdf/10.1007/s00454-004-1146-y.pdf#page=11)：在域上把“传到下一站”当作乘一个变量，由分次模分解得寿命区间。只须有限个变化阶段时，路线另用从末站往回读一个坐标来证明，条有重数。分类的是**给定次数的持久模**，不是原始点集。
- Gunnar Carlsson、Afra Zomorodian，[*The Theory of Multidimensional Persistence*，2009-04-24，§5.2、§6 定理 12、§7](https://link.springer.com/content/pdf/10.1007/s00454-009-9176-0.pdf#page=21)：记每对可比位置间的映射秩，一参时等价于条形码，多参时仍有用但不完整。我们不照搬“没有离散分类”作笼统断言；下面直接给两张有限距离表，精确说出哪种记录分不出它们。

## 同一台六点实验，两次少记了一件事

这是**教学构造**，不是论文的原始数据。动机是让旧路先成功，再使它必败。固定两端，中间开四条路，在两条路之间架一条横边就用两个三角形抹掉它们的差。标记决定哪些点先进入。见[距离表、逐步提示及交错距离的上下界](../../routes/persistence.md)。

| 比较 | 较省力的记录做到哪里 | 还要保留什么 |
|---|---|---|
| 乙与丙，所有点都进场 | 五次洞数同为 0、1、2、1、0。还知道每步相邻映射的秩也不够 | 3 到 5 的复合映射秩是 1 和 0；在一条链上记全秩就够 |
| 甲与乙，两个阈值 | 十格，含原地的 45 个可比对的秩全相同；故所有单调切片的条形码都一样 | 在同一个二维空间里，两条入像之和的维数为 1 和 2。甲能拆为区间，乙因两条入像和一条出核互不同而不能；交错距离恰为 1 |

若只问一个固定放行日程，仍直接用一参条形码。45 是记录的表项数，不是时间复杂度下界。保留各格空间和相邻箭头的矩阵、让每个方格交换，即能复合得全部箭头；同构要求**同一格换一次基，同时照顾所有入箭和出箭**，不许每条切片各换各的。

[离线复演](../evidence/persistence-check.py)：在仓库根运行 `python -I -S -B research/evidence/persistence-check.py`。直接对边界矩阵做模 2 消元，不输入期望的条形码。早期圈空间为 $Z$，后期三角形边界张成 $B$，秩就算 $\dim(Z+B)-\dim B$。以上数值已复查；交错上下界是手证。

## 是特意挑了数才失败吗？

Ángel Javier Alonso、Michael Kerber、Primoz Skraba，*Probabilistic Analysis of Multiparameter Persistence Decompositions into Intervals*，[2024-03-18 v1，§4.2 引理 4.11](https://arxiv.org/pdf/2403.11939v1#page=12) → [SoCG 2024-06-06 刊本](https://doi.org/10.4230/LIPIcs.SoCG.2024.6)，[pp.6:4–6:7、6:12–6:14，定理 1、5，图 2、引理 4、15](https://drops.dagstuhl.de/storage/00lipics/lipics-vol293-socg2024/LIPIcs.SoCG.2024.6/LIPIcs.SoCG.2024.6.pdf#page=6)。刊本图 2 左是乙所复演的四格代数障碍；作者另给平面点集，不是这张距离表。他们按直径 $\le 2r$，这里用 $t=2r$。原文还记下一次失败：把 Čech 中的点原样搬到 Rips，三角形填得太早，得另造图 7 的构型。

- **先查自己的模型**：在乙把 P、Q、J、K 的两个阈值各上移 $1/3$，只要各距离与标记改动不超过 $1/4$ 且仍是度量，四站进入的点、边和面就不变。故不可分解不是非得精确同时加边。但不能由此说任意扰动下甲乙的全部切片仍相同，也没证明这张表能摆在平面里。
- **再看统计条件**：只取单位正方形内平均点数为 $n$ 的齐次 Poisson 采样、独立均匀标记、一次同调。作者的平面障碍耐小扰动，缩放后装进带空白隔离带的小方格。面积 $1/n$ 的格子里，指定几个小邻域各恰好落一点、其余留空、标记顺序合用的概率有固定正下界 $p$；能摆至少 $n/2$ 个独立格子（$n$ 足够大）。全都错过的概率至多 $(1-p)^{n/2}$。隔离使这个坏部分在所需四站上成为直和项，足以排除全图的区间分解。此处定理 5 原述为球并，Rips 的延伸见 §4.2 末段，不能把两个复形直接等同。
- [原文末节，p.6:16](https://drops.dagstuhl.de/storage/00lipics/lipics-vol293-socg2024/LIPIcs.SoCG.2024.6/LIPIcs.SoCG.2024.6.pdf#page=16)追问噪声区的非区间项能活多久、数量有无中心极限定律。小格法只要撞见一次；数中选的独立格子，不等于数整个模的不可分解项，区间分解失败也不等于大部分项都坏。下一小步：跟踪两格首次接通前后，局部直和项能否继续各自延伸。

## 退到矩形类，能否恢复一参的精确距离？

1. Michael Lesnick，*The Theory of the Interleaving Distance on Multidimensional Persistence Modules*，[v4，2015-02-02，pp.2、11–12，定理 3.4](https://arxiv.org/pdf/1106.5305v4#page=12)，[2015-03-24 刊出](https://doi.org/10.1007/s10208-015-9255-y)。逐点有限维的一参情形，交错距离与条形码瓶颈距离相等。前者比较整套传送，后者是配对问题。
2. Håvard Bakke Bjerkevik，[v1，2016-09-07，p.2、§4](https://arxiv.org/pdf/1609.02086v1#page=2) → [v3，2020-01-21，§5](https://arxiv.org/pdf/1609.02086v3#page=17) → [*On the Stability of Interval Decomposable Persistence Modules*，2021-05-11 刊，定理 4.3、例 5.1–5.2](https://doi.org/10.1007/s00454-021-00298-0)。标题与编号改了；矩形可分解类的界 $d_B\le(2n-1)d_I$ 及二维常数 3 的反例已在 v1。以 arXiv 版本戳为准，不用 v1 PDF 题头显示的 2022 日期。上面脚本另核了刊本例 5.2 的两矩阵互逆、平移 1 时各非零项的角点条件和六种配对，最优代价 3。[路线](../../routes/persistence.md)说明为什么互逆本身还不够。
3. Mujtaba Ali、Tom Needham，*Intrinsic Interleaving Distance on the Space of Rectangle-Decomposable Persistence Modules*，[提交 2026-12-02 v1](https://arxiv.org/abs/2612.04235v1)（PDF 题头 12-03）。[p.2、例 3.5、命题 3.6](https://arxiv.org/pdf/2612.04235v1#page=10)明确记载原方案失败：在两个方块 $[0,6]^2$ 和 $[1,7]\times[-1,5]$ 间用一般交错插值，中点竟不能拆成矩形。只看中点在左下角附近的四个位置：$(0.5,-0.5)$ 是零，分别向右、向上各移 1 的两点都非零，且同送进右上角的同一维。若来自一个矩形就必须含左下角。这正是甲的拐角障碍。失败的是**这条插值**，直接平移单个方块仍可行。
4. [定义 2.8–2.9、命题 4.2、定理 4.4、推论 4.5](https://arxiv.org/pdf/2612.04235v1#page=17)：在文中规定的有限直和类（有界矩形、指定的主上集与主下集）里，作者报告 $\widehat d_I=d_B$。一边按匹配逐块移动或缩掉；反向把路径细分，在各基点附近用局部配对与 Hausdorff 距离的关系，把路长从下界住。全程得留在该类，**不是**推翻 Bjerkevik 的 $d_I\ne d_B$。定理 4.7 的稳定性改进还要求过滤函数族中有连接两端的单位速测地线，全程产生合规的有限矩形分解；只查两端不够。

**核查截至 2026-12-18**：以上英文论文按原刊、会议版、arXiv 版本分别定位；检索题名、作者、`2612.04235`、`rectangle-decomposable`、`intrinsic interleaving`、`Poisson`、`non-interval summands`、`central limit` 及勘误、撤回词。Ali–Needham 只核到 v1，未查到刊本、正式更正、撤回或上述概率问题的直接解答。不把无命中当作证明。已核有限实例、四格障碍、插值中点和证明路线，未独立复证一般局部匹配引理及统计论文的密度估计推广。
