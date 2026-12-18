# 每次都能调得更接近，就有一组最好的设置吗？

两只旋钮从 0 开始，读数分别是 $x,y$。第一只贡献读数的一半，第二只贡献四分之一。要求总贡献**恰好是 1**。

有两张价单，一张收 $x^2+y^2$，另一张只收两只旋钮中**偏离零最多的那一只**的偏移量。可以往负数调。哪两组设置分别最便宜？

只要会分数、平方就能试。先别急着往下翻，看看两张价单会不会选出同一组数。

<details><summary>提示一 · 如果最远只能转到 1 呢？</summary>

两只都转到 1，总贡献也才 $3/4$。如果可以转到 $r$，总贡献最多是多少？

</details>

<details><summary>提示二 · 第一张价单里，有一笔费用其实固定了</summary>

条件改写为 $2x+y=4$。把 $(2x+y)^2$ 和 $(x-2y)^2$ 加起来，交叉项会怎样？

</details>

<details><summary>核对 · 别只报最低价，给出能做到的设置</summary>

平方价：$5(x^2+y^2)=16+(x-2y)^2$，所以最低 $16/5$，只有 $(8/5,4/5)$ 办得到。最大偏移价：$3r/4\ge1$，而两只都调到 $4/3$ 正好达到下界。这两张价单对「近」的理解不同。

</details>

<details><summary>再添一只 · 贡献读数的八分之一，仍按最大偏移收钱</summary>

这次三只都调到 $8/7$。若再添 $1/16,1/32,\dots$ 的旋钮，每个有限面板都有最佳设置。假如面板没有尽头，但有一条规矩：**越往后的读数必须趋向 0**，答案还是所有旋钮一起拧吗？这一回先停在这里。

</details>

---

以下始终在找最近点。先让一整列数成为一个点，逐项检查**有没有、是否唯一、会不会跳**。最后才反过来，问最近点的表现能告诉我们集合长什么样。

## 1 · 无限面板就是函数空间

<details><summary>每个有限面板都有赢家，为什么整张表会没有？</summary>

先会数列极限和等比级数。把读数写成函数 $x:n\mapsto x_n$，把所有趋于 0 的实数列组成的空间叫 $c_0$。这里一个点是整张设置表，两个点的距离是 $\|x-y\|_\infty=\sup_n|x_n-y_n|$。想看成曲线也可以：在 $\{0,1,1/2,1/3,\ldots\}$ 上规定 $f(0)=0,f(1/n)=x_n$。趋零恰好表示在唯一的聚点处连续。

总贡献记为 $L(x)=\sum_{n\ge1}2^{-n}x_n$。合格的表组成 $M=\{x:L(x)=1\}$。由 $|L(x)-L(y)|\le\|x-y\|_\infty$，若表在此距离下收敛，合格性不会丢，这叫**闭**。两张合格表按任何相同比例混合也合格，这叫**凸**。

从全零表出发，最多偏移 $r$，总贡献至多 $r$。若 $r=1$ 且做到了，$\sum 2^{-n}(1-x_n)=0$ 迫使所有读数都是 1，违反趋零规定。可是把前 $N$ 只设为 $r_N=1/(1-2^{-N})$，其余设为 0，每次都刚好合格，$r_N\downarrow1$。**下确界是 1，没有最小值。** 压到 $1.001$ 以内只需 10 只；到 1 一只也省不了，全拧上又违规。

丢掉的不是空间的完备性。若一串表越来越互相接近，每个位置都有数值极限，原先对全部位置统一的误差界可传给极限表；极限表又能任意贴近某一张趋零表，尾巴也趋零。也就是说 $c_0$ 里每个柯西列都有归宿，是 Banach 空间。坏在这批候选表彼此根本不靠拢：对 $N<K$，第 $N+1$ 只就差 $r_K>1$。**价格收敛，表并不收敛。**

</details>

<details><summary>换成平方价，同一个约束会怎样？</summary>

现在只收平方和有限的表，叫 $\ell^2$。内积 $\langle x,y\rangle=\sum x_ny_n$，长度 $\|x\|_2=\sqrt{\langle x,x\rangle}$。平方价是长度的平方，开根不改变赢家。注意**连允许的表也缩小了**：$1/\sqrt n$ 趋零但平方和发散。$\ell^2$ 是完备的内积空间，即 Hilbert 空间：柯西列逐坐标取极限，对任意有限段保留平方误差界，再让段长趋于无穷，就得到全表的同一误差界。

