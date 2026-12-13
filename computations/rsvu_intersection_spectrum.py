"""Conditional two-return RSVU spectral model; no physical particle IDs assigned."""
import numpy as np
import sympy as sp
import csv
from pathlib import Path
out=Path(__file__).resolve().parent
x,y,c,s=sp.symbols('x y c s', real=True)
S=sp.Matrix([[c,-s],[s,c]])
D=sp.diag(x,y)
assert sp.expand(sp.expand((sp.eye(2)-S*D).det()).subs(s**2,1-c**2)-(1-c*(x+y)+x*y))==0
# z=exp(2 i omega tau); two assumed returns: 18 and 32 ticks.
rows=[]
for theta in [0,np.pi/6,np.pi/4,np.pi/3,np.pi/2]:
    coeff=np.zeros(26); coeff[0]=coeff[-1]=1
    coeff[25-9]=-np.cos(theta); coeff[25-16]=-np.cos(theta)
    roots=np.roots(coeff)
    phases=np.sort(np.mod(np.angle(roots)+1e-9,2*np.pi)-1e-9)
    phases[np.abs(phases)<1e-7]=0
    errors=[]; residuals=[]
    for k,phase in enumerate(phases):
        w=phase/2
        U=np.array([[np.cos(theta),-np.sin(theta)],[np.sin(theta),np.cos(theta)]])@np.diag(np.exp(1j*w*np.array([18,32])))
        errors.append(np.linalg.norm(U.conj().T@U-np.eye(2)))
        residuals.append(abs(np.linalg.det(np.eye(2)-U)))
        rows.append([theta*180/np.pi,k+1,w,abs(np.linalg.det(np.eye(2)-U))])
    print(f'{theta*180/np.pi:5.1f} deg: modes={len(roots)}, max radial error={max(abs(abs(roots)-1)):.3g}, max unitarity error={max(errors):.3g}, max secular residual={max(residuals):.3g}, first positive omega*tau={min(p/2 for p in phases if p>1e-7):.9f}')
    assert max(residuals)<1e-6 and max(errors)<1e-12
with (out/'rsvu_intersection_spectrum.csv').open('w',newline='') as f:
    w=csv.writer(f);w.writerow(['mixing_parameter_degrees','mode_index','omega_times_tau','secular_residual']);w.writerows(rows)
