# 直着一直平衡，何时不再稳定？

[从两节试走](../../routes/elastic.md) · [自绘图](../figures/elastic-turn.svg) · [离线复算](../evidence/elastic-check.py) · MSC 74 → 49。对象是平面杆，问静态势能的局部极小，不预测实际运动、承载能力或失效安全。模型和算例已独立试走，无学习者反馈。

**转折。** 一个姿态能平衡，只回答了微调时一阶变化为零。要分辨山谷和山脊，得比较附近**所有允许的姿态**。反过来，要判断两支合力为零的力是否能删，得看它们对这些变化做不做功。

## 老文本：在哪一步只问了「刚开始弯」？

Leonhard Euler，1744，[《Methodus…》E65](https://scholarlycommons.pacific.edu/euler-works/65/) 增篇 I *De curvis elasticis*。以下页码用 W. A. Oldfather、C. A. Ellis、D. M. Brown 的 [1933 英译，*Isis* 20，72–160](https://commons.princeton.edu/motorcycledesign/wp-content/uploads/sites/70/2018/06/Translation-of-1744-Euler.pdf)。

- [§§1–3，pp.78–79](https://commons.princeton.edu/motorcycledesign/wp-content/uploads/sites/70/2018/06/Translation-of-1744-Euler.pdf#page=12)：Euler 把势的想法归给 Daniel Bernoulli。等长、端点和端切向给定，比较 $\int ds/R^2$；半径 $R$ 的倒数就是曲率。用图像 $y(x)$ 计，积式含 $y''$。**不是**本文下方的自由转端、给力求缩短。
- [§25，p.94](https://commons.princeton.edu/motorcycledesign/wp-content/uploads/sites/70/2018/06/Translation-of-1744-Euler.pdf#page=28)：把横向尺度 $c$ 视为极小，得到 $y\simeq a\arcsin(x/c)/\sqrt2$。复演：从 $x=0$ 到 $c$，半长 $f\simeq a\pi/(2\sqrt2)$ 与 $c$ 无关；长 $2f$ 的带，两端系线所需张力趋于 $\pi^2 Ek^2/(4f^2)$。能算起点，不能从这一步倒算有限幅度。Euler 另分曲线种类，不能把局部近似的限度说成他只会小挠度。
- [§37，pp.102–103](https://commons.princeton.edu/motorcycledesign/wp-content/uploads/sites/70/2018/06/Translation-of-1744-Euler.pdf#page=37) 把同一式用于柱高 $2f$。英译 p.103 印成反比于高度的 *square root*，却紧接着说高度翻倍只剩四分之一。[Ian Bruce 2013 拉丁文排本 p.589](https://17centurymaths.com/contents/euler/maxmin/e65add1b.pdf#page=55) 为 *reciproce ut quadratum altitudinis*，与公式、翻倍例均合：应读平方反比。核的是排本和英译影印，没把原图当现代支座规范。

## 现代重构：不动的是哪两点？

均匀、不可伸长、自然笔直，长 $L$，抗弯刚度 $B$ 恒定。左端位置定，右端只能水平滑，两端都可转。给恒定水平压力 $C$ 而非给端距。令 $p=CL^2/B$，能量以 $B/L$ 为单位。只看直形附近，排除端点反序及角度绕整圈的重复记法。

**两节就能看出损失。** 倾角为 $a,-a$ 时，势差 $D=4a^2-p(1-\cos a)$。平衡式 $8a=p\sin a$ 总有 $a=0$；线性化给 $(8-p)a=0$，恰好找到临界值 8，却在 $p=9$ 漏掉 $a\simeq\pm0.830717$。回到原式，$a=0.1$ 时 $D=-0.004962512$；且 $D/a^2\to 4-p/2<0$，所以任意近处都有下降方向。$p=8$ 时二阶项全消，仍由 $1-\cos a<a^2/2$ 得严格极小。

**细分是换模型，不能白加铰。** 每节长 $L/n$，角差除以这段长近似曲率；平方后再乘段长，得到铰刚度 $Bn/L$。相邻角为 $\theta_i,\theta_{i+1}$，水平缩短是各段投影的损失。故

$$D_n=\frac n2\sum_{i=1}^{n-1}(\theta_{i+1}-\theta_i)^2-\frac pn\sum_{i=1}^n(1-\cos\theta_i),\qquad \sum_i\sin\theta_i=0.$$

在直形让 $\theta_i$ 以速度 $u_i$ 微调，同高要求 $\sum u_i=0$。展开到二次，变号的起点就是最小比值 $n^2\sum (u_{i+1}-u_i)^2/\sum u_i^2$。要查完整下界才需对称矩阵的特征向量：把角差平方展开，矩阵作用为 $n^2(2u_i-u_{i-1}-u_{i+1})$，两端补 $u_0=u_1,u_{n+1}=u_n$。代入 $u_i=\cos((i-1/2)m\pi/n)$，$m=0,\ldots,n-1$，得到 $n$ 个相异特征值 $4n^2\sin^2(m\pi/(2n))$，这些方向正交。剔除整体转动 $m=0$ 后，第一项即下界。$m=1$ 左右反号，取 $\theta_i=a u_i$ 也**精确**同高。可对照下文 B 式 (28) 的脚注 2。

|节数|2|3|4|16|连续极限|
|---|---:|---:|---:|---:|---:|
|第一临界值|8|9|9.372583|9.837936|$\pi^2$|

所以同一 $p=9$，两节判失稳，四节的小扰动二次型却正定。把四节试算 $+0.001119224$ 当稳定证明，是少查了别的方向。还不能只靠一串临界值的极限断定连续杆稳定。

## 变分：如何一次看住所有弯法？

硬台阶是弧长与投影 → 角度变化率 → 积分、分部积分和二阶展开。取 $x=s/L\in[0,1]$，角函数 $\theta(x)$，以下积分均在此区间。切向为 $(\cos\theta,\sin\theta)$，故长自动保持；$\theta'/L$ 是曲率。按上式取光滑极限，

$$D=\tfrac12\int(\theta')^2-p\int(1-\cos\theta),\qquad \int\sin\theta=0.$$

加乘子 $r\int\sin\theta$ 让角度可独立试变；对 $\theta+t u$ 求一次导再分部积分，任意端角的边界项迫使 $\theta'(0)=\theta'(1)=0$，内部 $\theta''+p\sin\theta=r\cos\theta$。积分知两端水平距离为正时 $r=0$。直形始终是解；其二次变分是 $\int (u')^2-p\int u^2$，其中 $\int u=0$。

试探 $\theta=a\cos\pi x$ 自动同高，$D=(\pi^2-p)a^2/4+pa^4/64+O(a^6)$。超过 $\pi^2$ 就有任意小的下降方向。**临界及以下**，只试这一种却不够。

<details><summary>独立核算 · 不能把精确约束偷换成平均角为零</summary>

令 $m=\int\theta$，$g=\theta-m$，$G(x)=\int_0^x g$，则 $G$ 两端为零。展开平方并分部积分：

$$0\le\int (G'-\pi\cot(\pi x)G)^2=\int g^2-\pi^2\int G^2.$$

光滑时端点处 $G$ 至少线性消失。由 $\int g^2=-\int Gg'$ 和柯西不等式，$\int(\theta')^2\ge\pi^2\int g^2$。同时精确同高和正水平端距给出

$$\int\cos\theta\ \ge\ \cos m\int\cos\theta=\int\cos(\theta-m)>1-\tfrac12\int g^2$$

（末步对非常量严格）。所以 $0\le p\le\pi^2$ 时，非直形势差严格为正。离散情形用平均代积分、上节矩阵下界代积分下界也成立。临界二次变分有零方向，不能据此叫它中性。

</details>

## 近作 A：把一对力挪到上下表面

Davide Bigoni、Diego Misseroni、Andrea Piccolroaz，[The strange mechanics of an elastic rod under null-resultant transverse loads](https://www.sciencedirect.com/science/article/pii/S0022509626000906)，*JMPS* 212（2026-06）106590，[arXiv 2604.17993v1，2026-04-20](https://arxiv.org/abs/2604.17993v1) · [正文](https://arxiv.org/html/2604.17993v1)。

**反查 §§3.2–3.3，式 (33)–(39)。** 先把截面缩为一点，两支竖直反向力会被直接删掉。保留高 $h$ 的刚截面，沿初始长度均布、方向固定、向内压的力每侧强度为 $q$。截面转过 $\theta$，两作用点竖直间距少了 $h(1-\cos\theta)$；截面平移的功抵消，转动的功不抵消。故上式只须换成 $p=(C+qh)L^2/B$；论文取拉为正，$P=-C,q_2=-q$，离散式 (36) 正是这笔账。$p$ 从 9 加到 11，连续试探 $a=0.1$ 的势差从 $+0.002188070$ 变成 $-0.002808806$。若两力改为沿刚截面相向随动，力矩恒零，这个加法就错了。

**杆内精确，层里有条件。** §2 的不可压 neo-Hookean 层在平面应变下，取波长 $2L$ 对应简支第一形。式 (13)、(14) 是分别只有轴压或横压的两支不同特征方程。设 $\zeta=\pi h/L$，式 (17) 的共同细长首项为 $|T|/\mu\sim\zeta^2/3$，$\mu$ 为文中增量剪切模量。独立代式二分求非零根，比较**压应力大小**：

|$L/h$|轴压|横压|细长首项|
|---:|---:|---:|---:|
|2|0.513150|0.860469|0.822467|
|12|0.022414|0.022924|0.022846|
|40|0.002053|0.002057|0.002056|

这也修正了我初读图 2 的判断：「重合」不是超过某个长厚比就严格相等。式中两张力比取负，避开零根，用首项的 $[0.1,1.4]$ 倍夹根，48/64 位十进制复算；未证明区间内唯一性或重建全谱。§4 横压大变形是带初始缺陷的数值模拟。§5 实验用**横拉加轴压**，离散施力且力臂高度与杆厚不同，式 (41) 有 $h/t$；不能报成直接观察到纯横压失稳。§5.2 对照表把 4.91 列在 (vi)，后文标 (v)，不拿这组编号校准。

## 近作 B：先平均材料，再加力可不可以？

Yang Ye、Andrea Piccolroaz、Davide Bigoni，[Three homogenization models for a nonlinear heterogeneous rod with microscale dead loading](https://www.sciencedirect.com/science/article/pii/S0022509626003704)，[arXiv 2611.06243v1，2026-11-04](https://arxiv.org/abs/2611.06243v1) · [正文](https://arxiv.org/html/2611.06243v1)。已可读期刊正文，编入 *JMPS* 218（**2027-01**）106870，卷期尚在核查日之后。这是另一篇研究，非 A 的新版。

保留刚段、弹铰、定向微力，换成**沿水平方向**的反向力和中段可伸的周期单元。§2、图 2、式 (6) 中，两施力点的水平间距为 $(\ell_0-2\Delta+d_i)\cos\theta_i$，$d_i$ 是伸长；把伸长放在哪一段，现在会改变做功。两端各有比例 $\delta=\Delta/\ell_0$ 的刚段。按 B 另记无量纲端力 $p=P/(EA)$（拉正）、微力 $h=H/(EA)$（每支大小 $2|H|$）、$\chi=EI/(EA L^2)$；此处 $h$ 不再是厚度。

**反推到一节。** 记 $z=p+2h$，$\varepsilon=d_i/\ell_0$。忽略常数和另计的铰能，将一节的储能减去水平端力和微力的功，除以 $EA\ell_0$，得 $\varepsilon^2/2-z(1+\varepsilon)\cos\theta+4h\delta\cos\theta$。最便宜的伸长是 $\varepsilon=z\cos\theta$。代回对角度求二阶导，在零点得 $F_{\rm I}=z(1+z)-4h\delta$。这就是把刚度和功一起平均的直形几何刚度系数。

**同例实算。** §§3.1–3.3 式 (58)、(116)–(118)：若先把全节做成处处可伸，再施加原有微力，得到 $F_{\rm II}=(1-2\delta)z(1+z)+2\delta p(1+p)$。两者线性项相同，差 $F_{\rm II}-F_{\rm I}=-8\delta h(p+h)$，**继续细分通常也不消失**。作者的模型 III 保留分段轴向刚度，图 8 这项临界值又回到 I 的极限。

文中例子改用一端固定角、另一端零弯矩的悬臂。式 (63)–(68) 的首个转角形是 $\sin(\pi x/2)$，故条件换为 $F+\chi\pi^2/4=0$。代图 8 的 $(\chi,\delta,h)=(10^{-4},0.1,0.01)$，模型 I、II 在零附近的根分别为 $-0.016260722,-0.016310837$。前者 $z>0$，文中所谓「受拉」指**等效内力**，不是外端力。换图 11 的 $(0.08,0.02,0)$，两模型都给 $p=-0.270636,-0.729364$，均满足 $1+z>2\delta$；中间直形失稳，更负一侧重新局部稳定。这里没有微力，第二个根来自可伸性。

**还欠哪一步？** §6 图 11 的直支再稳定，不保证已经弯下去的解会回来。§7 图 12 作者明确保留跳跃落点及路径稳定性问题。下一步对同一非直支分别限制端位移或端力，检查允许扰动上的二次变分；即便局部符号已知，仍缺初始缺陷、惯性和耗散来选动态落点。不是宣称整个领域无人研究。

## 复查口径

从仓库根执行 `python -I -S -B -X utf8 research/evidence/elastic-check.py`。核的是手推、差分特征向量残差、连续试探积分及论文方程的指定根，不是复现实验、有限元或整篇证明。

**2026-12-18 初查及二次滚动复查。** 沿 [Trento 项目目录](https://erc-beyond.unitn.it/disseminationtraining.php) 从 A 找到 B；回查两篇 arXiv 提交史、ScienceDirect 正文和数据声明，再用题名、DOI、版本号、勘误／撤回词及 11 月 4 日后微力、零合力屈曲关键词查后续。两份提交史均只见 v1；在上述范围未见正式更正、撤回或替代本文结论的新稿。版本日取提交史，不把首页日期当作首次上线日；两刊文的精确首发日未核定。

- A 的 v1 在式 (16) 后一面说只换指标、一面指出符号不同；期刊版明确说**不止**换指标。式 (15)–(17)、(36) 对读无影响本例的变化。实验编号疑点两边均在，期刊数据须申请。
- B 对读式 (116)–(118)、(193) 和图 11–12 附近的限定，未见改变本例的差异。刊方声明未用数据。按 DOI 未定位作者的公开代码库；项目页所列 Zenodo 两份记录未能读入，亦未以第三方代理模型充当原论文修订史。以上不等于穷尽版本。
