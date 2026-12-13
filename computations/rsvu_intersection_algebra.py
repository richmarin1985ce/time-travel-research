"""Exact Lie closure of candidate one-trajectory recurrence-channel operators.
Channels are auxiliary amplitude coordinates, not independent trajectories.
All coupling patterns are explicit hypotheses; no particle data are fitted.
"""
import sympy as s
from itertools import combinations_with_replacement
from math import isqrt
import csv
from pathlib import Path
I=s.I

def E(n,j,k):
    a=s.zeros(n); a[j,k]=1; return a

def generators(delays,edges):
    n=len(delays); mean=s.Rational(sum(delays),n)
    A=I*s.diag(*[s.Integer(d)-mean for d in delays])
    B=s.zeros(n)
    for j,k,w in edges: B+=w*(E(n,j,k)-E(n,k,j))
    return A,B

def vec(A):
    return s.Matrix([s.re(x) for x in A]+[s.im(x) for x in A])

def closure(A,B):
    basis=[]; cols=[]; labels=[]
    def add(M,label):
        v=vec(M)
        if s.Matrix.hstack(*cols,v).rank()>len(cols):
            assert M.H==-M and s.trace(M)==0
            basis.append(M); cols.append(v); labels.append(label)
    add(A,'A'); add(B,'B')
    history=[len(basis)]; i=0
    while i<len(basis):
        M=basis[i]; label=labels[i]
        for G,g in [(A,'A'),(B,'B')]: add(G*M-M*G,f'[{g},{label}]')
        i+=1; history.append(len(basis))
    C=s.Matrix.hstack(*cols) if cols else s.zeros(2*A.rows**2,0)
    for M in basis:
        for N in basis: assert s.Matrix.hstack(C,vec(M*N-N*M)).rank()==len(basis)
    return basis,labels,history

cases=[('original pair',(18,32),[(0,1,1)]),('equal gaps',(2,6,10),[(0,1,1),(1,2,1)]),('three-square chain',(2,8,8),[(0,1,1),(1,2,1)]),('three-square symmetric star',(2,8,8),[(0,1,1),(0,2,1)]),('unequal gaps',(2,8,18),[(0,1,1),(1,2,1)]),('equal delays',(8,8,8),[(0,1,1),(1,2,1)]),('four-square chain',(2,2,2,2),[(0,1,1),(1,2,1),(2,3,1)])]
rows=[]
for name,d,e in cases:
    A,B=generators(d,e); basis,labels,h=closure(A,B)
    rows.append((name,str(d),str(e),len(basis),len(d)**2-1,' '.join(map(str,h))))
    print(name, len(basis), 'of',len(d)**2-1,labels)
    if name=='three-square chain':
        C=s.Matrix.hstack(*map(vec,basis))
        canonical=[E(3,j,k)-E(3,k,j) for j,k in [(0,1),(0,2),(1,2)]]+[I*(E(3,j,k)+E(3,k,j)) for j,k in [(0,1),(0,2),(1,2)]]+[I*(E(3,0,0)-E(3,1,1)),I*(E(3,1,1)-E(3,2,2))]
        assert all(C.row_join(vec(M)).rank()==8 for M in canonical)
        # closed-form extraction for A=i diag(-4,2,2), B=X12+X23
        X12=-(A*(A*B-B*A)-(A*B-B*A)*A)/36
        assert X12==E(3,0,1)-E(3,1,0)
        assert B-X12==E(3,1,2)-E(3,2,1)
        print('All eight canonical generators recovered exactly.')
        print('Closure growth:',h)
print('Three-positive-square decompositions for n<=12:')
for n in range(1,13):
    sols=[(a,b,c) for a,b,c in combinations_with_replacement(range(1,n),3) if a*a+b*b+c*c==n*n]
    if sols: print(n,sols)
with open(Path(__file__).with_name('rsvu_intersection_algebra.csv'),'w',newline='') as f:
    w=csv.writer(f); w.writerow(['model','delays','edges','exact_lie_dimension','maximum_traceless_dimension','basis_growth']); w.writerows(rows)

# Spectral test using the three-square chain, R=exp(theta B).
import numpy as np
z,c,t=s.symbols('z c t',real=True)
_,B=generators((2,8,8),[(0,1,1),(1,2,1)])
R=s.eye(3)+t*B/s.sqrt(2)+(1-c)*B**2/2
P=s.Poly((s.eye(3)-R*s.diag(z,z**4,z**4)).det(),z)
P=s.expand(sum(s.rem(v,t*t+c*c-1,t)*z**k[0] for k,v in P.terms()))
expected=1-(1+c)*z/2-(1+3*c)*z**4/2+(1+3*c)*z**5/2+(1+c)*z**8/2-z**9
assert s.simplify(P-expected)==0
roots=np.roots([float(v) for v in s.Poly(P.subs(c,0),z).all_coeffs()])
assert max(abs(abs(roots)-1))<1e-12
print('Three-channel polynomial:',P)
print('Phase roots at cos(sqrt(2)*theta)=0:',sorted(0 if abs(r-1)<1e-8 else (np.angle(r)%(2*np.pi))/2 for r in roots))
