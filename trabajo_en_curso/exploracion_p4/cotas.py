import numpy as np,sys
from lib import *
from scipy.linalg import null_space
a=np.sqrt(8/3)
M,N=24,16
def run(p,verbose=True):
    over=1 if abs(p-4)<1e-12 else 3
    b=Box(a,1,np.arange(1,M+1),np.arange(1,N+1),over*(2*M+1),over*(2*N+1))
    odd=lambda k:k%2==1
    def sub(fm,fn):
        idx=np.where(b.mask(fm,fn))[0]; Z=np.zeros((b.n,len(idx))); Z[idx,np.arange(len(idx))]=1; return Z
    # reflected branches computed in the full basis (symmetry-restricted minimizations)
    r11,P11=minimize_R(b,p,b.mode(1,1),sub(odd,odd))
    r21,P21=minimize_R(b,p,b.mode(2,1),sub(lambda m:m%4==2,odd))
    r31,P31=minimize_R(b,p,b.mode(3,1),sub(lambda m:m%6==3,odd))
    r12,P12=minimize_R(b,p,b.mode(1,2),sub(odd,lambda n:n%4==2))
    P11,P21,P31,P12=[b.l2n(c) for c in (P11,P21,P31,P12)]
    out=dict(p=p,r11=r11,r21=r21,r31=r31,r12=r12)
    # --- constrained infima (lower bounds for LS levels, Galerkin estimates)
    l1,l2=b.dual(P11,p),b.dual(P21,p)
    def cinf(ells,starts):
        Z=null_space(np.array(ells)); best=(np.inf,None)
        for c0 in starts:
            c0p=Z@(Z.T@c0)
            r,c=minimize_R(b,p,c0p,Z)
            if r<best[0]: best=(r,c)
        return best
    rng=np.random.default_rng(0)
    low=[b.mode(m,n) for (m,n) in [(3,1),(1,2),(2,2),(4,1),(3,2)]]
    mixes=[np.cos(t)*P31+np.sin(t)*P12 for t in np.radians([0,20,35,50,70,90,-35])]
    rnd=[sum(rng.normal()*v for v in low) for _ in range(6)]
    c3,w=cinf([l1,l2],mixes+rnd)          # inf over codim 2: <= lambda_3
    out['c3']=c3; w=b.l2n(w)
    # --- upper bound for lambda_3: sup of R over the sphere of span{P11,P21,w}
    def supS(vecs,ns=20000):
        Q=np.array(vecs).T; k=Q.shape[1]
        S=rng.normal(size=(ns,k)); S/=np.linalg.norm(S,axis=1)[:,None]
        vals=np.array([b.R(Q@s,p) for s in S]); i=np.argsort(vals)[-5:]
        best=0
        for j in i:
            f=lambda s:-b.R(Q@(s/np.linalg.norm(s)),p)
            res=minimize(f,S[j],method='Nelder-Mead',options=dict(xatol=1e-7,fatol=1e-9,maxiter=4000))
            best=max(best,-res.fun)
        return best
    out['UB3']=supS([P11,P21,w],ns=6000)
    # --- lower bound for lambda_4: codim 3, third functional scanned
    best=(-np.inf,None)
    for phi in np.radians(np.arange(0,180,15)):
        v=np.cos(phi)*P31+np.sin(phi)*P12
        l3=b.dual(v,2.0)   # L2 product with v
        r,c=cinf([l1,l2,l3],mixes+rnd)
        if verbose: print(f"   p={p} phi={np.degrees(phi):5.0f}  inf codim3 = {r:10.3f}")
        if r>best[0]: best=(r,phi)
    l3w=b.dual(w,p)
    r,c=cinf([l1,l2,l3w],mixes+rnd)
    if verbose: print(f"   p={p} l3=dual(w)   inf codim3 = {r:10.3f}")
    out['c4']=max(best[0],r); out['phi']=np.degrees(best[1])
    out['UB4']=supS([P11,P21,w,P12],ns=6000)
    return out
if __name__=="__main__":
    for p in [float(x) for x in sys.argv[1:]]:
        o=run(p)
        print({k:(round(v,3) if isinstance(v,float) else v) for k,v in o.items()},flush=True)
