# 掷十二次骰子，六个点数都能露面吗？

**先有次数，再问输赢。** 假设每面等可能、各次独立，十二掷内每个点数至少出现一次算赢。这里的 *expectation* 对应一单位赌注下的胜算，**不是**集齐之前平均要掷几次。

**史料（2026-12-18 核）。** Abraham de Moivre，[Richard J. Pulskamp 资料库](https://probabilityandfinance.com/pulskamp/Moivre/index.html)所收 [*Dicing Problems*](https://probabilityandfinance.com/pulskamp/Moivre/doctrine%20of%20chances%20prob%2039%20123-125.pdf)（2009-09-06，英译及英文本转录）：PDF p.1，*De Mensura Sortis*（卷年 1711）问题 18 例 2；pp.2–4，*The Doctrine of Chances* 第三版（1756，书页 123–127）问题 XXXIX 例 2、XL 例 1。作者先想象删去一个面再放回，逐次做差；求胜算过半的次数时还用了近似。未校拉丁原件；没有他先列完所有序列、失败后才换招的证据。

**我们的复演。** 先把骰子换成三种等可能的卡，每次一张，抽三次。列出 `ABC ACB BAC BCA CAB CBA`，共 6 种成功。若只从 27 种扣掉三堆缺一种的串，得到 $27-3\times8=3$；`AAA` 同时缺 B、C，被扣了两遍。三条纯色串各补回一次，才是 6。对这道小题，直接列成功串反倒省事，还看得见顺序。

回到十二掷，逐串检查需面对 $6^{12}=2\,176\,782\,336$ 个结果。按「指定哪几个面不出现」分类，每组的个数只取决于指定的面数，剩七项。以今天的容斥记法重算：

$$
P(T\le k)=\sum_{j=0}^6(-1)^j\binom6j\left(1-\frac j6\right)^k,\quad k\ge1.
$$

$k=12,13$ 分别约为 **0.437816、0.513858**，确实在这两次之间跨过一半；而平均等待是 **14.7** 次。后一个数来自[路线里的分段等待](../../routes/probability.md)，不是原例给出的答案。

**失效点。** 如果先公平掷一次，往后永远照抄它，每次单看仍公平，却永远集不齐。上式把一次的缺面概率取 $k$ 次方，正是用掉独立性的地方。换成**包与包独立、包内两张绑定**，还能取幂，但不能再拿单张概率代替整包的分布。

[从两包卡独立试走，追到七种卡的未决问题](../../routes/probability.md) · [精确分数复算](../evidence/probability-packs.py)（仓库根目录 `python research/evidence/probability-packs.py`；十二、十三掷用公式，未枚举数十亿串）。
