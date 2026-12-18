# 给三次方程一个根，另外两个还需要开方吗？

[三张卡试走](../../routes/roots.md) · [独立核算](../evidence/roots-check.py) · MSC 20（有限置换群）→ 12（域扩张）→ 11R32、11C08。只看有理数上的三次式。**能把根写出来、能任意交换它们、知道一个后其余也在手里**，是三件不同的事。

## 旧做法真的能求根

**史料。** Lagrange，*Réflexions sur la résolution algébrique des équations*，据[《Œuvres》III 首页注](https://fr.wikisource.org/wiki/Page:Joseph_Louis_de_Lagrange_-_%C5%92uvres,_Tome_3.djvu/206)，1771 年宣读，前两节收入柏林院报 1770 年卷。第一节 [第 3 条](https://fr.wikisource.org/wiki/Page:Joseph_Louis_de_Lagrange_-_%C5%92uvres,_Tome_3.djvu/211) 追问六个辅助值怎样只给三个不同的根；[第 5 条](https://fr.wikisource.org/wiki/Page:Joseph_Louis_de_Lagrange_-_%C5%92uvres,_Tome_3.djvu/214) 反过来从根找辅助量；[第 6 条](https://fr.wikisource.org/wiki/Page:Joseph_Louis_de_Lagrange_-_%C5%92uvres,_Tome_3.djvu/217) 列六次排列。取非实三次单位根 $\omega$，把他的辅助量放大三倍：

$$U=r+\omega u+\omega^2v,\qquad V=r+\omega v+\omega^2u.$$

轮换三根，$U$ 乘 $\omega^2$，所以立方不变；对调后两根，$U,V$ 互换。六种排列只给两种立方值。用 $U$ 是为了让轮换变成乘法，不必预学复数才能走试走页。

**同例重构，不是原文例题。** 设 $f(t)=t^3-st^2+at+b$，根为 $r,u,v$。用三根之和 $s$、两两乘积之和 $a$、积 $-b$ 展开：

$$I=UV=s^2-3a,\qquad J=U^3+V^3=2s^3-9sa-27b.$$

$U^3,V^3$ 解二次式 $z^2-Jz+I^3=0$；下例 $I\ne0$。开出一个 $U$ 后取 $V=I/U$，则 $r=(s+U+V)/3$。配对要紧：独立各挑三个立方根共有九对，只有三对乘积正确。两式都是不可约的（首一整系数三次式若可约，必有整根整除常数；这里试 $\pm1$ 都失败）。

|$(s,a,b)$|$I,J$|一次正确配对再轮换，所得三根（近似）|
|---|---|---|
|$(1,-2,1)$|$7,-7$|$-1.246980,\ 0.445042,\ 1.801938$|
|$(1,-3,1)$|$10,2$|$-1.481194,\ 0.311108,\ 2.170086$|

**实试。** 第一行只把配好的 $V$ 改成 $\omega V$，根代回的残差绝对值约 6.39。选对则两行都算成，想要具体数值它更直接。两行都经非实辅助量、都得三实根；单看这两种现象，分不出哪行只拿一根就够。不能说 Lagrange 没看置换，他恰在用它解释公式。

## 换问法：固定什么，允许怎样换？

Galois，*Mémoire sur les conditions de résolubilité des équations par radicaux*，据 1846 年《Journal de mathématiques pures et appliquées》11 法文刊本。[p.418](https://www.numdam.org/item/JMPA_1846_1_11__381_0.pdf#page=39) 先约定哪些量视为已知；[p.421 命题 I 和脚注](https://www.numdam.org/item/JMPA_1846_1_11__381_0.pdf#page=42) 对应可有理表出的量与在群作用下不变的量，强调值不变也算；[p.425 命题 IV](https://www.numdam.org/item/JMPA_1846_1_11__381_0.pdf#page=46) 添入一个量，就只留下固定它的那些换法。以下用现代的域来重做，未把刊本与手稿逐字校勘。

1. **能写出的数。** 只用一个根 $r$ 和有理数做四则，所得最小的域记 $K=\mathbb Q(r)$。多项式除以 $f$ 取余，能把每个数写成 $c_0+c_1r+c_2r^2$。分母也能消：$g(r)\ne0$ 时 $g,f$ 互素，用带余除法倒推 $Ag+Bf=1$，故 $1/g(r)=A(r)$。不可约性还保证没有非零二次以下关系，表示唯一，扩张次数 $[K:\mathbb Q]=3$。
2. **所有关系。** 换 $r$ 为另一根 $u$。两个表达式相等，恰好是说差的分子是 $f$ 的倍数；换后仍相等，非零分母仍非零。于是有保持四则、固定有理数的双射 $\mathbb Q(r)\to\mathbb Q(u)$。这还不保证两个域是同一个！把全部根都添入所得的域叫分裂域 $L$。$L$ 到自身的这种双射叫自同构；它们在复合下封闭，有恒等和逆，复合满足结合律，构成 Galois 群。它们由三根去向完全决定，故至多六个。
3. **第一行。** $T(t)=2-t^2$ 满足 $f(T(t))=f(t)f(-t)$。算得 $r\to 2-r^2\to r^2-r-1\to r$，三根都在 $K$，上一步三种换法都在同一个域内。只剩整圈轮换 $C_3$，不能单换两张。自同构把 $h(r)$ 送到 $h(T(r))$，不是送到 $T(h(r))$。再规定 $r$ 不能动，就只剩恒等。
4. **怎样排除第二行的所有配方？** 置 $d=(r-u)(r-v)(u-v)$。对调变号，平方 $D=d^2$ 只依赖系数，展开给 $27D=4I^3-J^2$。已知 $r$ 时，$u+v=s-r$，$u-v=d/[(r-u)(r-v)]=d/(3r^2-2sr+a)$。所以 $L=K(d)$。第一行 $D=49$；第二行 $D=148$。后者若 $d\in K$，则 $K$ 中会有二次子域 $\mathbb Q(\sqrt{37})$，迫使 2 整除 3，矛盾。这里用的乘法法则只要把一组基的每个系数再按下层基展开即可。
5. **第二行。** 每个根都给三次域，均不含 $d$。上面的三张换根映射各能配 $d\mapsto\pm d$：在 $A+B d$ 上分别换系数和符号，因 $d^2=148$ 且表示唯一，乘法也保持。共六种，故为全置换群 $S_3$。固定一个根仍可交换其余两根；固定 $d$ 则只余三种偶置换。这两条限制不同。先对调前两根再对调后两根，和反序做，第一根落点不同，故此群不交换。

**边界。** 以上给出 $\mathbb Q$ 上不可约三次式的判别法：判别式是平方时为 $C_3=A_3$，否则为 $S_3$。前者三根全实，否则复共轭就会只对调两根。不需要把一般 Galois 对应当黑箱。可核 Keith Conrad，[《Galois Groups of Cubics and Quartics》定理 2.1、表 2、定理 2.8](https://kconrad.math.uconn.edu/blurbs/galoistheory/cubicquartic.pdf#page=2)。不能删掉「不可约」；也不能照搬到四次，四个字母的偶置换里已经有多种传递子群。

## 把同一行交给两版近作

**最小研究问题。** 迹就是三根之和。固定 $s=1,a=-2$，只换整数 $b$，哪几次仍是不可约的 $C_3$ 三次式？必须 $D>0$，故 $(20-27b)^2<4\cdot7^3$。只有 $b=0,1,2$，对应 $D=36,49,8$。第一项 $t(t-2)(t+1)$，三根全有理，群平凡；第三项判别式不是平方。只剩初例，根本不必枚举根式。

Shubhrajit Bhattacharya、Andrew O’Desky，[提交史](https://arxiv.org/abs/2310.17831)。

- **2023-10-27 v1**，*On monic abelian trace-one cubic polynomials*，[p.1 定理 1–2](https://arxiv.org/pdf/2310.17831v1#page=1)（稿首写 10 月 15 日）。只计迹一。固定 $a\le0$，写 $n=1-3a$。小例 $n=7$：约数 1、7 对应权 1、3，先取和的一半。再扣 $x^2+y^2+xy-x-y=2$ 上整数点数的六分之一：这六点恰是整数根 $-1,0,2$ 排列后取前两项。得 $(1+3)/2-6/6=1$。数的是边界，不是椭圆内部。
- **2026-12-04 v2**，*Counting monic abelian cubics by root height*，[p.2 定理 3](https://arxiv.org/pdf/2310.17831v2#page=2)、[p.27 证明](https://arxiv.org/pdf/2310.17831v2#page=27)。固定 $a$ 的计数写成 $(A(n^3)-A(n))/2$。$A(m)$ 是 $\mathbb Z[\omega]$ 中商环大小为 $m$ 的理想个数。实际算只用整数：$3\nmid n$，对 $m$ 的各素幂 $p^k$，$p\equiv1\pmod3$ 给 $k+1$ 种（指数在两个共轭素理想间分），$p\equiv2\pmod3$ 则 $k$ 偶给 1、奇给 0；各项相乘。故 $A(343)=4,A(7)=2$。改成 $a=-3$，$n=10$ 两数皆零；改成 $a=-16$，$n=49$，得 $(7-3)/2=2$，实查 $b=-13,29$。

**为什么有减法和除二？** 对三个不同的根，六种次序按轮换分成两个方向。整数根也会混进来，且重根只算一个方向，须先扣再除。论文 [§1.4 式 (3)](https://arxiv.org/pdf/2310.17831v2#page=5) 用带作用的代数和标记元素解释权重，借参数化与级数计算总数。只问固定一行，可以从旧辅助量直接走过去。

<details><summary>短证重构 · 会用复数、同余和二维格子的面积时再开；不是转述论文的证明</summary>

在 $R=\mathbb Z[\omega]$，取 $\omega=(-1+\sqrt{-3})/2$，范数 $N(i+j\omega)=i^2-ij+j^2$。把理想看成对加减、乘任一环元封闭的点集。非零理想中挑范数最小的非零点 $w$，任一点除以它，商的两个实坐标各取最近整数，误差的范数至多 $3/4$，故余数只能为零。于是理想就是 $wR$，格子指数是乘 $w$ 的行列式 $N(w)$。同一理想的生成元只差六个单位 $\pm\omega^j$。当范数与 3 互素，这六种选择恰有一种模 $3R$ 为 1：六单位的余类各异，恰好占满 $i+j\not\equiv0\pmod3$ 的六类。

1. **总数。** 数所有整数对 $(b,d)$，允许 $d^2=D=0$。由 $J^2+27d^2=4n^3$，$J,d$ 同奇偶，故 Lagrange 的一个立方值 $w=(J+3d\sqrt{-3})/2$ 属于 $R$，范数 $n^3$，模 $3R$ 为 1。反过来，这样的 $w=i+j\omega$ 给出 $d=j/3, J=2i-j$。因 $J^2\equiv(2-9a)^2\pmod{27}$ 且 $J+2-9a$ 与 3 互素，$b=(2-9a-J)/27$ 为整数。故总数正是 $A(n^3)$。
2. **扣谁？** 可约时有整根，余下两根由和、差也得整数（重根时也全分裂）。取有序整数根 $x,y,z$，用 $U=(x-z)+(y-z)\omega$，范数 $n$，轮换只差乘 $\omega$ 的幂。反过来，范数 $n$ 的一个理想有三种生成元 $i+j\omega$ 满足 $i+j\equiv1\pmod3$，令 $z=(1-i-j)/3$ 即找回恰一圈。三个不同的根给两圈，对应 $d$ 两个符号；有重根给一圈，对应 $d=0$。所以正好扣掉 $A(n)$，余者每式两对。

</details>

<details><summary>这次新增的量词：从迹一到不限迹，为什么不能简单乘以迹的种数？</summary>

[v2 p.1 定理 1–2](https://arxiv.org/pdf/2310.17831v2#page=1) 数首一整系数、不可约、群为 $C_3$ 的**多项式**，不是数域。所谓根高是 $\max(|s|,\sqrt{|a|},\sqrt[3]{|b|})$，不是最大根的绝对值。上限 $H\to\infty$，每个 $\varepsilon>0$，迹一为 $H^2P_1(\log H)+O_\varepsilon(H^{1+\varepsilon})$；不限迹为 $H^3P(\log H)+O_\varepsilon(H^{2+\varepsilon})$，$P_1,P$ 都是指定的一次多项式。v1 已有前一种量级和次项，非此次才有迹一结果。

反查 [§7.1–7.2](https://arxiv.org/pdf/2310.17831v2#page=29)：给三根各加整数 $k$ 使迹增加 $3k$，不能把迹 0 移成 1；另取根的相反数可把迹 −1 化为 1。$I$ 是两两根差平方和的一半，平移不变。三根全实，若 $|s|\le H, |a|\le H^2$，则根的平方和 $s^2-2a\le3H^2$，用算术几何平均得 $|b|\le H^3$。于是每个迹的上界其实是 $I\le s^2+3H^2$，随迹而变。到这一步用的是不等式与分类；要推出误差还需 §5–6 的求和、级数极点和均方估计，未独立证明。

**校读所得，不是作者勘误声明。** 两版固定行公式相合，不代表迹一的渐近式也完全相同。对照两版首页，按 [v2 pp.25–26](https://arxiv.org/pdf/2310.17831v2#page=25) 的欧拉乘积及 $\mu$ 恒等式，$H^2\log H$ 系数同为 $C=\alpha/3$。但记 $B_i$ 为第 $i$ 版的 $H^2$ 系数，展开 $-\zeta'(2)/\zeta(2)=\sum_{\ell\ \mathrm{prime}}\log\ell/(\ell^2-1)$，分出 3、模 3 余 2 的素数 $q$、余 1 的素数 $p$，照印式相减：

$$\frac{B_1-B_2}{C}=\frac12+\frac58\log 3+\frac54\sum_q\frac{\log q}{q^2-1}+\sum_p\frac{(15p+39)\log p}{4(p-1)^2(p+2)}>0.$$

这个差别大于取 $\varepsilon<1$ 时误差所能吸收的量级。引用次项须标版，这里依 v2，不猜改动缘由。

</details>

## 反查：三种「多大」引出两处不同的争议

**平移类。** 若只在整数平移下算一次，取唯一代表 $s=-1,0,1$ 之一。Bhargava–Shankar 高 $\max(|I|^3,J^2/4)$ 在此因 $D>0$ 化成 $I^3$。这就能直接复演 [v2 pp.2–3](https://arxiv.org/pdf/2310.17831v2#page=3)（推导见 [p.32 Remark 5](https://arxiv.org/pdf/2310.17831v2#page=32)）的样本：$I\le300$，三类迹各 **76、120、76**，共 **272**。Xiao [2020 预印本 v2 p.3 定理 1.3](https://arxiv.org/pdf/1906.08625v2#page=3) 的 $X^{1/3}\log X$ 系数为 $3/2$；新稿给约 $0.06389$。这两个渐近主系数不相容。单个有限样本即便与新稿相符，也不能裁决无穷极限。

**等边系数盒。** 若改问 $\max(|s|,|a|,|b|)\le X$ 且不除平移，Stanley Yao Xiao，*On monic abelian cubics*，[2019-06-20 v1 定理 1.1](https://arxiv.org/pdf/1906.08625v1) 的上界是 $O(X^{4/3})$；[2020-08-15 v2 §4.1 末](https://arxiv.org/pdf/1906.08625v2#page=12)、[2022-05-16 在线刊本摘要](https://doi.org/10.1112/S0010437X22007369) 报 $O(X\log^2 X)$。**这一上界不再沿用。** Xiaoheng Wang、Stanley Yao Xiao，*The density of discriminants of A₄-quartic fields*，[2026-10-19 v1](https://arxiv.org/html/2610.26510v1)、[11-04 v2 定理 1.7 与 §11](https://arxiv.org/html/2610.26510v2#S11) 都给上下同阶 $X\log^3 X$，不是精确渐近；这项证明独立于其四次域主定理。

为什么多一个对数？Xiao 旧稿 p.12 的关键上界含每盒一项 $X$，而 $T_1,T_2,T_3$ 三个尺度分别按 2 的幂分档。即便保留 $T_3\ll X^2/\sqrt{T_1T_2}$，例如 $X^{0.4}\le T_1\le T_2\le X^{0.5}$、$X^{1.1}\le T_3\le X^{1.2}$，允许的尺度组合就有 $\asymp\log^3 X$ 个。**这只暴露求和代价，不证明每盒都有实例。** 新下界另在各循环三次域的三个实嵌入里取不交长方盒；命题 11.4 用两档尺度得 $\log^2 X$，再跨小判别式的域求和多一层。它没有顺带处理上一段定理 1.3 的系数争议。

**还要问：** 等边盒里，数量除以 $X\log^3 X$ 是否趋于确定的正常数？换成根高后能省掉的常数项限制，在此不能省。例如初例把各根乘 4 得 $t^3-4t^2-32t+64$，仍是同一个分裂域、同一个群，却进不了 $X=32$ 的盒。下一步可在各迹内把 $|b|\le X$ 作为对 $J$ 的截断，与整层计数对比。

## 证据账

从仓库根运行 `python -I -S -B -X utf8 research/evidence/roots-check.py`。旧公式配对用浮点；$T$ 的迭代和计数用整数。对 $a=0,-1,\ldots,-100$，逐一由 $J^2<4I^3$ 枚举所有 $b$，验正平方判别式并排除整根，和 v1 约数与椭圆、v2 理想数两式全合。短证另从范数枚举，含重根核对扣减，再逐对比 $(b,d)$。另按同一判据重数 272 类。不拿有限核算替代证明或真实学习反馈。

**2026-12-18 交前二查。** 按题名、编号加 erratum / withdrawn / retraction、box height、translation 重搜，回看三处提交史（[Xiao](https://arxiv.org/abs/1906.08625)、[Wang–Xiao](https://arxiv.org/abs/2610.26510)、[Bhattacharya–O’Desky](https://arxiv.org/abs/2310.17831)）、[刊方](https://www.cambridge.org/core/journals/compositio-mathematica/article/abs/on-monic-abelian-cubics/B71059415BB3C9F6F59B6AD5E9083EE5)和两份作者目录（[Xiao](https://sites.google.com/view/stanleyyaoxiao/research/publications)、[O’Desky](https://andrewodesky.com/)）。三处均见到 v2；旧作刊于 *Compositio* 158 (2022), 550–567，刊方核到摘要，推导据预印本。Wang–Xiao 列已投稿，v2 另增模形式下界，三次式的更正 v1 已有。后两作按预印本读。未核到另刊勘误、撤稿、平移类争议的后续裁定或等边盒精确主项；不据此断言不存在。

**机器核验到哪儿？** 只读作者蓝图锁定的 `1ca7c51e56fac35837f85921d134356d509b3791`：[定理 3 目标](https://raw.githubusercontent.com/aodesky/abelian-cubics-root-height/1ca7c51e56fac35837f85921d134356d509b3791/formalization/CubicTargets/Counting/ExactFormula.lean)与[证明末尾](https://raw.githubusercontent.com/aodesky/abelian-cubics-root-height/1ca7c51e56fac35837f85921d134356d509b3791/formalization/Cubic/Counting/ExactFormula.lean)中 `thm:exactFormula` 显式接收 Poisson 求和假设；渐近主结果还用临界线均方界，定理 5 只形式化了有理点，见[作者对应表](https://raw.githubusercontent.com/aodesky/abelian-cubics-root-height/1ca7c51e56fac35837f85921d134356d509b3791/CORRESPONDENCE.md)。核过 [Lean 4.28.0](https://raw.githubusercontent.com/aodesky/abelian-cubics-root-height/1ca7c51e56fac35837f85921d134356d509b3791/formalization/lean-toolchain) 与 [依赖清单](https://raw.githubusercontent.com/aodesky/abelian-cubics-root-height/1ca7c51e56fac35837f85921d134356d509b3791/formalization/lake-manifest.json)，没有构建或运行第三方代码。
