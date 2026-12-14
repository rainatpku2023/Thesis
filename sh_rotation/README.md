# 球谐子空间的旋转基：由 $\{Y_{1,0},\ Y_{3,0}\}$ 构造新的正交归一基族

对应学位论文 §3.4「实球谐函数展开的应用前景讨论」。

实球谐函数两两正交，因此可以在**任意一个子空间内部**做正交旋转，构造出新的正交归一基，
而且**整个本征函数集合仍然完备**。本目录用 $\{Y_{1,0},Y_{3,0}\}$（$m=0$）这一个最简单的
二维子空间把这件事讲清楚，并给出一个连续可调的形态族。

---

## 一、定义

实球谐（$m=0$）为

$$Y_{l,0}(\varphi,\lambda)=N_{l,0}P_l(\sin\varphi),\qquad
N_{l,0}=\sqrt{\frac{2l+1}{4\pi}}$$

其中 $\varphi$ 为纬度（赤道 0，北正），$P_l$ 为 Legendre 多项式，$P_l^m$ 含 Condon–Shortley 相位。

在子空间内旋转角 $\theta$：

$$\boxed{
\begin{aligned}
F_1(\varphi,\lambda,\theta)&=\ \ \cos\theta\,Y_{1,0}+\sin\theta\,Y_{3,0}\\
F_2(\varphi,\lambda,\theta)&=-\sin\theta\,Y_{1,0}+\cos\theta\,Y_{3,0}
\end{aligned}}$$

写成矩阵形式即为一个正交矩阵作用在 $(Y_{1,0},Y_{3,0})^{\mathsf T}$ 上。

---

## 二、新基仍然正交归一

$$\int F_1^2\,d\Omega=\cos^2\theta+\sin^2\theta=1,\qquad
\int F_2^2\,d\Omega=\sin^2\theta+\cos^2\theta=1$$

$$\int F_1F_2\,d\Omega=-\sin\theta\cos\theta+\sin\theta\cos\theta=0$$

即

$$\int F_iF_j\,d\Omega=\delta_{ij}$$

并且 $F_1,F_2$ 与任何未参与组合的 $Y_{lm}$（$m\neq0$、$l\neq1,3$）仍然正交，
所以**替换之后整体仍然正交归一完备**。

由 Parseval，成分占比为

$$p_{l=1}=\cos^2\theta,\qquad p_{l=3}=\sin^2\theta$$

| $\theta$ | $0$ | $\pi/12$ | $\pi/6$ | $\pi/4$ | $\pi/3$ | $5\pi/12$ | $\pi/2$ |
|---|---|---|---|---|---|---|---|
| $p_{l=1}$ | 1.000 | 0.933 | 0.750 | 0.500 | 0.250 | 0.067 | 0.000 |
| $p_{l=3}$ | 0.000 | 0.067 | 0.250 | 0.500 | 0.750 | 0.933 | 1.000 |

---

## 三、两个端点

$$\theta=0:\quad (F_1,F_2)=(Y_{1,0},\ Y_{3,0})$$

$$\theta=\tfrac{\pi}{2}:\quad (F_1,F_2)=(Y_{3,0},\ -Y_{1,0})$$

**注意 $\theta=\pi/2$ 时 $F_2$ 带负号**，这是正交变换保持归一化的必然结果。

---

## 四、形态随 $\theta$ 的演变

$F_1$ 的零点（除赤道）满足

$$\sin^2\varphi_\ast=\frac{3}{5}-\frac{2}{5\kappa}\cot\theta,\qquad \kappa=\sqrt{7/3}\approx1.528$$

| $\theta$ | 30° | 45° | 60° | 90° |
|---|---|---|---|---|
| $\varphi_\ast$ | 22.5° | 35.6° | 42.1° | 50.8° |

$\theta$ 越大，反号节点越向极地移动：中纬负值区扩大、极区正瓣收缩但相对权重增大。
以中纬 30° 与极区 90° 为例，

$$F_1(90°)=0.489\cos\theta+0.746\sin\theta,\qquad
F_1(30°)=0.244\cos\theta-0.327\sin\theta$$

由此得

| 现象 | 条件 |
|---|---|
| 中纬 30° 转为负值 | $\theta>36.8°$ |
| 极区取极大（$F_1=0.892$）| $\theta=56.8°$ |

