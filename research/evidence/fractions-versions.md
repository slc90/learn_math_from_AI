# 说的是哪一种「最后总能贪心」？

[返回两张饼](../../routes/fractions.md) · 2026-12-18。按原题、两代稿的题名、作者及 `eventually greedy / Egyptian underapproximation / correction / withdrawal` 检索 arXiv、期刊、作者主页与项目。范围是严格下逼近，不是恰好相等的所有拆法。

## 先分开旧问题

- [R. L. Graham，*Paul Erdős and Egyptian Fractions*（2013），作者稿 pp.7–8](https://mathweb.ucsd.edu/~ronspubs/13_03_Egyptian.pdf#page=7)把有理目标列成问题。关于 1980 年书中曾断言而没有附证明，按下列新稿 p.2 转述，不把断言算作已证定理。M. B. Nathanson，[《Underapproximation by Egyptian fractions》](https://arxiv.org/abs/2202.00191) v1 2022-02-01、v2 02-03 小修；[刊于 *J. Number Theory* 242（2023），208–234](https://doi.org/10.1016/j.jnt.2022.07.005)。[v2 定理 5](https://arxiv.org/pdf/2202.00191v2#page=9)给特殊目标；[问题 (4)](https://arxiv.org/pdf/2202.00191v2#page=18)问一般有理数。
- V. Kovač，[《On eventually greedy best underapproximations by Egyptian fractions》](https://arxiv.org/abs/2406.07218) v1 2024-06-11、v2 06-13 **修正有理数主张的历史**、v3 09-26 吸收审稿意见；[刊于 268（2025），39–48](https://doi.org/10.1016/j.jnt.2024.09.004)。[定理 1](https://arxiv.org/pdf/2406.07218v3#page=2)回答的是正实数中有多大一批能一直这样接，不解决每个有理数能否这样接。刊本信息按书目核对，页内定位以预印稿为准。

## 新稿与后来的边界修补

V. Kovač、Q. Tang，*Eventually greedy best Egyptian underapproximations of rational numbers via optimal control*。[2026-07-30 v1 第 3–4 页](https://arxiv.org/pdf/2607.28387v1#page=3)已经给出有理目标的结论。另比无限展开的分母增长时，推论 3 还要求目标不超过 1、每种长度最优解唯一，竞争序列分母严格递增。[08-04 v2](https://arxiv.org/abs/2607.28387v2)新增注 6、图 1、定理 4 和 §4；[定理 4](https://arxiv.org/pdf/2607.28387v2#page=5)不再要求唯一，允许任何正有理目标和非降分母，相应地放宽结论：倒数和等于目标时，$a_n^{1/2^n}$ 的下极限若未严格低于基准序列的极限，就得从某项起逐项与基准相同，不能错开下标。文末 [p.28](https://arxiv.org/pdf/2607.28387v2#page=28) 披露 AI 协助和作者重写工作的范围。

作者[主页第 57 项](https://web.math.pmf.unizg.hr/~vjekovac/research.html)仍列预印本。11 月 20 日另有 [Lean 工程提交](https://github.com/VjekoKovac/lean-egyptian-underapproximations/commit/ed9114b4e85f9047eeb816c25fb04dd57f7438ed)和[同日说明修订](https://github.com/VjekoKovac/lean-egyptian-underapproximations/commit/8c7fbe0847a828e29d7dde64e80fc8b70414478a)。[Challenge.lean](https://github.com/VjekoKovac/lean-egyptian-underapproximations/blob/ed9114b4e85f9047eeb816c25fb04dd57f7438ed/Challenge.lean#L90-L115) 是题面，末尾有 `sorry`；检查 `EventuallyGreedy` 可见存在的开头 `p` 在所有追加长度 `m` **之前**选定。解答入口另在 [Solution.lean](https://github.com/VjekoKovac/lean-egyptian-underapproximations/blob/ed9114b4e85f9047eeb816c25fb04dd57f7438ed/Solution.lean#L10-L17)，接到 `eventuallyGreedy_proof` 和 `fullAsymptoticRigidity`。本次只读接口和证明说明，未下载、构建或审计依赖。

**一处可手验的差异。** [v2 p.11 式 (3.3)–(3.4)](https://arxiv.org/pdf/2607.28387v2#page=11)要求停下时余量为 $1/T$，$T\ge2$ 且严格超过上一分母；[p.12 引理 8 末句](https://arxiv.org/pdf/2607.28387v2#page=12)却把可立即停下的说法也用于余量为 1、尚未取块的情形。此时 $T=1$ 不合法；先取一半再停也不行，$2<2$ 是假的。按仓库 [docs/source-map.md 的边界说明](https://github.com/VjekoKovac/lean-egyptian-underapproximations/blob/ed9114b4e85f9047eeb816c25fb04dd57f7438ed/docs/source-map.md?plain=1#L47-L49)，走两步：$1=1/2+1/3+1/6$，最后一项是余量。$3<6$，且 $H(6)/4=H(2)/2=H(1)$，分数不损失。修复的是达到该分数的办法，不是反驳定理 1；$2/13$ 例从未碰到这一端点。

交付前重查[版本史](https://arxiv.org/abs/2607.28387)和 8 月以后的同题进展：未查到 v3、刊版、正式勘误、撤稿或替代结论。不能把仓库补充说明说成 arXiv 改过正文。古代材料另按 `Rhind 2:n / Lahun UC 32159 / Blasselle Gaucherel` 回查，未核实到[卡中](../cases/fractions.md) 2017 年重构的后版或能坐实其优先次序的原始说明。
