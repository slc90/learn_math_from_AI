# 同一张年级表，为什么能藏住两种未来？

[试走](../../routes/cohorts.md) · [推导与边界](../evidence/cohorts-return.md) · [分数复算](../evidence/cohorts-check.py)　｜　核查 2026-12-18。人群年龄与地区结构属 [MSC 91D20](https://msc2020.org/MSC_2020.pdf#page=212)，长期更新连接 [92D25](https://msc2020.org/MSC_2020.pdf#page=214) 与 [15B48](https://msc2020.org/MSC_2020.pdf#page=42)；下列 9 月稿也自标这三项。年级是教学重构，不是学校调查。

**缺了哪一栏？** 今年三个年级 $60,30,10$。若每年招 60，晋级率 $1/2,1/3$，按届往下填最快。若前两年各招 40、晋级率 $3/4,1/3$，今年招 60，也得这张表，明年二年级却是 45 而非 30。错把同年两栏当作相邻两年的同一届，就连第一步都走错了。

**缺了哪条规则？** 若招生本身由旧生引荐决定，留住晋级率 $1/2,1/3$，把三栏记作 $x,y,z$。按 $6z$ 或 $y+3z$ 招新都能一直保持原表。只一次将三栏补到各 60，前者三年复原、永远轮换，后者趋于 $(144,72,24)$。将各栏折回新生份数 $(x,2y,6z)$，前者只是搬动，后者会取平均，每四步栏差变为原来的 $-1/4$。右特征向量给保持的比例，左特征向量给保留下来的加权总量；**还须解释偏离为何消失**。用本原性保证混合，不能只说各点相通。

## 实查了哪些旧表？

- Edmond Halley，[《An Estimate of the Degrees of the Mortality of Mankind…》](https://www.stats.ox.ac.uk/~martin/BS3b/halley.pdf#page=2)，*Phil. Trans.* 17 (1693), pp.597–600。伦敦、都柏林有迁移和缺项，Breslaw 的 1687–1691 年出生、安葬表仍缺总人数。他用每年出生 1238 的口径，扣 348，再扣 198，得满六岁 692；[p.600](https://www.stats.ox.ac.uk/~martin/BS3b/halley.pdf#page=5) 按各年龄存量合估 34000。亲加右栏时 57–63 岁小计易误读成 1594，回加明细为 1694，才对上总数。这是期间记录下的估计，不是跟踪同一批人，也不是普查总数。
- Leonhard Euler，[E334《Recherches générales sur la mortalité et la multiplication du genre humain》题录](https://scholarlycommons.pacific.edu/euler-works/334/) 记 1767；[R. J. Pulskamp 英译，2009-11-15，§§15–18](https://www.probabilityandfinance.com/pulskamp/Euler/E334.pdf#page=8) 页首刊年标注与题录不一致，未裁定。其同代留存数还要除以历年增长倍数；这是**给定等比增长**后折回同一年，尚非任意初表都会收敛的证明。
- P. H. Leslie，[《On the Use of Matrices in Certain Population Mathematics》](https://doi.org/10.1093/biomet/33.3.183)，1945-11-01。[§§1–2](https://www.math.utah.edu/~keener/classes/math5110/papers/leslie.pdf#page=2) 区分期内发生率与按期初人数折算到期末仍在册的新增数。[§14，pp.200–201](https://www.math.utah.edu/~keener/classes/math5110/papers/leslie.pdf#page=19) 明说不清楚 Bernardelli 所用的「6」是哪种，列出上面两条首行；仅借三阶假想算例的代数，不当作人类数据。原例各栏 1000，第一读法总数依次 $20500/3,15500/3,3000$；第二读法第 23 期约 $(2399.90,1200.44,399.74)$，接近但不等于极限。p.200 脚注明谢前作；未独核 1941 原文，不判谁误用。

## 人口学前沿：分地区以后，绕一圈要多久？

1. Ryo Oizumi、Hisashi Inaba、Takenori Takada、Youichi Enatsu、Kensaku Kinjo，[《Sensitivity analysis on the declining population in Japan: Effects of prefecture-specific fertility and interregional migration》](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0273817)，*PLOS ONE*，2022-09-14，式 (28)–(34)、(40)–(42)。已将出生地区间的贡献按中途避开指定地区的路径展开，分析 2010、2015 年资料。不能把路径展开本身算给 2026 年。
2. Oizumi、Kensaku Kinjo、Yuki Chino，[《Migration Genealogies in Multiregional Stable Populations: First-Return Decompositions, Recurrence, and Sensitivity》](https://arxiv.org/abs/2609.34100)。由五年一期的年龄×地区表，按增长倍数折算为一代一跳的表。[v2 命题 B.1、式 (67)–(68)](https://arxiv.org/pdf/2609.34100v2#page=33) 给出首返代数的概率律及均值，倒数是谱半径对单一对角元的偏导。不是本人迁回、整个家系最早返回或实际年数。另一个固定外来流入情景，图 6 的秋田比较从 [v1，09-28](https://arxiv.org/pdf/2609.34100v1#page=24) 的 539024→577000（+7.05%）改成 [v2，11-30](https://arxiv.org/pdf/2609.34100v2#page=24) 的 507063→530131（+4.55%）；两版百分数各自算得通，改数原因未明，非命题变更。
3. Oizumi，[《A Biological Reinterpretation of Next-Generation Elasticity: The Most Frequent Life Histories in Generational Cycles》](https://arxiv.org/abs/2612.05471)，2026-12-03 v1，[定理 1、式 (37)–(46)](https://arxiv.org/pdf/2612.05471v1#page=12)。从一圈多长追到每条边走几次：**平均次数除以平均圈长**不依赖起点，等于该格弹性。不是逐圈占比再平均，东校例 $1/6$ 对 $1/2$。François Bienvenu、Stéphane Legendre [《A New Approach to the Generation Time in Matrix Population Models》](https://www.normalesup.org/~bienvenu/articles/BienvenuLegendreAmNat2015.pdf#page=6)，2015-04-08 在线，式 (7)–(12)，已将逐期表的弹性解释为边频率。新稿具体换成跨代矩阵和指定地区的首返圈。[pp.17–18](https://arxiv.org/pdf/2612.05471v1#page=17) 报告按 2020 年观测率，东京稳定人口份额最大、平均首返最短，但最频繁边是爱知→爱知。固定率模型结果，非实测家系或预测。

**交付前二刷。** 按题名、编号、作者及首返与弹性问题再查至 2026-12-18，见上述直接后续；未见两预印本更后版、期刊版或这三文正式勘误、撤回。[作者列出的复算包](https://doi.org/10.5281/zenodo.24742025) 未读到，未复跑 47 地区数据。另页区分 846 阶完整表与会反馈的子表，不能给前者直接套本原性。

**反推与下一步。** 年级入口只需比例、均值和按年更新；再学极差夹逼、矩阵乘法与左右向量。首返需有限状态下的条件概率与几何尾，弹性再需简单特征根求导。作者 [p.32](https://arxiv.org/pdf/2612.05471v1#page=32) 留下时变、外来流入和两种弹性的关系；另页只推一种固定结构下的换算，另验按代交替不能先平均。下一步让两套校区表隔**年**交替，追问年级重叠时哪些时间信息不能删掉。
