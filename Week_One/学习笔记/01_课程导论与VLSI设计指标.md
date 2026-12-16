# 01 · 课程导论与 VLSI 设计指标

来源：[Lecture_One.pdf](../Lecture_One.pdf)，52 页（含隐藏页 16–18、21）。

[返回目录](README.md)

## 1. 课程定位、教材与考核方式是什么？〔pp. 2–8〕

### 课件截图

![Lecture One 第3页：课程教学大纲](课件截图/Lecture_One/page-03.png)

### 中文解释

本课程旨在建立硅基微电子与 CMOS 集成电路设计的基础，内容涵盖：CMOS 器件物理与制造、静态/动态 CMOS 门电路、组合与时序逻辑、版图设计、半导体存储器、互连寄生效应、深亚微米缩比（scaling）与低功耗设计，以及仿真验证。考核全部为平时作业/项目（Coursework，CW）：Assignment 1 占 30%，Individual Industry Design Project 占 70%，无期末笔试。

### 原理深入

- **教材分工**：主教材为 Weste & Harris《CMOS VLSI Design》与 May & Sze《Fundamentals of Semiconductor Fabrication》；参考书为 Rabaey《Digital Integrated Circuits》与 Kang & Leblebici。
- **VLSI 在 SoC 流程中的位置**：第 7–8 页指出，物理设计与 VLSI 处于系统级芯片（SoC）设计流的中后端，依赖专业 EDA 工具（如 Cadence、Synopsys、Magic、LTspice 等，见第 52 页）完成电路仿真、版图绘制与验证。

### Ref

