# 南北半球温度：CLIMBER-X vs 多源重建（LGMR / LMR v2.1 / HadCRUT5）

CLIMBER-X 规定冰盖瞬态（122 ka BP → 0 BP）的南北半球平均温度，与 Osman et al. (2021)
资料同化重建的对比。**两者都是绝对温度，直接比较，不做任何对齐。**

![对比图](南北半球温度对比.png)

---

## 结论速览

| 半球 | $r$ | RMSE | 偏差（模式−重建） | 集合 $\sigma$ | 偏差 / $\sigma$ |
|---|---:|---:|---:|---:|---:|
| **北半球** | 0.948 | **1.25 °C** | **−0.13 °C** | 0.51 °C | 0.3（不显著） |
| **南半球** | 0.971 | 3.22 °C | **+3.14 °C** | 0.34 °C | **9.4（显著）** |
| **全球** | 0.959 | 1.73 °C | **+1.51 °C** | 0.32 °C | **4.8（显著）** |

**北半球几乎完美；南半球时间演变对但整体偏暖 3.2 °C，达到集合标准差的 9.4 倍。**

---

## 数据来源

### 重建

> Osman, M. B., Tierney, J. E., Zhu, J., Tardif, R., Hakim, G. J., King, J., & Poulsen, C. J. (2021).
> Globally resolved surface temperatures since the Last Glacial Maximum.
> *Nature*, **599**(7884), 239–244. <https://doi.org/10.1038/s41586-021-03984-4>

NOAA/WDS Paleoclimatology，study 33112，DOI `10.25921/njxd-hg08`，1.9°×2.5° 格点，100—23,900 yr BP，200 年步长。

**末次千年的两条补充序列：**

> **LMR v2.1** — Tardif, R., Hakim, G. J., Perkins, W. A., Horlick, K. A., Erb, M. P., Emile-Geay, J., Anderson, D. M., Steig, E. J., & Noone, D. (2019).
> Last Millennium Reanalysis with an expanded proxy database and seasonal proxy modeling.
> *Climate of the Past*, **15**(4), 1251–1273. <https://doi.org/10.5194/cp-15-1251-2019>
> 数据：NOAA/WDS Paleoclimatology，study 27850（`tardif2019lmr/v2_1`）

> **HadCRUT5** — Morice, C. P., Kennedy, J. J., Rayner, N. A., Winn, J. P., Hogan, E., Killick, R. E., Dunn, R. J. H., Osborn, T. J., Jones, P. D., & Simpson, I. R. (2021).
> An updated assessment of near-surface temperature change from 1850: The HadCRUT5 data set.
> *Journal of Geophysical Research: Atmospheres*, **126**(3), e2019JD032361. <https://doi.org/10.1029/2019JD032361>
> 数据：Met Office Hadley Centre，`https://www.metoffice.gov.uk/hadobs/hadcrut5/`（5.0.2.0 版半球年均序列）

用到两个文件：

| 文件 | 大小 | 用途 |
|---|---|---|
| `LGMR_SAT_climo.nc` | 12.7 MB | 集合平均场（交叉检验用） |
| `LGMR_SAT_ens.nc` | 3.1 GB | **500 个成员**，算真正的集合分布 |

**注意**：论文的 Extended Data Fig 7 给了半球曲线，但**没有对应的数据文件**，
所以半球平均是自行由格点场积分得到的。

### 模式

CLIMBER-X v1.0（Willeit et al., 2022, GMS），规定冰盖瞬态，`atm_ts.nc` 的 `tnh` / `tsh`。

---

## 方法

### 1 每个集合成员的半球平均

记 $w_j=\cos\phi_j$。对第 $m$ 个成员（$m=1,\dots,500$）：

$$
\bar T^{(m)}_N(t) = \frac{\sum_{\phi_j\ge0}\sum_k T^{(m)}(t,\phi_j,\lambda_k)\,w_j}
{\sum_{\phi_j\ge0}\sum_k w_j},\qquad
\bar T^{(m)}_S(t) = \frac{\sum_{\phi_j<0}\sum_k T^{(m)}(t,\phi_j,\lambda_k)\,w_j}
{\sum_{\phi_j<0}\sum_k w_j}
$$

**反例提醒**：不加权的格点平均会严重高估极区权重——极区格点面积小但温度极端。

### 2 集合统计量

$$
\bar T_N(t)=\frac{1}{M}\sum_{m=1}^{M}\bar T^{(m)}_N(t),\qquad
\sigma_N(t)=\sqrt{\frac{1}{M}\sum_{m=1}^{M}\left(\bar T^{(m)}_N(t)-\bar T_N(t)\right)^2}
$$

图中阴影为 **5—95 分位区间**（$M=500$）。

### 3 半球温差

**先对每个成员相减，再统计**：

$$
C^{(m)}(t)=\bar T^{(m)}_N(t)-\bar T^{(m)}_S(t)
$$

