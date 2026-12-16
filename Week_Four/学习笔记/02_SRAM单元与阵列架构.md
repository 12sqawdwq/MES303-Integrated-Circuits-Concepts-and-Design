# 02 · SRAM 单元、灵敏放大器与阵列架构

来源：[Lecture_Fourteen.pdf](../Lecture_Fourteen.pdf)，39 页（原课件封面标注为 `Lecture 13: SRAM ch12`，页脚为 `19: SRAM`）。

[返回目录](README.md)

## 1. 存储器如何分类？阵列组织有哪些折衷？〔pp. 3–5〕

### 课件截图

![Lecture Fourteen 第3页：半导体存储器分类树](课件截图/Lecture_Fourteen/page-03.png)

![Lecture Fourteen 第5页：块阵列组织选项与行列/Bank 折衷](课件截图/Lecture_Fourteen/page-05.png)

### 中文解释

存储器按访问方式分为三类（p. 3）：
1. **随机访问存储器（RAM / Memory Arrays）**：包括**易失性读写存储器（RAM）**（静态 SRAM、动态 DRAM）和**非易失性只读存储器（ROM）**（Mask ROM、PROM、EPROM、EEPROM、Flash）。
2. **串行访问存储器（Serial Access Memory）**：无需地址线，包括移位寄存器（Shift Registers）、队列（FIFO / LIFO）、SIPO 与 PISO。
3. **内容可寻址存储器（CAM）**：按数据内容并行匹配，下一讲讨论。

设计片上大 SRAM 时，不能做成“极细极长”的一维数组，因为长字线（WL）或长位线（BL）会带来巨大 RC 延迟与功耗。以 4 KB（128 组 $\times$ 256 位数据总线）为例，可以通过拆分 **Bank（存储体）** 或使用**列多路复用（Column Mux）**来折衷访问时间、功耗、面积效率与 Bank 冲突（p. 5）。

### 原理深入

**第 5 页阵列参数公式**：设行地址 $N$ 位（$2^N$ 条字线 WL），列数 $2^M$，输出数据总线宽 $2^K$，则列译码器地址为 $M-K$ 位（实现 $2^{M-K}:1$ 列复用）。
- 方案 1：$N=7, M=8, K=8 \Rightarrow 128\text{ WL}\times 256\text{ 列}$，总容量 $128\times 256 = 32768\text{ bits} = 4\text{ KB}$，无列复用。
- 方案 2：`(128 wl x 128 column) * 2 banks`，字线减半、负载减小。注意原页写 `N=7, M=7, K=8` 存在笔误（若 $M=7, K=8$ 则 $M-K=-1$），实际应为每 Bank $K_{\mathrm{bank}}=7$（提供 128 位），两 Bank 拼成 256 位总线。
- 方案 3：`(64 wl x 256 column) 2:1 mux`（标注 `N=6, M=8, K=7`），注意 $64\times 256 = 16384\text{ bits} = 2\text{ KB}$（且 $K=7$ 仅输出 128 位），若要保持 4 KB 且 256 位总线并做 2:1 mux，单 Bank 需 $64\times 512$（$N=6, M=9, K=8$）。详见 [07 第 3 节](07_讲义勘误与易错点.md)。

### Ref

