# 先拿八分之一，为什么不拿七分之一？

两张一样大的饼分给十三人。每人拿到的几块要一样搭配，每块是整张的几分之一，大小不重复。先把每张切成八份，发出十三块。剩三块，能不能一点不剩地分完？

**饼是我们加的。** 莱因德（Rhind）数学纸草书卷首这行只有数，问的是取十三的哪些部分，合起来恰好得二。要看的是 $2:n$ 表中 **$n=13$ 的一行**，不是第 13 题。

![两张饼排成十六格，每格为整张的八分之一。先发十三格，余下两格合起来和最后一格分别十三等分。](../figures/fractions-share.svg)

把余下两格合成的四分之一平分给十三人，另一格也平分给十三人。每人就有了 $1/8+1/52+1/104$。若余下三格各自十三等分，最后会是三块一样大的 $1/104$，算术没错，搭配不合要求。

## 把纸上的乘法读回来

据 A. B. Chace [1927 年卷一英译，第 51 页中段 *2 divided by 13*](https://upload.wikimedia.org/wikipedia/commons/7/7b/The_Rhind_Mathematical_Papyrus,_Volume_I.pdf#page=67)。先看下面的演算，暂时挡住上面的答案。数字用今式重排：

| 对十三做什么 | 得到什么 | 用在何处 |
| --- | --- | --- |
| 接连折半 | $6+1/2$，$3+1/4$，$1+1/2+1/8$ | 前两次超过二，第三次距二还差 $1/4+1/8$ |
| 四倍 | $52$ | 倒过来用，十三的五十二分之一正是 $1/4$ |
| 八倍 | $104$ | 十三的一百零四分之一正是 $1/8$ |

验算只用凑八份：$13/8+13/52+13/104=(13+2+1)/8=2$。这也解释了为什么末两行**写着整数** 52、104，答案里却读成它们的倒数。看[第 17 页及脚注 1](https://upload.wikimedia.org/wikipedia/commons/7/7b/The_Rhind_Mathematical_Papyrus,_Volume_I.pdf#page=33)，Chace 讨论了另一些行把倒数直接标出的异写。别据[第 50 页脚注 1](https://upload.wikimedia.org/wikipedia/commons/7/7b/The_Rhind_Mathematical_Papyrus,_Volume_I.pdf#page=66)所说经过整理的斜勾复原书写先后。

**两项也行。** 每张切成七份，发十三块，剩一块再十三等分。$1/7+1/91=2/13$。少一种尺寸，最大分母也从 104 降到 91。因而「总取能装下的最大一块」「总使项数最少」都解释不了表中这一行。反过来，若手边只会把十三接连折半，八比七容易遇到。三次折半是纸面可查的便利，**为此放弃七分之一**却不是可查的动机。

## 两份纸草，能证明多少？

- **抄写，不是首创日期。** 英国博物馆 [EA10057–58 展签，第 144 页](https://www.britishmuseum.org/sites/default/files/2022-10/Hieroglyphs_unlocking_ancient_Egypt_large_print_guide_The_British_Museum_2.pdf#page=144)标底比斯、约公元前 1550 年。埃及语，僧侣体。[Chace 导言](https://upload.wikimedia.org/wikipedia/commons/7/7b/The_Rhind_Mathematical_Papyrus,_Volume_I.pdf#page=17)旧断代约早一百年；[第 49 页题记英译](https://upload.wikimedia.org/wikipedia/commons/7/7b/The_Rhind_Mathematical_Papyrus,_Volume_I.pdf#page=65)记抄手 Ahmose、王年与更早的范本。这里沿用馆方约年，不据此给算法定年。
- **另一张不是本卷的照片。** 伦敦大学学院藏拉洪残片 [UC 32159 实照](https://www.ucl.ac.uk/museums-static/digitalegypt/lahun/ucarchivelahun/uc32159-f.jpg)及[释读](https://www.ucl.ac.uk/museums-static/digitalegypt/lahun/uc32159.html)：奇数 3 到 21 的拆法与此卷相同。能支持这批搭配重复出现，不能排除别处有人另拆。实照可见破损，数值依馆方释读；未自行辨全僧侣体。也别把「只用单位分数」绝对化，本表头一行的 $2/3$ 就另有写法。
- **找到答案，还是验答案？** [Chace 第 14 页](https://upload.wikimedia.org/wikipedia/commons/7/7b/The_Rhind_Mathematical_Papyrus,_Volume_I.pdf#page=30)转述 Hultsch、Peet 把下方演算读成验算；他据引出演算的词在别题的用法，主张也可读作求解。把本页的表倒读一次，两说的算术都通。未据此替两位前人补写论证。
- **七的麻烦藏在中间。** [A. A. Abdulaziz，*Historia Mathematica* 35（2008），pp.12–13](https://doi.org/10.1016/j.hm.2007.03.002)把十三除以七的带分数拆开：$13/7=1+6/7$，而 $6/7=2/3+1/7+1/21$。他猜末项分母 21 不整除 7，破坏了表里其他行的习惯。对照八的 $5/8=1/2+1/8$，两项分母都整除 8。这个解释具体可查，但不能证明抄手真的试过七。他还据 Knorr 说七与九十一的拆法见于晚得多的希腊文阿赫米姆纸草；此处未核那张原件。
- **重构也会多解。** Blasselle、Gaucherel [《The Rhind 2÷n table…》表 1、2 与图 1](https://www.academia.edu/123316644/The_Rhind_2_n_table_and_fraction_reckoning_in_ancient_Egypt_an_ingenious_combination_of_summation_and_divisibility_properties)（署 2017，[HAL 存档](https://hal.science/hal-04232837) 2023-10-09）从 $2\times8=13+2+1$ 复现这一行。但他们的初筛还容许 $2\times12=13+6+3+2$，同除以 $12\times13$ 就是 $1/12+1/26+1/52+1/78$。要再加偏好才能选，图 1 的第一轮优先次序仍错过六行。不是纸草上发现了挑选规则。

**2026-12-18 核查。** 看过上述馆方材料、英译版面和重构，未逐字校过原卷，也未找到能定夺选法的抄手说明。下一步[仍分十三份，只改「必须分光」这一条](../../routes/fractions.md)：若每人限两种，且总得留一点，七分之一还能赢吗？这是现代另问，不声称传承。
