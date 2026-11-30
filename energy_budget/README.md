# 海水能流场散度的热量流动评估

对应学位论文 §2.2.4。用 CLIMBER-X 规定冰盖瞬变试验（Tarasov GLAC-1D，122 ka BP → 0 BP）的
三维海洋流速场与温度场，计算洋流输运导致的能量密度变化率

$$\left(\frac{\partial\epsilon}{\partial t}\right)_{\rm stream}=-\nabla\cdot(\vec u\epsilon)=-\rho c_p\,\vec u\cdot\nabla T$$

再与 AMOC 强度逐格点回归，得到 $k$、$r$、$p$ 地图。

---

## 文件清单

### 交付文件

| 文件 | 说明 |
|---|---|
| `报告_能流散度.md` | 完整报告（Markdown 源），含附录 A 的全部代码与输出 |
| `20261130_能流散度.ipynb` | Jupyter notebook，**覆盖全部计算过程**，可直接重跑 |
| `20261130_能流散度.html` | notebook 导出网页版（含 10 张图与全部代码）|
| `报告_能流散度_网页版.html` | 报告网页版，公式用 MathJax 渲染 |

### 图件 `figures/`

| 文件 | 内容 |
|---|---|
| `能流散度_k地图.png` | 整列积分：斜率 $k$（全部 / 活跃两组）|
| `能流散度_r地图.png` | 整列积分：相关系数 $r$ |
| `能流散度_p地图.png` | 整列积分：显著性 $p$ |
| `三项分解.png` | 北大西洋 40—70°N 三项分解（120 点 / 58 点各一行）|
| `浅层_k_三套对比.png` | 0—100 m：5° / A / B 三套 × 120 / 58 两组（6 面板）|
| `浅层_r_三套对比.png` | 同上，相关系数 |
| `浅层_p_三套对比.png` | 同上，显著性（上下两排色标独立）|
| `浅层_AB差异.png` | A 与 B 的差异 |

### 断点文件 `checkpoints/`

**有了这些文件，不需要再下载 3.23 GB 的 `ocn.nc` 就能复现全部图件。**

| 文件 | 内容 | 形状 |
|---|---|---|
| `adv3d_5deg_full.npz` | 5° 三维 $\vec u\cdot\nabla T$，单位 K/s，float32 | (120, 23, 36, 72) |
| `adv_int_5deg_full.npz` | 5° 整列垂直积分 | (120, 36, 72) |
| `adv1_100_1deg.npz` | 1° 浅层（0—105 m）垂直积分 | (120, 180, 360) |
| `F_full5.npy.npz` | 5° 整列 $-\rho c_p\int(H-V)\,dz$，W/m² | (120, 36, 72) |
| `F_100_5.npy.npz` | 5° 浅层 $-\rho c_p\int(H-V)\,dz$，W/m² | (120, 36, 72) |
| `terms_5deg_full.npz` | 三项分解的原始量（`tz` / `tm` / `tv`）| (120, 36, 72) × 3 |
| `reg_col.npz` | 整列回归结果（$k,r,p$ × 两组）| — |
| `reg_100.npz` | 浅层 5° 回归结果 | — |
| `reg1_100.npz` | 浅层 1° 重算结果（B 路线）| — |
| `regA_100.npz` | 浅层 5°→1° 插值结果（A 路线）| — |
| `grids.npz` | 5° 与 1° 的经纬度网格 | — |
| `ocn_meta.json` | 时间轴、层深、层厚等元数据 | — |
| `terms_stats.json` | 三项分解的统计量（两组）| — |

---

## 关于断点文件的压缩

原始中间结果直接用 `np.save` 存成 `.npy`，最大的两个各 **59 MB**，四个回归结果各 3 MB，
整体接近 **106 MB**，不适合直接放进 Git 仓库。
因此统一做了两步处理：**精度降到 float32** + **`savez_compressed` 压缩**。

| 原始文件 | 原始大小 | 仓库中的文件 | 压缩后 | 处理方式 |
|---|---:|---|---:|---|
| `adv1_100.npy` | 59.3 MB | `adv1_100_1deg.npz` | **19.1 MB** | float64→float32 + 压缩 |
| `adv3d.npy` | 27.3 MB | `adv3d_5deg_full.npz` | **15.4 MB** | 原本就是 float32，仅压缩 |
| `terms.npz` | 7.1 MB | `terms_5deg_full.npz` | **2.2 MB** | float64→float32 + 压缩 |
| `F_full5.npy` | 2.4 MB | `F_full5.npy.npz` | **0.8 MB** | float64→float32 + 压缩 |
| `F_100_5.npy` | 2.4 MB | `F_100_5.npy.npz` | **0.8 MB** | float64→float32 + 压缩 |
| `adv_int.npy` | 2.4 MB | `adv_int_5deg_full.npz` | **0.8 MB** | float64→float32 + 压缩 |
| `regA_100.npz` | 3.1 MB | `regA_100.npz` | **0.9 MB** | float64→float32 + 压缩 |
| `reg1_100.npz` | 3.1 MB | `reg1_100.npz` | **1.1 MB** | float64→float32 + 压缩 |
| `reg_col.npz` / `reg_100.npz` | 0.13 MB | 同名 | **0.04 MB** | float64→float32 + 压缩 |

**目录总大小从约 106 MB 降到 66 MB**（含 8 张图、notebook 与两个 HTML）。

### 为什么可以降到 float32

