import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
from scipy.constants import c,G,pi
D=1.; beta=.8; q0=1.5; gam=1/np.sqrt(1-beta**2)
f=lambda r:q0*r*r/D*np.exp((1-(r/D)**2)/2)
fp=lambda r:q0*(r/D)*(2-(r/D)**2)*np.exp((1-(r/D)**2)/2)
B=lambda r:q0/D*(2-(r/D)**2)*np.exp((1-(r/D)**2)/2)
Bp=lambda r:q0/D**2*(r/D)*((r/D)**2-4)*np.exp((1-(r/D)**2)/2)
for q in [0,1,1.15,1.25,1.35,1.5]:
    t=2*pi*D/c*(1/beta-q)
    num=quad(lambda phi:D/c*(1/beta-q),0,2*pi)[0]
    assert np.isclose(t,num,atol=1e-21)
    print('q',q,'delta t ns',t*1e9)
print('proper time ns',2*pi*D/(c*beta*gam)*1e9)
print('proper acceleration m/s^2',c*c*gam**2*beta*(fp(D)-beta)/D)
print('energy density J/m^3',c**4/(8*pi*G)*3*B(D)**2/4)
print('NEC reduced minimum at sqrt(2)D',B(np.sqrt(2)*D)**2-abs(Bp(np.sqrt(2)*D)))
r=np.linspace(.0001,5,100000); vals=B(r)**2-abs(Bp(r)); print('NEC violating radial samples',np.count_nonzero(vals<0),'of',len(r),'min',min(vals))
rg=brentq(lambda r:fp(r)-beta,D,np.sqrt(2)*D)
q=f(rg)/rg; fpp=B(rg)+rg*Bp(rg)
print('circular geodesic radius',rg,'q',q,'dt ns',2*pi*rg/c*(1/beta-q)*1e9,'potential second derivative',2*gam**2*beta*fpp/rg)
