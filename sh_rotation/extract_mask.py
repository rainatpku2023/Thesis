# -*- coding: utf-8 -*-
"""从 CLIMBER-X 的 atm_restart.nc 提取陆海掩膜，存成 npy 供绘图使用。

网格：36 x 72，lat = -87.5 ... 87.5（步长 5），lon = -177.5 ... 177.5（步长 5），
与 cmn.nc 输出一致。f_ocn = 1 - frlnd。
"""

import os
import shutil

import numpy as np
import netCDF4 as nc

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(
    r"C:\Users\fine-\Documents\deepseek-harness\climberx-毕业论文\.tmp\climber-x-main",
    "restart", "pi", "atm_restart.nc")

# netCDF4 打不开含中文的路径 → 先复制到 temp
tmpdir = os.path.join(os.environ["TEMP"], "cx_restart")
os.makedirs(tmpdir, exist_ok=True)
tmp = os.path.join(tmpdir, "atm_for_mask.nc")
if not os.path.exists(tmp):
    shutil.copy2(SRC, tmp)

d = nc.Dataset(tmp)
lat = np.asarray(d.variables["lat"][:], float)
lon = np.asarray(d.variables["lon"][:], float)
frlnd = np.asarray(d.variables["frlnd"][:], float)
d.close()

# 该 restart 里数据是按"北→南"存储的，坐标变量却是升序，
# 因此需要上下翻转才能与 lat 对齐（与真实陆地的相关从 -0.19 提升到 +0.94）
frlnd = frlnd[::-1, :]

focn = 1.0 - frlnd

print("lat %.1f..%.1f n=%d" % (lat.min(), lat.max(), lat.size))
print("lon %.1f..%.1f n=%d" % (lon.min(), lon.max(), lon.size))
print("f_ocn 范围 %.3f .. %.3f   海洋占比 %.1f%%"
      % (focn.min(), focn.max(), 100 * (focn > 0.5).mean()))

np.save(os.path.join(HERE, "focn_5deg.npy"), focn)
np.save(os.path.join(HERE, "lat5.npy"), lat)
np.save(os.path.join(HERE, "lon5.npy"), lon)
print("已写出 focn_5deg.npy")
