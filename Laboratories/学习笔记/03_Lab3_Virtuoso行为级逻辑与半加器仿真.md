# 03 · Lab 3：Virtuoso 行为级逻辑与半加器仿真

来源：[Laboratory_3.pdf](../Laboratory_3.pdf)（9 页）。

[返回目录](README.md)

---

## 1. 实验目标与设计流

Lab 3 是进入 **Cadence Virtuoso** 的入门实验，不涉及具体晶体管和工艺库（可使用 technology-independent 库），重点掌握：

$$\text{创建 Library} \longrightarrow \text{编写 Verilog-A 门电路} \longrightarrow \text{生成 Symbol} \longrightarrow \text{搭建半加器} \longrightarrow \text{Testbench 瞬态仿真}$$

### 三个核心概念（Part A2）

| 术语 | 含义 | 示例 |
|---|---|---|
| **Library** | 存放一组相关设计单元的容器 | `MES303_Lab1`（或课程指定库名） |
| **Cell** | 某个具体电路模块 | `INV`, `AND2`, `XOR2`, `HALF_ADDER` |
| **Cellview** | 同一模块的不同抽象视图 | `veriloga`（行为描述）、`symbol`（符号）、`schematic`（原理图） |

---

## 2. 关键操作步骤与电路模块

1. **Part A–C：Verilog-A 反相器与 Symbol 生成**：
   - 新建 `INV` 的 `veriloga` 视图，编写理想高低电平切换与有限上升/下降斜率（`transition()` 函数），点击 **Check and Save** 确认无语法错误。
   - 通过 `Create > Cellview > From Cellview` 生成 `symbol` 视图，核对输入/输出引脚方向与名称。
2. **Part D–F：扩展基础门库**：
   - 依次完成 `AND2`、`XOR2`（以及可选的 `OR2`、`NAND2`、`NOR2`）的 Verilog-A 行为模型与 Symbol，并做真值表功能自检。
3. **Part G–I：半加器（Half Adder）与 Testbench**：
   - 使用例化后的 `XOR2` 与 `AND2` 搭建 `HALF_ADDER/schematic`：
     $$\mathrm{SUM} = A \oplus B, \qquad \mathrm{COUT} = A \cdot B$$
   - 新建 `TB_HALF_ADDER/schematic`，添加激励源（如 `vpulse` 遍历 $AB = 00, 01, 10, 11$ 四种输入组合），在 ADE L / ADE Explorer 中运行 **Transient（瞬态）仿真**，验证 4 组真值表输出。
4. **Part J（可选扩展）**：使用两个半加器与一个或门搭建 1 位全加器（Full Adder）。

---

## 3. 常见易错点（Pitfalls）

1. **未做 Check and Save 就生成 Symbol 或仿真**：Verilog-A 修改后必须执行 Check and Save，否则网表仍是旧版本或直接报错。
2. **Symbol 引脚名与 Verilog-A 端口不一致**：`module` 声明中的端口大小写（如 `A`, `B`, `Y`）必须与 Symbol 完全匹配。
3. **激励脉冲周期重叠或边沿过陡**：`vpulse` 激励两个输入信号时，建议将 `B` 的周期设为 `A` 的一半（或分别设置不同脉宽），使仿真窗口内清晰覆盖 `00, 01, 10, 11` 全部四种状态，避免同时跳变导致误判。
4. **注意模型边界**：Lab 3 为行为级模型（理想电压与固定过渡时间），**不能**反映真实晶体管驱动能力、PVT 漂移或寄生效应（这些从 Lab 4 开始引入）。

---

## Ref

- **原实验指导书**：[Laboratory_3.pdf](../Laboratory_3.pdf#page=1)
- **后续衔接**：[Lab 4 晶体管级 CMOS 门与加法器](04_Lab4_晶体管级CMOS门与加法器.md)
