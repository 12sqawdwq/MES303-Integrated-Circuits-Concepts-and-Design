# 08 · 官方 Tutorial 逐题解析

来源：[Adders_tutorial.pdf](../Tutorials/Adders_tutorial.pdf)（3 页）· [Datapath_and_Arithmetic_Design.pdf](../Tutorials/Datapath_and_Arithmetic_Design.pdf)（4 页）· [VLSI_System_Design_Tutorial.pdf](../Tutorials/VLSI_System_Design_Tutorial.pdf)（9 页）。

[返回目录](README.md)

> **本页为学习整理的参考解答，非官方答案。** 题目原图保留自官方 Tutorial PDF；所有数值均已用 Python 独立复算核验，若有多种合理假设均在解析中注明。

---

## 第一部分：Adders Tutorial（共 5 题）

### 课件截图（第 1–3 页）

![Adders Tutorial 第1页](课件截图/Tutorial_Adders/page-01.png)

![Adders Tutorial 第2页](课件截图/Tutorial_Adders/page-02.png)

![Adders Tutorial 第3页](课件截图/Tutorial_Adders/page-03.png)

### Question 1 — Single-Bit Addition and Carry Behaviour

- **(a) 半加器真值表**：

| $A$ | $B$ | $S$ | $C_{\mathrm{out}}$ |
|---|---|---|---|
| 0 | 0 | 0 | 0 |
| 0 | 1 | 1 | 0 |
| 1 | 0 | 1 | 0 |
| 1 | 1 | 0 | 1 |

- **(b) 全加器真值表**：

| $A$ | $B$ | $C$ | $S$ | $C_{\mathrm{out}}$ |
|---|---|---|---|---|
| 0 | 0 | 0 | 0 | 0 |
| 0 | 0 | 1 | 1 | 0 |
| 0 | 1 | 0 | 1 | 0 |
| 0 | 1 | 1 | 0 | 1 |
| 1 | 0 | 0 | 1 | 0 |
| 1 | 0 | 1 | 0 | 1 |
| 1 | 1 | 0 | 0 | 1 |
| 1 | 1 | 1 | 1 | 1 |

- **(c) 逻辑表达式**：
  - 半加器：$S = A \oplus B$，$C_{\mathrm{out}} = A \cdot B$。
  - 全加器：$S = A \oplus B \oplus C$，$C_{\mathrm{out}} = \mathrm{MAJ}(A, B, C) = AB + BC + AC$。
- **(d) PGK 条件**：
  - **Generate ($G = A \cdot B$)**：无论低位进位 $C$ 为何值，$C_{\mathrm{out}} = 1$（该位自己产生进位）。
  - **Propagate ($P = A \oplus B$)**：$C_{\mathrm{out}} = C$（该位把低位进位原样向上传播）。
  - **Kill ($K = \overline{A} \cdot \overline{B}$)**：无论 $C$ 为何值，$C_{\mathrm{out}} = 0$（该位杀死低位进位）。
- **Hardware reflection**：把进位行为抽象为 $G, P, K$ 后，多位加法器可以将连续比特合并成组信号（$G_{i:j}, P_{i:j}$），从而通过跳跃、超前或前缀树并行计算进位，而不必逐位等待行波传播。

### Question 2 — Full-Adder Logic and Implementation

- **(a) 用 $G, P, C$ 表示 $C_{\mathrm{out}}$ 与 $S$**：
  $$C_{\mathrm{out}} = AB + BC + AC = AB + (A + B)C = AB + (A \oplus B)C = G + P \cdot C,$$
  （注：因 $AB$ 与 $(A\oplus B)C$ 不重叠，$(A+B)C$ 可替换为 $(A\oplus B)C$，结果完全等价；也可从真值表直接验证）。
  $$S = (A \oplus B) \oplus C = P \oplus C.$$
- **(b) 代入 $A=1,\; B=0,\; C=1$**：
  - $G = 1 \cdot 0 = 0$，$P = 1 \oplus 0 = 1$；
  - $C_{\mathrm{out}} = 0 + (1 \cdot 1) = 1$；
  - $S = 1 \oplus 1 = 0$。
