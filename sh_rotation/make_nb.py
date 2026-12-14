# -*- coding: utf-8 -*-
"""生成「子空间旋转」的 Jupyter Notebook。"""

import os

import nbformat as nbf
from nbformat.v4 import new_code_cell, new_markdown_cell

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "20261214_子空间旋转.ipynb")

nb = nbf.v4.new_notebook()
cells = []

cells.append(new_markdown_cell(r"""# 子空间旋转：由 $\{Y_{1,0},\,Y_{3,0}\}$ 构造新的正交归一基

本笔记说明：实球谐函数可以通过**线性组合**构造新的正交归一基，得到一个连续可调的形态族。

**约定**：$\varphi$ 为纬度（赤道 0，北正南负），$\lambda$ 为经度（本初子午线 0，东正西负），
$P_l^m$ 含 Condon–Shortley 相位 $(-1)^m$，$N_{lm}=\sqrt{\frac{2l+1}{4\pi}\frac{(l-|m|)!}{(l+|m|)!}}$。"""))

cells.append(new_markdown_cell(r"""## 1. 两个基函数

一阶、三阶 Legendre 多项式：

$$P_1(x)=x,\qquad P_3(x)=\frac{5x^{3}-3x}{2}$$

代入 $x=\sin\varphi$ 得实球谐：

$$Y_{1,0}(\varphi,\lambda)=\sqrt{\frac{3}{4\pi}}\,\sin\varphi,\qquad
Y_{3,0}(\varphi,\lambda)=\sqrt{\frac{7}{4\pi}}\cdot\frac{5\sin^{3}\varphi-3\sin\varphi}{2}$$

两者都与经度 $\lambda$ 无关（$m=0$），满足

$$\int Y_{1,0}^{2}\,d\Omega=\int Y_{3,0}^{2}\,d\Omega=1,\qquad
\int Y_{1,0}Y_{3,0}\,d\Omega=0$$"""))

cells.append(new_code_cell(r"""import numpy as np
import matplotlib
import matplotlib.pyplot as plt
from math import sqrt, pi, factorial

plt.rcParams.update({
    "font.sans-serif": ["Microsoft YaHei", "DejaVu Sans"],
    "axes.unicode_minus": False,
    "font.size": 9,
})

# ---- 网格 ----
lat = np.arange(-87.5, 88, 5.0)
lon = np.arange(-177.5, 178, 5.0)
LON, LAT = np.meshgrid(lon, lat)
mu = np.sin(np.deg2rad(LAT))          # sin(phi)
wlat = np.cos(np.deg2rad(LAT))        # 面积元 cos(phi)


def norm(l, m):
    return sqrt((2 * l + 1) / (4 * pi) * factorial(l - m) / factorial(l + m))


P1 = mu
P3 = (5 * mu ** 3 - 3 * mu) / 2

Y10 = norm(1, 0) * P1 * np.ones_like(LON)
Y30 = norm(3, 0) * P3 * np.ones_like(LON)

print("N_10 = %.6f   N_30 = %.6f" % (norm(1, 0), norm(3, 0)))
print("Y_10 峰值 %.4f   Y_30 峰值 %.4f" % (np.abs(Y10).max(), np.abs(Y30).max()))


def inner(a, b):
    # 球面积分近似： sum(a*b*cos(phi)) / sum(cos(phi)) * 4*pi
    return (a * b * wlat).sum() / wlat.sum() * 4 * pi


print()
print("正交归一性数值验证：")
print("  ∫Y10² dΩ = %.6f" % inner(Y10, Y10))
print("  ∫Y30² dΩ = %.6f" % inner(Y30, Y30))
print("  ∫Y10·Y30 dΩ = %.2e" % inner(Y10, Y30))"""))

