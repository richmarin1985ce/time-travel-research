import csv, math
from collections import Counter
from pathlib import Path
import numpy as np
from sympy import divisors, factorint

def jordan2(d):
    return math.prod(p**(2*k)-p**(2*k-2) for p,k in factorint(d).items())

def analyze(n):
    labels=[(a,b) for a in range(n) for b in range(n)]
    orders=Counter(n//math.gcd(n,a,b) for a,b in labels)
    assert orders=={int(d):jordan2(int(d)) for d in divisors(n)}
    active=0
    for a,b in labels:
        for c,d in labels:
            active += (a*d-b*c)%n!=0
    assert active==n**4-n*sum(math.gcd(n,a,b) for a,b in labels)
    if len(factorint(n))==1 and n in factorint(n) and n>1:
        assert active==(n*n-1)*(n*n-n)
    w=np.exp(2j*np.pi/n)
    Z=np.diag(w**np.arange(n)); X=np.roll(np.eye(n),1,axis=0)
    assert np.allclose(Z@X,w*X@Z)
    W=[np.linalg.matrix_power(X,a)@np.linalg.matrix_power(Z,b) for a,b in labels]
    M=np.array([v.flatten() for v in W]); err=np.max(np.abs(M@M.conj().T/n-np.eye(n*n)))
    assert err<1e-12
    # Check commutator formula for every ordered pair at small n.
    if n<=7:
        for i,(a,b) in enumerate(labels):
            for j,(c,d) in enumerate(labels):
                expected=(w**(b*c)-w**(d*a))*W[((a+c)%n)*n+(b+d)%n]
                assert np.allclose(W[i]@W[j]-W[j]@W[i],expected,atol=1e-12)
    return [n,n*n,n*n-1,2*n*n,orders[n],active,n**4,err]

if __name__=='__main__':
    rows=[analyze(n) for n in range(1,17)]
    path=Path(__file__).with_name('rsvu_prime_phase_results.csv')
    with path.open('w',newline='') as f:
        w=csv.writer(f); w.writerow(['n','operator_dimension','traceless_dimension','doubled_count','full_order_labels','noncommuting_ordered_pairs','all_ordered_pairs','orthogonality_error']); w.writerows(rows)
    for row in rows: print(row)
    print('All tests passed.')
