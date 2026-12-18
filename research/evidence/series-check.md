# 核验簿：末笔能补多少，哪种「相邻」有用？

[回到圆周卡](../cases/series.md) · [试走](../../routes/series.md) · 2026-12-18 核对。先看[文本](#sources)、[停点](#bounds)，后两节 [深度](#depth)、[预算](#budget) 才需要积分、递推和极限。末附[版本边界](#versions)。

<a name="sources"></a>

## 一、定位到说话的人

**直接核对的译本。** Jyeṣṭhadeva，*Gaṇita-yukti-bhāṣā*，卷 I *Mathematics*。马拉雅拉姆语正文由 K. V. Sarma 校订、英译；K. Ramasubramanian、M. D. Srinivas、M. S. Sriram 另作说明。[Hindustan Book Agency 版权年 2008，电子版日期 2009-01-01，分部目录](https://link.springer.com/book/10.1007/978-93-86279-36-1)；[大学站所载卷一，以下均为书上印页](https://www.ms.uky.edu/~sohum/ma330/files/chennai_talks/Ganitayuktibhasa%20Vol%20I%20Sarma_Ramasubramanian_Srinivas_Sriram%20%282008%29.pdf)。导言 p. xxxiii 把成书放在约 1530 年。此处用英译部第六章 pp.45–82，不把另起的现代说明部同名第六章 pp.179–207 归给原作者。

| 英译落点 | 译文可支持 | 为了复算另做了什么 |
| --- | --- | --- |
| §6.5 pp.67–68；§6.7 pp.70–72 | 先算八分之一圆周，余项很小时可停；换用四倍直径，并提及修正。另一法用六边形，后续逐次除三 | 除回四倍直径，设直径为 1。万分之一的目标与「左稿项数」不是原书预算 |
| §6.8 pp.72–74 | 保留两份，比较相邻停点；同一办法应普遍适用。两除数不可能永远同为中间奇数的两倍，改取左右各差二。用 *sthaulya* 检查偏差 | 用 $q=9$ 复演，取「两修正之和减去中间项」为有符号的偏差。只对一对硬凑平分是教学反例，不是原作者的结论 |
| §6.8 pp.74–80，尤 p.77 | 要对未知的数通分，讨论正负和位次；加整一反在高一位留下差；再试给除数加上四除以它自身，p.78 引诗，p.80 比较第五次幂和一次项 | 以 $2q\pm2+c$ 通分重写。把两个调整量都视作近似 $2/q$ 是今人的简写，不能当作原书符号或原作者用极限的证据 |
| §§6.9–6.10 pp.80–82 | 用误差另组求圆周的办法；末尾引另一条更精细修正的诗 | 下一偶数的一半就是 $n$，乘数 $A=n^2+1$，除数为 $n(4A+1)$。若漏掉乘数中的加一并连带改除数，只会退回第二式；这是校读算术，不据此猜手稿异文 |

**归属有一段距离。** [V. N. Krishnachandran，§§2–4，尤其 pp.7–9](https://arxiv.org/pdf/2405.11134#page=7) 叙述后世归属，转录《Yuktidīpikā-Laghuvivṛtti》第二章第 271–274、295–296 诗及英译。与 Sarma pp.78、82 对读：前者以整个偶数的平方加一作除数，后者是**半个偶数**的平方加一作乘数。第一式是论证中的起步项，不能把它也列成这里独立引出的同等口诀。此项比对依赖英译、转引，不是独立校勘梵语或马拉雅拉姆语，更不是读到 Mādhava 亲笔。不能由数学等价推出传播史。

<a name="bounds"></a>

## 二、固定修正规则，换停点

以下为现代核算。$n\ge1$ 是保留项数，$p=2n$ 是紧跟最后一个分母的偶数，$q=p+1$ 是下一项分母。令 $S_n=\sum_{j=0}^{n-1}(-1)^j/(2j+1)$。把有限等比恒等式

$$
\frac1{1+x^2}=\sum_{j=0}^{n-1}(-x^2)^j+\frac{(-1)^nx^{2n}}{1+x^2}
$$

在 $0$ 到 $1$ 上积分，左端是 $\arctan 1=\pi/4$。右端为 $S_n+(-1)^n R(p)$，其中 $R(p)=\int_0^1 x^p/(1+x^2)\,dx$ 在 $0$ 与 $1/(p+1)$ 之间。两段余量 $R(p)+R(p+2)=1/q$，这就是两稿若都精确时非满足不可的关系。此推导说明目标和极限，不替代原书从圆弧出发的论证。

记深度 $k$ 的修正为 $f_k(p)$，即卡片的 $F(n)$；$C_{n,k}=S_n+(-1)^n f_k(p)$，还没乘回 4。令 $D_{n,k}=f_k(p)+f_k(p+2)-1/q$。直接通分：

| $k$ | $f_k(p)$ | $D_{n,k}$ |
| ---: | --- | --- |
| 0 | $0$ | $-1/q$ |
| 1 | $1/(2p)$ | $1/[q(q^2-1)]$ |
| 2 | $p/[2(p^2+1)]$ | $-4/[q(q^4+4)]$ |
| 3 | $(p^2+4)/[2p(p^2+5)]$ | $36/[q p(p^2+5)(p+2)((p+2)^2+5)]$ |

每行右侧符号固定、绝对值递减，且中列趋零。由 $C_{n,k}-C_{n+1,k}=(-1)^nD_{n,k}$，连续两张的闭区间逐次嵌套，且包含极限。后两步都严格缩进，故极限不落在原端点。只要算上表的绝对值再乘 4，就能给当前稿的圆周误差上界，不必真的再做整份下一稿。

**核读时遇到的错位。** [Krishnachandran §7.1，p.19](https://arxiv.org/pdf/2405.11134#page=19) 的 $I(p)$ 里，字母 $p$ 是两次修正之间的奇数，即本页 $q$，不是本页 $p$。他在 [§7.4 p.22，表 3 后第 2 条](https://arxiv.org/pdf/2405.11134#page=22) 印成分母次数 $2k-1$，但同页 $k=1$ 一行已经是三次。按表内编号和上面通分，次数应为 $2k+1$。这只是本页核出的不一致，未见正式勘误，不能由此否掉前三条具体式子。

<a name="depth"></a>

## 三、固定停点，换修正深度

只看前两式，把 $2p$ 改作 $2p+4/(2p)$，即 $f_2=\frac12/(p+1^2/p)$。若里面那层 $p$ 再换成 $p+2^2/p$，就恰好得到 $f_3$。从这里试 $3^2,4^2,\ldots$ 是**另立的一般规则**，有限三个样本并不强迫这种延拓。

从 $P_0=0,P_1=1/2$ 及 $Q_0=1,Q_1=p$ 开始，两列都按 $Y_{j+1}=pY_j+j^2Y_{j-1}$ 递推。通分即得嵌套 $k$ 层的值 $f_k=P_k/Q_k$。为何多添一层会跑到余量的另一侧？可直接检查 [Sulaiman v1.2 §4 引理 1](https://nihalsulaiman.com/downloads/science/n-prime/Madhava-Corrections-Paper-v1.2.pdf#page=3) 的局部证明，不必假定无限连分数收敛：

令 $u=(1-x^2)/(1+x^2)$，$I_j=\int_0^1 x^pu^j/(1+x^2)\,dx>0$。对 $x^p\cdot xu^j/(1+x^2)$ 求导再积分，右端点在 $j=0$ 时给 $1/2$，其余给 0；左端点为零。故

$$
p I_0+I_1=1/2,\qquad p I_j=j I_{j-1}-(j+1)I_{j+1}\quad(j\ge1).
$$

所以 $Q_kR-P_k=(-1)^k k!I_k$，两边初值与递推完全相同。正性给出夹逼。又将递推代入 $P_{k+1}Q_k-P_kQ_{k+1}$，每步乘 $-k^2$，起点 $1/2$。因此相邻层的距离

$$
G_k=|f_{k+1}-f_k|=\frac{(k!)^2}{2Q_kQ_{k+1}},\qquad
G_k-G_{k+1}< |R-f_k|<G_k.
$$

下界来自 $f_{k+2}$ 在 $f_k$ 同侧且更近：$G_{k+1}/G_k=(k+1)^2 Q_k/Q_{k+2}<1$。**回到原来的四项第三式**，圆周绝对误差严格在 $1/46805$ 与 $1/38341$ 之间。这是误差大小的双边界，不是圆周本身的区间。固定 $k$ 时，双边界之差除以上界，正是上面的比值，至多 $(k+1)^2/p^2$。这是对近期刊页所说相对宽度量级的独立检查，不冒认复原了该文的每个定义。

**再接回两张纸。** 由 $Q_k$ 首一、次数 $k$ 及上式，固定 $k$、$p\to\infty$ 时 $R-f_k\sim(-1)^k(k!)^2/(2p^{2k+1})$。把 $D_{n,k}$ 写成两次余量误差之和的相反数，可知其分母通到 $q Q_k(p)Q_k(p+2)$ 后分子必是常数：分母次数恰为 $2k+1$，分子若还含正次项，就不可能消得这么快。比较首项得

$$
D_{n,k}=\frac{(-1)^{k+1}(k!)^2}{q Q_k(p)Q_k(p+2)}.
$$

这复核了 [v1.2 §3 命题 2](https://nihalsulaiman.com/downloads/science/n-prime/Madhava-Corrections-Paper-v1.2.pdf#page=2) 的关键一步：该处采用 $2Q_k$ 和相反的差，故分子多出因子 4 且反号，§4 又改用首一分母。也能看出一个有限度的唯一性：若另一个分子次数至多 $k-1$、分母次数至多 $k$ 的有理式也使相邻偏差为 $o(p^{-2k})$，两式之差 $h$ 满足 $h(p)+h(p+2)=o(p^{-2k})$。非零有理式的两项首项同号同阶，而通分的分母次数至多 $2k$，矛盾。这里 $k\ge1$，只谈无穷远的消去阶，不保证小 $n$ 处处最优。

<a name="budget"></a>

## 四、七步预算能说明什么

**我们的离线试走，非原作者代码。** 原想取 $4|D_{n,k}|$ 最小者，随即发现排上界不能排真误差。改用 $(9,7),(9,8)$ 两个额外结果作裁判，它们夹住 $\pi$，不计入参赛算法的成本。对每个候选求它到这段区间的最小、最大距离；第一名的最大距离小于所有对手的最小距离才算胜。以下 Python 标准库代码用精确分数，`C` 已乘回 4，`D` 没有。已运行；首个 $n$ 检查的是保证宽度，不是与浮点常数对答案。

```python
from fractions import Fraction as R
from math import factorial

def F(n,k):
    if k == 0: return R(0)
    z = R(2*n)
    for j in range(k-1,0,-1): z = 2*n + j*j/z
    return 1/(2*z)

def Q(p,k):
    a,b = 0,1
    for j in range(k): a,b = b,p*b+j*j*a
    return b

def C(n,k):
    s = sum(R((-1)**j,2*j+1) for j in range(n))
    return 4*(s+(-1)**n*F(n,k))

def D(n,k): return F(n,k)+F(n+1,k)-R(1,2*n+1)

for n in range(1,21):
    for k in range(15):
        assert D(n,k)==R((-1)**(k+1)*factorial(k)**2,
                         (2*n+1)*Q(2*n,k)*Q(2*n+2,k))
print(C(11,11))
for k in range(4):
    print(k,C(4,k),C(5,k),D(4,k),
          next(n for n in range(1,20001) if 4*abs(D(n,k))<=R(1,10000)))
lo,hi = sorted([C(9,7),C(9,8)])
for w in (1,2):
    row = []
    for k in range(7):
        for n in range(1,8-w*k):
            x = C(n,k)
            row.append((max(0,x-hi,lo-x),max(hi-x,x-lo),n,k))
    row.sort()
    assert row[0][1] < row[1][0]
    print(w,len(row),row[0][2:],row[1][2:])
```

- $k=0,1,2,3$ 的门槛依次是 $20000,17,5,4$。共 300 对 $(n,k)$ 通过恒等式数值检查，普遍性靠上节论证。
- $n+k\le7$ 有 28 个候选，$(4,3)$ 胜，最接近的对手是 $(3,4)$；$n+2k\le7$ 有 16 个，$(3,2)$ 胜，对手是 $(5,1)$。权重是假设，未实测耗时。
- 另算 $4 C_{11,11}=3781715948011520/1203757572990973$，与 [Pouvreau §5，PDF p.7](https://arxiv.org/pdf/2207.01854#page=7) 所列 $4w_{2,1}^{(10)}$ **精确相等**。他从第 0 项数起，连分数的零阶也已经有一层；取参数 $(2,1)$，他的两下标都加一才是这里的 $n,k$。

<details><summary>继续追问：固定比例下的指数率，能否不靠拟合？（本页推演，待交叉审阅）</summary>

[Sulaiman §5 猜想 2 和有条件的推论 2](https://nihalsulaiman.com/downloads/science/n-prime/Madhava-Corrections-Paper-v1.2.pdf#page=4) 取 $p=\lambda k$，固定 $\lambda>0$，让 $k\to\infty$。上节固定 $k$ 的等价式此时不能照搬：界中的 $(k+1)^2/p^2$ 不再趋零。以下是依据上节递推另外做的检查，不是文章已有证明或首创声明。

1. 下界与上界的比是 $p Q_{k+1}/Q_{k+2}\ge 1/(1+(k+1)^2/p^2)$，固定比例时远离零。取对数再除以 $k$，真误差与 $G_k$ 的差别消失。
2. 令 $h_j=Q_j/(kQ_{j-1})$、$t_j=(j-1)/k$，则 $h_1=\lambda$，$h_j=\lambda+t_j^2/h_{j-1}$。若暂时固定 $t$，正不动点是 $r(t)=(\lambda+\sqrt{\lambda^2+4t^2})/2$。对 $s\ge\log\lambda$，函数 $s\mapsto\log(\lambda+t^2e^{-s})$ 的导数绝对值至多 $1/(1+\lambda^2)<1$（$0\le t\le1$）。而 $\log r$ 在这段上导数有界。因此每步对数误差至多是上一步误差加 $O_\lambda(1/k)$ 后再乘一个固定小于一的数。从零误差出发，求等比和得 $\log h_j=\log r(t_j)+O_\lambda(1/k)$，一直到 $j=k+1$。
3. 将 $Q_k=k^k\prod_{j=1}^k h_j$ 代回 $G_k$，用黎曼和与 $\log k!=k\log k-k+O(\log k)$。额外的 $\log(Q_{k+1}/Q_k)$ 只有 $O_\lambda(\log k)$。于是

$$
\lim_{k\to\infty}-\frac{\log|R(\lambda k)-f_k(\lambda k)|}{k}
=2\int_0^1\log\frac{r(t)}{t}\,dt
=2\operatorname{arsinh}(\lambda/2)+\lambda\operatorname{arsinh}(2/\lambda)=:\Phi(\lambda).
$$

最后一步用 $\log(r(t)/t)=\operatorname{arsinh}(\lambda/(2t))$ 分部积分，零端的 $t\log(1/t)$ 消失。这里 $R$ 的积分对实数 $p>0$ 也有意义，圆周截断只用偶整数。若整数停点满足 $2n/k\to\lambda>0$，逐次令 $\lambda_k=2n/k$；在 $[\lambda/2,2\lambda]$ 上收缩率、导数界与夹逼常数可统一，故由连续性仍得 $\Phi(\lambda)$。并不要求 $\lambda k$ 总是偶整数。

4. 单位成本 $N=n+k$、$p=2n$，固定比例的每步指数率为 $2\Phi(\lambda)/(\lambda+2)$。求导后符号与 $\operatorname{arsinh}(2/\lambda)-\operatorname{arsinh}(\lambda/2)$ 相同，所以在 $\lambda=2$ 即 $n=k$ 最大。对角线对应每增加一对步骤的误差**几何平均因子** $(\sqrt2-1)^4\approx0.02943725$。这与 Pouvreau p.8 提出的数值吻合，**不能**把开根极限当作相邻误差的比值极限，更不能从 $(2,1)$ 推到他全部参数。

这条推演只处理固定正比例的对数主项。它没有给出预印本猜想 3 的精细常数和次项，也没有对比例跑向 0 或无穷的情形做一致估计。要判每个整数预算的胜者，下一步应直接比较 $|C_{n,k}-\pi/4|$ 和 $|C_{n+1,k-1}-\pi/4|$，而非把 $n=k$ 直接取整。

</details>

<a name="versions"></a>

## 五、到 2026-12-18 查了哪些版本

- David Pouvreau（D. Tournès、G. Patry 参与），[*Les séries congruo-harmoniques alternées, Partie 2 – Accélérations de convergence*](https://arxiv.org/pdf/2207.01854)，*Quadrature* 124 (2022), 15–24；[arXiv 条目日期 2022-07-05](https://arxiv.org/abs/2207.01854)。核 PDF pp.1–2、7–8，第 5 节的普适速率标为猜想，勿把同页定理 5 的范围估计当成精确值。未逐版比较期刊排印本。
- V. N. Krishnachandran，[*On Mādhava and his correction terms for the Mādhava-Leibniz series for π*](https://arxiv.org/abs/2405.11134)，条目只列 v1（2024-05-18），核 §§3–4、7。未在条目看到期刊号、撤回或正式勘误；上面的次数问题保留为独立校读。
- N. V. Sulaiman，[*Mādhava’s correction terms at every depth: a rate function, the optimal split, and Lagrange’s continued fraction*，作者 PDF](https://nihalsulaiman.com/downloads/science/n-prime/Madhava-Corrections-Paper-v1.2.pdf)，[DataCite 记录](https://api.datacite.org/dois/10.5281/zenodo.24982373) 与[作者页](https://nihalsulaiman.com/n-prime/kerala/) 对应 v1.2、2026-12-08，[版本 DOI](https://doi.org/10.5281/zenodo.24982373)。核 §§2–5、7–8。§4 定理 1 把两列交错取出的值与另一连分数逐项相等联系起来；据作者自述 v1.0 只验到有限项，v1.1 增补证明。[项目自查页](https://nihalsulaiman.com/n-prime/verification/) 日期 12-07，列 v1.1，不当作 v1.2 外部评审。未逐稿核差异，未取得项目 `nihalunfc/nprime` 的 `docs/paper/kerala` 固定提交，不以活动分支或作者测试作证明。§5 的测试 T3 在 $p=0.37$ 未过阈值，不是对偶整数停点的反例。§8 把每个预算的最佳选择说得比 §5 的有条件渐近论证更强，故本页保留有限检验与上述限定推演，不照录为普遍结论。
- Ram Ji Pandey、Ashok Kumar Pandey，[*Mādhava’s Correction Terms for π: Asymptotically Tight Error Bounds, the Kerala Inaccuracy Criterion and Arctangent Remainder Approximations*](https://www.journalacri.com/index.php/ACRI/article/view/2330)，*Archives of Current Research International* 26(12), 225–243，[DOI](https://doi.org/10.9734/acri/2026/v26i122330)。刊页标 2026-12-14。只读到刊页与摘要，正文、审阅记录未能取得。摘要还谈带参数的反正切余量；本页只独立核 $x=1$ 的量级和次数受限的唯一性，不代证其他参数下的比较。

检索覆盖英、法文题名与关键词 `Madhava correction terms`、`Kerala inaccuracy`、`continued fraction error bounds`、`séries congruo-harmoniques alternées`，复看出版页、arXiv、项目作者页和 DOI 记录。上述可读页面未见改变所用公式的后续撤回或更正；两篇十二月材料不是同一作品的新旧稿。未穷尽印度本地期刊、非数字化手稿或其他名称下的渐近分析，不据此判优先权或宣告某问至今无人解决。
