"""Dimensionless Weyl recurrence tests; no physical masses or spacetime geometry assumed."""
from pathlib import Path
import numpy as np
from collections import Counter
import csv
from scipy.sparse import coo_matrix, eye, kron
from itertools import product
OUT=Path(__file__).resolve().parent

def make(n):
    labels=[p for p in product(range(n),repeat=2) if p!=(0,0)]
    D=len(labels); ix={p:i for i,p in enumerate(labels)}
    a,b=np.array(labels).T
    # C^r_{uv}, with u,v indices of the same recurrence state space
    r=[];col=[];val=[]
    z=np.exp(2j*np.pi*np.arange(n)/n)
    for i,(a,b) in enumerate(labels):
        for j,(c,d) in enumerate(labels):
            if (b*c-a*d)%n:
                r.append(ix[((a+c)%n,(b+d)%n)])
                col.append(i*D+j);val.append(z[(b*c)%n]-z[(d*a)%n])
    C=coo_matrix((val,(r,col)),shape=(D,D*D)).tocsr()
    return labels,ix,C

def groups(v,tol=1e-9):
    s=np.sort(v);result=[]
    for x in s:
        if result and abs(x-result[-1][0])<tol: result[-1][1]+=1
        else: result.append([float(x),1])
    return result

rows=[]
for n in range(2,17):
    labels,ix,C=make(n);D=len(labels)
    gram=(C@C.conj().T).toarray(); scale=2*n*n
    err=np.max(abs(gram-scale*np.eye(D)))
    # Phase history operator from two selected elementary translations, as opposed to all translations.
    l=np.array(labels);v=4*(np.sin(np.pi*l[:,0]/n)**2+np.sin(np.pi*l[:,1]/n)**2)
    g=groups(v)
    # Numerically compute restricted operator by summing norm-squared commutator for fixed first operand.
    A=C[:,ix[(1,0)]*D:(ix[(1,0)]+1)*D]; B=C[:,ix[(0,1)]*D:(ix[(0,1)]+1)*D]
    L=(A.conj().T@A+B.conj().T@B).toarray()
    e=np.linalg.eigvalsh(L); le=max(abs(e-np.sort(v)))
    # On adding L as a diagonal single-channel history, each bright pair/single block is 2x2.
    # H=[[L,C],[C^*,0]]. The two branches are (v±sqrt(v²+4*scale))/2.
    plus=(v+np.sqrt(v*v+4*scale))/2
    rows.append([n,D,len(g),min(v),max(v),min(plus),max(plus),err,le])
    if n<=5: print('n',n,'history spectrum',g)
    if n<=4:
        # Three successive operands: compare nested orderings and Jacobi cancellation.
        T=C@kron(C,eye(D),format='csr')
        gram3=(T@T.conj().T).toarray()
        err3=np.max(abs(gram3-scale**2*np.eye(D)))
        # T columns ordered (a,b,c); cycles (b,c,a),(c,a,b)
        inds=np.arange(D**3).reshape(D,D,D)
        J=T+T[:,inds.transpose(2,0,1).ravel()]+T[:,inds.transpose(1,2,0).ravel()]
        jerr=np.max(abs(J.data)) if J.nnz else 0
        print('triple',n,T.shape,'Gram error',err3,'Jacobi error',jerr)
        # direct diagonalization of small augmented block, restricted to n<=3
        if n<=3:
            H=np.block([[L,C.toarray()],[C.conj().T.toarray(),np.zeros((D*D,D*D))]])
            minus=(v-np.sqrt(v*v+4*scale))/2
            expected=np.sort(np.r_[plus,minus,np.zeros(D*D-D)])
            print('augmented eigen error',max(abs(np.linalg.eigvalsh(H)-expected)))
with open(OUT/'rsvu_recursive_dynamics.csv','w',newline='') as f:
    w=csv.writer(f);w.writerow(['n','nonidentity_modes','distinct_history_eigenvalues','history_min','history_max','positive_branch_min','positive_branch_max','gram_error','history_eigen_error']);w.writerows(rows)
print('maximum errors',max(r[-2] for r in rows),max(r[-1] for r in rows))
