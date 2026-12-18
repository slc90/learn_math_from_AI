# 光走两条边，怎么会比走底边快？

[先试两条路](../../routes/light.md) · [原算、反例、时空与版本](../evidence/light-check.md) · 核查 2026-12-18。

**当时的问题。** 据费马转述，收信人怀疑三角形的两边怎能和底边一样短。他在上下两层通行难易比为 $2:1$ 的假想例子里，比较的是时间：直行 $10/2+10=15$，过界点偏一格则为 $\sqrt{117}/2+\sqrt{85}<59/4$。只要驳倒直行最快，这招就很好；可他要胜过**两侧所有**别的过界点，还担心繁算后所得比例经不起观测。自述最初面对四个根式，后来减到两个。

- 史料：P. de Fermat 致 La Chambre，编者标作 [1 janvier] 1662，[法文第 990 号](https://www.dbnl.org/tekst/huyg003oeuv04_01/huyg003oeuv04_01_0044.php)，收入 Huygens《Œuvres complètes》IV（1891），pp. 76–78。读的是校订抄本文字，不是亲笔。紧接着的[第 991 号](https://www.dbnl.org/tekst/huyg003oeuv04_01/huyg003oeuv04_01_0045.php) p. 80 甚至让不肯接受有限传播时间的人改比阻力。不能把 2:1 当作实测光速。
- [拉丁文第 992 号 *Analysis ad refractiones*](https://www.dbnl.org/tekst/huyg003oeuv04_01/huyg003oeuv04_01_0046.php)，pp. 81–82，**换题设**：已给入射线，取折点为圆心，让两段等长，反求出射方向。两次平方仍费工，[补算](../evidence/light-check.md#projection)得折射比。惠更斯则把推理倒过来：从波的传播推出正弦比，按垂线投影比较任一别路，证全局最短时间。他明确提及费马。见 C. Huygens, *Traité de la lumière*（1690），S. P. Thompson [英译 *Treatise on Light*](https://www.gutenberg.org/cache/epub/14725/pg14725-images.html)（1912），III，pp. 35–39、42–45。

**复演与修正。** 换回原端点，加试偏五格，胜过偏一格，却仍输给偏约 4.946 格。平界面、分段匀速、穿越一次，时间严格凸才把驻定升级为唯一最快。改放[平滑慢环](../evidence/light-check.md#barrier)，同一对端点至少五条驻定路、至少三种到达时间。这里是自造反例和证明，不是观测。再在[史瓦西外部](../evidence/light-check.md#clock)算两条光线，晚到的一条连局部最小也不是。共用的是到达时间的变分，不是把慢介质当作引力来源。

**研究反查。** [版本和条件](../evidence/light-check.md#papers)：Javaloyes 等 v3（2026-11-10）问界面两边怎样接，Caponio 等 v1（2026-10-02）问局部改动如何保证多条光路。接得上不代表全程最快；按目标数加大屏障也不等于一个固定模型里有无穷多解。尚缺一般网格加细时的收敛控制；不从这里外推成像亮度、探测能力或场方程的解法。
