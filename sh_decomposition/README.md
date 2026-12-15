# 球谐分解与 AMOC 强度：图 3.1—3.7

对应学位论文第三章 §3.2。把论文里的 7 张图合并到一处，给出每张图的公式、数据来源与数值结论；
同时提供可复现的 notebook 与归档数据。

**数据**：CLIMBER-X 规定冰盖瞬变试验（Tarasov GLAC-1D，122 ka BP → 0 BP）的地表皮层温度 `tskin`，
36×72（5°×5°）、每 1000 年一帧、共 120 帧；AMOC 为 26.5°N 经向最大流量。

---

## 一、图与文件

| 论文图 | 文件 | 内容 |
|---|---|---|
| 图 3.1 | `figures/shape_of_real_spherical_harmonics` | 实球谐基函数 $Y_{lm}$ 的形状（$l\le3$，16 个）|
| 补充 1.5-a | `figures/20261215_c_lm量级对比` | $l\le3$ 各 $c_{lm}$ 的量级对比（$|\overline{c_{lm}}|$ 与 $\sigma$）|
| 补充 1.5-b | `figures/20261215_c_lm时间序列_l_le3` | $l\le3$ 的 16 个 $c_{lm}(t)$ 时间序列 |
| 图 3.2 | `figures/real_spherical_harmonics_coefficient_amoc_regression` | 展开系数 $c_{lm}(t)$ 与 AMOC 的相关 |
| 图 3.3 | `figures/temperature_field_amoc_pixel_by_pixel_regression_k` | 逐点回归斜率 $k$（K/Sv）|
| 图 3.4 | `figures/temperature_field_amoc_pixel_by_pixel_regression_r` | 逐点回归相关系数 $r$ |
| 图 3.5 | `figures/temperature_field_amoc_pixel_by_pixel_regression_p` | 逐点回归 $p$ 值 |
| 图 3.6 | `figures/real_spherical_harmonics_coefficient_amoc_retard_time_analysis_r` | 滞后相关 $r$ |
| 图 3.7 | `figures/real_spherical_harmonics_coefficient_amoc_retard_time_analysis_p` | 滞后相关 $p$ |

每个图同时提供 `.png` 与 `.pdf`（矢量），**文件名与论文 `fig/` 目录一致**。

### 交付文件

| 文件 | 说明 |
|---|---|
| `图3.1-3.7_球谐分解与AMOC.md` | 合并报告（Markdown 源，含全部公式）|
| `图3.1-3.7_球谐分解与AMOC_网页版.html` | 报告网页版（MathJax 渲染，**需联网**）|
| `20261215_球谐分解_图3.1-3.7.ipynb` | notebook，可重跑 |
| `20261215_球谐分解_图3.1-3.7.html` | notebook 导出（含 9 张图与代码）|
| `figures/` | 9 张图（PNG + PDF）|
| `data/` | 归档数据（见下节）|
| `make_nb.py` / `md2html.py` / `build_assets.py` | 构建脚本 |

---

## 二、数据

| 文件 | 形状 | 说明 |
|---|---|---|
| `coef_allsurf.json` | — | 120×25 球谐系数 + AMOC + CO₂ + 活跃掩膜 + 标签 |
| `tskin_5deg.npz` | 120×36×72 | **温度场**（float32），可重算全部统计量 |
| `k_all.npy` / `k_act.npy` | 36×72 | 逐格点回归斜率（K/Sv）|
| `r_all.npy` / `r_act.npy` | 36×72 | 逐格点相关系数（全部 $n=120$ / 活跃 $n=58$）|
| `p_all.npy` / `p_act.npy` | 36×72 | 逐格点 $p$ 值（由 $r$ 与 $n$ 换算）|
| `focn_5deg.npy` | 36×72 | 模式陆海掩膜 $f_{ocn}$ |
| `lat5.npy` / `lon5.npy` | 36 / 72 | 经纬度 |

`coef_allsurf.json` 的键：`age`（120，121→0 ka）、`labels`（25×[l,m]，$l\le4$）、
`coef`（120×25，K）、`amoc`（120，Sv）、`co2`（120，ppm）、`mask_active`（120，Bool，58 个 True）。

`tskin_5deg.npz` 的键：`tskin`（120×36×72，float32，来自各段 `cmn.nc` 的 `tskin` 第 13 个时次）、
`age`（120，ka BP）、`lat`、`lon`、`amoc`。

> **全部量都可以从 `tskin_5deg.npz` 重算**：$k$、$r$、$p$ 的逐格点值，
> 以及 $c_{lm}(t)$（需再做球谐拟合）。notebook 第 3.3 节会用
> 「由 tskin 重算的 $r$ 与归档 $r$ 的最大差 = 0」做自查。

### 与原始数据的对应

`tskin_5deg.npz` 即分析用到的全部温度场。它从 14 个 `cmn.nc`
（链 1 的 `transient_seg01..seg11` + 链 2 的 `seg11c/seg12/seg13`）的 `tskin`
第 13 个时次（年平均）抽取、按时间排序后拼成 120 帧。
由它重算的 $r$ 与归档 $r$ 逐格点一致（float32 舍入下最大差 $\sim4\times10^{-6}$）。

---

## 三、关键数值

| 结论 | 数值 |
|---|---|
| $Y_{2,1}$ 最稳健 | $r=-0.904$（全部）/ $-0.806$（活跃）|
| $Y_{1,1}$ 跷跷板 | $r=-0.75$ / $-0.57$ |
| $Y_{2,-1}$ 不稳健 | 活跃 $r=+0.04$，$p=0.77$ |
| 北大西洋强增温 | 活跃期 $k=0.548$ vs 北太平洋 $0.382$ K/Sv（高 43%）|
| 相关同样最强 | $r=0.598$ vs $0.477$；$p$ 中位数 $6.3\times10^{-7}$ vs $1.8\times10^{-4}$ |
| 响应同步 | lag 0 处 $r$ 最负；显著窗口 $-8$—$+6$ ka |
| 冰盖污染 | 全样本劳伦泰德区 $k\approx-0.5$ 到 $-0.9$ K/Sv，不是 AMOC 信号 |

**引用全部海陆版结果时必须同时给出活跃期（AMOC > 1 Sv，$n=58$）版本。**

---

## 四、复现

```bash
jupyter nbconvert --to notebook --execute --inplace 20261215_球谐分解_图3.1-3.7.ipynb
jupyter nbconvert --to html 20261215_球谐分解_图3.1-3.7.ipynb
python md2html.py
```

依赖：`numpy`、`matplotlib`、`scipy`、`nbformat`、`mistune`。
notebook 在**本目录下**运行（用 `os.getcwd()` 定位 `data/`）。

---

## 五、方法要点

- **加权**：$w=\sqrt{\cos\varphi}$（全部海陆，不乘 $f_{ocn}$），因为球谐正交性只在完整球面上成立；
- **主结果**：全部 120 帧 + 活跃期 58 帧（AMOC > 1 Sv）两组并列；
- **显著性与时间标注**：$p$ 由 $r$ 与 $n$ 换算（$t$ 检验）；时间标签取窗口中心。

---

## 引用

若使用本目录的图或数据，请注明：

> 基于 CLIMBER-X 规定冰盖瞬变试验（Tarasov GLAC-1D，122 ka BP—0 BP）的球谐分解与 AMOC 相关分析，2026-12-15。

作者：邓白宇（北京大学城市与环境学院）
