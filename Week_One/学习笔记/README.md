# MES303TC · 第一周图文学习笔记

课程：**Integrated Circuits: Concepts and Design（集成电路：概念与设计）** · 教师：Dr. Abdulqader Mahmoud（Lecture 2–3 另署名 Dr. Wutao Jin）

原始资料：4 份讲义 PDF（Lecture One–Four，共 **163 页**），另有 1 份实验/习题 PDF（[`Tutorials/CMOS_Fabrication_and_Logic_Design.pdf`](../Tutorials/CMOS_Fabrication_and_Logic_Design.pdf)，共 2 页）。以下 9 份 Markdown 均采用「课件截图 → 中文解释 → 原理深入 → Ref」结构。

> **截图是原讲义整页渲染，不是重新制作的幻灯片。** 原图中的笔误、排版错位与动画遮挡保留，正文单独解释正确写法。所有页码均为含封面的 PDF 物理页码。中文解释为整理，原理深入含补充推导与本笔记作者的数值核验，不能把二者都当作教师原话。凡标注〔补充〕的内容都不是课件原文。

## 1. 怎样使用这套笔记？

### 课件截图

![Lecture One 第23页：数字集成电路设计的抽象层次](课件截图/Lecture_One/page-23.png)

*第一周的主线是从顶层到底层再回到器件物理：系统与设计指标 → CMOS 工艺制造 → 门级电路与版图 → 晶体管 I-V 方程与电容。*

### 中文解释

第一周建立 CMOS 超大规模集成电路（VLSI）的全局框架：先明确芯片设计的成本、噪声容限、延迟与功耗等核心指标，再理解硅晶圆上是如何通过光刻与掺杂制造出 nMOS/pMOS 晶体管，接着掌握互补 CMOS 逻辑门、传输门、锁存器/触发器及棒图（stick diagram）版图估算方法，最后推导出 Shockley 一阶 I-V 模型与栅/扩散电容。

| 顺序 | 文件 | 内容 |
|---|---|---|
| 0 | 本页 README | 阅读方法、学习顺序、参考书目和学习记录 |
| 1 | [01_课程导论与VLSI设计指标.md](01_课程导论与VLSI设计指标.md) | Lecture One：课程大纲、VLSI 历史与摩尔定律、设计层次、成品率与成本、VTC 与噪声容限、延迟与功耗 |
| 2 | [02_MOS器件基础与CMOS制造工艺.md](02_MOS器件基础与CMOS制造工艺.md) | Lecture Two：硅晶格与掺杂、MOSFET 能带与开关模型、互补逻辑门、n 阱 CMOS 光刻与自对准工艺流程 |
| 3 | [03_CMOS逻辑门电路与版图设计.md](03_CMOS逻辑门电路与版图设计.md) | Lecture Three：导通互补原则、复合门（AOI/OAI）、传输门与三态门、MUX、D 锁存器与触发器、标准单元与棒图 |
| 4 | [04_CMOS晶体管I-V理论与电容模型.md](04_CMOS晶体管I-V理论与电容模型.md) | Lecture Four：MOS 电容三区、nMOS 线性与饱和 I-V 推导、0.6 μm 工艺算例、pMOS 迁移率比、栅电容与扩散电容 |
| 5 | [05_公式与术语速查.md](05_公式与术语速查.md) | 对照原图记公式、单位、适用条件及中英文术语 |
| 6 | [06_复习题与参考答案.md](06_复习题与参考答案.md) | 14 道自编图文复习题：每题配原图、题意、解析与来源 |
| 7 | [07_讲义勘误与易错点.md](07_讲义勘误与易错点.md) | 原图证据、问题、正确写法与核验理由（含隐藏页与动画空白页说明） |
| 8 | [08_Tutorial解析.md](08_Tutorial解析.md) | `CMOS_Fabrication_and_Logic_Design.pdf` 全 11 题详细参考解答与数值核验 |

### 原理深入

本周四讲可以串成一条从系统指标到器件物理的完整设计链：

