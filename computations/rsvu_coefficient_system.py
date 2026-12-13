"""Weyl commutator channel model. All quantities dimensionless.
Single and ordered pair labels refer to recurrence channels, not independent vectors.
H is a chosen reversible mode-conversion model, not a derived physical Hamiltonian.
"""
import numpy as np
import csv
from pathlib import Path
from scipy.sparse import coo_matrix, bmat, csr_matrix
from scipy.sparse.linalg import expm_multiply

OUT=Path(__file__).resolve().parent

def system(n):
    labels=[(a,b) for a in range(n) for b in range(n) if (a,b)!=(0,0)]
    lookup={p:i for i,p in enumerate(labels)}
    D=len(labels)
    row=[]; col=[]; data=[]
    for i,(a,b) in enumerate(labels):
        for j,(c,d) in enumerate(labels):
            r=((a+c)%n,(b+d)%n)
            if r not in lookup or (b*c-a*d)%n==0: continue
            coeff=np.exp(2j*np.pi*((b*c)%n)/n)-np.exp(2j*np.pi*((d*a)%n)/n)
            row.append(lookup[r]);col.append(i*D+j);data.append(coeff)
    C=coo_matrix((data,(row,col)),shape=(D,D*D)).tocsr()
    gram=(C@C.conj().T).toarray()
    assert np.allclose(gram,2*n*n*np.eye(D),rtol=0,atol=1e-9)
    return labels,C,gram

rows=[]
for n in range(2,17):
    labels,C,gram=system(n);D=len(labels)
    vals=np.linalg.eigvalsh(gram)
    rows.append([n,D,D*D,C.nnz,D*D-C.nnz,D,D*D-D,vals[0],vals[-1],np.max(abs(gram-2*n*n*np.eye(D)))])
with open(OUT/'rsvu_coefficient_channels.csv','w',newline='') as f:
    w=csv.writer(f);w.writerow(['n','single_modes','ordered_pairs','noncommuting_pairs','commuting_pairs','bright_pair_rank','dark_pair_nullity','min_nonzero_interaction_eigenvalue','max_nonzero_interaction_eigenvalue','max_gram_error']);w.writerows(rows)
print('n,D,pairs,noncommuting,commuting,bright,dark,min,max,error')
for r in rows[:7]:print(r)
# Explicit time evolution of a fixed initial pair, using Hermitian block Hamiltonian.
n=3;labels,C,gram=system(n);D=len(labels);lookup={x:i for i,x in enumerate(labels)}
H=bmat([[csr_matrix((D,D)),C],[C.conj().T,csr_matrix((D*D,D*D))]],format='csr')
assert np.allclose(H.toarray(),H.toarray().conj().T)
times=np.linspace(0,2,201)
results=[]
for tag,u,v in [('noncommuting',(1,0),(0,1)),('commuting',(1,0),(2,0))]:
    initial=np.zeros(D+D*D,complex);j=lookup[u]*D+lookup[v];initial[D+j]=1
    evol=expm_multiply(-1j*H,initial,start=times[0],stop=times[-1],num=len(times),endpoint=True)
    single=np.sum(abs(evol[:,:D])**2,axis=1);norm=np.sum(abs(evol)**2,axis=1)
    energy=np.einsum('ij,ij->i',evol.conj(),(H@evol.T).T).real
    K2=np.linalg.norm(C[:,j].toarray())**2
    exact=K2/(2*n*n)*np.sin(np.sqrt(2)*n*times)**2
    print(tag,'K²',K2,'peak',max(single),'max norm drift',max(abs(norm-1)),'max energy drift',max(abs(energy-energy[0])),'max analytic error',max(abs(single-exact)))
    for t,s,p,e in zip(times,single,norm,energy):results.append([tag,t,s,1-s,p,e])
with open(OUT/'rsvu_coefficient_evolution.csv','w',newline='') as f:
    w=csv.writer(f);w.writerow(['initial_pair','dimensionless_time','single_channel_probability','pair_channel_probability','total_norm','hamiltonian_expectation']);w.writerows(results)
