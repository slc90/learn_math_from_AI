# 一张不重叠的地图，弯到什么程度才算过头？

把单位圆盘内部逐点画到平面上，固定中心和中心处的方向、比例。若画法是 $f(z)=z+a_2z^2+\cdots$，能从系数判断两点是否撞在一起吗？想先画一次，去[把方向角乘三](../../routes/complex.md)。

## 两种单向的检查

Ludwig Bieberbach，[*Über die Koeffizienten derjenigen Potenzreihen, welche eine schlichte Abbildung des Einheitskreises vermitteln*](https://upload.wikimedia.org/wikipedia/commons/4/49/Sitzungsberichte_der_K%C3%B6niglich_Preussischen_Akademie_der_Wissenschaften_zu_Berlin_%28IA_sitzungsberichte1916deut%29.pdf#page=190)，柏林科学院 1916 年 7 月 20 日会议记录，德文印本 pp. 940–955。以下以印刷页为准，核于 2026-12-18。

- pp. 940–941、947–948，§3：把两个函数值相减，除以两点之差。若 $\sum_{n\ge2}n|a_n|\le1$，差商里除 1 外的部分模小于 1，因而不会撞。作者提及 Hurwitz 曾用此**充分**条件，也说它并非必要。
- pp. 941–945，§§1–2：反过来，**已知**不重叠，利用像外余下面积非负，推出 $|a_2|\le2$。作者明说想另走一条不依赖 Koebe 长证明的路，先取倒数，再用他归于 Faber 的开方技巧。并非说先前证明错了。
- [p. 946 影印，正文与脚注 1](https://www.numerik.mathematik.uni-mainz.de/files/2015/12/skript-bieberbach.pdf#page=6)：给出 $z+2z^2$ 反驳「每个系数各自合格就够了」。对更高项的最佳界，脚注是猜想，不能当作这里已证。p. 948 第二部分才转向同时必要且充分的条件。

## 同一个数 2，为什么截掉尾巴就不对了？

**我的复演。** 在开圆盘 $|z|<1$ 上比较两张图。$p(z)=z+2z^2$ 和 $K(z)=z/(1-z)^2=z+2z^2+3z^3+\cdots$。二者都满足二次项的必要界。充分条件却都没法判：仅第二项就花掉 $2\times2=4$，预算只有 1。

直接相减，$p(z)-p(w)=(z-w)[1+2(z+w)]$。取 $z=0,w=-1/2$，确实撞了。再算

$$
K(z)-K(w)=\frac{(z-w)(1-zw)}{(1-z)^2(1-w)^2}.
$$

这次 $|zw|<1$，两点不同就不可能撞。尾巴不是可随便剪掉的误差。对具体低次式，直接因式分解反而比面积估计更有用；但要一口气管住**所有**不重叠的图，并没有现成的分子可分解。

## 把面积法卡住的那一步重做一遍

对圆外不重叠的 $F(\zeta)=\zeta+b_0+\sum_{n\ge1} b_n\zeta^{-n}$，面积法给 $\sum n|b_n|^2\le1$。为什么没管 $b_0$？平移不改变面积。直取

$$
1/f(1/\zeta)=\zeta-a_2+(a_2^2-a_3)/\zeta+\cdots
$$

只能直接看见 $|a_2^2-a_3|\le1$，想要的 $-a_2$ 偏偏躲在平移里。改作 $g(z)=\sqrt{f(z^2)}=z+(a_2/2)z^3+\cdots$（取原点处导数为 1 的分支），再取倒数，$-a_2/2$ 就坐到了 $1/\zeta$ 上，于是 $|a_2|\le2$。

对同一个 $K$，第一回得到 $\zeta-2+1/\zeta$；第二回得到 $\zeta-1/\zeta$。面积预算都恰好用满，第二回才直接检出二次系数。代价是要证明开方后仍不重叠；不能拿不合前提的 $p$ 套这一步。

[后续路线](../../routes/complex.md)补齐面积和开方的依据，再用漏掉的点问覆盖半径。这里的代数比较是重构，不声称作者曾用这两张图做同样的算量对照。限次数后，连「最坏的图总能旋转成实系数」也会在三次就出错，见[两行整数的反例](../evidence/complex-check.md)。
