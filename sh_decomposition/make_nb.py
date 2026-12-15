# -*- coding: utf-8 -*-
"""生成「图 3.1—3.7 合并」的 Jupyter Notebook（从 data/ 复现各图）。"""

import os

import nbformat as nbf
from nbformat.v4 import new_code_cell, new_markdown_cell

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "20261215_球谐分解_图3.1-3.7.ipynb")

nb = nbf.v4.new_notebook()
cells = []

cells.append(new_markdown_cell(r"""# 球谐分解与 AMOC：图 3.1—3.7

对应学位论文第三章的 7 张图。本 notebook 从 `data/` 里的归档数组出发，
逐步复现每张图；**不需要原始的 14 个 `cmn.nc`**——`data/tskin_5deg.npz` 已归档
120 帧 × 36×72 的温度场，可重算 $k$、$r$、$p$ 等全部量。

**约定**：$\varphi$ 纬度（赤道 0，北正），$\lambda$ 经度（本初子午线 0，东正西负），
$P_l^m$ 含 Condon–Shortley 相位 $(-1)^m$。

| 符号 | 含义 | 单位 |
|---|---|---|
| $T(\varphi,\lambda,t)$ | 地表皮层温度 `tskin` | K |
| $c_{lm}(t)$ | 实球谐展开系数 | K |
| $k$ | 逐点回归斜率 | K/Sv |
| $r$ | 逐点相关系数 | — |
| $p$ | 显著性 | — |
| $\tau$ | 滞后（正 = AMOC 领先）| ka |"""))

cells.append(new_code_cell(r"""import json
import os

import numpy as np
import matplotlib
import matplotlib.pyplot as plt
from math import factorial, sqrt, pi
from scipy import stats as st

plt.rcParams.update({
    "font.sans-serif": ["Microsoft YaHei", "DejaVu Sans"],
    "axes.unicode_minus": False,
    "font.size": 9.5,
})

HERE = os.getcwd()                 # 本 notebook 需在本目录下运行
DATA = os.path.join(HERE, "data")

D = json.load(open(os.path.join(DATA, "coef_allsurf.json"), encoding="utf-8"))
age = np.array(D["age"])
labs = [tuple(x) for x in D["labels"]]
coef = np.array(D["coef"])
amoc = np.array(D["amoc"])
co2 = np.array(D["co2"])
MASK = np.array(D["mask_active"], bool)
idx = {l: j for j, l in enumerate(labs)}

r_all = np.load(os.path.join(DATA, "r_all.npy"))
r_act = np.load(os.path.join(DATA, "r_act.npy"))
p_all = np.load(os.path.join(DATA, "p_all.npy"))
p_act = np.load(os.path.join(DATA, "p_act.npy"))
focn = np.load(os.path.join(DATA, "focn_5deg.npy"))
lat = np.load(os.path.join(DATA, "lat5.npy"))
lon = np.load(os.path.join(DATA, "lon5.npy"))
LON, LAT = np.meshgrid(lon, lat)

# 归档的温度场（120 帧 × 36×72），float32
_Z = np.load(os.path.join(DATA, "tskin_5deg.npz"))
TSKIN = _Z["tskin"].astype(float)

print("coef", coef.shape, " amoc", amoc.shape, " 活跃期 n =", int(MASK.sum()))
print("r_all", r_all.shape, " p_all", p_all.shape, " 网格", lat.size, "x", lon.size)
print("TSKIN", TSKIN.shape, "dtype", _Z["tskin"].dtype)"""))

cells.append(new_markdown_cell(r"""## 数据与方法

温度场在 36×72（$5°\times5°$）网格上、每 1000 年一帧，共 $N=120$ 帧（121 → 0 ka）。
用实球谐函数展开：

$$c_{lm}(t)=\int_{-\pi}^{\pi}\!\!\int_{-\pi/2}^{\pi/2} T(\varphi,\lambda,t)\,Y_{lm}(\varphi,\lambda)\,\cos\varphi\;d\varphi\,d\lambda$$

离散实现是在 36×72 格点上以 $w=\sqrt{\cos\varphi}$ 加权的最小二乘
（权重来自面积元 $d\Omega=\cos\varphi\,d\varphi\,d\lambda$）：

$$\mathbf{c}(t)=\arg\min_{\mathbf{c}}\sum_{j,i} w_j\Big[T_{ji}(t)-\sum_{lm}c_{lm}(t)\,Y_{lm}(\varphi_j,\lambda_i)\Big]^2$$

$l\le3$ 的 16 个基函数见下一节；$l\le4$ 的 25 个系数已在 `coef_allsurf.json` 中。"""))

