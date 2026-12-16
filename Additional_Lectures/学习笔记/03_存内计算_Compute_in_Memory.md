# 03 · 存内计算（Compute-in-Memory, CIM）

来源：[Additional_Lecture_4_Compute_in_Memory.pdf](../Additional_Lecture_4_Compute_in_Memory.pdf)（257 页，Onur Mutlu，DAC 2020 Tutorial）。

[返回目录](README.md)

---

## 1. 为什么现代计算被“数据搬运”卡住脖子？〔pp. 2, 111〕

### 课件截图

![Additional Lecture 4 第2页：计算正被数据搬运所瓶颈](课件截图/CIM/page-002.png)

*Onur Mutlu 在 DAC 2020 教程开篇的核心论断：现代以计算为中心的体系结构正受制于数据搬运的能耗与延时。*

### 中文解释

传统的冯·诺依曼架构要求将海量数据从主存（DRAM）通过高功耗、窄带宽的片外总线搬运到 CPU/GPU 运算单元，算完后再写回内存。对于 AI、机器学习、基因组学、图计算等数据密集型负载，**数据搬运（Data Movement）而非算术运算本身**成了性能与能耗的主要瓶颈。第 111 页报告了 Google 典型移动终端工作负载的实测结论：高达 **62.7% 的系统总能耗**消耗在数据搬运上。

### 原理深入

- 〔补充〕结合 [Week Four L14–L15 存储器](../../Week_Four/学习笔记/README.md) 可理解：单次片外 DRAM 访问能耗比一次 64 位浮点加/乘高出两个数量级以上。因此“以数据为中心（Data-centric）”的架构演进方向是将计算推向数据所在之处（Processing-in-Memory, PIM / CIM）。

### Ref

- **原课件**：[Additional_Lecture_4_Compute_in_Memory.pdf，第 2–10 页](../Additional_Lecture_4_Compute_in_Memory.pdf#page=2)、[第 111 页](../Additional_Lecture_4_Compute_in_Memory.pdf#page=111)。

---

## 2. 两条存内计算路线：微改内存阵列 vs. 3D 堆叠近存处理〔pp. 72–150〕

### 课件截图

![Additional Lecture 4 第76页：RowClone 实现 DRAM 内部行拷贝](课件截图/CIM/page-076.png)

*RowClone 仅通过背靠背激活同一子阵列内的源行与目的行，即可在 DRAM 内部完成整行（4 KB）数据拷贝，无需经过片外总线。*

### 中文解释

教程系统介绍了实现 PIM/CIM 的两大硬件路径：

1. **路线一：最小化改动现有内存阵列（Processing-Using-Memory, PUM，第 72–92 页）**：
   - **RowClone**（第 76–78 页）：利用 DRAM 同一子阵列共享行缓冲（Row Buffer / Sense Amplifiers）的物理特性，连续激活源行与目的行，实现页内零总线开销的批量数据拷贝与清零（大幅降低拷贝延迟与能耗）。
   - **Ambit**（第 80–89 页）：利用**三行同时激活（Triple-Row Activation, TRA）**在位线上自然发生的**电荷共享（Charge Sharing）**实现多数表决逻辑 $\mathrm{MAJ}(A,B,C)$：当 $C=0$ 时退化为 $A \land B$，当 $C=1$ 时退化为 $A \lor B$；再配合双触点单元（Dual-Contact Cell）实现 `NOT`，即可在 DRAM 内部完成大规模按位（Bulk Bitwise）布尔运算。

2. **路线二：3D 堆叠逻辑+存储近存计算（Processing-Near-Memory, PNM，第 94–150 页）**：
   - 利用 HMC/HBM 等 3D 堆叠技术（底层的 Logic Layer + 上层的 DRAM Dies + TSV 互连），在逻辑层放置专用加速器或简单处理核（如用于图计算的 **Tesseract**，第 102–105 页；或面向通用指令的 **PEI**，第 131 页）。

### 原理深入

![Additional Lecture 4 第82页：Ambit 存内按位逻辑原理](课件截图/CIM/page-082.png)

*Ambit 利用 DRAM 位线电荷共享实现 $\mathrm{MAJ}(A,B,C) = AB + BC + CA$，无需在存储阵列内增加复杂 ALU。*

- 〔补充〕注意 **电荷共享（Charge Sharing）** 在传统动态电路（见 [Week Three L12](../../Week_Three/Lecture_Twelve.pdf)）中是需要极力避免的故障源，而 Ambit 巧妙地将位线电容上的电荷共享物理过程转化为原生并行多数表决逻辑门，这正是存内计算器件与电路协同设计的典型范例。
- **系统级挑战（第 142–150 页）**：近存/存内计算落地仍需解决代码映射、数据分布与对齐、缓存一致性（Coherence）以及虚拟内存地址翻译等系统软件问题。

### Ref

- **原课件**：[Additional_Lecture_4_Compute_in_Memory.pdf，第 72–94 页](../Additional_Lecture_4_Compute_in_Memory.pdf#page=72)、[第 102–150 页](../Additional_Lecture_4_Compute_in_Memory.pdf#page=102)。
