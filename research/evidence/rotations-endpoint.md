# 独立复算 · 三个角等权时，半阶够不够？

**项目内推导，不是原论文结论，不作[路线](../../routes/rotations.md)的先修。** 第 1–3 节的 $t=0$ 已作项目内交叉核对；第 4 节的正阶推广与锐性另列待审。均未经外部评审，不主张首创性，也不拿这个估计担保计算误差或逐点取样。

## 固定要查的命题

用 Hielscher–Wünsche [v3 定义 1、2](https://arxiv.org/pdf/2602.06677v3#page=3) 的参数

$$\Phi(\alpha,\beta,\gamma)=R_z(\alpha)R_y(\beta)R_z(\gamma),\qquad Wf=f\circ\Phi.$$

$G=SO(3)$ 用总质量为 1 的 Haar 测度；三个角都在 $\mathbb T=\mathbb R/(2\pi\mathbb Z)$，环面也取总质量为 1 的匀测度。**原文明示**：[v3 §3.3 定义 6、引理 8](https://arxiv.org/pdf/2602.06677v3#page=8) 给 $0\le s<1/2$ 的反例；[推论 11–12](https://arxiv.org/pdf/2602.06677v3#page=12) 的充分条件是 $s>3/4$。先尝试在推论 12 的 $t=0$ 情形把充分条件改成 $s=1/2$：

$$\|Wf\|_{L^2(\mathbb T^3)}^2\ \le C\sum_{n\ge0}(1+n(n+1))^{1/2}
\sum_{k,l=-n}^n |a_n^{kl}|^2=C\|f\|_{H^{1/2}(G)}^2.$$

$a_n^{kl}$ 为**正交归一** Wigner 基下的系数。$C$ 允许逐行变，不依赖任何截断或阶数。思路是把「靠近极点时最坏的权重」和「给定频带在小区域能堆多少」取较小值，不能沿每一层都用同一个最坏值。

## 1 · 为什么换成平权会出问题？

记 $\|h(\beta)\|_{\alpha,\gamma}$ 为固定 $\beta$ 后按两角匀测度的 $L^2$ 范数。由 $\Phi(\alpha,-\beta,\gamma)=\Phi(\alpha+\pi,\beta,\gamma+\pi)$，两种范数都只需用 $0<\beta<\pi$ 的公式：

$$\|Wf\|_2^2=\frac1\pi\int_0^\pi\|(Wf)(\beta)\|_{\alpha,\gamma}^2\,d\beta,
\qquad \|f\|_2^2=\frac12\int_0^\pi\|(Wf)(\beta)\|_{\alpha,\gamma}^2\sin\beta\,d\beta.$$

**两次校验。** 上方标记仍朝上多少？$f(R)=R_{zz}=\cos\beta$，平权平方均值 $1/2$，群上为 $1/3$。原文反例 $f=(\sin\beta)^{-1/2}$（两极置零）在群上平方积分为 $\pi/2$，平权则发散；其 $s<1/2$ 的 Sobolev 归属这里引用引理 8，不由这两个积分推出。两种测度在开区间同零集，两端可忽略；因此群上几乎处处相等的函数拉回仍几乎处处相等。

## 2 · 每个频带做两次估计

先取有限展开，$f_j$ 是 $N=2^j\le n+1<2N$ 中的全部项，$j\ge0$。角带

$$E_m=\{\beta\in(0,\pi):2^{-m-1}<\sin\beta\le 2^{-m}\},\quad M=2^m,\quad m\ge0$$

互不相交且覆盖开区间。长度 $|E_m|\le C/M$，因在 $[0,\pi/2]$ 上 $\sin\beta\ge 2\beta/\pi$，另一头对称。记 $b_{mj}$ 为第 1 步平权范数限制到 $E_m$ 后对 $Wf_j$ 的值（取平方根，**不**把带内质量重归一）。

1. **用权重。** 带内 $1\le 2M\sin\beta$，直接得 $b_{mj}\le C\sqrt M\,\|f_j\|_2$。
2. **用长度。** [v3 p.4](https://arxiv.org/pdf/2602.06677v3#page=4) 的基元是 $\sqrt{2n+1}\,e^{-ik\alpha}d_n^{kl}(\cos\beta)e^{-il\gamma}$。去掉根号后是酉矩阵元，所以 $|d_n^{kl}|\le1$。固定 $\beta$，先对 $\alpha,\gamma$ 用 Parseval，**不同 $(k,l)$ 已正交，只剩同一对内的 $n$ 要相加**。不合法的下标视作零。由 Cauchy–Schwarz，

$$\begin{aligned}
\|(Wf_j)(\beta)\|_{\alpha,\gamma}^2
&=\sum_{k,l}\left|\sum_{N\le n+1<2N} a_n^{kl}\sqrt{2n+1}\,d_n^{kl}(\cos\beta)\right|^2\\
&\le\left(\sum_{N\le n+1<2N}(2n+1)\right)
\sum_{k,l}\sum_{N\le n+1<2N}|a_n^{kl}|^2
\le 4N^2\|f_j\|_2^2.
\end{aligned}$$

乘角带长度再开根号，$b_{mj}\le C N\|f_j\|_2/\sqrt M$。于是

$$b_{mj}\le C\min(\sqrt M,N/\sqrt M)\|f_j\|_2
=C\,2^{-|j-m|/2}\underbrace{\sqrt{2^j}\,\|f_j\|_2}_{u_j}.$$

## 3 · 能不能无损地合回去？

不假定不同 $f_j$ 在角带上正交。先在每个角带内用三角不等式，再令 $w_r=2^{-|r|/2}$，$B=\sum_{r\in\mathbb Z} w_r<\infty$，用加权 Cauchy–Schwarz：

$$\|Wf\|_2^2\le C\sum_{m\ge0}\left(\sum_{j\ge0}w_{m-j}u_j\right)^2
\le CB\sum_{m,j\ge0} w_{m-j}u_j^2
\le CB^2\sum_{j\ge0}2^j\|f_j\|_2^2.$$

末式的权与 $\sqrt{1+n(n+1)}$ 在各频带上相差至多常数倍。有限和得到统一界。一般 $H^{1/2}$ 函数用频带截断逼近，拉回序列在平权 $L^2$ 中收敛；由第 1 步，平权收敛也蕴涵带 $\sin\beta$ 权的收敛，后者极限必为 $f\circ\Phi$。两种测度同零集，故平权极限正是所需拉回。

**平直先例，并非另一条已核完的证明。** 由第 1 步，平权平方积分就是群上对 $|f|^2$ 加权 $2/(\pi\sin\beta)$。映射 $R\mapsto Re_z$ 是到单位球面的下沉（两个横向转速张成球面切平面），两极的原像各是一条圆。极点附近取 $Re_z$ 的前两分量为横坐标 $x'$，则 $|x'|=\sin\beta$。Kijaczko–Sahu [定理 1.1，式 (1.7)–(1.8)](https://arxiv.org/pdf/2503.19057v1#page=2) 取 $d=3,k=2,p=2,s=1/2$、两个权参数均为 0，因 $sp=1<2$，对 $u\in C_c^1(\mathbb R^3)$ 有

$$\int_{\mathbb R^3}\frac{|u(x)|^2}{|x'|}\,dx\le C\iint\frac{|u(x)-u(y)|^2}{|x-y|^4}\,dx\,dy.$$

这说明半阶有局部几何依据；若走这条路，还须作有限分片并核查局部差商与群上谱范数的等价。上面没有用这个先例。

## 4 · 待审附算：更高目标阶数及为什么不能再省

**正阶 $t>0$。** 仍从有限展开做起。第 $n$ 层的三角频率每个分量绝对值都不超过 $n$，见 [v3 §3.2 定理 4](https://arxiv.org/pdf/2602.06677v3#page=6)。也可直接验：$z$ 轴转动在酉表示 $U_n$ 中对角元是 $e^{-ik\alpha}$；$y$ 轴转动与之共轭，矩阵元是同样频率的线性组合。注意全周期的 $\beta$ 应用这个群公式，不把 $[0,\pi]$ 上的 $d(\cos\beta)$ 擅自偶延拓。

令 $P_{\ge m}$ 取群上 $n\ge m$ 的层，$Q_{\ge m}$ 取环面上 $r=\|\xi\|_\infty\ge m$ 的频率；这里 $m$ 是整数门槛，不是角带。较低的层没有贡献，故 $Q_{\ge m}W=Q_{\ge m}WP_{\ge m}$。用第 3 步的界及投影收缩性，记 $A_n=\sum_{k,l}|a_n^{kl}|^2$：

$$\|Q_{\ge m}Wf\|_2^2\le C\sum_{n\ge m}\sqrt{1+n(n+1)}\, A_n.$$

令 $b_m=(1+m(m+1))^t$，另置 $b_{-1}=0$。乘非负的 $b_m-b_{m-1}$，对 $m\ge0$ 求和。左边每个频率恰拿到 $b_r$，右边每层恰拿到 $b_n$。又 $(1+|\xi|^2)^t\le 3^t b_r$，故 $\|Wf\|_{H^t(\mathbb T^3)}^2\le 3^t C\|f\|_{H^{t+1/2}(G)}^2$。再取截断极限，因 $H^t$ 收敛蕴涵 $L^2$ 收敛，仍是同一个 $Wf$。在 $t=0$ 只剩第 3 步原有的界，不能倒过来代替它。

**下界，$t\ge0$。** 对正整数 $N$ 取

$$g_N=N^{-1/2}\sum_{n=N}^{2N-1}D_n^{N,N},$$

其中 $D$ 已含 $\sqrt{2n+1}$，所以 $\|g_N\|_2=1$，且对固定 $r\ge0$ 有 $\|g_N\|_{H^r(G)}\asymp N^r$。两侧角的共同相位是 $e^{-iN(\alpha+\gamma)}$。中间角满足 $0<\beta<1/(4N)$ 时，由酉共轭和 $|e^{-ik\beta}-1|\le |k|\beta$ 得

$$\|U_n(R_y(\beta))-I\|_{\mathrm{op}}\le n\beta<1/2.$$

故每项去掉相位和根号后，对角元实部至少 $1/2$。把 $N$ 项同向加起来，$|Wg_N|\ge cN$。该带平权质量至少 $c'/N$，故 $\|Wg_N\|_2\ge c''\sqrt N$。两侧角的频率绝对值都是 $N$，从而 $\|Wg_N\|_{H^t}\ge c_t N^{t+1/2}$。例如 $N=1$ 时 $Wg_1=\sqrt3\,e^{-i(\alpha+\gamma)}(1+\cos\beta)/2$，平权平方均值为 $9/8$，群上为 1。

所以若 $H^{t+s}(G)\to H^t(\mathbb T^3)$ 对有限展开有统一界（$s,t\ge0$），必须 $s\ge1/2$。这是一列光滑输入的**范数比**检验，不等同于引理 8 构造一张拉回后平方不可积的表。这里没有证明 v1 引理 9 的级数猜想、求最佳常数或审查整套数值算法。

**用 $N=1$ 查符号。** 环面合成固定用正指数 $e^{i(k\alpha+j\beta+l\gamma)}$，配 [v3 pp.6–7 式 (3) 及证明末行](https://arxiv.org/pdf/2602.06677v3#page=6) 的 $\hat f_n^{-k,-l}$。若改用 [pp.12–13 推论 11 证明、式 (6)](https://arxiv.org/pdf/2602.06677v3#page=12) 所写负指数，须同时把三个频率反号。否则上例在 $(\alpha,\beta,\gamma)=(\pi/2,\pi/2,0)$ 会把 $-i\sqrt3/2$ 读成 $+i\sqrt3/2$。平方范数看不出这件事。[刊方网页版](https://www.sciencedirect.com/science/article/pii/S1063520326000552) 的 §3.2 展开末行、推论 1 证明也分别显示正、负号；定义 3 的系数空间显示为 $h^1$，但内积的权指数仍为 $s$，此处按权及 v3 定义 6 读。不推断排印原因或程序实现有误。[版本与发表记录](../cases/rotations.md)
