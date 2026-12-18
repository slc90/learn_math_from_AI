# 指针指到了，为什么还得管它？

屏幕上的指针恰好压在目标上。光看这一帧，它可能停稳了，也可能正在飞快穿过目标。要修正的是看得见的偏差，还是决定下一帧的东西？

**出处 · 2026-12-18 核读。** J. Alberto Alvarez-Martin、Thomas Doublein、Henrik Gollee、Jörg Müller、Roderick Murray-Smith，[*Understanding the variability of pointing tasks with event-driven intermittent control*](https://doi.org/10.1016/j.ifacol.2022.11.073)，2022，pp. 323–328。[作者接收稿，§4 式 (3)–(4)](https://eprints.gla.ac.uk/275388/2/275388.pdf#page=4)把手臂–鼠标的机械部分近似成单位质量、低摩擦的物体，状态为位置和速度，输出仅位置。连上前级是四阶模型。下面只取其中二阶这一块；换成固定目标和整拍指令，不推断人真按此操作。

**旧问题确实分两问。** R. E. Kalman，*On the General Theory of Control Systems*，1960 年莫斯科 IFAC 大会。[电子目录](https://doi.org/10.1016/S1474-6670%2817%2970094-8)列 pp. 491–502；以下按[扫描本](https://www.control.utoronto.ca/~broucke/ece557f/kalman.pdf#page=3)版心 pp. 481–492 定位。

- p. 483 式 (19)–(20) 从有限时间归零问起；[p. 485 定理 I、图 2 下](https://www.control.utoronto.ca/~broucke/ece557f/kalman.pdf#page=5)在单输入离散情形给出最快归零的状态反馈，也直说可能无法即时测全状态。式 (33) 后讨论宁可多用几步而省能量。
- [p. 487 式 (46)–(52)](https://www.control.utoronto.ca/~broucke/ece557f/kalman.pdf#page=7)另问从过去的输出能知道状态的哪些线性组合，先谈无输入、单输出的情形；p. 488 图 3 用预测和实测的差纠偏。这不是说只乘**此刻**的输出就能控制。

**自己试一回。** 每拍把速度从 $v$ 均匀改到 $v+u$，位置增加平均速度 $v+u/2$。从位置 0、速度 1 出发，只求下次位置仍为零，取 $u=-2$ 正好；但速度变成 $-1$。继续这么算，会在每帧都拍到零，拍不到帧间的往返。若改成两拍后停稳，依次取 $-3/2,1/2$，位置为 $0,1/4,0$，速度为 $1,-1/2,0$。反而是中途偏离的那条停了。

速度从何而来？若知道上拍没加速，上一帧在 $-1$ 或 $1$ 就能判方向；若不知道上一拍做了什么，连两次拍到零都不够。[接着走：记忆、反馈和两种“静态”](../../routes/control.md) · [分数复算](../evidence/control-cursor.py)。
