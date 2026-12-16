# MES303TC · 第四周图文学习笔记

课程：**Integrated Circuits: Concepts and Design（集成电路概念与设计）** · 课件改编自 Weste & Harris《*CMOS VLSI Design: A Circuits and Systems Perspective*》（第 4 版）。

原始资料：4 份讲义 PDF（Lecture Thirteen–Sixteen），共 **141 页**；另有 `Tutorials/` 中本周 2 份练习题 PDF（共 5 页）。以下 9 份 Markdown 均采用「课件截图 → 中文解释 → 原理深入 → Ref」结构。

> **截图是原讲义整页渲染，不是重新制作的幻灯片。** 原图中的笔误保留，正文单独解释正确写法。所有页码均为含封面的 PDF 物理页码。中文解释为整理，原理深入含补充推导与本笔记作者的数值核验，不能把二者都当作教师原话。凡标注〔补充〕的内容都不是课件原文。

## 1. 怎样使用这套笔记？

### 课件截图

![Lecture Thirteen 第18页：三种时序同步方法总览](课件截图/Lecture_Thirteen/page-18.png)

*第四周从时序同步（Flip-Flop / 两相锁存器 / 脉冲锁存器）出发，进入片上存储器（SRAM / CAM / ROM / PLA），最后回到影响芯片良率与寿命的“电路陷阱与可靠性”。*

### 中文解释

本周四讲把数字集成电路从“组合逻辑门”推进到**带状态的系统、存储阵列与实际物理可靠性**：

| 顺序 | 文件 | 内容 |
|---|---|---|
| 0 | 本页 README | 阅读方法、学习顺序、参考书目和学习记录 |
| 1 | [01_时序电路与时钟偏斜.md](01_时序电路与时钟偏斜.md) | Lecture Thirteen：锁存器与触发器电路、Max/Min-Delay、时间借用、时钟偏斜、两相时钟与流水线 |
| 2 | [02_SRAM单元与阵列架构.md](02_SRAM单元与阵列架构.md) | Lecture Fourteen：存储器分类、6T SRAM 读写与 SNM、灵敏放大器、译码器、列复用、多端口与串行存储 |
| 3 | [03_CAM_ROM与PLA可编程逻辑.md](03_CAM_ROM与PLA可编程逻辑.md) | Lecture Fifteen：10T CAM 匹配、掩膜 ROM 与 Flash、ROM 实现 FSM（RoboAnt）、NOR-NOR PLA |
| 4 | [04_电路陷阱与可靠性分析.md](04_电路陷阱与可靠性分析.md) | Lecture Sixteen：PVT 涨落与工艺角、噪声与可靠性（HCI/NBTI/TDDB/EM/Latchup/软错误）、8 个坏电路诊断 |
| 5 | [05_公式与术语速查.md](05_公式与术语速查.md) | 对照原图记公式、适用条件及中英文术语 |
| 6 | [06_复习题与参考答案.md](06_复习题与参考答案.md) | 14 道自编图文复习题：原图、题意、分步解析与来源 |
| 7 | [07_讲义勘误与易错点.md](07_讲义勘误与易错点.md) | 原图证据、问题、正确写法与核验理由 |
| 8 | [08_Tutorial解析.md](08_Tutorial解析.md) | 本周两份官方 Tutorial 练习题（组合/时序电路 + SRAM/阵列/PLA）的完整分步参考解答 |

### 原理深入

本周四讲的内在逻辑可以串成一条“从理想时序到物理现实”的链条：

```text
Lecture 13 (时序电路)
  用 Latch / Flip-Flop 隔离前、当前、未来状态（token）
  → 建立时间（Max-Delay）限制最高频率，保持时间（Min-Delay）决定芯片能否工作
  → 2-Phase Latches 通过时间借用与非交叠时钟降低偏斜与保持时间风险
        ↓
Lecture 14 & 15 (存储阵列与可编程逻辑)
  高密度存储需要超越标准逻辑门：6T SRAM（比例逻辑读写竞争）→ 灵敏放大器放大微弱位线压差
  → 译码器与列多路复用折衷长宽比 → CAM（按内容查找）/ ROM（查表与 FSM）/ PLA（可编程与或阵列）
        ↓
Lecture 16 (电路陷阱与可靠性)
  脱离理想静态 CMOS（传输管阈值损失、动态节点漏电、比例失效、电荷共享、扩散输入噪声）
  → 工艺角与蒙特卡洛应对 PVT 涨落 → 器件老化与互连电迁移限制长期工作寿命
```

