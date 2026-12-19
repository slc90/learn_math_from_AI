# 从绳上出发，再碰到它，就一定换了个点吗？

[先试四步走和两只表盘](../../routes/contact.md) · [复算脚本](../evidence/contact-return.py)

让绳上每个点同时放出一粒珠子。若一颗绕回出发点，算不算碰到了绳？算。能否保证总有一颗碰到**别处**？这就难了。把「有弦」改成「有一条两端不同的弦」，连凸体边界上的反例都能做出来。

下面四步矩形、八字和两只表盘是教学重构。表盘的两头分别取材于 Kang 的椭球和 Cant 的平坦侧壁；中间这族光滑凸体及复算写在这里便于查错。没有材料表明原作者曾按这个次序试过。

## 平面投影为什么能管住所有形状的绳

对 $\alpha=dz-y\,dx$，有 $d\alpha=dx\wedge dy$ 和 $\alpha\wedge d\alpha=dz\wedge dx\wedge dy\ne0$。在三维，最后这个不消失条件就是接触条件。若一片曲面的切平面处处是 $\ker\alpha$，由于竖直方向不在平面内，曲面局部必可写成 $z=f(x,y)$。它得同时满足 $f_x=y, f_y=0$；对光滑函数，两种次序的混合偏导竟分别给 $1,0$。这也是四笔矩形留下高度差的微分版本。

曲线只需 $z'=yx'$。对正则曲线，$x',y'$ 不能同时为零，否则连 $z'$ 也为零。因此一条嵌入的 Legendrian 圆投到 $xy$ 平面是浸入。若再单射，就是简单闭曲线。格林公式给 $\oint y\,dx=\pm\mathrm{Area}\ne0$，可它又等于 $\oint dz=0$。所以投影至少有一处重合；嵌入保证这两个原像高度不同。$R=\partial_z$，从低到高正是一条 Reeb 弦。这里没要求每个交点都横截，也没证明任意零有向面积的影子都能提升成**嵌入**。

例子 $K(t)=(\cos t,\sin 2t,-\tfrac23\sin^3t)$ 中，由余弦相同，两参数若不同只能互为相反数（模 $2\pi$）；再由 $\sin 2t=0$，只剩 $\pi/2,3\pi/2$ 这一对。投影导数 $(-\sin t,2\cos 2t)$ 处处非零。这就补齐了[两幅投影](../evidence/contact-knot.svg)看不出的两件事：空间曲线确实嵌入，竖直弦也恰有一条，时间 $4/3$。在这种模型上，投影比任何全局存在定理都省力。