记 $g=(1/2,1/4,1/8,\ldots)$，$\|g\|_2^2=1/3$，则 $L(x)=\langle x,g\rangle$。合格表都可写成 $3g+v$，$v$ 与 $g$ 正交（内积为 0）。勾股公式给

$$
\|3g+v\|_2^2=3+\|v\|_2^2.
$$

这回有唯一赢家 $3g$。若**只准有限多只非零**，允许的空间叫 $c_{00}$。同样按平方价，前 $N$ 只的最佳设置是把截短的 $g$ 除以它自身的平方和，花 $3/(1-4^{-N})$，趋向 3。赢家 $3g$ 不在 $c_{00}$，即使合格集在这个小空间里仍然闭，也拿不到最低价。这次缺的是完备性。

</details>

## 2 · 当「调到最近」本身成为研究对象

<details><summary>换一张任意起始表，怎样只动必要的部分？</summary>

在 $\ell^2$ 里，$P_M(x)=x+3(1-L(x))g$。它先补足贡献，别的合格表与它的差都垂直于这次调整，勾股公式保证其余选择更远。给每个输入配一张最近的表，叫**度量投影**；目标是过原点的闭线性子空间时，它是线性算子。这里 $P_M(0)\ne0$，所以只是仿射的。

再试一个能用剪刀做的线性投影 $T_N$：保留前 $N$ 项，其余清零。对每张固定的表，$\|T_Nx-x\|_2\to0$，因为平方和尾巴变小。这叫算子的**强收敛**。但如果问「哪种面板能把所有长度不超过 1 的输入都近似到误差 $1/2$？」答案是没有：第 $N+1$ 项单独为 1 的表 $e_{N+1}$ 就把整份信号丢光。故算子范数

$$
\|I-T_N\|=\sup_{\|x\|_2\le1}\|x-T_Nx\|_2=1.
$$

可如果只关心这块面板的总贡献，便有 $\|L-LT_N\|=2^{-N}/\sqrt3$：由 Cauchy–Schwarz，最大误差就是 $g$ 的尾长，取与尾巴同方向的单位输入能达到。**要近似的是整张表，还是一个读数？** 工具相同，能做的保证不同。

</details>

<details><summary>如果给的不是平面，没有垂足公式呢？</summary>

先会下确界、柯西列。令 $A$ 是实 Hilbert 空间里任意非空闭凸集，$d=\inf_{a\in A}\|x-a\|$。用两个近似赢家 $a,b$ 试一次平均：

$$
\frac{\|a-b\|^2}{4}=\frac{\|x-a\|^2+\|x-b\|^2}{2}
-\left\|x-\frac{a+b}{2}\right\|^2.
$$

中点在 $A$，最后一项至少是 $d^2$。若两份距离平方都不超过 $d^2+\varepsilon$，两点就至多相距 $2\sqrt\varepsilon$。这才把价格接近最优变成了**设置彼此接近**。取越来越好的候选，完备性给极限，闭性让它合格；取 $\varepsilon=0$ 又知唯一。若只要解一个平面问题，前面的勾股法直接给坐标，比这份存在性证明好用。

记最近点为 $p$。让 $p$ 朝任意 $a\in A$ 挪一小步 $t(a-p)$，展开距离平方，除以 $t>0$ 再令 $t\downarrow0$，得到 $\langle x-p,a-p\rangle\le0$。反过来展开也能证明这条不等式足以保证 $p$ 最近。于是：

- 从 $p$ 沿 $x-p$ 走多远，最近点都不变；
- 再对 $y$ 的最近点 $q$ 写一次，互取 $a=q,p$ 后相加得 $\|p-q\|^2\le\langle x-y,p-q\rangle$，故投影不放大距离。

在最大偏移价下，连唯一性也可能丢：若只要求第一只为 1，其余在 $[-1,1]$ 内任选并趋零，都是最近的。别把内积带来的中点等式送给所有 Banach 空间。

</details>

## 3 · 倒着问：每处最近点都唯一，集合就必须凸吗？

<details><summary>先看有限维里一件太顺手、容易没注意的事</summary>

称每个 $x$ 都有唯一最近点的集合为**切比雪夫集**。它一定闭，否则取一个被漏掉的极限点，距离是 0 却没有最近点。距离函数 $d_A$ 总满足 $|d_A(x)-d_A(y)|\le\|x-y\|$，只用三角不等式。最近点函数 $P_A$ 也连续吗？

