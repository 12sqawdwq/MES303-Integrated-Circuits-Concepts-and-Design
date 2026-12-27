# MES303 · Integrated Circuits: Concepts and Design

MES303TC《集成电路：概念与设计》课程学习资料与中文图文笔记。

**开始阅读：[第一周学习笔记目录](Week_One/学习笔记/README.md)**

## Assignment 2 · A synchronous BCD counter in 45 nm CMOS

> **Standalone Project Showcase & Reproducible Deliverable:** [MES303TC-CW2-GPDK045-BCD-Counter](https://github.com/12sqawdwq/MES303TC-CW2-GPDK045-BCD-Counter) (GPDK045-only source, datasets, scripts & compiled 40-page PDF report)

Four JK flip-flops and three NAND2–inverter pairs are laid out first as a **71.6 × 3.2 µm** single-row baseline (`2.25 GHz` post-layout) and then refactored into a compact **20.4 × 12.8 µm** four-row mirrored bit-slice macro (`2.47 GHz` post-layout, cutting `Q0`–`CLK` crosstalk from `147` to `1.3 mV`). The GPDK045 counter counts from 0 to 9, rolls over to 0 and recovers from any unused state in at most two clocks.

[![Virtuoso layout of the 4-row bit-slice GPDK045 counter](Assignment/CW2/figures/task3/bcd_4row_layout.png)](Assignment/CW2/figures/task3/bcd_4row_layout.png)

| Physical design | Post-layout simulation at 100 MHz |
|:---:|:---:|
| ![JK flip-flop with shared power rails](Assignment/CW2/figures/task2/jkff_layout.png) | ![Two complete decimal cycles in ViVA](Assignment/CW2/figures/task3/bcd_4row_post_two_decades.png) |
| One of the four flip-flops | Q3 goes high only for counts 8 and 9 |

The schematic passed at **4.85 GHz** (`206 ps`). After parasitic extraction, the single-row layout reached **2.25 GHz** (`445 ps`) and the four-row bit-slice layout improved this to **2.47 GHz** (`404 ps`). [Standalone CW2 Showcase Repo](https://github.com/12sqawdwq/MES303TC-CW2-GPDK045-BCD-Counter) · [Follow the three design tasks](Assignment/CW2/README.md) · [Measurement data](Assignment/CW2/data/) · [English report source](Assignment/CW2/report.tex)

## Course notes

| 周次 | 讲次 | 主题 | 笔记入口 |
|---|---|---|---|
| Week One | Lecture 1–4 | 课程导论与 VLSI 发展、MOS 器件与制造工艺、电路与版图、CMOS 晶体管理论 | [Week_One/学习笔记](Week_One/学习笔记/README.md) |
| Week Two | Lecture 5–8 | 非理想晶体管效应、SPICE 仿真、直流与瞬态响应、延时与逻辑努力 | [Week_Two/学习笔记](Week_Two/学习笔记/README.md) |
| Week Three | Lecture 9–12 | 功耗、互连线、组合电路设计、电路族（动态/多米诺/传输管） | [Week_Three/学习笔记](Week_Three/学习笔记/README.md) |
| Week Four | Lecture 13–16 | 时序电路、SRAM、存储阵列（DRAM/ROM/PLA）、电路设计陷阱 | [Week_Four/学习笔记](Week_Four/学习笔记/README.md) |
| Week Five | Lecture 17–19 | 测试与可测性设计、数据通路、加法器；全课程总复习 | [Week_Five/学习笔记](Week_Five/学习笔记/README.md) |
| 实验 | Lab 1–8 | MATLAB 器件/反相器建模 → Cadence Virtuoso 门级、PVT、版图、后仿真、4 位行波进位加法器 | [Laboratories/学习笔记](Laboratories/学习笔记/README.md) |
| 作业 | Assignment 2 | GPDK045 反相器/缓冲器、NAND2 与 PTD/JK 触发器、同步 BCD 计数器（单行 & 四行 Bit-Slice） | [Assignment](Assignment/README.md) · [独立展示仓库](https://github.com/12sqawdwq/MES303TC-CW2-GPDK045-BCD-Counter) |
| 拓展 | Additional 1/2/4 + 论文 | FinFET、3D IC、存内计算（CIM）、脉冲神经形态计算综述 | [Additional_Lectures/学习笔记](Additional_Lectures/学习笔记/README.md) |
| 自学项目 | 最小 CPU（私有仓库） | 从 4 位 TD4 到 RISC-V SoC：RTL、综合、版图、寄生提取与后仿真；独立于课程评分 | [Extensions/mini-cpu](Extensions/mini-cpu) |
| 课程信息 | Module Spec | 教学目标、学习成果 A–F、教学大纲、考核方式 | [Course_Info](Course_Info/README.md) |

## 课件截图

![第一周讲义：课程大纲（Syllabus）](Week_One/学习笔记/课件截图/Lecture_One/page-03.png)

## 中文解释

本仓库整理 MES303TC 的 19 份讲义（共 654 页幻灯片）、8 份课程 Tutorial、8 份实验指导、作业说明与 4 份拓展资料。讲义按主题每 4 讲归为一“周”（课程资料未给出逐周日程，此分组只为阅读方便，不代表实际授课周次）。每周一套 Markdown 笔记：

```text
Week_X/
├── Lecture_*.ppt / .pptx     原讲义（未修改）
├── Lecture_*.pdf             由 PowerPoint 转换的 PDF，PDF 页码 = 幻灯片编号
├── Tutorials/                本周对应的官方 Tutorial 题目
└── 学习笔记/
    ├── README.md             本周目录、学习顺序、完成标准、延伸书目
    ├── 01–04_*.md            每讲一份（Week_Five 的 04 为全课程总复习）
    ├── 05_公式与术语速查.md
    ├── 06_复习题与参考答案.md
    ├── 07_讲义勘误与易错点.md
    ├── 08_Tutorial解析.md     官方 Tutorial 的逐题参考解答
    └── 课件截图/              整页渲染 PNG 与 来源索引.json

Laboratories/                 Laboratory_1–8.pdf、Codes/（Lab 1–2 MATLAB 参考脚本）、学习笔记/
Assignment/                   Assignment 2 题目与评分标准、学习指南 README
Additional_Lectures/          FinFET、3DIC、Compute-in-Memory 讲座与神经形态计算综述论文、学习笔记/
Course_Info/                  模块说明（Module Specification）原文与中文摘要
```

课程主线：

```text
MOS 器件物理与制造工艺（W1）
  → 非理想效应、SPICE、反相器 DC/瞬态、RC 延时与逻辑努力（W2）
  → 功耗、互连线、组合逻辑与电路族（W3）
  → 时序元件与时序约束、SRAM/DRAM/ROM 阵列、设计陷阱（W4）
  → 测试与 DFT、数据通路与加法器（W5）
  → 实验：MATLAB 建模 → Cadence 原理图 → 版图/DRC/LVS → 寄生提取与后仿真（Lab 1–8, Assignment 2）
```

## 原理深入

每个知识模块按 **课件截图 → 中文解释 → 原理深入 → Ref** 组织：

1. 对照原图理解课件在解决什么问题。
2. 阅读中文说明，确认符号、单位与物理含义。
3. 学习补充推导、适用条件与可手算的验证方法。
4. 沿 Ref 回到原 PDF 页码，或查阅延伸参考资料。

截图宽 1920 像素，由 PowerPoint 直接从原 .ppt/.pptx 导出，覆盖全部讲义除封面外的 635 页（Lecture One 原文件中隐藏的第 16–18、21 页也一并导出，以保证 PDF 页码与幻灯片编号一致）。笔记按主题选图，原图中的笔误不做涂改，而在正文和勘误页说明。各周 `08_Tutorial解析.md` 给出官方 Tutorial 的逐步解答，数值均经独立复算。公式使用 Markdown + LaTeX；可在 GitHub 或支持数学公式的编辑器中阅读。

## Ref

- **原课件**：MES303TC *Integrated Circuits – Concepts and Design*；讲义改编自 N. Weste & D. Harris, *CMOS VLSI Design: A Circuits and Systems Perspective*（4th ed.）配套幻灯片（见幻灯片页脚）；[课程大纲所在页：Lecture One，第 3 页](Week_One/Lecture_One.pdf#page=3)。
- **详细引用与延伸书目**：见各周 `学习笔记/README.md`。
- **截图溯源**：各周 `学习笔记/课件截图/来源索引.json` 记录原文件与 PDF 的 SHA-256 及截图页码，例如[第一周](Week_One/学习笔记/课件截图/来源索引.json)。
- **拓展资料**：Additional lecture 1（Chenming Hu，FinFET）、2（FNAL，3DIC）、4（Onur Mutlu，Compute-in-Memory）及 Gebregiorgis et al., *Microprocessors and Microsystems* (2025)，[doi:10.1016/j.micpro.2025.105240](https://doi.org/10.1016/j.micpro.2025.105240)（CC BY 4.0）。课程资料中没有 Additional lecture 3。

> 中文笔记与补充推导不等于教师原话；复习题与 Tutorial 解答为学习整理，并非官方答案；勘误并非教师官方勘误；实验与作业笔记是学习指南，不是可直接提交的报告。原课件、拓展讲座及其中引用的图表、研究资料归相应权利人所有；本仓库未对这些材料授予额外许可。
