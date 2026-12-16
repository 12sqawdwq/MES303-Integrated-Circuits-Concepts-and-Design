# 02 · MOS 器件基础与 CMOS 制造工艺

来源：[Lecture_Two.pdf](../Lecture_Two.pdf)，50 页。

[返回目录](README.md)

## 1. 为什么 CMOS 能取代双极型晶体管实现大规模集成？〔pp. 2–8〕

### 课件截图

![Lecture Two 第2页：BJT 与 MOSFET 对比](课件截图/Lecture_Two/page-02.png)

![Lecture Two 第7页：硅的 n 型与 p 型掺杂](课件截图/Lecture_Two/page-07.png)

### 中文解释

早期的双极型晶体管（BJT，npn 或 pnp）需要持续的基极电流才能控制集电极电流，静态功耗大，限制了集成度；而 **MOSFET（金属-氧化物-半导体场效应管）** 靠绝缘栅极上的电压产生的电场控制源漏之间的电流，稳态栅极几乎不取电流，因此极低功耗使其能够集成数亿甚至数十亿个晶体管（第 2、5 页）。

纯硅是 IV 族半导体，每个原子与周围四个硅原子形成共价键（第 6 页），本征自由载流子很少。掺入 V 族元素（如砷 As、磷 P）会多出一个自由电子，形成 **n 型** 半导体；掺入 III 族元素（如硼 B）会缺少一个电子形成空穴，构成 **p 型** 半导体（第 7 页）。p 型与 n 型区域接触形成 **p-n 结二极管**，具有单向导电性（第 8 页）。

### 原理深入

- **芯片设计主流程（第 3–4 页）**：System Level（C/SystemC 架构）→ Micro-Architecture → RTL → 综合与验证（Synthesis & Verification）→ 物理电路设计（Physical Circuit Design）→ 晶圆制造（FAB）→ 硅后验证（Si Validation）。
- **MOSFET 的栅极演变（第 12 页注）**：虽然仍沿用“Metal-Oxide-Semiconductor”这一历史名称，但自 1970 年代起栅极广泛采用重掺杂多晶硅（polysilicon）；到 45 nm 及以下先进节点，为了配合高 k 介质（high-$\kappa$）消除多晶硅耗尽效应，金属栅极（Metal Gate）又重新回归。

### Ref

