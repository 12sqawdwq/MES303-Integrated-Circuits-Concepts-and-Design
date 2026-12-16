# 04 · CMOS 晶体管 I-V 理论与电容模型

来源：[Lecture_Four.pdf](../Lecture_Four.pdf)，21 页（原首页标题写作 `Lecture 3: CMOS Transistor Theory Ch2`，页脚为 `3: CMOS Transistor Theory`）。

[返回目录](README.md)

## 1. MOS 电容的三个工作区与端电压约定是什么？〔pp. 4–9〕

### 课件截图

![Lecture Four 第5页：MOS 电容的积累、耗尽与反型三区](课件截图/Lecture_Four/page-05.png)

![Lecture Four 第9页：nMOS 饱和区夹断示意图](课件截图/Lecture_Four/page-09.png)

### 中文解释

前面把晶体管看作理想开关，但实际导通器件只能提供有限电流 $I_{ds}$，与门电路负载电容 $C$ 共同决定开关速度：$\Delta t = (C/I)\Delta V$（第 4 页）。

以 p 型衬底 nMOS 为例，栅极-氧化层-衬底构成一个 **MOS 电容**，随栅压 $V_g$ 升高依次进入三个工作区（第 5 页）：
1. **积累区（Accumulation，$V_g < 0$）**：栅极负电荷吸引衬底中的空穴（多数载流子）聚集在氧化层下方。
2. **耗尽区（Depletion，$0 < V_g < V_t$）**：栅极正电荷排斥表面空穴，留下带负电的受主离子耗尽层，但尚不足以吸引足够电子。
3. **反型区（Inversion，$V_g > V_t$）**：栅压超过阈值电压 $V_t$，大量电子聚集在表面形成 n 型导电反型沟道。

由于源极和漏极在物理结构上完全对称，按约定将**电位较低的一端定义为源极（Source）**，因此 $V_{ds} \ge 0$（第 6 页）。结合 $V_{gs}$ 与 $V_{gd} = V_{gs} - V_{ds}$，nMOS 分为三个工作区（第 7–9 页）：
- **截止区（Cutoff）**：$V_{gs} < V_t$，无反型沟道，$I_{ds} \approx 0$。
- **线性区（Linear）**：$V_{gs} > V_t$ 且 $0 < V_{ds} < V_{gs} - V_t$（即两端均处于反型），电流随 $V_{ds}$ 近似线性增大，类似压控电阻。
- **饱和区（Saturation）**：$V_{gs} > V_t$ 且 $V_{ds} > V_{gs} - V_t$（即 $V_{gd} < V_t$），靠近漏端沟道**夹断（pinch-off）**，$I_{ds}$ 基本不再随 $V_{ds}$ 增大，类似恒流源。

### 原理深入

- **为什么夹断后电流不为零？〔补充〕**：夹断只是漏端附近的反型电子面密度降为零，从源端注入并漂移到夹断点的电子，会被夹断区到漏极之间的强横向电场迅速扫入漏极。在一阶模型中，沟道压降被钳位在 $V_{dsat} = V_{gs} - V_t$，因此电流维持在饱和值。

### Ref

