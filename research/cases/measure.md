# 每条横截线都长一，为什么一格也铺不进？

在高一、宽二的框里，每个高度 $y$ 只放一根长一的横线。从中线 $x=0$ 起，有理高度向右放，无理高度向左放。求这些线合起来的面积。**若把每条线的长度都告诉你，却不说它朝哪边，够不够？**

**原题在脚注里。** Jordan《[Remarques sur les intégrales définies](https://www.numdam.org/item/JMPA_1892_4_8__69_0.pdf#page=2)》（1892，pp.69–70）追问积分区域本身有没有确定的大小。[§8，pp.76–78](https://www.numdam.org/item/JMPA_1892_4_8__69_0.pdf#page=10) 把内部方格和再计入边界格的面积分别取极限。关键是 [p.84 §§16–17](https://www.numdam.org/item/JMPA_1892_4_8__69_0.pdf#page=17)：前者把积分按**内**部逼近延拓；后者在区域可测等条件下才准化成逐次积分。[p.87 注 1 原页](https://www.numdam.org/item/JMPA_1892_4_8__69_0.pdf#page=20) 正用上面的摆法和常数 $c$ 警告撤掉条件会怎样。

**复演，取 $c=1$。** 先试我们加的对照：只在 $y=1/3$ 换向。用边长 $1/4$ 的网格，暂略格线本身，32 格中 12 格全满、8 格混合，面积夹在 $3/4$ 和 $5/4$ 之间。按换向处切一刀，两矩形相加就得 1。有限折线边界，旧法能给看得见的误差，不必先建一套无限求和规则。

原题却每格混合：任何一小段高度都有两种数。划成 $2n^2$ 格，内外仍是 **0、2**；逐行算却是 **1**。Jordan 注里的 **0** 是按 §16 算常数的积分，不是宣告区域有 Jordan 面积 0，更不是另一种次序的积分。

**换办法，仍算这张纸。** 列出有理高度 $q_1,q_2,\ldots$，把第 $j$ 根搬回左边。每次改动都在宽 2、高 $\varepsilon/2^j$ 的薄带里，整份改动总面积至多 $2\varepsilon$，而预算任取，故按今天的 Lebesgue 面积等同左方块，得 1。有限条带办不到：它们在高度上的投影若盖住全部有理数，其闭包必盖住整段。允许可数覆盖，还得证明哪些切分能相加。

**证据分界（2026-12-18）。** Lebesgue [1901 年短札，pp.1025–28](https://fr.wikisource.org/wiki/Sur_une_g%C3%A9n%C3%A9ralisation_de_l%E2%80%99int%C3%A9grale_d%C3%A9finie) 从求原函数说起，按函数值分组，明举有理数指示函数；[1903 年自述，p.453](https://www.numdam.org/article/ASENS_1903_3_20__453_0.pdf#page=2) 区分内外测度。Fubini《[Sugli integrali multipli](https://operedigitali.lincei.it/rendicontiFMN/rol/pdf/S5V16T1A1907P608_614.pdf#page=2)》（1907）p.608 明引 Lebesgue，p.611 对有界情形允许例外截线的参数集长零。搬线是我们的回算；未据此断言这条脚注启发了两人。[试走：哪些横线能随意搬？](../../routes/measure.md)
