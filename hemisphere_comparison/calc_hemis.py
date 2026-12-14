import os

import numpy as np
import netCDF4 as nc

p = os.path.join(os.environ["TEMP"], "osman_nc", "sat_climo.nc")
ds = nc.Dataset(p)
age = np.ma.getdata(ds.variables["age"][:]).astype(float).ravel()
lat = np.ma.getdata(ds.variables["lat"][:]).astype(float).ravel()
sat = np.ma.getdata(ds.variables["sat"][:]).astype(float)
ds.close()

print("age shape", age.shape, "sat shape", sat.shape)
print("np.argmin test:", np.argmin(np.abs(age - 22000)), np.argmin(np.abs(age - 6000)), np.argmin(np.abs(age - 1000)))

w = np.cos(np.deg2rad(lat))
nh = lat >= 0
sh = lat < 0
Wn = np.sum(w[nh]) * sat.shape[2]
Ws = np.sum(w[sh]) * sat.shape[2]

NH = np.array([float((sat[i, nh, :] * w[nh][:, None]).sum() / Wn) for i in range(len(age))])
SH = np.array([float((sat[i, sh, :] * w[sh][:, None]).sum() / Ws) for i in range(len(age))])

print()
print("%-8s %9s %9s" % ("age", "NH", "SH"))
for aka in [0, 1, 2, 6, 11, 17, 21, 22, 24]:
    a = aka * 1000.0
    i = int(np.argmin(np.abs(age - a)))
    print("%-8.0f %9.2f %9.2f" % (age[i], NH[i], SH[i]))

i0 = int(np.argmin(np.abs(age - 1000)))
i22 = int(np.argmin(np.abs(age - 22000)))
print()
print("相对于 1 ka：22 ka  NH %+.2f  SH %+.2f" % (NH[i22] - NH[i0], SH[i22] - SH[i0]))

out = os.path.join(os.environ["TEMP"], "osman_nc")
np.save(os.path.join(out, "NH.npy"), NH)
np.save(os.path.join(out, "SH.npy"), SH)
np.save(os.path.join(out, "age.npy"), age)
print("saved npy")