- **原课件**：[Lecture One，PDF 第 2–8 页](../Lecture_One.pdf#page=2)、[第 52 页](../Lecture_One.pdf#page=52)。
- **延伸**：[WH](README.md#ref-wh)；[Rabaey](README.md#ref-rabaey)。

## 2. 从 ENIAC 到摩尔定律：集成电路面临什么瓶颈？〔pp. 10–23〕

### 课件截图

![Lecture One 第14页：摩尔定律](课件截图/Lecture_One/page-14.png)

![Lecture One 第18页：功率密度趋势（原幻灯片隐藏页）](课件截图/Lecture_One/page-18.png)

*注：第 10 页将 ENIAC 研发单位误写为 Penn State Univ（应为宾夕法尼亚大学 University of Pennsylvania）；第 16–18、21 页在原 PPT 中为隐藏页，PDF 中保留，详见 [07 勘误](07_讲义勘误与易错点.md)。*

### 中文解释

从 1946 年使用 17,468 支真空管、功耗 150 kW 的 ENIAC，到 1948 年贝尔实验室发明晶体管，再到 1971 年约千管级微处理器，集成度按**摩尔定律（Moore's Law）**每 18–24 个月翻倍。但第 16–18 页（隐藏页）与第 20–21 页揭示了缩比背后的三大危机：

1. **功耗与功率密度危机**：若按早期趋势外推，处理器功率密度会逼近核反应堆甚至火箭喷嘴量级，散热成为硬约束。
2. **深亚微米微观效应**：互连延时、串扰（crosstalk）、电源地噪声、工艺可制造性问题凸显。
3. **设计生产力鸿沟（第 21 页）**：芯片晶体管复杂度年复合增长约 58%，而工程师设计效率仅年增约 21%，必须依靠**抽象层次（Abstraction Levels）**与 IP 复用（第 22–23 页）来弥合差距。

### 原理深入

- **工艺缩比规律（第 22 页）**：每代工艺特征尺寸按 $0.7\times$ 缩小（$0.7^2 \approx 0.49$），单位面积内可集成的晶体管数量约翻倍（$2\times$），在芯片总面积与晶圆成本大致不变的前提下，单个逻辑功能的成本下降约一半。
- **抽象层次（第 23 页）**：从底层到顶层依次为器件（Device）→ 电路/物理版图（Circuit / Physical Design）→ 门级（Gate）→ 模块（Module，如 Verilog 描述的加法器）→ SoC 芯片与 PCB 系统。

### Ref

- **原课件**：[Lecture One，PDF 第 10–23 页](../Lecture_One.pdf#page=10)。
- **勘误**：[07 第 1 节：ENIAC 单位与隐藏页](07_讲义勘误与易错点.md)。
- **延伸**：[Rabaey：VLSI 历史与设计抽象](README.md#ref-rabaey)。

## 3. 集成电路的成本、成品率与缺陷模型如何计算？〔pp. 24–31〕

### 课件截图

![Lecture One 第29页：晶圆管芯数与成品率公式](课件截图/Lecture_One/page-29.png)

![Lecture One 第30页：缺陷密度与成品率模型](课件截图/Lecture_One/page-30.png)

### 中文解释

评价数字电路有六大指标（第 24 页）：成本（Cost）、可靠性（Reliability）、可扩展性（Scalability）、速度（Speed）、功耗（Power）与能耗（Energy）。芯片成本分为一次性工程费用（**NRE**, Non-Recurrent Engineering，如设计与光刻掩膜）和随产量与面积增长的**经常性成本**（硅片加工、封装、测试）。大批量生产时，单颗芯片的制造成本由**单晶圆可切割管芯数（Dies per wafer）**和**成品率（Die yield）**共同决定。

### 原理深入

1. **单晶圆管芯数（第 29 页）**：设晶圆直径为 $d$，单个管芯面积为 $A_{\mathrm{die}}$，扣除边缘不完整管芯的经验近似为：

$$
\mathrm{Dies\ per\ wafer} = \frac{\pi \cdot (d/2)^2}{A_{\mathrm{die}}} - \frac{\pi \cdot d}{\sqrt{2\,A_{\mathrm{die}}}}.
$$

2. **成品率与管芯成本（第 29–30 页）**：

$$
\mathrm{Die\ cost} = \frac{\mathrm{Wafer\ cost}}{\mathrm{Dies\ per\ wafer} \times \mathrm{Die\ yield}}, \qquad
\mathrm{Die\ yield} = \left(1 + \frac{D_0 \cdot A_{\mathrm{die}}}{\alpha}\right)^{-\alpha}.
$$

其中 $D_0$ 为单位面积缺陷数（defects per unit area），$\alpha \approx 3$ 为制造工艺复杂度因子。由于面积越大，单晶圆能切的管芯越少（$\propto A^{-1}$），同时落入缺陷的概率急剧增大，成品率暴跌，因此讲义总结出经验规律：**管芯成本大致随面积的四次方增长**（$\mathrm{die\ cost} = f(\mathrm{die\ area})^4$）。

**数值复算〔补充〕**：以第 31 页 1994 年 386DX 为例（面积 $A = 43\ \mathrm{mm}^2 = 0.43\ \mathrm{cm}^2$，缺陷密度 $D_0 = 1.0\ \mathrm{cm}^{-2}$，取 6 英寸晶圆 $d = 150\ \mathrm{mm}$）：
- $\mathrm{Dies\ per\ wafer} = \frac{\pi \times 75^2}{43} - \frac{\pi \times 150}{\sqrt{86}} \approx 411.0 - 50.8 = 360.1$，与表中 `360` 完全吻合。
- 按 $\alpha = 3$ 计算成品率：$(1 + 1.0 \times 0.43 / 3)^{-3} \approx 66.9\%$（表中给出 71%，可能源于当年测试数据或不同的 $\alpha$/边缘修正）。

### Ref

- **原课件**：[Lecture One，PDF 第 24–31 页](../Lecture_One.pdf#page=24)。
- **延伸**：[Rabaey：IC 成本与成品率模型](README.md#ref-rabaey)。

## 4. 什么是电压传输特性（VTC）与噪声容限？〔pp. 32–40〕

### 课件截图

![Lecture One 第34页：VTC 曲线与逻辑电平边界](课件截图/Lecture_One/page-34.png)

![Lecture One 第35页：高/低电平噪声容限定义](课件截图/Lecture_One/page-35.png)

### 中文解释

数字电路内部其实传输的是连续模拟电压，靠门电路的**电压传输特性（VTC）**把连续电压映射到离散的逻辑“0”和“1”。为了容忍串扰、电源压降和感性耦合等噪声（第 32 页），定义输入/输出电平边界：在 VTC 曲线上斜率为 $-1$ 的两点分别对应输入低电平上限 $V_{IL}$ 和输入高电平下限 $V_{IH}$；驱动门保证输出的低电平上限为 $V_{OL}$、高电平下限为 $V_{OH}$。驱动端与接收端之间的安全缓冲带就是**噪声容限（Noise Margin）**。

### 原理深入

- **噪声容限公式**：

$$
NM_H = V_{OH} - V_{IH}, \qquad NM_L = V_{IL} - V_{OL}.
$$

只有当 $V_{OL} < V_{IL}$ 且 $V_{OH} > V_{IH}$ 时，级联门才能正确再生逻辑电平；处于 $[V_{IL}, V_{IH}]$ 之间的输入属于**未定义区（Undefined Region）**。
- **开关阈值 $V_M$（第 33 页）**：满足 $V_{\mathrm{out}} = V_{\mathrm{in}}$ 的工作点，即 $V_M = f(V_M)$。
- **理想门（第 39 页）**：输入电阻 $R_i = \infty$、输出电阻 $R_o = 0$、扇出 $\mathrm{Fanout} = \infty$、转折区增益 $g = \infty$，此时 $NM_H = NM_L = V_{DD}/2$。第 37 页同时提醒：**绝对噪声容限值可能具有欺骗性**，低阻抗驱动的节点比高阻浮空节点抗干扰能力（noise immunity）更强。

### Ref

- **原课件**：[Lecture One，PDF 第 32–40 页](../Lecture_One.pdf#page=32)。
- **延伸**：[Rabaey：静态特性与噪声容限](README.md#ref-rabaey)。

## 5. 门延时、一阶 RC 模型与开关能耗怎么算？〔pp. 41–46〕

### 课件截图

![Lecture One 第41页：传播延时与上升/下降时间定义](课件截图/Lecture_One/page-41.png)

![Lecture One 第46页：一阶 RC 网络充放电能量分析](课件截图/Lecture_One/page-46.png)

### 中文解释

1. **延时定义（第 41 页）**：传播延时 $t_{pHL}$（输出从高到低）与 $t_{pLH}$（输出从低到高）均以输入和输出波形的 **50% 幅度点** 之间的时间差衡量；上升时间 $t_r$ 与下降时间 $t_f$ 则按 **10% 到 90%**（或 90% 到 10%）衡量。$N$ 级反相器首尾相连构成环形振荡器（第 42 页），其振荡周期为 $T = 2 \times t_p \times N$。
2. **一阶 RC 延时（第 43 页）**：用电阻 $R$ 与负载电容 $C$ 近似反相器充放电路径，输出达到 $50\%\,V_{DD}$ 的时间为 $t_p = \ln(2)RC \approx 0.69RC$。
3. **功耗与能耗（第 44–46 页）**：电源在 $0\to 1$ 跳变中总共提供能量 $C_L V_{DD}^2$，但电容仅储存 $\frac{1}{2}C_L V_{DD}^2$，另一半消耗在电阻（即导通的 PMOS 沟道电阻）发热中。

### 原理深入

1. **一阶 RC 延时推导〔补充〕**：阶跃充电时 $v_{\mathrm{out}}(t) = V_{DD}(1 - e^{-t/RC})$。令 $v_{\mathrm{out}}(t_p) = 0.5\,V_{DD}$，得 $e^{-t_p/RC} = 0.5$，两边取自然对数即得：

$$
t_p = RC\ln 2 \approx 0.693\,RC.
$$

2. **能耗推导（第 46 页）**：

$$
E_{0\to 1} = \int_0^T V_{DD}\,i_{\mathrm{supply}}(t)\,dt = V_{DD}\int_0^{V_{DD}} C_L\,dV_{\mathrm{out}} = C_L V_{DD}^2,
$$

$$
E_{\mathrm{cap}} = \int_0^T V_{\mathrm{out}}\,i_{\mathrm{cap}}(t)\,dt = \int_0^{V_{DD}} C_L V_{\mathrm{out}}\,dV_{\mathrm{out}} = \frac{1}{2}C_L V_{DD}^2.
$$

电源提供的能量恰好与电阻 $R$ 无关（只要 $R>0$）；另一半 $\frac{1}{2}C_L V_{DD}^2$ 在充电过程中以焦耳热形式耗散在 $R$ 上。而在随后的 $1\to 0$ 放电过程中，电容储存的 $\frac{1}{2}C_L V_{DD}^2$ 同样通过下拉电阻（NMOS）耗散为热。
3. **综合质量指标（第 45 页）**：功耗延时积 $\mathrm{PDP} = P_{\mathrm{av}}\cdot t_p$（即单次操作能耗 $E$）；能量延时积 $\mathrm{EDP} = E \cdot t_p$，用于权衡速度与能耗。

### Ref

- **原课件**：[Lecture One，PDF 第 41–51 页](../Lecture_One.pdf#page=41)。
- **延伸**：[Rabaey：延时与动态功耗](README.md#ref-rabaey)。
