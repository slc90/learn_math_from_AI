# 七桥：能不能在排路线以前，先知道路线根本不存在？

[先自己走](../../walk.md) · [从半条路接着走](../../routes/bridges.md) · [前沿复演与反例](../evidence/trails.md)。以下是研究记录，含答案。核对：2026-12-18。

欧拉把要求说得很节制：每座桥通过一次，不要求回家。即使有人走了几百趟都没成功，问题仍然悬着。要消掉偶然性，最直截了当的办法就是把**所有走法**排好，逐条检查。

## 多算了什么？

**史料。** E53 §2 把这座城的问题扩大到任意布置；§3（原刊 pp.129–130）明确承认七桥可枚举。他嫌组合太多，桥再多就用不上，还要得到许多没问过的东西。原文没有一张他试过的穷举表，也没说尝试了多少次。两封 1736 年的信里，他甚至在斟酌这算哪种数学。不能据此编出一条确定的发现时间线。

**我的复演。** 给平行桥编号，起点、方向都算区别。若先排桥再检查，四个起点各有 $7!=5040$ 种顺序，大多数连第二步都迈不出去。改成只延伸脚边还没用过的桥，从零到七步，各层实际保留的前缀数是：

| 已走几座 | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 前缀 | 4 | 14 | 38 | 88 | 168 | 256 | 256 | 0 |

共走访 824 个前缀，含四个空起步。末层空才回答了问题。若只有两座平行桥，要交出一条实走路线，写下「去、回」反而最省事。[脚本](../evidence/bridges.py)用全排列复查末层，也验了样章里的两条正例。

## 两次舍弃，代价不同

1. **§§4–7，扔掉桥名。** 从 A 经 B 到 D，写 `ABD`。AB 与 BA 合计应出现两次，AC 与 CA 也合计两次，AD、BD、CD 各一次（方向不计）。只要这些次数吻合，就可以把同一对陆地间的桥按出现次序分配回去。对「有没有」没有损失；对「有几条」却有：加一座 AD 后，有 52 串陆地字母，换三对平行桥的编号，变成 $52\times 2^3=416$ 条。
2. **§§8–9，连相邻顺序也先放下。** §8 看一块地上有一、三、五座桥时字母须出现几次，§9（pp.132–133）才代入七桥。原文说各字母应出现几次。样章把它弱化成下界：一次出现至多照看两个桥端，故至少要 $3+2+2+2=9$ 格；七步只写得出八格。下界就够否定，没必要先解决精确次数。

**哪里不能倒推？** §§16–20 确有桥端总数和奇偶分类；§21 还提议暂时拿掉成对的平行桥。试把两个三角形用两座平行桥连起来：原图能走一圈，拿掉这对桥，剩下的边却无法连走。这个小实验击中的是「先把余图一笔走完」这一步，不推翻有连通前提的判据。直接把每处进出配对、只留首尾，以及从共用点把没走完的圈插回去，可在 Hierholzer 的刊本 pp.31–32 读到。那是另一种论证。

## 复查位置

- Leonhard Euler，*Solutio problematis ad geometriam situs pertinentis*，卷 8，pp.128–140，[拉丁影印](https://www.normalesup.org/~adouzal/donnees/euler-konigsberg.pdf) · [按原页分段的英译](https://www.cantab.net/users/michael.behrend/repubs/maze_maths/pages/euler_en.html) · [另一英译 §§2–9](https://math.umd.edu/~jmr/HonorsSem/Konigsberg.pdf)。[Euler Archive E53](https://scholarlycommons.pacific.edu/euler-works/53/) 记写作 1735、刊行 1741；原卷标年 1736。下列通信研究将 1735 作为报告年、1736 作为成文年，故不据一个数字断言定稿时间。
- H. Sachs、M. Stiebitz、R. J. Wilson，[An Historical Note: Euler’s Königsberg Letters](https://users.ime.usp.br/~yw/2012/grafinhos/aulas/material-aulas/Paper-Euler-Letters.pdf)，1988，pp.133–138，尤见 pp.135–136 致 Marinoni 和 Ehler 信的译摘，非完整通信。
- Carl Hierholzer，Chr. Wiener 整理，[Ueber die Möglichkeit, einen Linienzug ohne Wiederholung und ohne Unterbrechung zu umfahren](https://gdz.sub.uni-goettingen.de/download/pdf/PPN235181684_0006/LOG_0012.pdf)，*Mathematische Annalen* 6（1873），p.30 注释说明靠回忆整理，p.31 明写连通、p.32(d) 插圈。末页编注追溯到 Listing；这里定位论证，不裁定首创权。
