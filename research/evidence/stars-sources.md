# TRAPPIST-1 e：哪一部分是从星光量出来的？

[案例](../cases/stars.md) · [动手路线](../../routes/stars.md) · [标准库核算](stars-check.py)。2026-12-18 初查、同日二刷。英文。按 [MSC2020 第 205 页](https://zbmath.org/static/msc2020.pdf#page=205)取 85A20 行星大气、85A35 统计天文的交界：辨认星光中是否有行星大气的痕迹，不推演轨道（70F15）。这是选材定位，并非给下列论文代填分类。

## 一、为什么不能直接开平方

- **旧测量量了什么。** Gillon 等，[Seven Temperate Terrestrial Planets around the Nearby Ultracool Dwarf Star TRAPPIST-1](https://doi.org/10.1038/nature21360)，Nature 542 (2017), 456–460。[存稿 v1](https://arxiv.org/abs/1703.01424v1) 2017-03-04；PDF pp.3、8–9、11–12。表 1 的 e 栏记了 7 次不同凌星，图 1c 合并的是其中斯皮策的 **2** 次。取表 1 的 $(R_p/R_*)^2$ 行，百分数乘一万变成 ppm；不是把全部观测等权平均。
- **上游已知的限制。** Rackham、Apai、Giampapa，[The Transit Light Source Effect](https://arxiv.org/pdf/1711.05691v3#page=2)，2018-01-24 v3，pp.2–3、图 1。恒星自转时总光变化很小，也可能有始终存在的暗区。本文方格是对此的简化演示，不是他们的星斑分布拟合。只量深度有歧义，不等于完整光变曲线无用：Morris 等 [Robust Transiting Exoplanet Radii…](https://doi.org/10.3847/1538-3881/aad3b7)（[2018 v1，p.2，式 2](https://arxiv.org/pdf/1807.04886v1#page=2)）把影响进出时长的半径比与从深度读出的半径比分开；模拟恢复依赖信噪比、星斑分布和临边昏暗约束。
- **同星、同一行星、四次独立拟合。** Espinoza 等，[JWST-TST DREAMS: NIRSpec/PRISM Transmission Spectroscopy of the Habitable Zone Planet TRAPPIST-1 e](https://doi.org/10.3847/2041-8213/adf42e)，2025-09-08 ApJL 990 L52，[v1](https://arxiv.org/abs/2509.05414v1) 于 09-05 提交。PDF pp.5–7 图 1、表 1、§3.1：取白光深度行四列，未取 Combined；日期及上下误差见[重绘图](../figures/stars-depths.svg)。多套处理对照见附录 A 图 A1，那里是已减中位数的**相对光谱**。§5 限制某些以氢为主的大气，不排除所有大气。p.16 明列 [MAST #1331 观测](https://doi.org/10.17909/yzwd-vq54)和[数据、图及脚本入口](https://doi.org/10.5281/zenodo.16125662)。

## 二、拿 b 当参照，实际改善了多少

Allen 等，[JWST TRAPPIST-1 e/b Program: Motivation and First Observations](https://doi.org/10.3847/1538-3881/ae28cb)，2026-01-22 AJ 171 105；[2025-12-08 v1](https://arxiv.org/abs/2512.07695v1) 只注已接收。看[正文](https://arxiv.org/html/2512.07695v1) §§III–IV，数据入口为 [MAST #6456](https://doi.org/10.17909/6p0w-fa37)。这里是 **2024 年新观测**，不是给 2023 年四次补配 b。表 2 读 e 和 b 的中点（BJD TDB，天），不取中间 d 栏。

| 日期、编号 | e | b | 差乘 24（小时，按印出值） | 看什么 |
|---|---:|---:|---:|---|
| 07-05，1 | 2460496.637930 | 2460496.872697 | 5.634408 | 图 3，耀斑打断 e 的离场，恒星还可能变了样。 |
| 07-11，3 | 2460502.738577 | 2460502.916128 | 4.261224 | 图 4–5，约 4.7 微米隆起。查过背景、像宽、位置等，没锁定原因。 |
| 12-10，15 | 2460655.257098 | 2460655.512395 | 6.127128 | 图 6，检验相除后有无改善。 |

**手查图 6。** 作者将 $D_e/D_b$ 乘 b 深度的中位数，使之回到原尺度。相除也加大误差，故不只看点距直线有多远。他们比较水平线与允许邻近波长一起起伏的模型（高斯过程），报告两者对数证据之差，正值偏好水平线。逐行抄[左两列](https://arxiv.org/html/2512.07695v1/t1_gp_fig.png)：NE 13.0→20.7，NA 2.9→16.5，CC −3.0→21.1，AB 21.3→22.0，KS 8.5→24.9。五行都上升，却只有一行从负到正。统一光变拟合后，右两列中 NE 变成 −2.8→15.7。**改善的方向比改善的大小可靠**；五套处理用同一批光子，不能当五个独立发现，更不能把数字当作检出大气的标准差。

## 三、对这把新尺的反查

- **参照自己会不会挑颜色？** [Gillon 等，No Thick Atmosphere around TRAPPIST-1 b and c from JWST Thermal Phase Curves](https://www.nature.com/articles/s41550-026-02806-9)，Nature Astronomy，2026-04-03，摘要：15 微米热相曲线不支持 b 上的厚大气。这给选 b 提供独立理由，不保证其每个近红外波段都无特征。
- **路径够相像吗？** Glidden 等，[Leveraging Impact Parameter to Mitigate the Transit Light Source Effect](https://doi.org/10.3847/2041-8213/ae9b0a)，ApJL 1008 L48。对读 [2026-08-20 v1](https://arxiv.org/html/2608.20450v1) 与 [09-08 v2](https://arxiv.org/html/2608.20450v2) 附录 A 式 A10–A15，面积权重和 0.404 结论不变。§II 假定轨道对齐、南北对称，略去临边昏暗变化；取 ±15° 对应 0.259 **是为了分开内外行星的示例**，不是观测拟合出的斑区边缘。Allen 表 2 的投影距离参数 e 为 0.172、b 为 0.069，路径中心同带但并不重合。
- **同一颗恒星的另一场试验。** Peacock 等，[Atmospheric Characterization of TRAPPIST-1 h and Its Active Host Star](https://iopscience.iop.org/article/10.3847/1538-3881/aeb943)，AJ 172 347，2026-11-26，§6。h 的第一次观测污染强；150 天后同时看到 h 和 b，二者都没显示明显污染。第二次用 b 看不出多少校正收益，不能拿它补救第一次。不是 e 的独立重复。
- **仪器慢慢变钝，能解释星光变化吗？** Amaro 等，[Unlocking HST’s Stellar Treasure Trove](https://arxiv.org/html/2612.17311v1)，2026-12-10 v1，§III 图 4 后。哈勃九期档案，最亮和最暗两期相隔约 1.6 年，宽带亮度相差约 1.07%。回查 [WFC3 数据手册 §9.3 图 9.12](https://hst-docs.stsci.edu/wfc3dhb/chapter-9-wfc3-data-analysis/9-3-spectroscopy)：G141 年灵敏度降幅 $(0.061\pm0.007)\%$，乘 1.6 约 0.10%，单靠这项不够。不能排除一切系统误差，更不能把另一台仪器的多年星光变化当作韦布的六天凌星深度差。

## 二刷与止步处 · 2026-12-18

重开 Espinoza、Allen、Glidden 的 arXiv 版本史与关键图表，按题名、编号加 `erratum / correction / withdrawn / retraction` 查 arXiv、IOP 及公开索引，三篇分别核到 v1、v1、v2 和上述刊本，未找到会改变本卡的后版、勘误或撤回。再查 `TRAPPIST-1 e/b`、`15 close transits`、`19 transits`、`6456 9256` 及 11 月下旬以来的同星进展；Amaro 仅核到预印本，未查到正式刊本。这是定向检索，不保证穷尽。

**二刷改变了一处判断。** [GO 6456](https://www.stsci.edu/jwst-program-info/program/?program=6456)、[GO 9256](https://www.stsci.edu/jwst-program-info/program/?program=9256) 的项目页已列完成。不能从 Allen 只报告三对推出其余尚未观测。另见 David Jimenez Alba 的 [2026-12-10 个人分析记录](https://skydex.org/trappist-1-e-jwst)，自报处理 19 次、其中 15 对；未核到其存档内容或同行评审，列作线索，不采用其分子上限。未查到 Allen 团队全套配对分析的正式论文；原文 15 对的检出能力是附条件的模拟预测。

只按表和图核算、按模型试走，不下载观测文件，不重做校准、后验或大气反演。下一次先找全样本的纳入表，按耀斑是否打断凌星分开，再看校正是否仍能稳定改善；不能只挑编号 15。
