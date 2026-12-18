# 背熟杂志上所有开局，下一盘能认出来吗？

**史料（2026-12-18 核）。** I. J. Good，[*The Population Frequencies of Species and the Estimation of Population Parameters*](https://doi.org/10.1093/biomet/40.3-4.237)，*Biometrika* 40，1953-12-01，pp.237–264。[§8 例 (iv)，pp.262–263](https://gwern.net/doc/statistics/order/capture/1953-good-2.pdf#page=26)：把 1951 年《British Chess Magazine》上国际象棋对局的前六手（双方各三手，次序也要相同）当作一种开局。385 局，174 种；懂不懂棋都不影响数它们。

**两种算法，同一张表。** 我们把出现次数直接除以 385，已看过的开局占 $385/385$。若从旧刊**有放回重抽**，认出率 100% 毫无问题；若要预测同一来源的新棋局，这种算法把没见过的开局一律算成零。困境出在事件由这批样本自己定义，绝非小数位不够。

Good 改数「出现过几次的开局各有几种」。有 126 种只出现一次。将每局依次遮住，恰好这 126 局的开局在剩余样本中找不到。于是估新开局率为 $126/385=18/55$，认出率为 $37/55\approx67.27\%$，与原文约 67% 相合。[独立复算](../evidence/statistics-missing.py)从表中非零原始频次列求和，还原了 385 和 174；未回到杂志重编每盘棋。

**别把推导和结论混写。** [pp.237–240，式 (2)、(8)–(10)](https://gwern.net/doc/statistics/order/capture/1953-good-2.pdf)里 Good 明确把式 (2) 的建议和直观推导归功于 Turing；未见开局率是式 (9) 的应用，原文标为近似，还另谈平滑。遮住一局的讲法见[后来的留一解释](https://arxiv.org/pdf/1503.03613v1#page=2)，不是 Turing 手稿。Good 明列随机抽样假设；编辑选稿、棋风改变都可能破坏它，67% 不是次年实测。原作者在 p.263 对另一个模型给出的**开局总种数** 1132 也明确保留意见；估总种数不是估下一局的新开局率。

**反例。** 如果只可能有两种等可能开局，恰好各看过一局，下一盘必然认得。留一却报 100% 陌生！它在真答案为零时甚至差到头了。这样的方法还能在哪种意义下算好？

[从四张棋谱卡试走，比较不同失误的代价](../../routes/statistics.md) · [复算脚本](../evidence/statistics-missing.py)（仓库根目录 `python research/evidence/statistics-missing.py`）。
