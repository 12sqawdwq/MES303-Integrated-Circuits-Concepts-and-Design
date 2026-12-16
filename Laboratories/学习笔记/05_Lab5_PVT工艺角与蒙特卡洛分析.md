# 05 · Lab 5：PVT 工艺角与蒙特卡洛分析

来源：[Laboratory_5.pdf](../Laboratory_5.pdf)（7 页）。

[返回目录](README.md)

---

## 1. 实验目标与前后衔接

Lab 5 在已验证的 Lab 4 `FULL_ADDER`（及 `INV`）基础上，引入 **PVT（Process–Voltage–Temperature）工艺角** 与 **Monte Carlo（蒙特卡洛）随机失配/波动分析**，评估实际制造与工作环境波动对延时、功耗及直流特性的影响。

> [!NOTE]
> 复制 Lab 4 单元到新库时，务必勾选更新引用或保持原始 Lab 4 库只读不改，避免未验证的改动污染前置实验成果。

---

## 2. 实验核心步骤

### 2.1 统一测试基准（Part A–B）

1. **固定输出负载**：在 `TB_FULL_ADDER` 的 `SUM` 与 `COUT` 节点分别接上**固定负载电容**（使用课程 PDK 电容或理想电容，所有对比仿真必须保持负载一致）。
2. **变量化设计参数**：将电源电压 `VDD`、温度 `temp`、输入过渡时间等设为 ADE 设计变量，便于 Corner 扫描。
3. **建立标称基准（Nominal Reference）**：先在典型工艺角（`TT`）、标称 $V_{DD}$ 与室温（如 $27\,^\circ\text{C}$）下运行瞬态仿真，记录 `SUM` 与 `COUT` 的 $t_{pHL}, t_{pLH}, t_r, t_f$（50% 延时与 20%/80% 或 10%/90% 边沿时间）作为后续比较基线。

### 2.2 PVT 工艺角仿真（Part C）

- **P（Process）**：选择 PDK 支持的模型分段（Section），典型组合为 `TT`（Typical-Typical）、`FF`（Fast-Fast）、`SS`（Slow-Slow）、`SF`（Slow-nMOS / Fast-pMOS）、`FS`（Fast-nMOS / Slow-pMOS）。
- **V（Voltage）**：在标称电源上下波动（如 $\pm 10\%$，须在 PDK 合法电压范围内）。
- **T（Temperature）**：覆盖低温、常温、高温（例如 $-40\,^\circ\text{C}, 27\,^\circ\text{C}, 125\,^\circ\text{C}$ 或课程指定范围）。
- **最坏情况直觉**：通常 **SS + 低压 + 高温** 给出最慢延时（Worst-case Speed），**FF + 高压 + 低温** 给出最大漏电/最快开关与潜在保持时间（Hold）风险；**SF / FS** 偏斜角最易暴露开关阈值 $V_M$ 偏移（可通过 Part E1 反相器 DC VTC 曲线验证）。

### 2.3 Monte Carlo 仿真（Part D）

- 确认 PDK 模型支持统计波动（`mc` / `stat` 模型段），在 ADE Explorer / Assembler 中选择 **Process + Mismatch**（或按课程要求分别观测全局工艺偏差与局部器件失配）。
- 设置样本数（如 $N = 100\text{–}200$ 次以上以获得稳定的均值 $\mu$ 与标准差 $\sigma$），统计延时分布直方图并计算 $3\sigma$ 裕量。

---

## 3. 常见易错点（Pitfalls）

1. **未加固定负载电容**：输出端空载时延时对寄生极度敏感且不反映真实带载能力，PVT 对比失去工程意义。
2. **混淆 Corner 与 Monte Carlo**：Corner 分析假设同一芯片上所有器件向同一极值漂移（反映全局片间/批次极端边界），而 Monte Carlo 中的 Mismatch 反映同一芯片内相邻器件的随机微观差异（决定差分对称性与良率）。
3. **选错跳变沿测量延时**：测量全加器延时时，务必明确是哪一组输入变化（如 $C_{\mathrm{in}}$ 跳变引起 `COUT` 进位传递）触发了目标输出跳变，并统一 50% 阈值表达式（如 `VDD/2` 随 `VDD` 变量同步变化，切勿写死常数 `0.5`）。

---

## Ref

- **原实验指导书**：[Laboratory_5.pdf](../Laboratory_5.pdf#page=1)
- **前置实验**：[Lab 4 晶体管级 CMOS 门与加法器](04_Lab4_晶体管级CMOS门与加法器.md)
- **理论对应**：[Week Two L6–L7 SPICE 与直流/瞬态](../../Week_Two/学习笔记/README.md)
