"""RSVU candidate Weyl recurrence: exact CRT strength, exchange and symmetry tests."""
import csv, math
from pathlib import Path
from collections import Counter
import numpy as np
from sympy import factorint, divisors, mobius
OUT=Path(__file__).parent

def local_both(p,e,t):
    lift=p**(2*(e-1))
    N=lift*(p*p-(1 if t>=1 else 2))
    if t==e: F=N
    elif t==e-1: F=-lift*(1 if t>=1 else 2)
    else: F=0
    return N,F

def strengths(n,g):
    fac=factorint(n)
    J=math.prod(p**(2*(e-1))*(p*p-1) for p,e in fac.items())
    L=2*(J-sum(int(mobius(n//d))*d*d for d in divisors(g)))
    N,F=1,1
    for p,e in fac.items():
        t=0; h=g
        while h%p==0: t+=1; h//=p
        Np,Fp=local_both(int(p),int(e),t); N*=Np; F*=Fp
    return int(J),int(L),2*(N-F),N,F

rows=[]; max_fft=0.; max_direct=0.; max_shear=0.; total=0
for n in range(2,129):
    a,b=np.indices((n,n)); g=np.gcd(np.gcd(a,b),n)
    P=(g==1); ft=np.fft.fft2(P)
    one=2*(P.sum()-ft[(-b)%n,a].real)
    both=np.zeros((n,n),dtype=int)
    for h in divisors(n):
        J,L,B,N,F=strengths(n,h)
        mask=g==h; both[mask]=B
        max_fft=max(max_fft,float(np.max(np.abs(one[mask]-L))))
        if h<n:
            rows.append([n,n//h,int(mask.sum()),J,L,B,N,F]); total+=int(mask.sum())
    # generating shear and quarter-turn preserve determinant and primitivity
    max_shear=max(max_shear,float(np.max(np.abs(one-one[(a+b)%n,b]))),float(np.max(np.abs(one-one[(-b)%n,a]))),float(np.max(np.abs(both-both[(a+b)%n,b]))),float(np.max(np.abs(both-both[(-b)%n,a]))))
    if n<=40:
        u,v=np.where(P)
        for x,y in zip(a.flat,b.flat):
            valid=P[(x-u)%n,(y-v)%n]
            # reduce phase argument modulo n to avoid large-angle errors
            direct=np.sum(4*np.sin(np.pi*((v[valid]*x-u[valid]*y)%n)/n)**2)
            max_direct=max(max_direct,abs(direct-both[x,y]))
assert max_fft<1e-8 and max_direct<1e-8 and max_shear<1e-8
with open(OUT/'rsvu_deep_recurrence_spectrum.csv','w',newline='') as f:
    w=csv.writer(f);w.writerow(['n','output_order','multiplicity','primitive_label_count','one_primitive_strength','both_primitive_strength','valid_ordered_pairs_per_output','character_sum']);w.writerows(rows)
print('FFT max error',max_fft,'both direct max error',max_direct,'symmetry max error',max_shear,'labels',total)
for n in [2,3,4,5,6,8,9,10,12,16,30]:print(n,[(r[1],r[2],r[4],r[5]) for r in rows if r[0]==n])
# Explicit complex matrix of bracket on normalized antisymmetric pair states.
for n in range(2,8):
    labels=[(a,b) for a in range(n) for b in range(n) if (a,b)!=(0,0)]; D=len(labels); ix={v:i for i,v in enumerate(labels)}; cols=[]; symmetric_err=0
    for i,(a,b) in enumerate(labels):
        for c,d in labels[i+1:]:
            w=((a+c)%n,(b+d)%n); z=np.exp(2j*np.pi*(b*c%n)/n)-np.exp(2j*np.pi*(d*a%n)/n); z2=np.exp(2j*np.pi*(d*a%n)/n)-np.exp(2j*np.pi*(b*c%n)/n); symmetric_err=max(symmetric_err,abs(z+z2)); col=np.zeros(D,complex)
            if w in ix:col[ix[w]]=np.sqrt(2)*z
            cols.append(col)
    C=np.array(cols).T; gram=C@C.conj().T
    err=np.max(np.abs(gram-2*n*n*np.eye(D))); assert err<1e-9
    print('exchange',n,'rank',np.linalg.matrix_rank(gram),'wedge null',D*(D-1)//2-D,'sym null',D*(D+1)//2,'error',err)
# Limit for fixed oriented determinant, using signed sine not modulus
for n in [16,32,64,128,256,1024]:
    q=3; approx=n/np.pi*np.sin(np.pi*q/n);print('continuum',n,approx,abs(approx-q))
# Test the irreducible SU(2) embedding: its adjoint Casimir gives angular multiplets.
# This embedding is a choice, not implied by the recurrence algebra.
def angular_generators(n):
    j=(n-1)/2; m=np.arange(n)-j
    jp=np.zeros((n,n),complex)
    for k in range(n-1):jp[k+1,k]=np.sqrt((j-m[k])*(j+m[k]+1))
    jm=jp.conj().T
    return [(jp+jm)/2,(jp-jm)/(2j),np.diag(m)]
def adjoint_spectrum(J):
    n=len(J[0]); eye=np.eye(n); A=[np.kron(eye,T)-np.kron(T.T,eye) for T in J]; L=sum(T@T for T in A)
    return np.linalg.eigvalsh(L)
max_cas=0
for n in range(1,17):
    x=adjoint_spectrum(angular_generators(n)); target=np.repeat([l*(l+1) for l in range(n)],[2*l+1 for l in range(n)])
    max_cas=max(max_cas,float(np.max(np.abs(x-target))));assert np.allclose(x,target,atol=1e-10,rtol=0)
print('angular Casimir max error',max_cas)
# Reducible 2+1 embedding of SU(2) in a 3x3 space: same n^2, different multiplets.
J=[np.pad(T,((0,1),(0,1))) for T in angular_generators(2)]
print('alternative n=3 embedding',Counter(np.round(adjoint_spectrum(J),8)))