cells.append(new_markdown_cell(r"""### 实球谐函数

$$Y_{lm}(\varphi,\lambda)=\begin{cases}
N_{lm}P_l^m(\sin\varphi) & m=0\\
\sqrt{2}\,N_{lm}P_l^{|m|}(\sin\varphi)\cos(|m|\lambda) & m>0\\
\sqrt{2}\,N_{lm}P_l^{|m|}(\sin\varphi)\sin(|m|\lambda) & m<0
\end{cases}
\qquad
N_{lm}=\sqrt{\frac{(2l+1)}{4\pi}\frac{(l-|m|)!}{(l+|m|)!}}$$"""))

cells.append(new_code_cell(r"""def leg(lmax, x):
    P = {(0, 0): np.ones_like(x)}
    for m in range(1, lmax + 1):
        P[(m, m)] = -(2 * m - 1) * np.sqrt(1 - x * x) * P[(m - 1, m - 1)]
    for m in range(0, lmax + 1):
        if m + 1 <= lmax:
            P[(m + 1, m)] = (2 * m + 1) * x * P[(m, m)]
        for l in range(m + 2, lmax + 1):
            P[(l, m)] = ((2 * l - 1) * x * P[(l - 1, m)] - (l + m - 1) * P[(l - 2, m)]) / (l - m)
    return P


def norm(l, m):
    return sqrt((2 * l + 1) * factorial(l - abs(m)) / (4 * pi * factorial(l + abs(m))))


def sh(l, m, lmax=4):
    P = leg(lmax, np.sin(np.deg2rad(lat)))
    am = abs(m)
    p = P[(l, am)]
    if m == 0:
        y = p[:, None] * np.ones_like(LON)
    elif m > 0:
        y = p[:, None] * np.cos(am * np.deg2rad(LON))
    else:
        y = p[:, None] * np.sin(am * np.deg2rad(LON))
    return y * norm(l, am) * (np.sqrt(2) if m > 0 else 1)"""))

cells.append(new_markdown_cell(r"""## 图 3.1 实球谐基函数的形状

$l\le3$ 共 16 个，第 $l$ 行按 $1/3/5/7$ 个居中排列。每幅图**各自归一化到 $\pm1$**，
只反映形态，不能跨图比较振幅。"""))

cells.append(new_code_cell(r"""from matplotlib import gridspec
from matplotlib.cm import ScalarMappable
from matplotlib.colors import Normalize

CN = {(0, 0): "全球平均", (1, 0): "南北不对称", (1, -1): "东西偶极（sinλ）",
      (1, 1): "东西偶极（cosλ）", (2, 0): "极地-赤道梯度", (2, -1): "波数 1",
      (2, 1): "波数 1", (2, -2): "波数 2", (2, 2): "波数 2", (3, 0): "高纬-中纬",
      (3, -1): "波数 1", (3, 1): "波数 1", (3, -2): "波数 2", (3, 2): "波数 2",
      (3, -3): "波数 3", (3, 3): "波数 3"}

fig = plt.figure(figsize=(17.0, 9.6))
gs = gridspec.GridSpec(4, 7, figure=fig, hspace=0.30, wspace=0.12,
                       left=0.03, right=0.99, top=0.91, bottom=0.175)
for l in range(4):
    ms = list(range(-l, l + 1))
    start = (7 - len(ms)) // 2
    for k, m in enumerate(ms):
        ax = fig.add_subplot(gs[l, start + k])
        yv = sh(l, m)
        vm = np.abs(yv).max()
        ax.pcolormesh(LON, LAT, yv, cmap="RdBu_r", shading="auto", vmin=-vm, vmax=vm)
        ax.contourf(LON, LAT, focn, levels=[-0.1, 0.5], colors=["#ffffff"], alpha=0.55)
        ax.contour(LON, LAT, focn, levels=[0.5], colors="#333333", linewidths=0.45)
        ax.set_xticks([]); ax.set_yticks([])
        ax.set_title("$Y_{%d,%d}$  %s" % (l, m, CN[(l, m)]), fontsize=9)

cax = fig.add_axes([0.31, 0.048, 0.38, 0.020])
sm = ScalarMappable(norm=Normalize(vmin=-1, vmax=1), cmap="RdBu_r")
cb = fig.colorbar(sm, cax=cax, orientation="horizontal")
cb.set_ticks([-1, -0.5, 0, 0.5, 1])
cb.set_ticklabels(["−1.0", "−0.5", "0", "+0.5", "+1.0"])
cb.set_label("相对峰值（每幅图各自归一化，仅供看形状，不能跨图比较）", fontsize=9)
fig.text(0.31, 0.145, "红 = 正（$Y_{lm}>0$）   蓝 = 负（$Y_{lm}<0$）   白 = 零", fontsize=10, ha="left")
fig.text(0.31, 0.122, "白色半透明块 = 陆地（0 ka 的 $f_{ocn}$）   黑线 = 海岸线；本版本陆地也参与拟合", fontsize=10, ha="left")
fig.suptitle("实球谐基函数 $Y_{lm}$ 的全部形状（$l=0\\ldots3$，共 16 个）\n"
             "第 $l$ 行按 1 / 3 / 5 / 7 个居中排列", fontsize=12.5)
plt.show()"""))

