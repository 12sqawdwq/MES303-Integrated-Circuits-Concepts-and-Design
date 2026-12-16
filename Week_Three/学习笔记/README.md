# MES303TC · 第三周图文学习笔记

课程：**Integrated Circuits: Concepts and Design（集成电路：概念与设计）** · 课件改编自 Weste & Harris *CMOS VLSI Design*（第 4 版）

原始资料：4 份讲义 PDF（Lecture Nine–Twelve），共 **128 页**；另有 `Tutorials/` 中 1 份 2 页练习题（[Interconnect_FSM_Testability_and_SRAM_Timing.pdf](../Tutorials/Interconnect_FSM_Testability_and_SRAM_Timing.pdf)）。以下 9 份 Markdown 均采用「课件截图 → 中文解释 → 原理深入 → Ref」结构。

> **截图是原讲义整页渲染，不是重新制作的幻灯片。** 原图中的笔误保留，正文单独解释正确写法。所有页码均为含封面的 PDF 物理页码。中文解释为整理，原理深入含补充推导与本笔记作者的数值核验，不能把二者都当作教师原话。凡标注〔补充〕的内容都不是课件原文。

## 1. 怎样使用这套笔记？

### 课件截图

![Lecture Nine 第6页：芯片功耗的动态与静态两大来源](课件截图/Lecture_Nine/page-06.png)

*第三周从“芯片能量与互连极限”出发，延伸到“组合逻辑优化与非静态高速电路族”，四讲共同回答如何在性能、功耗、面积与噪声之间做工程权衡。*

### 中文解释

本周内容涵盖数字 VLSI 物理设计与电路设计的核心权衡：**功耗**（动态开关与静态漏电）、**互连线**（RC 延迟、串扰与中继器）、**组合逻辑**（复合门、逻辑努力与偏斜设计）以及**高速电路族**（伪 NMOS、多米诺与传输管逻辑）。

| 顺序 | 文件 | 内容 |
|---|---|---|
| 0 | 本页 README | 阅读方法、学习顺序、参考书目和学习记录 |
| 1 | [01_功耗分析与低功耗设计.md](01_功耗分析与低功耗设计.md) | Lecture Nine：功率与能量、$CV_{DD}^2$、活动因子、时钟门控、DVS、亚阈值/栅/结漏电、堆叠效应、电源门控 |
| 2 | [02_互连线建模与中继器设计.md](02_互连线建模与中继器设计.md) | Lecture Ten：导线几何与叠层、$\pi$ 模型、电阻与铜工艺、电容、Elmore 延迟、串扰 MCF/噪声、中继器优化 |
| 3 | [03_组合逻辑电路设计与逻辑努力.md](03_组合逻辑电路设计与逻辑努力.md) | Lecture Eleven：组合设计流程、气泡推移、复合门（AOI/OAI）、逻辑努力实战、引脚顺序、不对称与偏斜门、最佳 P/N 比 |
| 4 | [04_电路族与动态及传输管逻辑.md](04_电路族与动态及传输管逻辑.md) | Lecture Twelve：伪 NMOS、动态逻辑与底部评价管、单调性与多米诺、双轨多米诺、漏电/电荷分享、传输门/LEAP/CPL |
| 5 | [05_公式与术语速查.md](05_公式与术语速查.md) | 对照原图记核心公式、适用条件与中英文术语 |
| 6 | [06_复习题与参考答案.md](06_复习题与参考答案.md) | 14 道自编图文复习题，每题配原图、题意、解析与来源 |
| 7 | [07_讲义勘误与易错点.md](07_讲义勘误与易错点.md) | 原图证据、问题、正确写法与核验理由（含模型口径差异） |
| 8 | [08_Tutorial解析.md](08_Tutorial解析.md) | 官方 Tutorial 逐题参考解答（互连线、FSM 全扫描、SRAM 流水线时序） |

### 原理深入

本周四讲可以串成一条从“系统约束”到“晶体管级实现”的设计链：

```text
系统预算：P_total = α·C·V_DD^2·f + (I_sub + I_gate + I_junct + I_cont)·V_DD
  ↓ 互连线决定长距延迟与耦合噪声（O(l^2) → 中继器 O(l)，MCF = 0/1/2）
逻辑级实现：Bubble Pushing → Compound Gates (AOI/OAI) → Logical Effort 尺寸反推
  ↓ 关键路径进一步压缩（内端输入、不对称门、HI/LO-skew、P_opt = √μ）
替代电路族：Pseudo-nMOS / Domino / Dual-Rail / PTL（移走输入 PMOS 电容，换取速度与对应代价）
```

阅读每个模块建议做四件事：

1. **看截图**：找到电路拓扑、波形方向、公式符号与下标。
2. **读中文解释**：回答“这页在解决什么工程问题？”
3. **读原理深入**：自己手算一遍例题数字，核对公式背后的近似条件。
4. **查 Ref**：回到指定 PDF 页；需要系统推导时查延伸书目。

### Ref

- **原课件**：[Lecture Nine](../Lecture_Nine.pdf)（34 页）· [Lecture Ten](../Lecture_Ten.pdf)（35 页）· [Lecture Eleven](../Lecture_Eleven.pdf)（33 页）· [Lecture Twelve](../Lecture_Twelve.pdf)（26 页）。原 PDF 未修改。
- **练习题**：[Interconnect_FSM_Testability_and_SRAM_Timing.pdf](../Tutorials/Interconnect_FSM_Testability_and_SRAM_Timing.pdf)（2 页），未修改。
- **来源记录**：[截图来源索引](课件截图/来源索引.json)，记录源 PDF 的 SHA-256、总页数及截图页码。

