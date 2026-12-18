# 永远一加一减，半枚筹码说的是什么？

从零开始，轮流加一、减一。每个偶数步都是零，每个奇数步都是一。若有人把这一串换成一半，他究竟保留了哪次计算？[先自己抽一次](../../routes/averages.md)。

## 两种老理由，同一个余项

Euler，*De seriebus divergentibus*，[E247 著录](https://scholarlycommons.pacific.edu/euler-works/247/)记 1746 写、1760 刊，卷 5，pp.205–237。读 Alexander Aycock [英译 §§3–5，pp.2–3](https://download.uni-mainz.de/mathematik/Algebraische%20Geometrie/Euler-Kreis%20Mainz/247_Englisch.pdf#page=2)：欧拉转述莱布尼茨从 $1/(1+a)$ 的展开代入 $a=1$，又在奇、偶截断之间取中间值；接着写反对者追问除法余项，以及支持者的答辩。用今天的记号重算：

$$\frac1{1+r}=\sum_{k=0}^{N-1}(-r)^k+\frac{(-r)^N}{1+r}.$$

取 $r=1$，余项绝对值始终是 $1/2$。取 $r=1/2$，六项已只剩 $1/96$。**固定** $0<r<1$ 才能这样消掉余项，再令 $r\uparrow1$ 是我们做的第二步。欧拉自己在[§§10–12，pp.5–6](https://download.uni-mainz.de/mathematik/Algebraische%20Geometrie/Euler-Kreis%20Mainz/247_Englisch.pdf#page=5)谈的是回找展开前的有限表达式，不要求每多加一项就更靠近它。没有核莱布尼茨的原信，不能把现代 Abel 极限、随机停步或一阶平均的定义放进当事人口中。

**欧拉实际怎样算？** [§§14–15，pp.7–8](https://download.uni-mainz.de/mathematik/Algebraische%20Geometrie/Euler-Kreis%20Mainz/247_Englisch.pdf#page=7) 先忽略交错符号，取原列、相邻后项减前项的差列、再差一次……各行首项依次乘 $1/2,-1/4,1/8,\ldots$ 相加。全是 1 时，一次差就全是 0，立刻得 $1/2$；换成 $1-2+3-4+\cdots$，首项依次是 $1,1,0,\ldots$，得 $1/2-1/4=1/4$。这里复演两个会自动停的例子，不能据此把差分法当成普通求和。

## 什么时候两种抽法会分手？

[É. Borel，*Mémoire sur les séries divergentes*，1899，pp.51–52](https://www.numdam.org/article/ASENS_1899_3_16__9_0.pdf#page=44) 介绍 Cesàro 1890 年关于级数乘法的短文，明确列出先把前 $N$ 个部分和相加除以 $N$。这里仅据转述核对一阶式，没核 Cesàro 初刊，不据此判首创或认定高阶就是反复取平均。Borel 举的 $1-2+4-8+\cdots$ 连折扣法也未必救得了：按本文 Abel 定义，$r\ge1/2$ 时项就不趋零；这不是对 Borel 自己后续加权法的判断。

原题给定第 $N$ 步，只查奇偶最便宜。换成从前 $N$ 步等可能抽，**平均的是部分和**，结果 $\lceil N/2\rceil/N\to1/2$；逐步以固定概率 $1-r$ 停下，平均为 $1/(1+r)$，极限也为 $1/2$。前者只读有限张签，后者若硬截到第 $N$ 张就会漏掉总重 $r^N$。普通收敛 ⇒ 一阶 Cesàro ⇒ Abel；后一个箭头能否倒转，取决于还有什么约束。对照 [G. H. Hardy，*Divergent Series*，1949，§5.12 定理 55–56，pp.108–109](https://www.math.stonybrook.edu/~bishop/classes/math638.F20/DivergentSeries%28G.H.Hardy%29.pdf#page=124)；[复演单侧下界怎样让逆向成立](../evidence/averages-audit.md)。

## 2026 · 一篇里的例子能否检验另一篇里的定理？

- **3 月 20 日**，B. Kartal Erdoğan、O. Topçu，[区间 Abel 收敛空间](https://doi.org/10.3390/math14061048)，*Mathematics* 14(6), 1048。[正文 §3 定义 9、定理 6](https://www.mdpi.com/2227-7390/14/6/1048) 用两端的折扣平均定义收敛，却从两端 Abel 收敛推出两端读数各自有界。
- **9 月 20 日**，B. Kartal Erdoğan，[区间 Abel 与 Cesàro 的包含关系](https://doi.org/10.3934/math.20261211)，*AIMS Mathematics* 11(9), 30566–30580。[p.30567 及定义 4–9](https://www.aimspress.com/aimspress-data/math/2026/9/PDF/math-11-09-1211.pdf#page=2) 引用前文 [14]，仍用端点最大误差。这次研究两种方法的关系，定理 2 把有界当**额外假设**。[例 2，pp.30573–30574](https://www.aimspress.com/aimspress-data/math/2026/9/PDF/math-11-09-1211.pdf#page=8) 取 $[(-1)^k k,(-1)^k k+1]$。下端的折扣平均为 $-r(1-r)/(1+r)^2\to0$，上端始终多 1；而等权平均的下端有两个子列极限 $\pm1/2$。端点也明显无界。它不只挡住无条件逆推，也直接否定了 3 月文定理 6 的包含断言。
- **独立复核，不是期刊勘误。** 3 月文定理 5 还把无穷折扣换成随 $N$ 变的截断式。初试漏一半只击中证明，没击中值域；做出[严格递增折扣的分块反例和三种要求的充要条件](../evidence/averages-audit.md#2--常数输入能检出哪些问题)才分开。定理 2 的完备性另用[逼近平方根的折扣表](../evidence/averages-audit.md#3--只看折扣表能否还原每一项)检验。不把这些问题推广成对整篇文章的判决。

**回看欧拉的第二例。** 两份公比 $-r$ 的等比级数相乘，$1-2r+3r^2-\cdots=1/(1+r)^2\to1/4$。9 月文下端只是把这些系数整体变号、前添零（乘 $-r$），为何却算出 0？因为论文把它们当**读数**而非级数的项：还要乘 $1-r$，不能漏掉最后的归一化。

**版本复查 2026-12-18。** 交付前再开 [MDPI 版本页](https://www.mdpi.com/2227-7390/14/6/1048/notes)及现行 HTML：3 月 20 日首刊，6 月 23 日更新 PDF，9 月 3 日更新 HTML，现行版仍见上述命题；两份 PDF 未能逐版比对，不猜更新内容。[AIMS 刊页](https://www.aimspress.com/article/doi/10.3934/math.20261211)与[刊本首页](https://www.aimspress.com/aimspress-data/math/2026/9/PDF/math-11-09-1211.pdf#page=1)一致，9 月 3 日是修订、9 日接收，非发表。另一个[平台的索引](https://journal.hep.com.cn/aimsmath/EN/10.3934/math.20261211)标 11 月 25 日上线；其更正提示语在[不相干的条目](https://journal.hep.com.cn/aimsmath/EN/10.3934/math.2026956)也出现，未核到对应通知，不据此认定新版或勘误。用两题名、DOI、作者名及 `interval-valued Abel Cesàro` 配 `correction / erratum / retraction` 另搜期刊与 arXiv，未核到同题更晚正文、正式撤回或针对这些断言的更正。下一步先查原 PDF 变动，再测别的截断权重；未覆盖整个求和理论。
