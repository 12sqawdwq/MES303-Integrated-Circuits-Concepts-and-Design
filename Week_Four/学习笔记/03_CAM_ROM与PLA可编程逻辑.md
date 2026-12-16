# 03 · CAM、ROM 与 PLA 可编程逻辑

来源：[Lecture_Fifteen.pdf](../Lecture_Fifteen.pdf)，31 页（原课件标注为 `Lecture 20: CAMs, ROMs, PLAs`）。

[返回目录](README.md)

## 1. 内容可寻址存储器（CAM）如何按数据匹配？〔pp. 3–5〕

### 课件截图

![Lecture Fifteen 第4页：10T CAM 单元电路](课件截图/Lecture_Fifteen/page-04.png)

![Lecture Fifteen 第5页：CAM 匹配操作与 Miss 线结构](课件截图/Lecture_Fifteen/page-05.png)

### 中文解释

**内容可寻址存储器（Content-Addressable Memory, CAM）**是普通 SRAM 的扩展：除了常规按地址读写外，还支持**按数据键（key）并行查找**，输出所有包含该键的字是否匹配（`match`）。它常用于 CPU TLB、高速缓存标签比对和网络路由器查表。

**10T CAM 单元（p. 4）**：在标准 6T SRAM 单元基础上增加 4 个 nMOS 匹配晶体管（面积约 $56\times 43\,\lambda$），将存储节点 `cell` / `cell_b` 与位线 `bit` / `bit_b` 做“异或非（XNOR）”比较来控制匹配线 `match`。

**匹配操作流程（p. 5）**：
1. 保持所有字线 `wordline` 为低（不读写单元）。
2. 将所有行的 `matchline` 预充为高电平。
3. 把待查找的键值（key）放到位线 `bit` / `bit_b` 上。
4. 若某一行中**哪怕只有 1 位不匹配**，该位的串联匹配管就会导通，把该行 `matchline` 拉低；只有整行每一位都匹配时，`matchline` 才保持高电平。
5. 所有行的 `matchline` 接到一个 **Pseudo-nMOS NOR 门**上形成 `miss` 线：只要没有任何一行匹配（所有 `matchline=0`），`miss` 线就输出高电平。

### 原理深入

**匹配管为什么接成两组串联支路？〔补充〕**
看第 4 页电路图：左侧两管串联（分别由 `bit` 和 `cell_b` 控制），右侧两管串联（分别由 `bit_b` 和 `cell` 控制）。
- 当搜索键与单元存储值**相同**（`bit=1, cell=1` 或 `bit=0, cell=0`）时，两组串联管中**至少有一管关断**，两条支路均不导通，`matchline` 保持预充高电平。
- 当搜索键与存储值**不同**（`bit=1, cell=0` 即 `cell_b=1`；或 `bit=0` 即 `bit_b=1, cell=1`）时，其中一条串联支路两管同时导通，把 `matchline` 拉到地。

### Ref

