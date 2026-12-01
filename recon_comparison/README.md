# 交付说明

本文件夹包含「主序列温度与三条重建的对比分析」的全部材料，可独立复现。

## 文件

| 文件 | 内容 |
|---|---|
| `报告_主序列与重建对比.md` | 分析报告：对齐方式、指标、结论、参考文献 |
| `主序列与重建对比.ipynb` | 可执行 notebook（已执行，含全部输出与图） |
| `主序列与重建对比.html` | notebook 的 HTML 导出，浏览器直接打开 |
| `主序列与重建对比.png` | 对比图，170 dpi |
| `data/` | 原始数据（见下） |

## 对齐方式（方案 A）

三条重建统一对齐到 **1.0 ka**：锚点取 Osman 在 1.0 ka 的绝对温度 **13.506 °C**，Snyder 与 Clark 的异常值平移至该点；模型保持绝对温度不平移。

> 不用 `0—1 ka 均值` 的原因：Snyder 与 Clark 的 1 kyr 分辨率使该窗口内只有一个点，均值退化为单点，且旧代码把两者分别锚在 1.0 ka 与 0 ka。

## data/ 内容

| 文件 | 来源 | 说明 |
|---|---|---|
| `model_annual_timeseries.csv` | CLIMBER-X 原任务链 | 逐年，122,000 行；`tg_orig` 为全球平均温度 |
| `snyder2016_gmst.json` | Snyder (2016) | 分位数表，A 列=时间(kyr BP)，E 列=中位数 |
| `clark2024_gmst.csv` | Clark et al. (2024) | 异常值 + 68% 区间，1 kyr 分辨率 |
| `osman2021_gmst.csv` | Osman et al. (2021) | **绝对温度** + 95% 区间，0.2 kyr 分辨率 |

## 运行

`ash
jupyter notebook 主序列与重建对比.ipynb
`
或直接看 `主序列与重建对比.html`，无需环境。

## 参考文献

- Snyder, C. W. (2016). *Nature*, 538(7624), 226–228. doi:10.1038/nature19798
- Clark, P. U. et al. (2024). *Science*, 383(6685), 884–890. doi:10.1126/science.adi1908
- Osman, M. B. et al. (2021). *Nature*, 599(7884), 239–244. doi:10.1038/s41586-021-03984-4
