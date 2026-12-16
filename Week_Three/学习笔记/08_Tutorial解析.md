# 08 · Tutorial 参考解答与解析

来源：[Interconnect_FSM_Testability_and_SRAM_Timing.pdf](../Tutorials/Interconnect_FSM_Testability_and_SRAM_Timing.pdf)，2 页。

[返回目录](README.md)

> 以下解答为**学习整理的参考解答，非官方答案**。对题干中未明写参数的部位（如延迟公式系数、触发器 $t_{\mathrm{pcq}}$、扫描多路选择器延迟等），均在解析开头显式列出假设并给出不同口径的核对。所有数值已用 Python 复算验证。

## 1. Question 1 — Interconnect Delay and Power

### 课件截图

![Tutorial 第1页：Question 1 与 Question 2 题面](课件截图/Tutorial_Interconnect_FSM_SRAM/page-01.png)

### 中文解释

**题干参数**：65 nm CMOS 芯片上两模块相距 $l=5\text{ mm}=5000\,\mu\text{m}$，单位长度电阻 $R'=0.1\,\Omega/\mu\text{m}$，单位长度电容 $C'=0.2\text{ fF}/\mu\text{m}$。驱动电压 $V_{DD}=1.0\text{ V}$，活动因子 $\alpha=0.15$，时钟频率 $f=500\text{ MHz}$。要求：
1. 估算无中继器时导线的 RC 延迟（Elmore 延迟近似）；
2. 计算导线电容充放电产生的动态功耗；
3. 若插入中继器使延迟减半但导线动态功耗翻倍，讨论在性能关键设计中该折中是否合理。

### 原理深入

#### (1) 无中继器 RC 延迟估算

总电阻与总电容：

$$
R_{\mathrm{total}}=R'\cdot l=0.1\,\Omega/\mu\text{m}\times 5000\,\mu\text{m}=500\,\Omega,
$$

$$
C_{\mathrm{total}}=C'\cdot l=0.2\text{ fF}/\mu\text{m}\times 5000\,\mu\text{m}=1000\text{ fF}=1.0\text{ pF}.
$$