cells.append(new_markdown_cell(r"""## 2. 子空间内的旋转

定义旋转角 $\theta$（**不是极角**），构造

$$\boxed{
F_1(\varphi,\lambda,\theta)=\cos\theta\,Y_{1,0}+\sin\theta\,Y_{3,0},\qquad
F_2(\varphi,\lambda,\theta)=-\sin\theta\,Y_{1,0}+\cos\theta\,Y_{3,0}}$$

即

$$\begin{pmatrix}F_1\\ F_2\end{pmatrix}=
\begin{pmatrix}\cos\theta & \sin\theta\\ -\sin\theta & \cos\theta\end{pmatrix}
\begin{pmatrix}Y_{1,0}\\ Y_{3,0}\end{pmatrix}$$

**正交归一性**：由于 $\mathbf{R}(\theta)$ 是正交矩阵，

$$\int F_1^{2}\,d\Omega=\cos^{2}\theta+\sin^{2}\theta=1,\quad
\int F_2^{2}\,d\Omega=\sin^{2}\theta+\cos^{2}\theta=1,\quad
\int F_1F_2\,d\Omega=-\sin\theta\cos\theta+\sin\theta\cos\theta=0$$

即 $\int F_iF_j\,d\Omega=\delta_{ij}$。并且 $F_1,F_2$ 与任何未参与组合的 $Y_{lm}$ 仍然正交，
**整个本征函数集合依然正交归一完备**。

**成分比例**（Parseval）：$l=1$ 占 $\cos^2\theta$，$l=3$ 占 $\sin^2\theta$。"""))

cells.append(new_code_cell(r"""THETAS = [0, pi/12, pi/6, pi/4, pi/3, 5*pi/12, pi/2]
LABELS = ["0", r"\pi/12", r"\pi/6", r"\pi/4", r"\pi/3", r"5\pi/12", r"\pi/2"]

F1s = [np.cos(t) * Y10 + np.sin(t) * Y30 for t in THETAS]
F2s = [-np.sin(t) * Y10 + np.cos(t) * Y30 for t in THETAS]

print("==== 数值验证：∫F_i F_j dΩ 应为 δ_ij ====")
print("%-10s %12s %12s %12s" % ("theta", "∫F1²", "∫F1·F2", "∫F2²"))
for t, f1, f2 in zip(THETAS, F1s, F2s):
    print("%-10.4f %12.6f %12.2e %12.6f"
          % (t, inner(f1, f1), inner(f1, f2), inner(f2, f2)))

print()
print("==== 成分比例 ====")
print("%-10s %10s %10s" % ("theta", "cos²θ (l=1)", "sin²θ (l=3)"))
for t in THETAS:
    print("%-10.4f %10.4f %10.4f" % (t, np.cos(t) ** 2, np.sin(t) ** 2))"""))

cells.append(new_markdown_cell(r"""## 3. 形态随 $\theta$ 的演变

$F_1$ 的零点（除赤道外）满足

$$\cos\theta+\sin\theta\,\kappa\,\frac{5\sin^{2}\varphi-3}{2}=0,
\qquad \kappa=\sqrt{\frac{7}{3}}\approx1.528$$

解得

$$\sin^{2}\varphi_{\ast}=\frac{3}{5}-\frac{2}{5\kappa}\cot\theta$$

$\theta$ 越大，反号节点越向极地移动。"""))

cells.append(new_code_cell(r"""kappa = sqrt(7 / 3)

print("==== F1 的零点纬度 ====")
print("%-10s %12s" % ("theta", "phi*(度)"))
for t in THETAS:
    if t == 0:
        continue
    s2 = 0.6 - 2.0 / (5 * kappa) / np.tan(t)
    if s2 > 1:
        print("%-10.4f %12s" % (t, "无极地零点"))
    elif s2 <= 0:
        print("%-10.4f %12s" % (t, "仅赤道"))
    else:
        print("%-10.4f %12.2f" % (t, np.rad2deg(np.arcsin(np.sqrt(s2)))))

print()
print("==== 中纬 30° 转为负值的临界角 ====")
print("  tan(theta) = N10*P1(0.5) / (N30*|P3(0.5)|) = %.4f"
      % (norm(1, 0) * 0.5 / abs(norm(3, 0) * (5 * 0.5 ** 3 - 3 * 0.5) / 2)))
print("  theta = %.1f°" % np.rad2deg(np.arctan(
    norm(1, 0) * 0.5 / abs(norm(3, 0) * (5 * 0.5 ** 3 - 3 * 0.5) / 2))))
print()
print("==== 极区取极大的角度 ====")
print("  theta = %.1f°，F1(90°) = %.4f"
      % (np.rad2deg(np.arctan(norm(3, 0) / norm(1, 0))),
         sqrt(norm(1, 0) ** 2 + norm(3, 0) ** 2)))"""))