欧氏空间里，若 $x_j\to x$，则 $P_A(x_j)$ 有界。每个收敛子列的极限都在 $A$，且到 $x$ 的距离为 $d_A(x)$，只能是 $P_A(x)$。倘若仍有一批点始终不靠近它，在这批中**再抽一个收敛子列**就会矛盾。最后这件事靠的是有限维有界列必有收敛子列。

$\ell^2$ 中的 $e_j$ 长度全是 1，却两两相距 $\sqrt2$。对任意固定 $h\in\ell^2$，$\langle e_j,h\rangle=h_j\to0$；每种固定的内积测量都看它趋零，叫**弱收敛到零**。这不保证长度趋零。能不能把有限维证明改成只抽弱收敛子列？

若 $A$ 还是**弱闭**，可以。Hilbert 空间的有界列能抽出弱收敛子列（在这些向量张成的可分闭子空间用正交坐标对角抽取）。弱极限若在 $A$，由 $\|z\|=\sup_{\|h\|\le1}\langle z,h\rangle$ 可知极限距离不大于下极限，故正是最近点。残差向量弱收敛，长度也收敛到极限向量的长度，展开差的平方便得范数收敛。没有弱闭性，极限可能直接落到洞里。

</details>

<details><summary>还差一座桥：为什么投影连续就能逼出凸性？</summary>

以下是实 Hilbert 情形的推导，先会一元方向导数。把「谁最近」改写为「哪一个仿射函数最大」：

$$
H(x)=\sup_{a\in A}(\langle x,a\rangle-\|a\|^2/2)
=(\|x\|^2-d_A(x)^2)/2.
$$

$H$ 连续、凸，赢家正是 $P_A(x)$。用旧赢家试新位置，再用新赢家试旧位置，夹住增量：

$$
\langle h,P_A(x)\rangle\le H(x+h)-H(x)\le\langle h,P_A(x+h)\rangle.
$$

若投影连续，就得到 $\nabla H(x)=P_A(x)$。现在取 $a,b\in A$，想让中点 $m$ 也成为赢家。给 $H(x)-\langle x,m\rangle$ 加一点费用 $\varepsilon\|x\|^2/2$。未加费的部分至少是 $-C=-(\|a\|^2+\|b\|^2)/4$，因为可以把 $a,b$ 的分数平均。加费后函数的两端平均至少比中点多 $\varepsilon\|x-y\|^2/8$，沿用第 2 段柯西列法就有最小点 $x_\varepsilon$。

此处各方向导数为零，故 $m=P_A(x_\varepsilon)+\varepsilon x_\varepsilon$。与 $x=0$ 时的费用比较得 $\varepsilon\|x_\varepsilon\|^2/2\le H(0)+C$，所以 $\varepsilon x_\varepsilon\to0$。$m$ 是一串赢家的极限，必在闭集 $A$。反复二分，整条线段都在里面。**于是有限维欧氏空间必凸；无限维若想找反例，就得让最近点真的跳。**

</details>

## 4 · 一只球，三次试验

<details><summary>从唯一接触点指向球心，再往前走一点点</summary>

设原点的唯一最近点为单位向量 $e_0$。从 $e_0$ 走回原点，最近点仍是它，否则更好的候选也会打败原点的赢家。越过原点，移动到 $-s e_0$，$0<s<1$，会怎样？

| 候选集 | 原点到集合的距离 | 移动后的距离 | 移动后有最近点吗？ |
|---|---:|---:|---|
| 第一坐标为 1 的超平面 | 1 | $1+s$ | 有，仍为 $e_0$ |
| [一串分离的点](../research/cases/spaces.md) | 1 | $\sqrt{1-s+s^2}$ | 没有，只能逼近 |
| [新反例的非可分支](../research/evidence/spaces-ray.md) | 1 | $1-s^2/400$ | 有且唯一，位置却跳了 |

最后一行为什么这么奇怪？把候选集想成挖走一个开凸洞后剩下的部分。每个出口方向有一笔费用。新构造给每份负坐标分布留出一条专属的、可以免费增加正分量的轴。沿这条射线，最优分数恰好归结为 $\max_t(st-100t^2)=s^2/400$，最优的 $t=s/200$ 一变，免费轴就换成了另一根垂直的轴。输入只挪了 $s$，输出与原先赢家的距离却趋向 $\sqrt2$。

