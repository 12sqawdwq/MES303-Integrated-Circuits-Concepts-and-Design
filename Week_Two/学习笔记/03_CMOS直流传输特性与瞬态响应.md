# 03 · CMOS 直流传输特性与瞬态响应

来源：[Lecture_Seven.pdf](../Lecture_Seven.pdf)，19 页（原讲义封面与页脚标为 Lecture 5: DC & Transient Response）。

[返回目录](README.md)

## 1. 为什么单管传输会损失阈值电压？为什么需要传输门？〔pp. 2–4〕

### 课件截图

![Lecture Seven 第3页：传输晶体管（Pass Transistor）的阈值压降](课件截图/Lecture_Seven/page-03.png)

![Lecture Seven 第4页：典型传输晶体管电路的输出电平](课件截图/Lecture_Seven/page-04.png)

### 中文解释

前面分析默认晶体管源极接地（nMOS）或接 $V_{DD}$（pMOS）。当晶体管用作**传输晶体管（Pass Transistor）**串联在信号路径中时，源极电位 $V_s$ 会随输出变化：

- **nMOS 传输高电平（$V_g = V_{DD}$）**：输出节点充电到 $V_s = V_{DD} - V_{tn}$ 时，$V_{gs} = V_{DD} - (V_{DD}-V_{tn}) = V_{tn}$，nMOS 自动关断。因此 nMOS 能完美传输 `0`，但传 `1` 最高只能达到 **$V_{DD} - V_{tn}$**（被称为“退化的 1 / degraded 1”），且接近该值时 $I_{ds}$ 极小、上升很慢。
- **pMOS 传输低电平（$V_g = 0$）**：输出节点放电到 $V_s = \vert V_{tp}\vert$ 时，$V_{gs} = 0 - \vert V_{tp}\vert = V_{tp}$，pMOS 自动关断。因此 pMOS 能完美传输 `1`，但传 `0` 最低只能降到 **$\vert V_{tp}\vert$**。
- **传输门（Transmission Gate）**：将 nMOS 与 pMOS 并联并加互补栅控（$g$ 与 $\bar{g}$），nMOS 负责传好低电平、pMOS 负责传好高电平，从而无损传输全摆幅 `0` 和 `1`。

### 原理深入

**第 4 页三级电路核验**：
1. **单级 nMOS（栅接 $V_{DD}$、漏接 $V_{DD}$）**：输出 $V_s = V_{DD} - V_{tn}$。
2. **两级串联 nMOS（第 4 页左中）**：第一级输出 $V_{DD}-V_{tn}$ 接到第二级栅极？若第二级栅极接 $V_{DD}$、漏极接 $V_{DD}-V_{tn}$，输出仍为 $V_{DD}-V_{tn}$（第 4 页中间图两级栅极均接 $V_{DD}$，故输出均为 $V_{DD}-V_{tn}$）；若第一级输出接到第二级**栅极**（第 4 页右上图），则第二级最高只能传到 $V_g - V_{tn} = (V_{DD}-V_{tn}) - V_{tn} = V_{DD} - 2V_{tn}$，发生两级阈值损失！
3. **单级 pMOS（栅接 $V_{SS}=0$、一端接 $V_{SS}$）**：输出 $V_s = \vert V_{tp}\vert$。〔勘误〕第 3 页文字写“pull no lower than $V_{tp}$”，严谨写法应为 $\vert V_{tp}\vert$（因增强型 pMOS 的 $V_{tp}<0$，第 4 页图已正确写为 $\vert V_{tp}\vert$）。

**体效应加剧损失〔补充〕**：当 nMOS 传高电平使 $V_s = V_{DD}-V_{tn}$ 时，衬底仍接地，$V_{sb} = V_{DD}-V_{tn} > 0$，体效应会进一步抬高 $V_{tn}$，使“退化的 1”更低；而且把退化的 1 直接送入下一级静态反相器会导致 pMOS 无法完全关断，产生静态漏电。

### Ref

