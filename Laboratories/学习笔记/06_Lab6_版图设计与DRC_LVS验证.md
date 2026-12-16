# 06 · Lab 6：版图设计与 DRC/LVS 验证

来源：[Laboratory_6.pdf](../Laboratory_6.pdf)（5 页）。

[返回目录](README.md)

---

## 1. 实验目标与基本原则

Lab 6 完成从原理图到物理版图（Layout）的跨越，覆盖 `INV`、`NAND2`、`NOR2`、`XOR2`、`XNOR2` 与 `FULL_ADDER` 的版图绘制及 **DRC（Design Rule Check）** 与 **LVS（Layout Versus Schematic）** 验证。

> [!IMPORTANT]
> **原理图保护原则**：绘制版图期间**严禁擅自修改参考原理图**，更不可用版图提取结果覆盖原始 `schematic` 视图；两者必须作为独立视图接受 LVS 比对。

---

## 2. 标准单元版图规划与实施（Part A–C）

1. **标准单元高度与电源轨对齐**：
   - 预先规划统一的单元高度（Cell Height）与顶部 `VDD`、底部 `GND` 横向金属电源轨（通常使用 M1），使后续 `FULL_ADDER` 拼接时所有子单元电源轨无缝对接。
   - **N-Well 与衬底接触（Tap）**：PMOS 放置在 N-Well 内，N-Well 必须通过 N+ 注入接触连至 `VDD`；NMOS 所在 P-Sub 必须通过 P+ 注入接触连至 `GND`，防止闩锁效应（Latch-up）与 LVS 软连接报错。
2. **由简入繁绘制**：
   - **Part B**：`INV` → `NAND2`、`NOR2`（利用共享扩散区/有源区减少面积与寄生电容，串联管共用中间扩散节点）。
   - **Part C**：`XOR2`、`XNOR2` → 层次化例化搭建 `FULL_ADDER` 顶层版图，使用高层金属（如 M2/M3）完成子单元间信号互连并打通孔（Via）。
3. **引脚（Pin）与文本标签**：
   - 每个对外端口（如 `A`, `B`, `CIN`, `SUM`, `COUT`, `VDD`, `GND`）必须在对应金属层上放置 **Pin 图形与 Label**，且名称、大小写与原理图完全一致。

---

## 3. DRC 与 LVS 常见报错排查（Part D–E）

| 验证工具 | 常见报错类型 | 排查与修正方法 |
|---|---|---|
| **DRC** | 最小间距（Spacing）/ 最小宽度（Width）违规 | 放大高亮坐标，检查 Metal、Poly、Diffusion 或 Via 包围（Enclosure）规则 |
| **DRC** | N-Well 间距或密度/未闭合 | 合并相邻同电位 N-Well，或满足不同电位 N-Well 最小间距 |
| **LVS** | Pin / Net 不匹配（Missing Pin / Short） | 检查版图 Label 层属性（`pin` vs `drawing`）是否符合 PDK 规则；排查金属跨线误短接 |
| **LVS** | 器件尺寸 $W/L$ 或并联指数 $m$ 不一致 | 核对版图器件参数与原理图是否完全相同（如多指 Finger 拆分后总宽 $W_{\mathrm{total}} = N_f \cdot W_f$） |
| **LVS** | 体端（Bulk）连接错误 | 检查是否有未接 `VDD` 的 N-Well 或浮空衬底 |

---

## Ref

- **原实验指导书**：[Laboratory_6.pdf](../Laboratory_6.pdf#page=1)
- **理论对应**：[Week One L3 电路与版图、Latch-up](../../Week_One/学习笔记/README.md)
- **后续衔接**：[Lab 7 寄生参数提取与后仿真](07_Lab7_寄生参数提取与后仿真.md)