cells.append(new_markdown_cell(r"""## 4. 出图

三行七列：

- **a**：矢量线性组合示意（横轴 $Y_{1,0}$，纵轴 $Y_{3,0}$，红箭 $F_1$，蓝箭 $F_2$，弧线标 $\theta$）
- **b**：$F_1$ 的权重分布
- **c**：$F_2$ 的权重分布

14 幅图共用色标（$Y_{1,0}$、$Y_{3,0}$ 均为单位归一，可直接比较振幅），白 = 0。"""))

cells.append(new_code_cell(r"""# 大陆掩膜（global_land_mask 自带 0.1° 数据，可离线使用）
import global_land_mask as glm
LAND = glm.globe.is_land(LAT, LON).astype(float)

fig = plt.figure(figsize=(19.5, 8.8))
gs = fig.add_gridspec(3, 7, height_ratios=[1.35, 1.0, 1.0],
                      wspace=0.16, hspace=0.46,
                      left=0.055, right=0.915, top=0.90, bottom=0.06)

row_first_ax = []

# ---- 第 1 行：矢量示意 ----
for k, th in enumerate(THETAS):
    ax = fig.add_subplot(gs[0, k])
    if k == 0:
        row_first_ax.append(ax)
    ax.set_xlim(-1.02, 1.42)
    ax.set_ylim(-0.52, 1.42)
    ax.set_aspect("equal")
    ax.axis("off")

    # 单位圆弧：所有端点都落在这条弧上
    ax.add_patch(Arc((0, 0), 2, 2, theta1=0, theta2=90,
                     color="#999999", lw=1.0, ls="--"))

    # 坐标轴
    ax.annotate("", xy=(1.28, 0), xytext=(0, 0),
                arrowprops=dict(arrowstyle="->", color="#555555", lw=1.1))
    ax.annotate("", xy=(0, 1.28), xytext=(0, 0),
                arrowprops=dict(arrowstyle="->", color="#555555", lw=1.1))
    ax.text(1.30, -0.12, r"$Y_{1,0}$", fontsize=8.5, color="#555555", ha="left")
    ax.text(-0.10, 1.31, r"$Y_{3,0}$", fontsize=8.5, color="#555555", va="bottom", ha="center")

    c, s = np.cos(th), np.sin(th)

    # theta 角弧（小半径）
    if 0 < th < pi / 2:
        ax.add_patch(Arc((0, 0), 0.55, 0.55, theta1=0, theta2=np.rad2deg(th),
                         color="#c0392b", lw=1.2))
        ax.text(0.36 * np.cos(th / 2), 0.36 * np.sin(th / 2),
                r"$\theta$", fontsize=8.5, color="#c0392b", ha="center", va="center")

    # F1（红）、F2（蓝）
    ax.annotate("", xy=(c, s), xytext=(0, 0),
                arrowprops=dict(arrowstyle="-|>", color="#c0392b", lw=2.0, mutation_scale=12))
    ax.annotate("", xy=(-s, c), xytext=(0, 0),
                arrowprops=dict(arrowstyle="-|>", color="#2c5f9e", lw=2.0, mutation_scale=12))
    ax.plot([c], [s], "o", color="#c0392b", ms=3.5)
    ax.plot([-s], [c], "o", color="#2c5f9e", ms=3.5)

    d1 = np.deg2rad(np.rad2deg(th) - 27)
    d2 = np.deg2rad(np.rad2deg(th) + 63)
    ax.text(0.88 * np.cos(d1), 0.88 * np.sin(d1), r"$F_1$", fontsize=8.5,
            color="#c0392b", ha="center", va="center")
    ax.text(0.88 * np.cos(d2), 0.88 * np.sin(d2), r"$F_2$", fontsize=8.5,
            color="#2c5f9e", ha="center", va="center")

    ttl = r"$\theta=%s$" % LABELS[k]
    if k == 0:
        ttl += "\n" + r"$F_1=Y_{1,0},\ F_2=Y_{3,0}$"
    elif k == 6:
        ttl += "\n" + r"$F_1=Y_{3,0},\ F_2=-Y_{1,0}$"
    ax.set_title(ttl, fontsize=10, pad=5)
    if k == 0:
        ax.text(0.5, -0.16, r"虚线圆弧 $|F_1|=|F_2|=1$", transform=ax.transAxes,
                fontsize=7.5, ha="center", va="top", color="#777777")

# ---- 第 2、3 行：权重分布（风格与前图一致）----
for row, (fields, tag) in enumerate([(F1s, r"$F_1$"), (F2s, r"$F_2$")], start=1):
    for k, f in enumerate(fields):
        ax = fig.add_subplot(gs[row, k])
        if k == 0:
            row_first_ax.append(ax)

        vm = np.abs(f).max()                      # 每幅按自身峰值归一化
        ax.pcolormesh(LON, LAT, f, cmap="RdBu_r", shading="auto", vmin=-vm, vmax=vm)
        # 大陆：白色半透明块 + 黑色海岸线
        ax.contourf(LON, LAT, LAND, levels=[0.5, 1.5], colors=["#ffffff"], alpha=0.55)
        ax.contour(LON, LAT, LAND, levels=[0.5], colors="#333333", linewidths=0.45)

        ax.set_xticks([-180, 0, 180])
        ax.set_yticks([-90, -45, 0, 45, 90] if k == 0 else [])
        ax.tick_params(labelsize=6.5)
        ax.set_xlim(-180, 180)
        ax.set_ylim(-90, 90)

        if k == 0:
            ax.set_ylabel(tag + "  纬度", fontsize=8)
        ax.set_title(r"%s($\theta=%s$)  峰值 ±%.2f" % (tag, LABELS[k], vm), fontsize=7.8)

# ---- 行标题（按实际包围盒对齐）----
ROW_TXT = ["a  矢量线性组合",
           r"b  $F_1$ 的权重分布",
           r"c  $F_2$ 的权重分布"]
for ax, txt in zip(row_first_ax, ROW_TXT):
    p = ax.get_position()
    fig.text(0.012, (p.y0 + p.y1) / 2, txt, rotation=90, va="center", ha="left", fontsize=9.5)

# ---- 共用色标（相对峰值）----
cax = fig.add_axes([0.930, 0.10, 0.013, 0.60])
sm = ScalarMappable(norm=Normalize(vmin=-1, vmax=1), cmap="RdBu_r")
cb = fig.colorbar(sm, cax=cax)
cb.set_ticks([-1, -0.5, 0, 0.5, 1])
cb.set_ticklabels(["−1.0", "−0.5", "0", "+0.5", "+1.0"])
cb.set_label("相对峰值（每幅各自归一化）", fontsize=8)

fig.suptitle(r"$\{Y_{1,0},\,Y_{3,0}\}$ 子空间内的旋转："
             r"$F_1=\cos\theta\,Y_{1,0}+\sin\theta\,Y_{3,0}$，"
             r"$F_2=-\sin\theta\,Y_{1,0}+\cos\theta\,Y_{3,0}$", fontsize=12)

out = os.path.join(HERE, "20261214_子空间旋转.png")
fig.savefig(out, dpi=165)

plt.show()"""))

