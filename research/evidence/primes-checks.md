# 十格的复算页：平移、权重与两种截止线

[问题卡](../cases/primes.md) · [先自己划](../../routes/primes.md) · 2026-12-18。以下小数表和推导为复演；论文没有用这六行。

## 一、同样的两格，换一种计分

对 $b=0,\ldots,29$，数 $1\le s\le H$ 中与 30 互素的 $b+s$。十格时，漏 2、3、4 格的起点依次有 12、16、2 个。十三格时只有 $b=23$ 仍只漏两格。手算可用一轮互素数间距 $6,4,2,4,2,4,6,2$：只含一个互素数的窗口最长等于它两旁间距之和减一，最多九格。

固定 $b=23,H=10$。两格 $A=29+30t,B=31+30t$ 相差 2，11 或 17 都不可能同时划到两格。要求 $11\mid A,17\mid B$ 就是 $t\equiv6\pmod{11},t\equiv12\pmod{17}$，合为 $182\pmod{187}$；反过来得 $3\pmod{187}$。两种情形穷尽，直接数一轮复核。若新素数都大于格数，给 $k$ 格各预分一个不同素数，要记的周期是这些素数的积；这限制**保证**，不说明首解一定大。

只把 11、17 当辅助素数。记 $U$ 为两格中未被它们划掉的格数（所以 91 也算漏）。命中 11 得 11 分，命中 17 得 17 分，可累加，记单格分为 $f$。让 $W=(f(A)+f(B)-2)^2$：减 2 从何来，见下。

| $t$ | $A,B$ | $U$ | $W$ |
|---:|---:|---:|---:|
| 1 | 59, 61 | 2 | 4 |
| 2 | 89, 91 | 2 | 4 |
| 3 | 119, 121 | 0 | 676 |
| 4 | 149, 151 | 2 | 4 |
| 5 | 179, 181 | 2 | 4 |
| 6 | 209, 211 | 1 | 81 |

等权平均 $9/6$，换成 $\sum WU/\sum W=113/773<1$。若每行都漏，分子至少等于分母，矛盾。若只许前两行，怎么调非负权也没用。六行当然直接看更快；做这张表是为了拆出大范围证明必须估的两个和。

**为什么这样算。** 对一格 $m$，令 $\psi_p(m)$ 在 $p\mid m$ 时为 $-1$，否则为 $1/(p-1)$。完整周期内均值为零。取 $F(m)=1-5\psi_{11}(m)-8\psi_{17}(m)=f(m)/2$；若两种都没命中，正好为零。$F(A)F(B)$ 能精确排除任何漏格，但展开会牵进长周期。只保留所选素数乘积不超过 17 的项，就剩 $F(A)+F(B)-1$，平方乘 4 正是 $W$。这时漏行也有票了。若降到 11，只有第 3、6 行得同样的非零票，平均 $1/2$；降到 10 就只剩常数，平均又回到 $3/2$，证法失效，解还在。

## 二、原文和端点：同名的 $G$ 并不相同