**这就是"对南北极高纬地区权重不断增大的一组函数"的定量依据。**

---

## 五、图

![子空间旋转](20261214_子空间旋转.png)

三行七列，列为 $\theta=0,\pi/12,\pi/6,\pi/4,\pi/3,5\pi/12,\pi/2$。

| 行 | 内容 |
|---|---|
| **a** | 矢量线性组合示意：横轴 $Y_{1,0}$、纵轴 $Y_{3,0}$，四个箭头等长（单位长），端点落在同一条单位圆弧上；红弧为 $F_1$ 由 $Y_{1,0}$ 转 $\theta$，蓝弧为 $F_2$ 由 $Y_{3,0}$ 转 $\theta$ |
| **b** | $F_1$ 的权重分布 |
| **c** | $F_2$ 的权重分布 |

**绘制约定**：

| 元素 | 说明 |
|---|---|
| 色标 | `RdBu_r`，**每幅按自身峰值归一化**：最红 $=+1$，最蓝 $=-1$，仅供看形态 |
| 白色半透明块 | 陆地（模式自身 $f_{\text{ocn}}$）|
| 黑色细线 | 海岸线（$f_{\text{ocn}}=0.5$ 等值线）|

---

## 六、文件清单

| 文件 | 说明 |
|---|---|
| `说明_子空间旋转.md` | 完整推导（Markdown 源，含全部公式）|
| `说明_子空间旋转_网页版.html` | 报告网页版，MathJax 渲染（**需联网**）|
| `20261214_子空间旋转.ipynb` | notebook，含数值验证与出图，可直接重跑 |
| `20261214_子空间旋转.html` | notebook 导出（含图与全部输出）|
| `20261214_子空间旋转.png` / `.pdf` | 图件，PDF 为矢量 |
| `make_fig.py` | 出图脚本 |
| `make_nb.py` | 生成 notebook |
| `md2html.py` | Markdown → HTML |
| `extract_mask.py` | 从模式 restart 提取陆海掩膜 |
| `focn_5deg.npy` | 陆海掩膜（$f_{\text{ocn}}$，36×72，5°）|
| `lat5.npy` / `lon5.npy` | 对应经纬度 |

---

## 七、复现

```bash
python make_fig.py        # 出图（PNG + PDF）
python make_nb.py         # 生成 notebook
jupyter nbconvert --to notebook --execute --inplace 20261214_子空间旋转.ipynb
jupyter nbconvert --to html 20261214_子空间旋转.ipynb
python md2html.py         # 报告网页版
```

依赖：`numpy`、`matplotlib`、`netCDF4`、`nbformat`、`mistune`。
notebook 需**在本目录下启动**（用 `os.getcwd()` 定位 `focn_5deg.npy`）。

---

## 八、两个必须注意的坑

### 1. restart 文件的纬度方向是反的

`atm_restart.nc` 里 `frlnd` 的数据是**按北→南存储**的，而 `lat` 坐标变量却是升序。
直接读会把南北倒过来。用与真实陆地的相关可以验证：

| 读法 | 相关系数 |
|---|---:|
| 原样读取 | $-0.19$（南北颠倒）|
| 上下翻转 | $+0.94$ ✅ |

`extract_mask.py` 里已做 `frlnd[::-1, :]`。

### 2. $\max|F|$ 随 $\theta$ 变化约 1.8 倍

$$\max|F_1|:\ 0.489\ (\theta=0)\ \to\ 0.892\ (\theta\approx56.8°)\ \to\ 0.746\ (\theta=\pi/2)$$

逐幅归一化后**颜色不反映振幅**，跨列不可比较深浅。若需要比较振幅，应改用统一色标。

---

## 九、数据来源

| 项 | 说明 |
|---|---|
| 陆海掩膜 | CLIMBER-X `restart/pi/atm_restart.nc` 的 `frlnd`，$f_{\text{ocn}}=1-\text{frlnd}$ |
| 网格 | 36 × 72，纬 $-87.5°\ldots87.5°$，经 $-177.5°\ldots177.5°$，步长 5° |
| 其余 | **纯解析构造，不依赖任何模拟输出** |

---

## 引用

若使用本目录的图或代码，请注明：

> 基于 CLIMBER-X 规定冰盖瞬变试验的球谐子空间旋转基构造，2026-12-14。

作者：邓白宇（北京大学城市与环境学院）
