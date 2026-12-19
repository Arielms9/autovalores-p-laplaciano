import numpy as np
from scipy.optimize import minimize
PI=np.pi
class Box:
    """Galerkin sine basis on (0,Lx)x(0,Ly); midpoint quadrature."""
    def __init__(s,Lx,Ly,ms,ns,Nx,Ny):
        s.Lx,s.Ly=Lx,Ly; s.ms=np.asarray(ms,float); s.ns=np.asarray(ns,float)
        x=(np.arange(Nx)+.5)*Lx/Nx; y=(np.arange(Ny)+.5)*Ly/Ny
        kx=s.ms*PI/Lx; ky=s.ns*PI/Ly
        s.A=np.sin(np.outer(x,kx)); s.Ax=np.cos(np.outer(x,kx))*kx
        s.B=np.sin(np.outer(y,ky)); s.By=np.cos(np.outer(y,ky))*ky
        s.w=Lx*Ly/(Nx*Ny); s.shape=(len(ms),len(ns)); s.n=len(ms)*len(ns)
    def fields(s,c):
        C=c.reshape(s.shape)
        return s.A@C@s.B.T, s.Ax@C@s.B.T, s.A@C@s.By.T
    def R(s,c,p,grad=False):
        u,ux,uy=s.fields(c)
        g=ux*ux+uy*uy
        num=s.w*np.sum(g**(p/2)); den=s.w*np.sum(np.abs(u)**p)
        r=num/den
        if not grad: return r
        gp=np.where(g>0,g,1.0)**(p/2-1)*(g>0)
        dn=p*s.w*(s.Ax.T@(gp*ux)@s.B+s.A.T@(gp*uy)@s.By)
        dd=p*s.w*(s.A.T@(np.abs(u)**(p-2)*u)@s.B)
        return r,((dn-r*dd)/den).ravel()
    def dual(s,c,p):
        """vector of the functional v -> int |u|^{p-2}u v"""
        u,_,_=s.fields(c)
        return (s.w*(s.A.T@(np.abs(u)**(p-2)*u)@s.B)).ravel()
    def mask(s,fm,fn):
        return np.outer([fm(int(m)) for m in s.ms],[fn(int(n)) for n in s.ns]).astype(bool).ravel()
    def mode(s,m,n):
        c=np.zeros(s.shape); c[list(s.ms).index(m),list(s.ns).index(n)]=1; return c.ravel()
    def l2n(s,c): return c/np.sqrt(np.sum(c*c)*s.Lx*s.Ly/4)

def minimize_R(box,p,c0,Z=None,tol=1e-13,maxiter=4000):
    """minimize R_p over c = Z z (Z: columns span the admissible subspace)"""
    if Z is None: Z=np.eye(box.n)
    z0=np.linalg.lstsq(Z,c0,rcond=None)[0]
    def f(z):
        c=Z@z; r,g=box.R(c,p,True); return np.log(r),(Z.T@g)/r
    res=minimize(f,z0/np.linalg.norm(z0),jac=True,method='L-BFGS-B',options=dict(maxiter=maxiter,ftol=tol,gtol=1e-10,maxcor=30))
    c=Z@res.x
    return box.R(c,p),c

def lam1_cell(Lx,Ly,p,K=14,over=4):
    """first eigenvalue of the box (0,Lx)x(0,Ly): odd modes only"""
    ms=np.arange(1,2*K,2)
    Nq=over*2*K
    b=Box(Lx,Ly,ms,ms,Nq,Nq)
    r,c=minimize_R(b,p,b.mode(1,1))
    return r
