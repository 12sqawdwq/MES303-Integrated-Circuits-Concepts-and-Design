# MES303TC · 第二周图文学习笔记

课程：**Integrated Circuits: Concepts and Design（集成电路：概念与设计）** · 讲义改编自 Weste & Harris《*CMOS VLSI Design*》第 4 版配套幻灯片

原始资料：4 份讲义 PDF（Lecture Five–Eight），共 **128 页**；另有 `Tutorials/` 中本周练习题 [Logical_Effort_and_CMOS_Timing.pdf](../Tutorials/Logical_Effort_and_CMOS_Timing.pdf)（2 页）。以下 9 份 Markdown 均采用「课件截图 → 中文解释 → 原理深入 → Ref」结构。

> **截图是原讲义整页渲染，不是重新制作的幻灯片。** 原图中的笔误保留，正文单独解释正确写法。所有页码均为含封面的 PDF 物理页码。中文解释为整理，原理深入含补充推导与本笔记作者的数值核验，不能把二者都当作教师原话。凡标注〔补充〕的内容都不是课件原文。

## 1. 怎样使用这套笔记？

### 课件截图

![Lecture Eight 第48页：逻辑努力设计的六步流程](课件截图/Lecture_Eight/page-48.png)

*第二周的主线是从“真实器件的非理想效应 → SPICE 数值仿真验证 → 反相器直流与瞬态机理 → 手算 RC 延时与逻辑努力（Logical Effort）优化”。*

### 中文解释

第二周把第一周建立的“理想开关 + 长沟道 Shockley 模型”推进到**深亚微米真实电路分析与设计**：先看短沟道下的非理想物理效应与工艺角（PVT），再用 SPICE 学会直流、瞬态与参数优化仿真，随后分析传输门与反相器直流/瞬态响应，最后用 RC 延时模型和逻辑努力（Logical Effort）完成多级路径的级数与尺寸优化。

| 顺序 | 文件 | 内容 |
|---|---|---|
| 0 | 本页 README | 阅读方法、学习顺序、参考书目和学习记录 |
| 1 | [01_非理想晶体管理论与工艺角.md](01_非理想晶体管理论与工艺角.md) | Lecture Five：迁移率退化、速度饱和、$\alpha$ 次幂模型、沟道长度调制、体效应/DIBL/短沟道效应、漏电、温度与 PVT 工艺角 |
| 2 | [02_SPICE电路仿真与逻辑努力标定.md](02_SPICE电路仿真与逻辑努力标定.md) | Lecture Six：SPICE 网表语法、电源与单位、DC/瞬态/FO4 仿真、`.measure`、P/N 比优化、功耗与逻辑努力仿真标定 |
| 3 | [03_CMOS直流传输特性与瞬态响应.md](03_CMOS直流传输特性与瞬态响应.md) | Lecture Seven：传输晶体管与传输门、反相器 DC 传输曲线与负载线、工作区、$\beta$ 比偏斜、噪声容限、阶跃瞬态微分方程 |
| 4 | [04_延时估计与逻辑努力方法.md](04_延时估计与逻辑努力方法.md) | Lecture Eight：传播/污染延时、等效电阻与 RC 模型、Elmore 延时、版图扩散电容、逻辑努力 $g,h,p,b$、最优级数 $\rho\approx 4$ 与 4:16 译码器设计 |
| 5 | [05_公式与术语速查.md](05_公式与术语速查.md) | 对照原图记核心公式、适用条件及中英文术语 |
| 6 | [06_复习题与参考答案.md](06_复习题与参考答案.md) | 14 道自编图文复习题：原图、题意、解析与来源 |
| 7 | [07_讲义勘误与易错点.md](07_讲义勘误与易错点.md) | 原图证据、问题、正确写法与核验理由 |
| 8 | [08_Tutorial解析.md](08_Tutorial解析.md) | `Tutorials/Logical_Effort_and_CMOS_Timing.pdf` 全 9 题完整参考解答（含 SPICE 网表与数值计算） |

### 原理深入

本周四讲可以串成一条从器件物理到系统时序优化的逻辑链：

