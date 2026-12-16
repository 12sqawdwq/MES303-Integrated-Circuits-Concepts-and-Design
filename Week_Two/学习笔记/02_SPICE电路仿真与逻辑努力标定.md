# 02 · SPICE 电路仿真与逻辑努力标定

来源：[Lecture_Six.pdf](../Lecture_Six.pdf)，27 页（原讲义封面标为 Lecture 5 / 页脚标为 8: SPICE Simulation）。

[返回目录](README.md)

## 1. SPICE 网表（Deck）的基本结构与语法规则是什么？〔pp. 2–9〕

### 课件截图

![Lecture Six 第5页：RC 电路瞬态仿真网表示例](课件截图/Lecture_Six/page-05.png)

![Lecture Six 第7页：直流、分段线性（PWL）与脉冲（PULSE）激励源](课件截图/Lecture_Six/page-07.png)

### 中文解释

**SPICE（Simulation Program with Integrated Circuit Emphasis）** 于 20 世纪 70 年代在伯克利开发，最初用 FORTRAN 为穿孔卡片机编写，因此每行元件仍被称为“card”，完整网表称为“SPICE deck”。工业界常用增强版 **HSPICE**。

一个规范的 SPICE 网表（第 4–5 页）通常分为四段：
1. **标题与注释**（首行自动作标题，`*` 开头为注释）；
2. **参数、模型与选项**（`.param`、`.include`、`.temp`、`.option post`）；
3. **电路拓扑网表**（元件首字母决定类型：`R/C/L/V/I/M/X` 等）；
4. **激励与仿真控制**（`.dc`、`.tran`、`.measure`、`.end`）。

第 7 页对比了三种常用电压源：直流源 `Vdd vdd gnd 2.5`、分段线性源 `PWL`（按 `(t, V)` 时间-电压对插值，适合任意波形）、周期脉冲源 `PULSE v1 v2 td tr tf pw per`（七个参数依次为初值、峰值、延时、上升时间、下降时间、脉宽、周期）。

### 原理深入

**1. 常用元件首字母（第 8 页）**：`R` 电阻、`C` 电容、`L` 电感、`V/I` 独立电压/电流源、`M` MOSFET、`D` 二极管、`Q` BJT、`X` 子电路调用、`E/G/H/F` 四类受控源。

**2. SPICE 单位前缀的经典陷阱（第 9 页）**：

| 后缀 | 含义 | 量级 | 注意事项 |
|---|---|---|---|
| `a` / `f` / `p` / `n` / `u` | atto / femto / pico / nano / micro | $10^{-18}$ 至 $10^{-6}$ | 第 9 页将 femto 误拼为 `fempto` |
| `m` | milli | $10^{-3}$ | **SPICE 不区分大小写**，`10M` 也是 $10\text{ m}$ 而非兆！ |
| `k` / `x` / `g` | kilo / mega / giga | $10^3$ / $10^6$ / $10^9$ | 兆（$10^6$）在 HSPICE 中写 `x`（或 `meg`） |

〔补充〕在 `PULSE` 源中若把 `tr` 或 `tf` 设为 `0ps`（如第 13 页），SPICE 无法处理理想零跳变，会自动将其替换为默认步长（通常为 `.tran` 的步长或总时长的某比例）。

### Ref

