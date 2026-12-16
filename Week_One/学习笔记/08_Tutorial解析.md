# 08 · Tutorial 解析：CMOS Fabrication and Logic Design

来源：[`Tutorials/CMOS_Fabrication_and_Logic_Design.pdf`](../Tutorials/CMOS_Fabrication_and_Logic_Design.pdf)，2 页（共 11 题）。

[返回目录](README.md)

> 本文为**学习整理的参考解答，非官方答案**。涉及未给出参数（如第 6 题 $\varepsilon_0$ 取值习惯、第 8 题是否扣除阈值电压 $V_t$）处，均已明确写出所作假设并给出对应数值。

## 原题截图

![Tutorial 第1页：Section A、B 与 Section C 第9题](课件截图/Tutorial_CMOS_Fab_Logic/page-01.png)

![Tutorial 第2页：Section C 第9题续与第10–11题](课件截图/Tutorial_CMOS_Fab_Logic/page-02.png)

---

## Section A: Conceptual Questions

### 1. Explain CMOS fabrication steps. Write in detail all steps, with a drawing for each step.

**解析**（对应 [02 第 4 节](02_MOS器件基础与CMOS制造工艺.md)，Lecture Two pp. 31–47）：

以在 p 型硅衬底上制作 n 阱 CMOS 反相器为例，核心自底向上步骤如下：

1. **准备衬底与生长厚氧化层**：取空白 p 型硅片，在 $900\text{--}1200\,^\circ\mathrm{C}$ 炉管中通 $\mathrm{O_2}$ 或 $\mathrm{H_2O}$ 热生长 $\mathrm{SiO_2}$ 保护层。
2. **光刻定义 n 阱窗口**：涂覆光刻胶 → 通过 `n-well` 掩膜版紫外曝光并显影 → 用 HF 刻蚀掉窗口内的 $\mathrm{SiO_2}$ → 用 Piranha 洗液去胶。
3. **形成 n 阱与剥离氧化层**：通过砷（As）或磷（P）离子注入（或扩散）形成 n 阱，随后用 HF 剥离全部 $\mathrm{SiO_2}$。
4. **生长栅氧与沉积/刻蚀多晶硅栅**：热生长超薄栅氧（$<20\ \text{\AA}$），用 $\mathrm{SiH_4}$ CVD 沉积重掺杂多晶硅，再光刻刻蚀出 nMOS 与 pMOS 的栅极。
5. **自对准 $n^+$ 注入**：掩蔽 pMOS 漏/源区后注入 $n^+$ 杂质，多晶硅栅自动遮挡沟道，形成 nMOS 源/漏区及 n 阱接触（well tap）。
6. **自对准 $p^+$ 注入**：掩蔽 nMOS 区域后注入 $p^+$ 杂质，形成 pMOS 源/漏区及 p 衬底接触（substrate tap）。
7. **场氧隔离、接触孔与金属化**：全片覆盖厚场氧 → 光刻刻蚀接触孔（Contact）→ 溅射金属（Al 或 Cu）并光刻图形化形成 $V_{DD}$、GND、输入 $A$ 与输出 $Y$ 连线。

```text
[步骤 1-3: n 阱]          [步骤 4: 多晶硅栅]         [步骤 5-6: 自对准注入]      [步骤 7: 接触与金属]
+------------------+     +----+       +----+       +--[poly]--+  +--[poly]--+    VDD   Y    A   GND
|    | n-well |    |     |poly|       |poly|       |p+ |  | p+|  |n+ |  | n+|    |====|====|====|
|   p-substrate    |     |ox__|_______|ox__|       |  n-well  |  |  p-sub   |    |  thick field ox  |
+------------------+     +------------------+      +----------+--+----------+    +------------------+
```

---

### 2. Explain the principle of conduction complement in CMOS gate design. Use a 2-input NAND gate as an example. Sketch both the pull-up and pull-down networks.

**解析**（对应 [03 第 1 节](03_CMOS逻辑门电路与版图设计.md)，Lecture Three pp. 4–6）：