这样自动保留南北半球误差的相关性，不需要假设两者独立。

### 4 与模式的比较

$$
\Delta(t)=\bar T^{\mathrm{mod}}(t)-\bar T^{\mathrm{obs}}(t),\qquad
\mathrm{bias}=\overline{\Delta},\qquad
\mathrm{RMSE}=\sqrt{\overline{\Delta^2}},\qquad
r=\mathrm{corr}\left(\bar T^{\mathrm{mod}},\bar T^{\mathrm{obs}}\right)
$$

---

## 不确定度是怎么来的（详解）

### 为什么不直接用 `sat_std`

`LGMR_SAT_climo.nc` 里只有**逐格点**的集合标准差 `sat_std`。
把它聚合成"半球平均的不确定度"有两种极端：

| 算法 | 结果 | 假设 |
|---|---|---|
| 误差传播 $\sqrt{\sum(w_i\sigma_i)^2}/\sum w_i$ | **±0.01 °C** | 格点误差**完全独立** → 空间平均把误差压没 |
| 面积加权平均 $\sum w_i\sigma_i/\sum w_i$ | **NH ±0.90、SH ±0.56 °C** | 格点误差**完全相关** → 空间平均无效 |

**两者都不对**。真实值取决于误差的空间相关长度。

### 正确做法：按成员算

下载 `LGMR_SAT_ens.nc`（3.1 GB，500 个成员的完整格点场），
对**每个成员**做半球平均，得到 500 条序列，再取分位数。

结果（0.1 ka 处）：

| 量 | 均值 | 集合 $\sigma$ | 5—95 区间 |
|---|---:|---:|---|
| 北半球 | 14.20 °C | **0.36 °C** | 13.60—14.79 |
| 南半球 | 12.77 °C | **0.22 °C** | 12.42—13.13 |
| 温差 $T_N-T_S$ | +1.43 °C | **0.41 °C** | 0.78—2.07 |

**与上界对照**：真实的 NH σ（0.36）比"完全相关"上界（0.90）小 **2.5 倍**，
比"完全独立"下界（0.01）大 **36 倍** —— 正如预期落在两者之间。

### 显著性

$$
\frac{|\mathrm{bias}_{\rm NH}|}{\sigma_{\rm NH}}=\frac{0.12}{0.51}=0.2,\qquad
\frac{|\mathrm{bias}_{\rm SH}|}{\sigma_{\rm SH}}=\frac{3.16}{0.34}=\mathbf{9.4}
$$

**南半球的偏暖是集合标准差的 9.4 倍——远超重建不确定度。**

半球等面积，所以全球偏差是两者的算术平均：

`\mathrm{bias}_G=\frac{\mathrm{bias}_N+\mathrm{bias}_S}{2}=\frac{-0.13+3.14}{2}=+1.51\ \text{°C}` 

**即全球偏暖完全由南半球贡献，北半球全球无偏。**

### 交叉检验

用 `climo` 文件的集合平均场独立积分，得 NH(0.1 ka) = **14.20 °C**，
与 500 个成员的平均 **14.20 °C** 完全一致（差 −0.000 °C）✓

---

## 图

| 面板 | 内容 |
|---|---|
| **a** | 南北半球绝对温度（22 → 0 ka），右端**断轴**放大 1 ka 以来（LGMR / LMR / HadCRUT5 / 模式） |
| **b** | 半球温差 $T_N - T_S$，同样带断轴 |

**配色**：北半球红、南半球蓝；模型深色、Osman 浅色。

**右段的配色区分**：LGMR 深红/深蓝（带点）、模式亮红/亮蓝、**LMR 橙/青**、**HadCRUT5 紫/绿**，
后两者刻意避开红蓝色系，以便从 LGMR 与模式的曲线中分辨出来。
**阴影层**（仿 Osman 原文 Extended Data Fig 7）：从外到内为 **5—95、10—90、20—80、30—70、40—60 分位**，颜色渐深，中央为中位数线。

**断轴**：主轴覆盖 24—1 ka，右侧窄段覆盖 1—0 ka，断点 1 ka 在横轴上标出，两段共享纵轴，交界处有斜线标记（仿原文 Extended Data Fig 7）。

**蓝色竖带** = 新仙女木（12.9—11.7 ka）。

### 末次千年的数据衔接

LGMR 到 1850 CE 结束（100 yr BP），LMR v2.1 覆盖 1—1999 CE，HadCRUT5 覆盖 1850—2025 CE。
三者基准不同（LGMR 绝对温度、LMR 相对 1951—1980、HadCRUT5 相对 1961—1990），
统一锚定到 **LGMR 在 1850 CE 的绝对温度**：

`
T^{\mathrm{abs}}(y) = T^{\mathrm{anom}}(y) + \bigl[\bar T^{\mathrm{LGMR}}(1850) - T^{\mathrm{anom}}(1850)\bigr]
`

