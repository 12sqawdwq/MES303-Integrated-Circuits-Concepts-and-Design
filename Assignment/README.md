# Assignment 2 · 学习指南与自查清单（GPDK045 标准单元与 BCD 计数器）

来源：[Assignment_2.pdf](Assignment_2.pdf)（1 页）· [Assignment_2_Marking_Criteria.pdf](Assignment_2_Marking_Criteria.pdf)（2 页，Sem 1 2026/27）· **工程实现与报告源码**：[CW2/README.md](CW2/README.md) · [CW2/report.tex](CW2/report.tex)。

[返回仓库首页](../README.md) · [CW2 calculations and report](CW2/README.md)

> **声明**：本页是面向 `Assignment 2` 的**中文学习指南与工程自查清单**，用于梳理设计流程、物理约束与评分细则，**不是可直接提交的实验报告**。请独立完成 Cadence 仿真、版图绘制与报告撰写，并遵守课程学术诚信规范。

---

## 1. 作业总览与工艺背景

`Assignment 2` 要求在 **45 nm GPDK045** 工艺下，完成从**晶体管尺寸设计 → 原理图仿真 → 物理版图 → DRC/LVS → 寄生参数提取（PEX）→ 后仿真（Post-layout Simulation）**的完整数字标准单元与时序系统设计流程。

### 三大核心任务

| 任务 | 电路模块 | 关键要求 | 对应课程笔记 |
|---|---|---|---|
| **Task 1** | **CMOS Inverter（反相器）** 与 **CMOS Buffer（缓冲器）** | 合理选择 $W_n, W_p$ 实现近似对称开关特性（$t_{pHL} \approx t_{pLH}$），完成全流程验证 | [W1 L4 反相器理论](../Week_One/学习笔记/README.md)、[W2 L7–L8 瞬态与延时](../Week_Two/学习笔记/README.md) |
| **Task 2** | **NAND2** → **Pulse Transition Detector (PTD)** 与 **JK Flip-Flop** | 以自设计的 NAND2 为基础模块搭建脉冲边沿检测器（PTD）与 JK 触发器 | [W3 L11 组合逻辑](../Week_Three/Lecture_Eleven.pdf)、[W4 L13 时序电路](../Week_Four/学习笔记/README.md) |
| **Task 3** | **Synchronous BCD Counter（同步 BCD 计数器）** | 集成前述触发器与组合逻辑，完成 0–9 十进制同步计数与全流程后仿真 | [W4 L13 时序约束](../Week_Four/学习笔记/README.md)、[Lab 6–8 版图与集成](../Laboratories/学习笔记/README.md) |

---

## 2. 题目九项要求逐条拆解

`Assignment_2.pdf` 列出了 9 项必须覆盖的工程与分析步骤：

1. **对称开关尺寸设计（Transistor Sizing）**：
   - 依据 $\mu_n / \mu_p$ 迁移率比（GPDK045 下需先通过单管或反相器 DC/瞬态仿真标定等效驱动比，通常 $\beta = W_p/W_n \approx 1.5\text{–}2.5$ 之间，具体由工艺实测决定），使 $t_{pHL} \approx t_{pLH}$ 且开关阈值 $V_M \approx V_{DD}/2$。
2. **Cadence EDA 原理图搭建与仿真**：
   - 在 Virtuoso ADE（Spectre）中完成 DC 传输特性（VTC）与瞬态响应（Transient）仿真。
3. **提取关键时序与输出指标**：
   - 测量传播延时 $t_{pHL}, t_{pLH}, t_{pd} = (t_{pHL}+t_{pLH})/2$、上升/下降时间 $t_r, t_f$（通常取 10%–90% 或 20%–80%，报告中须明确标注定义并前后一致）。
4. **物理版图设计（Physical Layout）**：
   - 绘制标准单元版图，注意统一电源轨（VDD/GND）高度、衬底/阱接触（Tap/Guard Ring）、金属层走线方向与引脚（Pin）命名一致性。
5. **物理验证（DRC 与 LVS）**：
   - 使用 Assura / Pegasus / Calibre（视机房配置而定）通过 Design Rule Check（DRC）与 Layout-Versus-Schematic（LVS），做到 **0 DRC errors** 且 **LVS clean**。
6. **寄生参数提取与后仿真（PEX & Post-Layout Simulation）**：
   - 提取 RC/C 寄生网表（`av_extracted` / Calibre PEX），在相同激励与负载电容下重跑瞬态仿真。
7. **功耗测量与分析（Dynamic / Internal Power）**：
   - 通过积分电源电流 $P_{\mathrm{avg}} = \frac{1}{T}\int_0^T V_{DD}\,I_{VDD}(t)\,dt$ 测量动态功耗与内部开关功耗，区分开关功耗 $P_{\mathrm{sw}} = \alpha C_L V_{DD}^2 f$ 与短路/静态功耗。
8. **三方对比（Theoretical vs. Schematic vs. Post-Layout）**：
   - 将手算理论预测、前仿真（Schematic）与后仿真（Post-layout）的延时与功耗列成对比表，量化解释差异来源（互连金属电容/电阻、扩散区寄生电容 $C_{db}, C_{sb}$、多晶硅栅电阻等）。
9. **设计折中讨论（Trade-offs）**：
   - 结合具体仿真数据讨论 **速度（Speed）、功耗（Power）、面积（Area）与驱动能力（Drive Strength）** 四者之间的权衡。

---

## 3. 评分标准与报告格式硬性要求

