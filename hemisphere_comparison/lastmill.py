"""把 LMR v2.1 与 HadCRUT5 的半球序列换算到绝对温度，并锚定到 LGMR。"""

import datetime
import os

import numpy as np
import netCDF4 as nc
import pandas as pd

TMP = os.path.join(os.environ["TEMP"], "osman_nc")
OUT = os.path.join(
    r"C:\Users\fine-\Documents\deepseek-harness\climberx-毕业论文\analysis\20261214_1130_Osman半球对比\data",
    "lastmill.npz")

D0 = datetime.datetime(1, 1, 1)


def lmr(fname, var):
    ds = nc.Dataset(os.path.join(TMP, fname))
    t = np.ma.getdata(ds.variables["time"][:]).astype(float)
    v = np.ma.getdata(ds.variables[var][:]).astype(float)     # (time, MCrun, members)
    ds.close()
    years = np.array([(D0 + datetime.timedelta(days=float(x))).year for x in t])
    series = np.nanmean(v, axis=(1, 2))                        # 集合平均（20×100）
    return years, series


yrs_n, nh_lmr = lmr("nhmt_MCruns_ensemble_full_LMRv2.1.nc", "nhmt")
yrs_s, sh_lmr = lmr("shmt_MCruns_ensemble_full_LMRv2.1.nc", "shmt")

# 十年平均
def decadal(years, series):
    dec = (years // 10) * 10
    out_y, out_v = [], []
    for d in np.unique(dec):
        m = dec == d
        if m.sum() >= 5:
            out_y.append(d + 5.0)
            out_v.append(series[m].mean())
    return np.array(out_y), np.array(out_v)


dy, nh_lmr_d = decadal(yrs_n, nh_lmr)
_, sh_lmr_d = decadal(yrs_n, sh_lmr)
print("LMR: %d 年，%d—%d CE → %d 个十年" % (len(yrs_n), yrs_n.min(), yrs_n.max(), len(dy)))

# HadCRUT5
def hadcru(f):
    d = pd.read_csv(os.path.join(TMP, f))
    return d["Time"].values.astype(float), d["Anomaly (deg C)"].values.astype(float), \
        d["Lower confidence limit (2.5%)"].values.astype(float), \
        d["Upper confidence limit (97.5%)"].values.astype(float)


hy_n, nh_had, nh_had_lo, nh_had_hi = hadcru(
    "HadCRUT.5.0.2.0.analysis.summary_series.northern_hemisphere.annual.csv")
hy_s, sh_had, sh_had_lo, sh_had_hi = hadcru(
    "HadCRUT.5.0.2.0.analysis.summary_series.southern_hemisphere.annual.csv")
print("HadCRUT5: %d 年，%d—%d CE" % (len(hy_n), hy_n.min(), hy_n.max()))

# 十年平均
hyw, nh_had_d = decadal(hy_n, nh_had)
_, sh_had_d = decadal(hy_n, sh_had)
_, nh_had_lod = decadal(hy_n, nh_had_lo)
_, nh_had_hid = decadal(hy_n, nh_had_hi)
_, sh_had_lod = decadal(hy_n, sh_had_lo)
_, sh_had_hid = decadal(hy_n, sh_had_hi)

# 锚定：用 LGMR 在 1850 CE（100 yr BP）的绝对温度
z = np.load(os.path.join(os.path.dirname(OUT), "ens_hemis.npz"))
i1850 = int(np.argmin(np.abs(z["age"] - 0.1)))
lgmr_nh = float(z["NH_p50"][i1850])
lgmr_sh = float(z["SH_p50"][i1850])
print("\nLGMR 绝对温度（0.1 ka = 1850 CE）：NH %.2f，SH %.2f °C" % (lgmr_nh, lgmr_sh))

def at(years, vals, target):
    i = int(np.argmin(np.abs(years - target)))
    return float(vals[i])


off_nh_lmr = lgmr_nh - at(dy, nh_lmr_d, 1850)
off_sh_lmr = lgmr_sh - at(dy, sh_lmr_d, 1850)
off_nh_had = lgmr_nh - at(hyw, nh_had_d, 1850)
off_sh_had = lgmr_sh - at(hyw, sh_had_d, 1850)
print("锚定偏移：LMR NH %+.2f SH %+.2f | HadCRUT5 NH %+.2f SH %+.2f"
      % (off_nh_lmr, off_sh_lmr, off_nh_had, off_sh_had))

np.savez_compressed(
    OUT,
    lmr_year=dy, lmr_nh=nh_lmr_d + off_nh_lmr, lmr_sh=sh_lmr_d + off_sh_lmr,
    lmr_c=(nh_lmr_d + off_nh_lmr) - (sh_lmr_d + off_sh_lmr),
    had_year=hyw, had_nh=nh_had_d + off_nh_had, had_sh=sh_had_d + off_sh_had,
    had_c=(nh_had_d + off_nh_had) - (sh_had_d + off_sh_had),
    had_nh_lo=nh_had_lod + off_nh_had, had_nh_hi=nh_had_hid + off_nh_had,
    had_sh_lo=sh_had_lod + off_sh_had, had_sh_hi=sh_had_hid + off_sh_had,
    off=np.array([off_nh_lmr, off_sh_lmr, off_nh_had, off_sh_had]))

print("\n写出", OUT)
print("\n%-6s %8s %8s %8s %8s %8s" % ("年份", "LMR_NH", "LMR_SH", "LMR_C", "HAD_NH", "HAD_SH"))
print("%-6s %8s %8s %8s %8s %8s" % ("", "", "", "", "", ""))
for y in [1150, 1250, 1450, 1650, 1850, 1950]:
    a1 = at(dy, nh_lmr_d + off_nh_lmr, y); a2 = at(dy, sh_lmr_d + off_sh_lmr, y)
    b1 = at(hyw, nh_had_d + off_nh_had, y); b2 = at(hyw, sh_had_d + off_sh_had, y)
    print("%-6d %8.2f %8.2f %8.2f %8.2f %8.2f" % (y, a1, a2, a1 - a2, b1, b2))