阅读每个模块建议做四件事：

1. **看截图**：找到标题、电路节点（如 `X`、`n1/n2`、`BL/BLB`）、波形箭头与公式符号。
2. **读中文解释**：回答“这页在解决什么工程问题？”
3. **读原理深入**：回答“为什么满足这个不等式？晶体管工作在什么区？什么时候会失效？”
4. **查 Ref**：回到指定 PDF 页；需要更系统理解时查延伸书目。

### Ref

- **原课件**：[Lecture Thirteen，PDF 第 18 页](../Lecture_Thirteen.pdf#page=18)。
- **原始文件**：[Lecture Thirteen](../Lecture_Thirteen.pdf)（36 页）· [Lecture Fourteen](../Lecture_Fourteen.pdf)（39 页）· [Lecture Fifteen](../Lecture_Fifteen.pdf)（31 页）· [Lecture Sixteen](../Lecture_Sixteen.pdf)（35 页）。原 PDF 未修改。
- **官方练习**：[Combinational_and_Sequential_Circuits.pdf](../Tutorials/Combinational_and_Sequential_Circuits.pdf)（3 页）· [SRAM_Memory_Arrays_and_Programmable_Logic.pdf](../Tutorials/SRAM_Memory_Arrays_and_Programmable_Logic.pdf)（2 页）。原 PDF 未修改。
- **来源记录**：[截图来源索引](课件截图/来源索引.json)，记录源 PDF 的 SHA-256、总页数及截图页码。

## 2. 学习顺序与完成标准

### 课件截图

![Lecture Fourteen 第12页：6T SRAM 读稳定性与静态噪声容限（SNM）](课件截图/Lecture_Fourteen/page-12.png)

*学完本周，应能一边看电路图一边写出：时序约束不等式、6T SRAM 读写竞争条件、ROM/PLA 点图映射，以及 8 个“坏电路”的失效机理与修复方法。*

### 中文解释

建议顺序：01 时序电路 → 02 SRAM 架构 → 03 CAM/ROM/PLA → 04 电路陷阱 → 08 Tutorial 解析 → 06 复习题 → 07 勘误复核（学习过程中随时查阅 05 速查）。以下自学时间仅供参考：01 约 70 分钟，02 约 70 分钟，03 约 55 分钟，04 约 60 分钟，08 约 60 分钟，复习与勘误约 45 分钟。

### 原理深入

把“学会”定义为可以亲手完成：

- [ ] 画出三种时序元件（Flip-Flop、2-Phase Latches、Pulsed Latches）的波形，并写出含 $t_{\mathrm{skew}}$ 的 Max-Delay、Min-Delay 与 $t_{\mathrm{borrow}}$ 公式。
- [ ] 解释为什么“违反 setup 可降频解决，违反 hold 在任何频率下都会失效”。
- [ ] 计算带流水线寄存器的数据通路最大工作频率（并能发现第 13 讲第 35 页的单位换算错误）。
- [ ] 画出 6T SRAM 单元（PU1/PU2、PD1/PD2、PG1/PG2），说明读操作四步流程、写操作 $I_2 > I_3$ 条件与读稳定性 $\mathrm{SNM} = V_{\mathrm{trip}} - V_{n1}$。
- [ ] 计算给定容量与位宽的存储阵列行列数、行/列地址位数及列多路复用比。
- [ ] 说明 10T CAM 匹配操作流程，以及如何用德摩根定律将 SOP 逻辑转化为 NOR-NOR PLA。
- [ ] 区分 HCI、NBTI、TDDB、电迁移（Black 方程）、自热（$J_{\mathrm{rms}}$）、Latchup 与软错误的物理机理及防护手段。
- [ ] 独立诊断 Lecture Sixteen 中 8 个“坏电路”的失效原因并给出修复方案。

| 日期 | 已完成模块 | 能否独立推导 | 疑问与下一步 |
|---|---|---|---|
|  |  |  |  |
|  |  |  |  |
|  |  |  |  |

### Ref

- **原课件**：[Lecture Fourteen，PDF 第 12 页](../Lecture_Fourteen.pdf#page=12)。
- **配套练习**：[14 道复习题](06_复习题与参考答案.md)（学习整理自编，非官方题目）与 [Tutorial 解析](08_Tutorial解析.md)（两份官方 Tutorial 的学习整理参考解答，非官方答案）。

## 3. 如何核对公式与使用 Ref？

### 课件截图

![Lecture Thirteen 第35页：流水线示例（原图频率计算存在 10 倍量级错误）](课件截图/Lecture_Thirteen/page-35.png)

*示例：此页左下角 $1/20\text{ ns}$ 误写为 $500\text{ MHz}$（实际为 $50\text{ MHz}$），右下角参数表与下方算式也不一致。截图忠实保留原文，不表示原图已经通过核验。*

### 中文解释

笔记的 Ref 区分三种来源：

- **原课件**：直接定位本知识点在本地 PDF 中的位置。
- **推导依据 / 配套笔记**：指向正确公式、例题或核验步骤。
- **延伸阅读**：推荐教材或参考资料，帮助进一步学习；不是声称已逐页读完这些外部资料，也未虚构页码。

### 原理深入

数字集成电路与存储阵列最常见的错误来自**单位换算、电路节点命名与偏斜符号约定**，可用以下方法快速核验：

- **周期与频率换算**：$f(\text{MHz}) = \dfrac{1000}{T(\text{ns})}$，例如 $T=20\text{ ns}\Rightarrow f=50\text{ MHz}$，不是 $500\text{ MHz}$。
- **量纲检查**：SRAM 读稳定性公式中，$CR(V_{\mathrm{ddmem}}-V_t-\frac12 V_{n1})V_{n1}$ 左右两边电压幂次须一致。
- **阵列容量守恒**：$\text{行数}\times\text{列数}=\text{总比特数}$，且 $\text{列数}/\text{数据位宽}=\text{列多路复用比}$。
- **独立复算**：本笔记对所有数值算例（时序、流水线、SRAM 容量、SNM、RoboAnt 卡诺图）均用 Python 独立验算。

截图覆盖四份讲义除封面外的 **137 页**（`课件截图/Lecture_*/page-XX.png`）以及两份 Tutorial 的 **5 页**（`课件截图/Tutorial_*/page-XX.png`）；复制或分享笔记时请连同 `课件截图/` 一起保留。

### Ref

- **原课件**：[Lecture Thirteen，PDF 第 35 页](../Lecture_Thirteen.pdf#page=35)。
- **核对记录**：[讲义勘误与易错点](07_讲义勘误与易错点.md)。它是学习记录，不是教师官方勘误。
- **外部资料使用说明**：下列教材为延伸书目，未逐章核读；未据此虚构页码。

#### 延伸参考书目与文档索引

<a id="ref-wh4"></a>
**[WH4]** Neil H. E. Weste & David Money Harris, *CMOS VLSI Design: A Circuits and Systems Perspective*, 4th ed., Addison-Wesley, 2010。本课程讲义直接改编自该书配套幻灯片（对应第 11 章 Sequential Circuits、第 19/12 章 SRAM/Arrays、第 20 章 CAMs/ROMs/PLAs、第 16/7 章 Circuit Pitfalls/Design Margin & Reliability）。

<a id="ref-rab"></a>
**[RAB]** Jan M. Rabaey, Anantha Chandrakasan & Borivoje Nikolić, *Digital Integrated Circuits: A Design Perspective*, 2nd ed., Prentice Hall, 2003。Lecture Thirteen 第 35 页流水线示例标注的 `[Rabaey book DIC]` 来源；检索主题：时序电路、流水线、半导体存储器。

<a id="ref-le"></a>
**[LE]** Ivan Sutherland, Bob Sproull & David Harris, *Logical Effort: Designing Fast CMOS Circuits*, Morgan Kaufmann, 1999。检索主题：逻辑努力（Logical Effort）$D=\sum(g_ih_i+p_i)$ 与译码器路径级数优化。

<a id="ref-mit6004"></a>
**[MIT6004]** Steve Ward & Chris Terman, *MIT 6.004 Computation Structures (OpenCourseWare)*, 2002。Lecture Fifteen 第 16 页标注的 RoboAnt 状态机示例来源。
