import sympy as s
import numpy as np
from scipy.optimize import brentq
from scipy.integrate import solve_ivp
from scipy.constants import c
r=s.symbols('r',positive=True)
f=r**2*s.exp(1-r**2)*(s.Rational(3,2)+s.Rational(2,5)*(r*r-1)+s.Rational(31,40)*(r*r-1)**2)
assert [s.simplify(s.diff(f,r,k).subs(r,1)) for k in range(3)]==[s.Rational(3,2),s.Rational(4,5),s.Integer(1)]
beta=s.Rational(4,5); E=1/s.sqrt(1-beta**2); ell=E*(beta-f.subs(r,1))
V=1+(ell+E*f)**2/r**2-E**2
assert s.simplify(V.subs(r,1))==0 and s.simplify(s.diff(V,r).subs(r,1))==0
curv=s.simplify(s.diff(V,r,2).subs(r,1)); assert curv>0
B=s.diff(f,r)/r; nec=B**2+s.diff(B,r); q=f/r
fun=lambda e:s.lambdify(r,e,'numpy')
qf=fun(q); nf=fun(nec)
xs=np.linspace(.001,8,50000); roots=[brentq(lambda v:qf(v)-1,a,b) for a,b in zip(xs[:-1],xs[1:]) if (qf(a)-1)*(qf(b)-1)<0]
print('Stable radial example f(1), fprime(1), fsecond(1):',f.subs(r,1),s.diff(f,r).subs(r,1),s.diff(f,r,2).subs(r,1))
print('Vsecond',curv,'radial angular frequency in inverse proper-length units',float(s.sqrt(curv/2)))
print('Delta t ns (D=1m)',2*np.pi/c*(1/float(beta)-1.5)*1e9)
print('q=1 boundaries',roots,'min azimuthal null Ricci',np.min(nf(xs)))
# A nearby admissible timelike geodesic: hold angular momentum fixed, choose energy at radial turning point.
fp=fun(s.diff(f,r)); ff=fun(f); l=float(ell); rr=1.001
energy=brentq(lambda e:1+(l+e*ff(rr))**2/rr**2-e**2,1.66,1.68)
def rhs(t,y):
    R,v=y; k=l+energy*ff(R)
    return [v,-k*energy*fp(R)/R**2+k*k/R**3]
sol=solve_ivp(rhs,[0,100],[rr,0],rtol=1e-10,atol=1e-12,max_step=.03)
assert sol.success
print('perturbed radial orbit min/max',min(sol.y[0]),max(sol.y[0]))
# Exact closure counterexample: irrational flow on a compact torus.
# First angle can recur only at integer multiples of 2pi; second requires sqrt(2)*n integer.
for n in [1,2,5,12,29,70,169,408,985]:
    print('torus return n',n,'phase mismatch rad',abs(np.angle(np.exp(2j*np.pi*np.sqrt(2)*n))))