```text
Lecture 1 (系统与指标)
  成品率 Y 与管芯成本 ∝ (Area)^4；噪声容限 NM_H / NM_L；延时 t_p = 0.69 RC；能耗 E = C_L V_DD^2
  ↓ 指标落到硅片上需要什么器件？
Lecture 2 (器件与制造)
  Si 掺杂 (n+/p+) → nMOS / pMOS 开关 → 反相器/NAND/NOR → 6 张掩膜版 + 自对准多晶硅栅制造流程
  ↓ 如何用开关搭出复杂组合与时序逻辑并画出版图？
Lecture 3 (电路与版图)
  导通互补 (串联↔并联) → AOI/OAI → 传输门/三态门/MUX → D 锁存器与主从触发器 → 棒图与 8λ 轨道面积估算
  ↓ 开关导通时电流到底多大、速度多快？
Lecture 4 (晶体管物理)
  Shockley 一阶 I-V 模型 (截止/线性/饱和，β = μ C_ox W/L) + C_g 与寄生扩散电容 C_sb/C_db
```

阅读每个模块建议做四件事：

1. **看截图**：找到标题、图注、波形或版图颜色的含义。
2. **读中文解释**：回答“这页在解决什么问题？”
3. **读原理深入**：回答“公式从哪里来？边界条件是什么？数值如何手算？”
4. **查 Ref**：回到指定 PDF 页；需要更系统理解时查延伸书目。

### Ref

- **原课件**：[Lecture One](../Lecture_One.pdf)（52 页，含隐藏页 16–18、21）· [Lecture Two](../Lecture_Two.pdf)（50 页）· [Lecture Three](../Lecture_Three.pdf)（40 页）· [Lecture Four](../Lecture_Four.pdf)（21 页）。原 PDF 未修改。
- **官方习题**：[`Tutorials/CMOS_Fabrication_and_Logic_Design.pdf`](../Tutorials/CMOS_Fabrication_and_Logic_Design.pdf)（2 页），未修改。
- **来源记录**：[截图来源索引](课件截图/来源索引.json)，记录源 PDF 的 SHA-256、总页数及截图页码。

## 2. 学习顺序与完成标准

### 课件截图

![Lecture Four 第15页：Shockley 一阶 nMOS I-V 模型汇总](课件截图/Lecture_Four/page-15.png)

*学完本周，应能从门级真值表出发画出互补 CMOS 晶体管级电路与棒图，并用 Shockley 方程手算给定偏置下的线性区/饱和区电流。*

### 中文解释

建议学习顺序：01 课程导论与指标 → 02 MOS 与制造工艺 → 03 电路与版图 → 04 晶体管 I-V 与电容 → 08 Tutorial 解析（边做边对照讲义）→ 06 复习题 → 07 勘误复核。参考用时：01 约 50 分钟，02 约 60 分钟，03 约 70 分钟，04 约 50 分钟，08 约 60 分钟，06–07 约 45 分钟。

### 原理深入

把“学会”定义为可以亲手完成：

- [ ] 区分 NRE 成本与经常性成本，并用缺陷模型解释为何管芯成本大致随面积的 4 次方增长。
- [ ] 从 VTC 曲线的斜率为 $-1$ 点定义 $V_{IL}$、$V_{IH}$、$V_{OL}$、$V_{OH}$，并计算 $NM_H$ 与 $NM_L$。
- [ ] 证明一阶 RC 阶跃响应的 50% 延时 $t_p = \ln(2)RC \approx 0.69RC$，并解释为何电容充电总能耗为 $C_L V_{DD}^2$ 而电容仅储存一半。
- [ ] 写出 n 阱 CMOS 反相器制造流程的 6 张基本掩膜版顺序，并解释为何多晶硅栅可以实现“自对准”。
- [ ] 给定任意反相布尔函数（如 $\overline{(A+B)(C+D)}$），用导通互补原则画出 PUN 与 PDN，再画出对应的棒图并按 $8\lambda$ 轨道估算面积。
- [ ] 解释为何 nMOS 传强 0 弱 1、pMOS 传强 1 弱 0，以及传输门（TG）如何解决阈值损失。
- [ ] 说明 D 锁存器与主从 D 触发器的区别，以及不交叠时钟如何避免保持时间竞争（race condition）。
- [ ] 推导 nMOS 线性区与饱和区 $I_{ds}$ 方程，并能代入 $t_{\mathrm{ox}}$、$\mu_n$、$W/L$ 计算 $\beta$ 与工作区电流。

| 日期 | 已完成模块 | 能否独立推导 | 疑问与下一步 |
|---|---|---|---|
|  |  |  |  |
|  |  |  |  |
|  |  |  |  |

### Ref

