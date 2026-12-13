"""Abstract two-mode model only; not a Maxwell solver or physical time machine.
Dimensionless time, coupling, and detuning. Independent steering changes g.
Both complementary modes always present. No prediction of physical time travel.
"""
from pathlib import Path
import csv
import numpy as np
from scipy.linalg import expm
from scipy.integrate import solve_ivp
out=Path(__file__).parent
sx=np.array([[0,1],[1,0]],complex); sy=np.array([[0,-1j],[1j,0]],complex); sz=np.diag([1.,-1.]); initial=np.array([1.,0.],complex)
rows=[]; maxerr=0.; normerr=0.; reciprocal=0.; signerr=0.
for g in [0.,.25,.5,1.,2.]:
 for delta in [0.,.5,1.,2.]:
  for phase in [0.,np.pi/2,np.pi]:
   H=delta/2*sz+g*(np.cos(phase)*sx+np.sin(phase)*sy)
   U=expm(-1j*H); p=abs(U[1,0])**2; omega=np.hypot(g,delta/2)
   exact=(g/omega)**2*np.sin(omega)**2 if omega else 0.
   sol=solve_ivp(lambda t,y:-1j*H@y,[0,1],initial,rtol=1e-11,atol=1e-13)
   maxerr=max(maxerr,abs(p-exact),abs(p-abs(sol.y[1,-1])**2))
   normerr=max(normerr,float(np.max(abs(U.conj().T@U-np.eye(2)))))
   reciprocal=max(reciprocal,abs(p-abs(U[0,1])**2))
   reverse=expm(-1j*(delta/2*sz-g*(np.cos(phase)*sx+np.sin(phase)*sy)))
   signerr=max(signerr,abs(p-abs(reverse[1,0])**2))
   rows.append((g,delta,phase,p,exact,0.))
assert max(maxerr,normerr,reciprocal,signerr)<1e-9
with (out/'paired_modes_sweep.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow(['normalized_coupling','normalized_detuning','phase_rad','transfer_probability_at_u1','analytic_probability','response_before_steering']);w.writerows(rows)
# Magnitude of conventional weak-field time scale from added energy treated as compact mass;
# order-of-magnitude illustration, not a model of actual apparatus.
G=6.67430e-11;c=299792458.; Uj=1.;r=.1
print(f'{len(rows)} runs; max numerical error {maxerr:.3g}; norm error {normerr:.3g}; reciprocity error {reciprocal:.3g}; sign error {signerr:.3g}')
print('1 J at 0.1 m weak-field fractional clock scale:',G*Uj/(r*c**4))
for g in [0.,.25,.5,1.,2.]: print(g,[(d,round(p,6)) for a,d,ph,p,e,b in rows if a==g and ph==0])