| 量 | 物理量级 | float32 相对精度 | 折算绝对误差 |
|---|---|---|---|
| 三维 $\vec u\cdot\nabla T$ | $10^{-9}$ K/s | $\sim 6\times10^{-8}$ | $10^{-16}$ K/s |
| 整列 $-\rho c_p\int(H-V)\,dz$ | $10^{0}$—$10^{1}$ W/m² | $\sim 6\times10^{-8}$ | $10^{-6}$ W/m² |
| 回归斜率 $k$ | $10^{0}$ W m⁻² Sv⁻¹ | $\sim 6\times10^{-8}$ | $10^{-7}$ W m⁻² Sv⁻¹ |

**float32 的舍入误差比物理信号的精度低 6—7 个数量级**，对任何结论都没有影响。

更关键的是：$k$、$r$、$p$ 这些**最终统计量本身就在 `reg_*.npz` 里**，
不受中间场精度影响；压缩只影响"从原始三维场重新计算"时的输入品质。

### 怎么读

```python
import numpy as np

# 单数组的 npz 包装，键名为 "data"
adv = np.load("checkpoints/adv3d_5deg_full.npz")["data"]      # (120, 23, 36, 72) float32
f   = np.load("checkpoints/F_full5.npy.npz")["data"]          # (120, 36, 72) float32

# 多数组的 npz，键名保留原样
reg = np.load("checkpoints/reg_col.npz")
print(reg.files)      # ['k_all', 'r_all', 'p_all', 'k_act', 'r_act', 'p_act']
```

> **注意** `.npy.npz` 这个双重后缀是刻意的——提醒你它是**被 npz 包装过的 npy**，
> 读的时候要加 `["data"]`，不能直接 `np.load` 当数组用。

**如果需要 float64 原件**：本地分析目录（`analysis/20261130_energy/`）里保留着未压缩的 `.npy`。
仓库里的是"够用且能进 Git"的版本；需要严格复现数值时用本地原件。

---

## 关键结论

1. **符号**：正确形式是 $-\rho c_p(H-V)$，其中 $H$ 是水平平流、$V=w\,\partial T/\partial\zeta$
   （$\zeta$ 为深度、$w$ 向上为正）。与模型净海表热通量 `flx` 的空间相关 **$r=-0.575$**，
   各分区符号全部相反、量级吻合——这是符号正确的独立证据。
2. **北大西洋正响应**：整列 $k\approx+2.0$、浅层 $k\approx+0.7$ W m⁻² Sv⁻¹；
   AMOC 增强 → 能量收敛增加 → 增温。
3. **南大洋负响应**：$k\approx-0.15$（整列）/ $-0.27$（浅层）——**双极跷跷板**。
4. **经向平流项是主渠道**：$k=+1.97$、$r=+0.96$（120 点）／$+1.95$、$+0.86$（58 点），
   **两个样本几乎相同**，结论不依赖样本选择。
5. **纬向与垂向项在活跃期塌缩**（$p>0.05$），它们的全样本相关性主要来自冰期塌缩态。
6. **1° 插值**：A 路线（结果插值）数值严格不变；B 路线（先插值再算）$|k|$ 变化 10%—20%，
   空间相关 0.72。**加密不产生新信息，物理有效分辨率仍是 5°。**

---

## 数据来源

| 项 | 说明 |
|---|---|
| 模式 | CLIMBER-X，5°×5°，海洋 23 层 |
| 试验 | 规定冰盖瞬变，Tarasov GLAC-1D，122 ka BP → 0 BP |
| 输出 | `ocn.nc` 每 1000 年一个断面，共 120 个 |
| 变量 | `u`、`v`、`w`、`t`、`f_ocn`、`flx`、`fayti` |
| 维度 | `(time=10, month=13, lev=23, lat=36, lon=72)`，`month` 第 13 个为年平均 |
| 体量 | 14 段，共 **3.23 GB** |

**超算路径**（北京大学 SCOW，`wm1` 集群）：

```
/gpfs/share/home/2300013281/scow/climber-runs/prescribed122k_20261029/
/gpfs/share/home/2300013281/scow/climber-runs/prescribed122k_dt02_v2_20261116/
```

---

## 复现方式

### 方式一：用断点文件（不需要原始数据）

```python
import json
import numpy as np

adv = np.load("checkpoints/adv3d_5deg_full.npz")["data"]     # (120,23,36,72) K/s
meta = json.load(open("checkpoints/ocn_meta.json"))
```

配合 `20261130_能流散度.ipynb` 中 §5 之后的单元即可重画全部图。

### 方式二：从原始 `ocn.nc` 重算

把 14 个 `ocn.nc` 放到 `%TEMP%\cx_ocn3d`，直接从头跑 notebook。
完整的 5° 计算约 1 分钟，1° 浅层约 20 秒，主要耗时在读 3.23 GB 文件。

---

## 两个必须注意的坑

### 1. `_FillValue = -9999`

`ocn.nc` 里**陆地与海底以下**的格点都填 `-9999`。若只用海表 `f_ocn` 做二维掩膜，
边界处会制造上万 K 的虚假梯度，实测把能流散度放大到 2000 W/m² 量级（真值应是几十）。

**必须用 `t > -100` 构造三维掩膜。**

### 2. 垂向项的符号

$\partial T/\partial r=-\partial T/\partial\zeta$（$r$ 向上、$\zeta$ 向下），
所以 $\vec u\cdot\nabla T$ 的垂向项是 $-w\,\partial T/\partial\zeta$，
**不是** $+w\,\partial T/\partial\zeta$。

这一处写错会让整列结果反号，而且**两种符号的量级都合理、无法靠量级判断**——
**必须用独立观测量（`flx`）定标**。

---

## 引用

若使用本目录的数据或代码，请注明：

> 基于 CLIMBER-X 规定冰盖瞬变试验（Tarasov GLAC-1D，122 ka BP—0 BP）的海洋能流场散度分析，
> 2026-11-30。
