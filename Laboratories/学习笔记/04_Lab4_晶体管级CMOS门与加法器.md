# 04 · Lab 4：晶体管级 CMOS 门与加法器

来源：[Laboratory_4.pdf](../Laboratory_4.pdf)（8 页）。

[返回目录](README.md)

---

## 1. 实验目标与 PDK 硬性要求

Lab 4 将 Lab 3 的行为级门电路替换为**课程 PDK 晶体管级 CMOS 实现**，完成层次化数字电路设计与瞬态仿真。

> [!IMPORTANT]
> **PDK 绑定要求**：创建库（如 `MES303_Lab2`）时必须 **Attach to an existing technology library**（绑定课程 PDK，例如 GPDK045），切勿选择 technology-independent 库，否则无法调用真实 NMOS/PMOS 器件与 Spectre 仿真模型。

---

## 2. 层次化电路搭建清单

| 层次 | 单元名称 | 实现方式与关键注意点 |
|---|---|---|
| **基础门** | `INV` | 1 个 PMOS 上拉 + 1 个 NMOS 下拉；PMOS 体端（Bulk）接 `VDD`，NMOS 体端接 `GND`；按 `q` 键设置 $W, L$ |
| **基础门** | `NAND2` | 2 个 PMOS 并联上拉 + 2 个 NMOS 串联下拉；注意串联 NMOS 宽长比通常需加倍以维持对称驱动 |
| **基础门** | `NOR2` | 2 个 PMOS 串联上拉 + 2 个 NMOS 并联下拉；串联 PMOS 需相应加宽 |
| **组合门** | `AND2`, `OR2` | 层次化复用：`AND2` = `NAND2 + INV`；`OR2` = `NOR2 + INV` |
| **组合门** | `XOR2` | 可采用静态互补 CMOS 或门级复用结构，完成真值表验证 |
| **算术单元** | `HALF_ADDER` | `SUM = A ^ B`，`COUT = A & B` |
| **算术单元** | `FULL_ADDER` | $\mathrm{SUM} = A \oplus B \oplus C_{\mathrm{in}}$，$\mathrm{COUT} = AB + C_{\mathrm{in}}(A \oplus B)$（可由两个半加器 + 一个 `OR2` 组成） |

---

## 3. 仿真与检查要点

1. **显式电源与全局网络**：检查 `VDD` 与 `GND` 引脚/全局网络（如 `vdd!`/`gnd!`）在所有子单元与 `TB_HALF_ADDER`、`TB_FULL_ADDER` 中的连接方式是否一致。
2. **输入激励覆盖**：对 `FULL_ADDER`（3 输入 $A, B, C_{\mathrm{in}}$），瞬态仿真激励需覆盖全部 $2^3 = 8$ 种输入组合，验证 `SUM` 与 `COUT` 电平完整摆幅（无阈值电压损失或悬空中间态）。
3. **保存规范**：每次修改原理图或 Symbol 后必须执行 **Check and Save**，若出现浮空节点（Floating net）或未连接引脚警告必须立即排查。

---

## 4. 常见易错点（Pitfalls）

1. **体端（Bulk）悬空或接反**：PMOS 衬底/阱未接 `VDD` 或 NMOS 衬底未接 `GND` 会导致衬底偏置效应甚至仿真收敛失败。
2. **串联晶体管未适当加大宽度**：`NOR2` 中两个 PMOS 串联且空穴迁移率较低，若保持最小宽度，上升时间 $t_r$ 和 $t_{pLH}$ 会显著恶化。
3. **修改子单元后未更新上层 Symbol**：若更改了 `INV` 或 `NAND2` 的引脚名称，必须重新检查并保存上层原理图与 Testbench。

---

## Ref

- **原实验指导书**：[Laboratory_4.pdf](../Laboratory_4.pdf#page=1)
- **理论对应**：[Week Three L11 静态 CMOS 组合逻辑](../../Week_Three/Lecture_Eleven.pdf) · [Week Five L19 加法器](../../Week_Five/Lecture_Nineteen.pdf)
- **后续衔接**：[Lab 5 PVT 与蒙特卡洛分析](05_Lab5_PVT工艺角与蒙特卡洛分析.md)