**史料。** Chekanov，[《Differential algebras of Legendrian links》v1](https://arxiv.org/abs/math/9709233v1)（1997-09-17 提交，稿头 June 1997，标 preliminary），[§1，页 1–3](https://arxiv.org/pdf/math/9709233v1#page=1) 用 $(p,q,u)=(y,x,z)$，按高度画上下穿，给一般位置的投影双点配代数生成元，并联系到从结出发又回到结的 Reeb 轨迹。他要区别结，远不止数交点。上面的面积反证是本卡复算，不当成论文主定理。

## 先把「回来」拆成三栏

两表盘的角度为 $\theta_1,\theta_2$。在两半径均为一的环面上，取绳 $L=\{(e^{i\theta},e^{-i\theta})\}$。过时间 $\pi$，两针分别走 $a=1/(1+m)$ 和 $b=m/(1+m)$ 圈，$0\le m\le1$。角度和每过 $\pi$ 才多一整圈，所以从任一点出发，**所有**回绳时间都是 $k\pi$，$k=1,2,\ldots$。回原点还得 $ka,kb$ 分别是整数。若 $m$ 无理，回绳依旧，原点却再也回不去。

在仓库根目录运行 `python -I -B -S -X utf8 research/evidence/contact-return.py`。实跑矩形顶点高度 $0,0,0,-2,-2$，反向终高 $2$；八字两次过原点的浮点高差 `1.333333333333`。两针用分数取模，以下时间全以 $\pi$ 为单位：

|速度比 $m$|首次回绳时两针新增读数（圈，去整圈）|首次回绳|从绳上出发回到原点|整个边界的最短周期|
|---|---|---:|---:|---:|
|1|1/2，1/2|1|2|2|
|1/3|3/4，1/4|1|4|4/3|
|1/999|999/1000，1/1000|1|1000|1000/999|
|0|0，0|1|1|1|

**试走改判。** 若沿着绳上的轨道等两针都复位，第三行足足等了 1000 轮，第一轮其实已经碰到绳。反过来，拿这 1000 当全空间最短周期，还会误以为弦短得惊人。于是保留三个不同的计时，另画[圈数和为一的线](../evidence/contact-turns.svg)。程序末栏只算了一个坐标轴的周期；要知道别处没有更短的，须做下一步。

## 两只表盘怎么装到一个没有棱角的凸体上

在 $\mathbb C^2$ 写 $w_j=X_j+iY_j$，$u=|w_1|^2,s=|w_2|^2$。取标准形式

$$
\lambda=\tfrac12\sum_j(X_j\,dY_j-Y_j\,dX_j)=\tfrac12(u\,d\theta_1+s\,d\theta_2).
$$

第二种写法只在两坐标都非零时用。想让第二针停住，可先做一段侧壁 $u=1$，但不能留下棱角，也不能让它无限延伸。取

$$
g(s)=\begin{cases}0,&s\le2,\\ \displaystyle\int_2^s e^{-1/(v-2)}\,dv,&s>2.\end{cases}
$$

令 $h_m(s)=ms+(1-m)g(s)$，取 $\Omega_m=\{u+h_m(s)\le1+m\}$。函数 $g$ 在接缝处各阶导数为零，非减、凸、趋向无穷，$0\le g'\le1$。故 $\Omega_m$ 紧、凸、含原点于内部。对 $m>0$，定义函数 $F=u+h_m(s)$ 的实 Hessian 至少为 $2mI$，边界一致凸；$m=0$ 仍凸却含平直线段。取 $m=1$ 就是半径 $\sqrt2$ 的球。所有边界都含同一条绳 $L$。

<details><summary>检查边界正则、接触形式和两针速度</summary>

记 $D=u+s h_m'(s)$。由凸性和 $h_m(0)=0$，$s h_m'(s)\ge h_m(s)$，故在边界 $D\ge1+m$。径向向量场 $Z=(w_1,w_2)/2$ 满足 $dF(Z)=D>0$，所以边界光滑且横截径向。又 $\iota_Z d\lambda=\lambda$，故四维体积形式 $(d\lambda)^2$ 与 $Z$ 收缩后在边界不消失，即 $2\lambda\wedge d\lambda\ne0$。这包括 $m=0$。

边界上的 Reeb 速度是

$$
R=\frac{2}{D}(iw_1,\ i h_m'(s)w_2).
$$

直接代入 $\lambda(R)=1$，$d\lambda(R,\cdot)=-dF/D$ 对边界切向量为零。两半径不变，故各轨道上角速度恒定。在 $L$ 上 $u=s=1$，$\lambda$ 在绳切向上取零，$D=1+m$，正得表中的速度。沿绳附近取 $y=s-1$，由 $u=1-my$ 得

$$
\lambda=\tfrac12d(\theta_1+\theta_2)-\tfrac y2d(m\theta_1-\theta_2)=dz-y\,dx.
$$

这一步是严格的局部坐标等式。绕表盘一周，角度只能模 $2\pi$ 读取，不能把 $z$ 当成单值实函数去套平面面积反证。

</details>

<details><summary>检查最短周期，以及为什么没有统一的「半周期」</summary>

因 $0\le h_m'\le1$，两针角速度都不超过 $2/(1+m)$。任何闭轨道至少有一个非零坐标在转，必须转满一圈。因此周期至少 $\pi(1+m)$；在 $w_2=0$ 的轴上恰好达到。于是最短弦长与整个边界最短周期 $c$ 之比是

$$
\frac{\pi}{c}=\frac1{1+m}.
$$

球上等于一半，$m=1/3$ 已是 $3/4$。每个 $m>0$ 都严格小于一，却可任意接近一；并没有适用于所有这些一致凸体的固定折扣。$m=0$ 时，绳上每点的第二坐标不动，又恰好唯一确定绳上点，故**所有**弦两端相同。这一条不能只靠比值等于一推出：还得排除较长的异端弦。

</details>

## 史料里的两条问题线

以下按 **2026-12-19** 检索可见的原论文、版本页及注明的期刊记录。日期除另标外是 arXiv 提交日，页码按指定版本。强弱按各论文实际使用的端点条件分，不凭题名判断。

**为什么会从投影走到换形式？** Arnold，[《First steps in symplectic topology》](https://www.mathnet.ru/eng/rm2268)（1986），[英译本 §8 页 15](https://www.mathnet.ru/links/c90fd782c99f79d6b3be4266fa45ee4d/rm2268_eng.pdf#page=15)，确实先看标准三维球面上的 Hopf 纤维，沿纤维投到二球面，以面积模 $4\pi$ 为零逼出自交。他还点出换掉接触形式的因子后，纤维化可能消失。接着提出对任意相容形式，是否有一条特征曲线与给定闭 Legendrian 曲线相交两次。这里核的是英译本而非俄文逐字校勘；不同端点的读法也见下引 Kang v3 页 1。

本卡能把这步变化写出来。从单位三球面沿射线映到 $\partial\Omega_m$，记映射为 $w\mapsto\rho(w)w$。拉回的接触形式恰好是 $\rho^2\lambda$，因为含 $d\rho$ 的交叉项抵消。所以**同一个球面、同一套允许平面**上，改变形式就能从两个端点走到同一点。常数倍只调快慢，变系数还能改轨迹。绳子在单位球面上的原像始终是 $L/\sqrt2$。

**只要求正时间。** Mohnke，[《Holomorphic Disks and the Chord Conjecture》v1](https://arxiv.org/abs/math/0008014v1)（2000-08-02），[页 1–2，定理 1、命题 3 前的构造](https://arxiv.org/pdf/math/0008014v1#page=1)；[2001 年期刊版](https://annals.math.princeton.edu/articles/11006) 页 219–222，期刊页也明确标作弱版。标准接触球面上，任取给出该结构的接触形式和闭 Legendrian 子流形，有弦。看他的反证为何要用**没有任何弦**：若在 $(0,T]$ 没有弦，流出的带子 $(p,t)\mapsto\phi^t(p)$ 就不会重叠，否则倒退较短的时间就得到一条弦。加坐标 $r$ 后，$(p,r,t)\mapsto(\phi^t(p),r)$ 把 $d(e^r\alpha)$ 拉回成 $e^r dr\wedge dt$。理由是流保持 $\alpha$，绳方向取零、时间方向取一。时间窗就能换成面积。若只排除异端弦，同点绕回已能让带子重叠，第一步都走不通。

Hutchings 与 Taubes，[《Proof of the Arnold chord conjecture in three dimensions I》版史](https://arxiv.org/abs/1004.4319v3)（2010-04-25 至 2011-01-07 v3），[页 1，§1.1 定理 1.1](https://arxiv.org/pdf/1004.4319v3#page=1)：闭定向三维流形，给定接触形式，每条 Legendrian 结有弦。定义只写 $T>0$ 和两端在结上。[II 版史](https://arxiv.org/abs/1111.3324v2)（2011-11-14 至 2013-06-05 v2，标小修），[页 2 及 §1.5 定理 1.9](https://arxiv.org/pdf/1111.3324v2#page=2) 补上 I 定理 2.4 所需的过滤嵌入接触同调映射。不能把这条结论直接套在非紧的 $\mathbb R^3$ 上；它也没排除本卡第四行。

**要求不同端点。** Kang，《On the strong Arnold chord conjecture for convex contact forms》，[v1 页 1 定理 1.2](https://arxiv.org/pdf/2304.07016v1#page=1)（2023-04-14）曾把一般凸写进严格不等式；[版史](https://arxiv.org/abs/2304.07016v3) 有 2023-04-27 v2、2025-12-05 v3。按 [v3 页 2–5，定理 1.2、注 1.3、命题 1.4 后](https://arxiv.org/pdf/2304.07016v3#page=2)，一般凸保留的是非严格界；严格界要求光滑严格凸（该文用正曲率条件），且最短周期轨道集**有一个** Morse–Bott 型连通分支。不是要求弦非退化。[§3.2 与注 3.6，页 20–22](https://arxiv.org/pdf/2304.07016v3#page=20) 解释逼近时怎样控制极限曲线的渐近行为以保住正能量。页 3 的注 1.3(a) 用椭球给出比值趋一，(b) 是非凸反例。[期刊版记录](https://londmathsoc.onlinelibrary.wiley.com/doi/abs/10.1112/topo.70062) 首发于 2026-01-09，J. Topol. 19(1)，e70062；核了摘要和日期，定理的精确分支数取自 v3，未逐行比对期刊版。

Cant，[《The strong Arnol’d chord conjecture for the boundary of a uniformly convex domain in $\mathbb R^4$》v1](https://arxiv.org/abs/2606.23663v1)（2026-06-22 提交，稿头 06-23），[页 1–4，定理 1、4，引理 3、6，例 1.4](https://arxiv.org/pdf/2606.23663v1#page=1)。在四维一致凸域上，不再另设上述轨道条件，任一闭 Legendrian 结都有弦长严格小于 $c$。例 1.4 取多圆盘侧壁上的 $(w,\bar w)$ 并提及保留侧壁的磨圆；本卡用 $g$ 明写了一个光滑实现，半径与面积单位不混用。**一般凸不能替换一致凸**，也不能把去掉轨道假设推广到任意维。

<details><summary>为什么要比较一串容量？复算严格小于号从哪来</summary>

[Cant 页 4–7，命题 8、9，定理 10，§§2.1–2.2](https://arxiv.org/pdf/2606.23663v1#page=4) 的思路：若直到时间 $A$ 都无弦，域内可正合辛嵌入结的小余切盘丛乘一个面积 $A$ 的盘。这里的结是圆，满足文中 E3 条件（余切盘丛足够高阶的 Gutt–Hutchings 容量为无穷）。乘积估计与单调性迫使 $\liminf c_k(\Omega)/k\ge A$。所以这个下极限若有限，就给最短弦时间一个上界。

另一边，引理 6 把域辛地放进某个**有限** $N$ 的椭球 $E(c,cN)$。按 Gutt 与 Hutchings，[《Symplectic capacities from positive $S^1$-equivariant symplectic homology》v1](https://arxiv.org/abs/1707.06514v1)（2017-07-20），[页 8 例 1.8，式 (1.11)–(1.12)](https://arxiv.org/pdf/1707.06514v1#page=8)，第 $k$ 项是两串正倍数 $jc,jcN$ 合并后**从小往大**数的第 $k$ 个，重复也计。Cant v1 页 3 命题 7 文字写 largest，无上界的列表不能从最大数起；这里按原公式核算。到 $T$ 为止有 $\lfloor T/c\rfloor+\lfloor T/(cN)\rfloor$ 项，故 $c_k(E)/k\to cN/(1+N)<c$。只有无限圆柱就丢掉后一串，严格小于没了。

拿本卡的 $m>0$ 试一下：$g\ge0$ 直接给 $u+ms\le1+m$，即落在 $E(c,c/m)$。令 $N=1/m$，刚才的上界恰为 $\pi$，被这根绳取到。嵌入在这里用来限制边界等待时间；与[辛几何题](../../routes/symplectic.md)的相空间装入问题不同，也不能任意换成另一种容量。

</details>

**别把后出的弱结论排成更强的一步。** Shelukhin，[《On orderability and the chord conjecture》v1](https://arxiv.org/abs/2608.10493v1)（2026-08-11），[页 1–3，定理 1、注 2、推论 4](https://arxiv.org/pdf/2608.10493v1#page=1) 扩大的是允许同端点的适用空间。例如闭辛流形的预量子化圆丛，若该丛可作 Liouville 填充，则覆盖所有闭 Legendrian 子流形；一般预量子化情形文中要求相对 spin。取周期一的标准形式 $\alpha_0$，对 $\alpha=f\alpha_0$ 得 $T\le2\max f$。这是对时间的上界，并未拿它和新流的最短周期作严格比较。

**核到哪里。** 截至上述检索日，按作者、题名、strong chord conjecture、uniformly convex、Reeb chord 追查 arXiv 版本，未查到取代 Cant 四维结论的后续改版或撤稿；不作穷尽声明。没有独立验证全纯曲线紧性、过滤同调构造、乘积估计或椭球嵌入引理，也没逐版追定 Kang v2 的全部变动。继续追的具体问题是：高维一致凸但最短轨道集缺少 Morse–Bott 分支时，如何给任意闭 Legendrian 子流形保住严格界？四维里「结就是圆」的理由已不在，Cant 页 2 例 1.3 正提醒不能默认高维都满足 E3；本次文献不能据此断言一般问题已解或未解。
