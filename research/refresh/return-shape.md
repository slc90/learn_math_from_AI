# 形状与极限：再查一遍结论能用到哪儿

返回 [研究地图](../map.md#move) · [直接回到极限组](../map.md#limit)

**复查日 2026-12-19。** 只回访 12 月 18 日地图这两组的十四道旧题，各挑一句容易用过头的话。下列月日均在 2026 年，arXiv 日期按提交历史，不当作刊期。逐项打开所列来源；说“仍是”只指该版本页当时未列更新或撤回，不保证其他地方没有后续。除注明的几步外，没有重证整篇论文、重跑作者工程或逐版逐行比对。

## 换个方向，究竟能看见什么？

| 题与卡 | 回到哪一版、哪一步 | 核完以后怎么读 |
|---|---|---|
| [钟面灯的位置](../cases/symmetry.md) | Bujack 等[版史](https://arxiv.org/abs/2612.19075)仍为 10-06 v1 → 12-15 v2；对读 [§4.4 推论 6 及图 3 后、§4.5 式 (58)](https://arxiv.org/html/2612.19075v2#S4.SS4)。 | 区分的是保留下来的三维矩张量组：从零阶到截断阶要共用**同一个**正交变换，允许反射。形式化一节列的是多项式的生成式，不能把它读成恢复原点云。与 Hordan 等[10-19 v1 摘要及版史](https://arxiv.org/abs/2610.26612)中的点云分离次数界仍是两问。 |
| [纸盒红点](../cases/rotations.md) | Fontana 等[11-26 v1](https://arxiv.org/abs/2611.36286)，查 [§6.4 式 (119)、图 3 与 §6.6](https://arxiv.org/html/2611.36286v1#S6.SS4)。 | 固定轴才可复用换基，相关函数只剩角度的三角多项式。作者把预计算算入了 360 角的整趟计时；最高阶 64 时的 76 倍是相关值相对递推的实测，不是任意转轴的保证。只转一次且要所有阶，作者仍报递推最快。 |
| [搬运与转向](../cases/operators.md) | Dor-On、Hall、Kachkovskiy [07-22 v3 版注](https://arxiv.org/abs/2510.03674)与 [§1.1 式 (1.3)、定理 1.2 的短证明](https://arxiv.org/html/2510.03674v3#S1.SS1)；另查 Lubotzky、Salomon [07-20 v1 摘要及版史](https://arxiv.org/abs/2607.17578)。 | 前一稿在交换子的算子范数小于 2 时定义绕数。绕数为零、不改变矩阵大小的修复指数从 $1/30$ 改进到 $2/15$，确是引理 1.3 的 $2/5$ 乘定理 1.4 的 $1/3$。另一稿允许增维且增幅占比趋零，不能借它删掉同维修复的绕数条件。没把此上界升级成最优值。 |
| [三股辫上盖印](../cases/braid.md) | Militaru [12-07 v1 → 12-16 v2](https://arxiv.org/abs/2612.11635)，版注为补三条参考与致谢；重读 [定理 3.12 及证明末段](https://arxiv.org/html/2612.11635v2#S3)。 | $8m$ 元族同时通过 N1–N4；若整张表来自同集合上的 skew left brace，置换 $a$ 将是阿贝尔群自同构，固定子群指数二，由引理 3.11 平方应为恒等，实际却是四阶。这个矛盾并没有禁止嵌进更大集合；五符号容器的最小尺寸仍非该定理。 |
| [曲面上找直线](../cases/intersections.md) | Allcock、Basak、Looijenga [10-12 v1](https://arxiv.org/abs/2610.16080)，核 [式 (1.1)、定理 1.1 至问题 1.2](https://arxiv.org/html/2610.16080v1#S1)。 | Petersen 图的 Artin 群向目标满射；论文呈示用它与图自同构群的半直积再加关系。令绕判别式的小圈平方为一，才得 $W(E_6)$；改用六次幂则得另一商。三阶的覆盖变换群已有指认，不等于三至五阶覆盖空间都已有几何解释。这里只查原文提问，未判定今天仍公开。 |
| [量三根绳](../cases/curvature.md) | Agnoletto 等[10-27 v1](https://arxiv.org/abs/2610.37817)，核 [定理 1.1、注 1.2 与 §3 开头](https://arxiv.org/html/2610.37817v1#S1)。 | 作者对 Cartan–Hadamard 流形、截面曲率不超过常数 $\bar k\le0$ 声称全体积比较。刚性说的是有一个有限周长、正有限体积的集合实际达到模型值；仅两个下确界相等，不能就此指定一个球。对非光滑空间另有条件，未复核 §3 的归约所依赖的前稿。 |
| [位置窗与动量窗](../cases/symplectic.md) | Vicente [12-05 v3 的修订说明](https://arxiv.org/abs/2505.07572)明确更动假设。另读 Tang、Zhang [12-11 v1](https://arxiv.org/abs/2612.18952)，[§2 引理 2.1、2.2 至例 2.5](https://arxiv.org/html/2612.18952v1#S2)。 | 后稿不是旧稿恢复原条件。两窗须分别关于原点对称、凸且放在共轭拉格朗日子空间，但第二窗不必等于第一窗的极体。设其中能放下的极体最大倍数为 $r$，宽度下界和柱容量上界都为 $4r$；盒子给 $4\min_i a_i b_i$。核了缩放与夹逼，没独立重证所引极体乘积嵌入。 |

## 加密、截断与取极限：先固定了什么？

| 题与卡 | 回到哪一版、哪一步 | 核完以后怎么读 |
|---|---|---|
| [量拱窗](../cases/quadrature.md) | Zhang [11-02 v1](https://arxiv.org/abs/2611.08524)，[定理 1.1 式 (1.3)–(1.5)](https://arxiv.org/html/2611.08524v1#S1)；[原刊卷目](https://www.sciencedirect.com/journal/journal-of-complexity/vol/99/suppl/C)列第 99 卷 102111。 | 归一化二阶类在任意单位体积开集，确定性自适应取值的最坏误差至少为 $n^{-2/d}/(8\pi e)$；加强到任意位置的局部信息时，文中另写全空间光滑类与三条界。立方体给同阶上界，不给最佳统一常数。卷目说明文章已可正式引用，卷标为 **2027 年 4 月**，未核到在线首日或刊稿全文。 |
| [两张圆周算纸](../cases/series.md) | Sulaiman [12-08 v1.2 页 4 §5](https://nihalsulaiman.com/downloads/science/n-prime/Madhava-Corrections-Paper-v1.2.pdf#page=4)与 [12-10 项目页 The speed at every depth](https://nihalsulaiman.com/n-prime/kerala/)；Pandey 两位作者 [12-14 刊页摘要 Results](https://www.journalacri.com/index.php/ACRI/article/view/2330)。 | 纸稿猜想 2 下的推论 2 有条件；网页改标已证并给积分峰值和生成函数鞍点思路，出版栏仍挂 v1.2，未见替换它的证明稿。固定比例的指数不挑出每个整数预算的最优拆法。另文只核到摘要：第 $k$ 个收敛分数的唯一性限于 $(k-1,k)$ 型和指定失准量 $o(n^{-2k})$，未读到 PDF 正文。 |
| [筹码反复取放](../cases/averages.md) | Erdoğan、Topçu [03-20 刊 §3 定义 9、定理 6](https://www.mdpi.com/2227-7390/14/6/1048)与[更新表](https://www.mdpi.com/2227-7390/14/6/1048/notes)；Erdoğan [09-20 刊页 30573–30574 例 2](https://www.aimspress.com/aimspress-data/math/2026/9/PDF/math-11-09-1211.pdf#page=8)。 | 前刊记 06-23 换 PDF、09-03 更新网页；现网页仍从端点 Abel 收敛推出有界。后文下端 $(-1)^k k$ 无界，Abel 均值 $-x(1-x)/(1+x)^2$ 却趋零，上端恒多 1。由此直接否定前述推断。两份 PDF 未能对比；记录中未见正式勘误，不把后文当撤回通知。 |
| [挪横线数面积](../cases/measure.md) | Behmanush、Küçükaslan [04-15 v1](https://arxiv.org/abs/2604.13626)，[页 7–8 定义 4、定理 3–4](https://arxiv.org/pdf/2604.13626v1#page=7)和[证明](https://arxiv.org/html/2604.13626v1)；同作者[11-17 另文，卷 32 第 151 篇摘要](https://link.springer.com/article/10.1007/s40590-026-00983-1)。 | (A) 让同一个缩小比例对所有充分小的窗长都奏效，故普通密度点也是换尺后的密度点。这是充分性；旧卡的必要性推演不是文中定理。刊文改看给定尺度列，摘要只说明全尺度通过则序列也通过，并另列条件 (C)，看不出 (C) 是否就是 (A)。 |
| [画一张不重叠的图](../cases/complex.md) | Gushchin [12-08 v1](https://arxiv.org/abs/2612.13098)，[页 1 定理 1–2、页 2 前人结果，页 10 §4 开头](https://arxiv.org/pdf/2612.13098v1#page=1)。 | 标准化单叶多项式类的共同半径在 $N=1,2$ 实复相同，$N\ge3$ 才是复侧严格小；从“至多 $N$ 次”改成“恰 $N$ 次”，文中明确仍成立。实侧精确式也给典型实类。没据此填写一般复侧精确式；边界自切处的小扰动是否保持单叶未逐弧复验。 |
| [双圆盘缺一个点](../cases/several.md) | Fu [11-11 v1](https://arxiv.org/abs/2611.15406)，[式 (1.2)、定理 1.1、1.3 和推论 1.4](https://arxiv.org/html/2611.15406v1#S1)。 | 固定实数 $1<\gamma<2$ 再令正 $t$ 充分小，指定的 $v$ 盘内有 $\lceil1/(\gamma-1)\rceil-1$ 个单零点。换成 $t=1/10$、$a=b=1/\sqrt{10}$，钉住第二点和第一点所在直线，令 $\gamma\downarrow1$，全容许截面计重给的是与 $1/(\gamma-1)$ 同阶，不是刚才的整数公式。 |
| [两只旋钮两张价单](../cases/spaces.md) | Bardamov、Skvortsov [12-08 v1 与附件记录](https://arxiv.org/abs/2612.13653)，[§5 推论 5.1 的证明](https://arxiv.org/html/2612.13653v1#S5)及可分例 [Expected.lean 第 11–14 行](https://github.com/iuraskvortsov/chebyshev-hilbert-lean/blob/a7a0463c98894ca0bcd0fe574656a623c6e8c254/separable/Audit/Expected.lean#L11-L14)。 | 可分例的形式命题确实量化每个中心。推广到任意无限维实 Hilbert 空间时，正交分量原样保留，勾股式把唯一最近点传过去。若正交补非零，缺掉一点就连同沿补空间的一整条直线一起缺掉；补集有界不能随这一步推广。核了命题和直和，不是独立运行 Lean。 |