cells.append(new_markdown_cell(r"""## 5. 结论

1. **$F_1,F_2$ 构成新的正交归一基**：$\int F_iF_j\,d\Omega=\delta_{ij}$，且与其余 $Y_{lm}$ 正交，整体仍完备；
2. **$l=3$ 成分随 $\theta$ 单调增大**（$\sin^2\theta$），$l=1$ 成分单调减小（$\cos^2\theta$）；
3. **两个端点**：$\theta=0$ 时 $(F_1,F_2)=(Y_{1,0},Y_{3,0})$；$\theta=\pi/2$ 时 $(F_1,F_2)=(Y_{3,0},-Y_{1,0})$；
4. **形态演变**：$\theta$ 增大使反号节点从赤道附近移向极地（22.5°→50.8°），中纬在 $\theta>40°$ 后转负，
   极区权重相对增强——因而这组函数可以用来构造"高纬权重更大"的权重模板。

**局限**：$Y_{1,0}$ 与 $Y_{3,0}$ 都是纬向对称（$m=0$），所以 $F_1,F_2$ 也**只能描述纬向平均结构**，
无法刻画区域（如北大西洋）的东西向差异。"""))

nb["cells"] = cells
nbf.write(nb, OUT)
print("wrote", OUT, "共", len(cells), "个单元")
