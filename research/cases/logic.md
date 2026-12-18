# 找得到无限多张相容的卡，就能先报出一张吗？

每两张卡的关系只可能是冲突（红，1）或相容（蓝，0）。卡按自然数编号，没有三张两两冲突。能否挑出无限多张两两相容的卡？这是我们的问法。**先想再读**：[逐步试走](../../routes/logic.md)。以下英文材料核对至 **2026-12-18**。

## 原问题比这大

F. P. Ramsey，[《On a Problem of Formal Logic》原刊扫描，§I，pp.264–267](https://www.cs.umd.edu/~gasarch/TOPICS/ramsey/ramseyorig.pdf#page=1)，1928-12-13 宣读，[1930 刊出](https://doi.org/10.1112/plms/s2-30.1.264)。他处理逻辑判定问题的一个特例，实际需要**有限**情形（定理 B）；先给出较易说明方法的无限定理 A，针对一般无限集，明列选择假设。不是在找程序的第一步。

把 pp.265–266 的二色论证缩成两两比较：先找一点，保留与它连红边的无限子集，继续如此。若能一直做，所选点全红；若走不下去，当前无限集中**没有哪个点**有无限多红邻居，便可反复取点、只保留其蓝邻居。这里的“走不下去”是存在性分支，不是检查若干次没找到。限制到无红三角形，第一条路至多选一次。若只想证存在，这个论证已经很短。

## 我们的试验：保留被拒绝的卡

- 只把相容者加入名单。红边只有 01、23、45 时，按序收下 0、2、4；若红边改成 0 接所有其余点，检查 5 次只留下 0。把这个星形延长至无限，选 0 后永远不能扩充。按上面 Ramsey 的思路，恰好应该看 0 的红邻居：去掉 0，它们全相容。这个贪心失败例不是 Ramsey 的自述。
- 新办法把每张卡放进一棵树，沿红冲突下行，蓝卡并排（[规则与证明](../../routes/logic.md)）。同一个六点星形按序扫描共查 15 次，1 到 5 都挂在 0 下。它买到的是**每个节点的孩子都可逐个判定**，不是加速。若已知每点只有有限条红边，原来的简单贪心就能不断扩充，反而无需存树。
- [有限复演](../evidence/logic-check.py)：在仓库根运行 `python research/evidence/logic-check.py`。六点共 32,768 种染色，5,789 种无红三角形，树的深度、覆盖与同胞颜色检查均通过；其中 **250** 种有蓝三角形却没有三个同胞。例如红边仅 02、03、14、15，则根下两家各有两个孩子，而 2、3、4、5 可以一起取。故不可把无限存在证明当作有限最大团算法。

## 读到颜色不合时，拿全蓝图试一下

Quentin Le Houérou、Ludovic Patey，*The reverse mathematics of bounded Ramsey’s theorem for pairs*，[提交史](https://arxiv.org/abs/2509.03688v2)：[v1，2025-09-03](https://arxiv.org/pdf/2509.03688v1#page=5) → [v2，2026-06-11](https://arxiv.org/pdf/2509.03688v2#page=5)。逐页对照：两版 [p.2](https://arxiv.org/pdf/2509.03688v2#page=2) 都限制全 **1** 集大小、要无限全 **0** 集；p.5 命题 2.1 转述的 Belanger 证明却把树中路径写成全 **0**，不同孩子间写成 **1**，并从路径颜色推有限深度。全蓝图满足题设，可按该处写法每个节点至多有一个孩子，容下所有点就不能深度有界。

**本地修读**：只在这段证明中互换 0、1（或先给互补染色建树），补出插入规则。这是复演者的修正，不是作者勘误。另有不同树法支持同一上界：Giovanni Soldà，[博士论文 *Calibrating the complexity of combinatorics: reverse mathematics and Weihrauch degrees of some principles related to Ramsey’s theorem*，2021，§4.1.1，pp.135–142](https://etheses.whiterose.ac.uk/id/eprint/29548/1/Solda_G_Mathematics_PhD_2021.pdf)，引理 4.1.9 用有限分岔的 Erdős–Rado 树，并非这里的有限深度树。

**版本边界**：两版摘要结论一致，[v1](https://arxiv.org/pdf/2509.03688v1#page=28) 到 [v2](https://arxiv.org/pdf/2509.03688v2#page=28) 的 p.28 新增了问题 5.2、5.3 与 5.1 的关系说明，不是解掉它们。[期刊页，2026-06-18 在线，pp.1–26](https://doi.org/10.1017/jsl.2026.10226)及[第一作者目录](https://lehouerou.fr/publications/)比[第二作者目录](https://ludovicpatey.com/research.html)的待刊标签具体。期刊只核到摘要和书目信息，**不推断刊本也有同一处问题**。按题名、BRT、WKL、CAC 及勘误、撤回词查 arXiv、作者页与期刊，未检出更新的同题处理或正式更正。下一步是核对刊本命题 2.1 和引理 3.4 的时间约定；[路线后半](../../routes/logic.md)记录分离结果、研究边界和未决问题。