- **导通互补原则（Conduction Complement）**：静态互补 CMOS 门由 pMOS 上拉网络（PUN，接 $V_{DD}$）和 nMOS 下拉网络（PDN，接 GND）组成。对于任意输入组合，PUN 与 PDN 必须**互斥导通**（一个导通时另一个必然关断），从而保证输出 $Y$ 始终被强驱动到 `1` 或 `0`，既不会浮空（`Z`），也不会出现直通短路（`X`）。拓扑上，**PDN 中的串联对应 PUN 中的并联，PDN 中的并联对应 PUN 中的串联**。
- **2 输入 NAND 门（$Y = \overline{A \cdot B}$）**：
  - 当 $A=1$ **且** $B=1$ 时，$Y=0$ → PDN 由两个 **串联** 的 nMOS 组成；
  - 当 $A=0$ **或** $B=0$ 时，$Y=1$ → PUN 由两个 **并联** 的 pMOS 组成。

```text
        VDD
      ---+---
     |       |
   pMOS(A) pMOS(B)   <-- PUN (并联)
     |       |
     +---+---+------- Y
             |
           nMOS(A)
             |       <-- PDN (串联)
           nMOS(B)
             |
            GND
```

---

### 3. Compare and contrast nMOS and pMOS transistor characteristics. Highlight differences in carrier mobility, signal strength, and sizing considerations.

**解析**（对应 [03 第 2 节](03_CMOS逻辑门电路与版图设计.md) 与 [04 第 3 节](04_CMOS晶体管I-V理论与电容模型.md)）：

| 比较维度 | nMOS | pMOS |
|---|---|---|
| **载流子与迁移率** | 电子（$e^-$）；迁移率 $\mu_n$ 较高（如 $0.6\ \mu\mathrm{m}$ 工艺中约 $350\ \mathrm{cm^2/(V\cdot s)}$） | 空穴（$h^+$）；迁移率 $\mu_p$ 较低，约为 $\mu_n$ 的 $1/2\text{--}1/3$（本课程约定 $\mu_n/\mu_p = 2$） |
| **传 `0` / 传 `1` 信号强度** | 传 **强 `0`**（可拉到 $0\ \mathrm{V}$）；传 **弱 `1`**（最高仅到 $V_{DD}-V_{tn}$） | 传 **强 `1`**（可拉到 $V_{DD}$）；传 **弱 `0`**（最低仅到 $\vert V_{tp}\vert$） |
| **数字电路尺寸设计（Sizing）** | 相同驱动能力下所需宽度较小，常取基准宽度 $W_n$ | 为补偿较低的空穴迁移率并获得对称上升/下降延时，通常取 $W_p \approx 2 W_n$（串联多管时还需进一步按串联数放大） |

---

### 4. Discuss velocity saturation and mobility degradation. What causes each? How do they affect I–V characteristics in deep-submicron devices?

**解析**〔结合课程参考书 [WH] 与 [KL] 拓展说明，Week 1 讲义仅给出长沟道 Shockley 模型〕：

1. **速度饱和（Velocity Saturation）**：
   - **成因**：深亚微米器件沟道长度 $L$ 极短，即使较低的漏源电压 $V_{DS}$ 也会在沟道中产生极高的**横向电场**（$E_\parallel = V_{DS}/L$）。当电场超过临界值 $E_c$ 时，载流子受晶格声子散射加剧，漂移速度不再随电场线性增大，而是趋于饱和速度 $v_{\mathrm{sat}}$（硅中电子约 $10^7\ \mathrm{cm/s}$）。
   - **对 I-V 特性的影响**：器件提前进入饱和（$V_{dsat} < V_{GS}-V_t$），且饱和电流从长沟道的平方律 $I_{ds} \propto (V_{GS}-V_t)^2$ 退化为近似**线性律** $I_{ds} \propto (V_{GS}-V_t)$，导致驱动电流明显低于理想平方律预测值。
2. **迁移率退化（Mobility Degradation）**：
   - **成因**：随着栅氧厚度 $t_{\mathrm{ox}}$ 减薄，栅极产生的**纵向电场**（$E_\perp$）显著增强，将反型层载流子紧紧压向 $\mathrm{Si\text{-}SiO_2}$ 界面，导致表面粗糙度散射与库仑散射剧增，有效迁移率 $\mu_{\mathrm{eff}}$ 随 $V_{GS}$ 升高而下降。
   - **对 I-V 特性的影响**：同样压低了线性区与饱和区的导通电流及跨导 $g_m$，进一步削弱高栅压下的电流增益。

---

### 5. What are process corners and environmental corners in transistor design? Give examples of how a circuit’s performance may vary across them.

