# -*- coding: utf-8 -*-
"""为「图 3.1—3.7 合并」交付物准备数据与图件。

输出目录：analysis/20261215_github_图3.1-3.7/
  figures/  7 张图（用论文里的文件名）+ 对应 PDF
  data/     coef_allsurf.json / r_*.npy / p_*.npy / 掩膜 / 网格
"""

import json
import os
import shutil

import numpy as np
from scipy import stats as st

HERE = os.path.dirname(os.path.abspath(__file__))
ANALYSIS = os.path.dirname(HERE)
SRC = os.path.join(ANALYSIS, "20261130_allsurf")
OUT = HERE
FIG = os.path.join(OUT, "figures")
DATA = os.path.join(OUT, "data")

for d in (OUT, FIG, DATA):
    os.makedirs(d, exist_ok=True)

# ---------------- 图件：按论文里的文件名复制 ----------------
PAIRS = [
    ("SH_基函数形状_全部海陆", "shape_of_real_spherical_harmonics"),
    ("两组相关对比_全部海陆", "real_spherical_harmonics_coefficient_amoc_regression"),
    ("指纹地图_全部海陆", "temperature_field_amoc_pixel_by_pixel_regression_k"),
    ("指纹_r地图_全部海陆", "temperature_field_amoc_pixel_by_pixel_regression_r"),
    ("指纹_p地图_全部海陆", "temperature_field_amoc_pixel_by_pixel_regression_p"),
    ("滞后_r_全部海陆", "real_spherical_harmonics_coefficient_amoc_retard_time_analysis_r"),
    ("滞后_p_全部海陆", "real_spherical_harmonics_coefficient_amoc_retard_time_analysis_p"),
]
for ext in (".png", ".pdf"):
    for src, dst in PAIRS:
        s = os.path.join(SRC, src + ext)
        if os.path.exists(s):
            shutil.copy2(s, os.path.join(FIG, dst + ext))
        else:
            print("缺失:", s)

# ---------------- 数据 ----------------
D = json.load(open(os.path.join(SRC, "coef_allsurf.json"), encoding="utf-8"))
shutil.copy2(os.path.join(SRC, "coef_allsurf.json"), os.path.join(DATA, "coef_allsurf.json"))
for f in ("r_all.npy", "r_act.npy"):
    shutil.copy2(os.path.join(SRC, f), os.path.join(DATA, f))

# p 由 r 与样本量换算： t = r sqrt((n-2)/(1-r^2))
def p_from_r(r, n):
    r = np.clip(np.asarray(r, float), -0.999999, 0.999999)
    t = r * np.sqrt((n - 2) / (1 - r ** 2))
    return 2 * st.t.sf(np.abs(t), n - 2)

r_all = np.load(os.path.join(SRC, "r_all.npy"))
r_act = np.load(os.path.join(SRC, "r_act.npy"))
n_act = int(np.sum(n_mask := np.array(D["mask_active"], bool)))
print("活跃期样本数:", n_act)
np.save(os.path.join(DATA, "p_all.npy"), p_from_r(r_all, 120))
np.save(os.path.join(DATA, "p_act.npy"), p_from_r(r_act, n_act))

# 掩膜与网格（来自 sh_rotation 的提取结果，模式自身 f_ocn）
ROT = os.path.join(ANALYSIS, "20261214_rotation")
for f in ("focn_5deg.npy", "lat5.npy", "lon5.npy"):
    shutil.copy2(os.path.join(ROT, f), os.path.join(DATA, f))

print()
print("图件：")
for f in sorted(os.listdir(FIG)):
    print("  ", f)
print("数据：")
for f in sorted(os.listdir(DATA)):
    print("  %-22s %7.1f KB" % (f, os.path.getsize(os.path.join(DATA, f)) / 1024))
print("\n目录:", OUT)
