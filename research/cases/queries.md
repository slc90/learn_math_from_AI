# 哪一个是随机的：发到手的牌，还是我选的问法？

每次只能翻一张，问四张中有没有红牌。[逐局重走](../../routes/queries.md)：均匀发牌时逐张翻，平均 $15/8$ 张；要求必对，最坏 4 张；若每局都准有至多 $1/3$ 的错误率，每次运行至多 2 张就够。把“无红或至少两红”当成事先保证，又只用 1 张。这里不计计算时间。以下 $D$ 指全输入必对的最优确定性最坏问数，$R$ 指逐输入成功率至少 $2/3$ 的最优随机问数硬上限，$R_0$ 指必对随机法在最差输入的期望问数。

**独立试走**：四张牌、七份难卷及[三牌选址图](../figures/queries-depth.svg)是我们的复演。运行 `python -I -B -S research/evidence/queries-check.py`，[脚本](../evidence/queries-check.py)枚举 2 至 8 张牌的所有输入和指定方案的全部抽签。四张牌按红牌数 0 至 4 的错误率分别是 $1/3,1/3,1/9,0,0$；只问一张的 16 种固定规则（含重复常值）在难卷上最多对 $4/7$。**没见红也偶尔报有**是允许双侧错误才有的便利；只担心漏报、绝不准误报时，四张要翻三张。

## 旧例里哪一步真被推翻了？

