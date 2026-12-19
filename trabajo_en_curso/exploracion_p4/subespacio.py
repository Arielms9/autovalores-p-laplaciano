import numpy as np,sys
from lib import *
a=np.sqrt(8/3)
def fib_sphere(n):
    i=np.arange(n)+.5; ph=np.arccos(1-i/n); th=np.pi*(1+5**.5)*i   # hemisphere (R is even)
    return np.c_[np.cos(th)*np.sin(ph),np.sin(th)*np.sin(ph),np.cos(ph)]
def optimize(p,M=12,N=8,ns=400,beta0=40,seed=0,Q0=None,iters=3,pen=20.0):
    over=1 if abs(p-4)<1e-12 else 3
    b=Box(a,1,np.arange(1,M+1),np.arange(1,N+1),over*(2*M+1),over*(2*N+1))
    S=fib_sphere(ns)
    def allR(Q,grad=True):
        C=(S@Q.T).reshape(ns,M,N)
        u=np.einsum('im,smn,jn->sij',b.A,C,b.B,optimize=True)
        ux=np.einsum('im,smn,jn->sij',b.Ax,C,b.B,optimize=True)
        uy=np.einsum('im,smn,jn->sij',b.A,C,b.By,optimize=True)
        g=ux*ux+uy*uy
        num=b.w*np.sum(g**(p/2),axis=(1,2)); den=b.w*np.sum(np.abs(u)**p,axis=(1,2)); r=num/den
        if not grad: return r
        gp=g**(p/2-1)
        dn=p*b.w*(np.einsum('im,sij,jn->smn',b.Ax,gp*ux,b.B,optimize=True)+np.einsum('im,sij,jn->smn',b.A,gp*uy,b.By,optimize=True))
        dd=p*b.w*np.einsum('im,sij,jn->smn',b.A,np.abs(u)**(p-2)*u,b.B,optimize=True)
        G=((dn-r[:,None,None]*dd)/den[:,None,None]).reshape(ns,-1)
        return r,G
    if Q0 is None:
        Q0=np.zeros((b.n,3)); Q0[:,0]=b.mode(1,1); Q0[:,1]=b.mode(2,1)
        Q0[:,2]=np.cos(np.radians(33))*b.mode(3,1)+np.sin(np.radians(33))*b.mode(1,2)
        rng=np.random.default_rng(seed); Q0+=0.02*rng.normal(size=Q0.shape)*(seed>0)
    Q,_=np.linalg.qr(Q0); beta=beta0
    for it in range(iters):
        def f(q):
            Qm=q.reshape(b.n,3); r,G=allR(Qm); lr=np.log(r); m=lr.max()
            wts=np.exp(beta*(lr-m)); Z=wts.sum(); val=m+np.log(Z/ns)/beta
            wts/=Z
            grad=np.einsum('s,sd,sk->dk',wts/r,G,S)
            E=Qm.T@Qm-np.eye(3)            # keep the columns orthonormal, so that the samples cover the sphere of the span
            return val+pen*np.sum(E*E),(grad+4*pen*Qm@E).ravel()
        res=minimize(f,Q.ravel(),jac=True,method='L-BFGS-B',options=dict(maxiter=600,maxcor=30))
        Q=res.x.reshape(b.n,3); Q,_=np.linalg.qr(Q)
        r=allR(Q,False); print(f"  p={p} M={M} N={N} beta={beta}: sampled max R = {r.max():.3f}",flush=True)
        beta*=3
    # verification with a much denser sample and local polishing
    S2=fib_sphere(40000); vals=np.array([b.R(Q@s,p) for s in S2]); i=np.argsort(vals)[-6:]; best=vals.max()
    for j in i:
        res=minimize(lambda s:-b.R(Q@(s/np.linalg.norm(s)),p),S2[j],method='Nelder-Mead',options=dict(xatol=1e-8,fatol=1e-10,maxiter=3000))
        best=max(best,-res.fun)
    return best,Q,b
if __name__=="__main__":
    for p in [float(x) for x in sys.argv[1:]]:
        ub,Q,b=optimize(p)
        np.save(f"Q_{p}.npy",Q)
        print(f"p={p}: upper bound for lambda_3 from an optimized 3-dim subspace: {ub:.3f}",flush=True)
