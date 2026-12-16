# 03 · CMOS 逻辑门电路与版图设计

来源：[Lecture_Three.pdf](../Lecture_Three.pdf)，40 页。

[返回目录](README.md)

## 1. 导通互补原则与复合门（AOI / OAI）如何设计？〔pp. 3–8〕

### 课件截图

![Lecture Three 第6页：导通互补原则与两输入 NAND 门](课件截图/Lecture_Three/page-06.png)

![Lecture Three 第7页：复合门 AOI22 构造过程](课件截图/Lecture_Three/page-07.png)

### 中文解释

静态互补 CMOS 逻辑门由两部分构成（第 4 页）：接在输出 $Y$ 与 $V_{DD}$ 之间的 **pMOS 上拉网络（PUN）**，以及接在 $Y$ 与 GND 之间的 **nMOS 下拉网络（PDN）**。任何合法输入组合下，PUN 与 PDN 必须**互斥导通**——若同时关断则输出高阻态 `Z`（浮空），若同时导通则形成从 $V_{DD}$ 到 GND 的直流通路（`X`，即 crowbar 短路电流）。

**导通互补原则（Rule of Conduction Complements，第 6 页）**：
- nMOS：栅极为 `1` 时导通；**串联**表示“与（AND）”，**并联**表示“或（OR）”。
- pMOS：栅极为 `0` 时导通；上拉网络与下拉网络结构互为对偶——**PDN 中的串联对应 PUN 中的并联，PDN 中的并联对应 PUN 中的串联**。

利用这一原则可以直接构造任意**反相复合门（Compound Gates）**（第 7–8 页），例如 `AOI22`（$Y = \overline{A\cdot B + C\cdot D}$）和 `O3AI`（$Y = \overline{(A+B+C)\cdot D}$），只需 8 个晶体管即可在单级内完成，比“分立与门+或门+非门”省去大量晶体管和延时。

### 原理深入

- **为什么互补 CMOS 天然是反相门？〔补充〕**：因为 nMOS 只擅长下拉到 0、pMOS 只擅长上拉到 1。当输入全为 1 时，nMOS 网络导通将输出拉到 0；输入为 0 时，pMOS 网络导通将输出拉到 1，因此输入与输出天然呈反相关系。若需实现同相逻辑（如 AND、OR），通常在反相复合门后加一级反相器。
- **AOI22 构造方法（第 7 页）**：
  1. 看表达式非号内部：$A\cdot B + C\cdot D$。
  2. 写 PDN（nMOS）：$A$ 与 $B$ 串联，构成一支；$C$ 与 $D$ 串联，构成另一支；两支**并联**接地。
  3. 对偶写 PUN（pMOS）：$A$ 与 $B$ 改为并联，$C$ 与 $D$ 改为并联；两对再**串联**接 $V_{DD}$。

### Ref