Michael Saks、Avi Wigderson，[*Probabilistic Boolean Decision Trees and the Complexity of Evaluating Game Trees*，FOCS 1986，pp.29–31，例 1.1、定理 1.5、猜想 1.6，原版扫描](https://www.math.ias.edu/~avi/PUBLICATIONS/MYPAPERS/SW86/SW86.pdf#page=2)。他们把输入分布上的平均和固定输入后随机选择问法分开。文中 $R$ 是这里的 $R_0$。看一棵满二叉树，$n=2^h$ 张不同的牌放在叶子，向上每两张合并一次，只有两个 1 才产生 0，称为 NAND。最坏必对要问完：每次合并是 $1-xy$，两边没有共享字母，所以最高项保留全部 $n$ 个字母，[次数下界](../../routes/queries.md)适用。

随机挑一边先算，一旦得 0 就不用再算另一边。设高度 $h$、输出 0 和 1 的最坏期望分别为 $u_h,v_h$。从 $u_0=v_0=1$ 起，$u_h\le2v_{h-1}$，$v_h\le u_{h-1}+v_{h-1}/2$。四张时分别至多 3 和 $11/4$。把两式合并得增长因子至多 $\lambda=(1+\sqrt{33})/4$，即 $R_0=O(n^{\log_2\lambda})$，指数约 $0.7537$。若超过最坏期望的三倍就截断猜一个，超限概率至多 $1/3$，所以也给出 $R$ 的上界。

**该树上最优，不代表所有题中差距最大。** Andris Ambainis、Kaspars Balodis、Aleksandrs Belovs、Troy Lee、Miklós Santha、Juris Smotrovs，[*Separations in Query Complexity Based on Pointer Functions*，2015-06-15 v1 → 10-26 v3](https://arxiv.org/abs/1506.04719v3)，[pp.2–3，§1.1](https://arxiv.org/pdf/1506.04719v3#page=2)，[2017 刊本](https://doi.org/10.1145/3106234)。他们构造了 $R_0$ 只及 $D$ 平方根乘若干对数因子的例子，否定的是猜想 1.6，不是定理 1.5。路线中的“全黑或至少一半红”见该稿 p.2；该页用 $9/10$ 成功率，路线的一问解按 $2/3$，不照搬常数。

## 三次方为何难降？两条估计各有反例

- Noam Nisan，*CREW PRAMs and Decision Trees*，[STOC 1989，pp.327–335](https://doi.org/10.1145/73007.73038)，[SIAM J. Comput. 20，1991-12，pp.999–1007](https://doi.org/10.1137/0220062)。原问题是并行计算时间；引入块敏感度，还得到单侧错误的二次界和双侧的三次界。期刊仅核到摘要、题录。定理 4 的编号据 Robert Beals、Harry Buhrman、Richard Cleve、Michele Mosca、Ronald de Wolf，[*Quantum Lower Bounds by Polynomials*，1998-09-30 v3，§5 pp.7–8，定义 5.1、引理 5.2–5.3](https://arxiv.org/pdf/quant-ph/9802049v3#page=7)（[2001 刊本](https://doi.org/10.1145/502090.502097)）。这里只用其中的**经典**论证，OR 的 1 证书仅一位，0 证书却要全体。路线重证 $D\le bC$、$C\le b^2$、$b\le3R$，其中 $b$ 为块敏感度，$C$ 为证书复杂度。
- 能否让 $b$ 总是比 $R$ 低一个幂次？OR 已有 $b=n,R=\lceil n/2\rceil$。那 $C$ 能否总比 $R^2$ 低一个幂次？Shalev Ben-David、Robin Kothari，[*Randomized query complexity can beat certificate complexity*，2026-09-14 v1，p.1 定理 1](https://arxiv.org/pdf/2609.15063v1#page=1)，给出差若干对数因子的反例。另一组去掉了这些因子，见下。

### 为什么要看版本而不是只搜题名

Andris Ambainis、Jānis Iraids、Martins Kokainis，[2026-09-10 v1](https://arxiv.org/pdf/2609.11664v1#page=1) 的标题与摘要还只报量子方向；[09-17 v2，p.4 定理 2.2、p.8](https://arxiv.org/pdf/2609.11664v2#page=4) 改题 *Near-Optimal Separations of Certificate Complexity from Randomized and Quantum Query Complexity*，加入本线要的经典单侧错误结论。[10-05 v3](https://arxiv.org/abs/2609.11664v3) 保留结论，改了筛选计数器：v2 见红加 3、黑减 2；[v3 §5，pp.8–11，定理 5.1、算法 1–3](https://arxiv.org/pdf/2609.11664v3#page=8) 改为红加 1，黑则以 $1/7$ 加 1、否则减 1。恰半红时上行概率 $4/7$，不足三分之一红时小于 $3/7$，方向相反。两版都不把输入牌面的分布当作已知。

**抽出能手试的下界**（[v3 §3.1，引理 3.1–3.2](https://arxiv.org/pdf/2609.11664v3#page=5)）：偶数 $m$ 行、每行 $m$ 张。某行恰有半数红，且按其红牌位置指定的其他行若干位置都黑，才算这一行通过。有任一行通过就报 1；所有牌面都有定义。全黑时要证没有通过行，每行至少得揭 $m/2+1$ 张，否则可在该行没看的地方补足半行红，其他行保持全黑。四行四列时这一步就要 12 张。

难处是怎样选附加的黑位。作者固定若干位置表，使通过者至多一个、验证一个候选只需线性次查询。用上面的抽样淘汰稀疏行，同时让候选相互比较，最后确定性复查。定理 2.2 给出充分大的偶数 $m$ 上 $C=\Theta(m^2),R=O(m)$，故 $D\ge C$ 也给出至少二次差距。**四行只示范证书，未证明小规模就有速度优势。** 未独立复核位置表存在性及淘汰的总期望。分别估计 $b,C$ 已碰到极限，不等于它们在同一题上同时让 $D$ 达到三次方。

## 2026-12：替换中间量，别再单压证书

Gatis Midrijānis，[*Exact quantum query complexity for total Boolean functions*，2004-03-27 v2，§3 pp.3–4，引理 3、定理 4 证明末段](https://arxiv.org/pdf/quant-ph/0403168v2#page=3) 中有经典界 $D\le b\deg f$，不是定理 4 标题上的最终估计。Hao Huang，[*Induced subgraphs of hypercubes and a proof of the Sensitivity Conjecture*，2019，作者稿 p.3 定理 1.4](https://arxiv.org/pdf/1907.00847#page=3)（[刊本](https://doi.org/10.4007/annals.2019.190.3.6)）给出 $\deg f\le s^2$，其中单张敏感度 $s\le b$。直接拼仍只得三次。

Robin Kothari，[*Deterministic vs. randomized query complexity*，2026-12-02 v1](https://arxiv.org/abs/2612.04325v1)，[pp.1–5，定理 1–3、引理 4](https://arxiv.org/pdf/2612.04325v1#page=1)：对最坏必问完的全函数证明 $R=\Omega(n^{0.5148})$，进而 $\deg f=O(R^{1.943})$、$D=O(R^{2.943})$。p.7 作者说明了 AI 参与发现和写作的范围。以下核对[§4 式 (15)–(22)](https://arxiv.org/pdf/2612.04325v1#page=5) 中从树形到常数的一步，配合[路线末尾](../../routes/queries.md)可走回总界。

<details><summary>不只试算一棵树：收缩为何对一切树成立？</summary>

沿路不重复问同一位。深 $j$ 的叶子权 $B^j$，总权 $W$；固定第 $i$ 位后剩 $W_i$。要证平均对数权缩小到 $1-\gamma/n$ 倍，即 $\sum_i\ln(W/W_i)\ge\gamma\ln W$。用 $-\ln t\ge1-t$，只须控制各次损失比例之和。

按各叶的权占比抽叶。到该叶的路上，若与预先指定的答案相同 $h$ 次、相反 $m$ 次，记 $L=(1-1/B)h+m$。依次固定每一位再求和，恰把该叶的权损失了 $L$ 倍（不同试验的损失相加）。故 $\sum_i(1-W_i/W)=\mathbb E L$。

令 $p=B\exp(-(1-1/B)/\gamma),q=B\exp(-1/\gamma)$。指数函数的凸性给出

$$
W\exp(-\mathbb E L/\gamma)\le W\mathbb E\exp(-L/\gamma)=\sum_{\text{叶}}p^h q^m\le1.
$$

最后一步是另造一次随机行走：按 $p,q$ 走相符或相反的枝，剩余概率提前停下。只要 $p+q\le1$，走到各叶的概率和就不超过 1。于是 $\mathbb E L\ge\gamma\ln W$，正好够。这个行走只是证明工具，不是计算答案的抽签。

脚本用正项级数取到 24 次、取倒数给负指数上界，以有理数确认 $(B,\gamma)=(1.52,0.5148)$ 与注 6 的 $(1.51930,0.514833)$ 均满足条件。后一组还给 $1+1/\gamma<2.94238$，未证明参数最优。

</details>

**未决与下一步**：全函数的 $D$ 能否总由常数倍的 $R^2$ 控住？若只想把 $b\deg f$ 两因子分别按 $R$ 的幂估计，OR 迫使第一项指数至少 1，开头的 NAND 树又迫使第二项指数至少 $1/\log_2\lambda>1$。下一步应试在**同一题的各轮限制**中数实际问过的字母，而不每轮都按全题最高次数收费。

**核查截至 2026-12-18**：英文会议扫描、期刊题录和摘要、arXiv 逐版；检索作者、题名、`2609.11664`、`2612.04325`、`evasive`、`2.943`、`shrinkage` 及勘误、撤回词。三篇 2026 稿均按预印本处理；未检出取代以上版本的发表、正式更正、撤回或补齐指数差距的后续证明。未命中不是没有后续的证明。