cells.append(new_markdown_cell(r"""## 补充：展开系数的量级与时间序列（$l\le3$）

### 量级对比

对每个分量统计 $|\overline{c_{lm}}|$（静态量级）与时间标准差 $\sigma$（变化幅度），
横轴用 log——$c_{0,0}$（1017 K）比最小的 $c_{2,-1}$（0.0145）大约 $7\times10^4$ 倍。"""))

cells.append(new_code_cell(r"""lcol = {0: "#34495e", 1: "#2e7d32", 2: "#c0392b", 3: "#8e44ad"}
rows_c = []
for l in range(4):
    for m in range(-l, l + 1):
        v = coef[:, idx[(l, m)]]
        rows_c.append((l, m, abs(v.mean()), v.std()))

names_c = ["$c_{%d,%d}$" % (r[0], r[1]) for r in rows_c]
mean_abs = np.array([r[2] for r in rows_c])
std_c = np.array([r[3] for r in rows_c])
colors_c = [lcol[r[0]] for r in rows_c]
yp = np.arange(len(rows_c))

fig, axs = plt.subplots(1, 2, figsize=(13.4, 6.2), constrained_layout=True)

ax = axs[0]
ax.barh(yp, mean_abs, color=colors_c)
ax.set_xscale("log")
ax.set_yticks(yp)
ax.set_yticklabels(names_c, fontsize=8.5)
ax.invert_yaxis()
for i, v in enumerate(mean_abs):
    ax.text(max(v, 1e-3) * 1.25, i, "%.3g" % v, va="center", fontsize=7.5, color="#333")
ax.set_xlabel("|均值|（K）  ——  log 轴")
ax.set_title("a  |mean|：静态量级")
ax.grid(alpha=0.2, axis="x", which="both")
ax.set_xlim(1e-3, 3e4)

ax = axs[1]
ax.barh(yp, std_c, color=colors_c)
ax.set_xscale("log")
ax.set_yticks(yp)
ax.set_yticklabels([""] * len(rows_c))
ax.invert_yaxis()
for i, v in enumerate(std_c):
    ax.text(v * 1.25, i, "%.3g" % v, va="center", fontsize=7.5, color="#333")
ax.set_xlabel("时间标准差 σ（K）  ——  log 轴")
ax.set_title("b  σ：随时间变化的幅度")
ax.grid(alpha=0.2, axis="x", which="both")
ax.set_xlim(1e-3, 3e2)

handles = [plt.Rectangle((0, 0), 1, 1, color=lcol[l]) for l in range(4)]
axs[1].legend(handles, ["l=0", "l=1", "l=2", "l=3"], fontsize=8, loc="lower right")

fig.suptitle("$l\\leq3$ 各分量 $c_{lm}$ 的量级对比（$c_{00}\\approx1017$ K 主要来自全球平均温度）",
             fontsize=12)
plt.show()"""))

