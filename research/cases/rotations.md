# 同样两个角，顺序换了为什么对不上红点？

[试走](../../routes/rotations.md) · [括号、换轴、卷积复算](../evidence/rotations-blocks.md) · [离线小验](../evidence/rotations-check.py) · [MSC 17B10](https://msc2020.org/MSC_2020.pdf#page=48)、[43A30、43A75](https://msc2020.org/MSC_2020.pdf#page=114)，限三维旋转与低次表示，不代表非结合代数全域。

**两种旧办法各省掉什么？** 同轴角度只做加法；异轴时追三根箭头，每次都要按顺序更新。两次四分之一圈交换，右边红点一个到前、一个到底下；两次改成半圈却又相同。把角同时缩到 $t$，前向分数差是 $\sin^2t$，一阶相加正好看不见；除以 $t^2$ 才留下第三根轴的起步速度。红点、矩阵极限和下列离线试验均是教学重构。

**原典。** O. Rodrigues，[Des lois géométriques… (1840)，§§8–9，pp.391–392](https://www.numdam.org/item/JMPA_1840_1_5__380_0.pdf#page=13) 用两平面的夹角合成相交轴的旋转，明确区别两次换序时的合角与合轴，也说无穷小转动的次序无关。按一阶读与上例相容；不说他算过或漏算了此括号。S. Lie、F. Engel，[Theorie der Transformationsgruppen I (1888)，Merker 英译第 5 章 pp.105–106 式 (7)](https://arxiv.org/pdf/1003.3202v1#page=119) 在微分算子背景以展开消项验 Jacobi 恒等式。这里改用矩阵，未据此断言两文直接相承。

**由速度到整张表。** 二次花纹 $Q$ 的转法是 $RQR^T$，起步是 $XQ-QX$，Jacobi 保证它保括号。花纹在球上，匹配分数却在转动群上：一次花纹有三个系数，两张一次花纹相配的表有九个基元。只按合角分类后，$R_{yx}$ 与零表混同；同九个矩阵元逐一作内积可恢复。已验 24 个纸盒朝向、81 对二阶矩与 1944 项卷积读数，另给连续平均的证明。任意 $L^2$ 表需 [Peter–Weyl 展开，见下文 v3 §2](https://arxiv.org/pdf/2602.06677v3#page=4)，只借完备性，不从纸盒推出。

## 2026 · 两种不同的代价

**换一次轴，扫很多角。** J. Ivanic、K. Ruedenberg，[Rotation Matrices for Real Spherical Harmonics (1996)，摘要](https://doi.org/10.1021/jp953350u) 直接由三阶矩阵递推；[1998 勘误 pp.9099–9100](https://pubs.acs.org/doi/pdfplus/10.1021/jp9833350#page=1) 改 (6.7)、(7.9b,c) 的符号和 (7.9a) 下标。未逐式复现原递推。

- E. Fontana、D. Lodi Rizzini、F. Pasetti，[A Lie-Algebraic Formulation of Real Spherical Harmonic Rotation，11-26 v1](https://arxiv.org/abs/2611.36286v1)：[§2.3 (17)–(21)、§3 (22)](https://arxiv.org/pdf/2611.36286v1#page=8) 固定轴仍有整数倍转角，不同层可独立算；[§3.3 (71)–(73)](https://arxiv.org/pdf/2611.36286v1#page=17) 把只依赖轴的换基留在两边。注意 p.8 式 (20) 后的文字把方向写反：按 $R=UR_zU^T$ 须是 $Ue_z=u$，把 $u$ 送回竖轴的是 $U^T$；按 p.18 的逆矩阵方向及红点复算采用后者。
- [§§6.4–6.6，图 3–4](https://arxiv.org/pdf/2611.36286v1#page=28)：作者的三峰例，最高层 64，同轴 360 角的相关分数耗时 51.3 ms，其中准备 49.0 ms；只转一次且需所有层时，原递推反而最快。另一个 16 层上限的对齐试验 20 次中 6 次停在别的局部峰。不能外推为全局寻优或普遍加速。待减小重正交化成本；[RIMSH 固定版 README，Conventions](https://github.com/dlr1516/rimsh/blob/69d71d7361305e1ba2fe21137068b93552397554/README.md#conventions) 另记轴极接近竖直时的精度限制，[该次提交](https://github.com/dlr1516/rimsh/commit/69d71d7361305e1ba2fe21137068b93552397554) 改引文，不是算法订正。未运行其 MATLAB 基准。

**把所有姿态摊成三角表。** R. Hielscher、E. Wünsche，[On the Role of the Double Fourier Sphere Method in Fast Algorithms on SO(3)，版本史](https://arxiv.org/abs/2602.06677v3)。欧拉角的中间角 $\beta$ 在公平平均中带 $\sin\beta$ 权；把三角都当均匀，靠近两极会算得过重。仅 $R_{zz}$ 的平方均值就从 $1/3$ 变成 $1/2$。表多光滑才能保住平方可积？

- [02-06 v1 引理 9、定理 10](https://arxiv.org/pdf/2602.06677v1#page=10) 只用酉性粗界要求 $s>1$；[02-25 v2 对应段](https://arxiv.org/pdf/2602.06677v2#page=10) 分开估极端与中部，放宽到 $s>3/4$；[06-08 v3 §3.3 引理 8–9、定理 10、推论 11–12](https://arxiv.org/pdf/2602.06677v3#page=9) 和 [7 月刊本 ACHA 85，101907，§3.3 引理 2、推论 2](https://www.sciencedirect.com/science/article/pii/S1063520326000552) 保留该充分条件与 $s<1/2$ 反例。**[半阶端点另算](../evidence/rotations-endpoint.md)** 是自推，$H^{1/2}\to L^2$ 已作项目内交叉核对，正阶推广与锐性另列待审；均非论文明示结果或首创声明。
- 同作者 [08-21 v1，A Harmonic Framework…，引理 5 式 (4)](https://arxiv.org/pdf/2608.21235v1#page=7) 是旁支，不是端点修订：随球轴与桌上轴之间切换，向量场分量的最高层至多增一。例：随球恒指右的轴在桌上是 $R e_x$，朝前分量恰为原来的 $R_{yx}$，从常数到一次。一般上界另需表示的张量积分解，未在此通讲。

**反向台阶。** 三角投影可直接试分数；括号要乘法与求导，二次花纹加对称矩阵与迹，表的正反演靠内积与不变平均。高层计算另要矩阵指数、正交化及误差分析；三角表另要 Fourier 级数、加权平方和。轴固定才回接[转盘](../../routes/symmetry.md)，不能把整数权逐个照搬到全群。

**2026-12-18 二次滚查。** 重开三份版本史、关键公式与刊方正文，按题名、编号、同轴实球谐旋转、欧拉角拉回的半阶界追后稿、勘误、撤回及发表。8 月与 11 月两篇仍只核到 v1；未检到改变以上判断的后文或订正。7 月为卷期，首次在线日未核实。未以检索空白断定端点仍是全领域公开问题。
