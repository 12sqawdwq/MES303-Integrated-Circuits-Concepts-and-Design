# MES303TC · 实验学习笔记目录（Lab 1–8）

来源：[Laboratory_1.pdf](../Laboratory_1.pdf) – [Laboratory_8.pdf](../Laboratory_8.pdf) · MATLAB 参考脚本：[`Codes/`](../Codes/)。

[返回仓库首页](../../README.md)

> **声明**：本目录为 8 份实验指导书的中文学习笔记、工程要点梳理与常见问题排查指南，**不是可直接提交的实验报告**。文中未出现在原 PDF 的推导与示例参数均标注〔补充〕；`Codes/` 中的 MATLAB 脚本为基于讲义公式的学习参考实现，使用前请替换为教师指定的工艺与器件参数。

---

## 1. 实验主线与文件导航

全套 8 次实验构成一条完整的数字集成电路设计进阶路线：**MATLAB 器件/电路建模（Lab 1–2） → Cadence Virtuoso 行为级建模（Lab 3） → 晶体管级原理图（Lab 4） → PVT 与蒙特卡洛鲁棒性验证（Lab 5） → 物理版图与 DRC/LVS（Lab 6） → 寄生提取与后仿真（Lab 7） → 4 位行波进位加法器全流程集成与优化（Lab 8）**。

| 序号 | 笔记文件 | 对应 PDF | 核心工具与主题 |
|---|---|---|---|
| 1 | [01_Lab1_MATLAB器件与反相器瞬态建模.md](01_Lab1_MATLAB器件与反相器瞬态建模.md) | [Laboratory_1.pdf](../Laboratory_1.pdf)（8 页） | MATLAB 理想/非理想 nMOS & pMOS $I\text{–}V$ 曲线、$t_f$ 扫描、`ode45` 反相器瞬态 |
| 2 | [02_Lab2_MATLAB延时逻辑努力功耗与互连.md](02_Lab2_MATLAB延时逻辑努力功耗与互连.md) | [Laboratory_2.pdf](../Laboratory_2.pdf)（7 页） | 有效电阻 $RC$ 延时、逻辑努力 $d=gh+p$、开关功耗 $P_{\mathrm{sw}}$、Elmore 线延时与串扰 |
| 3 | [03_Lab3_Virtuoso行为级逻辑与半加器仿真.md](03_Lab3_Virtuoso行为级逻辑与半加器仿真.md) | [Laboratory_3.pdf](../Laboratory_3.pdf)（9 页） | Cadence Library Manager、Verilog-A 行为级门电路、Symbol 生成、半加器与 Testbench |
| 4 | [04_Lab4_晶体管级CMOS门与加法器.md](04_Lab4_晶体管级CMOS门与加法器.md) | [Laboratory_4.pdf](../Laboratory_4.pdf)（8 页） | 课程 PDK 晶体管级 `INV` / `NAND2` / `NOR2` / `AND2` / `OR2` / `XOR2`、半加器与全加器 |
| 5 | [05_Lab5_PVT工艺角与蒙特卡洛分析.md](05_Lab5_PVT工艺角与蒙特卡洛分析.md) | [Laboratory_5.pdf](../Laboratory_5.pdf)（7 页） | 固定负载与变量化激励、标称基准、PVT 工艺角（SS/TT/FF/SF/FS）、Monte Carlo 失配 |
| 6 | [06_Lab6_版图设计与DRC_LVS验证.md](06_Lab6_版图设计与DRC_LVS验证.md) | [Laboratory_6.pdf](../Laboratory_6.pdf)（5 页） | 统一电源轨与阱接触、`INV`/`NAND2`/`NOR2`/`XOR2`/`XNOR2`/`FULL_ADDER` 版图、DRC 与 LVS |
| 7 | [07_Lab7_寄生参数提取与后仿真.md](07_Lab7_寄生参数提取与后仿真.md) | [Laboratory_7.pdf](../Laboratory_7.pdf)（7 页） | PEX 寄生参数提取、Config 视图切换、`Schematic vs. Post-Layout` 延时/功耗对比 |
| 8 | [08_Lab8_4位行波进位加法器设计与后仿优化.md](08_Lab8_4位行波进位加法器设计与后仿优化.md) | [Laboratory_8.pdf](../Laboratory_8.pdf)（11 页） | 4 位 RCA 的 Verilog RTL → 原理图 → PVT/MC → 版图 → DRC/LVS/PEX → 后仿与瓶颈优化 |

---

## 2. 实验通关自查清单（Checklist）

- [ ] **Lab 1–2**：理解元素级运算（`.*`, `./`, `.^`）与 SI 单位换算，能独立解释 `t_pd` 的寄生电容下限、逻辑努力最优级数、$V_{DD}^2$ 功耗关系与互连线 $L^2$ 延时趋势。
- [ ] **Lab 3**：掌握 Virtuoso 的 `Library / Cell / Cellview` 层次、Verilog-A 语法检查（Check & Save）与 Symbol 引脚一致性。
- [ ] **Lab 4**：严格区分 PDK 器件与理想库；完成从基础门到 `HALF_ADDER`、`FULL_ADDER` 的层次化原理图与瞬态波形验证。
- [ ] **Lab 5**：在所有仿真中使用**一致的输出负载电容与输入斜率**，能区分工艺角（Corner，全局偏移）与蒙特卡洛（Monte Carlo，随机波动/失配）。
- [ ] **Lab 6**：保持原始原理图只读不改；所有单元达到 **0 DRC** 与 **LVS Clean**，尤其注意体端（Bulk/Tap）连接与引脚文本标签。
- [ ] **Lab 7**：确保提取的是 Lab 6 最终通过验证的版图版本，在同一 Testbench 与负载下对比前/后仿真，量化 RC 寄生引起的延时退化。
- [ ] **Lab 8**：保持 Verilog RTL、原理图与版图三者端口定义与逻辑功能严格一致；定位 4 位 RCA 的进位链（Carry Chain）关键路径并提出可量化的优化方案。

---

## Ref

- **实验讲义原件**：[Lab 1](../Laboratory_1.pdf) · [Lab 2](../Laboratory_2.pdf) · [Lab 3](../Laboratory_3.pdf) · [Lab 4](../Laboratory_4.pdf) · [Lab 5](../Laboratory_5.pdf) · [Lab 6](../Laboratory_6.pdf) · [Lab 7](../Laboratory_7.pdf) · [Lab 8](../Laboratory_8.pdf)
- **MATLAB 参考脚本**：[`Laboratories/Codes/`](../Codes/README.md)
- **关联课程作业**：[Assignment 2 学习指南](../../Assignment/README.md)