- **原课件**：[Lecture Two，PDF 第 2–8 页](../Lecture_Two.pdf#page=2)、[第 12 页](../Lecture_Two.pdf#page=12)。
- **延伸**：[WH：MOS 器件与集成电路基础](README.md#ref-wh)。

## 2. nMOS 与 pMOS 如何工作？为什么能简化为开关？〔pp. 9–21〕

### 课件截图

![Lecture Two 第14页：nMOS 栅压为高时的反型沟道与导通](课件截图/Lecture_Two/page-14.png)

![Lecture Two 第17页：nMOS 与 pMOS 的理想开关模型](课件截图/Lecture_Two/page-17.png)

### 中文解释

1. **nMOS（第 12–14 页）**：在 p 型衬底（body，通常接 GND）上制作两个重掺杂 $n^+$ 区作为源极（Source）和漏极（Drain），中间上方隔着极薄的 $\mathrm{SiO_2}$ 绝缘层是多晶硅栅极（Gate）。当栅极为低电平（0）时，源-体与漏-体 p-n 结均处于截止状态，管子关断（OFF）；当栅极为高电平（1）时，栅极正电荷吸引衬底中的电子到氧化层下方，形成 **n 型反型沟道（inversion channel）**，源漏导通（ON）。
2. **pMOS（第 15 页）**：结构与掺杂完全相反——n 型衬底/阱（body 接 $V_{DD}$）中的两个 $p^+$ 区。栅极低电平（0）时导通，高电平（1）时关断，电路符号栅极处画有一个小圆圈表示低电平有效。
3. **逻辑门搭建（第 17–21 页）**：把 nMOS 和 pMOS 视为受栅压控制的理想开关，用 pMOS 上拉网络（接 $V_{DD}$）与 nMOS 下拉网络（接 GND）互补组合，即可构造反相器（Inverter）、与非门（NAND）、或非门（NOR）以及三输入 NAND 门。

### 原理深入

- **能带图像（第 9–11 页）〔补充梳理〕**：
  - 当 $V_{GS}>0, V_{DS}=0$（第 9 页）：纵向栅极电场使硅表面的导带底 $E_c$ 向下弯曲并靠近费米能级 $E_F$，表面电子浓度指数级上升，势垒降低；
  - 当 $V_{GS}>0, V_{DS}>0$（第 10 页）：沿沟道方向出现纵向电场，从源端到漏端沟道电势升高（电子能量 $E_c$ 降低），电子从源端向漏端漂移形成漏极电流。
- **电源电压演进（第 16 页）**：从 1980 年代的 $5\ \mathrm{V}$ 降至 $3.3\to 2.5\to 1.8\to 1.5\to 1.2\to 1.0\ \mathrm{V}$，原因有二：一是避免过高电场击穿现代超薄栅氧，二是降低动态功耗（$P \propto V_{DD}^2$）。

### Ref

- **原课件**：[Lecture Two，PDF 第 9–21 页](../Lecture_Two.pdf#page=9)。
- **配套**：[03 第 1 节：导通互补原则](03_CMOS逻辑门电路与版图设计.md)；[04 第 1–3 节：I-V 理论](04_CMOS晶体管I-V理论与电容模型.md)。

## 3. CMOS 反相器的剖面结构与 6 张掩膜版是什么？〔pp. 22–26〕

### 课件截图

![Lecture Two 第24页：阱接触（well tap）与衬底接触（substrate tap）](课件截图/Lecture_Two/page-24.png)

![Lecture Two 第26页：CMOS 反相器的六张掩膜版分解](课件截图/Lecture_Two/page-26.png)

*注：第 24 页将肖特基二极管误拼为 `Shottky Diode`（应为 `Schottky Diode`），详见 [07 勘误](07_讲义勘误与易错点.md)。*

### 中文解释

在 p 型硅衬底上同时制作 nMOS 和 pMOS，必须为 pMOS 单独制作一个 **n 阱（n-well）** 作为其衬底（第 23 页）。为了把 p 衬底可靠接到 GND、把 n 阱可靠接到 $V_{DD}$，不能直接用金属接触轻掺杂硅——否则会形成整流性质的**肖特基二极管（Schottky diode）**，而必须先制作重掺杂的 $p^+$ **衬底接触（substrate tap）** 和 $n^+$ **阱接触（well tap）**，实现低阻欧姆接触（第 24 页）。

简化 CMOS 反相器版图由 **6 张掩膜版（masks）** 定义（第 25–26 页）：
1. `n-well`（n 阱）
2. `Polysilicon`（多晶硅栅极）
3. `n+ diffusion`（nMOS 源/漏及 n 阱接触）
4. `p+ diffusion`（pMOS 源/漏及 p 衬底接触）
5. `Contact`（金属与有源区/多晶硅之间的接触孔）
6. `Metal`（第一层金属连线）

### 原理深入

- **为什么必须接好衬底和阱电位？〔补充〕**：若衬底或 n 阱浮空，源/漏与体区之间的寄生 p-n 结可能因耦合噪声而正偏，不仅引起漏电，还会触发寄生 SCR（可控硅）效应导致**闩锁（Latch-up）**烧毁芯片。

### Ref

- **原课件**：[Lecture Two，PDF 第 22–26 页](../Lecture_Two.pdf#page=22)。
- **勘误**：[07 第 2 节：Lecture Two 拼写笔误](07_讲义勘误与易错点.md)。

## 4. 光刻循环与自对准 CMOS 制造流程如何一步步完成？〔pp. 27–49〕

### 课件截图

![Lecture Two 第29页：光刻与二氧化硅刻蚀单周期流程](课件截图/Lecture_Two/page-29.png)

![Lecture Two 第42页：多晶硅栅的自对准（self-aligned）工艺](课件截图/Lecture_Two/page-42.png)

*注：第 36 页 `piranah etch` 应为 `piranha etch`；第 37 页 `Ion Implanatation` 应为 `Ion Implantation`；第 39 页写 `Deposit very thin layer of gate oxide`，严格来说栅氧是通过热氧化生长（grow）而非沉积（deposit）。*

### 中文解释

单次光刻刻蚀周期（第 28–29 页）包含：氧化（Oxidation）→ 涂覆光刻胶（Photoresist）→ 掩膜版紫外曝光（Stepper exposure）→ 显影（Development）→ 湿法/等离子体刻蚀（如用氢氟酸 HF 刻蚀 $\mathrm{SiO_2}$）→ 去胶（如用 Piranha 混合酸清洗，防止后续高温步骤熔化光刻胶）。

从空白 p 型硅片出发制造 CMOS 反相器的完整自底向上步骤（第 31–47 页）：
1. **形成 n 阱（pp. 31–38）**：生长厚 $\mathrm{SiO_2}$ → 光刻开窗 → 离子注入或扩散砷（As）形成 n 阱 → HF 剥离全部 $\mathrm{SiO_2}$。
2. **制作多晶硅栅极（pp. 39–40）**：生长超薄栅氧（$<20\ \text{\AA}$，仅 6–7 个原子层）→ 用硅烷（$\mathrm{SiH_4}$）化学气相沉积（CVD）重掺杂多晶硅 → 光刻刻蚀出栅极线条。
3. **自对准 $n^+$ 注入（pp. 41–44）**：保护 pMOS 区域后进行 $n^+$ 离子注入。**多晶硅栅极本身充当掩膜阻挡层**，自动对准沟道两侧形成 nMOS 的源/漏区及 n 阱接触。
4. **$p^+$ 注入（p. 45）**：同理制作 pMOS 的 $p^+$ 源/漏区及 p 衬底接触。
5. **接触孔与金属化（pp. 46–47）**：覆盖厚场氧（field oxide）→ 刻蚀接触孔（Contact）→ 溅射铝（或现代铜互连）并光刻图形化，完成互连。

### 原理深入

- **为什么“自对准（Self-Aligned）”至关重要？〔补充〕**：如果先做源/漏再对准栅极，光刻机对准误差会导致栅极与源漏要么留有间隙（沟道断路），要么大面积重叠（产生巨大的寄生交叠电容 $C_{gd}, C_{gs}$）。多晶硅熔点高，能耐受后续高温退火激活杂质（铝栅做不到这一点），因此可以先做多晶硅栅，再以其为天然遮挡进行源漏注入，把交叠电容降到最低。
- **“扩散（Diffusion）”名称的历史渊源（第 43 页）**：现代工艺几乎全部采用**离子注入（Ion Implantation）**而非高温热扩散来掺杂源漏（因为离子注入剂量和深度更精确，横向扩散更小），但版图层命名仍沿用 `n-diffusion` / `p-diffusion`。

### Ref

- **原课件**：[Lecture Two，PDF 第 27–50 页](../Lecture_Two.pdf#page=27)。
- **配套**：[Tutorial 第 1 题：CMOS 制造全流程解析](08_Tutorial解析.md)。
- **延伸**：[MS：硅氧化、光刻与离子注入](README.md#ref-ms)。
