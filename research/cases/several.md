# 一圈上算得出一个值，凭什么填进缺口？

一元的 $1/z$ 在去心圆盘上处处能算，仍填不上圆心。两根复数轴各给一张圆盘，只拿掉共同的原点，能否照办？[先在半径图上试](../../routes/several.md)。

## Hartogs 真的多用了什么

F. Hartogs，[*Einige Folgerungen aus der Cauchyschen Integralformel bei Funktionen mehrerer Veränderlichen*](https://publikationen.badw.de/de/003388866/003388866.pdf#page=2)，慕尼黑科学院《会议报告》卷 36，年卷 1906，扉页印 1907，pp.223–242。德文原刊 [§1，pp.225–229](https://publikationen.badw.de/de/003388866/003388866.pdf#page=4) 假定函数单值并在两块集合附近正则：一块是第一个区域的边界乘整个第二个区域，另一块是第一个区域乘第二变量某个固定值。先在有完整切片的地方连用两次柯西公式，再把双重积分展开成局部收敛幂级数。p.229 另给单重积分的论证。[§2，p.230](https://publikationen.badw.de/de/003388866/003388866.pdf#page=9) 反问若原点真是奇点，旁边的切片为何也得有奇点。

**重算特例。** 取第一变量为 $z_2$，半径 $1/2$ 的圆周；第二变量 $z_1$ 取半径 $1/2$ 的闭盘，完整切片选 $z_1=1/3$。去点双圆盘满足两项要求。反过来，在 $|z_1|<|z_2|<1$ 就找不到一片包含 $z_2=0$ 的完整圆盘；连有界的 $z_1/z_2$ 也会沿不同路径给出不同极限。这里比较的两个区域和路线里的简化证明是今天的选例。检查一个具体商，两条路就能否定连续性；要保证**所有**全纯函数都能延拓，才值得建立积分公式。

别据此判首创：[同卷勘误 p.482 第 2 条](https://publikationen.badw.de/de/003388866/003388866.pdf#page=22) 专门给 p.224 的新颖性措辞补上例外，把不可能有孤立奇点这一最简单情形排除在外。也未据此认定三角域最早出现在本文。

## 尖角留下负次幂，会不会使两个点的取值方向正交？

这是教学上的下一问，不是对 Hartogs 动机的追述。在 $H_\gamma=\{|z_1|^\gamma<|z_2|<1\}$，尖角收窄足以让某些含 $1/z_2$ 的全纯函数平方可积。把这些方向全算上，要求函数在 $w$ 等于 1 又使平方总量最小，它在 $z$ 取零恰好等价于 Bergman 核 $K_\gamma(z,w)=0$。弄清哪些域的核处处非零，是陆启铿问题；这里不考订最初提问的原句。

记 $s=z_1\overline{w_1},t=z_2\overline{w_2}$。同一个 $H_{4/3}$，[按三种切法重算](../evidence/several-kernel.md#2--同一尖角的三刀)：$s=0$ 找不到；$s=t$ 恰有一个乘积解；固定 $0<t\le2^{-16}$，在 $|s/t|<4$ 恰有两个。后两种**不是**同一道计数题。

- **2017-03-03 在线刊发。** Edholm、McNeal，[《Bergman Subspaces and Subkernels》，定理 3.8、注 3.9，pp.2668–2669](https://complex.univie.ac.at/fileadmin/user_upload/p_complex_analysis/2017_Edholm-McNealBergmanSubspacesAndSubkernelsD.pdf#page=11)。取 $s=0$ 能删去每个含第一变量正次幂的项；$\gamma>2$ 只解一次方程，$t=-1/(\gamma-1)$ 就在域内。$\gamma=2$ 时这个解落在边界。对应 [arXiv v2，2017-12-25，p.9](https://arxiv.org/pdf/1605.06223v2#page=9) 编作定理 2.27，晚于刊文上线。核对该页另给的两点：$s=-1/2,t=(3+i\sqrt7)/8$，此时 $|s|^2<|t|$，分子 $(1+t)(s^2+t)+4st$ 化为 $t^2-3t/4+1/4$，确为零。
- **2026-06-06 正式发表。** Edholm、Mathew，[《Arithmetic properties and zeros of the Bergman kernel on a class of quotient domains》](https://link.springer.com/article/10.1007/s00209-026-04059-8)，*Math. Z.* 313:43。[pp.4–6，定理 1.5、1.7、推论 1.8、§1.3.1](https://link.springer.com/content/pdf/10.1007/s00209-026-04059-8.pdf#page=4) 明说由前一种限制想到 $s=t$。既约 $m/n>1$ 时得到回文多项式 $Q_{m,n}$，根成倒数对，但要排除单位圆上的根。文内详证 $m-n=1,2$，足以否定「1 的右边有一段全无零点」；§4.3 另报告已算出差为 3、4、6 的情形，仍留差为 5 等问题。[版本记录](https://arxiv.org/abs/2505.20489v3)：[2025-05-26 v1 p.19 猜想 4.21](https://arxiv.org/pdf/2505.20489v1#page=19) 到 [2025-07-14 v2](https://arxiv.org/pdf/2505.20489v2#page=22)、[2026-05-14 v3](https://arxiv.org/pdf/2505.20489v3#page=22) 均在 p.22 改作猜想 4.20，内容仍限互素 $m>n$。
- **2026-11-05 预印本。** Deng、Fu，[《Bergman Kernel Zeros on Rational Hartogs Triangles》v1](https://arxiv.org/abs/2611.07480v1)，[p.3 定理 1.1、推论 1.2，§3](https://arxiv.org/pdf/2611.07480v1#page=3)。把两组三角权重改写成有限几何和模方的乘积再平均，证明去相位后在单位圆上严格为正。故 $Q_{m,n}$ 在去心单位盘有 $m-n$ 个根（计重数），补全有理指数。只靠回文不够：$1+x+x^2$ 两根就在单位圆上。
- **2026-11-11 另一篇预印本。** Fu，[《Bergman Kernel Zeros on Generalized Hartogs Triangles》v1](https://arxiv.org/abs/2611.15406v1)，[pp.2–3 定理 1.1、推论 1.2](https://arxiv.org/pdf/2611.15406v1#page=2)。不再按有理数分组。对每个实 $1<\gamma<2$，有 $R_\gamma>3$ 和 $t_\gamma>0$，只要 $0<t<t_\gamma$，在 $|v|<R_\gamma$ 内 $v\mapsto K_\gamma(tv,t)$ 恰有 $\lceil1/(\gamma-1)\rceil-1$ 个零点，都是单根。合并旧结果，$\gamma>0$ 时整个域的核处处非零当且仅当 $\gamma=1/j$，$j$ 为正整数。已复演局部极限与计重数论证；一般重根如何分裂见 [§3，pp.8–13](https://arxiv.org/pdf/2611.15406v1#page=8)，未逐项独验。

## 反查两处容易抄过头的话

六月刊本 [p.6](https://link.springer.com/content/pdf/10.1007/s00209-026-04059-8.pdf#page=6) 把 $s=0$ 的一次式写到所有 $\gamma>0$。但[复算式 (A)](../evidence/several-kernel.md#1--把两项模型补全) 的起始幂是 $-\lceil1/\gamma\rceil$，仅 $\gamma\ge1$ 时为 $-1$。例如 $\gamma=3/4$ 得 $K(0,t)=(1+2t)/(3\pi^2t^2(1-t)^2)$，取 $t=-1/2$ 即反例。[p.25](https://link.springer.com/content/pdf/10.1007/s00209-026-04059-8.pdf#page=25) 猜想 4.20 **之后**若把推断读作所有不等于 1 的正有理数均有零点，又会错收 $1/2$。保留猜想本身的 $m>n$ 就没有这个问题。这是独立的适用范围核对，非期刊勘误。

**2026-12-18 二刷。** 重开期刊 PDF、三篇的 arXiv 版本记录及两份 11 月原稿。按题名、编号、DOI 和 `Hartogs triangles / kernel zeros / irrational / sections`，搭配 `correction / withdrawn / erratum` 检索；未核到后两篇的新版或正式刊本，也未核到上述结论的正式更正、撤回或同问题更晚进展。没有把一般凸域、三维三角域或投影有界性算作同题。

**下一刀。** [独立改问整个乘积盘](../evidence/several-kernel.md#3--按真实半径再数一遍)，$\gamma=5/3$ 时内盘 1 根而整盘 6 根；固定无理指数时还能[找出越来越多圈](../evidence/several-kernel.md#4--无理数没有周期改比谁暂时最大)。未核见相同量词的直接先例，也未判固定 $t$ 时贴近外圈的零点总数。这里不把未查到说成公认开放问题。
