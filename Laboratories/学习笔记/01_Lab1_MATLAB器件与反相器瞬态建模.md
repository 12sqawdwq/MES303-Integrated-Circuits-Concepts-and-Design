# 01 · Lab 1：MATLAB 器件与反相器瞬态建模

来源：[Laboratory_1.pdf](../Laboratory_1.pdf)（8 页）· 参考脚本：[`lab1_mosfet_and_inverter.m`](../Codes/lab1_mosfet_and_inverter.m)。

[返回目录](README.md)

---

## 1. 实验目标与核心流程

Lab 1 将讲义中的 MOSFET 电流方程与 CMOS 电容充放电方程转化为 MATLAB 数值仿真，建立从**器件 $I\text{–}V$ 特性**到**反相器瞬态开关速度**的直觉。

| 题目 | 任务 | 核心方程 / MATLAB 工具 |
|---|---|---|
| **Q1** | 理想长沟道 nMOS $I_D\text{–}V_{DS}$ 曲线（$V_{DD}=1.0\text{ V}$，$V_{GS}=0.4, 0.6, 0.8, 1.0\text{ V}$） | 截止/线性/饱和分段方程；`linspace`, `hold on` |
| **Q2** | 非理想 nMOS 与理想曲线对比 | 沟道长度调制（$\lambda$）、迁移率退化、速度饱和 |
| **Q3** | pMOS $\vert I_D\vert\text{–}V_{SD}$ 曲线与 nMOS 对比 | $V_{SG}, V_{SD}$ 约定；电子与空穴迁移率差异及 $W_p/W_n$ 尺寸比 |
| **Q4** | 反相器下降时间参数单变量扫描 | $t_f \approx C_L \Delta V / I_{Dn}$，$\Delta V = 0.6V_{DD}$，$C_L = C_{\mathrm{internal}} + C_{\mathrm{wire}} + n C_{\mathrm{in}}$ |
| **Q5** | 基于 MOSFET 方程的 CMOS 反相器瞬态 ODE 仿真 | $C_L \frac{dV_{\mathrm{out}}}{dt} = I_{Dp} - I_{Dn}$，`ode45`，提取 $t_{pdf}$ 与 $t_f$ |

---

## 2. 关键公式与参数要点

### 2.1 理想长沟道 nMOS（Q1）

设 $\beta_n = \mu_n C_{\mathrm{ox}} \frac{W_n}{L_n}$：
- **截止区**（$V_{GS} \le V_{TN}$）：$I_D = 0$
- **线性/三极管区**（$V_{GS} > V_{TN},\; V_{DS} < V_{GS}-V_{TN}$）：$I_D = \beta_n \left[(V_{GS}-V_{TN})V_{DS} - \frac{V_{DS}^2}{2}\right]$
- **饱和区**（$V_{DS} \ge V_{GS}-V_{TN}$）：$I_D = \frac{1}{2}\beta_n (V_{GS}-V_{TN})^2$

### 2.2 非理想效应物理意义（Q2）

- **沟道长度调制（CLM）**：饱和区加入 $(1+\lambda V_{DS})$ 项，使 $I_D$ 随 $V_{DS}$ 略微上升（有限输出电阻 $r_o$）。
- **迁移率退化（Mobility Degradation）**：强垂直栅极电场下表面散射增强，有效迁移率随 $V_{GS}-V_{TN}$ 增大而下降，导致电流低于理想平方律预测。
- **速度饱和（Velocity Saturation）**：短沟道强横向电场下，载流子漂移速度达到上限 $v_{\mathrm{sat}}$，使饱和区电流与 $(V_{GS}-V_{TN})$ 近似呈线性而非平方关系，且提前进入饱和。

### 2.3 开关速度与瞬态 ODE（Q4–Q5）

- **80%–20% 下降时间近似**：$\Delta V = 0.8V_{DD} - 0.2V_{DD} = 0.6V_{DD}$，$t_f \approx \frac{C_L \cdot 0.6V_{DD}}{I_{Dn}}$。增大 $W_n$ 提高 $I_{Dn}$ 从而减小 $t_f$；增大 $L_n$、$C_L$ 或扇出 $n$ 均会增大 $t_f$。
- **Q5 给定尺寸**：$\frac{W_p}{L_p} = \frac{8}{2}$，$\frac{W_n}{L_n} = \frac{4}{2}$，$V_{DD}=1.0\text{ V}$，阶跃时间 $t_{\mathrm{step}} = 25\text{ ps}$，初始条件 $V_{\mathrm{out}}(0) = V_{DD}$。
- **延时与下降时间定义**：
  $$t_{pdf} = t(V_{\mathrm{out}} = 0.5V_{DD}) - t(V_{\mathrm{in}} = 0.5V_{DD}), \qquad t_f = t(V_{\mathrm{out}} = 0.2V_{DD}) - t(V_{\mathrm{out}} = 0.8V_{DD})$$

---

## 3. 常见易错点（Pitfalls）

1. **向量逐点运算符遗漏**：MATLAB 中对向量做平方、乘除必须使用 `.^`、`.*`、`./`，否则会报错或触发矩阵乘法。
2. **pMOS 电压极性混淆**：Q3/Q5 明确采用正值定义 $V_{SG} = V_{DD} - V_{\mathrm{in}}$、$V_{SD} = V_{DD} - V_{\mathrm{out}}$，并与 $\vert V_{TP}\vert$ 比较；切勿把负的 $V_{GS}$ 直接代入 nMOS 公式。
3. **Q5 波形缺少过冲/下冲（Overshoot/Undershoot）**：讲义第 8 页明确提示，仅含 $I_D + C_L$ 的一阶模型**不会**复现参考波形中的输入耦合过冲（需栅漏交叠电容 $C_{gd}$ 等寄生电容才能产生），属于正常模型差异。
4. **未替换教师指定参数**：`Codes/lab1_mosfet_and_inverter.m` 中使用示例参数，提交实验时须改为教师给定的 $V_T, \mu C_{\mathrm{ox}}, C_L$ 等数值。

---

## Ref

- **原实验指导书**：[Laboratory_1.pdf](../Laboratory_1.pdf#page=1)
- **参考脚本**：[`lab1_mosfet_and_inverter.m`](../Codes/lab1_mosfet_and_inverter.m)
- **理论对应**：[Week One L4 CMOS 晶体管理论](../../Week_One/学习笔记/README.md) · [Week Two L5/L7 非理想效应与瞬态响应](../../Week_Two/学习笔记/README.md)
