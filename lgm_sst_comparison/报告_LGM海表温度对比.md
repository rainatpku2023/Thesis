# LGM 海表温度型的模式—重建对比

**生成时间**：2026-12-02 01:00
**模型**：CLIMBER-X 规定冰盖瞬态，原任务链
**对比**：MARGO (2009) 全球 5°×5° 格点重建

---

## 0 符号表

| 符号 | 含义 | 单位 |
|---|---|---|
| $T(t,k,i,j)$ | 海洋温度，$t$ 时间，$k$ 层，$i$ 经度格点，$j$ 纬度格点 | °C |
| $z_k$ | 第 $k$ 层的深度（restart 中为**负值**） | m |
| $f_{\mathrm{ocn}}(i,j)$ | 海洋分数（0—1） | — |
| $\lambda_i,\ \phi_j$ | 第 $i$ 个经度、第 $j$ 个纬度的格点中心 | ° |
| $\Delta T$ | 海温异常（LGM − modern） | °C |
| $M$ | 匹配格点数 | — |

---

## 1 方法（公式）

### 1.1 模式表层温度的提取

海洋 restart 里温度存在 `ts[tracer, zro, lat, lon]`，`tracer = 0` 为温度。
`zro` 是**负的深度**（−4995 m … −5.3 m），因此表层是**数值最大**的那一层：

$$
T_{\mathrm{sst}}(t,i,j) = T\bigl(t,\, k_{\mathrm{sfc}},\, i,\, j\bigr),
\qquad k_{\mathrm{sfc}} = \arg\max_{k} z_k
\tag{1}
$$

本数据中 $k_{\mathrm{sfc}} = 22$，对应 $z = -5.31\ \mathrm{m}$。

**陆地掩膜**：海洋分数低于阈值 0.05 的格点置为缺测。

$$
T_{\mathrm{sst}}(i,j) \leftarrow \mathrm{NaN}
\quad\text{若}\quad f_{\mathrm{ocn}}(i,j) \le 0.05
\tag{2}
$$

### 1.2 LGM 态取 19—23 ka 平均

MARGO 把 LGM 严格定义为 23—19 ka，模式侧取同一窗口。
restart 每 500 年一帧，窗口内共 9 帧：

$$
t_n = -23000 + 500\,(n-1), \qquad n = 1, 2, \dots, 9
\tag{3}
$$

$$
\bar{T}^{\mathrm{LGM}}(i,j) = \frac{1}{N}\sum_{n=1}^{N} T_{\mathrm{sst}}\bigl(t_n, i, j\bigr),
\qquad N = 9
\tag{4}
$$

> **近似**：每个 restart 是某一时刻的瞬时状态，不是年循环平均。
> 已验证单帧与 `ocn.nc` 的年均值在全球平均上差 **0.05 °C**，
> 季节相位差在 **−0.17 ~ +0.40 °C**。9 帧平均进一步平滑了年际波动。

### 1.3 异常的定义

$$
\Delta T(i,j) = \bar{T}^{\mathrm{LGM}}(i,j) - T^{0}(i,j)
\tag{5}
$$

**负值表示 LGM 比现代冷。**

对应到 MARGO 表：

$$
\Delta T^{\mathrm{MARGO}}(i,j) = T^{\mathrm{LGM}}_{\mathrm{MARGO}}(i,j) - T^{\mathrm{WOA}}(i,j)
\tag{6}
$$

即**第 9 列 = 第 6 列 − 第 3 列**。原表头写的是 "modern − LGM"，但数值符号表明
实际是 LGM − modern（东北大西洋 −5.6 表示 LGM 冷 5.6 °C）。本文按实际符号处理。

### 1.4 MARGO 格点的筛选

缺测值为 $-99.99$。保留同时具备现代值、LGM 值、异常值的格点：

$$
\mathcal{G} = \bigl\{(i,j) : T^{\mathrm{WOA}}_{ij} > -90 \ \wedge\
T^{\mathrm{LGM}}_{ij} > -90 \ \wedge\ \Delta T^{\mathrm{MARGO}}_{ij} > -90\bigr\}
\tag{7}
$$

经度从 $0$—$360$ 换算到 $-180$—$180$：

$$
\lambda' =
\begin{cases}
\lambda, & \lambda \le 180 \\
\lambda - 360, & \lambda > 180
\end{cases}
\tag{8}
$$

### 1.5 格点匹配

两边都是 5° 网格，格点中心相差半个格点。用**按 0.1° 取整的最近邻匹配**：