- **原课件**：[Lecture Three，PDF 第 3–8 页](../Lecture_Three.pdf#page=3)。
- **配套**：[Tutorial 第 2 题与第 9 题](08_Tutorial解析.md)。
- **延伸**：[WH：静态 CMOS 组合逻辑](README.md#ref-wh)。

## 2. 什么是信号强度、传输门、三态门与多路选择器？〔pp. 9–19〕

### 课件截图

![Lecture Three 第10页：单管传输门（Pass Transistor）的阈值损失](课件截图/Lecture_Three/page-10.png)

![Lecture Three 第18页：反相 2:1 多路选择器的两种等价实现](课件截图/Lecture_Three/page-18.png)

### 中文解释

1. **信号强度与阈值损失（pp. 9–10）**：nMOS 传输逻辑 `0` 时输出可完全降到 $0\ \mathrm{V}$（**强 0**），但传输逻辑 `1` 时，当输出升至 $V_{DD} - V_{tn}$ 即截止，只能传出**退化/弱 1**；相反，pMOS 传**强 1**、传**弱 0**（最低仅降至 $|V_{tp}|$）。这正是为何在互补门中总是用 nMOS 做下拉、pMOS 做上拉。
2. **传输门（Transmission Gate, TG，p. 11）**：把一个 nMOS 和一个 pMOS 并联，用互补控制信号 $g$ 与 $\bar{g}$ 同时驱动。当 $g=1, \bar{g}=0$ 时，两管配合工作，无论传 `0`（由 nMOS 负责）还是传 `1`（由 pMOS 负责）都能输出全摆幅强信号。
3. **三态缓冲器（Tristate，pp. 12–14）**：使能信号 $EN=0$ 时输出高阻 `Z`。仅用 1 个传输门即可实现非恢复型三态缓冲（仅 2 管，但输入噪声会直接透传）；用 4 管带使能的互补结构则构成**恢复型三态反相器**（p. 14），在 $EN=0$ 时刻意打破导通互补规则使上下同时关断。
4. **多路选择器（MUX，pp. 15–19）**：2:1 MUX 若用传统与非门拼凑需要 20 管（p. 16）；用两个传输门仅需 4 管（不含反相器生成 $\bar{S}$，p. 17），但为非恢复型；用 `AOI22` 或一对三态反相器可实现 8 管的**恢复型反相 2:1 MUX**（p. 18）。4:1 MUX 可由两级 2:1 MUX 或 4 个带译码使能的三态门构成（p. 19）。

### 原理深入

- **为什么 nMOS 传 1 会损失一个 $V_{tn}$？〔补充〕**：设 nMOS 栅极接 $V_{DD}$、漏极接 $V_{DD}$、源极接负载电容。随着源极电压 $V_S$ 上升，栅源电压 $V_{GS} = V_{DD} - V_S$ 不断减小；当 $V_S = V_{DD} - V_{tn}$ 时，$V_{GS} = V_{tn}$，沟道夹断截止，无法再对电容充电。同理，pMOS 传 0 时，当输出降至 $|V_{tp}|$ 时 $V_{SG} = |V_{tp}|$ 截止。

### Ref

- **原课件**：[Lecture Three，PDF 第 9–19 页](../Lecture_Three.pdf#page=9)。
- **配套**：[Tutorial 第 3 题与第 7 题](08_Tutorial解析.md)。

## 3. D 锁存器、主从 D 触发器与竞争条件如何工作？〔pp. 20–27〕

### 课件截图

![Lecture Three 第24页：主从正边沿触发 D 触发器结构](课件截图/Lecture_Three/page-24.png)

![Lecture Three 第27页：用两相不交叠时钟消除竞争条件](课件截图/Lecture_Three/page-27.png)

### 中文解释

1. **D 锁存器（D Latch，pp. 20–22）**：电平敏感器件。当 $CLK=1$ 时处于**透明（transparent）**状态，$D$ 直接传到 $Q$；当 $CLK=0$ 时处于**锁存/不透明（opaque）**状态，反馈环路接管并保持旧值 $Q$。本质上是一个由 $CLK$ 控制的 2:1 多路选择器（p. 21）。
2. **D 触发器（D Flip-Flop，pp. 23–25）**：边沿敏感器件，由**主锁存器（Master，低电平透明）**与**从锁存器（Slave，高电平透明）**串联构成。$CLK=0$ 时主锁存器采样 $D$ 到中间节点 $Q_M$，从锁存器锁住旧输出；$CLK$ 上升沿到来后，主锁存器关闭锁定 $Q_M$，从锁存器透明将其送到 $Q$，从而只在上升沿采样。
3. **竞争条件（Race Condition，pp. 26–27）**：若两个触发器级联且存在时钟偏斜（clock skew），第二个触发器晚于第一个触发器触发，就会直接抓到第一个触发器刚刚更新的新值，导致**保持时间失效（hold-time failure）**。在课程设计中，常采用**两相不交叠时钟（$\phi_1, \phi_2$）**（保证两相高电平不同时出现，且不交叠时间大于时钟偏斜）来彻底杜绝竞争。

### 原理深入

- **为什么不交叠时钟能防止竞争？〔补充〕**：只要 $\phi_1$ 与 $\phi_2$ 之间存在足够大的死区时间 $t_{\mathrm{nonoverlap}} > t_{\mathrm{skew}}$，就绝不会出现主、从两级同时透明的瞬间，从而保证数据在一个时钟周期内最多只向前推进一级触发器。

### Ref

- **原课件**：[Lecture Three，PDF 第 20–27 页](../Lecture_Three.pdf#page=20)。
- **延伸**：[WH：时序电路与时钟策略](README.md#ref-wh)。

## 4. 标准单元版图、$\lambda$ 设计规则与棒图面积如何估算？〔pp. 28–40〕

### 课件截图

![Lecture Three 第30页：简化 λ 设计规则](课件截图/Lecture_Three/page-30.png)

![Lecture Three 第40页：O3AI 复合门棒图与面积估算](课件截图/Lecture_Three/page-40.png)

### 中文解释

为了便于自动布局布线，数字门电路通常设计为等高的**标准单元（Standard Cells，p. 28）**：统一规定 $V_{DD}$ 电源轨在顶部、GND 地线在底部且高度对齐，pMOS 放在上方（n 阱内）、nMOS 放在下方，并包含阱接触与衬底接触。

**$\lambda$ 设计规则（pp. 29–30）**：将工艺最小特征尺寸 $f$（即最小多晶硅栅长）的一半定义为 $\lambda = f/2$（例如 $0.6\ \mu\mathrm{m}$ 工艺中 $\lambda = 0.3\ \mu\mathrm{m}$）。简化保守规则如下：
- 金属（Metal1/Metal2）与有源区（Diffusion）最小宽度 $4\lambda$、最小间距 $4\lambda$；
- 多晶硅（Polysilicon）最小宽度 $2\lambda$、最小间距 $3\lambda$，跨越有源区外延（gate extension）至少 $2\lambda$；
- 接触孔（Contact）大小 $2\lambda \times 2\lambda$，周围有源区/金属包裹 $1\lambda$；
- n 阱需包裹内部晶体管至少 $6\lambda$，即 nMOS 与 pMOS 之间至少留出 $12\lambda$ 间距（恰好容纳 1 条布线轨道，p. 38）。
- 最小标准晶体管尺寸为 $W/L = 4\lambda / 2\lambda$（称为 1 个单位管，p. 31）。

**棒图（Stick Diagrams）与面积估算（pp. 32–40）**：棒图是不按比例绘制的拓扑草图，用不同颜色线条代表金属（蓝）、多晶硅（红）、n 扩散（绿）、p 扩散（黄），交叉点为晶体管，叉号 `×` 为接触孔。利用**布线轨道（Wiring Track）**概念（每条轨道含 $4\lambda$ 线宽 $+ 4\lambda$ 间距 $= 8\lambda$ 节距，晶体管本身也占 1 条轨道），只需数出水平与垂直方向的轨道数并乘以 $8\lambda$，即可快速估算单元面积。例如 `NAND3`（p. 35、39）横向 4 条轨道（$32\lambda$）、纵向 5 条轨道（$40\lambda$），面积约为 $32\lambda \times 40\lambda$。

### 原理深入

- **第 33 页文字与第 30 页图规则的差异提醒〔补充〕**：第 33 页引用教材旧版/简化示例时写“Metal and diffusion has $2\lambda$”，而第 30 页完整保守规则图中 Metal1/Diffusion 宽度与间距均为 $4\lambda$（以配合 $2\lambda\times 2\lambda$ 接触孔加两侧各 $1\lambda$ 包裹，正好 $4\lambda$）。做作业与画版图时应以第 30 页的 $4\lambda$ 规则为准，详见 [07 勘误](07_讲义勘误与易错点.md)。
- **O3AI 棒图轨道数核对（第 40 页）**：4 个输入栅（$A, B, C, D$）对应 4 条垂直多晶硅线，两侧与中间共需 5 条垂直轨道（$5 \times 8\lambda = 40\lambda$ 宽）；纵向包含 $V_{DD}$、pMOS 扩散、内部连线、输出 $Y$ 连线、nMOS 扩散、GND（约 5–6 条轨道，即 $40\lambda$–$48\lambda$ 高）。

### Ref

- **原课件**：[Lecture Three，PDF 第 28–40 页](../Lecture_Three.pdf#page=28)。
- **配套**：[Tutorial 第 7 题与第 10 题](08_Tutorial解析.md)；[07 第 3 节：第 33 页规则差异](07_讲义勘误与易错点.md)。
