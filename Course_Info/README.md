# MES303TC · 课程信息与模块说明（Module Specification）

来源：[MES303TC_Module_Specification.docx](MES303TC_Module_Specification.docx)（未修改）；考核权重核对参考：[Lecture_One.pdf 第 5 页](../Week_One/Lecture_One.pdf#page=5)。

[返回仓库首页](../README.md)

> 本文整理自课程官方模块说明书 `MES303TC_Module_Specification.docx`，保留关键英文原文摘录并提供中文摘要。凡标注〔核对〕或〔补充〕的内容为基于仓库现有文档的整理说明，不代表教师最新口头通知；**一切考核权重、截止日期与工具要求请以 LMO 官方发布为准**。

---

## 1. 基本信息（Module Overview）

| 项目 | 英文原文 | 中文说明 |
|---|---|---|
| 课程名称 | Integrated Circuits – Concepts and Design | 集成电路：概念与设计 |
| 课程代码 | `MES303TC` | MES303TC |
| 开设院系 | School of CHIPS | 芯片学院（School of CHIPS） |
| 课程级别 | Level 3 (FHEQ Level 6) | 本科四年级 / FHEQ 6 级 |
| 学分 | 5 Credits | 5 学分 |
| 先修课程 | `MES207TC` | MES207TC |
| 适用专业 | BEng Microelectronic Science and Engineering with Contemporary Entrepreneurialism | 微电子科学与工程（当代创业方向）工学学士 |
| 学时分配 | Lectures 52 h（`4×13`）、Lab / Practicals 24 h（`4×6`）、Private Study 74 h，共 **150 h** | 讲授 52 学时 + 实验 24 学时 + 自主学习 74 学时 = 150 学时 |

---

## 2. 课程目标与适用性（Aims and Fit of Module）

**英文原文**：
> This module aims to familiarise students with some basic concepts of silicon based microelectronics, IC technology, and IC design by using a professional design tool; to prepare students for entering the Si semiconductor industry.

**中文摘要**：
本课程旨在让学生掌握硅基微电子学、集成电路制造工艺与集成电路设计的基本概念，并通过专业 EDA 设计工具完成电路设计、版图绘制与仿真验证，为进入硅半导体行业打下基础。

---

## 3. 学习成果（Learning Outcomes A–F）

完成本课程后，学生应能够：

| 编号 | 英文原文 | 中文解释 |
|---|---|---|
| **A** | Apply the knowledge of how to analyse, design and lay-out simple MOS integrated circuits (ICs) | 运用所学知识分析、设计与绘制基础 MOS 集成电路版图 |
| **B** | Understand advanced silicon IC technology and its theoretical underpinning to design CMOS ICs | 理解先进硅基 IC 工艺及其理论基础，并用于指导 CMOS 集成电路设计 |
| **C** | Understand essential fabrication steps and related manufacturing issues for MOS-based IC design to apply industry standard circuit design | 理解 MOS 集成电路的关键制造步骤及相关工艺问题，以符合工业标准开展电路设计 |
| **D** | Implement a professional design tool to design, layout and test by simulation digital circuit cells | 使用专业 EDA 工具完成数字电路单元的原理图设计、版图绘制与仿真测试 |
| **E** | Consider fundamental design issues for silicon IC's taking into account manufacturing and technology variation | 在硅基 IC 设计中考虑制造偏差与工艺波动（如 PVT、失配）等基本问题 |
| **F** | Apply knowledge and understanding of current R&D practice for integrated circuit design industry | 将对当前 IC 设计行业研发实践的理解应用于工程分析与设计 |

---

## 4. 教学方法与课程大纲（Teaching & Syllabus）

### 4.1 教学方式（Method of Teaching and Learning）
> This module will be delivered through a combination of formal lectures, tutorials and both supervised and unsupervised laboratory (CMOS IC design) sessions.

课程采用**课堂讲授（Lectures）+ 习题辅导（Tutorials）+ 指导及自主上机实验（Laboratories）**相结合的方式。

### 4.2 教学大纲主题梳理（Syllabus）

Module Specification 中的 Syllabus 按两大主线展开（注：原文中提及 Tanner Tools 及 Assignments 1–4 属于早期大纲表述；本学期实际配套实验与作业见 [Laboratories](../Laboratories/学习笔记/README.md) 与 [Assignment 2](../Assignment/README.md)，已全面采用 MATLAB 与 Cadence Virtuoso / GPDK045 流程）：

1. **MOS 器件与 CMOS 电路基础**：
   - MOST 晶体管物理与模型、CMOS 反相器、制造工艺回顾、版图与设计规则（Design Rules）、闩锁效应（Latch-up）、寄生电容模型、瞬态响应与延时计算。
   - MOS 逻辑家族演进（电阻负载、饱和/非饱和 MOS 负载、耗尽型负载 nMOS）、尺寸缩放（Scaling）。
   - 静态 CMOS 组合逻辑（NAND、NOR）、扇出（Fan-out）、主从 JK 触发器、十进制/BCD 计数器。
   - 动态 CMOS（传输门、移位寄存器、预充与多米诺 Domino 逻辑、电荷共享与电荷耦合问题）。
2. **存储器与模拟 CMOS 基础**：
   - 静态与动态存储器（SRAM、ROM/FAMOS、3T/1T DRAM、灵敏放大器与哑元 Dummy Cell）。
   - 模拟 CMOS 基本单元（共源极有源负载放大器、电流源、CMOS 差分放大器、频率响应、亚阈值超低功耗与温度效应）。
3. **硅基微电子制造工艺（Silicon Fabrication）**：
   - **氧化（Oxidation）**：硅片制备、干氧/湿氧热氧化、厚/薄氧化层模型、MOS 电容氧化层漏电机制（Fowler–Nordheim 隧穿、Poole–Frenkel 发射、陷阱辅助隧穿 TAT、应力诱导漏电 SILC）。
   - **薄膜沉积与金属化（Thin Film Deposition & Metallization）**：PVD、CVD、外延生长、欧姆接触与互连、High-$k$ / Metal Gate 与 Low-$k$ 介质。
   - **光刻与刻蚀（Photolithography & Etching）**：涂胶、紫外曝光、显影、正胶/负胶、洁净室概念、干法/湿法刻蚀、浅沟槽隔离（STI）。
   - **掺杂（Doping）**：固态扩散（预淀积与推进）、离子注入（射程 Range 与离散 Straggle、缺陷修复）、快速热退火（RTA）。
   - **工艺集成与封装（Process Integration & Packaging）**：集成无源/有源器件及封装类型与要求。

### 4.3 推荐教材（Recommended Texts）

- **Gary S. May & Simon M. Sze**, *Fundamentals of Semiconductor Fabrication*, John Wiley & Sons (ISBN: `0471232793`).
- 〔补充〕本仓库主讲义（`Week_One`–`Week_Five`）另改编自 **N. Weste & D. Harris**, *CMOS VLSI Design: A Circuits and Systems Perspective* (4th ed.) 配套幻灯片（见各讲幻灯片页脚）。

---

## 5. 考核方式与权重不一致说明（Assessment）

> [!WARNING]
> **〔核对〕文档间考核权重存在明显不一致，请务必以 LMO 官方通知为准！**

### 5.1 两份原始文档的对比

1. **`Week_One/Lecture_One.pdf`（第 5 页）给出的考核表**：
   - `#001` **Assignment 1**（CW，评估 LO A–D）：**30%**（无补考 `N`）
   - `#002` **Individual Industry Design Project**（CW，评估 LO A–F）：**70%**（无补考 `N`）
   - 合计：**100%**（共 2 项）。

2. **`MES303TC_Module_Specification.docx`（Assessment 表格）中的原始 XML 记录**：
   - `#001` **Assignment 1**（CW，评估 LO A–D）：权重列在 Word XML 中同时包含修订/删除文本，直接提取呈乱码 **`3015`**（推测原为 `30` 修改为 `15` 时未接受修订），无补考 `N`。
   - `#002` **Assignment 2**（CW，评估 LO A, C, D）：权重 **`15`**，无补考 `N`（该行在部分不读取 Word 修订标记的查看器中可能显示异常或与 `#001` 混排）。
   - `#003` **Individual Industry Design Project**（CW，评估 LO A–F）：权重 **`70`**，无补考 `N`。
   - 若 `#001` 为 15%、`#002` 为 15%、`#003` 为 70%，三项合计为 **100%**；这与仓库 `Assignment/` 目录中存在独立评分标准的 [`Assignment_2.pdf`](../Assignment/Assignment_2.pdf) 吻合，但与 `Lecture_One.pdf` 第 5 页的 `30% + 70%` 表述不一致。

### 5.2 补考政策提示（Resit Policy）
- 依据说明书注释：本课程所有考核组件 Resit 均为 `N`；对本科最后一年（Year 4 / Level 3）学生，同一学年内不设同学年补考机会，需在下一常规考试/考核周期参加重修/补考（具体以学校与 LMO 规定为准）。

---

## Ref

- **模块说明书原件**：[MES303TC_Module_Specification.docx](MES303TC_Module_Specification.docx)
- **课程导论讲义**：[Lecture_One.pdf 第 3–5 页](../Week_One/Lecture_One.pdf#page=3)
- **相关学习指南**：[Assignment 2 学习指南](../Assignment/README.md) · [Lab 1–8 实验学习笔记](../Laboratories/学习笔记/README.md)