- **原课件**：[Lecture Fourteen，PDF 第 3–5 页](../Lecture_Fourteen.pdf#page=3)。
- **勘误**：[07 第 3 节](07_讲义勘误与易错点.md)。

## 2. 6T SRAM 单元如何完成写操作与读操作？〔pp. 6–9〕

### 课件截图

![Lecture Fourteen 第8页：6T SRAM 写操作竞争过程与电流条件](课件截图/Lecture_Fourteen/page-08.png)

![Lecture Fourteen 第9页：6T SRAM 读操作与位线差分建立](课件截图/Lecture_Fourteen/page-09.png)

### 中文解释

6T SRAM 单元占用超过芯片 $80\%$ 的晶体管数，因此**缩小单元面积（Cell Size）是存储设计的首要目标**（p. 6）。它由两个交叉耦合反相器（上拉 `PU1/PU2` 为 pMOS，下拉 `PD1/PD2` 为 nMOS）和两个传输门访问管（`PG1/PG2` 为 nMOS）组成，读写共用同一条访问通路：
- **写操作（p. 8）**：假设原存 `n1=0, n2=1`，要写入相反值。写驱动把 `BL` 拉低（`BLB` 保持高），随后拉高字线 `WL`。此时 `PG2`（进入线性区）向下拉低 `n2`，而 `PU2`（进入饱和区）试图维持 `n2` 为高。要成功翻转，**访问管下拉电流必须大于上拉管电流（$I_2 > I_3$）**，把 $V_{n2}$ 拉到低于反相器翻转阈值 $V_{\mathrm{trip}}$，正反馈随即把 `n2` 拉至 0、`n1` 拉至 1。
- **读操作（p. 9）**：
  1. **预充与均衡**：读之前 `BL` 和 `BLB` 均被预充至高电平（$V_{DD}$）并均衡。
  2. **字线开启**：拉高 `WL`，存 `0` 的一侧通过 `PG` 和 `PD` 对位线微弱放电，存 `1` 的一侧几乎不放电，于是在 `BL` 与 `BLB` 之间建立**差分电压 $\Delta V$**。
  3. **灵敏放大**：当 $\Delta V$ 足够大时拉高 `SA_en`，灵敏放大器迅速将微弱压差放大为全摆幅数字输出。从 `WL` 上升到 `SA_en` 触发的时间称为阵列访问时间 $T_a$。

### 原理深入

**为什么写操作主要靠“把 1 拉成 0”，而不是“把 0 拉成 1”？〔补充〕**
因为访问管 `PG1/PG2` 是 nMOS，传 `0` 很强（无阈值损失），传 `1` 只能传到 $V_{DD}-V_{tn}$（存在阈值损失）。因此写“0”入原本存“1”的节点（要求 `PG` 强于 `PU`）是决定可写性（Write Margin）的关键机制；一旦该节点跌破 $V_{\mathrm{trip}}$，另一侧节点就会被交叉耦合反相器的 pMOS 拉到全幅 $V_{DD}$。

### Ref

- **原课件**：[Lecture Fourteen，PDF 第 6–9 页](../Lecture_Fourteen.pdf#page=6)、[第 13–14 页](../Lecture_Fourteen.pdf#page=13)。

## 3. 什么是读稳定性与静态噪声容限（SNM）？〔p. 12〕

### 课件截图

![Lecture Fourteen 第12页：6T SRAM 读稳定性与静态噪声容限（SNM）](课件截图/Lecture_Fourteen/page-12.png)

### 中文解释

读操作时 `BL` 和 `BLB` 都预充为高电平。假设 `n1=0, n2=1`，开启 `WL` 后，高电平的 `BLB` 会通过 `PG1` 向 `n1` 灌入电流，使原本为 `0` 的 $V_{n1}$ **被抬高**（称作 Read Disturb）。如果 $V_{n1}$ 被抬得过高，超过了另一侧反相器的翻转阈值 $V_{\mathrm{trip}}$，单元就会在读操作时意外翻转（破坏数据）！

因此要求读过程中始终满足 $V_{n1} < V_{\mathrm{trip}}$，并定义**静态噪声容限（Static Noise Margin）**：

$$
\mathrm{SNM} = V_{\mathrm{trip}} - V_{n1}.
$$

### 原理深入

**单元比（Cell Ratio, CR）与尺寸矛盾〔补充展开〕**：
当 `n1` 被抬高时，`PG1` 处于饱和区、`PD1` 处于线性区，令两管电流相等 $I_{\mathrm{PG1}} = I_{\mathrm{PD1}}$：
- 原图给出的方程为：$CR\left(V_{\mathrm{ddmem}} - V_t - \frac{1}{2}V_{n1}\right)V_{n1} = \left(V_{\mathrm{ddwl}} - V_{n1} - V_t\right)^\alpha$。
- 〔注〕在传统平方律（$\alpha=2$）下，若定义 $CR = \frac{(W/L)_{\mathrm{PD}}}{(W/L)_{\mathrm{PG}}}$，饱和电流带系数 $\frac{1}{2}$，右侧应为 $\frac{1}{2}(V_{\mathrm{ddwl}}-V_{n1}-V_t)^2$（原页省略了 $\frac{1}{2}$ 或已将其并入参数中，详见 [07 第 4 节](07_讲义勘误与易错点.md)）。
- **设计矛盾**：增大下拉管强度（提高 $CR = W_{\mathrm{PD}}/W_{\mathrm{PG}}$）可以压低 $V_{n1}$、提高**读稳定性（SNM）**；但 `PG` 太弱又会损害**可写性**（写操作需要 `PG` 强于 `PU`）并减小读电流（变慢）。

### Ref

- **原课件**：[Lecture Fourteen，PDF 第 12 页](../Lecture_Fourteen.pdf#page=12)。
- **勘误**：[07 第 4 节](07_讲义勘误与易错点.md)；**练习**：[08 Tutorial 2 Exercise 1](08_Tutorial解析.md)。

## 4. 为什么需要灵敏放大器？有哪些电路结构？〔pp. 10–11, 34–36〕

### 课件截图

![Lecture Fourteen 第10页：位线大电容与灵敏放大器的必要性](课件截图/Lecture_Fourteen/page-10.png)

![Lecture Fourteen 第35页：带隔离管的时钟控灵敏放大器](课件截图/Lecture_Fourteen/page-35.png)

### 中文解释

一条位线上挂着几十到几百个存储单元（例如 128 行共享接触孔也有约 $64C$ 的扩散电容），而 6T 单元里的小晶体管放电电流 $I$ 很小。根据 $t_{pd}\propto (C/I)\Delta V$，如果等位线从 $V_{DD}$ 一直放电到 $0$，速度会慢得无法接受。**灵敏放大器（Sense Amplifier, SA）**只需检测到几十到上百毫伏的微小压差 $\Delta V$ 就触发，从而极大缩短读时间并降低位线充放电功耗。

讲义介绍了三种/类放大器要点：
- **电流镜差分放大器（p. 11）**：利用电流镜将 `bit` 与 `bit_b` 的微小压差转化为输出翻转，对晶体管匹配和工艺涨落敏感。
- **无时钟差分对（p. 34）**：无需外部时钟，但尾电流源始终导通，**一直消耗静态功耗**。
- **时钟控制灵敏放大器（Clocked Sense Amp, p. 35）**：仅在位线建立足够压差后由 `sense_clk` 触发，省去静态功耗；顶部配有**隔离晶体管（isolation transistors）**，在放大瞬间切断巨大的位线电容，使交叉耦合正反馈环极快翻转。
- **扭转位线（Twisted Bitlines, p. 36）**：灵敏放大器会连同噪声一起放大，将相邻位线交叉扭转，使耦合噪声均匀施加到 `bit` 和 `bit_b` 上，变为可被抑制的共模噪声。

### 原理深入

〔补充〕`isolation transistors`（p. 35）在 `sense_clk` 拉高前是导通的（pMOS 栅极接低），让位线压差传入 `sense/sense_b`；`sense_clk` 变高瞬间，尾管导通启动正反馈，同时隔离管关断，正反馈只需对内部极小的节点电容充放电，而非整条长位线电容。

### Ref

- **原课件**：[Lecture Fourteen，PDF 第 10–11 页](../Lecture_Fourteen.pdf#page=10)、[第 34–36 页](../Lecture_Fourteen.pdf#page=34)。

## 5. 行译码器、列电路与多端口/大型 SRAM 如何设计？〔pp. 15–26, 37〕

### 课件截图

![Lecture Fourteen 第18页：预译码（Predecoding）减少冗余门并节省面积](课件截图/Lecture_Fourteen/page-18.png)

![Lecture Fourteen 第22页：树形列多路复用器（Tree Decoder Mux）](课件截图/Lecture_Fourteen/page-22.png)

### 中文解释

- **行译码器（Row Decoders, pp. 15–18）**：$n:2^n$ 译码器需要 $2^n$ 个 $n$ 输入与门（通常用静态 CMOS NAND 或 Pseudo-nMOS NOR 实现），版图必须与 SRAM 单元**节距匹配（pitch-matched）**（p. 16）。当 $n>4$ 时单级 NAND 太慢，需要拆成多级；把多个字线共用的逻辑提取出来做**预译码（Predecoding, p. 18）**（如先生成 1-of-4 独热信号），可以在保持路径逻辑努力不变的同时大幅节省面积与扇入电容。
- **列电路（Column Circuitry, pp. 19–23）**：包括位线预充/均衡管（p. 20，用 pMOS 将 `bit` 与 `bit_b` 同时拉至 $V_{DD}$ 并短接均衡）和**列多路复用器（Column Mux, pp. 21–23）**。若 2 kword $\times$ 16 折叠成 256 行 $\times$ 128 列，每行有 8 个字，需要 16 个 8:1 列复用器；可用串联传输管（树形译码，无需外部译码器，但串联电阻大）或单管+独立译码器实现。
- **多端口与大阵列（pp. 24–26, 37）**：寄存器堆常需同时多读一写，简单双端口可分相时分复用（$\phi_1$ 读、$\phi_2$ 写），更多端口会因增加访问管而恶化读稳定性，因此多端口 SRAM 常改用**单端读隔离端口**（p. 37）。大型缓存（如 512 KB UltraSparc）则切分为多个 Subarray 与 Bank，阵列面积效率约 $60\%$（p. 26）。

### 原理深入

〔补充〕**为什么预译码“省面积且路径努力相同”？**
以 4:16 译码器为例：直接用 16 个 4 输入 NAND，每个地址线要驱动 8 个晶体管栅极；若用 2 组 2:4 预译码（每组 4 个 2 输入 NAND），后级只需 16 个 2 输入 NAND，总晶体管数与连线大幅减少，而从地址输入到字线的逻辑努力乘积不变，且减少了长线上的寄生电容。

### Ref

- **原课件**：[Lecture Fourteen，PDF 第 15–26 页](../Lecture_Fourteen.pdf#page=15)、[第 37 页](../Lecture_Fourteen.pdf#page=37)。

## 6. 串行访问存储器有哪些类型与高效实现？〔pp. 27–33, 38–39〕

### 课件截图

![Lecture Fourteen 第31页：基于 SRAM 与读写指针的异步队列（Queue）](课件截图/Lecture_Fourteen/page-31.png)

![Lecture Fourteen 第38页：用双端口 SRAM 与循环指针代替大触发器移位寄存器](课件截图/Lecture_Fourteen/page-38.png)

### 中文解释

串行访问存储器不用外部地址线，主要包括：
- **移位寄存器（Shift Register, p. 28）**：触发器级联，注意相邻级之间极易发生 **hold time 违例**。
- **PISO / SIPO（pp. 30, 33）**：并入串出（`shift/load` 控制）与串入并出。
- **队列 FIFO / LIFO（pp. 31–32）**：FIFO 用写指针（Write Pointer）和读指针（Read Pointer）实现不同时钟域速率匹配，写指针追上读指针报 `FULL`，重合报 `EMPTY`；LIFO（栈）只需单个栈指针。
- **高密度移位寄存器（p. 38）**：触发器面积太大，大容量移位寄存器改用**双端口 SRAM + 读写计数器**，只移动指针不搬移数据。
- **抽头延迟线（Tapped Delay Line, p. 39）**：通过 32/16/8/4/2/1 级分段移位寄存器与 MUX，可编程实现 0–63 拍任意延迟。

### 原理深入

〔补充〕在双端口 SRAM 实现的 $N$ 级移位寄存器（p. 38）中，复位时将读地址初始化为 `00...00`，写地址初始化为 `11...11`（即相差 $N-1$ 或在循环缓冲区中保持固定偏移），每个周期读写指针同时加 1，即可用紧凑的 SRAM 阵列等效长触发器链，大幅降低面积与时钟树功耗。

### Ref

- **原课件**：[Lecture Fourteen，PDF 第 27–33 页](../Lecture_Fourteen.pdf#page=27)、[第 38–39 页](../Lecture_Fourteen.pdf#page=38)。
