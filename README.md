# CLIMBER-X 122 ka BP — 0 BP 规定冰盖瞬态模拟

北京大学本科毕业论文配套数据与复现材料。
作者：邓白宇（2300013281），城市与环境学院。

---

## 1 这个仓库是什么

CLIMBER-X 地球系统模式的一个**规定冰盖**瞬态试验：以 Tarasov 的 GLAC-1D 重建冰盖作为边界条件，
从 122 ka BP 积分到 0 BP，共 122,000 个模式年。

跑了两条并行的链：

| 链 | 目录 | 差异 |
|---|---|---|
| 原任务链 | `prescribed122k_20261029` | 原始安装版二进制 |
| u3d 补丁链 | `prescribed122k_u3dfix_ab_20261031` | 修复了海洋 u3d 边界处理的版本 |

**背景**：原任务链在 18.001 ka BP 因海洋 CFL 发散中止，此后两条链都在 18.5 ka 之后把海洋步长
从 1.0 天降到 0.2 天，重新跑完剩余部分。两条链最终都完整覆盖 122 ka → 0 BP。

---

## 2 目录结构

```
controls/
  spinup_5000yr/                   # 预热段：control.nml + 全部 12 个 *_par.nml
  transient/
    seg01_122000to112000BP/        # 瞬态各段：control.nml + actual_controls.sha256
    …                              # （seg11c 之后另有 control_key_settings.txt）
    seg10_32000to22000BP/
    seg11_22000to12000BP_aborted/  # 原链崩溃段，实际中止于 18.001 ka
    seg11c_17980to12000BP/         # 重启后 17.98 ka → 12 ka
    seg12_12000to2000BP/
    seg13_2000to0BP/
data/
  annual_timeseries.csv            # 逐年：温度、CO2、两链的 AMOC
  millennium_means.csv             # 千年均值（标签取窗口中心）
figures/
  01_both_chains_annual.png              # 两链逐年对比
  02_original_chain_full_with_YD.png     # 原链全程，标注新仙女木
  03_AMOC_both_chains.png                # 两链 AMOC 与 McManus (2004)
  04_climate_indicators.png              # 主要气候指标
  05_AMOC_collapse_diagnostics.png        # AMOC 崩溃前后的要素
  06_present_aligned_comparison.png       # 按现代对齐的对比
scripts/
  build_data.py                    # 从原始 _ts.nc 生成 data/ 下两个 CSV
```

---

## 3 实验设定（摘要）

### 3.1 参与预报的模块

```fortran
flag_atm  = T   # 大气
flag_ocn  = T   # 海洋三维环流
flag_sic  = T   # 海冰
flag_lnd  = T   # 陆面与植被
flag_dust = T   # 动态沙尘
```

### 3.2 由边界条件替代的模块

```fortran
flag_ice  = F   # 冰盖不预报 → 冰厚由 geo_ice_tarasov122k_lgc.nc 规定
flag_geo  = F   # 固体地球不预报 → 基岩由同一文件规定
flag_smb  = F   # 无冰盖表面质量平衡
flag_imo  = F   # 无冰架/底部融化
flag_bgc  = F   # 无海洋生物地球化学 → CO2 由外部序列规定
flag_lakes = F  # 无动态湖泊
flag_co2  = F   # 温室气体不预报 → 由冰芯序列规定
flag_ch4  = F
```

### 3.3 两阶段的差别

| | 预热（5,000 年） | 瞬态（122,000 年） |
|---|---|---|
| 轨道 | 固定（122 ka） | Laskar 时变 |
| 冰厚/基岩 | 固定切片 | 时间插值，每 10 年更新 |
| 海平面 | 固定 1.35 m | CLIMBER-2 序列 |
| CO2 / CH4 / N2O | 固定 277.68 ppm / 605.19 ppb / 262.87 ppb | 800 kyr 冰芯序列 |
| 初值 | 海洋 WOA13 + 冷启动 | 预热末态 |

完整的 345 行 `control.nml` 见 `controls/`。

---

## 4 数据说明

### `annual_timeseries.csv`

| 列 | 含义 | 单位 |
|---|---|---|
| `age_ka` | 年代（ka BP） | ka |
| `tg_orig` | 原任务链全球平均地表温度 | °C |
| `tnh_orig` | 北半球平均 | °C |
| `tsh_orig` | 南半球平均 | °C |
| `co2` | 规定 CO2 浓度 | ppm |
| `amoc26N_orig` | 原链 AMOC（26.5°N） | Sv |
| `tg_patch` | 补丁链全球平均温度 | °C |
| `amoc26N_patch` | 补丁链 AMOC | Sv |

- 逐年，122,000 行，来自模式的 `atm_ts.nc` / `ocn_ts.nc`，全精度（不是日志里 0.1 °C 量化的值）
- 两链的拼接顺序严格按各段实际覆盖年份，18.5 ka 之后不使用原链崩溃段的数据

### `millennium_means.csv`

千年均值，**标签取窗口中心**：`age_ka_center = 17.0` 表示 16.5—17.5 ka 的平均。

---

## 5 主要结果

1. **两条链在 122—24 ka 数值上等价**（均方差 0.01—0.18 °C），24—18 ka 分叉（最大 2.5 °C），15 ka 之后重新收敛；
2. **AMOC 在 122 ka 里有 51% 的时间低于 1 Sv**，末次冰消期的崩溃（17—19 ka）之后再未恢复，0 ka 只有约 1 Sv；
3. 模型 0 ka 为 15.7 °C，比重建（约 13.5 °C）高约 1.3 °C；按现代对齐后，全新世形状误差小于 0.4 °C，但**末次冰盛期偏冷 2 °C**；
4. 模型没有复现新仙女木的降温——因为 AMOC 在 17 ka 就已经关闭 4,000 年。

---

## 6 复现

控制文件为各段实际运行所用，`actual_controls.sha256` 记录了全部 namelist 与二进制的哈希。
二进制 `climber.x` 的 SHA256 为 `2c73b68eef4168ab29f84a94347502d9ba122ba7170ddd87fa1bc02e3da70d7b`。

共享强迫文件（Tarasov 冰盖、冰芯气体、Laskar 轨道、CLIMBER-2 海平面）体积较大，未纳入本仓库，
可向作者索取。

---

## 7 引用与致谢

模式：CLIMBER-X（Willeit et al., 2022, GMS）。
冰盖边界条件：Tarasov et al., GLAC-1D。
参考重建：Snyder (2016)、Clark et al. (2024)、Osman et al. (2021)。
