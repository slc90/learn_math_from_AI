# 从纸上搬到空间，哪块薄片还能留住最多电荷？

把两个不同形状的电极分别放进很大的接地圆圈。若从远处量出的大小一样，再把它们单独放进三维空间，维持一伏要用的电荷也一样多吗？[先拿圆环和圆片试](../../routes/potential.md)。以下含解答。英文资料，核查至 2026-12-19。

## 旧文里有三个数，不能拿错一个

Gábor Szegő，*On the Capacity of a Condenser*，[1945 年刊本扫描，p.325 脚注](https://msvlab.ntou.edu.tw/grades/bem%282008%29/ON%20THE%20CAPACITY%20OF%20A%20CONDENSER.pdf#page=1)记 1944-11-25 的 Pasadena 报告。这是单署名讲演稿。按印页读：

- [§7(b)–(c)，pp.333–335，式 (3)–(7)](https://msvlab.ntou.edu.tw/grades/bem%282008%29/ON%20THE%20CAPACITY%20OF%20A%20CONDENSER.pdf#page=9)：内线电势 1、外线 0，二维容量 $c$ 是通量除以 $2\pi$，不要把它当文中空间圆柱每单位长的电容 $c/2$。同心圆 $c=1/\log(R/a)$。一般内闭曲线的二维外半径记作 $r_*$，外圈半径 $R$ 很大时 $c_R\log(R/r_*)=1+O(1/R)$。所以 $1/c_R-\log R=-\log r_*+O((\log R)/R)$。若只比 $c_R\log R$，全收敛到 1。正文的精确反算只用同心圆。
- 同文 p.335 明列单位圆片的两种外半径：平面 1，空间 $2/\pi$。我们按**概率分布的最小能量**记作 $C_0,C_1$；原文 p.334 脚注 2 反而特意避开 capacity constant 这个叫法。[§8(a) p.335](https://msvlab.ntou.edu.tw/grades/bem%282008%29/ON%20THE%20CAPACITY%20OF%20A%20CONDENSER.pdf#page=11)从保角映射读平面的外半径；[§12(b) p.342 式 (11)](https://msvlab.ntou.edu.tw/grades/bem%282008%29/ON%20THE%20CAPACITY%20OF%20A%20CONDENSER.pdf#page=18)给椭圆片在空间里的积分与算术几何平均。下文直接从能量重算两者，不预设所有不规则集合的三种定义已经接通。
- **旧办法的边界。** [§10 pp.338–339 式 (1)](https://msvlab.ntou.edu.tw/grades/bem%282008%29/ON%20THE%20CAPACITY%20OF%20A%20CONDENSER.pdf#page=14)讨论闭曲线和所围的片。保面积对称化给出 $\sqrt{A/\pi}\le C_0$ 和 $\sqrt{A/\pi}\le(\pi/2)C_1$。两个量都能减小，却不知谁减得多。不能把共同下界当成 $(\pi/2)C_1\le C_0$ 的证明。这是我们的逻辑检查，不是说作者犯过这个错。

另有 G. Pólya、G. Szegő 合著的 [*Inequalities for the Capacity of a Condenser*](https://doi.org/10.2307/2371912)，[1945 年 1 月卷目](https://www.jstor.org/stable/i340764)，*American Journal of Mathematics* 67，1–32。此处只核到合著文的题录；猜想 (1.3) 的定位及今译据下方 Clark–Laugesen 刊本 p.3 和 Su–Sun–Xiong v2 p.1，**未亲读合著原句**。不是「三维凸体给定表面积谁的容量最小」那一条同名猜想。

## 自行复算：把圆片拉成椭圆，一步就能比吗？

取半轴 $a\ge b>0$ 的实心椭圆片 $K$，记 $L=\operatorname{diag}(a,b)$，$A=(a+b)/2$，$B=(a-b)/2$，$r(t)=|L(\cos t,\sin t)|$，尖括号表示对参数角作整圈平均。把[题页](../../routes/potential.md)里**两种不同的最省分布**各自随 $L$ 搬过去。它们竟仍各自等势。

<details><summary>平面：不是在椭圆上按弧长均匀撒</summary>

把 $w=e^{it}$ 送到 $Aw+B/w$。固定片中一点 $x$（复数），分解

$$
Aw+B/w-x=A(w-w_1)(w-w_2)/w.
$$

两根都在闭单位盘内。中心 $x=0$ 时根的模是 $\sqrt{B/A}<1$；在片内连续移动，若有根先到圆周，$x$ 就已经到了椭圆边界。边界点由极限得结论。由题页算过的圆周对数平均，$\langle\log|w-w_i|\rangle=0$，连模为 1 也成立。故势恒为 $-\log A$，$C_0=A$。代入中心还得到 $\exp\langle\log r\rangle=A$。

</details>

<details><summary>空间：先在圆片中配好对向射线，再拉伸距离</summary>

把单位圆片密度 $1/(2\pi\sqrt{1-|y|^2})$ 连同质量一起搬过去。计算 $Lx$ 处的势，回到原坐标积分，距离从 $|x-y|$ 变成 $|x-y|r(t)$。同一直线两向共用 $r(t)$，故沿弦算出的 $\pi$ 只要除以 $r(t)$。与 $x$ 无关，等势仍成立。由题页的等势判据，

$$
V_1=\frac12\int_0^\pi\frac{dt}{r(t)}=\frac\pi2\langle 1/r\rangle,\qquad C_1=\frac{2/\pi}{\langle 1/r\rangle}.
$$

于是 $\langle 1/r\rangle\ge\exp\langle-\log r\rangle=1/A$，推出 $C_1\le (2/\pi)C_0$，取等要求 $r$ 恒定，即 $a=b$。在题页直接对两点距离用同一个均值不等式，只得到常数 1；这里先用整根弦消去径向自由度，$2/\pi$ 已经出现了。任意剪出的形状未必能写成圆片的线性像，推不出一般结论。

</details>

只求椭圆片数值，1945 年式 (11) 还更省事：从 $(a,b)$ 同时换成 $((a+b)/2,\sqrt{ab})$，空间容量不变。两数很快靠拢，不必反复对狭长椭圆的尖峰积分。上面的证明不用借算术几何平均公式；脚本拿它作第二路校验。

## 2026 年对读：从绝缘板到两种方向的比较函数

**不要看到「尚未解决」就停。** Carrie Clark、Richard S. Laugesen，[*Riesz Energy Deformation Through Insulated Strips*，Constructive Approximation 刊本](https://link.springer.com/article/10.1007/s00365-026-09798-9)，2026-10-30 修订，11-06 接收，11-14 在线发表。[PDF 第 2–3 页定理 1.1、式 (1)、(2) 和脚注 1](https://link.springer.com/content/pdf/10.1007/s00365-026-09798-9.pdf#page=2)要一起看。正文仍保留未解的说法，修订脚注已经指出 Su、Sun、Xiong 用另一条路线给出了证明。**刊出的这篇是插值论文，不是被脚注引用的证明的刊本。**

把 $K$ 放在空间 $z=0$ 的平面，$z=\pm t$ 为绝缘壁，法向导数为零。用文中调整过常数的带状区域核来算最小能量 $E_K(t)$。专取 $n=2,q=1$，对紧集且 $V_1(K)<\infty$，刊本定理 1.1 给出

$$
\lim_{t\to\infty}E_K(t)=V_1(K),\qquad \liminf_{t\downarrow0}tE_K(t)\ge V_0(K).
$$

薄端若能从内部紧集逼近其对数容量（例如有内点的凸体），才按该定理写成极限等号。圆周细线连 $V_1$ 有限这关也不过。取圆片 $D$ 使 $V_1(D)=V_1(K)$。若式 (2) 问的 $E_K(t)\le E_D(t)$ 对**所有**厚度成立，则 $V_0(K)\le V_0(D)$，即 $C_0(K)\ge C_0(D)=(\pi/2)C_1(K)$。反过来只知道端点，不能排除中间交叉。

同两位作者的另一篇 [*Toward Pólya and Szegő's conjecture for logarithmic vs Newtonian capacity*，2026-09-28 v1](https://arxiv.org/abs/2609.35438v1)，[pp.2–4 猜想 1.1、1.2 与定理 1.3](https://arxiv.org/pdf/2609.35438v1#page=2)证明的是**蕴涵**。[p.9 定理 3.1](https://arxiv.org/pdf/2609.35438v1#page=9)在某一厚度能量有限时，平面情形有

$$
\frac d{dt}(t E_K(t))=\frac1{2\pi}\int_{\mathbb R^2\times(-t,t)}|\partial_z U_t|^2\,dx\,dz.
$$

这告诉人们在两曲线相交处该比什么。猜想 1.2 在归一化带内、导体同势（容许内 $1$-容量零的例外）、绝缘边界、相同指定远场及梯度渐近下，要圆片使**垂直分量**积分最小并有取等限制。[§6 pp.21–24](https://arxiv.org/pdf/2609.35438v1#page=21)在这些附加结论下用导数排除不合要求的交叉。比较势的大小本身不能代替比较导数。

### 两份不再假设垂直能量猜想的稿子

- Mengwei Su、Qiang Sun、Ge Xiong，[提交记录](https://arxiv.org/abs/2610.04811)。[10-03 v1 p.3 定理 1.1](https://arxiv.org/pdf/2610.04811v1#page=3)题名 *Sharp inequalities for the Newtonian and logarithmic capacities*，即上面刊本参考文献 [18] 的旧名；[11-03 v2 p.3 定理 1.1](https://arxiv.org/pdf/2610.04811v2#page=3)改为 *Sharp Riesz capacity inequalities and the Pólya–Szegő conjecture*。两版都已包括 $n\ge2$、$n-2<p<n$ 和任意非空紧集 $K\subset\mathbb R^n$，并非改名后才补上平面。记 $C_p=V_p^{-1/p}$（$p>0$，核为 $d^{-p}$），则 $C_p(K)\le c_{n,p}C_{n-2}(K)$，常数是单位球两容量之比。取等当且仅当含闭球 $D$ 且 $C_{n-2}(K\setminus D)=0$；非闭余集按其所有紧子集理解。半径允许为零，见 v2 p.4。取 $n=2,p=1$ 就是本题。零容量时写乘积不等式，不作比值。
- Zikang Deng，[*A Proof of a Pólya–Szegő Conjecture: A PDE Approach to Capacity Inequalities*，2611.26633v1](https://arxiv.org/abs/2611.26633v1)。编号以 2611 开头，但提交栏和稿首页都是 **2026-10-01**，不据编号作优先权判断。[p.2 定理 1.1、1.2](https://arxiv.org/pdf/2611.26633v1#page=2)分别给相邻维数和同一指数范围的不等式，球取等，未在这两条定理中分类所有等号情形。这里对读的是相邻维数的证明。两篇都不要求最终的 $K$ 光滑、凸或连通。

<details><summary>从空间核回到平面：把 v2 里的特殊函数写成正弦</summary>

取 $C_1(K)>0$。按 [Su 等 v2 pp.5–6，式 (2.4)、引理 2.4](https://arxiv.org/pdf/2610.04811v2#page=5) 把 $1/d$ 的平衡概率乘以 $C_1(K)$，其势 $U$ 在平面不超过 1。以下只看无界外域。由 [pp.7–9 引理 3.1、3.2 和式 (3.4)–(3.6)](https://arxiv.org/pdf/2610.04811v2#page=7)，反演后的一、二阶矩比较转成梯度界。在我们的参数，正规化不完全 beta 函数是 $2\arcsin\sqrt s/\pi$，故逆函数 $\phi(t)=\sin^2(\pi t/2)$。代入得到

$$
F(t)=-\log\sin(\pi t/2),\qquad |\nabla U|^2\le\frac{\sin(\pi U)}{\pi}\Delta U.
$$

自行验算 $-F'/F''=\sin(\pi t)/\pi$ 且 $F''>0$，故 $\Delta F(U)\le0$。这一步需要稿里的尖锐矩估计，不能光靠复合求导。再令 $g=V_0-U_0$，其中 $U_0$ 为对数平衡概率的势。[pp.11–12 的比较](https://arxiv.org/pdf/2610.04811v2#page=11)利用广义最小值原理得 $F(U)-g\ge0$，需处理边界例外集。远处 $U\sim C_1/|x|$、$g=\log(|x|/C_0)+o(1)$，相减剩 $\log(2C_0/(\pi C_1))\ge0$。这又是在把随距离增长的部分减掉。

</details>

<details><summary>从平面往空间：重算 Deng 的一个关键不等式</summary>

先用光滑、补集连通的导体，$c=C_0>0$。取其外部解的归一化边界通量分布 $\mu$，则 $g(b)=\int\log|b-y|\,d\mu(y)-\log c\ge0$。这是 [§2](https://arxiv.org/pdf/2611.26633v1#page=6) 的输入；在上面的椭圆可用两根分解直接验算，点跑到外部时每根的平均变成 $\log\max(1,|w_i|)$。令 $X=(x,z),z\ne0$，$R_y=|X-(y,0)|$，并记

$$
G=\int\log R_y\,d\mu-\log c,\quad S=\int R_y^{-2}\,d\mu,\quad M=\nabla G=(M_h,zS).
$$

对任意平面点 $b$，用一次算术平均不小于几何平均：

$$
J_b=\int\frac{|b-y|^2}{R_y^2}\,d\mu\ge e^{2g(b)-2G}\ge e^{-2G}.
$$

这回平均的不是原距离，而是**距离之比**。令 $a=x-b$，展开得 $J_b=1-z^2S-2a\cdot M_h+S|a|^2$，在 $a=M_h/S$ 处最小，故 $1-|M|^2/S\ge e^{-2G}$。这就是 [pp.10–12 命题 3.1，尤其 p.12 式 (3.6)](https://arxiv.org/pdf/2611.26633v1#page=10) 的二维计算。

又因三维中 $\Delta\log R_y=R_y^{-2}$，有 $\Delta G=S$。取 $H(G)=(2/\pi)\arcsin(e^{-G})$，则 $H'<0$ 且 $H''=-H'/(1-e^{-2G})$，代入刚得到的界即有 $\Delta H(G)\le0$。远处 $H(G)\sim(2c/\pi)/|X|$。从这里到容量还要用径向导数渐近、通量控制截断函数的能量及狄利克雷原理，见 [pp.16–19 式 (4.8)、§4.1 与引理 5.1](https://arxiv.org/pdf/2611.26633v1#page=16)。在三维该能量下确界是 $4\pi C_1$，不是 $C_1$ 本身。

**回到圆环。** [§§5.2–5.3 pp.19–22，特别是式 (5.9)](https://arxiv.org/pdf/2611.26633v1#page=19) 外逼近时填平有界洞。平面的 $C_0$ 不变，空间的 $C_1$ 只需不减，不能也写成等号。恰是题页开头那两张纸。另一个可核的对应是 $F(H(G))=G$；换元确实互逆，两个证明用的势、定义域和边界比较却不相同。这是公式对照，不主张两篇有直接借用关系。

</details>

## 试走、改判和复查入口

从仓库根目录运行 [potential-disk.py](../evidence/potential-disk.py)：`python -I -B -S -X utf8 research/evidence/potential-disk.py`。标准库，以下为本次复算，不是原文数据。

1. 每层 8192 个中点独立积 $dr/r$，分压为 $0.75,0.50,0.25$，$c_{16}=0.36067376$。起先想用「移远外圈看电流极限」辨大小，反算才发现得保留倒数的常数项。与[灯带支路](../revisit.md#lamp)只在相同边界下无额外通量这一点类比；没把离散步数当连续能量。
2. 圆周等分放 $N$ 个等质量点，试着删去自作用。$N=16,256,4096,65536$ 时对数和依次为 $-0.173287,-0.021661,-0.002031,-0.000169$；倒距离和为 $0.922362,1.805074,2.687617,3.570160$。用旋转只算一行，耗时随 $N$ 线性增长。由 $z^N-1$ 在 1 的导数得其余弦长之积为 $N$，第一列正是 $-(\log N)/N$。**改判**：两列都不是真正的原子能量，只是去对角的诊断；即便看到第二列增长也没排除其他分布。题页改用不重叠的高度层给所有分布下界。
3. 圆片均匀铺，中心 2、边缘 $1.273240$，改为边缘加重才等势。取半轴 $(1,1),(1.5,0.5),(1.9,0.1)$，1024 个参数角中点给 $C_0$ 都是 1，$C_1$ 依次为 $0.636620,0.593208,0.438491$，与十轮算术几何平均的差均小于 $10^{-13}$。在 $X=(0,0,1)$，对称使 $M_h=0$，配方取 $b=0$，上式 $J_0-e^{-2G}$ 为 $0,0.034990,0.133972$。这些是有限精度的抽查，非带严格误差界的积分，更没有验证任意紧集上的新定理。

**改判与限度。** 若只读 9 月预印本摘要或 11 月刊本正文，会把容量比仍列为全然未解。现改列为两份预印本给出证明，另有正式论文修订脚注指认其中一份。检索上述新旧题名、编号、作者、`transverse energy`、`capacity ratio` 及修订、撤回、更正，未核到取代这些版本的更晚证明稿或这两份证明的期刊版。已复推椭圆族、两处标量变换和二维配方；未独立核完反演矩不等式、广义边界比较、外逼近及高维等号分类。后续应另追绝缘带**每个厚度**的比较和垂直能量猜想，本次未核到它们的一般解，不能由端点定理倒推。