## 2. 学习顺序与完成标准

### 课件截图

![Lecture Eleven 第21页：两套 2:1 MUX 方案的逻辑努力对比](课件截图/Lecture_Eleven/page-21.png)

*学完本周，应能像这一页一样，把复杂门或不同电路拓扑拆解为 $G$、$B$、$H$、$P$，算出最佳级努力与晶体管尺寸。*

### 中文解释

建议顺序：01 功耗 → 02 互连线 → 03 组合逻辑与逻辑努力 → 04 电路族 → 08 Tutorial 解析 → 06 复习题 → 07 勘误复核。以下自学时间仅供参考：01 约 55 分钟，02 约 65 分钟，03 约 65 分钟，04 约 50 分钟，08 约 45 分钟，复习约 45 分钟。

### 原理深入

把“学会”定义为可以亲手完成：

- [ ] 推导电容充放电过程中电源耗能 $CV_{DD}^2$ 与电容储能 $\frac{1}{2}CV_{DD}^2$，并计算多级门网络的节点活动因子 $\alpha$。
- [ ] 解释时钟门控（为何加锁存器）、跨电压域电平转换、亚阈值漏电堆叠效应与电源门控的适用条件。
- [ ] 计算带阻挡层与 dishing 的铜线电阻，以及驱动器—$\pi$ 模型导线—负载的 Elmore 延迟。
- [ ] 分清串扰延迟（MCF = 0, 1, 2）与有源驱动受害线噪声分压公式，说明中继器延迟-功耗折中。
- [ ] 用气泡推移化简逻辑，画出任意 AOI/OAI 复合门的晶体管图并算出各输入端 $g_i$ 与 $p$。
- [ ] 说明串联管内端/外端引脚顺序、不对称门与 HI/LO-skew 门的设计逻辑，推导 $P_{\mathrm{opt}}=\sqrt{\mu}$。
- [ ] 解释伪 NMOS 静态功耗、动态门单调性规则与多米诺级联原理，计算电荷分享电压跌落。
- [ ] 独立完成本周 Tutorial 的互连线、全扫描 FSM 时序与 SRAM 流水线题目。

| 日期 | 已完成模块 | 能否独立推导 | 疑问与下一步 |
|---|---|---|---|
|  |  |  |  |
|  |  |  |  |
|  |  |  |  |

### Ref

- **原课件**：[Lecture Eleven，PDF 第 21–22 页](../Lecture_Eleven.pdf#page=21)。
- **配套练习**：[14 道复习题](06_复习题与参考答案.md)（学习整理自编，非官方题目）与 [Tutorial 解析](08_Tutorial解析.md)。

## 3. 如何核对公式与使用 Ref？

### 课件截图

![Lecture Ten 第5页：电报方程与扩散方程，第二式漏写负号](课件截图/Lecture_Ten/page-05.png)

*示例：此页第二式 $\frac{\partial I}{\partial x}=GV+C\frac{\partial V}{\partial t}$ 漏了负号，导致直接代入无法推出下方的正号二阶方程。截图忠实保留原文，不表示原图已经通过核验。*

### 中文解释

笔记的 Ref 区分三种来源：

- **原课件**：直接定位本知识点在本地 PDF 中的物理页码。
- **推导依据 / 配套笔记**：指向正确公式、例题或数值核验。
- **延伸阅读**：推荐教材，帮助系统查阅；不是声称已逐页读完这些外部资料，也未虚构页码。

### 原理深入

本周公式最容易出错的地方在于**模型口径与隐含假设**：

- **中继器延迟口径**：纯导线 Elmore $\pi$ 模型为 $0.5\,R_w C_w$，集总阶跃为 $0.69\,R_w C_w$，而 Lecture Ten 第 35 页教学简化模型为 $N\cdot RC+R_w C_w L^2/N$，切勿混用系数。
- **静态功耗除以 2**：Lecture Nine 第 26 页计算全芯片漏电时将总宽除以 2（半数管子处于关断压降态），使用前需明确约定。
- **时序约束缺省项**：Tutorial 第 2 题未给出 $t_{\mathrm{pcq}}$ 与扫描 MUX 延迟，解题时必须显式声明假设。

截图覆盖四份讲义除封面外的 **124 页**（`课件截图/Lecture_*/page-XX.png`）以及 Tutorial 全部 **2 页**（`课件截图/Tutorial_Interconnect_FSM_SRAM/page-XX.png`）。复制或分享笔记时请连同 `课件截图/` 一起保留。

### Ref

- **原课件**：[Lecture Ten，PDF 第 5 页](../Lecture_Ten.pdf#page=5)。
- **核对记录**：[讲义勘误与易错点](07_讲义勘误与易错点.md)。它是学习记录，不是教师官方勘误。
- **外部资料使用说明**：下列教材为延伸书目，未逐章核读；未据此虚构页码。

#### 延伸参考书目与文档索引

<a id="ref-wh11"></a>
**[WH11]** Neil H. E. Weste & David Money Harris, *CMOS VLSI Design: A Circuits and Systems Perspective*, 4th ed., Addison-Wesley / Pearson, 2011。检索主题：Ch. 4 Logical Effort、Ch. 5 Power、Ch. 6 Interconnect、Ch. 9 Combinational Circuit Design & Circuit Families（本周四份讲义的原版教材）。

<a id="ref-rm03"></a>
**[RM03]** Jan M. Rabaey, Anantha Chandrakasan & Borivoje Nikolić, *Digital Integrated Circuits: A Design Perspective*, 2nd ed., Prentice Hall, 2003。检索主题：互连线 RC 模型与中继器、动态逻辑与电荷分享、功耗优化。
