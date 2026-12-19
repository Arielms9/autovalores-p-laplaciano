import numpy as np,sys
from lib import *
from scipy.linalg import null_space
a=np.sqrt(8/3); p=4.0
def c4(M,N,nrand=16,seed=1):
    b=Box(a,1,np.arange(1,M+1),np.arange(1,N+1),2*M+1,2*N+1)
    odd=lambda k:k%2==1
    def sub(fm,fn):
        idx=np.where(b.mask(fm,fn))[0]; Z=np.zeros((b.n,len(idx))); Z[idx,np.arange(len(idx))]=1; return Z
    _,P11=minimize_R(b,p,b.mode(1,1),sub(odd,odd))
    _,P21=minimize_R(b,p,b.mode(2,1),sub(lambda m:m%4==2,odd))
    r31,P31=minimize_R(b,p,b.mode(3,1),sub(lambda m:m%6==3,odd))
    r12,P12=minimize_R(b,p,b.mode(1,2),sub(odd,lambda n:n%4==2))
    ells=[b.dual(P11,p),b.dual(P21,p),b.dual(b.l2n(P31),2.0)]
    Z=null_space(np.array(ells)); rng=np.random.default_rng(seed)
    low=[b.mode(m,n) for (m,n) in [(1,1),(2,1),(3,1),(1,2),(2,2),(4,1),(3,2),(4,2),(1,3),(5,1)]]
    starts=[P12,b.mode(1,2),b.mode(2,2),b.mode(3,2),b.mode(4,1)]+[sum(rng.normal()*v for v in low) for _ in range(nrand)]
    vals=[]
    for c0 in starts:
        r,c=minimize_R(b,p,Z@(Z.T@c0),Z); vals.append(r)
    vals=np.array(vals)
    print(f"M={M} N={N}: r31={r31:.2f} r12={r12:.2f}  constrained minima found: min={vals.min():.3f}, distinct={np.unique(np.round(vals,1))[:8]}",flush=True)
for M,N in [(12,8),(18,12),(24,16),(32,22)]: c4(M,N)
