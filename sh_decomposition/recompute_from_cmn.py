# -*- coding: utf-8 -*-
"""从下载的 cmn.nc 读取 tskin，验证与已归档数据一致，并补算 k 地图。"""

import json
import os

import netCDF4 as nc
import numpy as np
from scipy import stats as st

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "data")
CMN = os.path.join(os.environ["TEMP"], "cx_cmn")

D = json.load(open(os.path.join(DATA, "coef_allsurf.json"), encoding="utf-8"))
age = np.array(D["age"])
amoc = np.array(D["amoc"])
MASK = np.array(D["mask_active"], bool)

ORDER = (["c%02d.nc" % i for i in range(1, 12)] + ["c11c.nc", "c12.nc", "c13.nc"])
times, T = [], []
lat = lon = None
for f in ORDER:
    p = os.path.join(CMN, f)
    d = nc.Dataset(p)
    if lat is None:
        lat = np.asarray(d.variables["lat"][:], float)
        lon = np.asarray(d.variables["lon"][:], float)
    im = d.dimensions["month"].size - 1
    t = np.asarray(d.variables["time"][:], float)
    Ts = np.asarray(d.variables["tskin"][:, im, :, :], float)
    d.close()
    for i in range(len(t)):
        times.append(t[i]); T.append(Ts[i])

times = np.array(times)
T = np.array(T)
oc = np.argsort(times)
times = times[oc]; T = T[oc]

print("帧数:", len(times), " tskin:", T.shape)
print("时间范围: %.0f .. %.0f yr BP" % (times.min(), times.max()))
print("与 age 差异最大: %.1f" % np.abs(np.abs(times) / 1000.0 - age[::-1]).max() if False else "n/a")

# ---- 与已归档的 r 地图对比 ----
def rmap(m):
    out = np.empty(T.shape[1:])
    for j in range(T.shape[1]):
        for i in range(T.shape[2]):
            out[j, i] = np.corrcoef(amoc[m], T[m, j, i])[0, 1]
    return out


print("重算 r 地图...")
r_all_new = rmap(np.ones(len(age), bool))
r_act_new = rmap(MASK)
r_all_old = np.load(os.path.join(DATA, "r_all.npy"))
r_act_old = np.load(os.path.join(DATA, "r_act.npy"))
print("r_all 与归档最大差 %.2e" % np.abs(r_all_new - r_all_old).max())
print("r_act 与归档最大差 %.2e" % np.abs(r_act_new - r_act_old).max())

# ---- 斜率 k ----
def kmap(m):
    out = np.empty(T.shape[1:])
    for j in range(T.shape[1]):
        for i in range(T.shape[2]):
            out[j, i] = np.polyfit(amoc[m], T[m, j, i], 1)[0]
    return out


print("计算 k 地图...")
k_all = kmap(np.ones(len(age), bool))
k_act = kmap(MASK)
np.save(os.path.join(DATA, "k_all.npy"), k_all)
np.save(os.path.join(DATA, "k_act.npy"), k_act)
print("k_all %.3f .. %.3f   k_act %.3f .. %.3f"
      % (k_all.min(), k_all.max(), k_act.min(), k_act.max()))

# ---- 区域统计核对 ----
LONg, LATg = np.meshgrid(lon, lat)
atl = (LATg >= 40) & (LATg <= 70) & (LONg >= -60) & (LONg <= 0)
pac = (LATg >= 40) & (LATg <= 70) & ((LONg >= 150) | (LONg <= -140))
print("北大西洋 活跃 k=%.3f  r=%.3f  (n=%d)" % (k_act[atl].mean(), r_act_new[atl].mean(), atl.sum()))
print("北太平洋 活跃 k=%.3f  r=%.3f  (n=%d)" % (k_act[pac].mean(), r_act_new[pac].mean(), pac.sum()))

# ---- 归档 tskin（float32 + 压缩） ----
np.savez_compressed(
    os.path.join(DATA, "tskin_5deg.npz"),
    tskin=T.astype(np.float32),
    age=age.astype(np.float32),
    lat=lat.astype(np.float32),
    lon=lon.astype(np.float32),
    amoc=amoc.astype(np.float32),
)
sz = os.path.getsize(os.path.join(DATA, "tskin_5deg.npz"))
print("tskin_5deg.npz %.1f MB" % (sz / 1e6))
