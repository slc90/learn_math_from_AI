# 一束粒子的状态总体积绰绰有余，为什么还过不了窗？

[先在纸上转一扇窗](../../routes/symplectic.md) · [复算脚本](../evidence/symplectic-check.py) · math.SG；MSC 53D05、52A40。主线只需两对位置、动量。会乘面积就能开始；导数、积分用来核变形，点积和凸性用来查近作。五边形可另从最短路进入。

## 量体积，到哪一步不够了？

**史料。** Gibbs《统计力学基本原理》[1902 年版影印](https://en.wikisource.org/wiki/Page%3AElementary_Principles_in_Statistical_Mechanics_%281902%29.djvu/34)、[第一章式 (31)–(33)](https://en.wikisource.org/wiki/Elementary_Principles_in_Statistical_Mechanics/Chapter_I)跟踪同一批系统在两个时刻占据的区域，把保相体积写成雅可比行列式为 1。没有说这是力学变换的充分条件。

**重构。** 取位置窗 $K$，横纵半边长 $(1,2)$；动量窗 $T$，甲为 $(1,3)$、乙为 $(3,1)$。两窗各管两个数，任意组合，容器是 $K\times T$ 的内部。只转动量窗 90° 即把甲变乙，体积都为 $2\cdot4\cdot2\cdot6=96$。整束状态取开球

$$B(c)=\{(q,p):\pi(|q|^2+|p|^2)<c\}.$$

$c$ 是过球心的平面圆盘面积，不是半径。按第一对坐标的圆盘面积 $s$ 切片，四维体积 $\int_0^c(c-s)\,ds=c^2/2$。若 $c=14$，两窗都不够，一次乘法便能否定。若 $c=6$，两边都只用到体积 18；旧检验给不出区别。

**把局部规则算出来。** 两个近邻偏移 $u,v$ 张出小平行四边形。把它在每个 $(q_i,p_i)$ 平面的有向面积加起来：

$$\omega(u,v)=\sum_i(u_{q_i}v_{p_i}-v_{q_i}u_{p_i})=u^{\mathsf T}Jv,\qquad J(q,p)=(p,-q).$$

哈密顿方程 $\dot z=J\nabla H$ 线性化后是 $\dot u=JSu$，$S$ 为二阶偏导矩阵。混合偏导对称，故 $(JS)^{\mathsf T}J+J(JS)=0$，上面的和不变。要求光滑嵌入的导数处处保住它，便是**辛嵌入**。两对时把这个 2-形式外乘自身再除以 2，正好得到按对排列的体积元。反之不行：只转动量，原来沿 $q_1,p_1$ 的单位小片变到 $q_1,p_2$ 平面，总和从 1 变成 0；同时对 $q,p$ 作同一个正交变换则保住总和。要求的是整个小片的和，不是禁止两对互相借面积。

## 从一只球量起，真的能排除所有混合法吗？

Gromov，[*Pseudo holomorphic curves in symplectic manifolds* (1985) §0.3.A 推论与随后两条备注，pp.310–311](https://www.ihes.fr/~gromov/wp-content/uploads/2018/08/945.pdf#page=4)：球辛嵌入一对共轭坐标受限的圆柱 $Z(d)$，必有 $c\le d$，$d$ 是柱底面积。原文还用 $(q,p)\mapsto(\delta q,p/\delta)$ 把**全部位置**压得任意窄，并算出两个圆盘乘积的辛半径。不是任意两个坐标都受限。

<details><summary>为什么不是简单投影？线性情形自己证，非线性情形标出借用的桥</summary>

线性辛矩阵 $M$ 满足 $M^{\mathsf T}JM=J$，取逆也得 $MJM^{\mathsf T}=J$。取输出一对的两行 $a,b$，有 $a^{\mathsf T}Jb=1$（行向量在此写成列）。从 $b$ 减去平行于 $a$ 的分量不改这个数，所以 $1\le |a||b_\perp|$。球投影成椭圆的面积正是 $c|a||b_\perp|$：在这两行张成的平面用正交基，二维行列式给出倍率。

变成非线性，投影可以重叠，逐点求和不能控制覆盖区域。Gromov 改找一张穿过球心的曲面：用柱底补成球面、其余方向放进大环面，把球中的复结构移到像上，借 §0.2.A、A′ 的拟全纯曲线存在性把可用面积限在 $d$ 以内；拉回球内，过心复曲线的面积至少是 $c$。可先取稍小的闭子球避免像无界。这里借用存在性和面积单调性，不把这段提纲算作证明。

</details>

**同例复演。** 任一同方向的开矩形 $(-a,a)\times(-b,b)$ 可和面积 $4ab$ 的开圆盘互换。圆半径 $R$，记 $h(x)=\sqrt{R^2-x^2}$。把竖弦变得一样高，再按弦长分配横宽：

$$u=\frac1b\int_0^x h(t)\,dt,\qquad v=\frac{by}{h(x)}.$$

$u$ 从 $-a$ 增至 $a$，$v$ 填满 $(-b,b)$，两个对角导数相乘为 1。两对各变一次便是辛变换。甲化成面积 **4、24** 的两盘乘积，乙是 **12、8**。小于等于较小盘面积的球直接放，超过它就违反不挤压。故 $B(6)$ 只过乙。旧法淘汰不了的两例，现在连阈值都算出来了。

把装得进 $U$ 的球面积取上确界，叫 Gromov 宽 $c_G$；把装得下 $U$ 的圆柱底面积取下确界，叫 $c_Z$。任一**归一化辛容量** $c$ 都对辛嵌入单调、长度放大 $s$ 时乘 $s^2$，且给球和柱报出同一个底面积。因此

$$c_G(U)\le c(U)\le c_Z(U),\qquad c_G(U)\le\sqrt{2\operatorname{vol}_4 U}.$$

矩形窗中两端相等。换成一般有界凸窗呢？强问法是两端总相等，弱问法是右端也受体积界约束。后者对应 Viterbo [2000 年论文](https://doi.org/10.1090/S0894-0347-00-00328-3)的体积猜想，表述据[反例论文 v3 pp.2–3](https://arxiv.org/pdf/2405.16513v3#page=2)，未逐字核 2000 年原刊。下文凸体画闭窗，嵌入取内部；绕内点稍微缩放，再用单调性与平方律夹逼，容量数值不受影响。

## 两轴都量到 8，为什么连 7.9 都进不去？

**一次会影响做题的修订。** Alejandro Vicente，[*The strong Viterbo conjecture and various flavours of duality in Lagrangian products*，提交史](https://arxiv.org/abs/2505.07572v3)。把矩形换成有预算的窗：$K$ 要求 $\sum_i\Phi_i(|q_i|)\le1$，$T$ 要求 $\sum_i\Phi_i^*(|p_i|)\le1$，其中 $\Phi_i^*(y)=\sup_{x\ge0}(xy-\Phi_i(x))$。这是逐坐标换**函数**，不是给整个窗取极体。

- [2025-05-12 v1](https://arxiv.org/pdf/2505.07572v1#page=3)、[07-16 v2](https://arxiv.org/pdf/2505.07572v2#page=3) 定理 1.3：写 $F_i(t)=\Phi_i^{-1}(t)(\Phi_i^*)^{-1}(t)$，$m=\min_i F_i(1)$，声称所有归一化容量等于 $4m$。这正是最窄**坐标**窗面积。
- [2026-12-05 v3 pp.3–5](https://arxiv.org/pdf/2505.07572v3#page=4) 改接纳凸、超线性的 Young 函数，不再要求光滑，设 $F_i(0)=0$。定理 1.6 只得 $4\mu\le c\le4m$，其中 $\mu=\min_{t_i\ge0,\ \sum t_i=1}\sum F_i(t_i)$；若 $F_i(t)\ge tF_i(1)$ 对每个坐标和 $0\le t\le1$ 成立，则两界相接。这是充分条件，不是必要条件（例 3.4）。[p.7 作者说明](https://arxiv.org/pdf/2505.07572v3#page=7)承认旧陈述有误；条号按各版正文。

为什么要分预算？给每一对坐标各分到 $t_i$，它自己的长方形就有面积 $4F_i(t_i)$。而球内一点可把总量 $\pi\sum_i(q_i^2+p_i^2)$ 任意分摊给各对。只要总量小于 $4\mu$，反算 $4F_i(t_i)=\pi(q_i^2+p_i^2)$ 所需的预算，和必小于 1，否则按比例把预算缩到和为 1，就会违背 $\mu$ 的定义。还得让**同一张**保面积映射同时照顾所有内层小圆盘，不能每层各换一次；[v3 pp.10–11](https://arxiv.org/pdf/2505.07572v3#page=10) 为此留一点面积余量，最后让放大倍率趋于 1。

**独立反查。** 取两坐标同用 $\Phi(x)=x^2[1+(x-1)^2]$，$x\ge0$。它光滑，$\Phi''(x)=12(x-1/2)^2+1>0$，新旧假设都满足。$\Phi(1)=1,\Phi'(1)=2$，故 $\Phi^*(2)=1$，两轴都报 8。设 $x=\Phi^{-1}(1/2),y=(\Phi^*)^{-1}(1/2)$。把 $q,p$ **一起**转 45°，沿对角线 $(1,1)/\sqrt2$ 的半宽分别是 $\sqrt2x,\sqrt2y$：凸性使平均分配达到最大投影。于是

$$c_Z\le 8xy<8\cdot0.675\cdot1.46=7.884.$$

手验只需 $\Phi(0.675)>1/2$ 和 $\Phi^*(1.46)\ge0.8\cdot1.46-\Phi(0.8)>1/2$。所以 $B(7.9)$ 两轴看都够大，实际上进不去。此处 $\mu\le2F(1/2)<m$，不能沿用旧等式。脚本用有理数二分把**斜窗面积**夹到 $(7.82752402,7.82752403)$；这不是容量真值的双边估计。

## 如果所有方向都量呢？

对任意维数、关于原点对称的两凸体 $K,T$，把位置和动量分别放在两个互为共轭的子空间中。每个子空间内部 $\omega$ 都是零，故称拉格朗日乘积。定义

$$K^\circ=\{p:\forall q\in K,\ q\cdot p\le1\},\qquad r=\max\{s:sK^\circ\subset T\}.$$

**上界早就有。** Artstein-Avidan、Karasev、Ostrover，[2014 年论文预印本 p.14 备注 4.2](https://arxiv.org/pdf/1303.4197#page=14)：Hofer–Zehnder 容量和柱容量都是 $4r$（取极体可换写为 $rT^\circ\subset K$ 的最大倍率）。为何能找出窄窗？取 $rP$ 为内接体 $rK^\circ$ 和 $T$ 的接触点，取共用支撑法向 $Q$，归一化到 $Q\cdot P=1$。于是 $Q\in K$，$|P\cdot q|\le1$，$|Q\cdot p|\le r$。以 $Q$ 加上 $\ker P$ 的基作列得矩阵 $A$，变换 $(A^{-1}q,A^{\mathsf T}p)$ 保辛，第一对便是这扇面积 $4r$ 的窗。长方形时 $K^\circ$ 的顶点为 $\pm e_i/a_i$，直接得 $r=\min_i a_ib_i$，仍是甲 1、乙 2。

**下界缺的是球。** Vicente v3 p.7 提议推广，Tang、Zhang [2026-12-11 v1，p.2 引理 2.1 至例 2.5](https://arxiv.org/pdf/2612.18952v1#page=2)给出短推导：若 $c_G(K\times K^\circ)=4$，则 $K\times T$ 至少装得下 $K\times rK^\circ$ 中的球，故 $c_G\ge4r$。只放大动量 $r$ 倍虽非辛，但可拆成整体放大 $\sqrt r$ 倍与 $(q/\sqrt r,\sqrt r p)$，所以容量恰乘 $r$。加上旧上界才得**所有容量一致**，并不复活仅看坐标轴的 $4m$。

<details><summary>反向追到那句「若」 · 哪部分是 2026 年新输入？</summary>

OpenAI 署名的 [2026-09-22 稿](https://raw.githubusercontent.com/openai/math/d8a83e95f2784780115951f4e26343f0de305676/preprints/Symplectic-Balls-in-Symmetric-Polar-Products-September-22-2026/build/sections/introduction.tex) *Symplectic Balls in Symmetric Polar Products* 定理 1.1 声称 $n\ge2$ 时每个 $0<c<4$ 都能嵌入开极体乘积，未声称端点。不是先拿体积下界来推嵌入，推论 5.3 的方向正好相反。

从[式 (4.6)](https://raw.githubusercontent.com/openai/math/d8a83e95f2784780115951f4e26343f0de305676/preprints/Symplectic-Balls-in-Symmetric-Polar-Products-September-22-2026/build/sections/realization.tex)倒看：源球先放大 $\sqrt S$ 倍，嵌入动量放宽 $S$ 倍的容器，再把动量除以 $S$。只需 $Sc<\pi k$。对固定有限个条带 $|b_j\cdot q|\le1$，定理 2.1 用一组共同只在原点消失、消失阶至少为 $k$ 的全纯函数 $f$，还要求 $|f|^2$ 在 1 以下的闭次水平集紧，在辅助空间中取得容量小于 $\pi k$ 的球；命题 3.2、4.1 用平面切片积分控制动量，使 $S$ 可取为略大于 $\pi k/4$。难处是临近切片尖端也要一致有效。[§5 引理 5.1 至备注 5.2](https://raw.githubusercontent.com/openai/math/d8a83e95f2784780115951f4e26343f0de305676/preprints/Symplectic-Balls-in-Symmetric-Polar-Products-September-22-2026/build/sections/approximation.tex)再从极体内逼近，固定有限条带后才让 $k$ 增大；上界也用了前面竖弦换长方形的逆映射。这里只查归一化和量词次序，不代替复分析与辛变形证明。

版本锚在 `d8a83e95f2784780115951f4e26343f0de305676`：[稿件记录](https://raw.githubusercontent.com/openai/math/d8a83e95f2784780115951f4e26343f0de305676/preprints/Symplectic-Balls-in-Symmetric-Polar-Products-September-22-2026/README.md)、[087 范围](https://raw.githubusercontent.com/openai/math/d8a83e95f2784780115951f4e26343f0de305676/lean/docs/087.md)、[比较用声明](https://raw.githubusercontent.com/openai/math/d8a83e95f2784780115951f4e26343f0de305676/lean/ComparatorChallenges/SymmetricPolar.lean)、[证明入口](https://raw.githubusercontent.com/openai/math/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/Geometry/PolarProducts/Main.lean)。比较声明的 `sorry` 在目标文件里，证明入口另调上下界与嵌入；不能据占位符判证明缺失，也不能凭目录判已独立通过。正文读发布页与固定版 TeX 选节，未逐式比对或运行 Lean。

</details>

## 留出：两窗都是正五边形，再转动量窗 90°

拿掉中心对称，容量真的会分开。换一个能算的量：一段位移 $d$ 的代价取 $h_T(d)=\max_{p\in T}p\cdot d$。这是各向异性台球的路长。运动时取使点积最大的动量，碰壁时停在原位改变动量，故一圈作用量 $\oint p\cdot dq=\sum h_T(d)$。光滑严格凸情形见[Artstein-Avidan–Ostrover 定理 2.13](https://arxiv.org/pdf/1111.2353#page=12)，多边形要补[Rudolf 定理 1.3](https://arxiv.org/pdf/2203.01718#page=7)。借[Haim-Kislev–Ostrover v3 §2，定理 2.2](https://arxiv.org/pdf/2405.16513v3#page=10)：在**无法整条平移进位置窗内部**的闭折线中取最短，所得正是 Ekeland–Hofer–Zehnder 容量 $c_{EHZ}$，平面只用考虑两三个点。不是任意画个短圈都算。

先验原题：矩形里 $h_T(d)=b_1|d_1|+b_2|d_2|$。平移不进去，必有一轴跨度至少 $2a_i$，去回至少花 $4a_ib_i$；沿最省的一轴来回就达到，甲 4、乙 8。这里是严格对应。五边形中则连往返的单程价都可能不同。

![单位外接圆的正五边形与其顺时针旋转的动量窗，左为接触点，右为检验向量](../figures/symplectic-pentagon.svg)

记 $v_j=(\cos(72^\circ j),\sin(72^\circ j))$，$w_j$ 是它顺时针转 90°。沿对角线 $v_0\to v_2\to v_0$ 不可能平移入内部（两点已达直径）。逐段把位移点乘五个 $w_j$ 取最大，分别约 1.539 和 1.902，和为 $L=2\sin72^\circ(1+\cos36^\circ)$。**这还只是最短路的上界。**

<details><summary>独立重构下界 · 不分段求导，两个方向各给三个点</summary>

按论文 [v3 pp.11–12](https://arxiv.org/pdf/2405.16513v3#page=11) 的选边法，最短折线可移到闭窗内贴边，否则缩小后仍无法平移入内部。接触边的外法向不能全落在同一个开半圆里，否则能一起往里推。五条法向等角分布，因此能选出间隔为 1、2、2 的三条（只触两条必能推；触四、五条也含这种三条）。旋转后正是图中 $A\in[v_1,v_2], B\in[v_4,v_0], C\in[v_3,v_4]$；一个角可以兼两次接触。省掉其余点由三角不等式不会更费。

每段任选一个 $p\in T$，就有 $h_T(d)\ge p\cdot d$。顺走 $A,B,C,A$，依次取 $w_0,w_4,w_3$；反走 $A,C,B,A$，取 $w_0,w_*,w_3$，其中 $w_*=w_0+w_3-w_4$，长度 $(3-\sqrt5)/2<\cos36^\circ$，在内切圆里。两种下界整理后**都是**

$$A\cdot(w_3-w_0)+B\cdot(w_0-w_4)+C\cdot(w_4-w_3).$$

三个系数各自垂直于所在边，沿边滑动不改此和。代 $A=v_1, B=C=v_4$ 即得 $L$。两个方向都不省，故 $c_{EHZ}=L$。这组检验向量不是每段真的碰撞动量，尤其 $w_*$ 在内部。

</details>

每扇窗面积 $S=\tfrac52\sin72^\circ$，于是 $L^2/(2S^2)=(3+\sqrt5)/5>1$。所以 **$c_G\le\sqrt2 S<c_{EHZ}\le c_Z$**。错的是「所有凸体」的两层猜想，不是不挤压，也不是保体积。反例不回答**只加中心对称、不假设能拆成位置窗与动量窗**时会怎样。

## 证据与留白

从仓库根运行 `python -I -S -B -X utf8 research/evidence/symplectic-check.py`。圆盘映射以有限差分抽检；斜窗用有理数严格夹逼；五边形遍历五种旋转、两个方向、每边 11 点，共 13,310 组浮点抽检，连续下界靠上面的等式。不把计算当论文审定或真人反馈。

**版本。** Haim-Kislev、Ostrover，*A counterexample to Viterbo’s conjecture*，[提交史](https://arxiv.org/abs/2405.16513v3)：[2024-05-26 v1](https://arxiv.org/pdf/2405.16513v1#page=2)、[05-30 v2 p.2](https://arxiv.org/pdf/2405.16513v2#page=2) 已有五边形与全部偶维 $\ge4$ 的反例；2025-11-20 v3（稿首另署 11-24）改列定理 1.3、命题 1.4，扩写 §2 台球桥及 §3.1 一般轨道，不是这时才推翻猜想。[刊方](https://annals.math.princeton.edu/2026/203-2/p05)记 2025-10-08 接收，2026-03-01 在线，*Annals* 203(2), 603–622；核刊方题录和摘要，证明据 v3。

**截至 2026-12-18 交前二查。** 按题名、编号、origin-symmetric、erratum / withdrawn / counterexample 重搜，回看上述版本页、[项目修订史](https://raw.githubusercontent.com/openai/math/d8a83e95f2784780115951f4e26343f0de305676/history.md)及 [Tang–Zhang 提交页](https://arxiv.org/abs/2612.18952v1)。Vicente、Tang–Zhang 与 087 按预印本处理，除上述修订外未核到另刊更正或撤回。一般中心对称情形仍见 [Tang–Zhang p.4 猜想 3.1](https://arxiv.org/pdf/2612.18952v1#page=4)，未找到普遍解答。注意「弱」也有不同口径：[Chaidez–Tanny 2026-10-22 v1，p.1、§5.1](https://arxiv.org/pdf/2610.31906v1#page=21)对四维有四元数群对称的凸体证明的是最短作用量的体积界，不是只假设中心对称，也不是证明所有容量相等。下一步可从斜窗例继续，检验 45° 是否已经给出最小支撑窗，而不把一个上界当成最优值。
