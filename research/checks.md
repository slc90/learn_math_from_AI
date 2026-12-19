# 想复查一句话，从哪里动手？

**先找一句可能算错的话。** 比如「加一座 AD 后有 416 条路」。去[七桥卡](cases/bridges.md)看计数约定，再运行[小图枚举](evidence/bridges.py)。如果你算出 52，先别改程序：你把同一对陆地间的两座桥当成了同一座吗？计算可以查重数，不能替我们决定该数什么。

## 离线自检

用 Python 3.11 或更高版本的标准库，在仓库根目录运行。页面和图直接看即可，不用装 Python。以下命令都不取回论文、安装软件或执行作者的附件。

```text
python -I -B -S -X utf8 research/evidence/bridges.py
python -I -B -S -X utf8 research/checks.py
```

第二条只读文件。[自检程序](checks.py)从首页查可达性，核对相对链接、页内锚、折叠、表格列数、公式定界符和花括号、代码围栏、插图说明与矢量图的内部引用。它还查一件容易漏的事：即使所有链接都能打开，题目也可能被送到另一组。因此选择页、地图和试走簿要逐组对得上，每题能回到本组，题面与对应的史料卡要能互相找到，[分支索引](fields.md)与覆盖表各收全卷每题一次，史料索引的题卡、档案和总数也要能对上实际文件。

这些规则只针对本仓库的写法。检查通过不保证所有设备都能正确排版，也没有向外站逐一发送测试请求。

需要重放文件中的算例时，先读过 `research/evidence/` 中的脚本，再按需选下面**一条**。`--replay` 会逐个启动该目录下的 Python 文件；保留断言，不能把消掉断言的运行当复算。换到陌生修订后请先重新检查文件；隔离导入路径不等于沙箱。

```text
python -I -B -S -X utf8 research/checks.py --replay
python -I -B -S -X utf8 research/checks.py --replay --table 表.txt
```

两条只差一份输入。第一条应报告 98 份通过、另跳过[控制证书](evidence/control-certificate.py)。第二条需自行把 [Hao v1 附录 A](https://arxiv.org/html/2612.25952v1#A1) 的两张整数表按原行序录入本地纯文本，先 15 行各 7 个，再 14 行各 10 个，空白分隔，不含表头、页码。最后一项为 110。可单独把表文件名传给该脚本；应有 35 个正主元，行列式模 1000000007 为 642150018。余数只能查抄写，正定来自未取模的符号检查。[原问题和证明范围](../routes/control.md)另看。

## 2026-12-18 的复验范围

- **可独立运行的文件：** 48 份，含上述证书。最值得改动输入看看的几份：[两屋的门挪一格](evidence/return-check.py)、[人数相同，树形改变](evidence/seats-height.py)、[同一张表换演化规则](evidence/cohorts-check.py)、[圆片改为允许旋转](evidence/convex-coins.py)。
- **随推导给的短算例：** [进位](evidence/revisions-audit.md)、[复三次](evidence/complex-check.md)、[对局两段](evidence/games-check.md)、[七步预算](evidence/series-check.md)共五段，逐段另行复算。程序不从 Markdown 提取并执行代码。
- **不靠多跑几次解决的事：** 有限抽查不证明连续或无穷情形；能核某个公式、某个版本的定理陈述，未必读过整篇证明。[出版、预印、修订、撤回及取不到的原文](index.md)按条记录。没有把静读形式化文件当成本机重建，也没有用学习者的名义填写反馈。

## 如果想质疑一项新推导

先看题目约束有没有被换掉。以[拱窗](../routes/analysis.md)为例，以下几层都是项目内的重构或推演，有些有精确的历史先例；不能因为同一段程序通过，就一起当成已发表的结论。

1. [一维全点数](evidence/analysis-sharp.md)：先套一个点，再删掉那个点。核查跨缺口的斜率条件、误差的下确界和实际取到是三件事。
2. [双点](evidence/analysis-pair.md)与[一般点列](evidence/analysis-many.md)：先看两点间为什么比「距最近测点的平方除二」更低，再查驻点怎样消掉本来不准读取的梯度。对所有域取下确界，不是给每个固定域一套最优公式。
3. [另加高度、坡度限制](evidence/analysis-limits.md)时看截顶权；[立方体上的候选锐常数](evidence/analysis-constant.md)则可单独核，不依赖一般域的化约。概率只用于找布局。在一处维数上算出的相近浮点数不能替代极限证明。

对其他支线同样先找可击破的例子：[树高界](evidence/seats-height.md)先固定树形再选权重，[两个复变量](evidence/several-kernel.md)先固定切片或路线，[转动拉回](evidence/rotations-endpoint.md)先看角向权重。要记录反驳，请留下对应版本、具体公式和一组能区分两种说法的输入。
