# 气候预热：122 ka BP 固定边界，5,000 年

> 本目录属于 **CLIMBER-X 122 ka BP — 0 BP 规定冰盖瞬态模拟**。
> 预热是正式瞬态之前的第一步；正式模拟见 `../transient_122kaBP_to_0BP/`。

---

## 1 目的

CLIMBER-X 从冷态启动时，海洋与大气需要相当长的时间才能把人为给定的初值忘掉。
本段在 **122 ka BP 的固定边界条件**下积分 5,000 年，得到一个与 122 ka 边界相匹配的平衡气候态，
作为正式瞬态（122 ka → 0 BP）的初值。

它不产生任何科学结论，只是初始化步骤。

---

## 2 关键设定

```fortran
year_ini = -122000   # 固定强迫取值年代
nyears   = 5000      # 真实气候积分 5,000 年
n_accel  = 1         # 不做气候加速

iorbit     = 0       # 轨道固定在 year_ini（122 ka），之后不随时间变化
isea_level = 0       # 固定海平面
sea_level_const = 1.3485110998153687   # m，直接从规定序列插值

ifake_ice = 2        # 冰厚取最接近 year_ini 的【固定切片】，5,000 年内不变
ifake_geo = 2        # 基岩同理

ico2 = 0 / co2_const = 277.68   # ppm，从文件插值到 -122000
ich4 = 0 / ch4_const = 605.19   # ppb
in2o = 0 / n2o_const = 262.87   # ppb
```

---

## 3 模块开关

```fortran
# 参与预报
flag_atm  = T    # 大气
flag_ocn  = T    # 海洋三维环流
flag_sic  = T    # 海冰
flag_lnd  = T    # 陆面与植被
flag_dust = T    # 动态沙尘

# 由边界条件替代
flag_ice  = F    # 冰盖不预报 → 冰厚由 geo_ice_tarasov122k_lgc.nc 规定
flag_geo  = F    # 固体地球不预报 → 基岩由同一文件规定（i_geo = 0，关闭 VILMA 分支）
flag_smb  = F    # 无冰盖表面质量平衡
flag_imo  = F    # 无冰架/底部融化
flag_bgc  = F    # 无海洋生物地球化学
flag_lakes = F   # 无动态湖泊
flag_co2  = F    # 温室气体不预报 → 由常数给定
flag_ch4  = F
l_feedbacks = F
```

---

## 4 初值

```fortran
atm_restart = F   # 大气冷启动
ocn_restart = F   # 海洋冷启动；ocn_par.nml 中 i_init = 2，用 WOA13 观测温盐初始化
sic_restart = F   # 海冰冷启动
lnd_restart = F   # 陆面冷启动
geo_restart = F   # 地理映射冷启动
```

---

## 5 文件清单

| 文件 | 内容 |
|---|---|
| `control.nml` | 主控制文件（345 行），本节所有参数都在这里 |
| `atm_par.nml` … `smb_par.nml` | 各分量的参数文件，共 12 个 |
| `hyster_ctrl.nml` | 迟滞实验控制（本实验未启用） |
| `ice_grids.nml` / `ice_sico_par.nml` / `ice_yelmo_par.nml` | 冰盖相关网格与参数（`flag_ice = F`，仅保留不启用） |

---

## 6 与正式瞬态的衔接

预热跑满 5,000 年后，输出时间标签停在 **−117000**，但强迫始终固定在 −122000。

正式瞬态读取 `restart_out/year_-117000` 的完整状态（五个分量 + 地理），
**并把实验时钟重设为 −122000**。

因此这不是"把 −117000 的真实气候搬回 −122000"，而是"在 122 ka 的边界条件下建立的平衡态"，
再从那里开始走历史。

---

## 7 验收判据

跑满 5,000 年不等于达到平衡。需要检查末段以下量是否还在单调漂移：

- 全球平均温度
- 深海温度（`t_deep`）
- AMOC 强度（`amoc26N`）
- 海冰面积
- 大气顶净辐射（`rbtop`）
