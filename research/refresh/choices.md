# 交付前复查 · 选取与策略

2026-12-18 按题名、编号和同题关键词重查五线原稿、arXiv 或 Hexagon 版本史、可读的作者、项目和刊物记录；除下列刊本外，未检到所列末稿的后版、新刊本、正式勘误或撤回，未复跑形式证明。

**[概率 · 整包集卡](../cases/probability.md)**　Zderzhikov–Shabanov [11-28 v1 定理 5.1，p.10](https://arxiv.org/pdf/2611.38970v1#page=10)：独立同分布、恰装 $s$ 张、$n=qs$、$q\ge2$ 时，至少抽 $q$ 包才可能集齐，此时仅分块等抽最优。[Long 11-21 v1 → 12-01 v2](https://hexagonmath.org/2611.00814v2) 把猜想改为[推论 8.1](https://hexagonmath.org/pdf/2611.00814v2#page=16)，补满后用前篇，限每种集一张。核了[修订源稿](https://github.com/long-mathematics/optimal-coupon-packages/blob/89e00019d9f21f1b3c0abc839b2b6e6fb452b597/paper/optimal_coupon_packages.tex)，未读全提交史。未见[七种取三或缺三](https://arxiv.org/pdf/2611.38970v1#page=38)的全局解；§8 问能否针对每个对手选一个在所有期限都不输的参数，允许因对手而异。

**[统计 · 未见概率](../cases/statistics.md)**　Yi–You [12-05 v1 命题 4.2、§6](https://arxiv.org/pdf/2612.09184v1#page=7)：固定样本量、种数未知、给定收紧的相对容差时，只记出现过多少种与保留全样本的一阶极小极大均方风险相同，当且仅当容差为 $o(n^{-1/4})$。Long [12-15 v1 定理 1–2](https://hexagonmath.org/pdf/2612.02316v1#page=2) 另称能统一控制各熵预算下的风险差绝对值，不是对未知相对容差的自适应；未检到后者各档常数能否同时达到的解答。

**[博弈 · 只看计数](../cases/games.md)**　Cheng、Sun、Feng [12-14 v1 表 1、定理 1–2](https://arxiv.org/pdf/2612.22793v1#page=2) 反驳的是[旧刊](https://doi.org/10.1287/moor.2022.0016)猜想 1（2024-11-06 在线，2025-11 刊），单调情形的定理仍在。遗憾界对每串对手动作、每个期限成立，几乎必然收敛却只保证配好的双方自玩；[附件说明](https://arxiv.org/src/2612.22793v1/anc/lean/README.md)明确速率上界对每条预定有界误差序列分别成立。未见容许误差临场改变或取消协调的同等结果。

**[分席 · 祖先与树高](../cases/seats.md)**　[原刊定理 3.1](https://doi.org/10.1007/s11238-025-10106-3)（2025-11-11 在线，2026 刊）逐个席数满足全部祖先；Varshney [08-03 v1 → 08-05 v2 式 (33)、§5](https://arxiv.org/pdf/2608.02559v2#page=4) 仍只给等权梳形树、前 $D$ 席的相对根对数界。另查层叠集合、树深、前缀差异与祖先配额，[Spencer §2(ii)](https://www.numdam.org/item/CM_1982__47_3_365_0.pdf#page=3) 是单条嵌套链的先例。未见与[本地树高推演](../evidence/seats-height.md)同量词的定阶：固定树，对权重取最坏，给定权重后选一张无限名单，对所有时刻和祖先计误差；不能推成每组权重都有对数下界，也不据此认定首创。

**[信息 · 省位与传错](../cases/information.md)**　Viaud–Kontoyiannis [压缩稿 08-31 v6 命题 4.5](https://arxiv.org/pdf/2601.06688v6#page=18) 仍只给非对称上界；[作者目录](https://www.dpmms.cam.ac.uk/~ik355/pubs.html)列 2026-11 刊、72(11):8177–8194，本轮未能独立复核原记 09-03 上线日。[信道稿 11-16 v1 定理 4.1](https://arxiv.org/pdf/2611.21395v1#page=9) 仍为投稿，式 (17) 控平均错率下的最短块长，不是最坏消息或四次传输的精确解。未见非对称匹配界；[旧刊式 (18)](https://www.dpmms.cam.ac.uk/~ik355/PAPERS/SVYK-J.pdf#page=3) 确印了额外的 $1/n$，四字例仍只作本地反例。