- Erdős [抽印本 p.3 引理 4 及其下同余式](https://users.renyi.hu/~p_erdos/1935-07.pdf#page=4)：令 $x=p_n$，漏项数小于 $x/(4\log x)+o(x/\log^2 x)$，备用素数多于 $x/(3\log x)$。p.4 改用半个对数作筛界。R. A. Rankin，[《The Difference between Consecutive Prime Numbers》](https://doi.org/10.1112/jlms/s1-13.4.242)，1938，242–247，只核刊目；其在 Erdős 下界 $L_1L_2/L_3^2$ 上多出的 $L_4$ 及其 Lemma II 的用法，分别依下列五人稿 p.2 与九月稿 §3，不冒称已读 1938 全文。$L_j$ 同卡。
- Kevin Ford、Ben Green、Sergei Konyagin、James Maynard、Terence Tao，《Long gaps between primes》，[v1](https://arxiv.org/pdf/1412.5029v1#page=3)（2014-12-16）至 [v3](https://arxiv.org/pdf/1412.5029v3#page=3)（2016-07-14），[版本史及 JAMS 31 (2018), 65–105](https://arxiv.org/abs/1412.5029v3)；[书目另记 2017-02-23](https://cir.nii.ac.jp/crid/1362262945137222144)，未直读 AMS 排印本。定理 1 的量级没变；v3 放宽推论 4 的集合条件。v3 p.3 定义 1 第二句却印成连续各数与 $Q$ **互素**；依第一句、p.4 式 (1.3) 及 $Q=30$ 的复算，应为逐个**不互素**。因为每一段都给出一组余数，反向用同余联立，故 $Y(x)=j(Q)-1$，其中 $j$ 是与 $Q$ 互素的整数序列中最大的相邻间距。
- 比过页图：[Ford 自存稿 pp.1、3](https://www.ford126.web.illinois.edu/wwwpapers/primegaps2.pdf) 定义 1 已写共因子；$G$ 限**左端**，引理 1.1 用 $Q+x$，而 arXiv v3 限**右端**，用 $Q+x+Y(x)$。不能交叉套：$x=3$ 时 $Q=6,Y=3$，截止 9 的完整间距最大才 2。即使已有 $N+1,\ldots,N+H$ 全合数，也不能仅据此断言右端不超过 $N+H$。逐个列 127 以下素数，右端版 $G(123)=8$（89 至 97），$G(127)=14$。这里不用 v3 那一步：若 $N\ge2$，由伯特兰定理，右端至多 $2(N+H)$，预留一倍空间不改渐近阶。此处是独立补步，不是正式勘误，也未判 v3 引理本身为假。

## 三、2026：替换的是哪一步

**极值。** 8 月 25 日署 GPT 5.6 Sol 的[《A Tilted Residue-Class Construction for Long Prime-Free Intervals》](https://github.com/DottedCalculator/ai-math/blob/0d80ce3de4bac2987e827bc88222aad48bf67386/Erdos_4_GPT_5.6_Sol.pdf)，原 PDF 正文未能直读；交叉核 [Boris Alexeev 固定稿 Erdos4Tilted.lean](https://github.com/plby/lean-proofs/blob/8822f7ddef30fadbd92e1c6ab4ed897af356af5e/src/latest/ErdosProblems/Erdos4Tilted.lean) 的 `covering_theorem`、`prime_gap_corollary` 与下稿 p.1、参考文献 13：仍走全覆盖，报 $Y(x)\gg x\log x/\log_3 x$，$G(X)\gg L_1 L_2/L_4$。只作对照，不是下一稿的前提。

OpenAI，[《Improved Long Gaps Between Primes》](https://cdn.openai.com/pdf/51126fac-1b68-4128-9666-c908bcc16033/long_gaps.pdf)，[公开页注 10](https://openai.com/index/gpt-6-astra/)，PDF 未印日期。对照的是不同基准：相对 Rankin 多 $L_2$，相对 8 月稿多 $L_2 L_4^2/L_3^2$。

1. **倒推 §3。** 先用小素数和较大一档素数划倍数。剩下的合数若有大于 $x/2$ 的素因子，另一因子至多 $2H/x$，该早被划掉；故只剩素数及所有素因子都小的数（另计 1）。后者用 Rankin 估计控量。中间各素数 $p$ 每次选最挤的余数，至少去掉当时的 $1/p$。式 (3.1) 用 Mertens 乘积估得剩余量至多常数倍的 $H(\log_2 x)^2/((\log x)^2\log_3 x)$。令它不超过 $\delta x$，解出 $H$ 的尺度。取 $x=(\log X)/3$，则 $N\le\exp((2+o(1))x)$，右端有余量。这里 $\log_j$ 均表迭代。
2. **为什么能同时补。** §§2、4 对辅助素数乘积的约数 $d$ 采用成组的 $\psi$ 乘积。与六行例不同，式 (4.1) 按 $-1/\log d$ 的比例配 $d>1$ 的系数，在未命中时恰好抵消常数。保留两两互素、总乘积不超 $D=e^{\kappa x}$ 的指标再平方。截得下吗？§2 先看独立模型：按展开的平方质量计，每格指标的平均对数成本有常数上界，合计 $O(k)$；取 $k\le\delta x$、$\delta$ 足够小，离预算 $\log D=\kappa x$ 还有余量。光靠均值不够，须用集中估计把超支损失压到累加 $k$ 次仍小。引理 4.2 保总权，引理 4.3 控漏格权；$T=\lfloor e^x\rfloor$，比值中的 $kD^3/T$ 靠 $\kappa<1/3$ 压下去。小表不验证这些一致估计。
3. **证据等级。** [两次提交的差异](https://github.com/openai/LongGapsBetweenPrimes/commit/03a1190d0bc5502d9f54eeb60ad3e45e22b0df0b) 仅 README 和元数据补链接。[形式化证明文件](https://github.com/openai/LongGapsBetweenPrimes/blob/03a1190d0bc5502d9f54eeb60ad3e45e22b0df0b/LongGapsBetweenPrimes.lean) 末 `long_prime_gaps` 用严格的右端 $<X$，以 $\log X/8$ 留余量；[元数据](https://github.com/openai/LongGapsBetweenPrimes/blob/03a1190d0bc5502d9f54eeb60ad3e45e22b0df0b/formalization.yaml) 标自评，[VibeMathed](https://vibemathed.com/problem/improved-maximal-prime-gap-lower-bound) 报 9 月 4 日回放同一提交。这不是本地重建或期刊评审。

**频率，另一个问题。** OpenAI，[《Positive lower density of large prime gaps》](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/Positive-lower-density-of-large-prime-gaps-September-25-2026/main.pdf)（9 月 25 日版），PDF 预览受限，改核[引言源码](https://github.com/openai/math/blob/1581d4cbdd69a0faf34b2089614fe2a814316a6a/preprints/Positive-lower-density-of-large-prime-gaps-September-25-2026/build/sections/01-introduction.tex)、正文索引 §§1–2 与[对应联合命题](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/lean/OAI/NumberTheory/PrimeGaps/RatioCorollary.lean)。定理 1.1：每个固定 $C>0$，前 $N$ 个间距中超过左端对数 $C$ 倍的个数至少 $c(C)N$，对充分大 $N$ 成立。引理 2.2 的去重法可以复演：要求空窗**紧前面**同宽的窗有素数。114 至 126 内有 11 个宽三空窗，符合附加条件的只有从 114、115、116 开头的三个。把每次成功记在前窗最后一颗素数名下，宽 $h$ 时每颗至多被记 $h$ 次，与后面的间隙有多长无关。

Yuchen Ding、Huixi Li、Zihan Zhang，《Almost additive complements and cancellation between divisor sums of adjacent dimensions》，[12 月 7 日 v1](https://arxiv.org/pdf/2612.11137v1#page=4) → [12 月 14 日 v2](https://arxiv.org/pdf/2612.11137v2#page=4)，[版本史](https://arxiv.org/abs/2612.11137v2)。对过 p.4、pp.35–37：双侧定理 1.4 和 §7.3 末步未变，新增致谢和文献，单侧稿由 [24] 变 [25]。v2 命题 5.2 明说重证单侧稿命题 5.1 的特例（非上面极值稿），限制总支撑小于 $1/2$ 以用 Bombieri–Vinogradov。取中心为素数、左右都查至 $\lceil(C+1)\log X\rceil$。相邻维度的约数和抵消，给没有素邻居的中心集合 $E$ 留下正权重；引理 3.3 的关键是 $\mathbb E[Z^2 1_E]^2\le\mathbb E[Z^4]\mathbb E[1_E]$。四次矩有上界，才从权重转回足够多的中心。未逐式检查相关估计。

**交付前二刷，2026-12-18。** 重开九月极值稿、两篇 arXiv 版本史；按上述题名、`maximal prime gap lower bound`、`gaps on both sides` 查 arXiv、作者页、项目、Hexagon 和刊目，交叉查修订、期刊发表、勘误及撤回。核到的五人稿仍 v3，双侧稿仍 v2；未查到上述 2026 稿正式发表、撤回或改变所引结论的更正，也没核到同口径更强的极值下界。检索非穷尽。[AN-TEDB §15.1 定理 15.20](https://teorth.github.io/expdb/blueprint.pdf#page=146) 只写无界的一组 $X$，此处量词依原稿。另见 Artyom Radomskii，[《Additive complements to the primes and large gaps between Romanoff numbers》11 月 1 日 v3](https://arxiv.org/pdf/2610.14127v3#page=3)（[改题与扩写](https://arxiv.org/abs/2610.14127v3)），引理 3.1–3.2 允许大负位移，要先剔除整除位移差的辅助素数；只保证整除，另证真因子。属有出处的迁移，定理 1.3 改问 $p+a^n$ 的空段，不列作素数间隙纪录。
