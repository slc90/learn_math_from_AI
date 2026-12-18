# 稳定类的原像 · 两张表，一个量词

[研究卡](../cases/stable.md) · [试走](../../routes/stable.md)｜$m$ 是射影空间的**复维数**，$r$ 是丛的**复秩**。先统一两张表的横轴；下列特例及版本比较为复算，不冒充作者举例。

## 一、秩五到底有两类还是四类？

只看 $r=m-2$ 且约化 K 类为零。这里等价于所有正次陈类为零：射影空间偶次整数上同调无挠，陈特征在 K 群上单射（[Hirzebruch §1.5](https://www.numdam.org/item/SB_1958-1960__5__129_0.pdf#page=4)）。

- Yang Hu，*Metastable complex vector bundles over complex projective spaces*。[2022-02-23 唯一可见 arXiv 版](https://arxiv.org/abs/2202.11800)与其[定理 4.2，p.11](https://arxiv.org/pdf/2202.11800v1#page=11) 在 $m\equiv7\pmod8$ 写的是 2 部分 $\mathbb Z/2$。同名[博士论文，2023-06，定理 1.1–1.2，p.2](https://scholarsbank.uoregon.edu/server/api/core/bitstreams/086749d4-d133-4e9c-abf0-9c5c4c12e8b2/content#page=13)，§4.3 定理 4.2–4.3，pp.27、37–38 改为 $\mathbb Z/4$：按后稿，谱序列中总次零只剩该格，打入它的 $d_2,d_4$ 都是零。[作者目录](https://sites.google.com/view/yanghu-math/home/research)列正式刊本 Trans. AMS 376 (2023), 7783–7814；本次不能直接读取 AMS 刊本，不猜首改日期或出错原因。
- [Hu–Opie 2026，定理 2.1，p.4](https://arxiv.org/pdf/2608.23488v1#page=4) 按 $r$ 列，移回 $m=r+2$ 后，24 格全同学位论文。3 部分只有 $m\equiv2\pmod3$ 时贡献因子 3。故按 $m\bmod24$ 比，旧预印本的 **7、15、23** 三格从 **2、2、6** 变为 **4、4、12**，不是只改表头。这处很要紧：[新稿 p.22](https://arxiv.org/pdf/2608.23488v1#page=22) 正用零类有四种来消去一个未知项。
- [Boyde–Taggart v1，p.2](https://arxiv.org/pdf/2606.26837v1#page=2) 复述 $r=m-1$ 的句子把奇偶写成偶数 $m$ 有两类；但图 1、[p.42](https://arxiv.org/pdf/2606.26837v1#page=42)、Hu 学位论文定理 1.1 及下文 Opie 定理 1.3(ii) 一致支持**奇数** $m$ 有两类。故取图不取该句。[p.49](https://arxiv.org/pdf/2606.26837v1#page=49) 实化段称定义域无挠，与同段稍后称其为偶数阶循环群不合；此处只采用图示群与稳定化箭头，不当作作者已刊勘误。

**复演这个箭头。** 对 $m=7$，把图 1 的左方块代数化。秩五复丛实化后的像只在秩十实丛群的挠分量，坐标 $(0,b)$。添实线一次，图中矩阵送到 $(b,0)$；再一次只读第二个坐标，故得零。另一条路先添一条复线再实化，后一步是单射。两路相同，所以**添一条复线的映射为零**。这些同秩群的加法由稳定同伦给出，非把两个秩五丛直和。此处若秩六非平凡类能拆成 $F\oplus\mathbf1$，则 $F$ 的约化类也为零，已在秩五的四类里，矛盾。

## 二、不用重算同伦群，也能检查最后一关

按 [Hu–Opie 定理 5.22 的证明，pp.21–22](https://arxiv.org/pdf/2608.23488v1#page=21)，专取 $r=5,m=7,a_1=0$，先过 $c_6=c_7=0$。这里 2 部分的最后一步是求一个余核：四种标号 $0,1,2,3$，能由前一层变形实现的平移量模 4 为 $j(1+2\epsilon)a_2$，$j$ 任取整数，$\epsilon$ 为 0 或 1。奇数因子可逆，实际就是把相差 $a_2$ 的反复合并。定理 A 图 1 在此余类没有额外奇因子。

|丛中的非平凡线因子（补齐到五维）| $a_2$ |合并后保留的组|
|---|---:|---|
|一对互为对偶的 $L,L^*$|$-1$|一组：全部|
|两对 $L,L^*$|$-2$|两组：偶数、奇数|
|一对互为对偶的张量平方|$-4$|四组：每个各自成组|

这不是凭一个分解列出全部丛，而是拿**已知一个代表**建立计数起点。若要从原题走到这里，先学球面粘合、映射的同伦和分类空间，再学胞腔附着与上同调、陈类、提升障碍和环路对提升的作用（§§2.3、3）。进入 §§4–5 还需素数完备化与 Steenrod 运算。沿零类支线则用 Weiss 塔，在 $m/2\le r<m$ 时把零类代表转成从 $\mathbb{CP}^m/\mathbb{CP}^{r-1}$ 到其悬挂的稳定映射类（[§2.1](https://arxiv.org/pdf/2608.23488v1#page=4)）；$m=7,r=5$ 只余 10、12、14 维三个正维胞腔，难点在粘法。**稳定映射**与**给丛添平凡线**不是同一操作。

## 三、秩不变，改大底空间：恰有一个，还是至多一个？

Morgan P. Opie，*Enumerating complex rank n vector bundles on* $\mathbb{CP}^{n+1}$，定理 1.3(iii)。[2024-10-31 v1](https://arxiv.org/pdf/2410.23520v1#page=2)、[2026-03-01 v2](https://arxiv.org/pdf/2410.23520v2#page=2) 在 $n,a_1$ 同偶时说恰一个可延拓。[2026-08-26 v3](https://arxiv.org/pdf/2410.23520v3#page=2) 区分两关：先满足 $S_{n+1}$ 才有两个同构类；**至多**一个能延拓，恰一个还要 $S_{n+2}$。[作者目录](https://mpopie.github.io/research.html)列 Proc. AMS 待刊。

取 $n=2$，$\mathbb{CP}^3$ 上 $a_1=0,a_2=1$。按 [v3 附录 A 式 (15)](https://arxiv.org/pdf/2410.23520v3#page=13)，由 $y^2+1=(y+i)(y-i)$ 取形式根 $\pm i$，高阶陈类补零只多添零根。$S_d$ 要求从 $j=2$ 到 $d$ 的 $\binom{i}{j}+\binom{-i}{j}$ 均为整数。前三个待查值依次 $-1,1,-5/6$。故 $S_3$ 过而 $S_4$ 不过，两个都不能延拓到 $\mathbb{CP}^4$。这是扩大**底空间**，不与前图增加**秩**混用。

## 交付滚检 · 2026-12-18

二次重开 [Boyde–Taggart v1](https://arxiv.org/abs/2606.26837v1)、[Hu–Opie v1](https://arxiv.org/abs/2608.23488v1)、[Opie v3](https://arxiv.org/abs/2410.23520v3) 版本史，最后一份明确标记引理 4.2 订正和定理 1.3(iii) 改述。按这三稿及 Hu 旧文题名、编号追后版、发表、勘误、撤回，另搜 8 月 26 日至 12 月 18 日 `corank 2 / even rank / metastable / stably trivial / Chern enumeration` 与复射影空间的组合。对读 [Boyde](https://guyboyde.wordpress.com/papers-preprints/)、[Hu](https://sites.google.com/view/yanghu-math/home/research)、[Opie](https://mpopie.github.io/research.html) 目录：六月稿列已投稿，八月合作稿列预印本，Opie 单作列待刊；未查到更晚对应版本、另发勘误或撤回，也未查到解决问题 1.2 全范围的原稿。AMS 原站检索受限，作者目录可能滞后。未逐页复证谱序列微分，未复核 Switzer 1979 定理 3(c) 原页。