```text
器件非理想效应（Lecture 5）
  → 速度饱和使 Ion ∝ VDD^α（α≈1.3），漏电（亚阈值/栅极/结漏电）与 PVT 决定最坏工况
  ↓ 用真实器件模型做数值验证（Lecture 6）
SPICE 仿真（DC / Tran / FO4 / .measure / OPTIMIZE）
  → 实测发现 65 nm 下 2:1 并非等延时（2.9:1），最小平均延时 P/N ≈ 1.8:1
  ↓ 回到电路机理理解转移特性与波形（Lecture 7）
传输门与反相器 DC/Transient
  → nMOS 传 1 损失 Vtn，pMOS 传 0 损失 |Vtp|；负载线与单位增益点定义噪声容限
  ↓ 把非线性微分方程简化为可手算的线性模型（Lecture 8）
RC 延时 + Elmore + Logical Effort
  → d = f + p = gh + p，多级路径 F = GBH，每级努力 f_hat = F^(1/N) ≈ 4 时延时近最优
```

阅读每个模块建议做四件事：

1. **看截图**：找到标题、坐标轴、电路标注与公式中每个符号的含义。
2. **读中文解释**：回答“这页在解决什么问题？”
3. **读原理深入**：回答“为什么成立？如何推导？什么时候失效？”
4. **查 Ref**：回到指定 PDF 页；需要更系统理解时查延伸书目。

### Ref