- **原课件**：[Lecture Seven，PDF 第 2–4 页](../Lecture_Seven.pdf#page=3)。
- **配套**：[08 Tutorial 第 3 题解析](08_Tutorial解析.md)。

## 2. CMOS 反相器中 nMOS 与 pMOS 的工作区边界在哪里？〔pp. 5–8〕

### 课件截图

![Lecture Seven 第7页：nMOS 三个工作区与 Vin/Vout 条件](课件截图/Lecture_Seven/page-07.png)

![Lecture Seven 第8页：pMOS 三个工作区与 Vin/Vout 条件](课件截图/Lecture_Seven/page-08.png)

### 中文解释

反相器的**直流响应（DC Response / VTC）**描述稳态下 $V_{\mathrm{out}}$ 随 $V_{\mathrm{in}}$ 的变化。由基尔霍夫电流定律（KCL），稳态时下拉电流必须等于上拉电流大小：$I_{dsn} = \vert I_{dsp}\vert$。

在反相器中，nMOS 的 $V_{gsn}=V_{\mathrm{in}},\ V_{dsn}=V_{\mathrm{out}}$；pMOS 的 $V_{gsp}=V_{\mathrm{in}}-V_{DD},\ V_{dsp}=V_{\mathrm{out}}-V_{DD}$（注意 $V_{tp} < 0$）。由此可直接把 $(V_{\mathrm{in}}, V_{\mathrm{out}})$ 平面划分为截止、线性、饱和三个区域：

- **nMOS**：$V_{\mathrm{in}} < V_{tn}$ 时截止；导通后 $V_{\mathrm{out}} < V_{\mathrm{in}} - V_{tn}$ 为线性区，$V_{\mathrm{out}} > V_{\mathrm{in}} - V_{tn}$ 为饱和区。
- **pMOS**：$V_{\mathrm{in}} > V_{DD} + V_{tp}$（即 $V_{DD} - \vert V_{tp}\vert$）时截止；导通后 $V_{\mathrm{out}} > V_{\mathrm{in}} - V_{tp}$（即 $V_{\mathrm{in}} + \vert V_{tp}\vert$）为线性区，$V_{\mathrm{out}} < V_{\mathrm{in}} - V_{tp}$ 为饱和区。

### 原理深入

把 pMOS 条件全部写成正数 $\vert V_{tp}\vert = -V_{tp}$ 后，对称性非常直观：

| 器件 | 截止区 | 线性区（三极管区） | 饱和区 |
|---|---|---|---|
| **nMOS** | $V_{\mathrm{in}} < V_{tn}$ | $V_{\mathrm{in}} > V_{tn},\ V_{\mathrm{out}} < V_{\mathrm{in}} - V_{tn}$ | $V_{\mathrm{in}} > V_{tn},\ V_{\mathrm{out}} > V_{\mathrm{in}} - V_{tn}$ |
| **pMOS** | $V_{\mathrm{in}} > V_{DD} - \vert V_{tp}\vert$ | $V_{\mathrm{in}} < V_{DD} - \vert V_{tp}\vert,\ V_{\mathrm{out}} > V_{\mathrm{in}} + \vert V_{tp}\vert$ | $V_{\mathrm{in}} < V_{DD} - \vert V_{tp}\vert,\ V_{\mathrm{out}} < V_{\mathrm{in}} + \vert V_{tp}\vert$ |

〔补充〕只有当 $V_{\mathrm{out}} = V_{\mathrm{in}}$（即开关阈值 $V_M$ 附近）时，$V_{\mathrm{out}} > V_{\mathrm{in}} - V_{tn}$ 且 $V_{\mathrm{out}} < V_{\mathrm{in}} + \vert V_{tp}\vert$ 同时成立，因此两管**同时处于饱和区**，此时电压增益（VTC 斜率绝对值）最大！

### Ref

- **原课件**：[Lecture Seven，PDF 第 5–8 页](../Lecture_Seven.pdf#page=7)。

## 3. 如何用负载线图解法画出直流传输曲线（VTC）？〔pp. 9–14〕

### 课件截图

![Lecture Seven 第13页：由负载线交点映射到 DC 传输曲线](课件截图/Lecture_Seven/page-13.png)

![Lecture Seven 第14页：反相器 VTC 五个区域 A–E 对应表（原图表格为课堂留空版）](课件截图/Lecture_Seven/page-14.png)

*说明：第 14 页原图表格在 PDF 中为课堂提问留空版，完整对应关系见下方中文解释表。*

### 中文解释

直接联立分段非线性方程求解 $V_{\mathrm{out}}(V_{\mathrm{in}})$ 很繁琐，**负载线法（Load Line Analysis，第 9–13 页）**提供了直观的图解：

1. 将 pMOS 尺寸加宽使 $\beta_p = \beta_n$，把 $\vert I_{dsp}\vert$ 曲线按 $V_{\mathrm{out}} = V_{DD} + V_{dsp}$ 翻折到第一象限，与 $I_{dsn}$–$V_{\mathrm{out}}$ 曲线画在同一坐标系（第 10–11 页）。
2. 对每个给定的 $V_{\mathrm{in}}$，找出 $I_{dsn}$ 与 $\vert I_{dsp}\vert$ 两条曲线的**交点**，交点的横坐标即为稳态 $V_{\mathrm{out}}$（第 12 页）。
3. 把所有 $(V_{\mathrm{in}}, V_{\mathrm{out}})$ 交点描到 $V_{\mathrm{out}}$–$V_{\mathrm{in}}$ 坐标上，即得到反相器的 **DC 传输曲线（VTC，第 13–14 页）**。

从 $V_{\mathrm{in}}=0$ 到 $V_{\mathrm{in}}=V_{DD}$，反相器依次经历 A–E 五个工作区域（第 14 页）：

| 区域 | $V_{\mathrm{in}}$ 范围 | nMOS 状态 | pMOS 状态 | $V_{\mathrm{out}}$ 行为 |
|---|---|---|---|---|
| **A** | $0 \le V_{\mathrm{in}} < V_{tn}$ | 截止（Cutoff） | 线性（Linear） | $V_{\mathrm{out}} = V_{DD}$ |
| **B** | $V_{tn} \le V_{\mathrm{in}} < V_M$ | 饱和（Saturation） | 线性（Linear） | 随 $V_{\mathrm{in}}$ 缓慢下降 |
| **C** | $V_{\mathrm{in}} \approx V_M$ | 饱和（Saturation） | 饱和（Saturation） | 急剧陡降（高增益区） |
| **D** | $V_M < V_{\mathrm{in}} \le V_{DD}+\!V_{tp}$ | 线性（Linear） | 饱和（Saturation） | 随 $V_{\mathrm{in}}$ 缓慢趋近 0 |
| **E** | $V_{DD}+\!V_{tp} < V_{\mathrm{in}} \le V_{DD}$ | 线性（Linear） | 截止（Cutoff） | $V_{\mathrm{out}} = 0$ |

### 原理深入

**开关点 $V_M$ 的解析表达式〔补充〕**：在区域 C，两管均饱和，忽略沟道长度调制与速度饱和时：

$$
\frac{\beta_n}{2}(V_M - V_{tn})^2 = \frac{\beta_p}{2}(V_{DD} - V_M - \vert V_{tp}\vert)^2
\;\Longrightarrow\;
V_M = \frac{V_{tn} + \sqrt{\beta_p/\beta_n}\,(V_{DD} - \vert V_{tp}\vert)}{1 + \sqrt{\beta_p/\beta_n}}.
$$

当设计为对称尺寸使 $\beta_p = \beta_n$ 且 $V_{tn} = \vert V_{tp}\vert$ 时，代入得 $V_M = V_{DD}/2$。

### Ref

- **原课件**：[Lecture Seven，PDF 第 9–14 页](../Lecture_Seven.pdf#page=13)。
- **配套**：[08 Tutorial 第 2、6 题解析](08_Tutorial解析.md)。

## 4. $\beta$ 比如何移动开关点？如何定义逻辑电平与噪声容限？〔pp. 15–17〕

### 课件截图

![Lecture Seven 第15页：βp/βn 比值对开关阈值的影响（Skewed Gate）](课件截图/Lecture_Seven/page-15.png)

![Lecture Seven 第16页：高低电平噪声容限 NMH 与 NML 定义](课件截图/Lecture_Seven/page-16.png)

### 中文解释

- **$\beta$ 比与偏斜门（Skewed Gate，第 15 页）**：若 $\beta_p / \beta_n \ne 1$，开关点 $V_M$ 会偏离 $V_{DD}/2$。增大 $\beta_p/\beta_n$（如 10）使 pMOS 更强，VTC 向右移（$V_M > V_{DD}/2$，**HI-skew**）；减小 $\beta_p/\beta_n$（如 0.1）使 nMOS 更强，VTC 向左移（$V_M < V_{DD}/2$，**LO-skew**）。多输入复合门可通过串联/并联等效成等价反相器来估算其 $\beta$ 比。
- **噪声容限（Noise Margins，第 16 页）**：表征门输入端在不误判逻辑电平的前提下所能承受的最大噪声幅度：
  $$\mathrm{NM}_H = V_{OH} - V_{IH},\qquad \mathrm{NM}_L = V_{IL} - V_{OL}.$$
  $V_{IL}$ 与 $V_{IH}$ 之间为**不确定区（Indeterminate Region）**，信号必须快速穿过该区以保证逻辑正确。
- **逻辑电平的选取（第 17 页）**：为了最大化噪声容限，工程上取 VTC 上斜率等于 $-1$ 的两个**单位增益点（Unity Gain Points）**作为 $V_{IL}$（左侧斜率 $-1$ 点）和 $V_{IH}$（右侧斜率 $-1$ 点），其对应的输出电压即为 $V_{OH}$ 与 $V_{OL}$（对标准 CMOS 反相器，$V_{OH}=V_{DD},\ V_{OL}=0$）。

### 原理深入

**为什么选斜率 $\frac{dV_{\mathrm{out}}}{dV_{\mathrm{in}}} = -1$？〔补充〕**：
在 $V_{IL}$ 以左的区域，反相器小信号增益绝对值 $\vert A_v\vert < 1$，意味着输入端叠加的小噪声会被**衰减**而非放大，电路具有抗噪再生能力；一旦越过斜率 $-1$ 点进入过渡区，$\vert A_v\vert > 1$，任何微小扰动都会被放大并推动输出翻转。同时，若将对称 VTC 沿斜率 $-1$ 切线最大化 $\mathrm{NM}_H + \mathrm{NM}_L = V_{OH}-V_{OL}-(V_{IH}-V_{IL})$，使 $V_{IH}-V_{IL}$ 最小的临界点恰在斜率 $-1$ 处。

### Ref

- **原课件**：[Lecture Seven，PDF 第 15–17 页](../Lecture_Seven.pdf#page=16)。

## 5. 瞬态阶跃响应的微分方程如何建立？〔pp. 18–19〕

### 课件截图

![Lecture Seven 第19页：反相器阶跃下降响应微分方程](课件截图/Lecture_Seven/page-19.png)

### 中文解释

直流分析假设输入恒定，而**瞬态分析（Transient Analysis）**研究输入随时间变化 $V_{\mathrm{in}}(t)$ 时的输出波形 $V_{\mathrm{out}}(t)$，这需要求解电容充放电微分方程（第 18 页）。

第 19 页以阶跃输入 $V_{\mathrm{in}}(t) = u(t-t_0)V_{DD}$ 驱动负载电容 $C_{\mathrm{load}}$（初值 $V_{\mathrm{out}}(t<t_0)=V_{DD}$）为例：输入跳变后 pMOS 立即关断，电容通过 nMOS 放电，满足

$$
\frac{dV_{\mathrm{out}}(t)}{dt} = -\frac{I_{dsn}(t)}{C_{\mathrm{load}}}.
$$

由于 $V_{\mathrm{out}}(t)$ 从 $V_{DD}$ 降到 $0$ 的过程中会经过饱和区（$V_{\mathrm{out}} \ge V_{DD}-V_t$）和线性区（$V_{\mathrm{out}} < V_{DD}-V_t$），$I_{dsn}(t)$ 必须分段代入，手算积分非常繁琐——这正是下一讲（Lecture Eight）引入**一阶等效 RC 延时模型**和**逻辑努力**的直接动机。

### 原理深入

**第 19 页分段方程的积分形式〔补充〕**：
- **阶段 1（饱和区，$V_{DD} \to V_{DD}-V_{tn}$）**：$I_{dsn} = \frac{\beta}{2}(V_{DD}-V_{tn})^2$ 为常数，因此 $V_{\mathrm{out}}(t)$ **线性下降**，耗时 $t_1 = \frac{2 C_{\mathrm{load}} V_{tn}}{\beta (V_{DD}-V_{tn})^2}$。
- **阶段 2（线性区，$V_{DD}-V_{tn} \to V_{DD}/2$）**：电流随 $V_{\mathrm{out}}$ 减小而减小，$V_{\mathrm{out}}(t)$ 按对数/双曲正切规律趋近于 0。

### Ref

- **原课件**：[Lecture Seven，PDF 第 18–19 页](../Lecture_Seven.pdf#page=19)。
- **衔接下一讲**：[04 延时估计与逻辑努力方法](04_延时估计与逻辑努力方法.md)。
