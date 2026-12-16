# MES303TC · 第五周图文学习笔记

课程：**Integrated Circuits: Concepts and Design（集成电路：概念与设计）** · 讲义改编自 Weste & Harris *CMOS VLSI Design: A Circuits and Systems Perspective*（4th ed.）配套幻灯片

原始资料：3 份讲义 PDF（Lecture Seventeen–Nineteen），共 **94 页**；另有 `Tutorials/` 中 3 份官方 Tutorial（共 **16 页**）。以下 9 份 Markdown 均采用「课件截图 → 中文解释 → 原理深入 → Ref」结构。

> **截图是原讲义整页渲染，不是重新制作的幻灯片。** 原图中的笔误与动画留白保留，正文单独解释正确写法。所有页码均为含封面的 PDF 物理页码。中文解释为整理，原理深入含补充推导与本笔记作者的数值核验，不能把二者都当作教师原话。凡标注〔补充〕的内容都不是课件原文。

## 1. 怎样使用这套笔记？

### 课件截图

![Lecture Nineteen 第14页：基于 PG 的加法器三段式结构](课件截图/Lecture_Nineteen/page-14.png)

*本周三条主线：先用可测性设计（DFT）保证芯片“测得出”，再用数据通路与树形加法器让芯片“算得快”，最后在 04 与 08 中把全课程 19 讲串联收官。*

### 中文解释

第五周包含最后三讲与全课程总复习：**测试与可测性设计（L17）**、**数据通路功能单元（L18）**、**加法器设计与树形结构（L19）**，以及**全课程总复习（04）**和三份官方 Tutorial 的逐题解析（08）。

| 顺序 | 文件 | 内容 |
|---|---|---|
| 0 | 本页 README | 阅读方法、学习顺序、完成标准、延伸书目与学习记录 |
| 1 | [01_测试与可测性设计.md](01_测试与可测性设计.md) | Lecture Seventeen：三类测试、Shmoo 图、Stuck-At 故障、Scan、PRSG/BILBO、JTAG |
| 2 | [02_数据通路功能单元.md](02_数据通路功能单元.md) | Lecture Eighteen：相等/大小比较器、漏斗/桶形移位器、CSA、阵列乘法器与基-4 Booth |
| 3 | [03_加法器设计与树形结构.md](03_加法器设计与树形结构.md) | Lecture Nineteen：PGK、全加器电路、CRA、Carry-Skip/CLA/Select/Inc、$(l,f,t)$ 树形加法器 |
| 4 | [04_全课程总复习.md](04_全课程总复习.md) | 全课程总复习：MOS 物理 → 逻辑努力与 RC → 功耗与互连 → 时序与存储 → 运算与 DFT |
| 5 | [05_公式与术语速查.md](05_公式与术语速查.md) | 对照原图记公式、比较标志位表与中英文术语 |
| 6 | [06_复习题与参考答案.md](06_复习题与参考答案.md) | 14 道自编图文复习题（含原图、题意、解析与来源） |
| 7 | [07_讲义勘误与易错点.md](07_讲义勘误与易错点.md) | 讲次/页脚错位、静态截图动画留白、LFSR 方向与 $B-A$ 比较约定 |
| 8 | [08_Tutorial解析.md](08_Tutorial解析.md) | Adders、Datapath 与全课程 VLSI Review 三份官方 Tutorial 逐题参考解答 |

### 原理深入

本周三讲与全课程收官可以串成一条“算术—硬件—验证”闭环：

```text
数据通路与加法器（L18–19）：
  单位 PGK → 组 PG 结合律算子 → CRA / Carry-Skip / Carry-Select / (l,f,t) 前缀树
  多输入求和（k-2 级 CSA + 1 级 CPA）→ 阵列乘法器 & 基-4 Booth（部分积减半）
  移位器（Funnel vs. Barrel） & 比较器（B - A 标志位）
    ↓  流片前后如何保证工作？
可测性设计（L17）：
  Logic Verification → Silicon Debug（Shmoo）→ Manufacturing Test（Stuck-At / ATPG）
  Scan Chain（提升可控/可观测性）→ BIST（LFSR/BILBO）→ Boundary Scan（JTAG 5 引脚）
    ↓  串联全课程（04 & 08 Capstone）
器件平方律/PVT → 逻辑努力与 Elmore 延时 → 功耗与串扰 → Setup/Hold → SRAM → ALU 与 DFT
```

阅读每个模块建议做四件事：

1. **看截图**：找到电路拓扑、公式符号或表头约定。
2. **读中文解释**：回答“这页在解决什么工程问题？”
3. **读原理深入**：补全动画留白的公式，手算核验关键例子与边界条件。
4. **查 Ref**：回到指定 PDF 页；需要更系统理解时查延伸书目。

### Ref

- **原课件**：[Lecture Seventeen](../Lecture_Seventeen.pdf)（26 页）· [Lecture Eighteen](../Lecture_Eighteen.pdf)（31 页）· [Lecture Nineteen](../Lecture_Nineteen.pdf)（37 页）。原 PDF 与 `.ppt` 未修改。
- **官方 Tutorial**：[Adders_tutorial.pdf](../Tutorials/Adders_tutorial.pdf)（3 页）· [Datapath_and_Arithmetic_Design.pdf](../Tutorials/Datapath_and_Arithmetic_Design.pdf)（4 页）· [VLSI_System_Design_Tutorial.pdf](../Tutorials/VLSI_System_Design_Tutorial.pdf)（9 页）。
- **来源记录**：[截图来源索引](课件截图/来源索引.json)，记录讲义与 Tutorial PDF 的 SHA-256、总页数及截图页码。

