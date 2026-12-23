# Newton para el sistema (u,lambda), continuacion en p desde 2; cuarto de dominio
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sl, sys
from scipy.special import beta
gp,gw=np.polynomial.legendre.leggauss(3); gp=(1+gp)/2; gw=gw/2
def setup(xs,ys):
    nx,ny=len(xs),len(ys); hx,hy=np.diff(xs),np.diff(ys)
    ix,iy=[a.ravel() for a in np.meshgrid(np.arange(nx-1),np.arange(ny-1),indexing='ij')]
    nd=lambda i,j:i*ny+j
    E=np.stack([nd(ix,iy),nd(ix+1,iy),nd(ix,iy+1),nd(ix+1,iy+1)],1); HX,HY=hx[ix],hy[iy]; Q=[]
    for a,wa in zip(gp,gw):
        for t,wb in zip(gp,gw):
            s=a; N=np.array([(1-s)*(1-t),s*(1-t),(1-s)*t,s*t])
            Q.append((N,np.array([-(1-t),1-t,-t,t])[None]/HX[:,None],np.array([-(1-s),-s,1-s,s])[None]/HY[:,None],wa*wb*HX*HY))
    return E,Q,np.repeat(xs,ny),np.tile(ys,nx)
def run(xs,ys,ps,dirx,targets):
    E,Q,X,Y=setup(xs,ys); n=len(X); fr=np.where(~((Y==0)|((X==0) if dirx else False)))[0]
    I=np.repeat(E,4,1).ravel();J=np.tile(E,(1,4)).ravel()
    u=np.sin(np.pi*Y)*(np.sin(np.pi*X/(2*xs[-1])) if dirx else 1); lam=np.pi**2*(1+(1/(2*xs[-1])**2 if dirx else 0)); out={}
    def res(u,lam,p,hess=True):
        V=0; r=np.zeros(n); m=np.zeros(n); B=0; e2=1e-10
        for N,dx,dy,w in Q:
            U=u[E]; gx=(dx*U).sum(1); gy=(dy*U).sum(1); G=gx**2+gy**2+e2; a=w*G**((p-2)/2); v=U@N; av=abs(v)+1e-14
            np.add.at(r,E,a[:,None]*(gx[:,None]*dx+gy[:,None]*dy)); np.add.at(m,E,(w*av**(p-2)*v)[:,None]*N[None]); B+=np.sum(w*av**p)
            if hess:
                d=gx[:,None]*dx+gy[:,None]*dy
                V=V+a[:,None,None]*(dx[:,:,None]*dx[:,None,:]+dy[:,:,None]*dy[:,None,:])+((p-2)*a/G)[:,None,None]*d[:,:,None]*d[:,None,:]-(lam*(p-1)*w*av**(p-2))[:,None,None]*N[None,:,None]*N[None,None,:]
        return r-lam*m,m,B,V
    for p in ps:
        _,_,B,_=res(u,lam,p,False); u=u/B**(1/p)
        for k in range(60):
            r,m,B,V=res(u,lam,p); H=sp.csr_matrix((V.ravel(),(I,J)),shape=(n,n))[fr][:,fr].tocsc()
            nr=np.linalg.norm(r[fr]); 
            if nr<1e-11*lam and abs(B-1)<1e-11: break
            s=sl.spsolve(H,np.stack([-r[fr],m[fr]],1)); a,b=s[:,0],s[:,1]
            dl=((1-B)/p-m[fr]@a)/(m[fr]@b); du=a+dl*b; th=1
            while th>1e-3:
                un=u.copy(); un[fr]+=th*du; r2,_,B2,_=res(un,lam+th*dl,p,False)
                if np.linalg.norm(r2[fr])+lam*abs(B2-1)<(1-.1*th)*(nr+lam*abs(B-1)): break
                th/=2
            u=un; lam=lam+th*dl
        # cociente
        A=B=0
        for N,dx,dy,w in Q:
            U=u[E]; A+=np.sum(w*((dx*U).sum(1)**2+(dy*U).sum(1)**2)**(p/2)); B+=np.sum(w*abs(U@N)**p)
        if any(abs(p-t)<1e-9 for t in targets): out[round(p,4)]=(A/B,nr/lam,u.min())
    return out
sgn,L=sys.argv[1],float(sys.argv[2]); T=[3,4,6] if sgn=='+' else [1.75,1.6]
ps=np.arange(2,6.01,.25) if sgn=='+' else np.arange(2,1.59,-.05)
t=np.linspace(0,1,37); ys=.5*(1-(1-t)**2); ys[-1]=.5
a=run(np.array([0,1.]),ys,ps,False,T); s=np.linspace(0,1,49); b=run(L/2*s**1.7,ys,ps,True,T)
for p in T:
    pp=2*np.pi/(p*np.sin(np.pi/p)); c=(2/p)*pp**(p-2)*beta(3/p,2-3/p)/beta(1+1/p,1-1/p)
    k=round(p,4); print(f'p={p} L={L:.0f} lam_inf={a[k][0]:.5f} exacto={(p-1)*pp**p:.5f} | dif*L^2/pi^2={(b[k][0]-a[k][0])*L*L/np.pi**2:.4f} prediccion={c:.4f} residuo={b[k][1]:.0e}',flush=True)
