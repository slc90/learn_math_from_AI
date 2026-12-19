# 旧题回访 · 先看量词，再看版本

[研究地图](../map.md#symbols) · [名单与变形](../map.md#extend)

**2026-12-19**，回访 12 月 18 日原有的八题和六题。每题只追一个容易读过头的判断。下列月份均指 2026 年，另标年份的除外。版号按当日可见的提交史，刊期按出版方或注明的作者题录。所列版本页未见比下述更新的替换或撤回；这不排除另发的勘误或不同题名的后续工作。定位到定理表示读了该处的陈述，不表示复证了整篇。

## 改写算纸：到底改了哪条规则？

- **[两张纸分十三份](../cases/fractions.md)**　Kovač–Tang [提交史，07-30 → 08-04 v2](https://arxiv.org/abs/2607.28387)与 [v2 p.3 定理 1](https://arxiv.org/pdf/2607.28387v2#page=3)：无论分母能否重复，对每个正有理数都能先选定一个最优前缀，再任取续写长度。唯一性说的是余量的贪心解。复查[形式化仓库的边界说明](https://github.com/VjekoKovac/lean-egyptian-underapproximations/blob/ed9114b4e85f9047eeb816c25fb04dd57f7438ed/docs/source-map.md#L46-L48)，余量 1 时可用 $1/2+1/3+1/6$，让终止分母严格大于前一项。修补在仓库，不是论文 v3；未重跑 Lean。

- **[四颗豆子分堆](../cases/number.md)**　Rolen 等的 [09-03 v4 题录](https://arxiv.org/abs/2006.16195)只说录用，[12-03 在线刊本 §1，式 (1·1) 前、定理 1·3](https://www.cambridge.org/core/journals/mathematical-proceedings-of-the-cambridge-philosophical-society/article/cranks-for-ramanujantype-congruences-of-boldsymbolkcoloured-partitions/FBF837E8D7BA10ACB4F7BBEE5A9439AC)可直接核正文。刊本仍把 $M(0,1)$ 印作 1；展开乘积的一次项为 $\zeta+\zeta^{-1}-1$，中间权重应读作 $-1$。这是按乘积校读，不是作者勘误。整除结论另限于定理 1·2 的数列且须过 (i)、(ii) 两关，不因这个符号就作废。

- **[让十格空出素数](../cases/primes.md)**　Ding–Li–Zhang [12-07 → 12-14 v2](https://arxiv.org/abs/2612.11137)，[p.4 定理 1.4 及式 (1.3)](https://arxiv.org/pdf/2612.11137v2#page=4)。固定 $C>0$ 后，对每个充分大的实数 $X$，在 $(X,2X]$ 至少有 $c(C)X/\log X$ 个素数 $p_n$，左右相邻间距在**同一中心**都严格超过 $C\log p_n$。这比只找一个大空档多了频率保证，但不能令 $C$ 随 $X$ 增大。复查到 [§7.3 的双侧截断](https://arxiv.org/pdf/2612.11137v2#page=35)，没有独立验证矩估计。

- **[只给三根中的一根](../cases/roots.md)**　Bhattacharya–O’Desky [版本史](https://arxiv.org/abs/2310.17831)：[2023-10-27 v1 首页](https://arxiv.org/pdf/2310.17831v1#page=1)固定二次项系数为 $-1$；[12-04 v2 首页定理 1、2](https://arxiv.org/pdf/2310.17831v2#page=1)把不限迹和迹一并列，主量级分别为 $H^3\log H$ 和 $H^2\log H$。这里首一整系数不可约三次式的三项系数绝对值上限依次是 $H,H^2,H^3$，不是全都用 $H$。核的是多项式计数，未凭这两式裁定平移等价类的次项争议。

- **[一行配方](../cases/polynomials.md)**　[04-27 刊本定理 6.3](https://www.cambridge.org/core/journals/forum-of-mathematics-sigma/article/on-odd-powers-of-nonnegative-polynomials-that-are-not-sums-of-squares/7C4BAF1C7EBA17DE741C36DB40691412)给 Motzkin 族的可行区间 $(-\infty,c_k]$，$c_k<3$ 且非降。Baldi 等 [02-01 v1 摘要](https://arxiv.org/abs/2602.01191)没有写全限制；[p.2 定理 1.2](https://arxiv.org/pdf/2602.01191v1#page=2)明定非负且**不是**平方和的三元六次齐次式，才用实 $\delta\ge9$ 判定所有奇次幂均不成平方和。故趋于 3 仍按卡中分情形推论读，不是刊本直接给出；[12-11 凸性稿的范围](https://arxiv.org/abs/2612.18636)也不保证逐步严格递增。

- **[两张收成单](../cases/algebra.md)**　Shah–Urschel [08-19 → 08-31 v4](https://arxiv.org/abs/2608.19189)，[pp.5–6 定理 2.3、例 2.4](https://arxiv.org/pdf/2608.19189v4#page=5)。同一条定理结尾给每行、每列各至多两个非零元时的增长因子上界 2；开头的构造却应代 $k=2$ 才得到**三**个非零元的上限，因为那里写的是 $k+1$。对 $n>2$，由 $r^2=r+1$ 得到增长为 $r^{n-1}$ 的部分选主元实例；这是存在例，不是该稀疏类的最大值公式。

- **[一条开关岔路](../cases/identities.md)**　[Ma–Yue 10-17 v2](https://arxiv.org/abs/2610.21605)之后，[Gao 12-14 v1](https://arxiv.org/abs/2612.22149) 的 [pp.2–3 定义、定理 1.2、推论 1.3](https://arxiv.org/pdf/2612.22149v1#page=2) 给出核对因子的简便办法：添一个对加、乘都吸收的新元素，对应把 $M_2$ 加入生成簇，前后有限基性等价。这里不必假设加法幂等，仍规定加法交换，语言只有两个二元运算。推论里不是 $D_2$，所以不能用它消去旧卡的反向例，最小阶也未由此确定。

- **[按格选分数](../cases/revisions.md)**　Wang [06-23 → 08-24 v4](https://arxiv.org/abs/2606.24972)，[定理 1.1 末句与推论 1.2 后的例子](https://arxiv.org/html/2606.24972v4)。有理性迫使每个足够晚、$N^\theta\le W\le N$ 的窗口都有至少 $cW$ 个选中位置，$0<\theta\le1$ 先固定。稿中允许起点门槛依赖集合，密度常数则只依赖底、多项式、指数及清分母后和的最简分母中与底互素的部分。用 $S=q\mathbb N$ 让密度降至 $1/q$，可见不能把分母条件一并删掉。此处核纸面量词，未据此断言形式化已证明相同的一致性。

## 名单与变形：哪里必须固定同一个对象？

- **[收第一张冲突卡吗](../cases/logic.md)**　Le Houérou–Patey [06-11 v2 记录](https://arxiv.org/abs/2509.03688)，[pp.12–13 推论 3.5、3.6](https://arxiv.org/pdf/2509.03688v2#page=12)：前一条说在 $\mathsf{RCA}_0$ 上加 $\mathsf B\Sigma^0_2$ 不足以推出有界二元 Ramsey 命题；后一条才把「对每个实例 $f$ 有一个相对于 $f$ 可计算的解」与 $\mathsf I\Sigma^0_2$ 对应。量词没有给所有 $f$ 共用的程序。[作者发表目录首条](https://lehouerou.fr/publications/)确认 JSL 在线刊行；本次只核到刊本题录，不把预印本页码或反色疑点移到刊本。

- **[珠盒换名](../cases/foundations.md)**　Venkataramani [07-24 v1](https://arxiv.org/abs/2607.22196)，[pp.12–13 定理 7.10、推论 7.11、定理 7.12](https://arxiv.org/pdf/2607.22196v1#page=12)。在同一三元盒模型、同一个集合上，二元组限每色两次时仍能找无限彩虹集；限三次可失败。若维持两次而改染三元组，把跨两个盒子的三元组与两盒内的补集配成一色；无限候选集会包含两整盒，因而撞色。这个反例只排除一个蕴涵方向，反向不能靠交换上下标得到。

- **[抽查灯盘](../cases/neighborhoods.md)**　Tkachuk [原刊题录、定理 3.6 和推论 3.7](https://link.springer.com/article/10.1007/s40879-026-00949-7)明确区分 12-17 在线与 2027 年卷 13 第 2 篇。每个可数子积都具有 $\kappa$-Fréchet–Urysohn 性质时，全积和相对给定点只改可数坐标的子空间都继承它；推论还允许把后者的改动上限改成任一无限基数。这里从**开集**内取列逼近闭包点，不能换成任意子集；没有用刊期重判特例优先权。

- **[跟着一个洞](../cases/persistence.md)**　Ali–Needham [12-02 v1](https://arxiv.org/abs/2612.04235)，[pp.19–20 定理 4.4、推论 4.5](https://arxiv.org/pdf/2612.04235v1#page=19)。在文中矩形可分解类内，取交错距离所定义的路径长度下确界才得到瓶颈距离。推论沿用的反例恰好便于验读：普通交错距离是 1，瓶颈距离是 2，因此类内路径也至少长 2。参数个数至少为二时，这排除了原距离本来就是长度距离的读法；不是任意多参数模的分类结果。

- **[给箭头添一根轴](../cases/stable.md)**　Hu–Opie [08-24 v1](https://arxiv.org/abs/2608.23488)，[首页定理 A](https://arxiv.org/pdf/2608.23488v1#page=1)与 [pp.21–22 定理 5.22](https://arxiv.org/pdf/2608.23488v1#page=21)。把原稿的 $n$ 读作秩，不是底空间复维数。奇数 $n\ge3$、底为 $\mathbb{CP}^{n+2}$，给定约化复 K 类，先验 $c_{n+1}=c_{n+2}=0$ 才有代表；非空时计数还看秩模 24 和前两陈类模 12。秩 5 对应射影七维，落在 5.22 的模 8 分支。这里只回核计数条件，未把新表与旧表之差当作作者已发勘误。

- **[绳结换一处上下](../cases/topology.md)**　Lee [10-18 v1](https://arxiv.org/abs/2610.25430) 的 [p.3 定理 1.3](https://arxiv.org/pdf/2610.25430v1#page=3) 排除 $13n1587$ 在任一最简图上一换就把剩余解结数降到 1 或 0。它本身不排除 14 交叉图。[Hexagon 版本史与来源声明](https://hexagonmath.org/2612.00402v2)页首沿用 12-04，版本史列 12-06 v2；[v2 p.1 定理 1](https://hexagonmath.org/pdf/2612.00402v2#page=1) 才报告该结和 $13n3370$ 的两换最小图都要 15 交叉。两套程序共用平面图枚举和结识别工具，平台未记人工核验；未重放穷举，仍只作线索。