**解析**〔结合课程参考书 [WH] 拓展说明〕：

1. **工艺角（Process Corners）**：由于光刻、离子注入与氧化层厚度的制造随机涨落，同一晶圆或不同批次芯片的 nMOS 与 pMOS 开关速度会偏离标称值。通常用两个字母分别表示 nMOS 与 pMOS 的快慢：
   - **TT**（Typical-Typical）：标称工艺；
   - **FF**（Fast-Fast）：沟道偏短、$V_t$ 偏低、栅氧偏薄 → 速度最快，但**泄漏功耗（leakage）最大**；
   - **SS**（Slow-Slow）：沟道偏长、$V_t$ 偏高、栅氧偏厚 → 速度最慢，决定**建立时间（setup time）最坏情况**；
   - **FS / SF**：nMOS 与 pMOS 失配（skewed corners），会使反相器开关阈值 $V_M$ 偏移，恶化噪声容限并可能引发比率逻辑或保持时间问题。
2. **环境角（Environmental Corners）**：指芯片工作时的外部供电电压（**V**oltage）与温度（**T**emperature）极端变化，与工艺（**P**rocess）合称 **PVT corners**。
   - **例**：在 **SS + 低电压（$V_{DD}-10\%$）+ 高温（如 $125\,^\circ\mathrm{C}$，迁移率降低）** 组合下，电路延时达到最大（最坏建立时间）；而在 **FF + 高电压（$V_{DD}+10\%$）+ 低温/高温** 下，动态与静态功耗最高，或最易出现保持时间违例。

---

## Section B: Calculations and Analysis

### 6. 0.6 μm nMOS 电流计算

**已知**：$t_{\mathrm{ox}} = 100\ \text{\AA} = 100\times 10^{-8}\ \mathrm{cm} = 10^{-6}\ \mathrm{cm}$，$\mu_n = 350\ \mathrm{cm^2/(V\cdot s)}$，$V_t = 0.7\ \mathrm{V}$，$W/L = 4/2 = 2$，$V_{GS} = 3\ \mathrm{V}$，$V_{DS} = 1\ \mathrm{V}$。

**计算假设**（对应 [04 第 2–3 节](04_CMOS晶体管I-V理论与电容模型.md)，Lecture Four pp. 15–17）：
1. 采用 Shockley 一阶长沟道模型（忽略沟道长度调制与速度饱和）。
2. $\varepsilon_{\mathrm{ox}} = 3.9\varepsilon_0$，取 $\varepsilon_0 = 8.854\times 10^{-14}\ \mathrm{F/cm}$（注：Lecture Four p. 17 取 $8.85\times 10^{-14}$ 并把 $k'_n = 120.8$ 约整为 $120\ \mu\mathrm{A/V^2}$，下面同时列出精确值与讲义约整值）。

**计算过程**：

1. **求跨导参数 $\beta$**：

$$
C_{\mathrm{ox}} = \frac{\varepsilon_{\mathrm{ox}}}{t_{\mathrm{ox}}} = \frac{3.9 \times 8.854\times 10^{-14}}{10^{-6}} \approx 3.453\times 10^{-7}\ \mathrm{F/cm^2},
$$

$$
\beta = \mu_n C_{\mathrm{ox}} \frac{W}{L} = 350 \times 3.453\times 10^{-7} \times \frac{4}{2} \approx 2.417\times 10^{-4}\ \mathrm{A/V^2} = 241.7\ \mu\mathrm{A/V^2}.
$$

（若采用 Lecture Four p. 17 的约整 $k'_n = 120\ \mu\mathrm{A/V^2}$，则 $\beta = 120 \times 2 = 240\ \mu\mathrm{A/V^2}$。）

2. **判断工作区**：

$$
V_{dsat} = V_{GS} - V_t = 3 - 0.7 = 2.3\ \mathrm{V}.
$$

由于 $V_{GS} = 3\ \mathrm{V} > V_t$ 且 $V_{DS} = 1\ \mathrm{V} < V_{dsat} = 2.3\ \mathrm{V}$，该晶体管工作在 **线性区（Linear region）**。

- **(a) 线性区电流（适用）**：