cells.append(new_markdown_cell(r"""### 时间序列

$l\le3$ 的 16 个 $c_{lm}(t)$，122 ka BP → 0 BP，每 1000 年一个点（共 120 个）。
按 $2l+1$ 居中排列（$l=0,1,2,3$ 四行分别 1 / 3 / 5 / 7 个）。

**$c_{0,0}$ 已去均值**（原值约 1017 K，直接画看不出变化）；其余分量均值本来就接近 0。
纵轴每幅图各自定标，量级对比见图 1.5-a。"""))

cells.append(new_code_cell(r"""fig = plt.figure(figsize=(17.5, 11.0))
gs_t = gridspec.GridSpec(4, 7, figure=fig, hspace=0.48, wspace=0.34,
                         left=0.045, right=0.99, top=0.915, bottom=0.065)

for l in range(4):
    ms = list(range(-l, l + 1))
    start = (7 - len(ms)) // 2
    for k, m in enumerate(ms):
        ax = fig.add_subplot(gs_t[l, start + k])
        v = coef[:, idx[(l, m)]]
        ttl = "$c_{%d,%d}$  %s" % (l, m, CN[(l, m)])
        if l == 0:
            v = v - v.mean()
            ttl = "$c_{0,0}$  全球平均（去均值，除以 $\\sqrt{4\\pi}$ 即温度距平）"
        ax.plot(age, v, "-", color=lcol[l], lw=1.3)
        ax.axhline(0, color="#777777", lw=0.6, ls=":")
        ax.set_xlim(122, 0)
        ax.grid(alpha=0.18)
        ax.set_title(ttl, fontsize=8.6)
        ax.tick_params(labelsize=6.8)
        if k == 0:
            ax.set_ylabel("K", fontsize=7.5)
        if l == 3:
            ax.set_xlabel("年代（ka BP）", fontsize=7.5)

fig.suptitle("$l\\leq3$ 的实球谐展开系数 $c_{lm}(t)$：122 ka BP → 0 BP（每 1000 年一个点，共 120 个）",
             fontsize=12.5, y=0.985)
fig.text(0.5, 0.022, "注：$c_{0,0}$ 已去均值（其余分量均值本来就接近 0）；纵轴单位 K",
         ha="center", va="bottom", fontsize=8.5, color="#444444")
plt.show()"""))

cells.append(new_markdown_cell(r"""## 图 3.2 展开系数与 AMOC 的相关

相关系数与显著性：

$$r=\frac{\sum_t(x_t-\bar x)(y_t-\bar y)}{\sqrt{\sum_t(x_t-\bar x)^2\sum_t(y_t-\bar y)^2}},\qquad
p=2\,S_t\!\left(\frac{|r|\sqrt{n-2}}{\sqrt{1-r^2}};\,n-2\right)$$

灰 = 全部年份（$n=120$），红 = 仅 AMOC > 1 Sv（$n=58$）。"""))

cells.append(new_code_cell(r"""def pfmt(p):
    if p < 1e-15:
        return "<1e-15"
    if p < 1e-3:
        return "%.1e" % p
    return "%.3f" % p


rows = []
for lab in labs:
    if lab[0] > 3:
        continue
    v = coef[:, idx[lab]]
    r1, p1 = st.pearsonr(amoc, v)
    r2, p2 = st.pearsonr(amoc[MASK], v[MASK])
    rows.append((lab, r1, p1, r2, p2))

sel = sorted(rows, key=lambda x: (x[0][0], x[0][1]), reverse=True)
fig, ax = plt.subplots(figsize=(11.5, 8.6), constrained_layout=True)
yp = np.arange(len(sel))
ax.barh(yp + 0.2, [r[1] for r in sel], 0.38, color="#7f8c8d", label="全部年份（n=120）")
ax.barh(yp - 0.2, [r[3] for r in sel], 0.38, color="#c0392b", label="仅 AMOC > 1 Sv（n=%d）" % MASK.sum())
ax.set_yticks(yp)
ax.set_yticklabels(["$Y_{%d,%d}$" % r[0] for r in sel], fontsize=8.5)
ax.axvline(0, color="k", lw=0.8)
for i, r in enumerate(sel):
    ax.text(r[1] + (0.02 if r[1] >= 0 else -0.02), i + 0.2, "%.2f p%s" % (r[1], pfmt(r[2])),
            va="center", ha="left" if r[1] >= 0 else "right", fontsize=6.8, color="#555")
    ax.text(r[3] + (0.02 if r[3] >= 0 else -0.02), i - 0.2, "%.2f p%s" % (r[3], pfmt(r[4])),
            va="center", ha="left" if r[3] >= 0 else "right", fontsize=6.8, color="#c0392b")
lo = min(min(r[1], r[3]) for r in sel)
hi = max(max(r[1], r[3]) for r in sel)
ax.set_xlim(lo - 0.45, hi + 0.45)
ax.set_xlabel("与 AMOC 的相关系数 r（标注为 p 值）")
ax.set_title("全部海陆：各分量与 AMOC 的相关（l \u2264 3）")
ax.legend(fontsize=9)
ax.grid(alpha=0.2, axis="x")
plt.show()"""))