- **原课件**：[Lecture Fifteen，PDF 第 3–5 页](../Lecture_Fifteen.pdf#page=3)。
- **延伸**：[WH4：第 20 章 CAMs, ROMs, and PLAs](README.md#ref-wh4)。

## 2. 掩膜 ROM 的点图与 Pseudo-nMOS NOR 结构是什么？〔pp. 6–10〕

### 课件截图

![Lecture Fifteen 第7页：4-word × 6-bit 掩膜 ROM 示例与点图](课件截图/Lecture_Fifteen/page-07.png)

### 中文解释

**只读存储器（ROM）**是非易失性（Nonvolatile）的，掉电后数据不丢失。**掩膜编程 ROM（Mask-programmed ROM）**每位只需 **1 个晶体管**：交叉点处有晶体管还是无晶体管，就决定了存储 `1` 还是 `0`。单元尺寸仅 $12\times 8\,\lambda$，约为 SRAM 的 $1/10$（p. 8），行译码器必须与紧凑的 ROM 行高**节距匹配**（每字仅一条走线空间，pp. 9–10）。

### 原理深入

**为什么第 7 页点图中“黑点（有 nMOS 管）”表示输出 `1`？〔补充〕**
观察第 7 页左图：
- 每条位线顶部有一个**弱 Pseudo-nMOS pMOS 上拉管**，底部接一个**反相器**输出 $Y_5\dots Y_0$（本质上是 6 个 4 输入 Pseudo-nMOS NOR 门）。
- 当某条字线被 `2:4 DEC` 选中（拉高）时：
  - 若交叉点**有 nMOS 管（对应右图黑点）**，该管导通把位线拉低（0），经底部反相器后输出 $Y_i = 1$。
  - 若交叉点**无 nMOS 管**，弱 pMOS 上拉使位线保持高（1），经反相器后输出 $Y_i = 0$。
- 验证 Word 0（最上面一行）`010101`：从左到右 $Y_5=0, Y_4=1, Y_3=0, Y_2=1, Y_1=0, Y_0=1$，黑点恰好在 $Y_4, Y_2, Y_0$ 三列上，完全吻合！

### Ref

- **原课件**：[Lecture Fifteen，PDF 第 6–10 页](../Lecture_Fifteen.pdf#page=6)。
- **练习**：[08 Tutorial 2 Exercise 3](08_Tutorial解析.md)。

## 3. PROM、EPROM 与 NAND Flash 如何实现可编程与擦除？〔pp. 11–14〕

### 课件截图

![Lecture Fifteen 第11页：浮栅晶体管（Floating Gate）结构](课件截图/Lecture_Fifteen/page-11.png)

### 中文解释

- **PROM（一次可编程 ROM）**：每个交叉点都制造晶体管，出厂后通过烧断熔丝（fuse）禁用不需要的管子。
- **EPROM / EEPROM / Flash（电可编程 ROM）**：在常规栅极与沟道之间增加一层被绝缘氧化层包围的**浮栅（Floating Gate）**。
- **Flash 编程与擦除（p. 12）**：浮栅上储存的电荷量改变了晶体管阈值电压 $V_t$：
  - **Logic 1（负 $V_t$）**：加高衬底电压使电子从浮栅隧穿回衬底，完成**擦除（Erase to 1）**。
  - **Logic 0（正 $V_t$）**：加高栅极电压使电子注入浮栅，完成**编程（Program to 0）**。
- **NAND Flash（pp. 13–14）**：串联结构实现极高密度与极低每比特成本，但受限于结构特性：**按页（Page）编程，按块（Block）擦除**。例如第 14 页 64 Gb NAND Flash 示例采用每单元 4 bit（多级 $V_t$，即 QLC）、每串 64 个单元、每页 64K 单元、每块 256 页。

### 原理深入

〔补充〕**为什么 Flash 要区分“按页写、按块擦”？**
擦除需要加高衬底（或源线/阱）电压进行 Fowler-Nordheim 隧穿，整个存储块共享同一阱区，因此只能整块一起擦成全 `1`；写入时则可以通过字线/位线组合选择单个页将部分比特从 `1` 编程为 `0`。

### Ref

- **原课件**：[Lecture Fifteen，PDF 第 11–14 页](../Lecture_Fifteen.pdf#page=11)。

## 4. 如何用 ROM 实现组合逻辑与有限状态机（RoboAnt）？〔pp. 15–25〕

### 课件截图

![Lecture Fifteen 第15页：用 ROM 查找表实现组合逻辑与有限状态机](课件截图/Lecture_Fifteen/page-15.png)

![Lecture Fifteen 第23页：RoboAnt 状态转移表](课件截图/Lecture_Fifteen/page-23.png)

### 中文解释

- **ROM 作为查找表（LUT, p. 15）**：任何 $n$ 输入、$k$ 输出的组合逻辑真值表都可以直接存入 $2^n\text{ 字}\times k\text{ 位}$ 的 ROM 中，修改逻辑只需重新编程 ROM。
- **ROM 实现有限状态机（FSM, p. 15）**：若有 $n$ 个输入、$k$ 个输出和 $s$ 位状态寄存器，则把输入和当前状态拼接成 $n+s$ 位地址，接入 $2^{n+s}\times (k+s)$ 位 ROM，输出 $k$ 位控制信号和 $s$ 位次态，次态经 $s$ 位寄存器反馈回地址端（注：原图文字写 `(k+s) bit reg`，实际只需 $s$ 位状态寄存器，除非输出也需寄存）。
- **RoboAnt 迷宫蚂蚁实例（pp. 16–25）**：蚂蚁有左右触角传感器 $(L, R)$ 和三个动作输出（前进 $F$、左转 $TL$、右转 $TR$），策略是“让右触角贴墙走”。化简等价状态后得到 4 个状态（`00` Lost, `01` RCCW, `10` Wall1, `11` Wall2），$n=2, s=2, k=3$，因此可用一个 $2^{2+2}\times (3+2) = 16\text{ 字}\times 5\text{ 位}$ 的 ROM 实现全部状态转移与输出逻辑（pp. 24–25）。

### 原理深入

〔补充〕ROM 实现逻辑的最大优点是**规整、无需逻辑化简、易于修改**；缺点是**规模随输入数指数爆炸（$2^{n+s}$ 行）**，哪怕很多输入组合根本用不到（例如 RoboAnt 真值表只有 11 行有效规则，含无关项 `X`），ROM 也必须完整铺出所有 16 行译码器。这正是下面引入 PLA 的原因。

### Ref

- **原课件**：[Lecture Fifteen，PDF 第 15–25 页](../Lecture_Fifteen.pdf#page=15)。
- **延伸**：[MIT6004：RoboAnt 示例来源](README.md#ref-mit6004)。

## 5. 可编程逻辑阵列（PLA）与 NOR-NOR 实现有什么优势？〔pp. 26–31〕

### 课件截图

![Lecture Fifteen 第27页：用德摩根定律将全加器转化为 NOR-NOR PLA](课件截图/Lecture_Fifteen/page-27.png)

![Lecture Fifteen 第30页：RoboAnt 状态机卡诺图化简（仅需 6 个乘积项）](课件截图/Lecture_Fifteen/page-30.png)

### 中文解释

**可编程逻辑阵列（Programmable Logic Array, PLA）**直接实现**积之和（Sum-of-Products, SOP）**形式的多输出逻辑：
- **输入与文字（Literals）**：原变量及其反变量。
- **与平面（AND Plane）**：生成所需的**乘积项（Product terms / Minterms）**，相当于可编程译码器。
- **或平面（OR Plane）**：对乘积项求和得到输出，相当于 ROM 存储阵列。

**NOR-NOR PLA（pp. 27–28）**：标准 CMOS 与门/或门面积和级数开销较大，而动态或 Pseudo-nMOS **NOR 门**在阵列版图中极为高效。利用德摩根定律，把“先与后或”转化为**“先或非（反相输入进 NOR = AND）再或非（NOR 后接反相输出 = OR）”**，即可用完全规整的两次 NOR 阵列实现任意 SOP 逻辑。

**PLA 相比 ROM 的优势（p. 29）**：无需为 $n$ 个输入准备 $2^n$ 行；**只生成真正需要的乘积项**，并能利用卡诺图/布尔代数化简且在多输出间共享乘积项。在 RoboAnt 例子中（pp. 30–31），ROM 需要 16 行，而卡诺图化简后的 PLA 只需 **9 个乘积项**（第 31 页右侧模板列出了 $S_1\bar{S}_0,\; \bar{L}S_1,\; \bar{L}\bar{R}S_0,\; R,\; L\bar{S}_1,\; LS_0,\; S_0,\; S_1,\; \bar{S}_0$ 共 9 条横线，其中多个输出可直接复用同一横线）。

### 原理深入

**全加器 NOR-NOR 德摩根变换验证（p. 27）〔补充〕**：
对于单个乘积项如 $bc$，第一级 NOR 阵列的输入接反变量 $\bar{b}$ 和 $\bar{c}$，输出为 $\overline{\bar{b}+\bar{c}} = bc$；随后第二级 NOR 阵列对各乘积项做或非，输出端加反相器还原为 $\overline{\overline{\sum m_i}} = \sum m_i$。注意第 27 页右图输入底部反相器画法对应原变量与反变量两条竖线，只要在 AND 平面按“点表示接入该竖线”即可构成完整的 NOR-NOR 阵列。

**RoboAnt 方程独立验算（p. 30）**：
经 Python 对第 30 页 11 条规则（含 `X` 共覆盖 16 种组合）逐行核对，以下 5 个方程完全无误：

$$
S_1' = S_1\bar{S}_0 + \bar{L}S_1 + \bar{L}\bar{R}S_0,\qquad
S_0' = R + L\bar{S}_1 + LS_0,\qquad
TR = S_1\bar{S}_0,\qquad
TL = S_0,\qquad
F = S_1 + \bar{S}_0.
$$

注意第 31 页“RoboAnt Dot Diagram”是一张未填点的空白课堂练习模板，需要读者根据左侧公式自行在交叉点画黑点（详见 [07 第 5 节](07_讲义勘误与易错点.md)）。

### Ref

- **原课件**：[Lecture Fifteen，PDF 第 26–31 页](../Lecture_Fifteen.pdf#page=26)。
- **勘误与练习**：[07 第 5 节](07_讲义勘误与易错点.md)；[08 Tutorial 2 Exercise 4](08_Tutorial解析.md)。
