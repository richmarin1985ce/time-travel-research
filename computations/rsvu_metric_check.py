import sympy as s
from itertools import product
x,r,p,z=s.symbols('x r phi z',real=True); f=s.Function('f')(r); coords=[x,r,p,z]; n=4
# x = ct; metric signature -+++
g=s.Matrix([[-1,0,-f,0],[0,1,0,0],[-f,0,r*r-f*f,0],[0,0,0,1]])
gi=s.simplify(g.inv()); simp=s.simplify
G={ (a,b,c):simp(sum(gi[a,d]*(s.diff(g[d,c],coords[b])+s.diff(g[d,b],coords[c])-s.diff(g[b,c],coords[d])) for d in range(n))/2) for a,b,c in product(range(n),repeat=3)}
R=s.Matrix(n,n,lambda a,b:simp(sum(s.diff(G[c,a,b],coords[c])-s.diff(G[c,a,c],coords[b])+sum(G[c,c,d]*G[d,a,b]-G[c,b,d]*G[d,a,c] for d in range(n)) for c in range(n))))
scalar=simp(s.trace(gi*R)); E=s.Matrix([[1,0,-f/r,0],[0,1,0,0],[0,0,1/r,0],[0,0,0,1]])
Ein=simp(E.T*(R-g*scalar/2)*E)
print('Ricci scalar:',scalar); print('Orthonormal Einstein tensor:',Ein)
# 4-velocity for fixed r, z and positive angular velocity; proper length parameter c*tau
b=s.symbols('beta',positive=True); gamma=1/s.sqrt(1-b*b)
u=gamma*s.Matrix([1-f*b/r,0,b/r,0]); acc=s.Matrix([simp(sum(G[a,i,j]*u[i]*u[j] for i,j in product(range(n),repeat=2))) for a in range(n)])
print('u.u:',simp((u.T*g*u)[0])); print('acceleration:',acc.T)
B,Bp=s.symbols('B Bprime',real=True)
sub={s.diff(f,r,2):B+r*Bp,s.diff(f,r):r*B}
print('Einstein tensor B form:',simp(Ein.subs(sub,simultaneous=True)))
print('Ricci scalar B form:',simp(scalar.subs(sub,simultaneous=True)))
