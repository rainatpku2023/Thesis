"""从 500 个集合成员逐个算半球平均，得到真正的集合分布。"""

import json
import os
import time

import numpy as np
import netCDF4 as nc

TMP = os.path.join(os.environ["TEMP"], "osman_nc")
P = os.path.join(TMP, "sat_ens.nc")
OUT = os.environ.get("OSMAN_OUT", TMP)

t0 = time.time()
ds = nc.Dataset(P)
print("维度:", {k: len(v) for k, v in ds.dimensions.items()})
for k, v in ds.variables.items():
    print("  %-8s %-28s %s" % (k, str(v.dimensions), getattr(v, "units", "")))

age = np.ma.getdata(ds.variables["age"][:]).astype(float).ravel()
lat = np.ma.getdata(ds.variables["lat"][:]).astype(float).ravel()
var = ds.variables["sat"]
nens = len(ds.dimensions["nEns"])
print("\nnEns =", nens, " nage =", len(age))

w = np.cos(np.deg2rad(lat))
nh, sh = lat >= 0, lat < 0
nlon = len(ds.variables["lon"][:])
wnh = np.sum(w[nh]) * nlon
wsh = np.sum(w[sh]) * nlon
wcol_nh = w[nh][:, None]
wcol_sh = w[sh][:, None]

NH = np.empty((nens, len(age)))
SH = np.empty((nens, len(age)))

for m in range(nens):
    f = np.ma.getdata(var[m]).astype(np.float32)          # (age, lat, lon)
    NH[m] = (f[:, nh, :] * wcol_nh).sum(axis=(1, 2)) / wnh
    SH[m] = (f[:, sh, :] * wcol_sh).sum(axis=(1, 2)) / wsh
    if (m + 1) % 50 == 0:
        print("  成员 %3d/%d  %.0f s" % (m + 1, nens, time.time() - t0), flush=True)
ds.close()

res = {"age": age / 1000.0}
for name, arr in [("NH", NH), ("SH", SH), ("C", NH - SH)]:
    res[name + "_mean"] = arr.mean(axis=0)
    res[name + "_std"] = arr.std(axis=0)
    for p in (5, 10, 20, 30, 40, 50, 60, 70, 80, 90, 95):
        res["%s_p%d" % (name, p)] = np.percentile(arr, p, axis=0)

np.savez_compressed(os.path.join(OUT, "ens_hemis.npz"), **res)

print("\n完成，用时 %.0f 秒" % (time.time() - t0))
print()
print("%-8s %8s %8s %8s %8s" % ("age", "NH均值", "NH集合σ", "NH 5-95宽", "SH集合σ"))
for a in [0, 1, 6, 11, 17, 22]:
    i = int(np.argmin(np.abs(res["age"] - a)))
    print("%-8.0f %8.2f %8.2f %8.2f %8.2f"
          % (res["age"][i], res["NH_mean"][i], res["NH_std"][i],
             res["NH_p95"][i] - res["NH_p5"][i], res["SH_std"][i]))
