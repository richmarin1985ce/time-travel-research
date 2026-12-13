"""Primitive recurrence restrictions and exact Mobius-sum test."""
import numpy as np
from math import gcd
from itertools import product
from pathlib import Path
from sympy import divisors, mobius
import csv
OUT=Path(__file__).resolve().parent
rows=[]
for n in range(2,33):
    labels=np.array([u for u in product(range(n),repeat=2) if u!=(0,0)])
    g=np.gcd(np.gcd(labels[:,0],labels[:,1]),n)
    prim=labels[g==1];a,b=labels.T;c,d=prim.T
    L=(4*np.sin(np.pi*(b[:,None]*c-a[:,None]*d)/n)**2).sum(axis=1)
    J=len(prim)
    exact=np.array([2*(J-sum(int(mobius(n//s))*s*s for s in divisors(int(k)))) for k in g])
    assert np.allclose(L,exact,atol=1e-8,rtol=0)
    # Restrict BOTH operands to primitive; examine each output via convolution modulo n.
    pp=np.zeros((n,n),bool);pp[prim[:,0],prim[:,1]]=True
    for k in sorted(set(g)):
        idx=np.where(g==k)[0];gram=[]
        for i in idx:
            r,s=labels[i];other=(np.array([r,s])-prim)%n
            valid=pp[other[:,0],other[:,1]]
            gram.append(np.sum(4*np.sin(np.pi*(prim[valid,1]*r-prim[valid,0]*s)/n)**2))
        assert max(gram)-min(gram)<1e-8
        rows.append([n,n//int(k),len(idx),J,int(exact[idx[0]]),round(gram[0],9),max(abs(L-exact))])
    if n<=12: print(n,[(r[1],r[2],r[4],r[5]) for r in rows if r[0]==n])
with open(OUT/'rsvu_primitive_interactions.csv','w',newline='') as f:
    w=csv.writer(f);w.writerow(['n','recurrence_order','multiplicity','primitive_count','one_operand_primitive_strength','both_operands_primitive_strength','max_mobius_error']);w.writerows(rows)
print('maximum error',max(r[-1] for r in rows))