$$
I_{ds} = \beta\left(V_{GS} - V_t - \frac{V_{DS}}{2}\right)V_{DS} = 241.7\ \mu\mathrm{A/V^2} \times \left(3 - 0.7 - \frac{1}{2}\right)\mathrm{V} \times 1\ \mathrm{V} = 241.7 \times 1.8\ \mu\mathrm{A} \approx \mathbf{435.1\ \mu\mathrm{A}}\ (0.435\ \mathrm{mA}).
$$

（若按 $\beta = 240\ \mu\mathrm{A/V^2}$ 计算，得 $240 \times 1.8 = \mathbf{432.0\ \mu\mathrm{A}}$。）

- **(b) 饱和区电流（当前偏置下不适用）**：
  在 $V_{DS} = 1\ \mathrm{V}$ 时器件未进入饱和区，饱和公式不适用；若保持 $V_{GS} = 3\ \mathrm{V}$ 而将 $V_{DS}$ 提高至 $V_{DS} \ge 2.3\ \mathrm{V}$，则饱和电流为 $\frac{\beta}{2}(V_{GS}-V_t)^2 = \frac{241.7}{2}\times 2.3^2 \approx 639.3\ \mu\mathrm{A}$（约整 $\beta=240$ 时为 $634.8\ \mu\mathrm{A}$）。

---

### 7. A 4:1 multiplexer is implemented using tristate buffers. How many control signals are required? Sketch a stick diagram showing data inputs, control signals, and output $Y$.

**解析**（对应 [03 第 2、4 节](03_CMOS逻辑门电路与版图设计.md)，Lecture Three pp. 13, 19, 36）：

1. **控制信号数量**：
   - 4 个三态缓冲器需要 **4 个独热使能信号（one-hot enables）** $E_0, E_1, E_2, E_3$（每次仅有一个为高，其余为低），它们通常由 **2 根二进制选择线** $S_1, S_0$ 经 2-to-4 译码器产生。
   - 若每个三态缓冲器采用传输门（Transmission Gate）实现，则每个使能信号还需配套其反相信号（$E_i$ 与 $\overline{E_i}$），共 4 对互补控制线。
2. **棒图示意（Stick Diagram）**（以 4 个非恢复型传输门三态缓冲器并联输出 $Y$ 为例，`n` 为 n-diff，`p` 为 p-diff，`poly` 垂直穿过，`M1` 连线）：

```text
   E0  E0b    E1  E1b    E2  E2b    E3  E3b   (Polysilicon 控制栅线)
    |   |      |   |      |   |      |   |
D0--x---o--  D1-x--o--  D2-x--o--  D3-x--o--  (pMOS 扩散区, 接 Eib)
    |   |      |   |      |   |      |   |
D0--o---x--  D1-o--x--  D2-o--x--  D3-o--x--  (nMOS 扩散区, 接 Ei)
        |          |          |          |
        +----------+----------+----------+-----> Y (Metal1 输出总线)
```

*(注：`x` 表示该晶体管栅极连接对应控制线；输出端四条支路在 Metal1 上短接至 $Y$。)*

---

### 8. For a modern 65 nm process, assume a power-law model with $a = 1.3$. If $I_{DS1} = 100\ \mu\mathrm{A}$ at $V_{DD1} = 1.0\ \mathrm{V}$, estimate $I_{DS2}$ at $V_{DD2} = 0.8\ \mathrm{V}$.

**解析**：

由于题目仅给出 $a=1.3$ 而未提供 65 nm 工艺的阈值电压 $V_t$，存在两种常见理解，作答时应明确写出假设：

- **假设 A（题目所指简化幂律 $I_{DS} \propto V_{DD}^a$，忽略 $V_t$）**：

$$
I_{DS2} = I_{DS1} \left(\frac{V_{DD2}}{V_{DD1}}\right)^{a} = 100\ \mu\mathrm{A} \times \left(\frac{0.8}{1.0}\right)^{1.3} = 100 \times 0.7482 \approx \mathbf{74.8\ \mu\mathrm{A}}.
$$

- **假设 B（完整 Sakurai–Newton $\alpha$-power law：$I_{DS} \propto (V_{DD}-V_t)^\alpha$，取典型 65 nm $V_t \approx 0.25\ \mathrm{V}$）**：

$$
I_{DS2} = 100\ \mu\mathrm{A} \times \left(\frac{0.8 - 0.25}{1.0 - 0.25}\right)^{1.3} = 100 \times \left(\frac{0.55}{0.75}\right)^{1.3} \approx \mathbf{66.8\ \mu\mathrm{A}}.
$$

