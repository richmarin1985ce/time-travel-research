import sympy as s
from itertools import product
r,t,p,z=s.symbols('r t phi z',real=True); coords=[t,r,p,z]; n=4
N,L,f,Z=[s.Function(k)(r) for k in ('N','L','f','Z')]; d=lambda x:s.diff(x,r)
g=s.Matrix([[-N**2,0,-N**2*f,0],[0,1,0,0],[-N**2*f,0,L**2-N**2*f**2,0],[0,0,0,Z**2]])
gi=s.simplify(g.inv()); simp=s.simplify
G={(a,b,c):simp(sum(gi[a,j]*(s.diff(g[j,c],coords[b])+s.diff(g[j,b],coords[c])-s.diff(g[b,c],coords[j])) for j in range(n))/2) for a,b,c in product(range(n),repeat=3)}
R=s.Matrix(n,n,lambda a,b:simp(sum(s.diff(G[c,a,b],coords[c])-s.diff(G[c,a,c],coords[b])+sum(G[c,c,j]*G[j,a,b]-G[c,b,j]*G[j,a,c] for j in range(n)) for c in range(n))))
E=s.Matrix([[1/N,0,-f/L,0],[0,1,0,0],[0,0,1/L,0],[0,0,0,1/Z]])
Ric=simp(E.T*R*E)
print('Ricci frame',Ric)
# Define a=N'/N, b=L'/L, w=N f'/L. Test candidate azimuthal NEC identity.
a,b,w,ap,bp,wp=s.symbols('a b w ap bp wp',real=True)
subs={s.diff(N,r,2):(ap+a*a)*N,s.diff(L,r,2):(bp+b*b)*L,s.diff(f,r,2):L/N*(wp+(b-a)*w),d(N):a*N,d(L):b*L,d(f):w*L/N}
kz=s.symbols("kz",real=True);subs[d(Z)]=kz*Z
Rc=simp(Ric.subs(subs,simultaneous=True));print('Ricci reduced',Rc)
for e in (-1,1):
 k=s.Matrix([1,0,e,0]); res=s.expand((k.T*Rc*k)[0]); print('NEC azimuth',e,res); H=a-b+e*w; assert simp(res-(ap-bp+e*wp+(a+b+kz+e*w)*H))==0
# circular geodesic effective potential
energy,ell,beta=s.symbols('energy ell beta',real=True); gamma=s.symbols('gamma',positive=True)
V=1+(ell+energy*f)**2/L**2-energy**2/N**2
V1=simp(d(V).subs({ell:L*gamma*beta-N*gamma*f,energy:N*gamma},simultaneous=True))
print('V prime',s.factor(V1));assert simp(V1-2*gamma**2*(d(N)/N+beta*N*d(f)/L-beta**2*d(L)/L))==0
V2=simp(d(d(V)).subs({ell:L*gamma*beta-N*gamma*f,energy:N*gamma},simultaneous=True).subs(subs,simultaneous=True))
print('V second',s.factor(V2))