- **原课件**：[Lecture Eight，PDF 第 48 页](../Lecture_Eight.pdf#page=48)。
- **原始文件**：[Lecture Five](../Lecture_Five.pdf)（32 页）· [Lecture Six](../Lecture_Six.pdf)（27 页）· [Lecture Seven](../Lecture_Seven.pdf)（19 页）· [Lecture Eight](../Lecture_Eight.pdf)（50 页）。原 PDF 未修改。
- **练习题**：[Logical_Effort_and_CMOS_Timing.pdf](../Tutorials/Logical_Effort_and_CMOS_Timing.pdf)（2 页），未修改。
- **来源记录**：[截图来源索引](课件截图/来源索引.json)，记录源 PDF 的 SHA-256、总页数及截图页码。

## 2. 学习顺序与完成标准

### 课件截图

![Lecture Eight 第37页：三级逻辑路径的逻辑努力手算示例](课件截图/Lecture_Eight/page-37.png)

*学完本周，应能独立写出这张图里的每一步：$G, H, B, F, \hat{f}, P, D$，并反向推回各级晶体管尺寸。*

### 中文解释

建议顺序：01 非理想晶体管 → 02 SPICE 仿真 → 03 DC 与瞬态响应 → 04 延时与逻辑努力 → 08 Tutorial 解析 → 06 复习题 → 07 勘误复核。以下自学时间仅供参考：01 约 60 分钟，02 约 45 分钟，03 约 50 分钟，04 约 80 分钟，08 约 60 分钟，复习约 45 分钟。

### 原理深入

把“学会”定义为可以亲手完成：

- [ ] 区分迁移率退化（垂直场 $E_{\mathrm{vert}}$）与速度饱和（横向场 $E_{\mathrm{lat}}$），并写出 $\alpha$ 次幂模型。
- [ ] 说明体效应、DIBL 与短沟道效应各自如何改变 $V_t$，以及亚阈值、栅极、结漏电的指数依赖关系。
- [ ] 读懂并编写包含 `.param`、`.subckt`、`.tran`、`.measure` 与 `PULSE`/`PWL` 的 HSPICE 网表，注意 SPICE 单位（如 `m` 与 `x`）的陷阱。
- [ ] 解释 nMOS/pMOS 传输晶体管的阈值损失，并画出标准 CMOS 反相器 VTC 五个区域（A–E）的工作状态表。
- [ ] 用等效电阻 $R$、电容 $C$ 与 Elmore 延时手算多输入 NAND/NOR 门的最坏上升、下降延时与污染延时。
- [ ] 推导多级路径最优级数方程 $p_{\mathrm{inv}} + \rho(1-\ln\rho)=0$，并利用 $F=GBH$、$N\approx\log_4 F$ 与反向电容变换完成门尺寸设计。

| 日期 | 已完成模块 | 能否独立推导 | 疑问与下一步 |
|---|---|---|---|
|  |  |  |  |
|  |  |  |  |
|  |  |  |  |

### Ref

- **原课件**：[Lecture Eight，PDF 第 37–38 页](../Lecture_Eight.pdf#page=37)。
- **配套练习**：[14 道自编复习题](06_复习题与参考答案.md) · [Tutorial 参考解答](08_Tutorial解析.md)。

## 3. 如何核对公式与使用 Ref？

### 课件截图

![Lecture Five 第4页：理想模型与 65 nm 仿真 I-V 曲线对比（注意图中单位笔误）](课件截图/Lecture_Five/page-04.png)

*示例：原图右侧标注 `Ion = 747 mA @ Vgs = Vds = VDD`，而纵轴单位是 `Ids (μA)`，实际电流为 `747 μA`。截图忠实保留原文，不表示原图已经通过核验。*

### 中文解释

笔记的 Ref 区分三种来源：

- **原课件**：直接定位本知识点在本地 PDF 中的位置。
- **推导依据 / 配套笔记**：指向正确公式、例题或核验步骤。
- **延伸阅读**：推荐教材或工具手册，帮助进一步学习；不是声称已逐页读完这些外部资料，也未虚构页码。

### 原理深入

本周公式与手算最容易出错的地方集中在三点：

- **量纲与单位**：SPICE 不区分大小写，`10M` 是 $10\text{ m}=10^{-2}$ 而非 $10\text{ M}\Omega$（兆欧需写 `10x` 或 `10meg`）；BTBT 峰值电场公式的开方范围、热电压 $v_T = k_BT/q \approx 26\text{ mV}$（300 K）与阈值电压 $V_t$ 的区分。
- **归一化基准**：逻辑努力中 $\tau = 3RC$（单位反相器 RC 常数），FO1 反相器延时为 $6RC = 2\tau$，FO4 反相器延时为 $5\tau = 15RC$；所有 $d, g, p$ 均以 $\tau$ 为无量纲单位。
- **数值复算**：本笔记中所有算例（包括 Lecture Eight 第 37–38、45 页、最优级数 $\rho$ 方程以及 Tutorial 第 7、9 题）均已用 Python 独立复算验证。

截图覆盖四份讲义除封面外的 **124 页**（`课件截图/Lecture_*/page-XX.png`）以及 Tutorial 全部 **2 页**（`课件截图/Tutorial_Logical_Effort/page-01.png`–`page-02.png`）。复制或分享笔记时请连同 `课件截图/` 一起保留。

### Ref

- **原课件**：[Lecture Five，PDF 第 4 页](../Lecture_Five.pdf#page=4)。
- **核对记录**：[讲义勘误与易错点](07_讲义勘误与易错点.md)。它是学习记录，不是教师官方勘误。
- **外部资料使用说明**：下列教材与手册为延伸书目，未逐章核读；未据此虚构页码。

#### 延伸参考书目与文档索引

<a id="ref-wh4"></a>
**[WH4]** Neil H. E. Weste & David Money Harris, *CMOS VLSI Design: A Circuits and Systems Perspective*, 4th ed., Addison-Wesley / Pearson, 2011。本课程讲义直接改编自该书第 2.4 节（非理想晶体管）、第 4 章（直流/瞬态与逻辑努力）及第 8 章（SPICE 仿真）配套幻灯片。

<a id="ref-le"></a>
**[LE99]** Ivan Sutherland, Bob Sproull & David Harris, *Logical Effort: Designing Fast CMOS Circuits*, Morgan Kaufmann, 1999。检索主题：逻辑努力定义、寄生延时、分枝努力 $B$、最优级数 $\rho$ 与多级路径优化。

<a id="ref-hspice"></a>
**[HSPICE]** Synopsys, *HSPICE User Guide: Simulation and Analysis*。检索主题：`.dc`、`.tran`、`.measure`、`.param`、`OPTIMIZE` 语法与 SPICE 单位前缀规则。

<a id="ref-rabaey"></a>
**[Rab03]** Jan M. Rabaey, Anantha Chandrakasan & Borivoje Nikolić, *Digital Integrated Circuits: A Design Perspective*, 2nd ed., Prentice Hall, 2003。检索主题：深亚微米速度饱和模型、CMOS 反相器 VTC 与噪声容限、Elmore 延时树。