这不是把无穷多根旋钮近似成一万根能复现的事。有限维不允许这样的集合。[额外证据页](../research/evidence/spaces-ray.md)从费用函数的凸性一路核到这条射线，并解释为什么再限定整个集合有界也救不回来。

</details>

<details><summary>不可数多根轴容易安排。只有普通数列那么多根呢？</summary>

这需要**另一种构造**，不是把上一组轴删到只剩可数多根。先补正交直和、Bessel 不等式、平方可积函数。新稿 §4 把一份实数和可数个 $L^2(0,1)$ 块拼起来，各块长度平方相加有限。它有可数正交基，因而等距于实 $\ell^2(\mathbb N)$。第 $j$ 块用区间指示函数 $a_j(q)=\mathbf1_{(0,q)}$ 指定方向，不同块互相垂直。第零块用实数 1。

从一个单位球内点 $u$ 出发，逐块检查 $2\langle u,a_j(q)\rangle\ge\|u\|^2-1$。参数 $q$ 由前一轮决定。若没过，$a_j(q)\ne0$，把它除以自己的范数得到单位向量 $v_j$。因 $\|a_j(q)\|\le1$，有 $|\langle u,v_j\rangle|>(1-\|u\|^2)/2$。失败各次的 $v_j$ 两两正交，故这些投影的长度平方和至多为 $\|u\|^2$。例如 $\|u\|=1/2$ 时，不可能失败两次：两份平方加起来已超过 $2(3/8)^2>1/4$。一般也只能失败有限次，越靠近球面可容许的失败次数越多。