来源：[Assignment_2_Marking_Criteria.pdf](Assignment_2_Marking_Criteria.pdf)（第 2 页）。

### 3.1 格式与页数红线（-10% 扣分项）

- **提交方式**：电子版提交至 LMO（截止前）。
- **页数限制**：正文 **不超过 30 页 A4**（不含附录 Appendix）。
- **排版要求**：正文字号 **不小于 11 pt**，页边距 **不小于 1.5 cm**。
- **超时/超页惩罚**：违反页数或格式规定将扣减 **-10%**。
- **图表规范**：所有原理图、版图与仿真波形必须有清晰坐标轴名称、单位与图注（Label, Axis, Units）。

### 3.2 分项分值明细（满分 100 分）

| 评分板块 | 细项 | 分值 | 小计 | 备考建议 |
|---|---|---|---|---|
| **Section 1：Task 1**<br>（Inverter & Buffer） | 任务描述与原理图 | 5 | **20** | 说明 $W_p/W_n$ 选取依据；Buffer 建议展示两级反相器或等效尺寸级联 |
| | 版图、PEX、DRC/LVS、功耗仿真 | 5 | | 附 DRC/LVS 通过截图与寄生提取视图 |
| | 后仿真与理论计算对比 | 10 | | **占 Section 1 一半分数**！务必列出手算公式、前仿、后仿对比表并解释偏差 |
| **Section 2：Task 2**<br>（NAND2, PTD & JK FF） | 任务描述与原理图 | 5 | **30** | 说明 PTD（脉冲边沿检测）工作原理与 JK 触发器避免空翻（Race-around）的机制 |
| | 版图、PEX、DRC/LVS、功耗仿真 | 15 | | **占 15 分**！层次化版图与子模块 LVS/PEX 务必完整 |
| | 后仿真与理论计算对比 | 10 | | 对比 NAND2 逻辑努力/延时理论与 JK 触发器 $t_{\mathrm{setup}}, t_{\mathrm{hold}}, t_{c\text{-}q}$ 后仿结果 |
| **Section 3：Task 3**<br>（Synchronous BCD Counter） | 任务描述与原理图 | 5 | **35** | 给出状态转移表（0000→1001→0000）、卡诺图化简或激励方程与同步时钟连接 |
| | 版图、PEX、DRC/LVS、功耗仿真 | 20 | | **全报告最高权重单项（20 分）**！确保顶层布线整洁、LVS 匹配与完整周期功耗波形 |
| | 后仿真与理论计算对比 | 10 | | 验证 10 个状态计数波形正确性，对比最高工作频率 $f_{\max}$ 的理论与后仿差异 |
| **Section 4：Conclusion** | 总结与工程折中分析 | 5 | **5** | 紧扣第 9 项要求：速度/功耗/面积/驱动能力权衡 |
| **Section 5：Presentation** | 报告结构与版面清晰度 | 4 | **10** | 目录、编号、图表交叉引用、勿超 30 页 |
| | 英文语言规范 | 3 | | 时态一致、避免口语化 |
| | 学术/专业写作质量 | 3 | | 结论有数据支撑，客观分析误差 |
| **总计** | | **100** | **100** | |

> 〔核对〕原评分表 PDF（第 2 页）存在几处排版笔误：Section 2 与 Section 3 的标题行仍误印为 `Task 1 [20% Total]` 与 `Task 1 [30% Total]`（但小计分别为 30 与 35，五部分总和 $20+30+35+5+10=100$ 正确）；`DRV` 为 `DRC` 之笔误；`appedix` 为 `appendix` 之笔误。撰写报告时仍按 Task 1 / Task 2 / Task 3 对应 Section 1 / 2 / 3 即可。

---

## 4. 提交前自查清单（Checklist）

- [ ] **Task 1 (Inverter & Buffer)**：完成 $W_p/W_n$ 扫描或对称延时计算；前仿/版图/DRC/LVS/PEX/后仿/功耗全部齐全。
- [ ] **Task 2 (NAND2, PTD, JK FF)**：NAND2 尺寸按等效串联导通电阻放大（NMOS 串联 $\times 2$）；PTD 脉冲宽度足够可靠触发后级；JK 触发器在后仿下无竞争冒险或建立/保持违例。
- [ ] **Task 3 (BCD Counter)**：状态 `1001` (9) 下一拍准确回到 `0000` (0)，无进入 `1010`–`1111` 死锁风险（建议检查上电或非法状态自恢复）；后仿时序满足时钟周期约束。
- [ ] **定量对比表**：每个任务均有「理论计算 vs. Schematic 前仿 vs. Post-layout 后仿」的延时与功耗对比表。
- [ ] **报告合规性**：正文 $\le 30$ 页 A4，字体 $\ge 11\text{ pt}$，页边距 $\ge 1.5\text{ cm}$，所有波形图均含坐标轴名称与单位。

---

## Ref

- **作业题目**：[Assignment_2.pdf](Assignment_2.pdf)
- **评分标准**：[Assignment_2_Marking_Criteria.pdf](Assignment_2_Marking_Criteria.pdf)
- **前置实验参考**：[Lab 4 CMOS 门电路](../Laboratories/学习笔记/04_Lab4_晶体管级CMOS门与加法器.md) · [Lab 6 版图与 DRC/LVS](../Laboratories/学习笔记/06_Lab6_版图设计与DRC_LVS验证.md) · [Lab 7 寄生提取与后仿真](../Laboratories/学习笔记/07_Lab7_寄生参数提取与后仿真.md)