## 2. 学习顺序与完成标准

### 课件截图

![Lecture Seventeen 第13页：Stuck-At 故障向量示例](课件截图/Lecture_Seventeen/page-13.png)

*学完本周，应能不看答案独立写出此电路覆盖全部 16 个单固定型故障的最小测试向量集，并能独立完成 08 中移动处理器 Capstone 第 16 题的全链路计算。*

### 中文解释

建议顺序：**01 测试与 DFT → 02 数据通路 → 03 加法器 → 08 第一、二部分（Adders & Datapath Tutorial）→ 04 全课程总复习 → 08 第三部分（VLSI Review Tutorial）→ 06 复习题 → 07 勘误复核**。

### 原理深入

把“学会”定义为可以亲手完成：

- [ ] 区分 Logic Verification、Silicon Debug 与 Manufacturing Test，并能读懂 Shmoo 图。
- [ ] 对组合电路求单固定型故障（SA0/SA1）的最小测试向量集，说明 Scan、LFSR/PRSG、BILBO 与 JTAG 的原理。
- [ ] 使用 $B - A = B + \overline{A} + 1$ 的标志位 $C, Z, N, V, S$ 正确区分无符号与有符号比较结果。
- [ ] 比较 Funnel Shifter 与 Barrel Shifter 的内部总线宽度与控制方式，手算 $k-2$ 级 CSA 压缩过程。
- [ ] 写出基-4 Booth 编码表，完成 6 位有符号乘法的三元组划分、符号扩展与移位求和。
- [ ] 写出组 PG 结合律算子，并计算给定 $N$ 下 Brent–Kung、Sklansky、Kogge–Stone 在 $(l,f,t)$ 空间中的级数、扇出与轨道数。
- [ ] 串联全课程：完成端到端“逻辑努力译码器 + Elmore 字线 + Setup/Hold 时序 + 动态/静态功耗”综合计算。

| 日期 | 已完成模块 | 能否独立推导 | 疑问与下一步 |
|---|---|---|---|
|  |  |  |  |
|  |  |  |  |
|  |  |  |  |

### Ref

- **原课件**：[Lecture Seventeen，PDF 第 13、15、19 页](../Lecture_Seventeen.pdf#page=13)；[Lecture Eighteen，PDF 第 7、19、26 页](../Lecture_Eighteen.pdf#page=7)；[Lecture Nineteen，PDF 第 31、37 页](../Lecture_Nineteen.pdf#page=31)。
- **配套练习**：[14 道自编复习题](06_复习题与参考答案.md) · [官方 Tutorial 解析](08_Tutorial解析.md)。

## 3. 如何核对公式与使用 Ref？

### 课件截图

![Lecture Eighteen 第7页：无符号与有符号比较标志位表](课件截图/Lecture_Eighteen/page-07.png)

*示例：本讲义统一采用 $B - A$ 而不是常见的 $A - B$，因此无符号 $C=1$ 对应 $A \le B$。截图忠实保留原文，使用任何公式前请先核对符号约定。*

### 中文解释

笔记的 Ref 区分三种来源：

- **原课件**：直接定位本知识点在本地 PDF 中的物理页码。
- **配套笔记 / 勘误**：指向本仓库内部的推导、Tutorial 解析或勘误核对记录。
- **延伸阅读**：列出核心参考教材与标准，帮助进一步检索；未据此虚构教材页码。

### 原理深入

本周内容最容易出错的三处核验点：

1. **动画留白补全**：`L17` p.13/19、`L18` p.26、`L19` p.13/19/25 在静态导出 PNG 中有空白表格或等号右侧，已在笔记中补全并用 Python 验证。
2. **减法比较方向**：务必确认是 $B - A$ 还是 $A - B$。
3. **数值复算**：`01` 的故障表与 LFSR 序列、`03` 的 $(l,f,t)$ 指标、`08` 中全部三个 Tutorial 的数值答案均已用 `python -I` 独立复算核对。

截图覆盖三份讲义除封面外的 **91 页**与三份 Tutorial 的 **16 页**，保存在 `课件截图/`；复制或分享笔记时请连同 `课件截图/` 一起保留。

### Ref

- **核对记录**：[讲义勘误与易错点](07_讲义勘误与易错点.md)。它是学习记录，不是教师官方勘误。
- **外部资料使用说明**：下列教材与标准为延伸书目，未逐章核读；未据此虚构页码。

#### 延伸参考书目与文档索引

<a id="ref-wh4"></a>
**[WH4]** Neil H. E. Weste & David Money Harris, *CMOS VLSI Design: A Circuits and Systems Perspective*, 4th ed., Addison-Wesley, 2010。检索主题：Design for Testability（Scan, ATPG, BIST, Boundary Scan）、Datapath Functional Units（Comparators, Shifters, Multipliers, Booth Encoding）、Adders（PG Logic, Carry-Skip, Carry-Lookahead, Carry-Select, Parallel-Prefix Tree Taxonomy）。

<a id="ref-rh03"></a>
**[RH03]** Jan M. Rabaey, Anantha Chandrakasan & Borivoje Nikolić, *Digital Integrated Circuits: A Design Perspective*, 2nd ed., Prentice Hall, 2003。检索主题：Arithmetic Building Blocks、Mirror Adder、Barrel Shifter、Array & Tree Multipliers。

<a id="ref-jtag"></a>
**[IEEE 1149.1]** IEEE Standard for Test Access Port and Boundary-Scan Architecture（JTAG）。检索主题：TAP 控制器状态机、`TCK`/`TMS`/`TDI`/`TDO`/`TRST*` 接口与板级互连测试。
