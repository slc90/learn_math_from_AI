# 修复复算：记方向，还是添格子？

[返回问题卡](../cases/operators.md) · [自己试一圈](../../routes/operators.md)。核查日 2026-12-18。下用 $D$ 指转向表，$S$ 指循环搬运 $e_j\mapsto e_{j+1}$；算子范数取最坏输入。自拟表和补证不是原作者的尝试记录。

## 一、把同一个误差拆开

对单位复数 $z_j$，只要相邻不反向，就能唯一选 $-\pi<\theta_j<\pi$ 使 $z_{j+1}/z_j=e^{i\theta_j}$。沿 $SD\to DS$ 的行列式除以起点为

$$\prod_{j=0}^{n-1}(1-t+t e^{i\theta_j}),\qquad w=\sum_j\theta_j/(2\pi).$$

每个因子沿短弦，其连续辐角改变量是 $\theta_j$；终点相乘为 1，故 $w$ 是整数。**不是把相邻角之差直接相加**，那永远是零。八格每格为 $\pi/4$：

|转角标数|含回边的短步|换序差|$w$|固定搬运、只统一转角的最小费用|
|---|---|---:|---:|---:|
|0、1 交替|四正四负|0.76537|0|$2\sin(\pi/16)$|
|0 到 7|八正|0.76537|1|$2\cos(\pi/16)$|
|0 到 4 再到 1|四正四负|0.76537|0|$\sqrt2$|

最后一栏：去掉相邻标点中最大的空弧，余弧的中点给出最小覆盖角半径，再换成弦长。第三行两端相反，改到正中间刚好。把第三行推广到所有偶数 $n\ge4$，同一修法费用不降；但 $w=0$ 且 $\delta\to0$，故两条一起改的费用趋零。**这并不给八格一个很小的数值上界**。若只剩两格半圈，$\delta=2$，弦过零，不能填 $w=0$。

一般酉对 $U,V$，$\|UV-VU\|<2$ 恰保 $UVU^*V^*$ 没有特征值 $-1$。分解这一个酉矩阵，便得同样的短弦乘积。$w$ 可由其特征值主辐角之和除以 $2\pi$ 算出。反向走闭路要反号，判零不变；直和把行列式相乘，圈数相加。

## 二、读原例，重走旧下界