cells.append(new_markdown_cell(r"""## 图 3.3 逐点线性回归的斜率 $k$

对每个格点：

$$T_{ji}(t)=k_{ji}\cdot\mathrm{AMOC}(t)+b_{ji},\qquad
k_{ji}=\frac{\sum_t(x_t-\bar x)(T_t^{(ji)}-\bar T^{(ji)})}{\sum_t(x_t-\bar x)^2}$$

数据来自 `data/tskin_5deg.npz` 的 120 帧温度场（$5°\times5°$）。"""))

cells.append(new_code_cell(r"""def kmap(m):
    out = np.empty(TSKIN.shape[1:])
    for j in range(TSKIN.shape[1]):
        for i in range(TSKIN.shape[2]):
            out[j, i] = np.polyfit(amoc[m], TSKIN[m, j, i], 1)[0]
    return out


fp_all = kmap(np.ones(len(age), bool))
fp_act = kmap(MASK)

# 自查：由归档温度场重算 r，与归档 r 应完全一致
_r_chk = np.empty(TSKIN.shape[1:])
for j in range(TSKIN.shape[1]):
    for i in range(TSKIN.shape[2]):
        _r_chk[j, i] = np.corrcoef(amoc[MASK], TSKIN[MASK, j, i])[0, 1]
print("重算 r_act 与归档的最大差: %.2e" % np.abs(_r_chk - r_act).max())

LONg, LATg = LON, LAT
vmax = max(np.abs(fp_all).max(), np.abs(fp_act).max())
fig, axs = plt.subplots(1, 2, figsize=(14.6, 5.0), constrained_layout=True)
for ax, fp, tag, n in [(axs[0], fp_all, "全部年份", 120),
                       (axs[1], fp_act, "仅 AMOC > 1 Sv", int(MASK.sum()))]:
    im = ax.pcolormesh(LONg, LATg, fp, cmap="RdBu_r", shading="auto", vmin=-vmax, vmax=vmax)
    ax.contour(LONg, LATg, fp, levels=[0], colors="#555555", linewidths=0.45, linestyles=":")
    ax.contour(LONg, LATg, focn, levels=[0.5], colors="k", linewidths=0.9)
    ax.set_xticks(np.arange(-150, 181, 30)); ax.set_yticks(np.arange(-80, 81, 20))
    ax.set_title("%s（n=%d）" % (tag, n))
    ax.set_xlabel("经度"); ax.set_ylabel("纬度")
    plt.colorbar(im, ax=ax, label="K/Sv")
fig.suptitle("全部海陆：AMOC 温度指纹（K/Sv）", fontsize=12.5)
plt.show()"""))

cells.append(new_markdown_cell(r"""## 图 3.4 逐点线性回归的相关系数 $r$

$$r_{ji}=\frac{\sum_t(x_t-\bar x)(T_t^{(ji)}-\bar T^{(ji)})}
{\sqrt{\sum_t(x_t-\bar x)^2}\;\sqrt{\sum_t(T_t^{(ji)}-\bar T^{(ji)})^2}}$$

`r_all.npy` / `r_act.npy` 就是逐格点的 $r$（36×72）。"""))

cells.append(new_code_cell(r"""fig, axs = plt.subplots(1, 2, figsize=(14.6, 5.0), constrained_layout=True)
for ax, rr, tag, n in [(axs[0], r_all, "全部年份", 120),
                       (axs[1], r_act, "仅 AMOC > 1 Sv", int(MASK.sum()))]:
    im = ax.pcolormesh(LON, LAT, rr, cmap="RdBu_r", shading="auto", vmin=-1, vmax=1)
    ax.contour(LON, LAT, rr, levels=[0], colors="#555555", linewidths=0.45, linestyles=":")
    ax.contour(LON, LAT, focn, levels=[0.5], colors="k", linewidths=0.9)
    ax.set_xticks(np.arange(-150, 181, 30)); ax.set_yticks(np.arange(-80, 81, 20))
    ax.set_title("%s（n=%d）" % (tag, n))
    ax.set_xlabel("经度"); ax.set_ylabel("纬度")
    plt.colorbar(im, ax=ax, label="相关系数 $r$")
fig.suptitle("温度与 AMOC 的相关系数 $r$", fontsize=12.5)
plt.show()"""))

