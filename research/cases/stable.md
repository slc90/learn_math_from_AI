# 同添一条直线以后相同，能把它减掉吗？

**拓扑 K 理论 · MSC [19L64](https://zbmath.org/static/msc2020.pdf#page=56) / 55R50**｜[试走](../../routes/stable.md) · [版本差异与复算](../evidence/stable-fibers.md) · 2026-12-18。只谈有限连通 CW 复形上连续、有限秩的向量丛。小例已独立试走；前沿核原稿、复算特例，不声称重证整张分类表。

## 消去在哪一步坏了？

一点上，两边都添一维后同构，比较维数就够。让点在空间里走，每处放一份线性空间，附近能连续选基，便是**向量丛**；能在全域连续选基才是**平凡丛**。记 $\mathbf1$ 为平凡线丛，$k\mathbf1$ 为其 $k$ 重直和。加法 $\oplus$ 只合并**同一底点**上的向量，绝非把两个总空间直接相乘。

**真旧例。** R. G. Swan，[Vector Bundles and Projective Modules](https://wiki.math.ntnu.no/_media/ma8107/2022h/swan_-_vector_bundles_and_projective_modules.pdf#page=6)（1962），pp.268–270，推论 5、定理 2、§4 例 1（原刊归 Kaplansky）。目标是找到有自由补却不自由的模：球面切丛的连续截面就是这样。作者另有[更正，p.1](https://www.math.uchicago.edu/~swan/VBPM-error.pdf)，涉及例 4、定理 6 的四维球论证，不是此例。

**取二维球复演。** 单位向量 $x\in S^2$ 处，$P_x=I-xx^{\mathsf T}$ 满足 $P_x^2=P_x$，像就是切平面 $x^\perp$。三个投影 $P_x e_i$ 处处张成，任取固定两个却都有失效点。它们有关系 $\sum x_iP_x e_i=0$。想去掉冗余，能否改用任意两支连续的切箭头作基？

- 不能。把球面看成两张复坐标图，交界处 $w=1/z$，切箭头的坐标满足 $v_w=-z^{-2}v_z$。若处处非零，两半球各给一张不碰零的圆盘，沿赤道读到的两圈都可缩成一点，绕数都是零。乘数却绕了负两圈。仅靠试坏几组基推不出这一点。
- 添一条法线却立刻成功：$(v,t)\mapsto v+tx$，逆是 $u\mapsto(P_xu,x\cdot u)$。于是 $TS^2\oplus\mathbf1\cong3\mathbf1$，但 $TS^2\not\cong2\mathbf1$。同构把多出来的一维送到**随点移动的**径向线，未承诺它就是右边那条固定坐标轴。若真把指定直和项送到指定项，取商就能消去。

## 要求能减，就得接受哪些相等？

F. Hirzebruch，[A Riemann-Roch theorem for differentiable manifolds](https://www.numdam.org/item/SB_1958-1960__5__129_0.pdf#page=2)，1959 年 2 月报告、[1960 年刊录](https://www.numdam.org/item/SB_1958-1960__5__129_0/)，§§1.1–1.4，pp.129–131。为微分情形的 Riemann–Roch 类比，引入形式线性组合、短正合列关系和秩分拆。此处度量给正交补，短正合列可分裂。M. F. Atiyah、F. Hirzebruch，[Vector bundles and homogeneous spaces](https://hirzebruch.mpim-bonn.mpg.de/id/eprint/87/1/27_Vector%20bundles%20and%20homogeneous%20spaces.pdf#page=2)（1961），§1.1，p.8 直接写直和关系。**时间在上面那篇 Swan 论文之前**，不把教学顺序当发现史。

1. 规定 $[E\oplus F]=[E]+[F]$，允许形式差 $[E]-[F]$，得到 Grothendieck 群，实丛记 $KO^0$、复丛记 $K^0$。任何取值于阿贝尔群的直和可加量都必须认 $[TS^2]=2[\mathbf1]$。这正是它回答不了“能否只用两支箭头”的原因。
2. 可以用一对 $(E,F)$ 记一笔差。两笔差相等，指交叉相加后再添同一项能同构。故 $[E]=[F]$ 恰指存在 $G$ 使 $E\oplus G\cong F\oplus G$。给 $G$ 再配一个补丛（Swan 推论 5），就能把共同项换成某个 $k\mathbf1$。所以群保留**秩和稳定同构类**；把 $[E]$ 换成 $[E]-\operatorname{rk}(E)[\mathbf1]$，才进一步忘去秩，叫约化类。
3. 没有丢掉一切。圆上实线丛 $M$ 用首尾变号粘成。$M\oplus M$ 的两根基沿途同转半圈就接上了，但 $M\oplus k\mathbf1$ 的粘合行列式始终为负，任何连续整架基的行列式都得过零。所以 $[M]-[\mathbf1]$ **非零而两倍为零**。这里两边并没有同一加项可消。对照 A. Hatcher，[Vector Bundles & K-Theory，§1.1、例 1.9–1.10](https://pi.math.cornell.edu/~Hatcher/VBKT/VB.pdf#page=14)。

## 反过来，给定一笔差额，有几件实物？

以下换到**复**向量丛。$\mathbb{CP}^m$ 的点是 $\mathbb C^{m+1}$ 中的一条复直线，取这条线本身作纤维就得到 $L$。从 $\mathbb{CP}^1=S^2$ 起，每次多粘一个偶维胞腔。令 $u=[L]-1$。Hatcher [命题 2.23–2.24](https://pi.math.cornell.edu/~Hatcher/VBKT/VB.pdf#page=70) 给 $K^0(\mathbb{CP}^m)=\mathbb Z[u]/(u^{m+1})$，乘法为张量积。稳定账本能算，例如 $[L^*]=(1+u)^{-1}=1-u+u^2-\cdots+(-u)^m$。**对偶并非加法的负号。**

固定约化类 $h$，数满足 $[E]-r=h$ 的秩 $r$ 同构类。分类空间把此题写成 $[X,BU(r)]\to[X,BU]$ 在 $h$ 上的原像：先给每点一个子空间，再只记连续变形类。加一条平凡复线对应 $BU(r)\to BU(r+1)$，同伦纤维是选一个单位向量的球 $S^{2r+1}$。若 $\dim_{\mathbb R}X\le 2r$，逐胞腔延拓选择及选择间的同伦都无阻碍，故在 $\mathbb{CP}^m$ 上 $r\ge m$ 时恰有一类。再低一两秩，维数保证消失，**不能由此断定一定不唯一**。

![在复射影七维空间上，秩五的四个稳定平凡类加一条平凡复线后都落在秩六的平凡类；秩六的另一类没有原像。再添一线只有秩七的平凡类。](../figures/stable-ranks.svg)

**这个图比三个数多说了什么？** 在 $\mathbb{CP}^7$ 固定 $h=0$，Hu 的计数给四类和两类；仅凭数目不能判断四类是否分流。G. Boyde、N. Taggart，[Realification of stably trivial vector bundles](https://arxiv.org/pdf/2606.26837v1#page=2)（2026-06-25 v1），定理 A 图 1、§7 末，算出加一线是零映射。原图在 2 处局部化；这里两群阶是 4、2，未丢奇数部分。故秩六那个非平凡丛**稳定平凡，却连一条平凡复线也拆不出**。见[图文奇偶差异和推导](../evidence/stable-fibers.md)。

**不再只看零类。** Y. Hu、M. Opie，[Enumerating corank 2 complex vector bundles on odd complex projective spaces](https://arxiv.org/pdf/2608.23488v1)（2026-08-24 v1），定理 A、图 1。给定 $\mathbb{CP}^{r+2}$ 上任意约化复 K 类、奇数 $r\ge3$，有秩 $r$ 代表当且仅当 $c_{r+1}(h)=c_{r+2}(h)=0$。通过以后，数目只取决于 $r\bmod24$ 及前两个陈类系数模 12。不是任给整数都能当陈类。

- 仍取 $m=7,r=5$。用 $x=c_1(L)$ 记账，$x^8=0$，总陈类对直和相乘，记 $a_i$ 为 $x^i$ 系数。$h=1-[L]$ 给 $1/(1+x)$，$x^6$ 系数 1，**没有秩五代表**。若 $h$ 来自一对 $L,L^*$ 加三条平凡线，总陈类 $1-x^2$；公式 $\gcd(4,2a_1+a_2)$ 给 **1** 类。换两对加一条平凡线，$(1-x^2)^2$ 给 **2** 类。换一对 $L^{\otimes2},(L^*)^{\otimes2}$ 加三条平凡线，$1-4x^2$ 给 **4** 类。三个非零稳定类，光列一个分解都看不出是否唯一。
- **为何落到小整数？** [§3 构造 3.1、引理 3.3](https://arxiv.org/pdf/2608.23488v1#page=8) 把同一稳定类的不同代表归到最高维胞腔的局部改粘。难处是不同粘法能否借下层的变形互相抵消。作者用 Moore–Postnikov 塔逐层求提升，再分素数算。上面三例 $a_1=0$，最后一步正可[亲手把模 4 的四个位置分组](../evidence/stable-fibers.md)，而把这四个位置从同伦论中找出来还需更深工具。

**还卡在哪？** 同稿问题 1.2、注 1.3：在 $m/2\le r<m$ 的更大范围，高阶陈类消失是否足够？非空时代表数是否总整除零类的代表数？别越过范围照搬；注中引 R. M. Switzer 1979 定理 3(c) 的 $m=5,r=2$ 反例，此处仅按新稿转述。下一步对照偶秩、余秩二的引理 3.5：它覆盖 $a_1$ 偶的存在性，并非全部计数。另有[早稿把“至多一个”写成“恰一个”的可算差异及交付滚检](../evidence/stable-fibers.md)。
