# 方向一个不缺，针迹能挤到多小？

[试走：三条线挤在一点，真的最省地方吗？](../../routes/kakeya.md) · [对照图](../evidence/kakeya-strips.svg) · [标准库复算](../evidence/kakeya-overlap.py)

**亲试。** $5\times5$ 点阵把中横上移一行，着墨点从 13 减到 12，两图的层数和、平方和却同为 15、21。改用竖宽 1 的三带，成对相交面积都是 $1/2,1,1$，三重交叠从 $1/2$ 变成 0，并面积由 10 变 $19/2$。`python -I -B -S -X utf8 research/evidence/kakeya-overlap.py` 用中心高度差等于 $-1,0,1$ 的位置分段；交集截长在段内线性，梯形面积是精确分数，另检 17 对上下对称平移。这里只改变横带，没搜遍所有摆法。把层数记作 $m$，两图都给 $|\{m>0\}|\ge144/17$。保留这对碰撞，是为了不把「二次量容易加」误读成「二次量决定并集」。三条带精确求积仍选容斥。

## 先把三个问题拆开

1. **容器若凸，能在里面转动吗？** M. Fujiwara、S. Kakeya，[On some Problems of Maxima and Minima…，Tohoku Math. J. 11 (1917)，§10，pp.109–110](https://www.jstage.jst.go.jp/article/tmj1911/11/0/11_0_92/_pdf#page=18)。末页署 1916 年 11 月，明确把高等于线段长的正三角形最小性当条件，另记取消凸性后较小的例子。不是在问任意维零测集。今天自己能验的底线：凸集含一条水平和一条竖直单位线段，把水平段作底，与竖段两端连三角形；若两端分居两侧就加面积，同侧就取较高的，至少 $1/2$。不要求两线段相交。
2. **连续掉头与分别摆下。** A. S. Besicovitch，[On Kakeya's problem and a similar one，Math. Z. 27，312–320](https://link.springer.com/article/10.1007/BF01171101)，收稿 1926-11-01，卷期 1928-12，出版页可查，未通读付费正文。R. O. Davies，[Some remarks on the Kakeya problem，1971，pp.417–421，开头](https://doi.org/10.1017/S0305004100046867) 分明区分零测集可含每个方向的直线，和任意小面积内能连续转回原处、两端对调。不能由前者推出在零面积内完成连续运动。路线的切三角形是据下文 2026 构造 §1.2 图 2 自选位移，不是原史料复刻。
3. **若面积会归零，速度呢？** Davies 的平面维数结果与 Córdoba 的平面极大估计，归属据 [Wang–Zahl，Sticky Kakeya sets and the sticky Kakeya conjecture，v2 p.1，(1.1) 后](https://arxiv.org/pdf/2210.09581v2#page=1)。这里没逐页核 1977 论文，不把路线二次矩推导当成刊本原证。它只用交角、计数与 Cauchy–Schwarz；三维共点例说明这本账本身就丢了一次幂，不是改进常数就够。

## 三维：撤掉的是哪个条件？

- **先把相近方向对应的位置数也管住。** Hong Wang、Joshua Zahl，[Sticky…，v2，2025-10-07，定义 1.1，定理 1.1](https://arxiv.org/pdf/2210.09581v2#page=2)，JAMS 39 (2026)，515–585。要求能选一个全方向直线族，每条与紧集相交含单位线段，**直线族**在「原点到两条线的垂足间距离，加方向夹角」的度量下 packing 维数仅为 2（按方向投影已至少为 2）。可把 packing 维数理解为允许可数分片，取各片上盒维数上确界，再对分法取下确界。结论是**针集** Hausdorff 维数 3。简单说成「每个方向只挑一根」会漏掉位置随方向乱跳的代价。
- **中间用的不是只有一句维数结论。** 同作者 [The Assouad dimension of Kakeya sets in three dimensions，v2，2025-04-22，定理 5.2、§6](https://arxiv.org/pdf/2401.12337v2#page=31)，Invent. Math. 241 (2025)，153–206。对每个尺度都满足文中凸集计数条件且涂色够密的管族给体积下界。一般集合的 Assouad 维数 3 只说明某些局部和尺度间很满，不直接给 Hausdorff 维数。证明里的反证思路：若各层都严重挤压且接近最坏，放大看每束也得近乎最坏；这迫使局部排成近似薄片。用随高度改方向的投影 $(x,y,z)\mapsto(x+f(z)y,z)$ 压薄片，预测投影很小；斜率变化又让投影曲线有可区分的弯曲，给出相反下界。见该稿引理 6.7、命题 6.8、§7；两端深估计均非这里证明。
- **一般集合。** 同作者 [Volume estimates for unions of convex sets…，v1 提交 2025-02-24，PDF 署 02-26，定理 1.1、1.2，图 1](https://arxiv.org/pdf/2502.17655v1#page=3)，[作者目录](https://jzahl.github.io/research) 仍列 submitted。定理 1.1 给三维 Hausdorff、Minkowski 维数 3。定理 1.2 对单位球内长 1、半径 $\delta$ 的管，要求每个 $a\times b\times2$ 长方体至多整含 $100ab\delta^{-2}$ 根；方向 $\delta$ 分离是一种保证。不再要求每层粗管都另行满足好条件。每根任涂 $Y(T)\subseteq T$、体积分数至少 $\lambda$，任给 $\varepsilon>0$ 存在 $K>1$，充分小尺度有

$$
\left|\bigcup Y(T)\right|\ge \delta^\varepsilon\lambda^K\sum_T|T|.
$$

  $K$ 依赖 $\varepsilon$。若 $\lambda=\delta^{1/2}$，换成 3 会把 $\delta^{K/2}$ 换成 $\delta^{3/2}$，不能靠重新命名常数做到。不能把这篇报成三维极大函数定理。
- **简证仍有输入。** Larry Guth、Hong Wang、Joshua Zahl，[A streamlined proof…，v1 2026-01-20 → v2 10-11](https://arxiv.org/abs/2601.14411)，[Mathematika，2026-11-06 首发，卷 73 (2027)，e70138](https://doi.org/10.1112/mtk.70138)。按 [v2 pp.1–2，定理 1.1、备注 1.2](https://arxiv.org/pdf/2601.14411v2#page=1)：给定 $\beta>0$，存在 $\eta>0$；充分小 $\delta$，若任一凸容器所含管的体积和除以容器体积至多 $\delta^{-\eta}$，且**总体**涂色比例至少 $\delta^\eta$，则涂色并体积至少 $\delta^\beta\sum_T|T|$。不是逐根限额，也不是对任意小密度给固定三次幂。引理 4.1 选高密度父容器，命题 5.1 连接父子涂色和重复层数，§7 定理 7.3(A) 用上篇定理 5.2，§§8–9 改善容许的幂损失。简化的是归约，去掉了如多项式分割等步骤。

**更新核对。** v2 §1.1 记有修正与两组 Lean 工作。[Numina 固定提交的说明](https://github.com/project-numina/kakeya-3d/blob/a26427e3c2fcaf9f98694fbd0d4dd49e41dcf5e3/README.md#the-unconditional-result)：默认 `KakeyaDimensionThree` 仍取 sticky 假设；`Unconditional.KakeyaDimensionThree` 另接[锁定清单](https://github.com/project-numina/kakeya-3d/blob/a26427e3c2fcaf9f98694fbd0d4dd49e41dcf5e3/verification/unconditional/bridge-lock.json)中的[上游工程](https://github.com/M32026/3d-sticky-kakeya/tree/42f739b484fd055e0aa29601c35677ad996f2ef2)，两种覆盖定义还要桥接。核对的是仓库声明，未重建。另有 [2608.18870v4，09-01](https://arxiv.org/abs/2608.18870v4) 讨论细化时同步保留父子涂色，只报条件应用；早于简证 v2，不能凭其早期标题推断 v2 有未修复漏洞或已靠它无条件补齐。

<a id="cover"></a>
## 复走：涂色怎样付清大小不同的球？

自己用简证的定理 1.1 推结论，不依赖下方全维候选。用半径 $r_i\le 2^{-k_0}$ 的开球盖三维紧针集。按 $\delta/2<r_i\le\delta=2^{-k}$ 分层，每层 $N_k$ 个。可先取有限子覆盖。每根单位线段至少有一层盖住长度 $>c/k^2$（取 $c\sum_{k\ge1}k^{-2}<1$）。第 $k$ 层负责有这种线段的方向；不需可测选针，各层方向集只用外测度。总有某层方向外测度至少 $c'/k^2$，否则盖不满方向空间。

从这一层取极大 $\delta$ 分离方向组，间距以无向夹角算。半径 $\delta$ 的角帽能覆盖该方向集，每帽面积至多 $C\delta^2$，故至少有 $c''\delta^{-2}/k^2$ 根。按简证备注 1.2，凸密度为常数量级。把这一层球的半径加 $\delta$，用它们的并给每根管涂色：被盖轴段的每一点都有一整片半径 $\delta$ 的垂直截面被涂到，故涂色比例至少 $c'''/k^2$，超过 $\delta^\eta$（$k_0$ 取够大）。于是

$$
C N_k\delta^3\ge |\bigcup Y(T)|\ge c_1\delta^\beta/k^2,
\qquad \sum_i r_i^s\ge c_s\delta^{s-3+\beta}/k^2.
$$

对任意 $0<s<3$ 先取 $0<\beta<3-s$，再推大 $k_0$，右边趋于无穷。不是从统一网格的结论硬跳到 Hausdorff。平面也可照走：该层涂色总量至少 $c/k^4$，平方积分不超过整管的 $Ck$，故并面积至少 $c'/k^9$，足够压过任意固定正幂损失。

<a id="front"></a>
## 2026 · 维数相同，再比对数有几次方

截至 **2026-12-19**，交叉查 arXiv 版本、作者目录、期刊卷期、公开项目与修订说明。令 $D=\log(2/\delta)$，只比小尺度，以下两边证据等级不同。

**上界是造一个摆法。** R. J. Fernández-Delgado、M. de la Salle，[A construction of Kakeya Sets in Arbitrary Dimension，07-16 → v3 09-17，定理 1.3、1.4](https://arxiv.org/pdf/2607.14824v3#page=2)。在 $n\ge2$ 构造同一个紧集，邻域体积至多 $C_n D^{1-n}$（小尺度），去掉他们比较的 Craig 构造里的额外迭代对数。定理 1.4 另给每个尺度的有限管族，沿各自轴平移 $1+\alpha$ 后两两不交，原并集与总量比有同阶上界。用不退化的相似小块分割锥底，搬整支分枝保住先前的压缩，§4 定理 4.2 控并体积；从每个尺度另造一个到同一个集合用 [§5 命题 5.4，p.19 结尾](https://arxiv.org/pdf/2607.14824v3#page=19) 的套叠与尺度插补，不能任意把不同摆法取交。

I. Altaf，[On the measure of Neighborhoods of Kakeya and Truncated Nikodym Sets，v1 11-23，定理 1.1、§2 式 (3)](https://arxiv.org/pdf/2611.30622v1#page=2) 也给此上界。平面参数对 $(a,b)$ 代表线 $x=at+b$，每轮四等分后每列随机留一个小方块，保证所有斜率有截距。高维让 $n-1$ 组共享一个高度 $t$，截面为各投影的乘积，靠随机投影长度估计控制厚化后的体积。这不同于直接把平面针集两两做笛卡尔积。两项按预印本记，未复证递推和概率估计。

**下界要管住所有摆法。** 记 $A$ 为 $K_\delta:L^n(\mathbb R^n)\to L^n(S^{n-1})$ 的范数。用邻域指示函数得 $|E_\delta|\ge c_n A^{-n}$。上面的构造反过来逼出 $A\ge c'_nD^{(n-1)/n}$。

**为什么上面偏偏盯着三次幂？** 设 $N$ 根三维管的方向相隔至少 $\delta$，各有 $\lambda$ 比例涂在 $F$ 里。这里的管取单位线段的 $\delta$ 邻域，包括圆头。方向转过至多 $\delta/4$ 弧度，绕中点旋转使轴上各点移动不超过 $\delta/8$。新线段的 $2\delta$ 邻域仍能包住原管，体积至多增至常数倍，平均值至少 $c\lambda$。这些小角帽不交，每帽面积至少 $c'\delta^2$。因此 $c''N\delta^2\lambda^3\le \|K_{2\delta}1_F\|_3^3\le A(2\delta)^3 |F|$。若 $A(2\delta)\le C_\varepsilon\delta^{-\varepsilon/3}$，便给 $|F|\ge c_\varepsilon\delta^\varepsilon\lambda^3 N\delta^2$。这里只推从函数估计到分向管涂色的方向，不外推给任意凸密度条件。

以下是待区分的研究主张，不当刊本定论：

- OpenAI 署名，固定快照 `d8a83e9`：[09-23 三维稿，§1 定理 1.1](https://raw.githubusercontent.com/openai/math/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-Kakeya-maximal-conjecture-in-three-dimensions-September-23-2026/build/sections/introduction.tex) 用平头圆柱，报 $A\le C_\varepsilon\delta^{-\varepsilon}$；[10-25 局部平滑稿，Spherical extension and Kakeya 推论、From caps to tubes](https://raw.githubusercontent.com/openai/math/d8a83e95f2784780115951f4e26343f0de305676/preprints/Local-smoothing-for-the-Euclidean-wave-equation-October-25-2026/build/sections/kakeya.tex) 用单位段开邻域，报所有 $n\ge2$ 的 $A\le C_n D^{2(n-1)/n}$ 和满 Hausdorff 维数。[更新记录](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/history.md) 记第二稿 10-26 发布，未见这两篇撤回条目。其思路是取会聚波，抵消径向振荡得到球面延拓；小角帽在长管内同相，随机正负号把平方平均转成正的管重叠量，波估计的对数幂也随平方加倍。路线只复算同相尺度及随机符号恒等式。[079 范围说明](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/docs/079.md) 和 [Comparator 的 kakeya_maximal、kakeya](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/ComparatorChallenges/LocalSmoothing.lean) 列的是任意小**幂**损失及满维，不能据此说更强的对数幂已获同样核验。题面文件有占位，不是证明文件。
- M. Lewko [11-17 对本人工作的说明](https://mathoverflow.net/a/516949) 指向 `mrklwk/kakeya-sharp`，本轮锁定 `3586713`。[题面](https://github.com/mrklwk/kakeya-sharp/blob/35867137a614119f4f5a1c85683a72518a91b332/Challenge.lean)、[解答入口](https://github.com/mrklwk/kakeya-sharp/blob/35867137a614119f4f5a1c85683a72518a91b332/Solution.lean) 的 `sharpMaximalBound` 报 $A\le C_nD^{(n-1)/n}$；`sharpTubeBound` 对 $\delta$ 分离单位向量、任意中心、半径 $2\delta$ 管、非负权 $a_i$，以 $q=n/(n-1)$ 给 $\int(\sum a_i1_{T_i})^q\le C_nD\delta^{n-1}\sum a_i^q$。[非形式说明](https://github.com/mrklwk/kakeya-sharp/blob/35867137a614119f4f5a1c85683a72518a91b332/INFORMAL.md) 改用带权输入与局部变分量下界，试图在输出抵消传播多付的一次对数。令各权为 1，Hölder 给 $(\int m)^n\le |U|(\int m^q)^{n-1}$，代回即得 $|U|\ge c_n N\delta^{n-1}/D^{n-1}$。**这是从候选估计自推，不是对估计的独立验证。**
- [验证记录](https://github.com/mrklwk/kakeya-sharp/blob/35867137a614119f4f5a1c85683a72518a91b332/VALIDATION.json) 标 11-14：较早 Lean 4.34.1 版本报告通过，但只保留部分日志；4.35.0 最近记载的完整预检在构建解答时失败，修改后待重跑，独立内核复验未做。不能把旧构建当当前证书，也不能把移植故障当成数学反例。本轮未执行外部工程、未核完整证明或更新的独立验收。就算此幂最终核准，最佳常数和能否以直接几何法取得同阶控制仍需另查。

[回到选题](../../LEARNING.md#choose) · [同组试走](../trials.md#move) · [同组研究地图](../map.md#move)