cells.append(new_markdown_cell(r"""## 图 3.5 逐点线性回归的 $p$ 值

由 $r$ 与样本量换算：

$$t_{ji}=\frac{r_{ji}\sqrt{n-2}}{\sqrt{1-r_{ji}^2}},\qquad
p_{ji}=2\big[1-F_t(|t_{ji}|;\,n-2)\big]$$

色标是 $\log_{10}(1/p)$，**越亮越显著**；左右两图各自独立色标。"""))

cells.append(new_code_cell(r"""from matplotlib.lines import Line2D


def neglog10p(r, n):
    r = np.clip(r, -0.999999, 0.999999)
    t = r * np.sqrt((n - 2) / (1 - r ** 2))
    p = 2 * st.t.sf(np.abs(t), n - 2)
    return -np.log10(np.clip(p, 1e-40, 1.0)), p


nl_all, pp_all = neglog10p(r_all, 120)
nl_act, pp_act = neglog10p(r_act, int(MASK.sum()))

fig, axs = plt.subplots(1, 2, figsize=(15.2, 5.4), constrained_layout=True)
for ax, nl, pp, tag, n in [(axs[0], nl_all, pp_all, "全部年份", 120),
                           (axs[1], nl_act, pp_act, "仅 AMOC > 1 Sv", int(MASK.sum()))]:
    vmax = max(5.0, np.ceil(nl.max() / 5.0) * 5.0)
    im = ax.pcolormesh(LON, LAT, nl, cmap="magma", shading="auto", vmin=0, vmax=vmax)
    ax.contour(LON, LAT, nl, levels=[-np.log10(0.05)], colors="w", linewidths=1.3, linestyles="--")
    ax.contour(LON, LAT, focn, levels=[0.5], colors="#00d0ff", linewidths=1.0)
    ax.set_xticks(np.arange(-150, 181, 30)); ax.set_yticks(np.arange(-80, 81, 20))
    ax.set_title("%s（n=%d）\n显著格点：p<0.05 占 %.0f%%，p<0.001 占 %.0f%%"
                 % (tag, n, 100 * (pp < 0.05).mean(), 100 * (pp < 0.001).mean()), fontsize=10)
    ax.set_xlabel("经度"); ax.set_ylabel("纬度")
    cb = plt.colorbar(im, ax=ax, label="$\\log_{10}(1/p)$")
    step = 5 if vmax <= 20 else 10
    ticks = np.arange(0, vmax + 0.1, step)
    cb.set_ticks(ticks); cb.set_ticklabels(["%d" % v for v in ticks])
    handles = [Line2D([0], [0], color="#00d0ff", lw=1.2, label="陆地边界"),
               Line2D([0], [0], color="w", lw=1.3, ls="--", label="$p=0.05$ 等值线")]
    ax.legend(handles=handles, loc="lower left", fontsize=8, framealpha=0.85,
              facecolor="#222222", labelcolor="white", edgecolor="#888888")
fig.suptitle("温度与 AMOC 相关系数的显著性：色标为 $\\log_{10}(1/p)$（左右各自独立标度）", fontsize=12)
plt.show()

print("p<0.05 占比：全部 %.1f%%，活跃 %.1f%%" % (
    100 * (pp_all < 0.05).mean(), 100 * (pp_act < 0.05).mean()))"""))

cells.append(new_markdown_cell(r"""## 图 3.6 / 3.7 滞后相关

滞后相关定义为

$$r(\tau)=\mathrm{corr}\big[\mathrm{AMOC}(t),\,c_{lm}(t+\tau)\big],\qquad \tau\in[-10,10]\ \mathrm{ka}$$

$\tau>0$ 表示 **AMOC 领先**。"""))