- **原课件**：[Lecture Six，PDF 第 2–9 页](../Lecture_Six.pdf#page=5)。
- **勘误**：[07 第 4 节：单位拼写与大小写陷阱](07_讲义勘误与易错点.md)。
- **延伸**：[HSPICE 用户手册](README.md#ref-hspice)。

## 2. 如何用 SPICE 做直流扫描与瞬态分析？〔pp. 10–14〕

### 课件截图

![Lecture Six 第10页：MOSFET 直流扫描（DC Analysis）网表](课件截图/Lecture_Six/page-10.png)

![Lecture Six 第13页：CMOS 反相器瞬态仿真网表](课件截图/Lecture_Six/page-13.png)

![Lecture Six 第14页：无负载反相器瞬态波形与过冲](课件截图/Lecture_Six/page-14.png)

### 中文解释

- **直流分析（`.dc`，第 10–11 页）**：通过 `.dc Vds 0 1.0 0.05 SWEEP Vgs 0 1.0 0.2` 做嵌套扫描，外层扫 $V_{gs}$、内层扫 $V_{ds}$，直接得到 MOSFET 的 $I_{ds}$–$V_{ds}$ 输出特性曲线族。
- **MOSFET 语句格式（第 12 页）**：`Mname drain gate source body type W=... L=... AS=... AD=... PS=... PD=...`（四端顺序固定为 **D-G-S-B**，源漏扩散区面积 `AS/AD` 与周长 `PS/PD` 决定结电容）。
- **瞬态分析（`.tran`，第 13–14 页）**：通过 `.option scale=25n` 把几何尺寸按 $\lambda=25\text{ nm}$ 缩放，于是 `W=4 L=2` 对应 $100\text{ nm}/50\text{ nm}$ 器件；`AS=W*5, PS=2*W+10` 对应最小扩散区。第 14 页显示无负载反相器开关极快（$t_{pdf}=3.1\text{ ps},\ t_{pdr}=3.6\text{ ps}$），且由于输入阶跃经由栅漏交叠电容 $C_{gd}$ 直接耦合到输出，波形在跳变沿出现明显的**过冲（Overshoot）与下冲（Undershoot）**。

### 原理深入

**第 13 页网表细节核验〔补充〕**：
- `Vin` 设为 `PULSE 0 'SUPPLY' 50ps 0ps 0ps 100ps 200ps`，但 `.tran 0.1ps 80ps` 只仿真到 $80\text{ ps}$，而第 14 页截图的下降沿却出现在 $25\text{ ps}$、上升沿出现在 $60\text{ ps}$——说明第 14 页图对应的激励延迟/脉宽参数与第 13 页代码并不完全一致（或第 13 页为简化示例）。
- 过冲机理：输入从 $0 \to V_{DD}$ 快速阶跃时，在 nMOS 尚未完全把输出拉低之前，$C_{gd}$ 通过电容分压把一部分正向阶跃耦合到浮空/高阻态的输出节点，使 $V_{\mathrm{out}}$ 短暂超过 $V_{DD}$。实际电路中由于前级驱动摆率有限且后级存在负载电容，过冲会大幅减弱。

### Ref

- **原课件**：[Lecture Six，PDF 第 10–14 页](../Lecture_Six.pdf#page=13)。
- **配套**：[08 Tutorial 第 8 题 SPICE 网表实战](08_Tutorial解析.md)。

## 3. 如何搭建 FO4 测试台并用 `.measure` 自动提取延时？〔pp. 15–18〕

### 课件截图

![Lecture Six 第15页：标准 FO4 反相器测试链结构](课件截图/Lecture_Six/page-15.png)

![Lecture Six 第17页：FO4 延时与上升/下降时间 `.measure` 语句](课件截图/Lecture_Six/page-17.png)

### 中文解释

直接用理想 `PULSE` 驱动待测门（DUT）会低估延时且缺乏真实输入斜率。标准做法（第 15–17 页）是构建 **5 级扇出为 4（FO4）的反相器链**（尺寸按 $1, 4, 16, 64, 256$ 倍缩放）：

- **X1, X2（整形级）**：把理想方波整形成具有真实工艺边沿斜率的波形；
- **X3（待测器件 DUT）**：测量其输入 `c` 到输出 `d` 的延时；
- **X4（负载）**：为 X3 提供精准的 4 倍门电容负载；
- **X5（负载的负载）**：为 X4 提供正确负载，避免 X4 输出边沿过快而影响密勒效应（Miller Effect）对 X3 负载电容的折算。

第 17 页使用 `.measure` 在 $0.5\,V_{DD}$ 处测量传播延时 $t_{pdr}, t_{pdf}$ 与平均延时 $t_{pd}$，在 $0.2\,V_{DD}$ 与 $0.8\,V_{DD}$ 之间测量上升时间 $t_r$ 与下降时间 $t_f$。第 18 页仿真测得 65 nm 下 $t_{pdf}=16\text{ ps}$、$t_{pdr}=18\text{ ps}$（平均 $17\text{ ps}$）。

### 原理深入

**`.subckt` 与倍乘因子 `M`（第 15–17 页）**：

子电路 `.subckt inv a y N=4 P=8` 内部用单引号表达式 `'N*5'` 参数化扩散面积，实例化时通过 `M='H**2'`（即并联 $4^2=16$ 个实例）实现精准缩放，保证所有晶体管的周长/面积寄生比例严格一致，这是标定逻辑努力的必要条件。

**为什么不能省掉 X5？〔补充〕**：X4 的输入电容不仅包含栅电容，还受 X4 自身输出 `e` 反向跳变引起的密勒电容（$2C_{gd}$）影响；若 X4 后无负载，X4 开关过快，密勒效应被夸大，导致测得的 X3 延时失真。

### Ref

- **原课件**：[Lecture Six，PDF 第 15–18 页](../Lecture_Six.pdf#page=15)。

## 4. 如何用 HSPICE 优化器寻找最佳 P/N 比与测量功耗？〔pp. 19–23〕

### 课件截图

![Lecture Six 第21页：HSPICE 优化 P/N 比使上升下降延时相等](课件截图/Lecture_Six/page-21.png)

![Lecture Six 第22页：等延时与最小平均延时两种 P/N 比结果对比](课件截图/Lecture_Six/page-22.png)

### 中文解释

手算常假设 `P/N = 2:1` 即可让上升与下降延时相等，但 65 nm 实测显示 $t_{pdr}=18\text{ ps} > t_{pdf}=16\text{ ps}$。利用 HSPICE 优化器（`.param P1=optrange(8,4,16)`、`.model optmod opt` 配合 `.tran ... SWEEP OPTIMIZE=optrange RESULTS=diff MODEL=optmod`）可以自动搜索最优尺寸：

- **目标 1：等上升/下降延时（`diff = tpdr - tpdf = 0`）**：最优 `P/N = 2.9:1`，此时 $t_{pd}=t_{pdr}=t_{pdf}=17.9\text{ ps}$。
- **目标 2：最小平均延时（`RESULTS=tpd`）**：最优 `P/N = 1.8:1`，此时 $t_{pdr}=18.8\text{ ps},\ t_{pdf}=15.2\text{ ps},\ t_{pd}=17.0\text{ ps}$。

工程上很少追求 2.9:1 的严格等延时，因为过宽的 pMOS 会增大自寄生电容与输入电容，反而拖慢平均延时并增加功耗；`1.5:1 – 2.2:1` 之间平均延时均小于 $17.2\text{ ps}$，曲线在最小值附近很平坦。

第 23 页补充了功耗测量：`.print P(vdd)` 可输出瞬时功耗，`.measure pwr AVG P(vdd) FROM=0ns TO=10ns` 计算平均功耗；若只测单个逻辑门的功耗，需为其接独立的 $V_{DD}$ 电源，并注意输入驱动电容的充放电功耗归属。

### 原理深入

**为什么最小平均延时的 P/N 比小于等延时比？〔补充〕**：设 pMOS 与 nMOS 宽度比为 $\beta = W_p/W_n$，在 $C_{\mathrm{load}}$ 中包含输入与自寄生电容（均正比于 $1+\beta$）。增大 $\beta$ 虽然减小了 $R_p \propto 1/\beta$，但同时增大了总电容 $C \propto (1+\beta)$，不仅拖慢了本级（特别是下降沿），还加重了前级负载。对 $t_{pdr}+t_{pdf}$ 求导可得最优 $\beta_{\mathrm{opt}} = \sqrt{R_{p0}/R_{n0}}$；当空穴/电子有效电阻比约为 $2.9$ 时，$\sqrt{2.9} \approx 1.70$，与仿真结果 `1.8:1` 高度吻合！

**代码小瑕疵（第 21 页）**：`.measure tpd param='(tpdr+tpdf)/2' goal=0` 中 `goal=0` 是冗余的，因为 `.tran` 仅指定 `RESULTS=diff`。

### Ref

- **原课件**：[Lecture Six，PDF 第 19–23 页](../Lecture_Six.pdf#page=22)。

## 5. 如何从 SPICE 仿真中提取逻辑努力 $g$ 与寄生延时 $p$？〔pp. 24–27〕

### 课件截图

![Lecture Six 第25页：延时对扇出 h 线性拟合提取 g 与 p](课件截图/Lecture_Six/page-25.png)

![Lecture Six 第26页：IBM 65 nm 工艺下多输入 NAND 门标定数据](课件截图/Lecture_Six/page-26.png)

### 中文解释

逻辑努力理论把门延时写成直线模型 $d = g h + p$（以 $\tau$ 为单位）。在 SPICE 中（第 24–25 页），用与 FO4 相同的 5 级测试台，把负载倍乘因子 `h` 从 1 扫到 8，测量平均延时 $d_{\mathrm{abs}}$ 对 $h$ 作图：

- 反相器拟合得 $d_{\mathrm{abs}} = 3.3 h + 3.8\text{ ps}$，于是定义工艺时间常数 **$\tau = 3.3\text{ ps}$**（斜率）；
- 对任意逻辑门（如 2 输入 NAND，拟合得 $d_{\mathrm{abs}} = 3.9 h + 8.9\text{ ps}$），将斜率和截距分别除以 $\tau$：
  - **逻辑努力 $g = 3.9 / 3.3 = 1.18$**（低于手算估计 $4/3=1.33$）；
  - **寄生延时 $p = 8.9 / 3.3 = 2.70$**（高于手算估计 $2.0$）。

第 26 页表明：串联输入越靠外（离输出越远，如 `A` 端），寄生延时越大（内部节点需要额外充放电）；而实测平均逻辑努力通常**优于**（小于）理想手算值（原因之一是速度饱和使串联晶体管电流衰减不如长沟道明显）。第 27 页汇总了从 $2\ \mu\text{m}$ 到 $65\text{ nm}$ 十代工艺的 $\tau$、FO4 延时与实测 $g, p$。

### 原理深入

**第 26 页表头笔误提醒**：第 4 列 `Falling Logical Effort` 符号误印为 `g_u`（与第 3 列 `Rising Logical Effort g_u` 重复），正确应为 **`g_d`**（与右侧 `p_u` / `p_d` 对应）。

**第 25–27 页数值核验**：
- 第 25 页：$3.9/3.3 \approx 1.1818 \to 1.18$，$8.9/3.3 \approx 2.697 \to 2.70$，$3.8/3.3 \approx 1.1515 \to 1.15$，完全自洽。
- 第 26 页 NAND2 `A` 端 $(1.40+1.12)/2 = 1.26$，$(2.46+2.48)/2 = 2.47$，与第 27 页 IBM 65 nm 列 `NAND2: g=1.26, p=2.47` 一致。

### Ref

- **原课件**：[Lecture Six，PDF 第 24–27 页](../Lecture_Six.pdf#page=25)。
- **勘误**：[07 第 4 节：表头 `g_u` 笔误](07_讲义勘误与易错点.md)。
- **配套**：[04 延时估计与逻辑努力方法](04_延时估计与逻辑努力方法.md)。