但找到一根可用轴还不够。必须把测试结果编入一个连续凸的费用，使球内能免费走到表面，而两个不同球面点绝不会同时最优。新稿 [pp. 5–7，式 (4.3)–(4.7)](https://arxiv.org/pdf/2612.13653v1#page=5) 用有指定零方向的二次型和按 $10^{-4j}$ 加权的和来做；后一块可能吃掉前一块的中点差，最终保住的系数是 $4-2400\cdot10^{-4}=3.76>0$。这里核了停步理由和系数，未独立重证全部加权估计。

</details>

## 核查记录

**2026-12-18。** 聚焦实 Hilbert 空间、最近点与投影算子。新稿自列 MSC 41A50、46C05；第 2 段另走了算子收敛的入口，不代表整个 MSC 47。

- **原问题与仍有效的条件。** [1958 两份俄文原刊的卡片](../research/cases/spaces.md)区分有限维有界与无限维紧集。Victor Klee，[Convexity of Chebyshev sets，1961 年 6 月](https://link.springer.com/article/10.1007/BF01353420)，仅核期刊著录及参考文献；不据此重构优先权。L. P. Vlasov，[1970，俄文 p. 602 定理 8](https://www.mathnet.ru/php/getFT.phtml?jrnid=mzm&option_lang=eng&paperid=9543&what=fullt#page=10)：在光滑自反空间中，切比雪夫集若投影连续就必凸。第 3 段只证 Hilbert 特例。
- **曾经差一步。** G. G. Johnson 的例子在不完备的 $c_{00}$；新稿 p. 1 同时引 [M. Jiang 1993 年修正](https://doi.org/10.1006/jath.1993.1058)，本次未核修正全文。Johnson [2016 年 3 月，J. Approx. Theory 203, 28–54](https://www.sciencedirect.com/science/article/pii/S002190451500163X) 的期刊摘要确认：把**该例**放到 $\ell^2$ 再取闭包不再是切比雪夫集。不是说完备化一定失败。
- **本次检到的直接变化。** Ilia Bardamov、Yury Skvortsov，[Nonconvex Chebyshev sets in real Hilbert spaces，2026-12-08 v1](https://arxiv.org/abs/2612.13653v1)，[定理 1.1](https://arxiv.org/pdf/2612.13653v1#page=1) 报告标准范数下非可分、可分两例，补集都是有界开凸集。可分例成立后，[p. 7 推论 5.1](https://arxiv.org/pdf/2612.13653v1#page=7) 在任意无限维实 Hilbert 空间取一个正交序列的闭线性张成，与其正交补作直和，投影只需改第一部分。推广保留非凸和唯一性，未说这个直和的补集仍有界。p. 2 有作者的 AI 使用声明。按题名、作者及 `nonconvex Chebyshev sets / correction / Hilbert` 核查 arXiv、期刊与项目，含 12 月 8 日之后的记录；只见 v1，未检到发表、撤回、勘误或替代版本，仍按预印本记录。
- **代码证据有一处要分开记。** [首提交](https://github.com/iuraskvortsov/chebyshev-hilbert-lean/commit/f3c52575a9cdd8646c8ea3e7900f43ebb54d4a3e)只有说明；[下一提交](https://github.com/iuraskvortsov/chebyshev-hilbert-lean/commit/a7a0463c98894ca0bcd0fe574656a623c6e8c254)才加工程。核对了[非可分命题](https://github.com/iuraskvortsov/chebyshev-hilbert-lean/blob/a7a0463c98894ca0bcd0fe574656a623c6e8c254/nonseparable/Specification.lean)、[可分目标](https://github.com/iuraskvortsov/chebyshev-hilbert-lean/blob/a7a0463c98894ca0bcd0fe574656a623c6e8c254/separable/Audit/Expected.lean)和[接到证明的语句](https://github.com/iuraskvortsov/chebyshev-hilbert-lean/blob/a7a0463c98894ca0bcd0fe574656a623c6e8c254/separable/Audit/Statement.lean)，确实量化所有中心，并用 `Metric.infDist`；这两个接口不要求补集有界。[12 月 8 日两项构建显示成功](https://github.com/iuraskvortsov/chebyshev-hilbert-lean/actions/runs/48075236089)。但 v1 p. 7 点名的 `SeparableBallSelectors.lean`、`SeparableWeighted.lean` 未见于该提交文件树和[构建清单](https://github.com/iuraskvortsov/chebyshev-hilbert-lean/blob/a7a0463c98894ca0bcd0fe574656a623c6e8c254/separable/lakefile.toml)；仓库说明用有理区间和递推，不能按文件名认作论文逐行对应。Lean 4.19.0、Nanoda 0.4.13 的核验按作者报告；未下载附件或运行工程。下一步先比对两套可分实现的测试与加权步骤。

<details><summary>同一个输入，论文与仓库连第一关都不一样？</summary>

先确认比较的是实际选用的参数：[同一提交的 SeparableDirections.lean](https://github.com/iuraskvortsov/chebyshev-hilbert-lean/blob/a7a0463c98894ca0bcd0fe574656a623c6e8c254/separable/SeparableDirections.lean) 用 `abbrev r := parameters root select` 绑定递推，另见 `r_half`、`level_pos`。单看抽象递推的形参不够。这里比的是 GitHub 和数学正文，没有核对论文 §5 点名的 arXiv 附件。

取可分模型 $u=-e_0/2$，这里只用第零块的实数方向。论文 [p. 4，式 (4.1)](https://arxiv.org/pdf/2612.13653v1#page=4) 第一关要求 $-1\ge-3/4$，没过，故式 (4.3) 给 $r_0>0$。仓库的[递推初值](https://github.com/iuraskvortsov/chebyshev-hilbert-lean/blob/a7a0463c98894ca0bcd0fe574656a623c6e8c254/separable/SeparableRecurrence.lean)是 `root`，其中 [margin](https://github.com/iuraskvortsov/chebyshev-hilbert-lean/blob/a7a0463c98894ca0bcd0fe574656a623c6e8c254/separable/SeparableSelectorsBase.lean) 在误差为 0 时为 $\max(-\langle u,e_0\rangle,0)=1/2$；[root_pos](https://github.com/iuraskvortsov/chebyshev-hilbert-lean/blob/a7a0463c98894ca0bcd0fe574656a623c6e8c254/separable/SeparableGaugeFamily.lean) 却要求 $1<\|u\|^2+\mathrm{margin}^2=1/2$ 才为正。**两种选择规则确有差别**，不是只改文件名。它们可以各自构造反例；差别本身不推翻存在性结论，也不能拿一个构建通过去担保另一份推导的每一步。

</details>

**隔天再试。** 听到「只要保留够多项，误差就小」时，试着给出两种解读，让一句成立、另一句失败。若卡住，只把 $e_{N+1}$ 放回面板。本文为数学试走，不是学习者反馈。

---

[另选一道题](../LEARNING.md#choose) · [这组题的先修与回访](../research/trials.md#limit) · [查研究进展](../research/map.md#limit)
