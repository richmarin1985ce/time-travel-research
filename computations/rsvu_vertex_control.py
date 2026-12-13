import numpy as np, json
from pathlib import Path
rng=np.random.default_rng(20261130)
rows=[]
for D in (4,10,11,12):
 n=10000
 a,b=rng.normal(size=(2,n,D-1))
 E=np.sqrt(1+(a*a).sum(1)); F=np.sqrt(1+(b*b).sum(1))
 Q=E+F; q=a+b
 s=Q*Q-(q*q).sum(1)
 # difference of two future unit-mass momenta is never timelike
 t=(E-F)**2-((a-b)**2).sum(1)
 # two massless incoming in COM, outgoing massive pair, same total energy
 k=np.sqrt(s)/2; p=np.sqrt(s/4-1)
 rows.append(dict(D=D,n=n,min_reversal_s=float(s.min()),max_single_recruit_transfer_s=float(t.max()),violations=int((s<4-1e-10).sum()+(t>1e-10).sum()),com_energy_error=float(np.max(abs(2*np.sqrt(1+p*p)-2*k)))))
# equal-energy photons threshold: E^2(1-cos theta)>=2m^2
angles=[30,60,90,120,180]
thresholds={str(x):float(np.sqrt(2/(1-np.cos(np.deg2rad(x))))) for x in angles}
out=dict(seed=20261130,rows=rows,photon_threshold_E_over_m=thresholds)
Path(__file__).with_name('rsvu_vertex_results.json').write_text(json.dumps(out,indent=2))
print(json.dumps(out,indent=2))