- **原课件**：[Lecture Four，PDF 第 15 页](../Lecture_Four.pdf#page=15)。
- **配套练习**：[14 道自编复习题](06_复习题与参考答案.md) 与 [Tutorial 11 题解析](08_Tutorial解析.md)。

## 3. 如何核对公式与使用 Ref？

### 课件截图

![Lecture Four 第11页：受 PPT 动画影响，截图仅显示等号左端](课件截图/Lecture_Four/page-11.png)

*示例：Lecture Four 第 11、13、14 页在原 PPT 中使用了分步动画，直接导出 PDF/PNG 时部分公式为空白。截图忠实保留原稿，完整公式已在对应笔记与 05 速查中补全，并在 07 勘误中记录。*

### 中文解释

笔记的 Ref 区分三种来源：

- **原课件**：直接定位本知识点在本地 PDF 中的位置（如 `../Lecture_One.pdf#page=29`）。
- **推导依据 / 配套笔记**：指向 `05` 公式速查、`06` 复习题、`07` 勘误或 `08` Tutorial 解析。
- **延伸阅读**：列出讲义第 4 页指定的教材与经典参考书，帮助进一步查证；未据此虚构页码。

### 原理深入

本周公式核验重点：

- **单位量纲**：$C_{\mathrm{ox}} = \varepsilon_{\mathrm{ox}}/t_{\mathrm{ox}}$ 中，$\varepsilon_{\mathrm{ox}} = 3.9\varepsilon_0$，务必乘以 $\varepsilon_0 = 8.854\times 10^{-14}\ \mathrm{F/cm}$；$t_{\mathrm{ox}} = 100\ \text{\AA} = 10^{-6}\ \mathrm{cm}$。
- **区段判据**：计算 $I_{ds}$ 前先检查 $V_{gs} > V_t$ 是否成立，再比较 $V_{ds}$ 与 $V_{dsat} = V_{gs} - V_t$。
- **跨讲义一致性**：Lecture One 主要改编自 Rabaey《Digital Integrated Circuits》第 1 章，Lecture Two–Four 主要改编自 Weste & Harris《CMOS VLSI Design》（第 4 版）第 1、2 章，符号习惯略有差异（例如 $V_M$ 与 $V_{\mathrm{th}}$、$\varepsilon_{\mathrm{ox}}$ 的书写），见 [07 勘误](07_讲义勘误与易错点.md)。

截图覆盖四份讲义除封面外的所有页面及 Tutorial 全部 2 页，保存在 `课件截图/` 下。复制或分享笔记时请连同 `课件截图/` 一起保留。

### Ref

- **原课件**：[Lecture One，PDF 第 4 页](../Lecture_One.pdf#page=4)；[Lecture Four，PDF 第 11 页](../Lecture_Four.pdf#page=11)。
- **核对记录**：[讲义勘误与易错点](07_讲义勘误与易错点.md)。它是学习记录，不是教师官方勘误。
- **外部资料使用说明**：下列教材为课程指定参考书目（见 Lecture One 第 4 页），未逐章核读，未虚构页码。

#### 延伸参考书目与文档索引

<a id="ref-wh"></a>
**[WH]** Neil H. E. Weste & David Money Harris, *CMOS VLSI Design: A Circuits and Systems Perspective*, 4th ed., Addison-Wesley。课程主教材（Lecture 2–4 幻灯片主要来源）。检索主题：CMOS 开关与逻辑门、棒图与版图规则、Shockley 晶体管 I-V 模型、栅与扩散电容。

<a id="ref-rabaey"></a>
**[Rabaey]** Jan M. Rabaey, Anantha Chandrakasan & Borivoje Nikolic, *Digital Integrated Circuits: A Design Perspective*, Prentice Hall。课程参考书（Lecture 1 主要来源）。检索主题：VLSI 设计指标、晶圆成品率与成本、VTC 与噪声容限、一阶 RC 延时与开关能耗。

<a id="ref-ms"></a>
**[MS]** G. S. May & S. M. Sze, *Fundamentals of Semiconductor Fabrication*, John Wiley & Sons。课程教材（工艺方向）。检索主题：硅氧化、光刻、离子注入、CVD 与金属化。

<a id="ref-kl"></a>
**[KL]** Sung-Mo Kang & Yusuf Leblebici, *CMOS Digital Integrated Circuits: Analysis & Design*, McGraw-Hill。课程参考书。检索主题：MOSFET 器件物理、深亚微米速度饱和与泄漏电流。
