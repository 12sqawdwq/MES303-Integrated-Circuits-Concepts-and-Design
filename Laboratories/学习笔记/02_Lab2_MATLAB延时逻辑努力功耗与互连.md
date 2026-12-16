# 02 · Lab 2：MATLAB 延时、逻辑努力、功耗与互连

来源：[Laboratory_2.pdf](../Laboratory_2.pdf)（7 页）· 参考脚本：[`lab2_delay_power_interconnect.m`](../Codes/lab2_delay_power_interconnect.m)。

[返回目录](README.md)

---

## 1. 实验目标与四项建模任务

Lab 2 将分析重心从单个晶体管提升到**门级延时、多级路径优化、动态功耗与长互连线效应**。所有数值计算均使用 SI 基本单位（$\Omega, \text{F}, \text{V}, \text{Hz}, \text{s}$），仅在作图与报告时换算为 $\text{ps}, \text{ns}, \text{fF}, \mu\text{W}$。

| 题目 | 主题 | 给定参数与核心结论（〔核验〕已用 Python 复算） |
|---|---|---|
| **Q1** | $RC$ 延时与晶体管尺寸缩放 | $R_{\mathrm{unit}}=10\text{ k}\Omega$，$C_{\mathrm{external}}=10\text{ fF}$，$C_{\mathrm{unit}}=0.5\text{ fF}$，$W\in[1,20]$；含自寄生时在 $W=20$ 处 $t_{pd2}=10\text{ ps}$，渐近下限 $R_{\mathrm{unit}}C_{\mathrm{unit}}=5\text{ ps}$ |
| **Q2** | 逻辑努力与多级路径 | $d = gh + p$；路径 $F=64, P=N$ 时，整数级数 $N=1..8$ 中 **$N=3$ 最优**（$D_{\min}=15\tau$，单级努力 $f=4$）；$N=4$ 时 $D=15.31\tau$ |
| **Q3** | CMOS 动态开关功耗 | $C_L=150\text{ fF}, V_{DD}=1.0\text{ V}, f=1\text{ GHz}$ 时，$\alpha=1, 0.5, 0.1$ 对应 $P_{\mathrm{sw}} = 150, 75, 15\ \mu\text{W}$；扫 $V_{DD}\in[0.5,1.2]\text{ V}$（$\alpha=0.1$）得 $3.75\text{–}21.60\ \mu\text{W}$ |
| **Q4** | 互连线 $RC$ 与串扰 | $R_{\mathrm{wire}}=100\ \Omega/\text{mm}\cdot L$，$C_{\mathrm{wire}}=0.2\text{ pF}/\text{mm}\cdot L$，$R_{\mathrm{driver}}=1\text{ k}\Omega$，$L\in[0.1,10]\text{ mm}$；$L=10\text{ mm}$ 时 $t_{\mathrm{driver}}=2.0\text{ ns}$、$t_{\mathrm{wire}}=3.0\text{ ns}$ |

---

## 2. 关键公式与物理辨析

### 2.1 自寄生电容引入的延时下限（Q1）

$$t_{pd2}(W) = \frac{R_{\mathrm{unit}}}{W}(C_{\mathrm{external}} + C_{\mathrm{unit}} W) = \frac{R_{\mathrm{unit}} C_{\mathrm{external}}}{W} + R_{\mathrm{unit}} C_{\mathrm{unit}}$$

- 随着无量纲宽度因子 $W$ 增大，驱动电阻下降带来的收益呈边际递减；当 $W \to \infty$ 时，延时趋近于非零常数 $R_{\mathrm{unit}} C_{\mathrm{unit}} = 5\text{ ps}$。因此该一阶模型单调递减，**不存在**有限无约束最优宽度，实际设计受限于面积与功耗。
- 注意讲义采用 $t_{pd} \approx RC_L$ 有效电阻约定（而非阶跃 50% 点的 $\ln(2)RC_L \approx 0.69RC_L$）。

### 2.2 逻辑努力与多级最优级数（Q2）

- 归一化路径总延时：$D(N) = N F^{1/N} + P$（题目假设每级寄生延时 $p=1$，故 $P=N$）。
- Q2(c) 要求汇总反相器、NAND2、NAND3、NOR2、NOR3 的逻辑努力 $g$ 与寄生延时 $p$（在参考反相器标准尺寸约定下，$g_{\mathrm{inv}}=1, p_{\mathrm{inv}}=1$；串联管增多会增大等效电阻或输入电容，使 $g$ 与 $p$ 均增大）。

### 2.3 活动因子 $\alpha$ 的因子 2 约定（Q3）

- 讲义明确定义 $\alpha$ 为**每个参考时钟周期内输出发生 $0 \to 1$ 充电跳变的平均次数**：
  - 时钟节点每周期完成一次 $0 \to 1 \to 0$，故 $\alpha = 1$；
  - 数据节点若每周期翻转一次（交替 $0 \to 1$ 与 $1 \to 0$），平均每两个周期才充电一次，故 $\alpha = 0.5$。
- Q3(b) 固定 $f=1\text{ GHz}$ 扫 $V_{DD}\in[0.5,1.2]\text{ V}$ 仅体现 $P_{\mathrm{sw}} \propto V_{DD}^2$ 的数学关系，并不意味着电路在 $0.5\text{ V}$ 下仍能以 $1\text{ GHz}$ 正常工作。

### 2.4 互连线 Elmore 延时与 Miller 串扰（Q4）

$$t_{\mathrm{driver}} \approx R_{\mathrm{driver}} C_{\mathrm{wire}}, \qquad t_{\mathrm{wire}} \approx \left(R_{\mathrm{driver}} + \frac{R_{\mathrm{wire}}}{2}\right) C_{\mathrm{wire}} = R_{\mathrm{driver}} c L + \frac{1}{2} r c L^2$$

- 驱动器项随线长 $L$ **线性**增长，分布式线电阻项随 $L^2$ **二次方**增长。线电阻项超过驱动器项的临界长度为 $\frac{R_{\mathrm{wire}}}{2} > R_{\mathrm{driver}} \implies 50 L > 1000 \implies L > 20\text{ mm}$；因此在 $L \in [0.1, 10]\text{ mm}$ 扫描区间内，线性项仍占主导，但到 $L=10\text{ mm}$ 时二次项已达到线性项的一半（$1\text{ ns}$ vs. $2\text{ ns}$）。
- **串扰 Miller 因子**：相邻线静止时 $M=1$，同向等斜率跳变时 $M=0$，反向等斜率跳变时 $M=2$，$C_{\mathrm{coupling,eff}} = M C_c$。当受害线本身静止（Quiet Victim）时，攻击线跳变会通过 $C_c$ 注入电荷形成毛刺噪声（Glitch），静态 Miller 因子无法直接预测噪声脉冲幅度与脉宽。

---

## Ref

- **原实验指导书**：[Laboratory_2.pdf](../Laboratory_2.pdf#page=1)
- **参考脚本**：[`lab2_delay_power_interconnect.m`](../Codes/lab2_delay_power_interconnect.m)
- **理论对应**：[Week Two L8 延时与逻辑努力](../../Week_Two/学习笔记/README.md) · [Week Three L9–L10 功耗与互连](../../Week_Three/Lecture_Nine.pdf)