- Dan Voiculescu，[1983，pp.429–431](https://acta.bibl.u-szeged.hu/14910/1/math_045_429-431.pdf#page=2)，1982-10-08 收稿。原 $U_n$ 是搬运，$V_n$ 是时钟。读 p.430 页图式 (1)–(3)：用假设的近邻酉对中时钟的谱投影，先夹在原钟的窄弧和半圆投影之间，再补齐起始一侧（$n\ge10$）。切掉回边，得到有限秩投影 $P$，含 $e_0$，对单边移位 $R$ 要有 $\|(I-P)RP\|\to0$。原文末引 Halmos；**在此特例可直接验矛盾**：$PR$ 限在 $P$ 的像内，输出全垂直 $e_0$，故不满射，有限维下有单位核向量 $v$。此时 $Rv$ 全漏出去，漏量是 1。没把这个特例当一般投影定理。
- Terry A. Loring，[K-Theory and Asymptotically Commuting Matrices](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/F7F4725CA400D05E626A46284FD239B2/S0008414X00000080a.pdf/k-theory-and-asymptotically-commuting-matrices.pdf#page=19)，1988，pp.215–216，附加部分定理 7.2：若有任意交换复矩阵近似，借解析函数演算和引理 7.1 得秩列 $n$，与定理 4.2 给的 $n-1$ 矛盾。仅核该段，不声称重证前段的 K 理论计算。
- Ruy Exel、Terry Loring，[1989，刊页 913–915](https://doi.org/10.1090/S0002-9939-1989-0975641-9)，[作者本 §2 及末段](https://mtm.ufsc.br/~exel/papers/Almost-commuting-unitary-matrices.pdf#page=3)。设 $A_s,B_s$ 从时钟、搬运直线变到交换对，各至多改 $d$。则 $\|A_sB_s-DS\|\le(1+d)d+d$，逆序也一样。行列式内的插值矩阵到 $DS$ 不超过 $d^2+2d+\delta$，改成比两端较近的一端便是 $d^2+2d+\delta/2$。如果小于 1，它到一个酉矩阵不足 1，必可逆。于是绕数从一圈变不成常数的零圈。取反得末段下界 $\sqrt{2-\delta/2}-1$；八格从正文的 0.11114 提到 0.27174，渐近仍只有 $\sqrt2-1$。作者本 §2 起首为 $n\ge7$，下述十二月稿 p.2 写 $n>7$，故取八格共同核对，未据此判断期刊版排字。

## 三、哪一处换了结论？

**全局和逐对。** D. Enders、T. Shulman，[Almost commuting matrices, cohomology, and dimension，v6](https://arxiv.org/pdf/1902.10451v6#page=7)，[2019-02-27 至 2023-02-17](https://arxiv.org/abs/1902.10451v6)，[2023 刊本 56(6), 1653–1683](https://doi.org/10.24033/asens.2563)。定义 2.4、命题 2.8、定理 4.1 的矩阵半投射性问**每个**同态；对这里的保单位问题，若先提升成不保单位的，单位的像是趋近单位的投影，最终必等于单位。该分类不为坏空间上的单个例子给费用。

**原地，绕数零。** Terry A. Loring，[Quantitative K-Theory Related to Spin Chern Numbers](https://arxiv.org/pdf/1302.0349v4#page=7)，SIGMA 10 (2014), 077，pp.5–7，定理 2.6 转述 Eilers–Loring–Pedersen 定理 6.15 的定性保证；Gong–Lin 的独立结果据下稿 §1.1，未对读两套旧证明。Adam Dor-On、Lucas Hall、Ilya Kachkovskiy，[On almost commuting unitary matrices 版本史](https://arxiv.org/abs/2510.03674v3)：对照 [2025-10-04 v1](https://arxiv.org/pdf/2510.03674v1#page=2)、[2025-12-18 v2](https://arxiv.org/pdf/2510.03674v2#page=2)、[2026-07-22 v3](https://arxiv.org/pdf/2510.03674v3#page=2)。三版引理 1.3 均先把一个酉元连到单位，沿路换序差至多常数倍 $\delta^{2/5}$。定理 1.4 从受控路径变出交换对，指数依次为 $1/12,1/12,1/3$，所以定理 1.2 最后才从 $1/30$ 提到 $2/15$。硬切谱可能恰好切开两个彼此很近的方向，把换序差放大：交替表若把两种角标成 0、1 两值投影，差便是 1。v3 命题 4.5、注 4.6–4.7、§§4.2–4.5 先与伴随配块，轻扰开出谱隙，在大空间修复，再分两步降维。核了结构与指数，没逐项复核降维估计。

**允许增维。** Alexander Lubotzky、Guy Salomon，[《$\mathbb Z^2$ is flexibly stable in the operator norm》2026-07-20 v1](https://arxiv.org/pdf/2607.17578v1#page=7)，[版本史](https://arxiv.org/abs/2607.17578v1)。引理 2.1、定理 2.2–2.3：上述短角式给 $|w|/n\le\arcsin(\delta/2)/\pi\to0$。取 $m\to\infty$ 足够慢使 $|w|m=o(n)$，给每圈加一个 $m$ 阶反号块。新换序差至多 $\max(\delta,2\sin(\pi/m))$，圈数为零，修好再取原角块。时钟例取 $m=\lfloor\sqrt n\rfloor$ 即可；若只添真交换块，它的圈数为零，不抵消。

**回望试算。** 若手里有更多格，为什么不能剪掉？压缩 $W^*AW$ 是把向量送入大空间、操作再投回。取 $A=\mathrm{diag}(1,-1,1),B=\mathrm{diag}(1,1,-1)$；$W$ 两列为 $(1,-1,0)/\sqrt2,(1,1,-2)/\sqrt6$。压回的 $A$ 非对角元是 $1/\sqrt3$，压回的 $B$ 是 $\mathrm{diag}(1,-1/3)$，已不交换。原稿 §2.4 问三生成元版，单独修每一对子问题不能保证三个共用同一组改法和嵌入。

**只添固定几格行吗？（自行推论，限时钟例。）** 若有这样的压缩近似，换基后交换酉对的左上角便趋近 $D,S$，由酉性，两侧非对角块的范数都趋零（平方由左上角偏离酉性的量给出）。右下角阶数固定，取子列就收敛到一对交换酉矩阵。于是大空间里的交换对趋近“时钟对直和一个固定交换对”，但后者绕数仍为 1，换序差趋零，第二节的直线估计排除了这件事。故添格数不能保持有界，尽管所占比例可趋零。

## 四、十二月线索：独立重算最坏一项

[Voiculescu’s clock and shift matrices have asymptotic commuting distance one](https://hexagonmath.org/pdf/2612.01180v1)，PDF 署 GPT-6 Astra 与 Claude Opus 5.5，2026-12-09；[Floris Alderliefste 提交，12 月 11 日 v1 及来源声明](https://hexagonmath.org/2612.01180v1)。声明无人类检查，所说的核验脚本未公开。[固定版 work/WB-0184/v1/README.md](https://raw.githubusercontent.com/KokunoYumeto/analysis-and-operator-algebras-workbench/9f2ce6af31dad9155ba79aacb4093016ec75e426/work/WB-0184/v1/README.md) 说明 12 月 13 日才从公开稿建档，[CHECK_EVENTS.tsv](https://raw.githubusercontent.com/KokunoYumeto/analysis-and-operator-algebras-workbench/9f2ce6af31dad9155ba79aacb4093016ec75e426/work/WB-0184/v1/CHECK_EVENTS.tsv) 只有一项模型复核记录，不是独立发表或人审。下只取定理 1.1 **最大费用**部分，限 $n\ge2$ 时钟与搬运，同阶算子范数。令 $L=\pi-\pi/n$。

1. **上界（§4）。** $Z=D^*S$ 绕完一圈给 $Z^n=(-1)^{n-1}I$；$e_0$ 的前 $n$ 次轨道张成全空间，故这 $n$ 个根都出现，最远辐角为 $\pm L$。两条都改成 $(D+S)/2$，费用 $\|I-Z\|/2=\cos(\pi/(2n))$。若仍要保长，把 $Z$ 的各主辐角减半得酉平方根，两条同改成 $DZ^{1/2}$，费用 $2\sin(L/4)$。
2. **任意复矩阵的下界（引理 2.1–2.2、3.1、命题 3.2）。** 只需考察 $d<1$。写 $A=DX,B=SY$，则 $X,Y$ 距单位至多 $d$。由 $AB=BA$ 得 $Q=\omega P$，其中 $P=(S^*XS)Y, Q=(D^*YD)X$。每个因子的单位向量内积值都在中心 1 半径 $d$ 的圆盘内，辐角至多 $\alpha=\arcsin d$。乘积 $RT$ 的特征值若对应单位向量 $x$，有 $\lambda=(x^*Tx)/(x^*R^{-1}x)$，分母是 $y^*Ry$ 的共轭，$y=R^{-1}x$。故乘积的特征辐角不超过 $2\alpha<\pi$。
3. **为何非得绕过去。** 从 $I$ 同时直线变到 $X,Y$，沿途两乘积的行列式相同，不碰负实轴的是它们各自的**谱**。两组特征值主辐角总和的差连续且只能为 $2\pi$ 的整数倍，故一直为零。终点由 $P$ 到 $Q$ 每个特征值再旋 $2\pi/n$，总共加了 $2\pi$，恰一个（计重数）须跨切口回减 $2\pi$。该项两端主辐角相差 $2L$，故 $4\alpha\ge2L$，与上界合拢。八格是 0.98079。单看行列式相等，只能得角度和模整圈相同，少了连续性就不够。
4. **要求酉。** 改取 $\alpha=2\arcsin(d/2)$，若 $2\alpha\ge\pi$ 已够。否则各因子沿缩放主辐角的酉路径，单位向量最多转 $\alpha$（复空间按实内积看）。乘积在特征向量上最多转 $2\alpha$，照上一步得 $d\ge2\sin(L/4)$。$n\ge3$ 的这条角度下界已见 [Loring 2014 命题 2.5 的证明](https://arxiv.org/pdf/1302.0349v4#page=6)，代入两端换序差 $2\sin(\pi/n),0$ 即得。**不能把新证明的所有结论都算作新下界**。上面的乘积法也覆盖原闭路失效的两格：任意修复费最小 $1/\sqrt2$，酉修复费最小 $\sqrt{2-\sqrt2}$。

**交付前二刷（2026-12-18）。** 重开两篇七月稿版本史和定理、十二月原稿及来源记录，按题名、编号交叉查后版、期刊、勘误、撤回，并追查 `winding number 2/15`、`flexibly stable operator norm Z^3`、`clock shift commuting distance`。arXiv 仍分别见 v3、v1；[Dor-On 的论文页](https://adoronmath.wordpress.com/publications/)也仍列预印本。Hexagon 仅见 v1，[另一项目页](https://openmaths.org/research/papers/wb-0184/)指同稿。上述范围未见三稿的正式发表、撤回或改变所引结果的订正，未核到更强同条件指数或三生成元答案；未检出不等于不存在。1989 年文读的是作者本，AMS 排印页未能核验。

离线独立试算：4、8、16、64 格各三表，直接累积短角和抽样行列式闭路的绕数一致；对 $2\le n\le200$ 检查所列谱根与两个构造上界，另算三维压二维的对角和非对角项。抽样只排算错，不能证下界。
