# 交付说明

LGM 海表温度型对比：CLIMBER-X（19—23 ka 平均）vs MARGO 2009。

## 文件

| 文件 | 内容 |
|---|---|
| `报告_LGM海表温度对比.md` | 分析报告（含公式与 AMOC 分解） |
| `LGM海表温度对比.ipynb` | 可执行 notebook（已执行，27 个单元） |
| `LGM海表温度对比.html` | HTML 导出，浏览器直接打开 |
| `图1_绝对值与偏差校正.png` | 四个口径的散点 |
| `图2_空间型.png` | 三面板地图，**含海岸线**，c 面板红蓝独立色标 |
| `图3_偏差分解.png` | **2×2**：现代偏差 / LGM 偏差 / 异常之差 / **AMOC 时间序列** |
| `图4_区域对比.png` | 六海域柱状 + 经向梯度 |
| `data/` | 模式 10 个 restart + MARGO 表格 + AMOC 序列 + 海岸线 |

## 排版要点

- **图 2、图 3 都叠加了 Natural Earth 110m 海岸线**，方便对照海陆位置。
- **图 2c 与图 3a/b/c 用红蓝（`RdBu`）**，且 **c 面板单独色标**（按数据 98 百分位取 ±8 °C），
  不与 a/b 共用 —— 差值的量级远小于异常场，共用会把结构压平。
- **图 3 为 2×2**，第四格是 `amoc26N` 的 122 ka 曲线，标出 **19—23 ka** 与 **0—1 ka** 两个窗口。

## 数据

| 文件 | 来源 | 说明 |
|---|---|---|
| `ocn_lgm_-23000.nc` … `ocn_lgm_-19000.nc` | CLIMBER-X | 19—23 ka 的 9 个海洋 restart（每 500 年），各 2.9 MB |
| `ocn_0ka.nc` | CLIMBER-X | 0 ka 现代态 |
| `margo_s9_global.txt` | PANGAEA 10.1594/PANGAEA.733406 | MARGO 全球 5°×5° 格点，307 个有效格点 |
| `ngs-table-s1.txt` | NOAA / PANGAEA | MARGO 表 S1，六个海域的区域平均 |
| `amoc26N.csv` | CLIMBER-X | `age_ka, amoc26N`，逐年（122,000 行） |
| `ne_110m_coastline.geojson` | Natural Earth（公有领域） | 110m 海岸线，134 段 |
| `readme-margo2009.txt` | NOAA | MARGO 数据说明 |

## 口径

- **时间**：模式取 19—23 ka 的 9 帧平均，与 MARGO 的 LGM 定义（23—19 ka）一致
- **季节**：两边都用年均
- **异常**：LGM − modern（负值 = LGM 更冷）

## 关键结论（详见报告）

$$\Delta T_{\mathrm{mod}} - \Delta T_{\mathrm{MARGO}} = b_{\mathrm{LGM}} - b_{0}$$

北大西洋：$(-5.41) - (-2.92) = -2.49$。

**模式 0 ka 的 AMOC 已崩溃（0.9 Sv），现代北大西洋偏冷 2.9 °C，恰好抵消了一半的 LGM 偏冷。**
所以 AMOC 不对称不是差异的来源，而是**掩盖**了差异。

## 运行

```bash
jupyter notebook LGM海表温度对比.ipynb
```

或直接看 `LGM海表温度对比.html`。

> 注意：netCDF4 打不开含非 ASCII 字符的路径。notebook 开头会自动检测并把 `.nc`
> 复制到临时目录；所以**放在中文路径下也能跑**。
>
> **离线提示**：HTML 里的公式由 MathJax CDN 渲染，离线打开会看到 LaTeX 源码。

## 参考文献

- MARGO Project Members (2009). *Nature Geoscience*, 2(2), 127–132. doi:10.1038/ngeo411
- MARGO Project Members (2009). PANGAEA dataset. doi:10.1594/PANGAEA.733406
