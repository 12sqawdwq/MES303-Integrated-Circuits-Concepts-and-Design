# MES303TC · 拓展讲座与前沿综述学习笔记目录

来源：[Additional_Lecture_1_FinFET.pdf](../Additional_Lecture_1_FinFET.pdf)（28 页）· [Additional_Lecture_2_3DIC.pdf](../Additional_Lecture_2_3DIC.pdf)（47 页）· [Additional_Lecture_4_Compute_in_Memory.pdf](../Additional_Lecture_4_Compute_in_Memory.pdf)（257 页）· [Paper_Spike-based_Neuromorphic_Computing_Overview.pdf](../Paper_Spike-based_Neuromorphic_Computing_Overview.pdf)（30 页）。

[返回仓库首页](../../README.md)

> **说明**：课程原始资料中**没有 Additional Lecture 3**（仅有 1、2、4 与一篇神经形态计算综述论文）。本目录笔记采用「课件截图 → 中文解释 → 原理深入 → Ref」结构，截图为原 PDF 整页渲染；原讲座及论文中的图表与观点归相应作者与权利人所有。

---

## 1. 拓展资料导航

这四份材料共同勾勒了**后摩尔时代（Beyond Planar CMOS）**从器件、封装集成、存储计算架构到类脑计算范式的四条演进路径：

| 序号 | 笔记文件 | 原始资料 | 作者 / 来源 | 核心主题 |
|---|---|---|---|---|
| 1 | [01_FinFET三维晶体管与超薄体SOI.md](01_FinFET三维晶体管与超薄体SOI.md) | [Additional_Lecture_1_FinFET.pdf](../Additional_Lecture_1_FinFET.pdf)（28 页） | Chenming Hu（UC Berkeley, 2011） | 短沟道漏电物理、FinFET 3D 鳍式结构（$T_{\mathrm{fin}} \le L_g$）、UTB-SOI（$T_{\mathrm{Si}} < L_g/3$）、BSIM 工业模型 |
| 2 | [02_3DIC三维集成电路与硅通孔工艺.md](02_3DIC三维集成电路与硅通孔工艺.md) | [Additional_Lecture_2_3DIC.pdf](../Additional_Lecture_2_3DIC.pdf)（47 页） | Grzegorz Deptuch（FNAL, 2008） | 3D IC 动机、TSV 工艺路线（Via-first/Via-last）、Tezzaron 晶圆级键合、FNAL VIP 像素探测器 |
| 3 | [03_存内计算_Compute_in_Memory.md](03_存内计算_Compute_in_Memory.md) | [Additional_Lecture_4_Compute_in_Memory.pdf](../Additional_Lecture_4_Compute_in_Memory.pdf)（257 页） | Onur Mutlu（ETH Zürich, DAC 2020） | 数据搬运瓶颈（62.7% 能耗）、Minimally Changing Memory（RowClone / Ambit）、3D 堆叠近存计算（Tesseract / PEI） |
| 4 | [04_脉冲神经形态计算综述.md](04_脉冲神经形态计算综述.md) | [Paper_Spike-based_Neuromorphic_Computing_Overview.pdf](../Paper_Spike-based_Neuromorphic_Computing_Overview.pdf)（30 页） | Gebregiorgis 等（*Microprocessors & Microsystems*, 2025） | 生物神经元与突触、LIF/SRM 模型、SNN 学习（代理梯度/STDP）、模拟/数字 CMOS 与新兴 NVM 硬件架构 |

---

## 2. 建议阅读顺序与课程衔接

- **器件与工艺延伸**：学完 [Week One](../../Week_One/学习笔记/README.md) 与 [Week Two L5 非理想效应](../../Week_Two/学习笔记/README.md) 后，先读 `01 FinFET`，理解为何 22 nm 以下平面体硅 MOSFET 必须转向 FinFET / UTB-SOI。
- **互连与系统架构延伸**：学完 [Week Three L10 互连线](../../Week_Three/Lecture_Ten.pdf) 与 [Week Four L14–L15 存储器](../../Week_Four/学习笔记/README.md) 后，阅读 `02 3DIC` 与 `03 存内计算`，理解如何用垂直硅通孔（TSV）和存内计算突破“内存墙”。
- **前沿交叉综述**：最后阅读 `04 脉冲神经形态计算综述`，将亚阈值模拟 CMOS、RRAM/PCM 交叉阵列与事件驱动 SNN 联系起来。

---

## Ref

- **FinFET 讲座**：[Additional_Lecture_1_FinFET.pdf](../Additional_Lecture_1_FinFET.pdf)
- **3DIC 讲座**：[Additional_Lecture_2_3DIC.pdf](../Additional_Lecture_2_3DIC.pdf)
- **存内计算教程**：[Additional_Lecture_4_Compute_in_Memory.pdf](../Additional_Lecture_4_Compute_in_Memory.pdf)
- **神经形态综述论文**：A. Gebregiorgis et al., "Spike-based neuromorphic computing: An overview from bio-inspiration to hardware architectures and learning mechanisms," *Microprocessors and Microsystems* (2025), [doi:10.1016/j.micpro.2025.105240](https://doi.org/10.1016/j.micpro.2025.105240)（CC BY 4.0）。