cells.append(new_code_cell(r"""LAGS = np.arange(-10, 11, 1)


def lag_rp(x, y, lags):
    n = len(x)
    rr, pp = [], []
    for lag in lags:
        if lag >= 0:
            a_, b_ = x[:n - lag], y[lag:]
        else:
            a_, b_ = x[-lag:], y[:n + lag]
        if len(a_) < 6:
            rr.append(np.nan); pp.append(np.nan)
            continue
        r_, p_ = st.pearsonr(a_, b_)
        rr.append(r_); pp.append(p_)
    return np.array(rr), np.array(pp)


SERIES = [
    ("Y_{2,1} 全部", *(lag_rp(amoc, coef[:, idx[(2, 1)]], LAGS)), "#7f8c8d", "--"),
    ("Y_{2,1} 活跃", *(lag_rp(amoc[MASK], coef[MASK, idx[(2, 1)]], LAGS)), "#c0392b", "-"),
    ("Y_{1,1} 全部", *(lag_rp(amoc, coef[:, idx[(1, 1)]], LAGS)), "#95a5a6", ":"),
    ("Y_{1,1} 活跃", *(lag_rp(amoc[MASK], coef[MASK, idx[(1, 1)]], LAGS)), "#8e44ad", "-."),
]

fig, ax = plt.subplots(figsize=(13.0, 6.2), constrained_layout=True)
for k_, rr, pp, col, ls in SERIES:
    ax.plot(LAGS, rr, "o" + ls, color=col, lw=1.5, ms=4, label=k_)
ax.axvline(0, color="k", lw=1.0, ls=":")
ax.axhline(0, color="k", lw=0.6)
ax.set_xlabel("滞后（ka，正值 = AMOC 领先）")
ax.set_ylabel("相关系数 r")
ax.set_title("全部海陆：$Y_{2,1}$ 与 $Y_{1,1}$ 的滞后相关（r）")
ax.legend(fontsize=8.5, ncol=2); ax.grid(alpha=0.2); ax.set_xticks(LAGS)
plt.show()

FLOOR = 1e-18
fig, ax = plt.subplots(figsize=(13.0, 6.2), constrained_layout=True)
ax.axhspan(0.05, 8.0, color="#d5d8dc", alpha=0.35, zorder=0)
for k_, rr, pp, col, ls in SERIES:
    ax.semilogy(LAGS, np.clip(pp, FLOOR, None), "o" + ls, color=col, lw=1.5, ms=4, label=k_)
ax.axhline(0.05, color="#c0392b", lw=2.2, zorder=5, label="显著性阈值 p = 0.05")
ax.axhline(0.01, color="#e67e22", ls=":", lw=1.2, zorder=4, label="p = 0.01")
ax.axvline(0, color="k", lw=1.0, ls=":")
ax.set_xlabel("滞后（ka，正值 = AMOC 领先）")
ax.set_ylabel("p 值（对数坐标）")
ax.set_title("全部海陆：滞后相关的 p 值")
ax.legend(fontsize=8, ncol=2, loc="lower left"); ax.grid(alpha=0.25, which="both")
ax.set_xticks(LAGS); ax.set_ylim(FLOOR * 0.6, 8.0)
plt.show()"""))

cells.append(new_markdown_cell(r"""## 结论

1. **$Y_{2,1}$ 是最稳健的 AMOC 指标**：全部 $r=-0.904$，活跃 $r=-0.806$；
2. **$Y_{1,1}$ 对应太平洋—大西洋跷跷板**：全部 $r=-0.75$，活跃 $r=-0.57$；
3. **$Y_{2,-1}$ 不稳健**（活跃期 $r=+0.04$，$p=0.77$）；
4. **北大西洋特异性增温**：活跃期 $k=0.548$ vs 北太平洋 $0.382$ K/Sv（高 43%），
   $r=0.598$ vs $0.477$，$p$ 中位数 $6.3\times10^{-7}$ vs $1.8\times10^{-4}$；
5. **响应是同步的**：lag 0 处 $r$ 最负，显著窗口 $-8$—$+6$ ka；
6. **全样本含冰盖污染**：图 3.3 左图劳伦泰德区 $k\approx-0.5$ 到 $-0.9$ K/Sv 不是 AMOC 信号。

**引用全部海陆版结果时必须同时给出活跃期版本。**"""))

nb["cells"] = cells
nbf.write(nb, OUT)
print("wrote", OUT, "共", len(cells), "个单元")
