# CLIMBER-X 122 ka BP — 0 BP 规定冰盖瞬态模拟

CLIMBER-X 地球系统模式的一个规定冰盖瞬态试验：以 Tarasov GLAC-1D 重建冰盖作为边界条件，
从 122 ka BP 积分到 0 BP，共 122,000 个模式年。

本仓库收录该实验的**控制文件**与**分析交付物**，供审阅与复现。

---

## 目录

| 目录 | 内容 |
|---|---|
| [controls/spinup_122kaBP_5000yr/](controls/spinup_122kaBP_5000yr/) | 气候预热：122 ka 固定边界，5,000 年 |
| [controls/transient_122kaBP_to_0BP/](controls/transient_122kaBP_to_0BP/) | 正式模拟：122 ka → 0 BP，13 段链式续跑 |
| [recon_comparison/](recon_comparison/) | 全球平均温度 vs 三条重建（Snyder 2016、Clark 2024、Osman 2021） |
| [lgm_sst_comparison/](lgm_sst_comparison/) | LGM 海表温度空间型 vs MARGO (2009) |
| [hemisphere_comparison/](hemisphere_comparison/) | 南北半球温度 vs Osman (2021)，含不确定度 |
| [energy_budget/](energy_budget/) | 海洋能量通量散度与 AMOC 的回归分析 |
| [sh_rotation/](sh_rotation/) | 球谐子空间旋转：由 $\{Y_{1,0},Y_{3,0}\}$ 构造新的正交归一基族 |
| [sh_decomposition/](sh_decomposition/) | 球谐分解与 AMOC：图 3.1—3.7（基函数、系数相关、逐点回归 $k$/$r$/$p$、滞后相关）|

每个目录各有一份 README，说明数据来源、方法与复现步骤；分析类目录里同时提供
**可执行 notebook（.ipynb）**、**HTML 导出**、**Markdown 报告**与**原始数据**。

---

## 一句话概括设定

**冰盖、温室气体、轨道、海平面全部由外部数据规定**；模式只预报大气、海洋、海冰、陆面（含植被）和沙尘。

因此模型输出的气温、降水、海冰、环流是**可检验的响应量**；冰厚和温室气体是**输入量**，
不能用来说明模型"再现"了这些历史。

---

## 分析交付物说明

分析目录里的三类文件是同一套内容的三种形态：

| 形态 | 用途 |
|---|---|
| `.md` | 结论与公式，便于复制进论文 |
| `.ipynb` | 已执行，含代码、LaTeX 公式与图，可一键复跑 |
| `.html` | 自包含（图内嵌），浏览器直接打开，无需环境 |

所有数据处理步骤都用 LaTeX 公式写明（变量选取、掩膜、时间/空间平均、异常定义、
格点匹配、统计量、校正），公式与代码一一对应。

> `lgm_sst_comparison` 与 `recon_comparison` 的 HTML 用 MathJax CDN 渲染公式，
> **离线打开会看到 LaTeX 源码**；离线阅读请用 `.ipynb` 或 `.md`。

---

## 说明

控制文件与全部 `*_par.nml` 在各 `controls/` 子目录；二进制 `climber.x` 的 SHA256 与
各段 namelist 哈希见各目录下的 `actual_controls.sha256`。

模式输出场（`atm.nc` 等，单个 90—460 MB）未上传；分析目录内的 `.nc` 只是为复现分析
而抽取的小体积 restart（每个 2.9 MB）。

作者：邓白宇（北京大学城市与环境学院）
