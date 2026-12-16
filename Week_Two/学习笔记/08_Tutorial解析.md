# 08 · Tutorial 解析（Logical Effort and CMOS Timing）

来源：[Logical_Effort_and_CMOS_Timing.pdf](../Tutorials/Logical_Effort_and_CMOS_Timing.pdf)，2 页。

[返回目录](README.md)

> **声明**：以下内容为**学习整理的参考解答，非官方答案**。对题干中未给出具体工艺模型或存在多种解释的条件，均已明确列出所作假设。

## 原题截图

### 第 1 页（Part 1 – Part 3）

![Tutorial 第1页：Part 1–Part 3 题目](课件截图/Tutorial_Logical_Effort/page-01.png)

### 第 2 页（Part 4）

![Tutorial 第2页：Part 4 题目](课件截图/Tutorial_Logical_Effort/page-02.png)

---

## Part 1 · 概念简答题（Q1–Q5）

### Q1. 寄生延时（Parasitic Delay）与努力延时（Effort Delay）的区别是什么？各举一例。

**解析**：
- 逻辑门归一化总延时为 $d = f + p = gh + p$（以 $\tau = 3RC$ 为单位）：
  - **寄生延时 $p$**：门在**空载（$C_{\mathrm{out}}=0$）**时的本征延时，由输出节点自身的源/漏扩散电容与内部节点电容决定，**与外部负载大小无关**（且在等比例放大器件宽度时，电阻减半而自电容加倍，故 $p$ 基本不随尺寸缩放改变）。例如：单位反相器驱动零负载时，自身扩散电容 $3C$ 通过电阻 $R$ 放电，产生 $p_{\mathrm{inv}} = 3RC / \tau = 1$。
  - **努力延时 $f = gh$**：用于对外部负载电容 $C_{\mathrm{out}}$ 充放电的延时，**正比于电气努力（扇出）$h = C_{\mathrm{out}}/C_{\mathrm{in}}$ 与逻辑努力 $g$**。例如：一个 2 输入 NAND 门（$g=4/3$）驱动扇出 $h=3$ 的负载时，努力延时 $f = \frac{4}{3}\times 3 = 4\tau$。
