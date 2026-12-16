# Laboratories/Codes · Lab 1–2 MATLAB 参考脚本说明

来源：[Laboratory_1.pdf](../Laboratory_1.pdf) · [Laboratory_2.pdf](../Laboratory_2.pdf)。

[返回实验学习笔记目录](../学习笔记/README.md)

> **声明**：原实验讲义 `Laboratory_1.pdf` 与 `Laboratory_2.pdf` 仅提供局部代码提示与未填空的规划模板（`...`），且要求使用**教师指定的器件参数**。以下 `.m` 脚本为根据实验讲义公式整理的**学习参考实现**（采用典型示例参数以便直接运行出图），**并非官方标准答案**；提交实验前请务必将器件参数（$V_{DD}, V_{TN}, V_{TP}, \mu_n C_{ox}, \mu_p C_{ox}, \lambda, E_c, C_L$ 等）替换为课程实际要求的值，并独立完成分析与作图。

| 文件 | 对应实验 | 覆盖内容 |
|---|---|---|
| [`lab1_mosfet_and_inverter.m`](lab1_mosfet_and_inverter.m) | Lab 1 (Q1–Q5) | 理想 nMOS $I_D\text{–}V_{DS}$、非理想效应（沟道长度调制/迁移率退化/速度饱和）、pMOS 对比、$t_f$ 参数扫描、`ode45` 反相器瞬态仿真 |
| [`lab2_delay_power_interconnect.m`](lab2_delay_power_interconnect.m) | Lab 2 (Q1–Q4) | 固定负载与含寄生电容的 $RC$ 延时扫描、逻辑努力 $d=gh+p$ 与最优级数 $N$、动态开关功耗 $P_{\mathrm{sw}}$、Elmore 互连线延时 |
