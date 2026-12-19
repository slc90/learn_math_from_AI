# 从目录倒查：哪些问题还没人带路？

2026-12-18，按[探索约定](../EXPLORATION.md)回查 `routes/`。首查 51 条，[四处缺口](#changes)各补一个独立问题后用同一套目录复查，当时有 55 条。12 月 19 日起，在原表就地补入能独立开读的新问题；以下「首查」和「原判」保留当时的语境。先看能亲手做什么，再对目录。**实**＝该方向至少有一个能复演的困难、转折和检验，不代表学完一科；**接**＝用到工具或模型，还没把它本身当问题纵向追；**旁**＝有专门核算或文献抽查，但不是独立试走；**空**＝未找到代表。等级只对所列问题有效，不替代[前沿核查](map.md)，更不是学习反馈。

最容易漏看的是 **多复变**；最容易多算的是**把同一个例子换名再报一遍**。例如，拿掉月亮仍能问中心力轨道，拿掉恒星表面亮度差却会丢掉一项凌星测量偏差。后者才是此处独立的天文学问题。

## 一、按大会的二十节找入口

对照 IMU [2023 年结构委员会报告 §4，印页 11–23](https://www.mathunion.org/fileadmin/IMU/Publications/CircularLetters/2023/IMU%20AO%20CL%208_2023_StructureCommitteeReport2023.pdf#page=11)及[2023-10-09 采纳函](https://www.mathunion.org/fileadmin/IMU/Publications/CircularLetters/2023/IMU%20AO%20CL%208_2023.pdf)。以下是 ICM 2026 **分节**的中文简记，不是逐场讲演或按名额排课。每条路线只在这里或表后列一次；一节可以既有实题又有空白。

| 节 | 能重做的一个判断 | 不能据此认领的部分 |
|---|---|---|
| 1 逻辑 | [冲突卡](../routes/logic.md)的首选能否算出、[盒子](../routes/foundations.md)的名单是否存在、[机器声明](../routes/formalization.md)谁先选界；[模型论](../routes/definable.md)问可定义曲线的有理点增长；[证明论](../routes/proofs.md)比有切、无切与共享 | 读量词不等于重验整库；o-极小性不代表一般模型分类 |
| 2 代数 | [消元](../routes/algebra.md)、[恒等式](../routes/identities.md)、[换根](../routes/roots.md)、[配方](../routes/polynomials.md)；[编辫](../routes/braid.md)要两条交叉路径给同一张表；[算术张量几何](../routes/tensor.md)从接线追问逐点线性变换的代价；[范畴论](../routes/gluing.md)合图能否唯一接下相容委托；[同调代数](../routes/exactness.md)张量后缺哪一项；[有限群表示](../routes/characters.md)看阶梯张量平方的成分 | 局部环反例不替代一般模的结构理论；编辫不替代全部量子群 |
| 3 数论 | [单位分数](../routes/fractions.md)的限额、[分拆](../routes/number.md)的余数、[长素数间隙](../routes/primes.md)的覆盖；[算术几何](../routes/heights.md)数有理点投影的像；[代数数论](../routes/ideal.md)从非主理想到类群；[模形式与基变换](../routes/modular.md)核对 Hecke 作用及素点 | 已算一例局部基变换，未证明一般自守提升和互反律 |
| 4 代数与复几何 | [曲面上的直线](../routes/intersections.md)随参数绕圈后是否换位；[双圆盘](../routes/several.md)的孤立缺口能否填；[概形与点簇](../routes/scheme.md)看碰撞保留的方向；[层上同调](../routes/sheaf.md)查局部表达能否拼合 | 只在具体域看函数延拓，不代表一般复流形 |
| 5 几何 | [剪拼](../routes/geometry.md)、[曲率](../routes/curvature.md)、[凸集覆盖](../routes/convex.md)与[位置和动量的窗口](../routes/symplectic.md)：局部数据能否担保整图，体积能否判嵌入；[几何流](../routes/curves.md)比较面积消耗与奇点；[整体分析](../routes/paths.md)用路径空间读临界点；[接触几何](../routes/contact.md)数 Reeb 弦的端点 | 辛嵌入和接触弦不是同一问题；一致凸的维数与边界条件均不可略 |
| 6 拓扑 | [邻域与序列](../routes/neighborhoods.md)、[绳结换交叉](../routes/topology.md)、[洞的延续](../routes/persistence.md)、[添一维后消去](../routes/stable.md)；[同伦论](../routes/homotopy.md)追 Hopf 类升维后剩什么 | 向量丛的稳定消去与球面的稳定同伦是两问；算到首个正稳定茎，不是一般分类 |
| 7 李理论及推广 | [转盘](../routes/symmetry.md)的权与[异轴旋转](../routes/rotations.md)的括号、矩阵块：何时只乘标量不够；[非紧群表示](../routes/unitary.md)追平移和伸缩如何表示 | 仿射群有独立例，未走一般半单李群的酉对偶分类 |
| 8 分析 | [求积](../routes/analysis.md)、[测度](../routes/measure.md)、[单叶映射](../routes/complex.md)、[级数修正](../routes/series.md)、[可和法](../routes/averages.md)、[最近点](../routes/spaces.md)、[交换关系的修复](../routes/operators.md)：逐点表现能否给统一保证；[调和分析与 Kakeya](../routes/kakeya.md)量多方向重叠；[势论与容量](../routes/potential.md)从外部测量比较集合；[特殊函数](../routes/special.md)用权和递推追零点；[谱与逆谱](../routes/spectrum.md)看夹住哪颗珠子才能还原 | 酉对的提升问题不代表一般算子代数分类 |
| 9 动力系统 | [带出口的翻倍](../routes/dynamics.md)：存活比例和永不逃逸的集合各怎样变；[遍历论](../routes/ergodic.md)比较时间平均和空间平均 | 无理旋转有具体速率，未走一般遍历分解或刚性理论 |
| 10 偏微分方程 | [热环与细棒](../routes/heat.md)：换边界会抹掉哪种模式，单点能否看见；[守恒律与激波](../routes/shocks.md)比较弱解和熵解；[随机热方程](../routes/noise.md)查模式叠加能否逐点读 | 标量熵解不等于一般系统的正则性；随机热方程只及加性例 |
| 11 数学物理 | [磁铁分界](../routes/physics.md)辨计数漏项、[成对测量](../routes/quantum.md)辨经典与量子界、[光路](../routes/light.md)辨驻定与最快；[格点规范场](../routes/gauge.md)看双环的关联；[动理学极限](../routes/kinetic.md)追从粒子到方程的相关 | 格点问题只开了量子场论的一扇窗；不含一般连续极限和引力场方程求解 |
| 12 概率 | [集卡](../routes/probability.md)看相关、[随机游走](../routes/randomwalk.md)分清首返、重访和等待；[随机分析](../routes/variation.md)比较分割下的二次变差；[金融数学](../routes/pricing.md)算离散鞅与复制界 | 已有布朗运动与符号桥，不涵盖一般半鞅和跳过程 |
| 13 组合 | [接桥路](../routes/bridges.md)、[挪砖](../routes/tiles.md)、[偏序排队](../routes/order.md)：局部改动能否完成或排除整份方案；[极值与随机图](../routes/threshold.md)比较无三角形和最大割 | 已到三角形约束与一类超图；一般随机结构的临界窗未及 |
| 14 计算机科学的数学 | [翻牌](../routes/queries.md)比查询成本、[编码](../routes/information.md)比可解码与节省 | 查询次数不等于一般运行时间 |
| 15 数值分析与科学计算 | [支路更新](../routes/numerics.md)：代回去查残差，区分病态与舍入；[自适应有限元](../routes/mesh.md)比较误差指示和真收益 | 不是大规模计算的性能测试 |
| 16 控制理论与优化 | [光标](../routes/control.md)辨可见信息、[步长](../routes/optimization.md)辨单步与末步保证；[随机控制与强化学习](../routes/policy.md)比知道转移和只能查记录 | 有限状态与离线覆盖有例；未走一般连续时间控制 |
| 17 统计、机器学习、图像与信号处理 | [未见质量](../routes/statistics.md)比风险、[触摸屏](../routes/prediction.md)比训练与新样本、[墨量反演](../routes/shadows.md)比唯一与稳定；[贝叶斯推断](../routes/bayes.md)区分估计均值与预测下一笔 | 参数估计不保证预测校准；一般含噪信号估计仍薄 |
| 18 随机与微分建模 | [轨道](../routes/orbits.md)、[水波](../routes/flow.md)、[凌星](../routes/stars.md)、[年级更新](../routes/cohorts.md)、[弹性杆](../routes/elastic.md)：校对观测、离散化或平衡假设；[数据同化](../routes/filtering.md)由两次测温改正未测的量；[数学生态](../routes/population.md)比较正平衡、持久和占时 | 虚构水槽已对接随机预报和同化，不等于核验现场数据或湍流实验 |
| 19 数学教育与普及 | [教学研究](evidence/learning-evidence.md)对照先试、讲解、延时测验到底操纵了什么；[数学教育实验](../routes/edstudy.md)分清干预、随机和计分单位 | 不能从别人的班级推出本项目有效；公众传播的比较研究空 |
| 20 数学史 | **旁**：见下方四件档案，分别试校数、辨译注、核分组、对读动作 | 复原一次计算不是还原整个传统 |

另有两条不硬塞进节名：[混合策略](../routes/games.md)考查对手会应变，[分席](../routes/seats.md)考查整数配额与增席冲突。第 14 节有算法博弈，不因此把所有博弈、社会选择都算作计算机科学；MSC 91 反而让它们显出来。

## 二、按 MSC 首表逐项反查

[MSC2020 首表与使用说明，pp.1–3](https://msc2020.org/MSC_2020.pdf#page=1)的 63 个两位号，下面每号只列一次。读横行中的具体小题，不求覆盖率；`00` 是综合与汇编入口，单列不评分。

| 对象 | 实：已有可检验的小题 | 接、旁或空 |
|---|---|---|
| 逻辑、离散与史料 | 03 选择与可计算性；05 图与分拆；06 线性扩张；08 恒等式有限基；97 整校随机与推理分项 | 01 旁：档案互证 |
| 数与代数 | 11 分拆余数、筛、理想类与有理点高度；12 三次扩张；13 商环与限定分母；14 曲面直线；15 消元；16 [半环](https://msc2020.org/MSC_2020.pdf#page=46)；17 李括号；18 图的推出、改写与高次 Tor；19 [拓扑 K 理论](https://msc2020.org/MSC_2020.pdf#page=56)的稳定消去；20 根的置换；22 旋转群与实仿射群 | 图的推出不自动给出任意接口的删改规则 |
| 函数、极限与方程 | 26 光滑度与误差；28 外测度；30 单叶；31 圆周与圆片的容量；32 双圆盘与尖角；33 正交多项式零点；34 轨道初值；35 热扩散、守恒律与随机热方程；37 开放系统；39 首返差分边值；40 可和性；41 最佳逼近；42 正弦展开；43 群上傅里叶块；44 直线积分变换；45 Abel 方程；46 函数空间与交换关系的提升；47 强收敛与算子范数；49 驻定与极小 | 灯带的[离散调和](https://msc2020.org/MSC_2020.pdf#page=73)只作对照；原先[二次球谐](https://msc2020.org/MSC_2020.pdf#page=82)的换轴也不等于研究函数族的递推 |
| 空间与形变 | 51 剪拼；52 凸覆盖；53 球面角盈；54 闭包；55 持久同调与高阶同伦；57 结；58 路径空间的指标和临界层 | 原先只旁及[绕行与光路](evidence/light-check.md#barrier)，现另有 [58E10](https://msc2020.org/MSC_2020.pdf#page=157) 的固定端点问题 |
| 随机、计算与决策 | 60 首返与二次变差；62 未见质量；65 舍入与求积；68 查询；90 最坏步长、离散选取；91 博弈与配额；93 反馈；94 信源编码与信道 | 控制中的可观测性不是统计中的可估性 |
| 运动与观测 | 70 质点；74 屈曲；76 浅水波；78 折射；80 热传递；81 量子相关；82 统计力学；83 零测地线；85 凌星测光；86 海底压力与海面；92 双种群共存 | 原有[年龄结构](cases/cohorts.md)与[种群更新](https://msc2020.org/MSC_2020.pdf#page=214)只共用递推；现在独立检查拥挤机制，不代表整个数学生物学 |

两处容易错分：[85 的表头](https://msc2020.org/MSC_2020.pdf#page=205)将天体力学明确转到 [70F15](https://msc2020.org/MSC_2020.pdf#page=180)，三体可再细分 70F07；故看 85 要查[亮面不均的实测账](evidence/stars-sources.md)。反过来，半环虽缺加法逆元，却真有 16Y60；不是见到「乘法」才猜它算环论。

## 三、按投稿分类再拆一次

[arXiv 分类页](https://arxiv.org/category_taxonomy)的 Mathematics 栏有 32 个入口。下面省去 `math.`；按题找稿，不声称引用论文都投在这些栏。

- **有落点**：LO、CO、NT；AC、AG、CT、GR、QA、RA、RT；AT、DG、GN、GT、KT、MG、SG；AP、CA、CV、DS、FA、OA、SP；IT、MP、NA、OC、PR、ST。这里 AC 包括多项式与局部环的同调，CV 落在一元与二元，KT 是拓扑侧。IT 是 `cs.IT` 的别名，MP 是 `math-ph` 的别名；反过来 `cs.NA`、`stat.TH` 分别指 NA、ST，不能重复计数。
- **接或旁**：热棒的特征模式原来只接触 SP，现另有逆谱问题；HO 还有史料旁证；数学教育已独立核查一项整群试验。GM 是一般入口，不评分。
- **目录看不见的空白**：只搜 `math.*` 会错过 `stat.ML`、`eess.IV`、`eess.SP`、`physics.geo-ph`、`astro-ph.EP` 等入口；金融数学另从离散鞅找证据，不能靠硬币博弈补上。

<a id="changes"></a>

## 四、哪些小问值得改判？

先补能戳破错误迁移的题。初查空在多复变、算子代数和量子代数；辛几何只提了轨道更新，保持角动量不足以说明保辛。原判保存在 `fe74892`。改变判定的不是多找四个相似的题名：

1. 单变量的 $1/z$ 能孤立地坏在原点；照搬到两个变量会坏在整片上。[固定第二坐标做圆周积分](cases/several.md)，去点的双圆盘能迫使负次系数消失，尖角域不行。由此把可去奇性改为实题（32D20）。
2. 两次测量用过矩阵，不等于研究过它们生成的代数。[换序误差相同的两个环](cases/operators.md)逼出了绕数与提升。换交叉也不等于有量子代数问题；[同一串印章的两条交叉路径](cases/braid.md)要满足一条矩阵恒等式，单次可逆远远不够。
3. 保体积不保证保辛。[把动量窗转个直角](cases/symplectic.md)产生同体积、不同辛宽的实际算例。原本打算只比较一步更新的面积，那样还看不到多对变量之间的限制。

**原判为「接」的三处。** 12 月 18 日做了三个返程试验：[加死支路](revisit.md#lamp)改变时间而不改电势，[轴对称球谐](revisit.md#axis)换权后不再正交，[两个洞的公共去处](revisit.md#merge)不等于直接拼图。当时还没有独立的完整研究线。如今可对照[船班](cases/gluing.md)的两种合并：要看接口上有哪些边，还要问合图的使用者能否把不同班次分开。[纸上电势](cases/potential.md)也有自己的问题：平面测不出的差别，换到空间才出现。第三处从换权转入[零点乘积](cases/special.md)，同样严格交错，乘积却能反向。

**史料也要倒查。** [埃及纸草](cases/fractions.md)、[《九章》](cases/algebra.md)、[喀拉拉级数](cases/series.md)都能重算，但图版、后世注、转录和译文不是同一种证据。另取[巴比伦泥板](cases/archive.md)、[花拉子米译本](cases/archive-algebra.md)、[安第斯绳结](cases/archive-cords.md)、[安布里姆沙画](cases/archive-field.md)，分别逼问「同一尺度吗」「符号是谁加的」「分组是事先确定的吗」「停手之后还能怎样接」。四件都不另计路线。样本仍偏向可在线取到、有现代译注、方便复算的数与图。沙画已对读法、英两份田野发表文本，未独译访谈或逐帧核影像；仍欠当地独立记录与撒哈拉以南非洲的材料。下一步找一对允许公开、不同转述的同题记录，不以今天能配出公式代替历史动机。