**模型口径说明**：题干要求用 Elmore delay approximation 估算**导线本身**的 RC 延迟（未给出驱动器电阻 $R_{\mathrm{drv}}$ 与负载电容 $C_L$）：
- 若按**单段 $\pi$ 模型**（与 [Lecture Ten 第 9、20 页](../Lecture_Ten.pdf#page=9) 一致，总电容拆为两端各 $C_{\mathrm{total}}/2$，忽略驱动器电阻）：
  $$t_{\mathrm{Elmore},\pi}=R_{\mathrm{total}}\cdot\frac{C_{\mathrm{total}}}{2}=0.5\times 500\,\Omega\times 1.0\text{ pF}=250\text{ ps}=0.25\text{ ns}.$$
- 注：若按集总 L 模型直接取 $R_{\mathrm{total}}C_{\mathrm{total}}$ 为 $500\text{ ps}$（或乘以阶跃因子 $0.69$ 得 $345\text{ ps}$），若按分布式 RC 线精确 $50\%$ 延迟则为 $0.38\,R_{\mathrm{total}}C_{\mathrm{total}}=190\text{ ps}$。工程上单段 $\pi$ 模型给出的 **$250\text{ ps}$** 是最标准的 Elmore 近似。

#### (2) 导线动态功耗计算

代入开关功耗公式 $P_{\mathrm{dynamic}}=\alpha C_{\mathrm{total}} V_{DD}^2 f$：

$$
P_{\mathrm{dynamic}}=0.15\times (1.0\times 10^{-12}\text{ F})\times (1.0\text{ V})^2\times (500\times 10^6\text{ Hz})=7.5\times 10^{-5}\text{ W}=75\,\mu\text{W}=0.075\text{ mW}.
$$

#### (3) 中继器延迟-功耗折中讨论

- 插入中继器后，延迟减半（如从 $250\text{ ps}$ 降至 $125\text{ ps}$），动态功耗翻倍（从 $75\,\mu\text{W}$ 升至 $150\,\mu\text{W}$，增量仅 $75\,\mu\text{W}$）。
- 在**性能关键（Performance-critical）**设计（如处于芯片关键路径、决定最高时钟频率 $f_{\max}$ 的全局总线）中，该折中**通常是合理的**：
  1. 绝对功耗增量极小（单根线仅增加 $75\,\mu\text{W}$），远低于因关键路径超时而无法达标频率的系统代价；
  2. 如果该路径是时序瓶颈，插中继器节省的延迟余量有时甚至允许对其他非关键路径降尺寸或微调 $V_{DD}$，从而在系统层面补偿部分功耗；
  3. **前提条件**：需确认功耗增加不会触发局部热点或超出封装热设计功耗（TDP）预算，且对于非关键路径应避免过度插入中继器（甚至可按最小 EDP 缩小中继器尺寸，见 [Lecture Ten 第 32 页](../Lecture_Ten.pdf#page=32)）。

### Ref

- **原题**：[Tutorial 第 1 页](../Tutorials/Interconnect_FSM_Testability_and_SRAM_Timing.pdf#page=1)。
- **配套笔记**：[01 第 3 节（动态功耗）](01_功耗分析与低功耗设计.md)、[02 第 3、5 节（π 模型与中继器权衡）](02_互连线建模与中继器设计.md)。

---

## 2. Question 2 — Finite State Machine and Scan Design

### 课件截图

![Tutorial 第1页：Question 2 有限状态机与扫描链设计](课件截图/Tutorial_Interconnect_FSM_SRAM/page-01.png)

### 中文解释

**题干参数**：4 状态（$S_0\text{--}S_3$）FSM 控制器，包含 1 个 2-bit D 触发器寄存器（$f=500\text{ MHz}$，$T_{\mathrm{clk}}=2.0\text{ ns}$）和下一状态组合逻辑（输入为当前状态与 1-bit 输入 $I$）。已知：
- 下一状态逻辑延迟 $t_{\mathrm{logic}}=1.5\text{ ns}$；
- 触发器建立时间 $t_{\mathrm{setup}}=0.4\text{ ns}$；
- 触发器保持时间 $t_{\mathrm{hold}}=0.2\text{ ns}$；
- 时钟偏斜 $t_{\mathrm{skew}}=0.1\text{ ns}$。

要求：(1) 画出集成全扫描（Full scan）的框图；(2) 判断系统是否满足建立与保持时间要求；(3) 讨论扫描设计如何帮助测试所有 FSM 状态转移，以及在可控性和可观测性上的局限。

### 原理深入

#### (1) 全扫描 FSM 框图（Block-Level Architecture）

将 2-bit 状态寄存器的两个普通 DFF 替换为**带多路选择器的扫描触发器（Muxed-D Scan Flip-Flop）**，由测试使能信号 `SE`（Scan Enable）控制：
- `SE = 0`（正常模式）：DFF 采样组合逻辑产生的 `Next_State[1:0]`；
- `SE = 1`（扫描模式）：`FF0` 采样外部串行输入 `SI`，`FF0` 的输出 `Q0` 串行连到 `FF1` 的 `SI` 端，`FF1` 的输出 `Q1` 引出至外部 `SO`。

```text
           +-----------------------------------------+
           |   Next-State Combinational Logic        |
   I ----->|   (t_logic = 1.5 ns)                    |
           +----+-------------------------------+----+
                | NS[1]                         | NS[0]
                v                               v
           +----+----+                     +----+----+
           |  1   0  | <-- SE              |  1   0  | <-- SE
   SI ---->|   MUX   |          Q0 ------->|   MUX   |
           +----+----+                     +----+----+
                |                               |
           +----v----+                     +----v----+
           |  D   Q  |--- Q0 (CS[1])       |  D   Q  |--- Q1 (CS[0]) ---> SO
   clk --->|>  FF1   |             clk --->|>  FF0   |
           +---------+                     +---------+
```

#### (2) 建立时间与保持时间检查

时钟周期 $T_{\mathrm{clk}}=\dfrac{1}{500\text{ MHz}}=2.0\text{ ns}$。**注意题干未明写触发器时钟到输出延迟 $t_{\mathrm{pcq}}$ 及扫描 MUX 额外延迟 $t_{\mathrm{mux}}$，以下分两种假设说明**：

- **假设 A（严格按题干给定数值，忽略或已将 $t_{\mathrm{pcq}}+t_{\mathrm{mux}}$ 计入 $t_{\mathrm{logic}}$）**：
  - **建立时间约束（Setup check，取最坏负偏斜）**：
    $$t_{\mathrm{logic}}+t_{\mathrm{setup}}=1.5+0.4=1.9\text{ ns} \;\le\; T_{\mathrm{clk}}-t_{\mathrm{skew}}=2.0-0.1=1.9\text{ ns}.$$
    **恰好满足（Slack = $0.0\text{ ns}$，无任何余量）**。
  - **保持时间约束（Hold check，取最坏正偏斜）**：
    $$t_{\mathrm{logic}}=1.5\text{ ns} \;\ge\; t_{\mathrm{hold}}+t_{\mathrm{skew}}=0.2+0.1=0.3\text{ ns}.$$
    **满足（Hold slack = $1.2\text{ ns}$）**。

- **假设 B（计入真实的 $t_{\mathrm{pcq}}>0$ 与扫描 MUX 延迟 $t_{\mathrm{mux}}>0$）**：
  只要 $t_{\mathrm{pcq}}+t_{\mathrm{mux}}>0$（在 65 nm 下通常至少 $0.1\text{--}0.2\text{ ns}$），则 $t_{\mathrm{pcq}}+t_{\mathrm{logic}}+t_{\mathrm{mux}}+t_{\mathrm{setup}}>1.9\text{ ns}$，**建立时间会违例（Setup violation）**，必须降低时钟频率、优化组合逻辑或减小偏斜。保持时间因加入 $t_{\mathrm{ccq}}$ 后余量更大，依然满足（但扫描移位路径 `Q0 -> MUX -> FF1` 几乎没有组合逻辑，需单独检查扫描模式下的保持时间！）。

#### (3) 全扫描对 FSM 测试的帮助与可控性/可观测性局限

- **如何帮助测试所有状态转移**：
  1. **直接可控性（Controllability）**：无需从复位状态 $S_0$ 跑多拍功能序列去“凑”出深层状态，在 `SE=1` 下只需 2 个时钟周期即可直接把任意期望的当前状态（$S_0\text{--}S_3$）移位注入寄存器；
  2. **直接可观测性（Observability）**：置 `SE=0` 跑 1 个正常捕获周期（Capture cycle）后，次态被锁存进寄存器；再置 `SE=1` 用 2 个周期将次态从 `SO` 移出，即可直接比对每条转移弧 $(S_i, I) \to S_j$ 的结果，大幅缩短测试向量长度、提高故障覆盖率。
- **存在的局限性**：
  1. **不能在全速下连续测试多拍功能序列**：每次捕获前后都要切回慢速移位模式，难以捕捉需要连续多周期全速运行才暴露的动态/功耗/串扰故障（需额外采用 Launch-on-Shift 或 Launch-on-Capture 全速测试）；
  2. **组合逻辑内部节点仍无直接观测点**：若下一状态逻辑内部存在多级门，扫描只能观察到寄存器边界的最终结果，内部节点的可控/可观测性仍依赖测试向量传播；
  3. **主输入 $I$ 与外部输出（若有）依赖芯片引脚测试通道**，且扫描 MUX 本身引入了额外的面积与关键路径延迟开销（如本例本就 0 余量的建立时间）。

### Ref

- **原题**：[Tutorial 第 1 页](../Tutorials/Interconnect_FSM_Testability_and_SRAM_Timing.pdf#page=1)。

---

## 3. Question 3 — SRAM Datapath and Timing

### 课件截图

![Tutorial 第2页：Question 3 SRAM 数据通路与时序题面](课件截图/Tutorial_Interconnect_FSM_SRAM/page-02.png)

### 中文解释

**题干参数**：微处理器数据通路包含一个 $16\text{-word}\times 8\text{-bit}$ SRAM（4-bit 地址 `0000`–`1111`），采用 **2 级流水线（2-stage pipeline）**：
- Stage 1：地址生成（$1\text{ ns}$）；
- Stage 2：SRAM 访问与读出（$2\text{ ns}$）；
- 输出寄存器建立时间：$t_{\mathrm{setup}}=0.5\text{ ns}$；
- 时钟周期：$T_{\mathrm{clk}}=3\text{ ns}$。

要求：(1) 画出包含地址生成、SRAM 和输出寄存器的数据通路框图；(2) 判断 SRAM 访问是否能在输出寄存器捕获有效数据前及时完成，写出所有时序约束；(3) 若改用 2:1 列多路复用（Column multiplexing）减小电容，对速度、面积有何影响？流水线是否需要重定时（Retiming）？

### 原理深入

#### (1) 2 级流水线数据通路框图

两级流水线之间必须有一个**级间流水线寄存器（Pipeline Register）**锁存生成的 4-bit 地址，否则两级会退化成单周期路径：

```text
  [ Stage 1: 地址生成 ]       [ 级间寄存器 ]       [ Stage 2: 16×8 SRAM ]       [ 输出寄存器 ]
  +-------------------+       +------------+       +--------------------+       +------------+
  | Address Gen Logic |------>|  D      Q  |------>| Addr[3:0]          |       |  D      Q  |---> Data_Out[7:0]
  |  (1 ns)           |       |   AddrReg  |       |   16x8 SRAM  D[7:0]|------>|   OutReg   |
  +-------------------+       +-----+------+       +--------------------+       +-----+------+
                                    ^               (2 ns)                            ^
                                clk-+                                             clk-+
```

#### (2) 时序约束检查

**假设说明**：题干未给出级间寄存器与输出寄存器的 $t_{\mathrm{pcq}}$ 和时钟偏斜 $t_{\mathrm{skew}}$，按理想寄存器（$t_{\mathrm{pcq}}=0, t_{\mathrm{skew}}=0$）检查，若计入级间寄存器建立时间 $t_{\mathrm{setup,pipe}}$（设同为 $0.5\text{ ns}$）：
- **Stage 1 约束**（地址生成 → 级间寄存器）：
  $$t_{\mathrm{stage1}}+t_{\mathrm{setup,pipe}} = 1.0 + 0.5 = 1.5\text{ ns} \;\le\; T_{\mathrm{clk}} = 3.0\text{ ns}\quad(\text{满足，余量 }1.5\text{ ns}).$$
- **Stage 2 约束**（级间寄存器 → SRAM 读出 → 输出寄存器）：
  $$t_{\mathrm{SRAM}}+t_{\mathrm{setup,out}} = 2.0 + 0.5 = 2.5\text{ ns} \;\le\; T_{\mathrm{clk}} = 3.0\text{ ns}\quad(\text{满足，余量 }0.5\text{ ns}).$$
- **结论**：SRAM 访问**能够**在输出寄存器捕获数据前及时完成（余量 $0.5\text{ ns}$；注意只要级间寄存器的 $t_{\mathrm{pcq}} + t_{\mathrm{skew}} \le 0.5\text{ ns}$ 即可保持满足）。如果不采用 2 级流水线而放在单周期内完成，总延迟 $1.0+2.0+0.5=3.5\text{ ns}>3.0\text{ ns}$，则会违例。

#### (3) 引入 2:1 列多路复用（Column Multiplexing）的影响与重定时讨论

将 $16\text{-word}\times 8\text{-bit}$ 改为 2:1 列多路复用（阵列从 16 行×8 列变为 **8 行×16 列**，即每条位线只挂 8 个存储单元而非 16 个，读出端加 8 组 2:1 MUX 由 1 位地址选择）：
- **对面积的影响**：
  - 存储阵列本身单元数不变（仍为 $128\text{ bit}$），但阵列长宽比更方正（8×16 比 16×8 更紧凑，减小高宽比失衡）；
  - 行译码器从 4-to-16 简化为 **3-to-8**，译码器面积减小；
  - 需新增 **8 个 2:1 列多路选择器**，增加少量外围电路面积，但**灵敏放大器（Sense amplifier）数量不变**（仍为 8 个，放在列 MUX 之后共享）。整体面积通常更优或基本持平。
- **对速度的影响**：
  - **有利面**：每条位线上的存储单元减半（$16 \to 8$），位线电容 $C_{\mathrm{BL}}$ 约减半，字线长度虽加倍但可用高速金属层布线，位线放电时间与字线译码级数均减小；
  - **不利面**：信号路径上串联了 2:1 列 MUX 的传输延迟（约数十到百余皮秒）。总体而言，对小容量 16-word SRAM 而言位线电容原本就很小，2:1 MUX 带来的电容收益有限，访问时间可能略微变快、持平或因 MUX 串联电阻而略微变慢（需视具体工艺库而定）。
- **是否需要流水线重定时（Retiming）**：
  - 只要修改后的 SRAM 访问时间满足 $t_{\mathrm{SRAM,new}}+0.5\text{ ns}\le 3.0\text{ ns}$（即 $t_{\mathrm{SRAM,new}}\le 2.5\text{ ns}$），现有 2 级流水线（Stage 1 = $1\text{ ns}$，Stage 2 = $2\text{ ns}$）**不需要重定时**，时序依然裕量充足；
  - 只有当列 MUX 导致 $t_{\mathrm{SRAM,new}}>2.5\text{ ns}$ 时，才需要考虑把 Stage 2 的部分前级译码逻辑前移到 Stage 1（利用 Stage 1 充裕的 $1.5\text{ ns}$ 空闲余量）进行重定时。

### Ref

- **原题**：[Tutorial 第 2 页](../Tutorials/Interconnect_FSM_Testability_and_SRAM_Timing.pdf#page=2)。
- **配套笔记**：[04 第 5 节（传输门 MUX）](04_电路族与动态及传输管逻辑.md)。