- **(c) 关键路径与优化措施**：
  - 在行波进位加法器（CRA）中，第 $i$ 位的进位输出 $C_i$ 直接驱动第 $i+1$ 位的 $C_{\mathrm{in}}$，因此 $C_{\mathrm{in}} \to C_{\mathrm{out}}$ 串联 $N$ 级构成最慢关键路径。
  - 讲义（[Lecture Nineteen 第 6–7、12 页](../Lecture_Nineteen.pdf#page=6)）给出的优化措施：① 将与 $C$ 相连的晶体管加宽并把 $C$ 放在靠近输出端的串联位置以减小延时；② 奇偶位交替使用反相进位 $\overline{C_i}$，消去进位链上的输出反相器。
- **(d) CPL vs. 双轨多米诺（Dual-rail Domino）**：
  - **CPL**：速度比静态 CMOS 略快，但需要互补双轨输入与更多晶体管，面积较大（且存在 $V_t$ 压降与恢复需求）。
  - **Dual-rail Domino**：速度极快（仅 N 管下拉求值），但需要预充时钟、双轨电路，面积与功耗都很大。
- **Hardware reflection**：加法器往往位于处理器 ALU 或乘法器末级 CPA 的关键路径上，决定整个芯片的最高时钟频率；在局部关键路径上付出面积和功耗换取更短进位延时，能显著提升系统吞吐率。

### Question 3 — Carry-Ripple and Carry-Skip Adders

- **(a) 位传播信号与组传播信号**（$A = \mathtt{0011\,0101}_2,\; B = \mathtt{0101\,1010}_2$）：

| Bit $i$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|---|
| $A_i$ | 1 | 0 | 1 | 0 | 1 | 1 | 0 | 0 |
| $B_i$ | 0 | 1 | 0 | 1 | 1 | 0 | 1 | 0 |
| $P_i = A_i \oplus B_i$ | **1** | **1** | **1** | **1** | **0** | **1** | **1** | **0** |

  - 低 4 位组：$P_{3:0} = P_3 P_2 P_1 P_0 = 1 \cdot 1 \cdot 1 \cdot 1 = \mathbf{1}$。
  - 高 4 位组：$P_{7:4} = P_7 P_6 P_5 P_4 = 0 \cdot 1 \cdot 1 \cdot 0 = \mathbf{0}$。
- **(b) $C_{\mathrm{in}} = 1$ 时的 $C_4$ 与跳跃条件**：
  - 因为 $P_{3:0} = 1$，**跳跃条件满足**！低 4 位（`0101 + 1010 = 1111`）会透明传播进位，因此多路选择器直接把 $C_{\mathrm{in}} = 1$ 旁路送到 $C_4 = \mathbf{1}$，无需等待低 4 位逐位行波。
- **(c) 8 位求和结果与加速原理**：
  - $A + B + C_{\mathrm{in}} = 53 + 90 + 1 = 144 = \mathtt{1001\,0000}_2$。
  - 加速原理：当一整组的 $P_{i+n-1:i}=1$ 时，进位通过 1 级 MUX 直接跳过该组，而不必穿过该组内部的 $n$ 个全加器进位链。
- **Hardware reflection**：增加跳跃路径的硬件代价是每组需要一个 $n$ 输入与门计算组 $P$ 以及一个 2:1 MUX；若分组过大，组内行波和生成组 $P$ 变慢；若分组过小，级间串联的 MUX 过多，因此合理分组（甚至中间大两端小的变长分组）对最小化延时至关重要。

### Question 4 — Carry-Lookahead, Carry-Select, and Carry-Increment

- **(a) CLA 核心思想**：通过定义组产生 $G_{i:j} = G_{i:k} + P_{i:k}G_{k-1:j}$ 与组传播 $P_{i:j} = P_{i:k}P_{k-1:j}$，用多输入高扇入逻辑并行计算各组的前缀进位 $C_i = G_{i:0}$，从而打破逐位串联等待。
- **(b) Carry-Select 预计算**（$A_{7:4} = \mathtt{1010}_2 = 10,\; B_{7:4} = \mathtt{0110}_2 = 6$）：

| 假设 $C_4$ | 4 位和 $S_{7:4}$ | 进位输出 $C_8$ | 若实际 $C_4=1$ 是否被选中？ |
|---|---|---|---|
| `0` | `0000`（$10+6=16$） | `1` | 否 |
| `1` | `0001`（$10+6+1=17$） | `1` | **是**（当实际 $C_4=1$ 时选此支路） |

- **(c) Carry-Increment 提取的两部分**：提取出了**初始逐位 PG 逻辑**与**末级求和 XOR 逻辑**；这两部分在 $C_{\mathrm{in}}=0/1$ 两条路径之间不再重复制作，只需在中间用单条灰单元递增链修正进位，再共享末级 XOR。
- **Hardware reflection**：当低位进位 $C_{\mathrm{in}}$ 到达明显晚于高位操作数 $A, B$ 时，预计算两条进位分支最有效；代价是每个块需要两套进位/求和硬件与选择 MUX，面积与功耗显著增加。

### Question 5 — Tree Adders and Architecture Trade-Offs

- **(a) $N = 16$（$L = \log_2 16 = 4,\; L-1 = 3$）树形加法器对比表**（按 [Lecture Nineteen 第 31、37 页](../Lecture_Nineteen.pdf#page=31)）：

| 架构 | 分类 $(l, f, t)$ | 逻辑级数 $L+l$ | 最大扇出 $2^f+1$ | 布线轨道 $2^t$ | 单元数（讲义表） |
|---|---|---|---|---|---|
| Brent–Kung | $(3, 0, 0)$ | $7$ | $2$ | $1$ | $32$（$2N$） |
| Sklansky | $(0, 3, 0)$ | $4$ | $9$ | $1$ | $32$（$0.5N\log_2 N$） |
| Kogge–Stone | $(0, 0, 3)$ | $4$ | $2$ | $8$ | $64$（$N\log_2 N$） |

- **(b) 对比与选型**：
  - **逻辑深度**：Sklansky 与 Kogge–Stone 最浅（4 级），Brent–Kung 最深（7 级）。
  - **扇出**：Brent–Kung 与 Kogge–Stone 扇出均被限制在 2，Sklansky 高达 9（会拖慢高扇出节点）。
  - **布线与单元数**：Brent–Kung 与 Sklansky 仅需 1 条轨道、约 32 单元；Kogge–Stone 需 8 条轨道、约 64 单元，布线最拥挤。
  - **选型**：若**布线成本受限**，选 **Brent–Kung**（1 条轨道、扇出仅 2、单元最少）；若**低逻辑深度与低扇出同时重要**，选 **Kogge–Stone**（4 级且最大扇出仅 2）。
- **Hardware reflection**：最快的架构（如 Kogge–Stone）往往伴随大量长互连线、高单元数与高动态功耗，在面积受限或非关键路径上会造成严重的功耗与布线拥塞浪费，因此需按系统性能目标折中。

---

## 第二部分：Datapath and Arithmetic Design（共 6 题）

### 课件截图（第 1–4 页）

![Datapath Tutorial 第1页](课件截图/Tutorial_Datapath/page-01.png)

![Datapath Tutorial 第2页](课件截图/Tutorial_Datapath/page-02.png)

![Datapath Tutorial 第3页](课件截图/Tutorial_Datapath/page-03.png)

![Datapath Tutorial 第4页](课件截图/Tutorial_Datapath/page-04.png)

### Question 1 — Comparators

给定 $A = \mathtt{1011}_2,\; B = \mathtt{0110}_2$：
- **a. 逐位 XNOR 相等比较**：从 MSB（位 3）到 LSB（位 0）依次为 $1\odot 0 = \mathbf{0},\; 0\odot 1 = \mathbf{0},\; 1\odot 1 = \mathbf{1},\; 1\odot 0 = \mathbf{0}$，4 输入 AND 输出为 `0`，故 $A \ne B$。
- **b. 无符号减法比较**：$\overline{A} = \mathtt{0100}_2$，$B - A = B + \overline{A} + 1 = \mathtt{0110} + \mathtt{0100} + 1 = \mathtt{1011}_2$，无进位输出 **$C = 0$**。因 $\overline{C}=1$，故无符号数下 **$A > B$**（$11 > 6$）。
- **c. 4 位有符号补码比较**：
  - 标志位：$C=0,\; Z=0,\; N=1$（结果 `1011` 最高位为 1）。由于 $A$ 为负（$-5$）、$B$ 为正（$+6$），减法 $B - A = (+6)-(-5)=+11$ 超出 4 位补码范围 $[-8,+7]$ 发生正溢出（输入异号且输出符号 $1 \ne B$ 的符号 $0$），故 **$V = 1$**，$S = N \oplus V = 1 \oplus 1 = \mathbf{0}$。
  - 因 $S=0$ 且 $Z=0$（$\overline{S}\cdot\overline{Z}=1$），有符号数下 **$A < B$**（$-5 < +6$）。
  - 原因：最高位 `1` 在无符号下权重 $+8$（使 $A=11>6$），在补码下权重 $-8$（使 $A=-5<6$）。
- **d. 4 位检测器门级电路**：
  - (i) **全 0 检测器**：4 输入 NOR 门，即 $Y_{\mathrm{zero}} = \overline{A_3 + A_2 + A_1 + A_0}$。
  - (ii) **全 1 检测器**：4 输入 AND 门，即 $Y_{\mathrm{ones}} = A_3 \cdot A_2 \cdot A_1 \cdot A_0$。

### Question 2 — Shifters

给定 8 位输入 $X = \mathtt{10110110}_2$：
- **a. 移位 2 位结果**：
  - (1) `LSL 2` = **`11011000`**（低位补 `00`）
  - (2) `LSR 2` = **`00101101`**（高位补 `00`）
  - (3) `ASR 2` = **`11101101`**（高位补符号位 `11`）
  - (4) `ROR 2` = **`10101101`**（移出的低两位 `10` 补到高两位）
- **b. 填充位区别**：逻辑右移高位补 `0`；算术右移高位复制原最高位（符号位）以保持数值符号；循环右移把低位移出的比特回绕填入高位，不丢失任何比特。
- **c. 8 位对数型逻辑右移器（0–7 位）**：串联 3 级 2:1 MUX（共 24 个 MUX）：
  - 第 1 级（控制位 $s_2$）：右移 `4` 位或 `0` 位（高位补 `0`）；
  - 第 2 级（控制位 $s_1$）：右移 `2` 位或 `0` 位（高位补 `0`）；
  - 第 3 级（控制位 $s_0$）：右移 `1` 位或 `0` 位（高位补 `0`）。
- **d. 逻辑右移 5 位**：$5 = \mathtt{101}_2$，因此选中第 1 级（$s_2=1$，移 4 位）与第 3 级（$s_0=1$，移 1 位），第 2 级（$s_1=0$）直通。输出：`10110110` → 移 4 位得 `00001011` → 移 1 位得 **`00000101`**。

### Question 3 — Multi-input Adders

给定 $A=\mathtt{0001}_2(1),\; B=\mathtt{0111}_2(7),\; C=\mathtt{1101}_2(13),\; D=\mathtt{0010}_2(2)$：
- **a. 最小输出位宽**：4 个 4 位无符号数最大和为 $4 \times 15 = 60$，因 $2^5=32 \le 60 < 64=2^6$，最少需 **6 比特**。
- **b. 求和结果**：$1+7+13+2 = 23 = \mathtt{010111}_2$（6 位）。
- **c. 结构框图与 CSA 数量**：4 个操作数需要 $4 - 2 = \mathbf{2}$ 个 3:2 CSA 级联，后接 **1** 个末级 CPA：`{A,B,C} → CSA1 → (S1, C1_shifted) + D → CSA2 → (S2, C2_shifted) → CPA → Sum`。
- **d. 逐级 CSA 向量**（按 6 位零扩展对齐）：
  - **CSA1**（输入 `000001`, `000111`, `001101`）：
    - 本位和 $S_1 = \mathtt{001011}_2$（$11$）
    - 左移进位 $C_1 = \mathtt{001010}_2$（$10$，核验 $11+10=21$）
  - **CSA2**（输入 $S_1=\mathtt{001011}$, $C_1=\mathtt{001010}$, $D=\mathtt{000010}$）：
    - 本位和 $S_2 = \mathtt{000011}_2$（$3$）
    - 左移进位 $C_2 = \mathtt{010100}_2$（$20$，核验 $3+20=23$）
  - **末级 CPA**：$\mathtt{000011} + \mathtt{010100} = \mathtt{010111}_2$（$23$）。
- **e. 原理**：CSA 内部各比特全加器彼此独立、没有横向进位链，因此每级延时仅为 $O(1)$ 的单个全加器延时，把昂贵的全位宽进位传播推迟到最后仅执行一次。

### Question 4 — Unsigned Multipliers

给定 $A = \mathtt{1100}_2 (12),\; B = \mathtt{0101}_2 (5)$：
- **a. 8 位对齐部分积**（按乘数 $B$ 的每一位 $b_j$ 生成 $A\cdot b_j \cdot 2^j$）：
  - $b_0=1$：`00001100`
  - $b_1=0$：`00000000`
  - $b_2=1$：`00110000`
  - $b_3=0$：`00000000`
- **b. 8 位乘积**：`00001100 + 00110000 = 00111100`（十进制 $60 = 12 \times 5$）。
- **c. 4×4 点阵图**：共 4 行、每行 4 个点，第 $j$ 行向左错位 $j$ 列（权重从 $2^0$ 到 $2^7$，每列点数依次为 $1, 2, 3, 4, 3, 2, 1, 0$）。
- **d. CSA + CPA 合并**：各列点数 $\ge 3$ 时用 3:2 CSA（点数为 2 可用半加器）逐层把 4 行部分积压成 2 行（和向量与进位向量），最后送入 1 个 8 位 CPA 算出最终乘积。

### Question 5 — Radix-4 Booth Encoding

6 位补码 $Y = \mathtt{001101}_2 (+13),\; X = \mathtt{001110}_2 (+14)$：
- **a. 重叠三元组**（在 $X$ 右侧补 $x_{-1}=0$，得 `0 0 1 1 1 0 (0)`）：
  - 组 0 $(x_1, x_0, x_{-1}) = \mathtt{100}$
  - 组 1 $(x_3, x_2, x_1) = \mathtt{111}$
  - 组 2 $(x_5, x_4, x_3) = \mathtt{001}$
- **b. Booth 数字与倍数**：
  - 组 0 (`100`)：数字 $-2$，倍数 **$-2Y$**（$-26$）
  - 组 1 (`111`)：数字 $0$，倍数 **$0$**
  - 组 2 (`001`)：数字 $+1$，倍数 **$+Y$**（$+13$）
- **c. 12 位符号扩展并移位**：
  - $+Y = \mathtt{000000001101}_2$，$-Y = \mathtt{111111110011}_2$，$-2Y = \mathtt{111111100110}_2$。
  - $PP_0$（左移 0 位）：`111111100110`（$-26$）
  - $PP_1$（左移 2 位）：`000000000000`（$0$）
  - $PP_2$（左移 4 位）：`000011010000`（$+13 \times 16 = +208$）
- **d. 求和与十进制核验**：
  - 12 位模 $2^{12}$ 求和：`111111100110 + 000011010000 = 000010110110`（舍弃第 13 位溢出进位）。
  - 十进制：$\mathtt{000010110110}_2 = 128 + 32 + 16 + 4 + 2 = 182 = 13 \times 14$，完全一致。
- **e. 解释**：负部分积（如 $-Y, -2Y$）的最高位符号为 `1`，在 12 位加法中必须向高位复制 `1` 才能保证权重正确；基-4 每次编码 2 比特，将部分积行数从 $N$ 减半为 $N/2$。

### Question 6 — Integrated Datapath Design

- **(a) 数据通路与控制**：
  - 比较器计算 $A > B$ 产生 1 位控制信号 `sel`：当 $A > B$ 时 `sel = 1`，2:1 MUX 选通分支 1（`unsigned_multiplier(A, B) >> 2`）；当 $A \le B$ 时 `sel = 0`，2:1 MUX 选通分支 0（`multi_input_adder(A, B, C, D)`）。
- **(b) 最小位宽**：
  - (1) $A \times B$ 最大值 $15 \times 15 = 225 < 256 = 2^8$，需 **8 位**。
  - (2) $A+B+C+D$ 最大值 $4 \times 15 = 60 < 64 = 2^6$，需 **6 位**。
  - (3) 右移 2 位后 $(A\times B)\gg 2$ 最大为 $\lfloor 225/4 \rfloor = 56 < 64$（6 位），与加法结果 6 位恰好一致，故公共输出 $R$ 最小位宽为 **6 位**。
- **(c) 乘法与移位分支**（$A=\mathtt{1100}(12), B=\mathtt{0101}(5), C=\mathtt{0011}(3), D=\mathtt{0010}(2)$）：
  1. $12 > 5$，比较器输出 `sel = 1`，选择乘法右移分支。
  2. 部分积同第 4 题：`00001100 + 00000000 + 00110000 + 00000000 = 00111100`（$60$）。
  3. 逻辑右移 2 位得 6 位结果 $R = \mathtt{001111}_2$（$15$），被丢弃的低两位为 **`00`**。
- **(d) CSA 加法分支**（$A=\mathtt{0011}(3), B=\mathtt{0110}(6), C=\mathtt{0101}(5), D=\mathtt{0010}(2)$）：
  1. $3 \le 6$，比较器输出 `sel = 0`，选择四输入加法分支。
  2. 6 位 CSA 计算：
     - **CSA1**（$A=\mathtt{000011}, B=\mathtt{000110}, C=\mathtt{000101}$）：$S_1 = \mathtt{000000}_2$，左移进位 $C_1 = \mathtt{001110}_2$（$14$）。
     - **CSA2**（$S_1=\mathtt{000000}, C_1=\mathtt{001110}, D=\mathtt{000010}$）：$S_2 = \mathtt{001100}_2$（$12$），左移进位 $C_2 = \mathtt{000100}_2$（$4$）。
     - **末级 CPA**：$\mathtt{001100} + \mathtt{000100} = \mathtt{010000}_2$（$16 = 3+6+5+2$）。
  3. 最终 6 位输出 $R = \mathtt{010000}_2$。

---

## 第三部分：VLSI System Design Tutorial（全课程总复习，共 16 题）

### 课件截图（第 1–9 页）

![VLSI System Design Tutorial 第1页](课件截图/Tutorial_VLSI_Review/page-01.png)

![VLSI System Design Tutorial 第2页](课件截图/Tutorial_VLSI_Review/page-02.png)

![VLSI System Design Tutorial 第3页](课件截图/Tutorial_VLSI_Review/page-03.png)

![VLSI System Design Tutorial 第4页](课件截图/Tutorial_VLSI_Review/page-04.png)

![VLSI System Design Tutorial 第5页](课件截图/Tutorial_VLSI_Review/page-05.png)

![VLSI System Design Tutorial 第6页](课件截图/Tutorial_VLSI_Review/page-06.png)

![VLSI System Design Tutorial 第7页](课件截图/Tutorial_VLSI_Review/page-07.png)

![VLSI System Design Tutorial 第8页](课件截图/Tutorial_VLSI_Review/page-08.png)

![VLSI System Design Tutorial 第9页](课件截图/Tutorial_VLSI_Review/page-09.png)

### Question 1 — VLSI Foundations, Scaling, and Cost

- **(a) 数字系统抽象层次**（自顶向下）：系统规范（System Specification）→ 架构级（Architecture）→ 微架构/RTL（Microarchitecture / Register-Transfer Level）→ 逻辑门级（Logic Gates）→ 晶体管电路级（Transistor Circuits）→ 物理版图级（Physical Layout）。
- **(b) 晶体管集成度提升的利弊**：
  - 利：① 可在单芯片上集成更多功能/核，提高算力与系统集成度；② 缩小互连距离并降低单功能成本。
  - 弊：① 功耗密度与散热急剧上升（Dark Silicon）；② 工艺涨落、漏电与互连 RC 延时主导性能，验证与测试成本飙升。
- **(c) NRE 成本 vs. 制造成本**：**NRE（一次性工程成本）**包含设计、验证、掩膜（Mask）等固定投入，与产量无关；**经常性制造成本（Recurring Cost）**指每片晶圆加工、封装、测试的边际成本，与产量成正比。
- **(d) 良率与单颗良品成本**：
  $$\text{Yield} = \frac{320}{400} = 80\%,\qquad \text{Cost per good die} = \frac{\$6000}{320} = \mathbf{\$18.75}.$$
- **Hardware reflection**：芯片面积增大不仅使单晶圆可切出的裸片数减少，还会增加落入缺陷的概率、指数级拉低良率；两者叠加导致单颗良品成本急剧上升。

### Question 2 — CMOS Fabrication, Layout, and Design Flow

- **(a) CMOS 反相器剖面图要点**：p 型衬底（接 GND）中直接制作 nMOS 的 $n^+$ 源/漏区；右侧制作 n 阱（接 $V_{DD}$），在其中制作 pMOS 的 $p^+$ 源/漏区；两管上方覆盖薄栅氧与多晶硅栅极（连在一起作输入 $A$），通过金属接触孔连接漏极作为输出 $Y$。
- **(b) 棒图（Stick Diagram）要点**：顶部水平金属 1 线为 $V_{DD}$ 轨，底部为 GND 轨；上方水平 p-diffusion 条、下方水平 n-diffusion 条；垂直一条多晶硅线同时穿过两条有源区形成输入栅极，右侧金属线连接两管漏极引出输出。
- **(c) 工艺步骤排序**：形成阱（Form wells）→ 图形化各层/栅极（Pattern layers）→ 形成源漏区（Form source/drain regions）→ 刻蚀接触孔（Create contacts）→ 淀积并图形化金属互连（Deposit and pattern metal）。
- **(d) 数字设计流程与 DRC 位置**：规范定义 → RTL/逻辑设计与功能验证 → 逻辑综合 → 物理设计（布局布线/版图绘制）→ **设计规则检查（DRC）**与版图原理图一致性检查（LVS）→ 寄生提取与后仿真 → 流片制造。DRC 位于物理版图完成后、流片之前。
- **Hardware reflection**：若衬底或 n 阱悬空，寄生体二极管可能正偏导通，触发危险的**闩锁效应（Latch-up）**，并使阈值电压 $V_t$ 随浮空电位漂移。

### Question 3 — Static CMOS Logic Design

- **(a) NAND2 与 NOR2 晶体管电路**：
  - **NAND2**：PUN 为两个**并联** pMOS（接 $V_{DD}$），PDN 为两个**串联** nMOS（接 GND）。
  - **NOR2**：PUN 为两个**串联** pMOS（接 $V_{DD}$），PDN 为两个**并联** nMOS（接 GND）。
- **(b) 稳态输出连接**：
  - **NAND2**：`(0,0), (0,1), (1,0)` 时 PUN 导通、PDN 截止，输出接 $V_{DD}$（`1`）；`(1,1)` 时 PDN 导通、PUN 截止，输出接 GND（`0`）；稳态下永远不会出现两者同时导通或同时截止（即无“neither”）。
  - **NOR2**：`(0,0)` 时接 $V_{DD}$（`1`）；`(0,1), (1,0), (1,1)` 时接 GND（`0`）；同样不存在“neither”。
- **(c) 复合门 $Y = \overline{(A+B)C + DE}$**：
  - **PDN**（$Y=0 \iff (A+B)C + DE = 1$）：$A, B$ **并联**后与 $C$ **串联**形成左支路，再与（$D, E$ **串联**的右支路）**并联**接地。
  - **PUN**（PDN 的对偶）：左支路为（$A, B$ **串联**后与 $C$ **并联**），再与（$D, E$ **并联**的右支路）**串联**接 $V_{DD}$。
- **(d) 真值表逻辑**：当且仅当 `(A|B)&C == 1` 或 `D&E == 1` 时输出 $Y = 0$，其余情况 $Y = 1$（共 32 种组合中，令 $(A+B)C=1$ 有 $3\times 1\times 4=12$ 种，令 $DE=1$ 有 $8$ 种，交集 $3\times 1\times 1=3$ 种，故 $Y=0$ 共 $12+8-3=17$ 行，$Y=1$ 共 $15$ 行）。
- **Hardware reflection**：互补结构保证稳态下 PUN 与 PDN 互斥导通，既实现任意反相布尔逻辑，又消除了 $V_{DD}$ 到 GND 的直流通路，使静态功耗极低。

### Question 4 — MOS Capacitor and Ideal MOSFET

- **(a) p 型 MOS 电容三区**：
  - $V_G < 0$（**积累**）：栅极负电吸引多子空穴聚集在氧化层下方。
  - $0 < V_G < V_t$（**耗尽**）：栅极正电排斥空穴，留下负电受主离子形成耗尽层。
  - $V_G > V_t$（**反型**）：表面电势足够高，吸引少子电子形成 $n$ 型导电反型层。
- **(b) 线性区电流**：$V_{GS}-V_t = 1.2 - 0.6 = 0.6\text{ V}$，因 $V_{DS} = 0.3\text{ V} < 0.6\text{ V}$，管子处于**线性区**。
  $$I_{DS} = 200\times 10^{-6}\times\left[0.6\times 0.3 - \frac{0.3^2}{2}\right] = 200\times(0.18 - 0.045)\;\mu\text{A} = \mathbf{27.00\;\mu\text{A}}.$$
- **(c) 理想饱和电流与条件**：饱和条件为 **$V_{DS} \ge V_{GS} - V_t = 0.6\text{ V}$**。
  $$I_{D,\mathrm{sat}} = \frac{200\times 10^{-6}}{2}(1.2 - 0.6)^2 = 100\times 0.36\;\mu\text{A} = \mathbf{36.00\;\mu\text{A}}.$$
- **Hardware reflection**：栅极与衬底之间隔着绝缘二氧化硅，垂直电场穿透氧化层感应出表面反型载流子，从而无需直流栅电流即可调控沟道电导。

### Question 5 — Nonideal Transistors and Variation

- **(a) & (b) 非理想效应与后果配对**：
  - **迁移率退化（Mobility degradation）**、**速度饱和（Velocity saturation）** $\to$ **驱动电流减小（Reduced drive current）**。
  - **沟道长度调制（Channel-length modulation）** $\to$ **饱和电流随 $V_{DS}$ 增大（Increased saturation current with $V_{DS}$）**。
  - **体效应（Body effect）** $\to$ **衬偏使阈值电压升高（Increased $V_t$ with body bias）**。
  - **DIBL（漏致势垒降低）** $\to$ **关态漏电增大（Increased off-state leakage）**。
- **(c) 工艺角含义**：两位字母分别代表 **nMOS** 与 **pMOS** 的速度：`T`（Typical 典型）、`F`（Fast 快，低 $V_t$/薄栅氧/短 $L$）、`S`（Slow 慢）。因此 `TT` 全典型，`FF` 全快，`SS` 全慢，`FS` 快 N 慢 P，`SF` 慢 N 快 P。
- **(d) 最坏情况检查**：**SS + 低压 + 高温** 使晶体管最慢，用于检查 **Setup（最高频率）**；**FF（+ 高压）** 使器件最快且漏电最大，用于检查 **Hold 违例**与最大漏电功耗。
- **Hardware reflection**：极短的沟道长度 $L$、极薄的栅氧 $t_{\mathrm{ox}}$ 与高横向/纵向电场以及温度/电压波动共同放大了上述二阶效应。

### Question 6 — DC Response and Noise Margins

给定 $V_{OH}=1.8\text{ V},\; V_{OL}=0.1\text{ V},\; V_{IH}=1.2\text{ V},\; V_{IL}=0.6\text{ V}$：
- **(a) 噪声容限**：
  $$NM_H = V_{OH} - V_{IH} = 1.8 - 1.2 = \mathbf{0.6\text{ V}},\qquad NM_L = V_{IL} - V_{OL} = 0.6 - 0.1 = \mathbf{0.5\text{ V}}.$$
- **(b) VTC 曲线要点**：横轴 $V_{\mathrm{in}}$、纵轴 $V_{\mathrm{out}}$，低输入段输出维持在 $V_{OH}=1.8\text{ V}$，斜率为 $-1$ 的两点标出 $(V_{IL}=0.6, V_{OH})$ 与 $(V_{IH}=1.2, V_{OL})$，其间为高增益过渡区（Transition region），高输入段输出贴近 $V_{OL}=0.1\text{ V}$。
- **(c) 电平恢复（Level Restoration）**：由于过渡区增益 $|dV_{\mathrm{out}}/dV_{\mathrm{in}}| > 1$，即使输入受噪声干扰偏离理想轨（只要仍在 $0 \sim V_{IL}$ 或 $V_{IH} \sim V_{DD}$ 内），输出都会被再生拉回更接近 $V_{OH}$ 或 $V_{OL}$ 的合法逻辑电平。
- **(d) 开关瞬间直通电流（Short-circuit current）**：当输入处于 $V_{tn} < V_{\mathrm{in}} < V_{DD} - |V_{tp}|$ 的过渡区间时，nMOS 与 pMOS **同时导通**，形成从 $V_{DD}$ 到 GND 的短暂直流通路。
- **Hardware reflection**：实际互连存在串扰、电源压降（IR drop）与热噪声，噪声容限保证了信号在多级传输中不会因轻微扰动而发生逻辑误判。

### Question 7 — RC Delay and Manual Transient Analysis

给定 $R = 8\text{ k}\Omega,\; C = 50\text{ fF}$：
- **(a) 时间常数**：$RC = 8\times 10^3 \times 50\times 10^{-15} = \mathbf{400\text{ ps}}$（$0.40\text{ ns}$）。
- **(b) 50% 传播延时**：$t_p \approx 0.69\,RC = 0.69 \times 400 = \mathbf{276\text{ ps}}$。
- **(c) 放电曲线要点**：$v(t) = V_{DD}e^{-t/RC}$，从 $t=0$ 处的 $V_{DD}$ 指数衰减至 $0$，在 $t = 276\text{ ps}$ 处标出 $0.5\,V_{DD}$。
- **(d) 电容翻倍**：延时与 $C$ 成线性正比，电容翻倍至 $100\text{ fF}$ 时，延时约翻倍至 **$552\text{ ps}$**。
- **Hardware reflection**：真实负载电容由下级扇出晶体管**栅电容**、本级漏区**扩散电容**以及互连**金属导线电容**三部分构成。

### Question 8 — Logical Effort and a Fully Specified Logic Path

路径 `INV → NAND2 → NOR2 → INV`（4 级，$C_{\mathrm{in}}=3,\; C_L=192,\; \tau=10\text{ ps}$）：
- **(a) 路径努力**：
  - $G = 1 \times \frac{4}{3} \times \frac{5}{3} \times 1 = \frac{20}{9} \approx \mathbf{2.222}$
  - $H = \frac{192}{3} = \mathbf{64}$
  - $F = GH = \frac{20}{9} \times 64 = \frac{1280}{9} \approx \mathbf{142.222}$
  - $\hat{f} = F^{1/4} \approx \mathbf{3.4534}$
- **(b) 路径延时**：
  - $\sum p_i = 1 + 2 + 2 + 1 = 6$
  - $D \approx 4\hat{f} + 6 = 4(3.4534) + 6 \approx \mathbf{19.81\;\tau} = \mathbf{198.1\text{ ps}}$。
- **(c) 倒推各级输入电容**（$C_{\mathrm{in},i} = g_i C_{\mathrm{out},i}/\hat{f}$）：
  - 末级 INV：$C_{\mathrm{in},4} = \frac{1 \times 192}{3.4534} = \mathbf{55.60}$ 单位
  - NOR2：$C_{\mathrm{in},3} = \frac{(5/3)\times 55.60}{3.4534} = \mathbf{26.83}$ 单位
  - NAND2：$C_{\mathrm{in},2} = \frac{(4/3)\times 26.83}{3.4534} = \mathbf{10.36}$ 单位
  - 首级 INV：$C_{\mathrm{in},1} = \frac{1\times 10.36}{3.4534} = \mathbf{3.00}$ 单位（与给定一致）。
- **(d) 相对尺寸**（以首级 INV = 1 为基准，即电容除以 3）：
  - INV1 : NAND2 : NOR2 : INV2 = **$1 : 3.45 : 8.94 : 18.53$**。
- **Hardware reflection**：电气努力 $H = C_L/C_{\mathrm{in}}$ 衡量需要驱动的负载放大倍数；若用单级最小尺寸门直接驱动大负载，延时随 $H$ 线性爆炸（$64\tau$），而分成多级几何级数放大可把延时降至 $O(\log H)$。

### Question 9 — Power and Energy

给定 $C = 20\text{ pF},\; \alpha = 0.1,\; V_{DD} = 1.2\text{ V},\; f = 100\text{ MHz}$：
- **(a) 开关功耗**：
  $$P_{\mathrm{switching}} = 0.1 \times (20\times 10^{-12}) \times 1.2^2 \times (100\times 10^6) = \mathbf{0.288\text{ mW}}\;(288\;\mu\text{W}).$$
- **(b) 降压至 $0.9\text{ V}$**：功耗按电压平方缩放，缩放因子为 $(0.9/1.2)^2 = 0.75^2 = \mathbf{0.5625}$（功耗降至 **56.25%**，即下降 43.75%）。
- **(c) 动态 vs. 静态功耗**：动态功耗仅在节点充放电跳变时消耗；静态功耗在电路静止时持续存在，主要物理来源包括**亚阈值漏电（Subthreshold leakage）**、**栅氧化层隧穿漏电（Gate leakage）**与**结反偏漏电（Junction leakage）**（以及有比逻辑的直流静态电流）。
- **(d) 降功耗手段**：时钟门控把空闲模块的等效活动因子 $\alpha$ 与时钟电容切换降至 0；缩小晶体管与短连线直接减小 $C$；改进编码或减少毛刺可降低 $\alpha$。
- **Hardware reflection**：充电周期中一半能量储存在负载电容的电场中、另一半耗散在 pMOS 沟道电阻上；放电周期中电容储存的能量全部耗散在 nMOS 沟道电阻上（总计 $CV_{DD}^2$ 全部变成热）。

### Question 10 — Interconnect, Delay, and Crosstalk

给定方块电阻 $0.10\;\Omega/\square$，长 $1\text{ mm}=1000\;\mu\text{m}$，宽 $0.125\;\mu\text{m}$，单位电容 $0.2\text{ fF}/\mu\text{m}$，$R_D=2\text{ k}\Omega$，$C_L=20\text{ fF}$：
- **(a) 方块数与导线电阻**：
  $$N_{\square} = \frac{1000}{0.125} = \mathbf{8000},\qquad R_W = 0.10 \times 8000 = \mathbf{800\;\Omega}.$$
- **(b) 导线总电容**：$C_W = 0.2\text{ fF}/\mu\text{m} \times 1000\;\mu\text{m} = \mathbf{200\text{ fF}}$。
- **(c) Elmore 远端延时**：
  $$t \approx 2000\times(200 + 20)\text{ fF} + 800\times\left(\frac{200}{2} + 20\right)\text{ fF} = 440\text{ ps} + 96\text{ ps} = \mathbf{536\text{ ps}}.$$
- **(d) 容性串扰**：
  $$\Delta V_V = \frac{C_C}{C_C + C_V}\Delta V_A = \frac{20}{20 + 80}\times 1\text{ V} = \mathbf{0.20\text{ V}}.$$
- **Hardware reflection**：导线虽不做布尔运算，却贡献了显著的分布式 $RC$ 延时、$C_W V_{DD}^2$ 充放电功耗以及邻线串扰毛刺，在深亚微米工艺下往往超越门延时成为性能瓶颈。

### Question 11 — Logic Families and Pass-Transistor Circuits

- **(a) 传输门 2:1 MUX**：两路 CMOS 传输门并联输出到 $Y$；输入 $D_0$ 经由 $\overline{S}$（接 nMOS 栅）和 $S$（接 pMOS 栅）控制的 TG，输入 $D_1$ 经由 $S$（接 nMOS 栅）和 $\overline{S}$（接 pMOS 栅）控制的 TG。
- **(b) nMOS 传 1 退化**：当 nMOS 传高电平 $V_{DD}$ 时，随着源极升至 $V_{DD}-V_{tn}$，栅源电压 $V_{GS}$ 降到 $V_{tn}$ 管子截止，因此只能传出弱 `1`（$V_{DD}-V_{tn}$）；传输门并联了一个擅长传强 `1` 的 pMOS，实现轨到轨（Rail-to-rail）传输。
- **(c) 静态 CMOS / 伪 nMOS / 动态逻辑对比**：静态 CMOS 无静态功耗、噪声容限最大；伪 nMOS 省去庞大 PUN 但静态持续耗电且需严格控制尺寸比；动态逻辑速度极快、管数少，但噪声容限低且受时钟与漏电限制。
- **(d) 动态门两相与 Foot / Keeper**：$\phi=0$ 预充（Precharge）将动态节点拉至 $V_{DD}$；$\phi=1$ 求值（Evaluate）根据下拉网络决定是否放电。**Foot 管**在预充期切断下拉通路防止短路；**Keeper（弱上拉管）**在求值期节点应保持高电平时补充漏电与电荷共享损失。
- **(e) 电荷共享与级联风险**：若下拉网络内部节点电容在求值前为 0、求值时导通，会与输出动态节点分压拉低高电平（Charge sharing）；由于动态门输出在求值期只能单调由 1 变 0、不能由 0 变 1，若直接级联，前级预充为 1 在求值初期会错误触发后级放电，必须加静态反相器构成**多米诺（Domino）**逻辑。
- **(f) CPL 优缺点**：优点是全 nMOS 网络输入电容小、速度较快且自然提供互补输出；缺点是需要双轨布线与电平恢复器，面积与静态/开关功耗较大。

### Question 12 — Sequential Circuits and Timing

- **(a) D 锁存器与主从触发器**：时钟 $CLK=1$ 时传输门导通，D 锁存器**透明**（$Q$ 跟随 $D$）；$CLK=0$ 时反馈环锁存旧值，呈**不透明**状态。将两个极性相反的 D 锁存器（负电平透明主锁存器 + 正电平透明从锁存器）串联即构成上升沿触发的主从 D 触发器。
- **(b) 时序参数**：$t_{\mathrm{setup}}$（沿前数据必须稳定的最小时间）、$t_{\mathrm{hold}}$（沿后数据必须保持稳定的最小时间）、$t_{pcq}$（沿到输出稳定最慢传播延时）、$t_{ccq}$（沿到输出最早开始变化污染延时）。
- **(c) 零偏斜检查**（$T=1.00,\; t_{pcq}=0.10,\; t_{pd}=0.72,\; t_{\mathrm{setup}}=0.08,\; t_{ccq}=0.03,\; t_{cd}=0.02,\; t_{\mathrm{hold}}=0.04$ ns）：
  - **Setup**：$0.10 + 0.72 + 0.08 = \mathbf{0.90\text{ ns}} \le 1.00\text{ ns}$（**通过**，余量 $0.10\text{ ns}$）。
  - **Hold**：$0.03 + 0.02 = \mathbf{0.05\text{ ns}} \ge 0.04\text{ ns}$（**通过**，余量 $0.01\text{ ns}$）。
- **(d) 正偏斜 $t_{\mathrm{skew}} = +0.03\text{ ns}$**：
  - **Setup**：$0.90 \le 1.00 + 0.03 = 1.03\text{ ns}$（**通过**，余量增至 $0.13\text{ ns}$）。
  - **Hold**：$0.05 \ge 0.04 + 0.03 = 0.07\text{ ns}$ 不成立！（**违例**，缺少 $0.02\text{ ns}$）。
- **(e) Setup vs. Hold 修复**：Setup 约束包含周期 $T$，因此降频（增大 $T$）即可修复；Hold 约束不含 $T$，是在同一时钟沿附近发生的快路径竞争，降频完全无效。
- **Hardware reflection**：时钟树走线长度不对称、缓冲器工艺角失配或电源噪声会导致芯片不同位置的触发器收到时钟沿的时刻不同。

### Question 13 — Memories and Programmable Logic

16 字 × 8 位存储器：
- **(a) 地址线与总比特数**：$16 = 2^4$ 需 **4 根地址线**；总存储量为 $16 \times 8 = \mathbf{128\text{ bits}}$。
- **(b) 存储器框图**：4-to-16 行译码器驱动 16 条字线（WL）→ 16×8 存储单元阵列 → 8 对位线（BL/$\overline{\text{BL}}$）→ 灵敏放大器（Sense Amplifier）→ 输出缓冲/锁存通路。
- **(c) 6T SRAM 读写**：核心为两只交叉耦合反相器 + 两只由字线 WL 控制的 nMOS 存取管。**读**：位线预充至 $V_{DD}$，拉高 WL 后存储 `0` 一侧的位线被微弱下拉，由灵敏放大器放大读出（要求下拉管强于存取管以防读翻转）；**写**：将待写数据及反相数据强驱到 BL/$\overline{\text{BL}}$ 上，拉高 WL 后强行覆盖交叉耦合反相器状态（要求存取管强于上拉 pMOS）。
- **(d) 五类存储对比**：SRAM（6T 静态锁存，快、作 Cache）；DRAM（1T1C 电容，高密度、需周期刷新、作主存）；ROM（非易失只读，存固定代码/真值表）；CAM（内容寻址，按数据并行匹配返回地址，作 TLB）；PLA（可编程与/或阵列，实现积之和组合逻辑）。
- **(e) PLA vs. ROM 与串行存储**：ROM 必须把 $n$ 输入的所有 $2^n$ 个最小项全部译码存储，而 PLA 只针对逻辑函数实际包含的有限个乘积项分配行，因此通常行更少。串行访问结构如**移位寄存器（Shift Register）**或 **FIFO**。

### Question 14 — Reliability and Testability

给定 $n_1 = A\cdot B,\; Y = n_1 + C$：
- **(a) 检测 $n_1$ SA0**：令 $A=1, B=1, C=0$（即 **`110`**）。无故障时 $n_1=1 \implies Y=1$；若 $n_1$ SA0，则 $Y=0$。
- **(b) 检测 $n_1$ SA1**：令 $C=0$ 且 $(A,B)\in\{(0,0),(0,1),(1,0)\}$（例如 **`000`**）。无故障时 $n_1=0 \implies Y=0$；若 $n_1$ SA1，则 $Y=1$。
- **(c) 可控性与可观测性**：可控性指从外部输入把内部节点置 0/1 的难易程度，可观测性指从外部输出看到内部节点状态的难易程度；时序电路状态隐藏在触发器中，往往需要多拍状态转移才能到达并传出故障，因而远比组合逻辑难测。
- **(d) DFT 手段**：**Scan** 把触发器串成移位链直接读写内部状态；**BIST** 用片上 LFSR 产生伪随机激励并压缩特征码自检；**Boundary Scan（JTAG）**通过 5 引脚接口测板级焊点并接入内部扫描链。
- **(e) 软错误 vs. 硬失效**：**软错误（Soft error）**如高能粒子辐射导致的单粒子翻转（SEU，不损坏硬件、重写可恢复）；**硬失效（Hard failure）**如电迁移（Electromigration）、热载流子注入（HCI）、NBTI 或栅氧击穿（TDDB）造成的永久性物理损伤。

### Question 15 — Datapath Units and Arithmetic

- **(a) 比较器**：无符号 $A=\mathtt{1101}_2(13) > B=\mathtt{0110}_2(6)$。相等比较器：4 个 XNOR 逐位比较 $A_i, B_i$，输出接 4 输入 AND。
- **(b) 4 位移位**（$X=\mathtt{1011}_2$）：
  - `LSR 1` = **`0101`**（高位补 0）
  - `ASR 1` = **`1101`**（高位补符号位 `1`）
  - `ROR 1` = **`1101`**（低位 `1` 回绕到最高位）
  - `LSL 1` = **`0110`**（低位补 0）
- **(c) 多输入加法**：`0001 + 0111 + 1101 + 0010 = 23 = 010111_2`，最小位宽 **6 位**（见第二部分第 3 题详解）。
- **(d) 基-4 Booth 乘法**（$X=\mathtt{110011}_2 = -13,\; Y=\mathtt{000111}_2 = +7$）：
  - 右补 $x_{-1}=0$ 得 `1 1 0 0 1 1 (0)`：
    - 组 0 $(x_1, x_0, x_{-1}) = \mathtt{110} \implies \mathbf{-Y}$（左移 0 位，$-7$）
    - 组 1 $(x_3, x_2, x_1) = \mathtt{001} \implies \mathbf{+Y}$（左移 2 位，$+7\times 4=+28$）
    - 组 2 $(x_5, x_4, x_3) = \mathtt{110} \implies \mathbf{-Y}$（左移 4 位，$-7\times 16=-112$）
  - 核验：$-7 + 28 - 112 = \mathbf{-91} = (-13)\times 7$，完全一致。
- **(e) 加法器对比**：CRA 结构最简单、面积最小但延时 $O(N)$；Carry-Skip（$O(\sqrt{N})$）、CLA/Tree（$O(\log N)$）与 Carry-Select 用更多逻辑门、缓冲或布线轨道换取更低进位延时。

### Question 16 — Integrated Mobile-Processor Capstone

- **(a) 系统框图要点**：地址寄存器 $\to$ **4-to-16 译码器（INV → NAND2 → NOR2 → 字线驱动 INV）→ 字线导线 → 16×8 SRAM** $\to$ 操作数寄存器 $A$（与寄存器 $B$ 共同进入 8 位 ALU）$\to$ 结果寄存器 $\to$ 写回 SRAM 数据输入口。关键路径按题目要求标在读周期路径上。
- **(b) 译码器前 3 级逻辑努力**（`INV → NAND2 → NOR2`，$C_{\mathrm{in}}=6\text{ fF},\; C_L=120\text{ fF},\; \tau=10\text{ ps}$）：
  - $G = 1 \times \frac{4}{3} \times \frac{5}{3} = \frac{20}{9} \approx \mathbf{2.222}$，$H = \frac{120}{6} = \mathbf{20}$，$F = GH = \frac{400}{9} \approx \mathbf{44.444}$。
  - $\hat{f} = F^{1/3} \approx \mathbf{3.5422}$。
  - $\sum p_i = 1 + 2 + 2 = 5$，故 $D \approx 3\hat{f} + 5 = \mathbf{15.63\;\tau} \implies t_{\mathrm{decoder}} = \mathbf{156.27\text{ ps}}$（$0.1563\text{ ns}$）。
  - 倒推输入电容：$C_{\mathrm{NOR2}} = \frac{(5/3)\times 120}{3.5422} = \mathbf{56.46\text{ fF}}$；$C_{\mathrm{NAND2}} = \frac{(4/3)\times 56.46}{3.5422} = \mathbf{21.25\text{ fF}}$；$C_{\mathrm{INV}} = \frac{1\times 21.25}{3.5422} = \mathbf{6.00\text{ fF}}$。
- **(c) 字线 Elmore 延时**：
  $$t_{\mathrm{wire}} \approx 500\times(200+40)\text{ fF} + 800\times\left(\frac{200}{2}+40\right)\text{ fF} = 120\text{ ps} + 112\text{ ps} = \mathbf{232.0\text{ ps}}\;(0.2320\text{ ns}).$$
  - 从地址寄存器输出到字线有效总延时：$t_{\mathrm{decoder}} + t_{\mathrm{wire}} = 156.27 + 232.0 = \mathbf{388.27\text{ ps}}$。
  - **模型局限**：Elmore 延时是一阶集总近似，忽略了信号输入斜率（Slope）、高阶极点以及相邻字线/位线之间的容性串扰。
- **(d) 第 1 周期读至 ALU 时序检查**（$f = 500\text{ MHz} \implies T = 2.00\text{ ns}$）：
  - $t_{\mathrm{path}} = 0.10 + 0.1563 + 0.2320 + 0.60 + 0.45 = \mathbf{1.5383\text{ ns}}$。
  - $T_{\mathrm{available}} = 2.00 - 0.08 = \mathbf{1.9200\text{ ns}}$。
  - **结论**：$1.5383\text{ ns} \le 1.9200\text{ ns}$，**满足时序要求**，时序余量（Slack）为 $1.9200 - 1.5383 = \mathbf{0.3817\text{ ns}}$（约 $382\text{ ps}$）。
- **(e) 能耗与基准指标对比**（$V_{DD}=1.0\text{ V}$）：
  - **每次操作动态能耗**：$E_{\mathrm{dyn}} = (0.25\times 0.30 + 0.50\times 0.50 + 0.30\times 0.20)\times 1.0^2 = 0.075 + 0.250 + 0.060 = \mathbf{0.385\text{ pJ/op}} \le 0.50\text{ pJ/op}$（**达标**）。
  - **吞吐率**（每 2 个周期完成 1 次操作）：$\text{Throughput} = \frac{500\text{ MHz}}{2} = \mathbf{250\text{ Moperations/s}} < 300\text{ Moperations/s}$（**未达标**！可通过流水线化改为每周期 1 次操作，或利用 $0.382\text{ ns}$ 余量提升主频至 $\ge 600\text{ MHz}$）。
  - **静态漏电功耗**：$P_{\mathrm{static}} = 20\;\mu\text{A} \times 1.0\text{ V} = \mathbf{20\;\mu\text{W}}$。
- **(f) 纸面测试计划**（`A = 11111111`, `B = 00000001`）：
  - `ADD`：`00000000`（8 位回卷，产生进位 `1`）；`AND`：`00000001`；`XOR`：`11111110`；`LSR 1`：`01111111`。
  - 额外译码器/存储故障测试用例：① **步行 1/0 与全 0/全 1 地址模式（March test）**：向不同地址写入唯一标识数据（如地址号本身）后逐一读回，可揭露行译码器地址线固定或双选故障；② **棋盘格（Checkerboard `01010101` / `10101010`）**：相邻单元写入相反电平后反相读写，可揭露位线/单元间桥接短路与耦合故障。
- **(g) 基准评估与全课串联**：评估处理器数据通路应同时报告时钟频率、吞吐率（Mops/s）、单次操作能耗（pJ/op）、能量延时积（EDP）、漏电功耗与面积。本题把全课程五大环节串联在一起：译码器尺寸优化对应**逻辑努力**，长字线驱动对应 **Elmore 寄生 RC**，读至 ALU 路径对应 **Setup 时序约束**，各模块活动因子对应**动态/静态功耗**，16×8 SRAM 对应**存储阵列设计**，而测试向量则对应 **DFT 与故障覆盖**。
