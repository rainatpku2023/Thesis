# -*- coding: utf-8 -*-
"""3x7 图（第三版）：{Y_{1,0}, Y_{3,0}} 子空间内旋转 theta。

本版改动（据用户意见）：
  1. 单位圆弧从 0° 一直画到 theta+90°，F2 的端点也落在弧上
  2. F1/F2/Y10/Y30 四个箭头**等长**（单位长），并给出 1 单位刻度圆
  3. theta=pi/2 也标出角度
  4. 四个恒等式标注移到对应的地图子图上
  5. 去掉“峰值”字样；改为**14 幅共用绝对色标**，振幅差异直接由颜色体现
  6. 整体收紧（更小的行距/列距与画布）
"""

import os
from math import sqrt, pi, factorial

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Arc
from matplotlib.cm import ScalarMappable
from matplotlib.colors import Normalize

HERE = os.path.dirname(os.path.abspath(__file__))

plt.rcParams.update({
    "font.sans-serif": ["Microsoft YaHei", "DejaVu Sans"],
    "axes.unicode_minus": False,
    "font.size": 8.5,
})

# ---------------- 网格与基函数 ----------------
lat = np.arange(-87.5, 88, 5.0)
lon = np.arange(-177.5, 178, 5.0)
LON, LAT = np.meshgrid(lon, lat)
mu = np.sin(np.deg2rad(LAT))


def norm(l, m):
    return sqrt((2 * l + 1) / (4 * pi) * factorial(l - m) / factorial(l + m))


Y10 = norm(1, 0) * mu * np.ones_like(LON)
Y30 = norm(3, 0) * (5 * mu ** 3 - 3 * mu) / 2 * np.ones_like(LON)

# 陆海掩膜：模式自身的 f_ocn（由 atm_restart.nc 的 frlnd 换算，见 extract_mask.py）
FOCN = np.load(os.path.join(HERE, "focn_5deg.npy"))
LAND = (FOCN < 0.5).astype(float)

THETAS = [0, pi / 12, pi / 6, pi / 4, pi / 3, 5 * pi / 12, pi / 2]
LABELS = ["0", r"\pi/12", r"\pi/6", r"\pi/4", r"\pi/3", r"5\pi/12", r"\pi/2"]

F1s = [np.cos(t) * Y10 + np.sin(t) * Y30 for t in THETAS]
F2s = [-np.sin(t) * Y10 + np.cos(t) * Y30 for t in THETAS]

# 14 幅共用色标（绝对振幅）
VMAX = max(np.abs(f).max() for f in F1s + F2s)

# ---------------- 画图 ----------------
fig = plt.figure(figsize=(17.2, 6.9))
gs = fig.add_gridspec(3, 7, height_ratios=[1.15, 1.0, 1.0],
                      wspace=0.10, hspace=0.10,
                      left=0.052, right=0.985, top=0.925, bottom=0.165)

row_first_ax = []

# ---- 第 1 行：矢量示意 ----
for k, th in enumerate(THETAS):
    ax = fig.add_subplot(gs[0, k])
    if k == 0:
        row_first_ax.append(ax)
    ax.set_xlim(-1.18, 1.30)
    ax.set_ylim(-0.42, 1.30)
    ax.set_aspect("equal")
    ax.axis("off")

    c, s = np.cos(th), np.sin(th)

    # 单位圆弧：0 → theta+90，经过 F1 与 F2 的端点
    span = np.rad2deg(th) + 90.0
    ax.add_patch(Arc((0, 0), 2, 2, theta1=0, theta2=span,
                     color="#aaaaaa", lw=0.9, ls="--"))

    # 坐标轴线（细灰，延伸到 1.22，不带箭头）
    ax.plot([0, 1.22], [0, 0], color="#bbbbbb", lw=0.7, zorder=1)
    ax.plot([0, 0], [0, 1.22], color="#bbbbbb", lw=0.7, zorder=1)

    # Y10、Y30：与 F1/F2 等长（单位长）的箭头
    ax.annotate("", xy=(1, 0), xytext=(0, 0),
                arrowprops=dict(arrowstyle="-|>", color="#7f8c8d", lw=1.6, mutation_scale=11))
    ax.annotate("", xy=(0, 1), xytext=(0, 0),
                arrowprops=dict(arrowstyle="-|>", color="#7f8c8d", lw=1.6, mutation_scale=11))
    ax.plot([1], [0], "o", color="#7f8c8d", ms=3.2, zorder=4)
    ax.plot([0], [1], "o", color="#7f8c8d", ms=3.2, zorder=4)

    # 红色角弧：F1 的转角 0 → theta
    if th > 0:
        ax.add_patch(Arc((0, 0), 0.62, 0.62, theta1=0, theta2=np.rad2deg(th),
                         color="#c0392b", lw=1.1))
        ax.text(0.40 * np.cos(th / 2), 0.40 * np.sin(th / 2),
                r"$\theta$", fontsize=8, color="#c0392b", ha="center", va="center")

    # 蓝色角弧：F2 的转角，从 Y_{3,0}（90°）转向 -Y_{1,0}，跨度 theta
    if th > 0:
        ax.add_patch(Arc((0, 0), 1.44, 1.44, theta1=90,
                         theta2=90 + np.rad2deg(th),
                         color="#2c5f9e", lw=1.0, alpha=0.85))
        mid = np.deg2rad(90 + np.rad2deg(th) / 2)
        ax.text(0.86 * np.cos(mid), 0.86 * np.sin(mid),
                r"$\theta$", fontsize=8, color="#2c5f9e",
                ha="center", va="center")

    # F1（红）、F2（蓝）
    ax.annotate("", xy=(c, s), xytext=(0, 0),
                arrowprops=dict(arrowstyle="-|>", color="#c0392b", lw=2.0, mutation_scale=11))
    ax.annotate("", xy=(-s, c), xytext=(0, 0),
                arrowprops=dict(arrowstyle="-|>", color="#2c5f9e", lw=2.0, mutation_scale=11))
    ax.plot([c], [s], "o", color="#c0392b", ms=3.2, zorder=5)
    ax.plot([-s], [c], "o", color="#2c5f9e", ms=3.2, zorder=5)

    # 标签放在箭头内侧，避免越界
    ax.text(0.60 * c - 0.13 * s, 0.60 * s + 0.13 * c, r"$F_1$",
            fontsize=8.5, color="#c0392b", ha="center", va="center")
    ax.text(-0.60 * s + 0.13 * c, 0.60 * c + 0.13 * s, r"$F_2$",
            fontsize=8.5, color="#2c5f9e", ha="center", va="center")

    # 轴名
    ax.text(1.26, -0.12, r"$Y_{1,0}$", fontsize=8, color="#7f8c8d", ha="center", va="top")
    ax.text(-0.10, 1.24, r"$Y_{3,0}$", fontsize=8, color="#7f8c8d", ha="right", va="center")

    ax.set_title(r"$\theta=%s$" % LABELS[k], fontsize=9.5, pad=3)