---

## Section C: Application and Design

### 9. Design a CMOS circuit that implements $Y = \neg[(A+B)(C+D)]$.

**解析**（对应 [03 第 1 节](03_CMOS逻辑门电路与版图设计.md)，Lecture Three pp. 6–8，该门即 **OAI22**）：

- **PDN（nMOS，1 导通）**：要使 $Y=0$，需 $(A+B)(C+D)=1$。因此 $A,B$ 并联、$C,D$ 并联，两组**串联**接地。
- **PUN（pMOS，对偶原则）**：$A,B$ 串联成一支，$C,D$ 串联成另一支，两支**并联**接 $V_{DD}$。
- **晶体管总数**：**8 个晶体管**（4 个 pMOS + 4 个 nMOS）。

```text
          VDD
      +----+----+
      |         |
   pMOS(A)   pMOS(C)
      |         |       <-- PUN (Pull-Up Network: 4 pMOS)
   pMOS(B)   pMOS(D)
      |         |
      +----+----+------- Y
           |
      +----+----+
      |         |
   nMOS(A)   nMOS(B)
      |         |
      +----+----+       <-- PDN (Pull-Down Network: 4 nMOS)
           |
      +----+----+
      |         |
   nMOS(C)   nMOS(D)
      |         |
      +----+----+
           |
          GND
```

---

### 10. Stick diagram of an inverter in a 65 nm process

**解析**（对应 [03 第 4 节](03_CMOS逻辑门电路与版图设计.md)，Lecture Three pp. 32–36）：

图例约定：`====` Metal1（蓝）、`|` Polysilicon（红）、`----` Diffusion（上 p-diff / 下 n-diff）、`X` Contact（接触孔）。

```text
   VDD  ==========================================  (Metal1)
            |
            X
   p-diff --+----[Poly]----+--  (pMOS, n-well 内)
                   |       |
                   |       X
   In -------------+       +==== Y (Metal1 输出)
                   |       |
                   |       X
   n-diff --+----[Poly]----+--  (nMOS, p-substrate 内)
            X
            |
   GND  ==========================================  (Metal1)
```

---

### 11. List and describe three sources of leakage current in modern CMOS. For each, suggest at least one design technique to minimize it.

**解析**〔结合课程参考书 [WH] 与 [KL] 拓展说明〕：

1. **亚阈值泄漏电流（Subthreshold Leakage, $I_{\mathrm{sub}}$）**：
   - **机理**：即使 $V_{GS} < V_t$，反型层沟道并未完全消失，源漏之间仍有少数载流子以扩散方式流过，且随 $V_t$ 降低而**指数级增大**。
   - **抑制方法**：采用多阈值 CMOS（**MTCMOS**，非关键路径使用高 $V_t$ 管）、**电源门控（Power Gating / Sleep Transistors）**、或**晶体管堆叠效应（Stack Effect）**。
2. **栅氧隧穿泄漏电流（Gate-Oxide Tunneling Leakage, $I_{\mathrm{gate}}$）**：
   - **机理**：深亚微米工艺中 $\mathrm{SiO_2}$ 栅氧厚度薄至 $1\text{--}2\ \mathrm{nm}$ 以下，电子可通过量子力学直接隧穿穿过栅氧绝缘层。
   - **抑制方法**：用**高 $\kappa$ 介质（High-$\kappa$ dielectrics，如 $\mathrm{HfO_2}$）+ 金属栅**代替传统 $\mathrm{SiO_2}$，在保持相同等效电容 $C_{\mathrm{ox}}$ 的同时增大物理厚度，指数级压低隧穿电流。
3. **反偏结泄漏与栅致漏极泄漏（Reverse-Biased Junction Leakage / GIDL）**：
   - **机理**：源/漏扩散区与衬底/阱之间的反偏 p-n 结存在热产生漏电流与带间隧穿（BTBT）；当栅极低电平而漏极高电平时，栅漏交叠区强电场还会引发 **GIDL（Gate-Induced Drain Leakage）**。
   - **抑制方法**：采用轻掺杂漏（**LDD**）缓和漏端电场、减小扩散区面积、以及在待机时施加**反向体偏置（Reverse Body Bias, RBB）**。
