"""RSVU polarity toy model, NOT QED or a physical time-displacement simulation.
Requires numpy. All dynamical parameters are dimensionless and illustrative.
T=cos(theta); V=0.5 sin(theta)^2-h cos(theta); dtheta/du=-dV/dtheta.
Drive h is a hypothetical signed bias, not a calibrated electromagnetic field.
The sign of T labels proposed states; it is NOT a measured electric charge.
"""
from pathlib import Path
import csv
import numpy as np

OUT = Path(__file__).resolve().parent

def rhs(theta, h):
    return -np.sin(theta)*(np.cos(theta)+h)

def evolve(theta, h, duration, dt):
    n = round(duration/dt); dt=duration/n
    for _ in range(n):
        k1=rhs(theta,h); k2=rhs(theta+dt*k1/2,h)
        k3=rhs(theta+dt*k2/2,h); k4=rhs(theta+dt*k3,h)
        theta=theta+dt*(k1+2*k2+2*k3+k4)/6
    return theta

def sweep(dt):
    a=np.array([0,.5,1,1.25,1.5,2,3]); phase=np.array([0,90,180]); A,P=np.meshgrid(a,phase,indexing='ij')
    h=A*np.cos(np.deg2rad(P)); th=np.full_like(h,.01)
    th=evolve(th,h,10,dt); end=np.cos(th)
    relaxed=np.cos(evolve(th,0,8,dt))
    return A,P,h,end,relaxed

def run():
    A,P,h,end,relaxed=sweep(.01); _,_,_,end2,relaxed2=sweep(.005)
    err=max(np.max(abs(end-end2)),np.max(abs(relaxed-relaxed2)))
    assert err<1e-6
    with (OUT/'sweep.csv').open('w',newline='') as f:
        w=csv.writer(f);w.writerow(['drive_amplitude_normalized','phase_deg','signed_bias','T_end_drive','T_after_relaxation','inverted_after_relaxation'])
        for a,p,b,e,r in zip(A.flat,P.flat,h.flat,end.flat,relaxed.flat): w.writerow([a,p,b,e,r,int(r<0)])
    # Mirror-direction symmetry and deliberate return cycle. A tiny perturbation
    # is necessary to leave an exactly symmetric stationary point.
    t0=.01; t1=evolve(t0,-2,10,.005); t2=evolve(t1,0,8,.005)
    t3=evolve(np.pi-.01,+2,10,.005); t4=evolve(t3,0,8,.005)
    assert abs(np.cos(t2)+np.cos(t4))<1e-9
    print('RK4 step-halving maximum error:',err)
    print('Initial / negative-drive / relaxed:',np.cos(t0),np.cos(t1),np.cos(t2))
    print('Mirror initial / positive-drive / relaxed:',np.cos(np.pi-.01),np.cos(t3),np.cos(t4))
    print('Opposing drive sweep: amplitude, end T, relaxed T')
    for a,e,r in zip(A[:,2],end[:,2],relaxed[:,2]):print(a,round(e,6),round(r,6))
if __name__=='__main__':run()