- **Ref**：[Lecture Eight，PDF 第 16、22–23 页](../Lecture_Eight.pdf#page=16)；[04 第 3–4 节](04_延时估计与逻辑努力方法.md)。

---

### Q2. CMOS 反相器直流传输曲线（VTC）的开关点（Switching Point）由什么决定？

**解析**：
- 开关点（又称开关阈值 $V_M$，定义为 VTC 上 $V_{\mathrm{out}} = V_{\mathrm{in}}$ 的点）由稳态 KCL 平衡条件 $I_{dsn} = \vert I_{dsp}\vert$ 决定。在长沟道饱和区近似下：
  $$V_M = \frac{V_{tn} + \sqrt{\beta_p/\beta_n}\,(V_{DD} - \vert V_{tp}\vert)}{1 + \sqrt{\beta_p/\beta_n}},\qquad \beta = \mu C_{\mathrm{ox}}\frac{W}{L}.$$
- 因此，开关点主要由以下因素决定：
  1. **$\beta_p/\beta_n$ 比值（即 pMOS 与 nMOS 的宽度比 $W_p/W_n$ 及迁移率比 $\mu_p/\mu_n$）**：增大 $\beta_p/\beta_n$ 使 $V_M$ 右移（升高），减小则左移（降低）；
  2. **阈值电压 $V_{tn}, \vert V_{tp}\vert$ 与电源电压 $V_{DD}$**（以及温度、工艺角等导致 $V_t$、迁移率变化的 PVT 条件）。
- **Ref**：[Lecture Seven，PDF 第 5、15 页](../Lecture_Seven.pdf#page=15)；[03 第 3–4 节](03_CMOS直流传输特性与瞬态响应.md)。

---

### Q3. 为什么传输门（Transmission Gate）优于单独的 nMOS 或 pMOS 传输晶体管？

**解析**：
- **单管传输存在阈值电压损失（退化电平）**：
  - 单独的 nMOS 传输 `0` 很好，但传 `1`（$V_g=V_{DD}$）时，当源极升至 $V_{DD}-V_{tn}$ 时 $V_{gs}=V_{tn}$ 便自行关断，最高只能输出 $V_{DD}-V_{tn}$（“退化的 1”），且接近该电压时电流极小、充电很慢；
  - 单独的 pMOS 传输 `1` 很好，但传 `0`（$V_g=0$）时，最低只能拉到 $\vert V_{tp}\vert$（“退化的 0”）。
  - 退化电平不仅降低后级噪声容限，还会使后级静态门无法完全关断，产生静态漏电。
- **互补传输门**将 nMOS 与 pMOS 并联并加互补栅极控制：低电平由 nMOS 强拉到 $0$，高电平由 pMOS 强拉到 $V_{DD}$，从而实现**全摆幅（rail-to-rail）无损传输**，并在中间电压区间提供更低的等效导通电阻。
- **Ref**：[Lecture Seven，PDF 第 3–4 页](../Lecture_Seven.pdf#page=3)；[03 第 1 节](03_CMOS直流传输特性与瞬态响应.md)。

---

### Q4. 在 SPICE 仿真中，解释 `PULSE` 源与 `PWL`（分段线性）源的区别。

**解析**：
- **`PULSE`（周期脉冲源）**：语法 `PULSE v1 v2 td tr tf pw per`。只需 7 个参数即可生成**规则的周期性矩形/梯形脉冲序列**（指定初始电平 `v1`、脉冲电平 `v2`、初始延时 `td`、上升时间 `tr`、下降时间 `tf`、脉宽 `pw`、周期 `per`），最常用于时钟信号、周期方波激励及连续多周期延时/功耗测量。
- **`PWL`（Piecewise Linear，分段线性源）**：语法 `PWL t1 v1 t2 v2 ...`。按用户给定的一系列 `(时间, 电压)` 坐标点顺序做线性插值，适合构造**非周期的任意形状波形**、单次阶跃/斜坡跳变、多电平测试序列或从实测/外部工具导出的复杂激励波形。
- **Ref**：[Lecture Six，PDF 第 5、7 页](../Lecture_Six.pdf#page=7)；[02 第 1 节](02_SPICE电路仿真与逻辑努力标定.md)。

---

### Q5. 为什么 FO4 反相器常被用作延时表征的标准参考？

**解析**：
1. **代表真实芯片的典型负载环境**：在大多数实际 CMOS 数字逻辑路径中，典型逻辑门驱动约 4 倍自身输入电容的负载（每级努力 $\hat{f}\approx 4$ 恰好对应最优级数准则），既不像无负载（FO0）那样受输入耦合过冲主导、脱离实际，也不像过重负载那样边沿失真。
2. **几乎与工艺节点无关的归一化尺度**：用工艺的 FO4 延时（$d_{\mathrm{FO4}} = 5\tau = 15RC$，如 $0.6\ \mu\text{m}$ 约 $300\text{ ps}$、$65\text{ nm}$ 约 $15\text{ ps}$）来衡量电路延时（如“某加法器延时为 12 FO4”），可以剥离具体工艺代差，直接比较不同架构或微结构的相对速度；同时由于反相器结构简单、易搭建 5 级测试台（X1–X5），测量结果受温度/电压按比例缩放时也具有很好的稳定参考性。
- **Ref**：[Lecture Six，PDF 第 15–18 页](../Lecture_Six.pdf#page=15)；[Lecture Eight，PDF 第 28、42 页](../Lecture_Eight.pdf#page=28)；[02 第 3 节](02_SPICE电路仿真与逻辑努力标定.md)。

---

## Part 2 · 直流特性与逻辑努力计算（Q6–Q7）

### Q6. 画出 CMOS 反相器的典型 DC 传输曲线（VTC），标注 nMOS 与 pMOS 的全部工作区，并解释 $V_{\mathrm{out}}$ 如何随 $V_{\mathrm{in}}$ 变化。

**解析**：

```text
Vout
VDD |-----\ (A)
    |      \  (B)
    |       | (C: 陡降, VM 附近)
    |        \ (D)
  0 |_________\_____\____ Vin
    0  Vtn  VM  VDD-|Vtp| VDD
```

从 $V_{\mathrm{in}} = 0$ 扫描到 $V_{\mathrm{in}} = V_{DD}$ 时，稳态输出 $V_{\mathrm{out}}$ 由 KCL（$I_{dsn} = \vert I_{dsp}\vert$）决定，依次经历五个区域（对应 [Lecture Seven 第 13–14 页](../Lecture_Seven.pdf#page=14)）：

| 区域 | $V_{\mathrm{in}}$ 范围 | nMOS 工作区 | pMOS 工作区 | $V_{\mathrm{out}}$ 随 $V_{\mathrm{in}}$ 的变化 |
|---|---|---|---|---|
| **A** | $0 \le V_{\mathrm{in}} < V_{tn}$ | 截止（Cutoff） | 线性（Linear） | nMOS 关断，pMOS 将输出拉至 $V_{DD}$，$V_{\mathrm{out}} = V_{DD}$ |
| **B** | $V_{tn} \le V_{\mathrm{in}} < V_M$ | 饱和（Saturation） | 线性（Linear） | nMOS 开始导通并进入饱和，分流使 $V_{\mathrm{out}}$ 从 $V_{DD}$ 缓慢下降 |
| **C** | $V_{\mathrm{in}} \approx V_M$ | 饱和（Saturation） | 饱和（Saturation） | 两管同时处于饱和区，小信号输出电阻极大、增益最高，$V_{\mathrm{out}}$ **急剧陡降** |
| **D** | $V_M < V_{\mathrm{in}} \le V_{DD}-\vert V_{tp}\vert$ | 线性（Linear） | 饱和（Saturation） | $V_{\mathrm{out}} < V_{\mathrm{in}}-V_{tn}$，nMOS 进入线性区，pMOS 饱和，$V_{\mathrm{out}}$ 缓慢趋近于 $0$ |
| **E** | $V_{DD}-\vert V_{tp}\vert < V_{\mathrm{in}} \le V_{DD}$ | 线性（Linear） | 截止（Cutoff） | pMOS 关断，nMOS 将输出拉至地，$V_{\mathrm{out}} = 0$ |

- **Ref**：[Lecture Seven，PDF 第 7–14 页](../Lecture_Seven.pdf#page=14)；[03 第 2–3 节](03_CMOS直流传输特性与瞬态响应.md)。

---

### Q7. 已知 3 输入 NAND 门驱动 $36\text{ fF}$ 负载，假设 $g=1.5,\ p=3,\ C_{\mathrm{in}}=4\text{ fF},\ B=1$。计算 $H, F, \hat{f}$、最佳级数 $N \approx \log_4 F$ 以及总路径延时 $D = N\hat{f} + \sum p$。

**假设说明**：
1. 题干给定 $g=1.5$（注意 Lecture Eight 目录表手算值为 $5/3\approx 1.67$，而 IBM 65 nm 实测 NAND3 平均约为 $1.48\text{–}1.52$），本题严格按题干所给 $g=1.5,\ p=3$ 计算。
2. 当把“1 级 NAND3”扩展为 $N$ 级路径（在后方串联 $N-1$ 个反相器缓冲，每个反相器 $g_{\mathrm{inv}}=1,\ p_{\mathrm{inv}}=1$）时，总逻辑努力保持 $G = 1.5\times 1^{N-1} = 1.5$，总寄生延时为 $\sum p = 3 + (N-1)\times 1$。

**计算步骤（已用 Python 复算核验）**：

1. **电气努力 $H$、总路径努力 $F$**：
   $$H = \frac{C_{\mathrm{out}}}{C_{\mathrm{in}}} = \frac{36\text{ fF}}{4\text{ fF}} = 9,$$
   $$F = G B H = 1.5 \times 1 \times 9 = 13.5.$$

2. **最佳级数 $N$**：
   $$N \approx \log_4 F = \frac{\ln 13.5}{\ln 4} \approx 1.877 \;\longrightarrow\; \text{取整数 } N = 2\text{ 级}（\text{NAND3 + 反相器}）.$$

3. **最佳每级努力 $\hat{f}$ 与总路径延时 $D$（$N=2$ 方案）**：
   $$\hat{f} = F^{1/N} = 13.5^{1/2} \approx 3.674,$$
   $$\sum p = p_{\mathrm{nand3}} + p_{\mathrm{inv}} = 3 + 1 = 4,$$
   $$D = N\hat{f} + \sum p = 2 \times 3.674 + 4 \approx 11.35\,\tau \quad(\approx 2.27\text{ FO4}).$$

4. **对比（供核对）**：
   - 若不加缓冲直接用 1 级驱动（$N=1$）：$\hat{f} = 13.5,\ D = 13.5 + 3 = 16.50\,\tau$（比 2 级慢 $5.15\,\tau$）；
   - 若用 3 级（$N=3$，加 2 个反相器）：$\hat{f} = 13.5^{1/3} \approx 2.381,\ \sum p = 3+2=5,\ D = 3\times 2.381 + 5 \approx 12.14\,\tau$（比 2 级略慢）。
   因此 **$N=2$ 确实是最优选择**。反推第二级反相器输入电容：$C_{\mathrm{in,inv}} = \frac{g_{\mathrm{inv}}C_L}{\hat{f}} = \frac{1\times 36}{3.674} \approx 9.80\text{ fF}$。

- **Ref**：[Lecture Eight，PDF 第 34–42 页](../Lecture_Eight.pdf#page=40)；[04 第 5–6 节](04_延时估计与逻辑努力方法.md)。

---

## Part 3 · SPICE 瞬态仿真设计（Q8）

### Q8. 设计 CMOS 反相器并用 SPICE 仿真瞬态响应：$V_{DD}=1.0\text{ V},\ W_n=1\ \mu\text{m},\ W_p=2\ \mu\text{m},\ L=100\text{ nm}$。输入为 $0\to 1\text{ V}$、上升/下降时间 $20\text{ ps}$ 的 `PULSE` 源，负载电容 $20\text{ fF}$，仿真 $0\text{–}200\text{ ps}$。

**假设说明**：题目未指定具体 PDK 模型文件路径，下面按课程讲义（Lecture Six）使用的 HSPICE 语法给出完整可修改网表（`.include` 行需替换为本地实际工艺模型文件，如 `models.sp`；`PULSE` 源设定初始延时 `td=20ps`、脉宽 `pw=80ps`、周期 `per=200ps`，以便在 `0–200 ps` 内完整观察到输出的下降沿与上升沿）。

#### 1. SPICE 网表（`inv_tut.sp`）

```spice
* Tutorial Q8: CMOS Inverter Transient Simulation
.param SUPPLY=1.0
.include '../models/models.sp'   $ 替换为课程提供的实际工艺模型库路径
.temp 70
.option post

* 电源与激励源
Vdd vdd gnd 'SUPPLY'
Vin in  gnd PULSE 0 'SUPPLY' 20ps 20ps 20ps 80ps 200ps

* CMOS 反相器: Wn=1u, Wp=2u, L=100n
* 引脚顺序: D G S B
Mn out in gnd gnd NMOS W=1u L=100n AS=0.25p AD=0.25p PS=2.5u PD=2.5u
Mp out in vdd vdd PMOS W=2u L=100n AS=0.50p AD=0.50p PS=4.5u PD=4.5u

* 负载电容 (第一组 20fF; FO4 对比时改为 80fF)
Cload out gnd 20f

* 瞬态分析与自动测量
.tran 0.5ps 200ps
.plot tran v(in) v(out)

.measure tpdf TRIG v(in)  VAL='SUPPLY/2' RISE=1 TARG v(out) VAL='SUPPLY/2' FALL=1
.measure tpdr TRIG v(in)  VAL='SUPPLY/2' FALL=1 TARG v(out) VAL='SUPPLY/2' RISE=1
.measure tpd  param='(tpdf+tpdr)/2'
.measure tfall TRIG v(out) VAL='0.8*SUPPLY' FALL=1 TARG v(out) VAL='0.2*SUPPLY' FALL=1
.measure trise TRIG v(out) VAL='0.2*SUPPLY' RISE=1 TARG v(out) VAL='0.8*SUPPLY' RISE=1
.end
```

#### 2. 预期波形与指标测量方法

- **波形特征**：`t = 20–40 ps` 期间 `v(in)` 从 $0$ 线性升至 $1.0\text{ V}$，`v(out)` 随之从 $1.0\text{ V}$ 经由小幅栅漏耦合过冲后按近似指数规律降至 $0\text{ V}$；`t = 120–140 ps` 期间 `v(in)` 从 $1.0\text{ V}$ 降至 $0\text{ V}$，`v(out)` 随之上升恢复至 $1.0\text{ V}$。
- **测量定义**（对应网表 `.measure`）：
  - $t_{pdf}$ / $t_{pdr}$：输入与输出均取 $0.5\,V_{DD}=0.5\text{ V}$ 交点之差，平均传播延时 $t_{pd}=(t_{pdf}+t_{pdr})/2$；
  - $t_r$ / $t_f$：输出 $0.2\text{ V} \leftrightarrow 0.8\text{ V}$ 之间的跃迁时间。
  - *(注：因未运行专有商业 PDK 模型，此处不编造具体皮秒仿真读数；若在课程实验室运行上述 `.measure` 语句，HSPICE 会在 `.mt0` 文件中直接输出精确数值。)*

#### 3. 负载从 $20\text{ fF}$ 增大到 $80\text{ fF}$（FO4 情形）时的变化

由一阶 RC 延时模型 $t_{pd} \propto R_{\mathrm{eff}}(C_{\mathrm{self}} + C_L)$ 及充电时间常数：
1. **传播延时 $t_{pdr}, t_{pdf}, t_{pd}$ 显著增大**：外部负载翻了 4 倍（$20\text{ fF} \to 80\text{ fF}$），若忽略较小自寄生电容，努力延时项将接近增大为原来的 **4 倍**（总延时约增至 3–4 倍）。
2. **上升时间 $t_r$ 与下降时间 $t_f$ 明显变长（边沿变缓）**：输出电压摆率 $\vert dV_{\mathrm{out}}/dt\vert = \vert I_{ds}\vert / C_{\mathrm{total}}$ 随总电容增大而减小，波形更平缓。
3. **输入耦合过冲减小**：通过 $C_{gd}$ 耦合的尖峰幅度正比于 $C_{gd}/(C_{gd}+C_L)$，负载电容增大 4 倍后，过冲/下冲几乎消失。

- **Ref**：[Lecture Six，PDF 第 13–18 页](../Lecture_Six.pdf#page=17)；[02 第 2–3 节](02_SPICE电路仿真与逻辑努力标定.md)。

---

## Part 4 · 多级路径优化分析（Q9）

### Q9. 某 4 级逻辑路径各级努力分别为 $f_1=2,\ f_2=5,\ f_3=9,\ f_4=1$。是否能获得最优性能？违背了逻辑努力的哪条原则？提出更好的尺寸调整策略。

**解析（已用 Python 复算核验）**：

1. **不能获得最优性能**。
   路径总努力为
   $$F = \prod_{i=1}^4 f_i = 2 \times 5 \times 9 \times 1 = 90.$$
   原设计的路径努力延时为
   $$D_{F,\mathrm{orig}} = f_1 + f_2 + f_3 + f_4 = 2 + 5 + 9 + 1 = 17\,\tau.$$
   若按最优均摊努力 $\hat{f} = F^{1/4} = 90^{1/4} \approx 3.080$ 重新分配尺寸，则努力延时可降至
   $$D_{F,\mathrm{opt}} = 4 \times 3.080 \approx 12.32\,\tau,$$
   直接节省了 $17 - 12.32 = 4.68\,\tau$ 的延时（在寄生延时不变的前提下，努力延时降低约 **$27.5\%$**）。此外第 3 级 $f_3=9$ 承担了过大负载，会产生严重的慢边沿并拖累第 4 级输入斜率；第 4 级 $f_4=1$ 则尺寸过大，白白浪费面积与功耗。

2. **违背的原则**：违背了**等努力原则（Equal Stage Effort Principle）**——对于级数 $N$ 和总路径努力 $F$ 固定的路径，只有当每一级承担相同的努力（$f_1 = f_2 = \cdots = f_N = F^{1/N}$）时，总努力延时 $\sum f_i$ 才达到最小值（由算术-几何均值不等式保证）。

3. **更好的尺寸调整策略**：
   - 计算最优每级努力 $\hat{f} = F^{1/4} = 90^{1/4} \approx 3.080$（处于最优区间 $2.4\text{–}6$ 内，因此 4 级本身是合理的，也可以对比 $N=\log_4(90)\approx 3.25$ 即 3 级或 4 级）；
   - 从输出负载 $C_{\mathrm{out}}$ 开始，**反向**应用电容变换公式逐级重新确定各级输入电容：
     $$C_{\mathrm{in},i} = \frac{g_i C_{\mathrm{out},i}}{\hat{f}}\quad (i = 4, 3, 2, 1),$$
     即减小第 4 级的尺寸（把 $f_4$ 从 $1$ 提高到 $3.08$），同时适当增大第 3 级的尺寸（把 $f_3$ 从 $9$ 降到 $3.08$），使四级负载分配均衡。

- **Ref**：[Lecture Eight，PDF 第 34–35、42 页](../Lecture_Eight.pdf#page=34)；[04 第 5 节](04_延时估计与逻辑努力方法.md)。
