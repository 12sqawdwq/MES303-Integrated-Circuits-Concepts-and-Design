# 01 · FinFET 三维晶体管与超薄体 SOI

来源：[Additional_Lecture_1_FinFET.pdf](../Additional_Lecture_1_FinFET.pdf)（28 页，Chenming Hu，2011 年 8 月）。

[返回目录](README.md)

---

## 1. 为什么平面体硅 MOSFET 在 22 nm 遇到瓶颈？〔pp. 4–6〕

### 课件截图

![Additional Lecture 1 第6页：仅减薄栅氧不足以抑制亚表面漏电](课件截图/FinFET/page-06.png)

*栅极只能控制靠近硅表面的沟道；远离栅极的深处存在漏电流路径，单靠减薄栅氧无法有效关断。*

### 中文解释

随着栅长 $L_g$ 持续缩小，平面体硅（Planar Bulk）MOSFET 面临严重的短沟道效应：阈值电压 $V_t$ 退化且对 $L_g$ 高度敏感、亚阈值摆幅 $S$ 变差、关态漏电 $I_{\mathrm{off}}$ 剧增，同时沟道重掺杂带来的**随机掺杂涨落（Random Dopant Fluctuations, RDF）**进一步恶化了器件失配。第 6 页直观指出：即使把栅氧化层做得极薄，漏电路径仍可绕过栅极控制区从硅衬底深处（Subsurface）穿通源漏。

### 原理深入

- 平面体硅器件中，大部分关态漏电发生在距硅表面 $> 5\text{ nm}$ 的深层区域（见第 15 页引用 Y-K. Choi et al., *IEEE EDL*, 2000）。
- 为抑制短沟道漏电，传统平面工艺不得不提高沟道掺杂浓度以缩小耗尽层宽度，但这会降低载流子迁移率并加剧 RDF 引起的 $V_t$ 离散。
- 〔补充〕本课程 [Week Two L5](../../Week_Two/学习笔记/README.md) 讨论的 DIBL 与亚阈值漏电，正是推动 22 nm 节点从平面体硅转向“薄体（Thin-Body）”器件的核心物理动因。

### Ref

- **原课件**：[Additional_Lecture_1_FinFET.pdf，第 4–6 页](../Additional_Lecture_1_FinFET.pdf#page=4)、[第 15 页](../Additional_Lecture_1_FinFET.pdf#page=15)。

---

## 2. 两条薄体路线：FinFET 与 UTB-SOI〔pp. 7–21〕

### 课件截图

![Additional Lecture 1 第8页：FinFET-1999 原始结构](课件截图/FinFET/page-08.png)

*1999 年提出的 FinFET 原型：非掺杂超薄垂直硅鳍（30 nm），三面被栅极包裹，消除远离栅极的硅体。*

### 中文解释

消除“远离栅极的硅（Eliminate Si far from Gate）”有两条主流技术路线：
1. **FinFET（鳍式场效应晶体管，第 7–13 页）**：将沟道立起来做成薄“鳍（Fin）”，栅极从左右两侧及顶部包裹硅鳍。由于硅鳍本身很薄，沟道内任意一点都紧邻栅极，不再需要重掺杂即可强力控制短沟道效应；$V_t$ 改由栅极功函数（Gate Work-function）调控。
2. **UTB-SOI（超薄体绝缘体上硅，第 14–18 页）**：在埋氧层（BOX）上方保留极薄的一层单晶硅膜，同样物理消除了深层漏电路径。

### 原理深入

- **几何缩放准则（第 10、16、21 页对比）**：
  - **FinFET**（双栅/三栅包裹）：只需满足鳍厚 $T_{\mathrm{fin}} \le L_g$ 即可有效抑制漏电（对光刻/刻蚀厚度的压力相对温和，晶圆厂设备投资为主）。
  - **UTB-SOI**（单栅控制）：体硅厚度必须满足 $T_{\mathrm{Si}} < L_g / 3$ 才能获得同等良好的亚阈值摆幅与抗波动能力（对极薄 SOI 晶圆外延/减薄均匀性要求极高）。
- **共同优势（第 19–20 页）**：更陡峭的亚阈值摆幅 $S$、$V_t$ 与 $S$ 对 $L_g$ 和 $V_d$ 不敏感、**无随机掺杂涨落（No RDF）**，从而允许采用更低的 $V_t$ 与更低的 $V_{DD}$，显著降低动态与静态功耗（第 28 页）。
- **SPICE 建模（第 23 页）**：工业界标准紧凑模型 BSIM（Berkeley Short-channel IGFET Model）演进出 `BSIM-CMG`（Common Multi-Gate，对应 FinFET）与 `BSIM-IMG`（Independent Multi-Gate，对应 UTB-SOI）。

### Ref

- **原课件**：[Additional_Lecture_1_FinFET.pdf，第 7–23 页](../Additional_Lecture_1_FinFET.pdf#page=7)、[第 28 页](../Additional_Lecture_1_FinFET.pdf#page=28)。
