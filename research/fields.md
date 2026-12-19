# 按数学分支找问题

想知道一门学科在这里走到了哪儿，可以先找一个自己认识的名词，再看旁边那个问号。链接打开的是题面。想先看研究进度，去[地图](map.md)查同一题的近作和未决处；只想核某一句，去翻[原始材料和复算记录](index.md)。

[算术张量几何](#tensor) · [逻辑与基础](#logic) · [组合与计算](#discrete) · [代数与范畴](#algebra) · [数论与代数几何](#number) · [群与表示](#groups) · [拓扑](#topology) · [几何](#geometry) · [分析](#analysis) · [方程与数值](#equations) · [概率与统计](#probability) · [动力系统](#motion) · [数学物理](#physics) · [决策](#decisions) · [历史、教育与传播](#history)

题目各列一次，交叉处可以从任一边理解。下面的分组没有先后，也没有把「做过一道题」算作「这一科已经齐了」。若想核对分类中的空缺，另有[三套学科目录反查](coverage.md)。

<a id="tensor"></a>

## 算术张量几何

**[三个人要亮出同一张牌，线该怎么接？](../routes/tensor.md)** 列出四行记录就能试。把三个人连成一个三角形，每个人都能区分四种输入，为什么仍未必能同时报对？

| 想追哪层问题 | 可以从哪里进去 |
|---|---|
| 张量与组合：一份不合算，一起做许多份呢？ | [用每条边的九种标记做出五位共同信息](evidence/tensor-triples.md)，再把取整损失压到每位趋零。 |
| 几何：从不同方向切开一张接线图，怎样合账？ | [在五个点上转动量尺](evidence/tensor-widths.md)。注意每一刀允许重新挑子块；若先把几张图相加，各刀最贵的未必是同一张图。 |
| 算术：普通距离与整除条件为什么要同时看？ | [三阶单位阵的误差试验](evidence/tensor-minors.md)和[取迹](evidence/tensor-places.md)分别看两种误差怎样限制秩、怎样自然地一起出现。 |
| 多表相加：每张表能不能各挑一刀？ | [三人切片](evidence/tensor-slices.md)和[挑颜色](evidence/tensor-colors.md)以后，换成[长桌与分割秩](evidence/tensor-partition.md)。这里可以自己证明任意人数共用**一个**颜色的一类下界。 |
| 多组人分别拿牌，又准多张表相加呢？ | [两头各四色，中间人拿一对](evidence/tensor-stars.md)。顺着距离逐层计费，[三个半格换掉一行](evidence/tensor-cycles.md)决定最后能不能再省。 |
| 读论文：推广到了哪一步？ | [主定理代入与自证范围](cases/tensor.md#scope) · [同是六个元素，换群后怎样变](evidence/tensor-six.md) · [原稿、后续稿与形式核验的界线](evidence/tensor-status.md)。 |

若只想试一件反直觉的事：让三盏灯[全亮或全灭，与恰好亮一盏](evidence/tensor-lamps.md)，两张表能否互换？在相容计价规则下给出同价证明后，还可以试着把三角形切去一个角。

这里的「几何」可以在图上量到，「算术」会管住同一格能怎样改。下方还有数论里的**算术几何**：它问的是另一件事，比如一批有理点投影到平面后还剩多少个不同的像。

<a id="logic"></a>

## 逻辑、集合论与数学基础

- [无穷集合与选择](../routes/foundations.md)、[可计算性](../routes/logic.md)：能给每个盒子挑一个代表，与能按要求算出第一个选择，分别要什么？
- [证明论](../routes/proofs.md)：去掉引理还证得出，证明会短些吗？[形式化与进位](../routes/formalization.md)：机器认下的那个量词顺序，是原题要的吗？
- [模型论](../routes/definable.md)：先把实曲线按可定义性分段，再筛有理点。这里看的是 o-极小结构的一个计数问题，没展开一般模型分类。

<a id="discrete"></a>

## 组合、图论与理论计算机科学

- [图上的路](../routes/bridges.md)和[铺砖与匹配](../routes/tiles.md)：已经做完的一半，能修成完整方案吗？[随机图与极值](../routes/threshold.md)：最多能留下多少条边，所有最优解都长一样吗？
- [偏序与线性扩张](../routes/order.md)看一问能排掉多少个排列；[查询复杂度](../routes/queries.md)看最坏还要翻几张；[信息论与编码](../routes/information.md)看收到一串符号能不能唯一断开。三种「省」用的尺子不同。

<a id="algebra"></a>

## 代数、范畴与同调

- [线性消元](../routes/algebra.md)、[多项式与平方和](../routes/polynomials.md)、[域扩张与根的置换](../routes/roots.md)：解一次，找到一个统一公式，或让一个根决定其他根，各缺什么？
- [普遍代数与恒等式](../routes/identities.md)问几条规则够用；[辫子与 Yang–Baxter 方程](../routes/braid.md)问换一条交叉路径还能不能给出相同结果。
- [范畴论](../routes/gluing.md)用过河的两班船检验「推出」的泛性质；[同调代数](../routes/exactness.md)用整数加倍找张量积丢掉的单射，再算 Tor。这里已把两种构造分别当成研究对象，尚未系统研究导出范畴。

<a id="number"></a>

## 数论、算术几何与代数几何

- [单位分数](../routes/fractions.md)、[分拆同余](../routes/number.md)、[素数间隙与筛法](../routes/primes.md)：分母预算、按余数分组、用同余类盖住一段整数，哪一步需要整体构造？
- [代数数论](../routes/ideal.md)：理想能否单生，类数相同的类群会不会不同？[局部数论与 p 进分析](../routes/local.md)：每层都有根，手上这一根能一直接下去吗？
- [模形式与自守基变换](../routes/modular.md)看 Hecke 作用、扩域和素点；[算术几何](../routes/heights.md)看有理点、投影与高度。一个局部读数还不能替代一般互反律。
- [曲面上的直线](../routes/intersections.md)绕圈会换位吗？[概形](../routes/scheme.md)让两点相撞后还能留下方向；[层与上同调](../routes/sheaf.md)把两张坐标图上各自改不掉的接缝算出来。

<a id="groups"></a>

## 群、李理论与表示论

- [有限群表示](../routes/characters.md)：把灯的位置互换，用特征标看张量平方漏了什么。与上面的六元素例不同，这里在找表示的不可约成分。
- [圆周作用与权](../routes/symmetry.md)：八盏灯没有对称，能保证选得出一条轴吗？[三维旋转与李括号](../routes/rotations.md)：一个轴上读到的频率，换轴还够用吗？
- [非紧群的酉表示](../routes/unitary.md)：平移和伸缩何时能留下信号的相位信息？例子走到实仿射群，不替代一般半单群的表示分类。

<a id="topology"></a>

## 拓扑与数据的形状

- [点集拓扑](../routes/neighborhoods.md)：给出收敛序列和通过每张邻域抽查单，何时不是一回事？[绳结](../routes/topology.md)：改一次交叉，怎样知道有没有解开？
- [持久同调](../routes/persistence.md)追踪数据里的洞；[向量丛与拓扑 K 理论](../routes/stable.md)和[同伦论](../routes/homotopy.md)都问升维后还剩什么。向量丛那题给丛添平凡方向，后者悬挂球面映射；算出第一个正稳定茎不等于分类完了。

<a id="geometry"></a>

## 几何、变分与整体分析

- [平面剪拼](../routes/geometry.md)和[凸几何覆盖](../routes/convex.md)研究块怎么放；[曲率](../routes/curvature.md)把角度差换成区域信息；[几何流](../routes/curves.md)看曲线缩短时面积能预告什么。
- [路径空间与 Morse 指标](../routes/paths.md)：只挪一站都更费力，联动呢？[辛几何](../routes/symplectic.md)问一个窗口能否装入另一个；[接触几何](../routes/contact.md)问一条轨道回到绳上时端点是否不同。

<a id="analysis"></a>

## 实分析、复分析、调和分析与算子

- [求积](../routes/analysis.md)、[级数与截断](../routes/series.md)、[平均与可和法](../routes/averages.md)、[测度与积分](../routes/measure.md)：有限张算纸的误差，和极限究竟存在不存在，各能怎样查？
- [单复变与单叶性](../routes/complex.md)、[多复变与 Bergman 核](../routes/several.md)、[势论与容量](../routes/potential.md)：映射重叠、区域缺口、薄片能留住的电荷，分别怎样受形状影响？
- [正交多项式与特殊函数](../routes/special.md)看零点能否一起控制；[调和分析与 Kakeya 问题](../routes/kakeya.md)看多方向重叠；[积分几何与反演](../routes/shadows.md)看线上的总量能否恢复平面上的分布。
- [泛函分析](../routes/spaces.md)问最近点能否取到；[算子与近似交换](../routes/operators.md)问小误差能否修正；[谱理论与逆谱](../routes/spectrum.md)问两串音高能否还原一条弹簧链。

<a id="equations"></a>

## 偏微分方程与数值分析

- [热方程与 Fourier 模式](../routes/heat.md)、[守恒律与激波](../routes/shocks.md)、[随机偏微分方程](../routes/noise.md)：怎样才算解，能否选出唯一的解，又能不能在一个点读到它？标量熵解和加性噪声均有适用条件。
- [数值线性代数](../routes/numerics.md)追踪支路更新的舍入误差；[自适应有限元](../routes/mesh.md)对照网格加密和真正的误差下降。两题都能让多算一步看似毫无收获，原因却不同。

<a id="probability"></a>

## 概率、统计与学习理论

- [集卡与相关](../routes/probability.md)、[随机游走与首返](../routes/randomwalk.md)、[随机分析与 Itô 积分](../routes/variation.md)：知道每一步的分布、等到第一次回来、把沿途的量加起来，需要保留哪些记录？
- [未见质量估计](../routes/statistics.md)问新结果还有多常见；[统计学习与 VC 维](../routes/prediction.md)问重试后换一格还能否预测；[贝叶斯推断](../routes/bayes.md)区分未知均值和下一笔；[滤波与数据同化](../routes/filtering.md)追问没直接测的量怎么修正。

<a id="motion"></a>

## 动力系统、遍历论与数学生态

- [逃逸与熵](../routes/dynamics.md)、[无理旋转与遍历平均](../routes/ergodic.md)、[天体力学与三体](../routes/orbits.md)：长时间以后，剩多少点、拍到多少次、同一条轨道回来几次？比例趋稳仍可能伴随累计偏差无界。
- [非负矩阵与年龄结构](../routes/cohorts.md)关心下一代的构成；[种群动力学](../routes/population.md)从相同的正平衡出发，换拥挤机制，看受扰以后能否共存。

<a id="physics"></a>

## 数学物理、力学与观测

- [几何光学](../routes/light.md)、[弹性与屈曲](../routes/elastic.md)、[广义相对论](../routes/gravity.md)：从给定几何里选路径，到比较形变的稳定性，再到直接检验几何本身是否满足场方程。
- [统计力学](../routes/physics.md)、[格点规范场](../routes/gauge.md)、[动理学](../routes/kinetic.md)：要保留分界线、闭圈还是碰撞搭档？这里能检验格点和粒子模型，不据此宣称解决连续场的一般问题。
- [量子关联与 Bell 不等式](../routes/quantum.md)问几张小表可否共用经典来源；[水波与海底压力](../routes/flow.md)和[凌星测光](../routes/stars.md)问观测值到底混进了哪些量。

<a id="decisions"></a>

## 优化、控制与决策

- [优化](../routes/optimization.md)按预算挑步长；[控制论](../routes/control.md)从输出判断能否稳定；[动态规划与强化学习](../routes/policy.md)区分能指定重试和只有旧记录两种条件。
- [博弈论](../routes/games.md)和[社会选择](../routes/seats.md)分别看策略与配额；[金融数学与鞅运输](../routes/pricing.md)用虚构的八格表检验多一条报价能否缩小区间。

<a id="history"></a>

## 数学史、教育与公众传播

- [和算与算额](../routes/sangaku.md)：算对一个直径，能不能把失传的原图画回来？对照[泥板](cases/archive.md)、[译注](cases/archive-algebra.md)、[结绳](cases/archive-cords.md)、[画法](cases/archive-field.md)与[赞比亚沙画的两次刊载](evidence/africa-notes.md)。后五项是史料对照，不另计题。
- [教育研究](../routes/edstudy.md)：按学校抽签，能把每张卷子当成独立一签吗？[数学传播](../routes/scales.md)：换了坐标轴，图形的比例和读者的判断分别改变了多少？这两题都不提供本项目的学习成效证据。

[回首页](../README.md) · [按手边想做的事挑](../LEARNING.md#choose) · [查前沿及局限](map.md) · [复算一项](checks.md)