锚定偏移：LMR NH +14.63 °C / SH +12.93 °C，HadCRUT5 NH +14.51 °C / SH +13.10 °C。
**这是一个单点锚定**，1850 年之后三者的相对变化仍然各自独立。

---

## 三个发现

### 1 北半球：目前最好的一次对比

RMSE 1.25 °C、偏差 −0.12 °C、相关 0.948。比全球平均（RMSE ~2.3）和 LGM 海温（RMSE 4.2）都好。

### 2 南半球：起伏对、水平错

相关 0.971 —— 时间演变完全正确（冰期低、消冰期升、全新世平），但整体偏暖 3.2 °C。

**振幅对了、基线错了。**

### 3 半球温差符号反了

| | 重建 | 模式 |
|---|---:|---:|
| 现在 $T_N-T_S$ | **+1.43 ± 0.41 °C**（北更暖） | **−2.82 °C**（南更暖） |

真实世界北半球更暖（陆地多、南极冰盖冷），模式相反。差值 4.3 °C **远超集合不确定性**。

### 附带：模式的假振荡

左图里模式在 **18—22 ka 剧烈振荡**（NH 在 3.5—7.5 °C 之间跳），重建完全平滑。
这对应融水事件导致的 AMOC 反复关闭，**重建里没有**。

---

## 局限

1. **半球平均是自行积分的**，与作者图上曲线可能有细微差异（集合平均 vs 分位数）；
2. **只用 5—95 分位**，未画完整的 6 层分位带；
3. **南半球偏暖 3.2 °C 的成因未定位**，需拆分"南大洋 vs 南极"；
4. 模式用 0 ka 与重建的 0.1 ka 比较，相差 100 年，影响可忽略。

---

## 文件

| 文件 | 内容 |
|---|---|
| `README.md` | 本文件 |
| `南北半球温度对比.ipynb` | 可执行 notebook（含公式、集合统计） |
| `南北半球温度对比.html` | HTML 导出 |
| `南北半球温度对比.png` | 图件 |
| `calc_hemis.py` | 由 climo 场积分半球平均（交叉检验） |
| `lastmill.py` | LMR / HadCRUT5 十年平均与绝对温度锚定 |
| `ens_hemis.py` | 由 500 个成员算集合分布 |
| `osman_p18-18.png` | 原论文 Extended Data Fig 7 截图（对照） |
| `data/ens_hemis.npz` | **500 个成员的半球统计量**（24 KB，核心结果） |
| `data/LGMR_SAT_climo.nc` | 集合平均场 |
| `data/model_annual_timeseries.csv` | 模式逐年序列 |
| `data/readme-osman2021.txt` | NOAA 数据说明 |

> `LGMR_SAT_ens.nc`（3.1 GB）未上传；`data/ens_hemis.npz` 保存了由它算出的全部所需统计量。
> 重跑 `ens_hemis.py` 需要先下载该文件（建议用 FTP 通道，HTTPS 会被限流）。

## 复现

```bash
jupyter notebook 南北半球温度对比.ipynb
```

---

## BibTeX

```bibtex
@article{osman2021,
  author  = {Osman, Matthew B. and Tierney, Jessica E. and Zhu, Jiang and
             Tardif, Robert and Hakim, Gregory J. and King, Jonathan and Poulsen, Christopher J.},
  title   = {Globally resolved surface temperatures since the Last Glacial Maximum},
  journal = {Nature},
  year    = {2021},
  volume  = {599},
  number  = {7884},
  pages   = {239--244},
  doi     = {10.1038/s41586-021-03984-4}
}

@article{tardif2019,
  author  = {Tardif, Robert and Hakim, Gregory J. and Perkins, W. A. and Horlick, K. A. and
             Erb, M. P. and Emile-Geay, Julien and Anderson, D. M. and Steig, Eric J. and Noone, David},
  title   = {Last Millennium Reanalysis with an expanded proxy database and seasonal proxy modeling},
  journal = {Climate of the Past},
  year    = {2019},
  volume  = {15},
  number  = {4},
  pages   = {1251--1273},
  doi     = {10.5194/cp-15-1251-2019}
}

@article{morice2021,
  author  = {Morice, Colin P. and Kennedy, John J. and Rayner, Nick A. and Winn, J. P. and
             Hogan, E. and Killick, R. E. and Dunn, R. J. H. and Osborn, Tim J. and
             Jones, P. D. and Simpson, I. R.},
  title   = {An Updated Assessment of Near-Surface Temperature Change From 1850:
             The HadCRUT5 Data Set},
  journal = {Journal of Geophysical Research: Atmospheres},
  year    = {2021},
  volume  = {126},
  number  = {3},
  pages   = {e2019JD032361},
  doi     = {10.1029/2019JD032361}
}
```