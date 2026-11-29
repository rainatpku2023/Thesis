# 需要先把各段的 atm_ts.nc / ocn_ts.nc 下载到 %TEMP%\cx_ts、%TEMP%\cx_ts_ab、%TEMP%\cx_amoc
# 运行： python build_data.py
# 输出： ../data/annual_timeseries.csv 与 ../data/millennium_means.csv

"""Build the public data package: annual time series of the key variables for both chains.

Note: all columns are computed once outside the write loop (the first version called
col() inside the loop, which is O(n^2) and never finished).
"""

import os

import numpy as np
import netCDF4 as nc

HERE = os.path.dirname(os.path.abspath(__file__))
ATM = os.path.join(os.environ["TEMP"], "cx_ts")
ATM_AB = os.path.join(os.environ["TEMP"], "cx_ts_ab")
OCN = os.path.join(os.environ["TEMP"], "cx_amoc")

ORIG_ATM = [("seg01.nc", None), ("seg02.nc", None), ("seg03.nc", None), ("seg04.nc", None),
            ("seg05.nc", None), ("seg06.nc", None), ("seg07.nc", None), ("seg08.nc", None),
            ("seg09.nc", None), ("seg10.nc", None), ("seg11.nc", -18500),
            ("t05.nc", None), ("c02.nc", None), ("seg11c.nc", None),
            ("seg12.nc", None), ("seg13.nc", None)]
PATCH_ATM = [("p01.nc", None), ("p02.nc", None), ("p03.nc", None), ("p04.nc", None),
             ("p05.nc", None), ("p06.nc", None), ("p07.nc", None), ("p08.nc", None),
             ("p09.nc", None), ("p10.nc", None), ("p11a.nc", None), ("p11b.nc", None),
             ("p11c.nc", None), ("p12.nc", None), ("p13.nc", None)]


def load(root, files, keys):
    """Return {year: np.array of values in the order of keys}."""
    out = {}
    for f, cut in files:
        p = os.path.join(root, f)
        if not os.path.exists(p):
            print("缺", p)
            continue
        ds = nc.Dataset(p)
        t = np.asarray(ds.variables["time"][:], dtype=float)
        ks = [k for k in keys if k in ds.variables]
        vals = np.column_stack([np.asarray(ds.variables[k][:], dtype=float) for k in ks])
        ds.close()
        for i, yr in enumerate(t):
            y = int(round(yr))
            if cut is not None and y > cut:
                continue
            out[y] = vals[i]
    return out, ks


a, ka = load(ATM, ORIG_ATM, ["tg", "tnh", "tsh", "co2"])
b, kb = load(ATM_AB, PATCH_ATM, ["tg"])
c, kc = load(OCN, [("o01.nc", None)], ["amoc26N"])  # 只为拿到键顺序，实际见下

# 海洋变量单独合并（两个链的 ocn_ts 文件名不同）
ORIG_OCN = [("o01.nc", None), ("o02.nc", None), ("o03.nc", None), ("o04.nc", None),
            ("o05.nc", None), ("o06.nc", None), ("o07.nc", None), ("o08.nc", None),
            ("o09.nc", None), ("o10.nc", None), ("o11crash.nc", -18500),
            ("o_t05.nc", None), ("o_c02.nc", None), ("o11c.nc", None),
            ("o12.nc", None), ("o13.nc", None)]
PATCH_OCN = [("a01.nc", None), ("a02.nc", None), ("a03.nc", None), ("a04.nc", None),
             ("a05.nc", None), ("a06.nc", None), ("a07.nc", None), ("a08.nc", None),
             ("a09.nc", None), ("a10.nc", None), ("a11a.nc", None), ("a11b.nc", None),
             ("a11c.nc", None), ("a12.nc", None), ("a13.nc", None)]
co, _ = load(OCN, ORIG_OCN, ["amoc26N"])
cp, _ = load(OCN, PATCH_OCN, ["amoc26N"])

years = np.array(sorted(set(a) & set(b)))
age = -years / 1000.0

tg_o = np.array([a[y][0] for y in years])
tnh_o = np.array([a[y][1] for y in years])
tsh_o = np.array([a[y][2] for y in years])
co2 = np.array([a[y][3] for y in years])
tg_p = np.array([b[y][0] for y in years])
am_o = np.array([co[y][0] if y in co else np.nan for y in years])
am_p = np.array([cp[y][0] if y in cp else np.nan for y in years])

os.makedirs(os.path.join(HERE, "data"), exist_ok=True)
path = os.path.join(HERE, "data", "annual_timeseries.csv")
data = np.column_stack([age, tg_o, tnh_o, tsh_o, co2, am_o, tg_p, am_p])
np.savetxt(path, data, delimiter=",",
           header="age_ka,tg_orig,tnh_orig,tsh_orig,co2,amoc26N_orig,tg_patch,amoc26N_patch",
           comments="", fmt=["%.3f"] + ["%.4f"] * 7)
print("写 %s，%.1f MB，%d 行" % (path, os.path.getsize(path) / 1e6, len(years)))

rows = []
for L in range(122, -1, -1):
    m = (age >= L - 0.5) & (age < L + 0.5)
    if m.sum() >= 900:
        rows.append((L, np.nanmean(tg_o[m]), np.nanmean(tg_p[m]),
                     np.nanmean(am_o[m]), np.nanmean(am_p[m])))
path2 = os.path.join(HERE, "data", "millennium_means.csv")
np.savetxt(path2, np.array(rows), delimiter=",",
           header="age_ka_center,tg_orig,tg_patch,amoc26N_orig,amoc26N_patch",
           comments="", fmt=["%.1f"] + ["%.4f"] * 4)
print("写 %s，%d 行" % (path2, len(rows)))
