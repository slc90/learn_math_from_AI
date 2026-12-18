# 算出来总不为负，就一定可以配成平方和吗？

对 $m_a=x^4y^2+x^2y^4+1-a x^2y^2$，若 $a=3$，只要固定 $y$，总能配成两个平方。可即使不限项数，也不能用一套关于 $x,y$ 的多项式配方。允许分母就变了，**允许哪种分母**还会再改一次答案。[由 $x^4-2x^2+1=0$ 试走](../../routes/polynomials.md)。

## 两件容易混淆的史实

- David Hilbert，[*Über die Darstellung definiter Formen als Summe von Formenquadraten*，1888，德文集本卷 II，第 10 篇，pp.154–161](https://libarch.nmu.org.ua/bitstream/handle/GenofondUA/7798/461211078f0e8b1cbaafdd077002f60f.pdf?isAllowed=y&sequence=1#page=162)（[原刊卷 32，pp.342–350](https://gdz.sub.uni-goettingen.de/id/PPN235181684_0032?tify=%7B%22pages%22%3A%5B356%2C357%5D%2C%22view%22%3A%22info%22%7D)）。开头的 *definit* 要求正值并且判别式不为零。他明说平方和能让性质一目了然；列出二次式和二元齐次式的已知方法，进而处理三元四次与界外反例。不要把有零点的 Motzkin 式说成他亲自试过的例子。
- Hilbert，[*Mathematical Problems*，1900，Mary Winston Newson 英译 1902，第 17 题，电子本 pp.29–30](https://www.gutenberg.org/cache/epub/71655/pg71655-images.html)。这里定义已允许零；问能否表成两个平方和的**商**，并说明三元齐次情形他已有肯定解，另问系数可取在哪个域。若 $f=A/B$ 且分子分母皆平方和，则 $B^2 f=AB$ 也是平方和，故与有理函数平方和的问法相通。本文只取实系数。Emil Artin，[《Über die Zerlegung definiter Funktionen in Quadrate》，1927-12，pp.100–115](https://doi.org/10.1007/BF02952513)给出一般肯定解；原刊只核到题录和对第 17 题的引用，定理内容与下篇 §1 对读，未复核 Artin 全证。

## 同例复演：为什么在两种许可中间再加一级？

记 $M_a=x^4y^2+x^2y^4+z^6-a x^2y^2z^2$。$M_3$ 是 Motzkin 式；名字与式子按下篇式 (1.1)、文献 27（T. S. Motzkin，*The Arithmetic-Geometric Inequality*，1967）核，未取得该章原文。以下代入、乘法与首尾比较是教学复演，不推测原作者试错次序。

1. **要非负**：三项做一次算术–几何平均即得，试 $(1,1,1)$ 排掉 $a>3$。若只问符号，至此为止。
2. **要多项式平方和（SOS）**：令 $z=1$。逐行固定 $y$ 可用两平方，但系数含绝对值和根式。用两根坐标轴把总次数至多三的十个候选单项式删到四个，比较 $x^2y^2$ 一项，排除所有 $a>0$。
3. **要有理函数平方和**：在 $M_3$ 上，乘 $x^2+y^2$ 后配成三个平方，再乘一次得六平方；已足够，未声称是最少项数。若只许 $M_a^k$ 作分母，清分母变成问哪一个奇次幂为 SOS。$M_3$ 无一成功，$M_1$ 却在立方成功。原式能否配方、每个固定次数能否配方、是否存在成功的次数，是三道不同的问题。

**可重跑**：[离线系数校验](../evidence/polynomials-check.py)，在仓库根运行 `python -I -B -S research/evidence/polynomials-check.py`。同时核了路线的三平方公式与下篇 §6 的立方恒等式，不做浮点采样。后者有 16 个带权平方，权分别为 $3/2$（9 项）、1（3 项）、$a$（3 项）、$15-13a^3$（1 项）。两边乘 2 后在四个不定元 $x,y,z,a$ 上逐项比，合并后 20 个非零单项式完全相同。故 $0\le a\le\sqrt[3]{15/13}$ 得到真证书；超过上界只是这个证书不够，不能由一个负权断言没有别的写法。

## 刊本还在问，别急着写成未决

Grigoriy Blekherman、Khazhgali Kozhasov、Bruce Reznick，*On odd powers of nonnegative polynomials that are not sums of squares*（下称 BKR），[2024-07-31 v1，§3.4 定理 33](https://arxiv.org/pdf/2407.21779v1#page=14)、[§6 pp.22–23，定理 47 及其后的问题](https://arxiv.org/pdf/2407.21779v1#page=22) → [2026-04-27 在线刊本，Forum of Mathematics, Sigma 14 e65，定理 3.17、6.3](https://doi.org/10.1017/fms.2026.10221)。两版都证明 $M_3$ 的一切正奇次幂都不是 SOS，称为 *stubborn*。刊本引理 3.16 用到 $\pm1$ 两个重根；[路线](../../routes/polynomials.md)改成比较两条切片的首项和常数项，不需先学 Newton 多面体。

- 两版都记 $M_a^{2k+1}$ 为 SOS 的范围为 $(-\infty,c_k]$，$0=c_0\le c_1\le\cdots<3$，并问极限是否为 3。刊本 §6 另问是否**每步**严格增加，并注明新稿已处理猜想 6.1。文末转述的 $c_1\approx2.56548,c_2\approx2.88905$ 仅为实验值，本文不用来证明严格性。
- Lorenzo Baldi、Grigoriy Blekherman、Khazhgali Kozhasov、Daniel Plaumann、Bruce Reznick、Rainer Sinn，[*Stubborn Polynomials*，2026-02-01 v1，p.2 定理 1.2](https://arxiv.org/pdf/2602.01191v1#page=2)，[§6 pp.19–22，定义 6.3、定理 6.4、6.6](https://arxiv.org/pdf/2602.01191v1#page=19)，[第一作者仍列为预印本](https://lorenzobaldi.github.io/pub/)。须补全摘要省略的前提：**已经非负、不是 SOS 的三元六次齐次式**。旧充分条件覆盖实零点加权计数为 10 的情形；现在给出恰当门槛 9。少于 9 时，作者通过逐次吹起处理退化零点，再在弱 del Pezzo 曲面对应的模型上用严格正性定理。至少 9 时，限制到合适的三次曲线，在曲线的坐标环里排除奇次幂 SOS；全局恒等式若存在，取模后必成立。一般证明未独立复核。
- **本地合读推论，不是另引一条原文定理**：按该稿 p.20 式 (6) 计算，$0<a<3$ 只有两个实射影零点，各计 3，合计 6；$a=3$ 另有四点，合计 10。只对 $0<a<3$ 的非平方和情形用定理 6.4；$a\le0$ 则逐项已是平方。任给 $b<3$，取 $\max(b,0)<a<3$，某一级 $c_j\ge a$，故 $k\ge j$ 时 $3>c_k\ge a>b$。所以 $\lim c_k=3$。该结论依赖预印本，逐次替换与极限推导见[路线后半](../../routes/polynomials.md)。不能从极限排除中途平台；目前应追的是严格性，不是把两个问题一并列为未解。

  校读时还注意到 [Baldi 等 v1，p.20 下端](https://arxiv.org/pdf/2602.01191v1#page=20) 写 $X=Z$、$L=M=\omega_{\bar Z}$；与前文的反典范模型及 [Scheiderer 定理 4.1 和推论 4.2](https://www.math.uni-konstanz.de/~scheider/preprints/ppss.pdf#page=9) 对截面与充沛性的要求对读，疑应以 $\bar Z$ 和 $\omega_{\bar Z}^{-1}$ 代入。这是校读疑点，未见正式勘误；上段以原稿定理的陈述成立为条件。

**下一小步**：若要检验某一级，把所有 $3(2k+1)$ 次三元单项式排成向量 $v$，比较 $v^T G v=M_a^{2k+1}$ 的系数，并要求实对称矩阵 $G$ 半正定。因为 $G=B^TB$ 正好把右边写成 $Bv$ 各项的平方和。$k=0,1,2$ 的向量长度已经是 10、55、136。要排除本级，浮点求解器报失败不够；可找一条所有平方都会满足、候选式却违反的线性不等式。反过来，要确认本级成功，每个已知平方的系数列记为 $b$、权为 $w$，累加 $wbb^T$ 就得到所需的矩阵。先试 $k=1,a=1$，再谈未知阈值。

## 同为三元六次，再加凸性会怎样？

先用原式试边界。所有 $M_a$ 在 $(1,0,0),(0,1,0)$ 都为零，中点却取 $1/32>0$，所以**全部不凸**，连 $M_0$ 这个 SOS 也不例外。凸性要求任意弦上函数值不高于两端的线性插值；对偶次齐次式，比较一对相反点就知凸必非负。

Bachir El Khadir，[*On Sum of Squares Representation of Convex Forms and Generalized Cauchy-Schwarz Inequalities*，2019-09-17 v1，§6 pp.18–19](https://arxiv.org/pdf/1909.07546v1#page=18)，[2020-06-23 在线刊本](https://doi.org/10.1137/19M1287584)：从四元四次迁到三元六次，实点估计够用，复点那条不等式的最优常数却大于 1，只能作有条件推论。Yan Mao、Jie Wang，[*Every Convex Ternary Sextic Is a Sum of Squares*，2026-12-11 v1，p.2 定理 1.1](https://arxiv.org/pdf/2612.18636v1#page=2) 报告无条件肯定解：从分离非 SOS 的线性泛函出发，扰动出九个实点来导出矛盾。不是证明所有非负式都行，也不是证明 Hessian 本身具有平方分解。此支仅核到定理及证明思路，不当作上面极限推论的依据。

**检索截至 2026-12-18**：查德文集本、英文原译、Springer、Cambridge、SIAM、arXiv 标号与作者页；按题名、`stubborn polynomials`、`Motzkin`、`2.56548`、`strictly increasing`、`convex ternary sextic` 和勘误撤回词追查。未检出 Baldi 等或 Mao–Wang 更新版、刊本、正式勘误、撤回，亦未检出阈值逐步严格性的证明或反例；此为检索边界，不作无后续的保证。