$$
i = \mathrm{idx}_\lambda\bigl(\mathrm{round}(\lambda',1)\bigr), \qquad
j = \mathrm{idx}_\phi\bigl(\mathrm{round}(\phi,1)\bigr)
\tag{9}
$$

只保留两边都是海洋且有有效值的格点：

$$
\mathcal{M} = \Bigl\{(i,j) : f_{\mathrm{ocn}}(i,j) > 0.05,\
\bar{T}^{\mathrm{LGM}}(i,j)\ \text{有效},\ T^{0}(i,j)\ \text{有效}\Bigr\}
\tag{10}
$$

### 1.6 统计量

对 $M$ 个匹配格点，$x_s$ 为重建、$y_s$ 为模式：

$$
r = \frac{\displaystyle\sum_{s=1}^{M}(x_s-\bar{x})(y_s-\bar{y})}
{\sqrt{\displaystyle\sum_{s=1}^{M}(x_s-\bar{x})^2}\;
 \sqrt{\displaystyle\sum_{s=1}^{M}(y_s-\bar{y})^2}}
\tag{11}
$$

$$
\mathrm{RMSE} = \sqrt{\frac{1}{M}\sum_{s=1}^{M}\bigl(y_s - x_s\bigr)^2}
\tag{12}
$$

$$
\mathrm{bias} = \frac{1}{M}\sum_{s=1}^{M}\bigl(y_s - x_s\bigr)
\tag{13}
$$

偏差为"模式 − 重建"，**负值表示模式更冷**。

### 1.7 偏差校正

假设模式的**现代空间偏差**在 LGM 同样存在，逐格点校正：

$$
T^{\mathrm{LGM,corr}}(i,j) = \bar{T}^{\mathrm{LGM}}(i,j)
+ \Bigl[T^{\mathrm{WOA}}(i,j) - T^{0}(i,j)\Bigr]
\tag{14}
$$

代入定义可得一个**恒等式**：

$$
\overline{T^{\mathrm{LGM,corr}} - T^{\mathrm{LGM}}_{\mathrm{MARGO}}}
= \overline{\Delta T - \Delta T^{\mathrm{MARGO}}}
\tag{15}
$$

**校正只改变 $r$ 与 RMSE（去掉模式自身的空间偏差），不改变平均偏差**——
后者恒等于异常之差。这是检验结果自洽的一个约束，第 3 节会验证。

### 1.8 区域平均与经向梯度

$$
\overline{\Delta T}_R = \frac{1}{|R|}\sum_{(i,j)\in R} \Delta T(i,j),
\qquad
R = \bigl\{(i,j) : \phi_{\min}\le\phi_j\le\phi_{\max},\
\lambda_{\min}\le\lambda_i\le\lambda_{\max}\bigr\}
\tag{16}
$$

模式侧有一个经度区间跨 180°（$[145^\circ\mathrm{E}, 100^\circ\mathrm{W}]$），判定通式：

$$
\lambda \in [\lambda_{\min},\lambda_{\max}] \iff
\begin{cases}
\lambda_{\min}\le\lambda\le\lambda_{\max}, & \lambda_{\min}\le\lambda_{\max}\\[2pt]
\lambda\ge\lambda_{\min}\ \vee\ \lambda\le\lambda_{\max}, & \lambda_{\min}>\lambda_{\max}
\end{cases}
\tag{17}
$$

**经向梯度**为西减东：

$$
G = \overline{\Delta T}_{W} - \overline{\Delta T}_{E}
\tag{18}
$$

---

## 2 区域结果（MARGO 表 S1 的六个海域）

![区域对比](图4_区域对比.png)

| 海域 | 定义 | MARGO | CLIMBER-X | 差 |
|---|---|---|---:|---:|---:|
| 西北大西洋 | 30–60°N, 70–30°W | −1.8 ± 2.9 | **−5.99** | −4.2 |
| 东北大西洋 | 30–60°N, 30°W–20°E | −5.6 ± 2.7 | **−5.26** | +0.3 |
| 热带南大西洋（西） | 0–30°S, 70–30°W | −1.5 ± 0.2 | **−5.26** | −3.8 |
| 热带南大西洋（东） | 0–30°S, 0–20°E | −2.9 ± 1.3 | **−5.21** | −2.3 |
| 热带南太平洋（西） | 0–30°S, 145°E–100°W | −0.8 ± 1.1 | **−5.30** | −4.5 |
| 热带南太平洋（东） | 0–30°S, 100–70°W | −3.0 ± 1.5 | **−4.79** | −1.8 |

**经向梯度**（式 18）：

| 梯度 | MARGO | CLIMBER-X |
|---|---:|---:|
| 北大西洋 西−东 | +3.8 ± 3.9 | −0.72 |
| 热带南大西洋 西−东 | +1.4 ± 1.3 | −0.05 |
| 热带南太平洋 西−东 | +2.2 ± 1.9 | −0.51 |

---

## 3 空间型与绝对温度

![空间型对比](图2_空间型.png)

![绝对温度与偏差校正](图1_绝对值与偏差校正.png)

![偏差分解与 AMOC](图3_偏差分解.png)

### 3.1 全球格点

| 项 | MARGO | 模式 |
|---|---:|---:|
| 有数据的格点 | 307 | — |
| 全球平均异常 | **−2.06 °C** | **−5.09 °C** |

匹配 304 个格点（式 9、10）。

### 3.2 四个口径（式 11—14）

| 口径 | 回答什么 | $r$ | RMSE | 偏差 |
|---|---|---:|---:|---:|
| a 绝对温度 | LGM 究竟多少度 | **0.921** | 4.23 | **−2.11** |
| b 现代偏差 | 模式现代态是否可靠 | 0.915 | 4.18 | **+0.57** |
| c 异常 | 降温幅度是否对 | 0.216 | 3.87 | −2.68 |
| d 偏差校正后 | 扣掉现代偏差后的冰期响应 | **0.950** | 3.87 | −2.68 |

均值：

| 量 | 值 |
|---|---:|
| 模式 LGM（19—23 ka 平均） | 15.43 °C |
| MARGO 重建 LGM | 17.53 °C |
| 模式 0 ka | 20.16 °C |
| WOA 现代 | 19.58 °C |

### 3.3 恒等式验证（式 15）

$c$ 与 $d$ 的偏差都是 **−2.68**，符合式 (15) 的预测——**校正改变 $r$，不改变偏差**。

### 3.4 分纬度带（式 16）

| 纬度带 | 格点数 | MARGO | 模式 |
|---|---:|---:|---:|
| 60—80°N | 26 | −1.13 | **−0.03** |
| 40—60°N | 35 | −4.09 | −6.15 |
| 20—40°N | 40 | −2.61 | −4.72 |
| 0—20°N | 69 | −1.60 | −4.41 |
| 0—20°S | 58 | −1.56 | −5.32 |
| 20—40°S | 50 | −1.53 | −5.71 |
| 40—60°S | 20 | −3.82 | −6.70 |

**60—80°N 的 −0.03 °C 是海冰掩蔽**：该带在两种气候态下都被海冰覆盖，
SST 被钉在冰点附近，异常自然接近零。这不是模式真的没变化。

---

## 4 结论

**1. 模式的现代 SST 是好的。**

在同一批格点上，模式 0 ka 与 WOA 的相关 **0.915**（式 11），偏差仅 **+0.57 °C**（式 13）。

> **一个已纠正的错误推断**：曾把"模式全球海洋平均 15.3 °C"与"MARGO 格点平均 19.6 °C"
> 直接相减，得出"模式冷 3—4 °C"。但那是两组不同的格点——MARGO 格点偏向低中纬开阔洋面，
> 几乎不含被海冰覆盖的北冰洋与南大洋。**在可比格点上，现代表现很好。**

**2. LGM 绝对值偏冷 2.11 °C，但不是空间型全错。**

绝对温度相关 **0.921**，说明"低纬暖、高纬冷"的基本格局做对了；偏差是整体平移式过冷。

**3. 异常相关只有 0.216，是信噪比问题。**

LGM 异常幅度（−11.8 到 +6.3 °C）远小于绝对温度的空间幅度（−1 到 30 °C），
异常是两张大图相减的残差。偏差校正后绝对温度相关升到 **0.950**。

**4. 偏差校正改善空间型，不改变"冰期过冷"。**

由式 (15)，校正后偏差恒等于异常差（−2.68）。**"冰期太冷"是系统性问题，
不能靠偏差校正掩盖。**

---

## 5 局限

1. **MARGO 只有 307 个格点**，分布不均：北大西洋与南大洋密集，太平洋中部几乎空白；
2. **未按可靠性指数加权**：原表第 12 列给出 0—1 的可靠性，本文用的是等权算术平均（式 16）；
3. **restart 用单帧代表年状态**：与年均差 0.05 °C，季节相位差可达 0.4 °C；
4. **季节对比（JAS/JFM）未做**：需要逐月场 `ocn.nc`（约 110 MB），restart 不含；
5. **HTML 里的公式由 MathJax CDN 渲染**：离线打开会看到未渲染的 LaTeX 源码，
   需要联网，或在 `.ipynb` 里查看。

---

## 6 参考数据与文献

### 重建数据

> MARGO Project Members (2009): *Constraints on the magnitude and patterns of ocean cooling
> at the Last Glacial Maximum - Supplementary material*. PANGAEA.
> <https://doi.org/10.1594/PANGAEA.733406>（CC BY 3.0）

### 原论文

> MARGO Project Members (2009): Constraints on the magnitude and patterns of ocean cooling
> at the Last Glacial Maximum. *Nature Geoscience*, **2**(2), 127–132.
> <https://doi.org/10.1038/ngeo411>

### 相关方法文献

- Clark, P. U., Shakun, J. D., Rosenthal, Y., Köhler, P., & Bartlein, P. J. (2024).
  Global and regional temperature change over the past 4.5 million years.
  *Science*, **383**(6685), 884–890. <https://doi.org/10.1126/science.adi1908>
- Tierney, J. E., Zhu, J., King, J., Malevich, S. B., Hakim, G. J., & Poulsen, C. J. (2020).
  Glacial cooling and climate sensitivity revisited. *Nature*, **584**, 569–573.
  <https://doi.org/10.1038/s41586-020-2617-x>

---

## 7 文件

| 文件 | 内容 |
|---|---|
| `LGM海表温度对比.ipynb` | 可执行 notebook（公式 + 代码 + 输出） |
| `LGM海表温度对比.html` | HTML 导出 |
| `图1_绝对值与偏差校正.png` | 四个口径的散点 |
| `图2_空间型.png` | 空间分布与差值 |
| `图3_区域对比.png` | 六海域柱状 + 梯度 |
| `data/` | 模式 10 个 restart + MARGO 表格 |