- **原课件**：[Lecture Four，PDF 第 4–9 页](../Lecture_Four.pdf#page=4)。
- **延伸**：[WH：MOS 电容与三区工作机理](README.md#ref-wh)。

## 2. 如何推导 Shockley 一阶 nMOS 线性区与饱和区 I-V 方程？〔pp. 10–15〕

### 课件截图

![Lecture Four 第13页：nMOS 线性区推导（原 PPT 动画致截图公式空白）](课件截图/Lecture_Four/page-13.png)

![Lecture Four 第15页：Shockley 一阶 nMOS I-V 模型汇总](课件截图/Lecture_Four/page-15.png)

*注：第 11、13、14 页因原 PPT 分步动画，渲染出的 PNG 与 PDF 画面中公式部分为空白，但第 15 页汇总完整给出了最终方程；第 11 页图注 `ε_ox = 3.9` 漏写了 `ε_0`，详见 [07 勘误](07_讲义勘误与易错点.md)。*

### 中文解释

线性区电流由两个物理量决定（第 10 页）：**沟道中有多少电荷 $Q_{\mathrm{channel}}$**，以及**载流子渡越沟道需要多少时间 $t$**。电流即 $I_{ds} = Q_{\mathrm{channel}} / t$。

### 原理深入

根据第 11–14 页的推导脉络，完整补全如下：

1. **沟道电荷（第 11 页）**：将栅-氧-沟道视为平行板电容，总栅电容 $C_g = C_{\mathrm{ox}} W L = \frac{\varepsilon_{\mathrm{ox}}}{t_{\mathrm{ox}}} W L$，其中 $\varepsilon_{\mathrm{ox}} = 3.9\varepsilon_0$。沟道平均电势为 $V_s + V_{ds}/2$，故栅-沟道平均有效过驱动电压为 $V = V_{gc} - V_t = V_{gs} - V_t - \frac{V_{ds}}{2}$，于是：

$$
Q_{\mathrm{channel}} = C_{\mathrm{ox}} W L \left(V_{gs} - V_t - \frac{V_{ds}}{2}\right).
$$

2. **渡越时间（第 12 页）**：横向电场 $E = V_{ds}/L$，电子漂移速度 $v = \mu_n E = \mu_n V_{ds}/L$，因此渡越时间为：

$$
t = \frac{L}{v} = \frac{L^2}{\mu_n V_{ds}}.
$$

3. **线性区电流（第 13 页）**：令器件跨导参数 $\beta = \mu_n C_{\mathrm{ox}} \frac{W}{L} = k'_n \frac{W}{L}$，则：

$$
I_{ds} = \frac{Q_{\mathrm{channel}}}{t} = \mu_n C_{\mathrm{ox}} \frac{W}{L} \left(V_{gs} - V_t - \frac{V_{ds}}{2}\right) V_{ds} = \beta \left(V_{gs} - V_t - \frac{V_{ds}}{2}\right) V_{ds}.
$$

4. **饱和区电流（第 14 页）**：当 $V_{ds} > V_{dsat} = V_{gs} - V_t$ 时，将线性区公式中的 $V_{ds}$ 替换为 $V_{dsat} = V_{gs} - V_t$：

$$
I_{ds} = \beta \left(V_{gs} - V_t - \frac{V_{gs} - V_t}{2}\right)(V_{gs} - V_t) = \frac{\beta}{2}(V_{gs} - V_t)^2.
$$

5. **Shockley 一阶模型汇总（第 15 页）**：

$$
I_{ds} = \begin{cases}
0, & V_{gs} < V_t \quad (\text{cutoff}) \\
\beta\left(V_{gs} - V_t - \dfrac{V_{ds}}{2}\right)V_{ds}, & V_{ds} < V_{dsat} \quad (\text{linear}) \\
\dfrac{\beta}{2}(V_{gs} - V_t)^2, & V_{ds} > V_{dsat} \quad (\text{saturation})
\end{cases}
$$

### Ref

- **原课件**：[Lecture Four，PDF 第 10–15 页](../Lecture_Four.pdf#page=10)。
- **勘误**：[07 第 4 节：PPT 动画空白与 ε_ox 漏写 ε_0](07_讲义勘误与易错点.md)。
- **延伸**：[WH：Shockley 一阶晶体管模型](README.md#ref-wh)。

## 3. 如何用 0.6 μm 工艺参数计算 $\beta$ 与 I-V 曲线？pMOS 有何不同？〔pp. 16–18〕

### 课件截图

![Lecture Four 第17页：0.6 μm 工艺 nMOS 算例与 I-V 曲线](课件截图/Lecture_Four/page-17.png)

![Lecture Four 第18页：pMOS I-V 特性与空穴/电子迁移率比](课件截图/Lecture_Four/page-18.png)

### 中文解释

第 16–17 页给出 AMI $0.6\ \mu\mathrm{m}$ 工艺的典型参数：$t_{\mathrm{ox}} = 100\ \text{\AA}$、$\mu_n = 350\ \mathrm{cm^2/(V\cdot s)}$、$V_t = 0.7\ \mathrm{V}$、$W/L = 4/2$。代入 $\varepsilon_{\mathrm{ox}} = 3.9 \times 8.85\times 10^{-14}\ \mathrm{F/cm}$ 与 $t_{\mathrm{ox}} = 100\times 10^{-8}\ \mathrm{cm}$，算出工艺跨导参数 $k'_n = \mu_n C_{\mathrm{ox}} \approx 120\ \mu\mathrm{A/V^2}$，故 $\beta = 120 \cdot (W/L)\ \mu\mathrm{A/V^2}$。

对于 **pMOS（第 18 页）**：所有掺杂与电压极性反转（源极为高电位端，$V_{gs}, V_{ds}, V_t$ 均为负值）。由于空穴迁移率 $\mu_p$ 通常比电子迁移率 $\mu_n$ 低 2–3 倍（在该 $0.6\ \mu\mathrm{m}$ 工艺中 $\mu_p = 120\ \mathrm{cm^2/(V\cdot s)}$），为使 pMOS 与 nMOS 提供相同的驱动电流，pMOS 必须做得更宽。本课程约定按 $\mu_n / \mu_p = 2$ 进行估算（即同沟道长度下 pMOS 宽长比取 nMOS 的 2 倍）。

### 原理深入

**算例数值核验〔补充〕**：
- $C_{\mathrm{ox}} = \dfrac{3.9 \times 8.85\times 10^{-14}\ \mathrm{F/cm}}{100\times 10^{-8}\ \mathrm{cm}} = 3.4515\times 10^{-7}\ \mathrm{F/cm^2} \approx 0.345\ \mu\mathrm{F/cm^2}$。
- $k'_n = \mu_n C_{\mathrm{ox}} = 350 \times 3.4515\times 10^{-7} = 1.208\times 10^{-4}\ \mathrm{A/V^2} = 120.8\ \mu\mathrm{A/V^2}$（讲义约整为 $120\ \mu\mathrm{A/V^2}$）。
- 取 $W/L = 4/2 = 2$，则 $\beta = 240\ \mu\mathrm{A/V^2}$。当 $V_{gs} = 5\ \mathrm{V}$ 时，$V_{dsat} = 5 - 0.7 = 4.3\ \mathrm{V}$，饱和电流 $I_{ds,\mathrm{sat}} = \frac{1}{2}(240\ \mu)(4.3)^2 \approx 2.22\ \mathrm{mA}$，与第 17 页曲线顶端数值完全一致。

### Ref

- **原课件**：[Lecture Four，PDF 第 16–18 页](../Lecture_Four.pdf#page=16)。
- **配套**：[Tutorial 第 3 题与第 6 题](08_Tutorial解析.md)。

## 4. 栅电容与扩散寄生电容如何估算？〔pp. 19–21〕

### 课件截图

![Lecture Four 第20页：栅电容与单位微米电容近似](课件截图/Lecture_Four/page-20.png)

![Lecture Four 第21页：源/漏扩散寄生电容](课件截图/Lecture_Four/page-21.png)

### 中文解释

晶体管的开关速度由充放电电流与总电容共同决定，主要包含两类电容（第 19 页）：
1. **栅电容（Gate Capacitance，第 20 页）**：形成反型沟道所必需的电容。一阶近似认为沟道与源极相连，总栅电容正比于栅面积 $WL$：

$$
C_{gs} = \frac{\varepsilon_{\mathrm{ox}}}{t_{\mathrm{ox}}} W L = C_{\mathrm{ox}} W L = C_{\mathrm{permicron}} W,
$$

其中 $C_{\mathrm{permicron}} = C_{\mathrm{ox}} L$ 在各类工艺中（由于 $t_{\mathrm{ox}}$ 与 $L$ 同步按比例缩小）近似为一个常数，典型值约为 **$2\ \mathrm{fF}/\mu\mathrm{m}$**。
2. **扩散电容（Diffusion Capacitance，$C_{sb}, C_{db}$，第 21 页）**：源/漏重掺杂区与衬底/阱之间反偏 p-n 结的结电容，属于无益的**寄生电容（parasitic capacitance）**，取决于扩散区的面积与周长。版图设计时应尽量减小扩散区节点面积：有接触孔（contacted）的扩散电容大致与 $C_g$ 相当，无接触孔（uncontacted，如串联管中间节点）约为 $\frac{1}{2}C_g$。

### 原理深入

- **为什么不同工艺代的 $C_{\mathrm{permicron}}$ 都能维持在 $\sim 2\ \mathrm{fF}/\mu\mathrm{m}$ 附近？〔补充〕**：因为等比例缩比（constant-field scaling）下，栅长 $L$ 缩小 $\kappa$ 倍时，栅氧厚度 $t_{\mathrm{ox}}$ 也大致缩小 $\kappa$ 倍，于是 $C_{\mathrm{ox}} L = \varepsilon_{\mathrm{ox}} (L / t_{\mathrm{ox}})$ 的比值大致保持不变。

### Ref

- **原课件**：[Lecture Four，PDF 第 19–21 页](../Lecture_Four.pdf#page=19)。
- **延伸**：[WH：MOS 电容模型](README.md#ref-wh)。