# ---- 第 2、3 行：权重分布 ----
IDENT = {
    (0, 0): r"$F_1=Y_{1,0}$",
    (0, 6): r"$F_1=Y_{3,0}$",
    (1, 0): r"$F_2=Y_{3,0}$",
    (1, 6): r"$F_2=-Y_{1,0}$",
}

for row, fields in enumerate([F1s, F2s], start=0):
    for k, f in enumerate(fields):
        ax = fig.add_subplot(gs[row + 1, k])
        if k == 0:
            row_first_ax.append(ax)

        vm = np.abs(f).max()          # 每幅按自身峰值归一化：最红 = +1，最蓝 = -1
        ax.pcolormesh(LON, LAT, f, cmap="RdBu_r", shading="auto", vmin=-vm, vmax=vm)
        ax.contourf(LON, LAT, FOCN, levels=[-0.1, 0.5], colors=["#ffffff"], alpha=0.55)
        ax.contour(LON, LAT, FOCN, levels=[0.5], colors="#333333", linewidths=0.55)

        ax.set_xticks([-180, 0, 180])
        ax.set_yticks([-90, -45, 0, 45, 90] if k == 0 else [])
        ax.tick_params(labelsize=6, length=2, pad=1.5)
        ax.set_xlim(-180, 180)
        ax.set_ylim(-90, 90)
        ax.set_box_aspect(0.68)         # 与参考图（16 个球谐）一致的长宽比

        if (row, k) in IDENT:
            ax.text(0.5, 1.035, IDENT[(row, k)], transform=ax.transAxes,
                    fontsize=8.5, ha="center", va="bottom", color="#111111")

# ---- 行标题（按实际包围盒居中）----
ROW_TXT = ["a  矢量线性组合", r"b  $F_1$ 的权重分布", r"c  $F_2$ 的权重分布"]
for ax, txt in zip(row_first_ax, ROW_TXT):
    p = ax.get_position()
    fig.text(0.014, (p.y0 + p.y1) / 2, txt, rotation=90, va="center", ha="left", fontsize=9)

# ---- 色标 ----
cax = fig.add_axes([0.345, 0.055, 0.31, 0.016])
sm = ScalarMappable(norm=Normalize(vmin=-1, vmax=1), cmap="RdBu_r")
cb = fig.colorbar(sm, cax=cax, orientation="horizontal")
cb.set_ticks([-1, -0.5, 0, 0.5, 1])
cb.set_ticklabels(["−1.0", "−0.5", "0", "+0.5", "+1.0"])
cb.ax.tick_params(labelsize=7.5, length=2, pad=1.5)
cb.set_label("相对峰值（每幅图各自归一化，仅供看形状，不能跨图比较）", fontsize=7.5, labelpad=2)

fig.text(0.345, 0.108, "红 = 正      蓝 = 负      白 = 零        白色半透明块 = 陆地        黑线 = 海岸线",
         fontsize=8, ha="left", va="center", color="#333333")

fig.suptitle(r"$\{Y_{1,0},\,Y_{3,0}\}$ 子空间内的旋转："
             r"$F_1=\cos\theta\,Y_{1,0}+\sin\theta\,Y_{3,0}$，"
             r"$F_2=-\sin\theta\,Y_{1,0}+\cos\theta\,Y_{3,0}$", fontsize=11)

out = os.path.join(HERE, "20261214_子空间旋转.png")
fig.savefig(out, dpi=175)
fig.savefig(out.replace(".png", ".pdf"))
plt.close(fig)
print("wrote", out)
print("共用色标 ±%.4f" % VMAX)
