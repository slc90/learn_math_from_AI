# 只改一个系数，要把整张表从头算一遍吗？

已经算出各处怎样响应外来的电流。只在一处并上一条通路，旧响应表还能用吗？

**出处 · 2026-12-18。** Jack Sherman 与 Winifred J. Morrison，[*Adjustment of an Inverse Matrix Corresponding to a Change in One Element of a Given Matrix*](https://doi.org/10.1214/aoms/1177729893)，1950，pp. 124–127。核读[卷 21 数字本](https://archive.org/details/dli.ernet.4121/page/124)的 [OCR](https://archive.org/download/dli.ernet.4121/4121-The%20Annals%20Of%20Mathematical%20Statistics%20Vol-xxi_djvu.txt)，搜大写题名：§1 明说要免去重算逆矩阵，处理的是**一个元素**；§§3–4 有四阶例、改变量 0.4，并指出分母为零时新矩阵奇异。OCR 下标混乱，不据此誊写原矩阵，也不据通名断言一般秩一公式的首创权。

电路来自 W. W. Hager，[*Updating the Inverse of a Matrix*](https://web.tecnico.ulisboa.pt/~mcasquilho/acad/or/ftp/1989SIAM_Hager.pdf#page=5)（1989），§4，pp. 225–226，式 (11)–(12)。他改两节点间的电阻；下面改接地支路，并把流出电流记为正，数值是我们选的。

**同一题，两种算法。** 电流等于电导乘电压。两个节点各注入 1，各自接地，电导分别是 $1,a$，其中 $a>0$。第二处再并一条电导为 1 的支路。只看第二处：

- 重算：$(a+1)x=1$，所以 $x=1/(1+a)$。一次加、一次除。这么小的题就该直接解。
- 借旧表：原电压 $y=1/a$，每少供一单位电流就少 $z=1/a$ 的电压。新支路分走电流 $\theta=x$，故 $x=y-z\theta$。先求 $\theta=y/(1+z)$ 再算 $y-z\theta$。在这里是绕远；在大网里 $\theta$ 仍是一个数，$y,z$ 却能代表整网响应。

**三位有效数字实测**（十进制，每步取最近，平分取偶）。$a=1$ 两法都得 $1/2$。换成 $0.001$，旧表给 $y=z=1000$；$1+z$ 被舍成 $1000$，于是 $\theta=1$，末尾相减得 **0**。直接算得 **1**，真值 $1000/1001$。错在把本来不同的两个大数算成一样；最后那次减法本身完全精确。这个分母很大，排除零分母并不能保证算得准。

[标准库复演](../evidence/numerics-update.py)还在同一题上试了两种修正；[沿电路追到稳定性与 2026 年论文](../../routes/numerics.md)。这是把现代算法缩成手算，未复现论文的大型计时实验。
