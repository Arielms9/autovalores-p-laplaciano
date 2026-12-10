import numpy as np, sys
from fractions import Fraction
def gl(a,b,panels,q=6):
    x,w=np.polynomial.legendre.leggauss(q)
    e=np.linspace(a,b,panels+1); h=(e[1:]-e[:-1])/2
    X=(e[:-1,None]+h[:,None]*(x[None,:]+1)).ravel(); W=(h[:,None]*w[None,:]).ravel()
    return X,W
def slog(s2):
    out=np.zeros_like(s2); m=s2>0; out[m]=0.5*s2[m]*np.log(s2[m]); return out
def Gcurve(a,modes,thetas,N):
    x,wx=gl(0,a,N); y,wy=gl(0,1,N)
    X,Y=np.meshgrid(x,y,indexing='ij'); W=np.outer(wx,wy)
    f=[]
    for (j,k) in modes:
        sx,cx=np.sin(j*np.pi*X/a),np.cos(j*np.pi*X/a); sy,cy=np.sin(k*np.pi*Y),np.cos(k*np.pi*Y)
        f.append((sx*sy,(j*np.pi/a)*cx*sy,k*np.pi*sx*cy))
    out=[]
    for t in thetas:
        c,s=np.cos(t),np.sin(t)
        u=c*f[0][0]+s*f[1][0]; ux=c*f[0][1]+s*f[1][1]; uy=c*f[0][2]+s*f[1][2]
        g2=ux**2+uy**2; I2=(W*u*u).sum(); R=(W*g2).sum()/I2
        out.append(((W*slog(g2)).sum()-R*(W*slog(u*u)).sum())/I2)
    return np.array(out)
J=int(sys.argv[1]); 
cases={}
for j in range(1,J+1):
  for k in range(1,J+1):
    for j2 in range(j+1,J+1):
      for k2 in range(1,k):
        a2=Fraction(j2*j2-j*j,k*k-k2*k2)
        if 1<=a2<=6:
            lam=Fraction(j*j)/a2+k*k
            cases.setdefault((a2,lam),set()).update({(j,k),(j2,k2)})
def mult(a2,lam):
    # all modes with j^2/a2+k^2=lam
    r=[]; j=1
    while Fraction(j*j)/a2<lam:
        k2=lam-Fraction(j*j)/a2
        k=int(round(float(k2)**0.5))
        if k>=1 and Fraction(k*k)==k2: r.append((j,k))
        j+=1
    return r
thetas=np.linspace(0,np.pi,73)[:-1]
res=[]
for (a2,lam),ms in sorted(cases.items()):
    allm=mult(a2,lam)
    if len(allm)!=2: continue
    modes=sorted(allm)
    a=float(a2)**0.5
    N=14*max(max(m) for m in modes)
    g=Gcurve(a,modes,thetas,N)
    g1,g2=g[0],g[36]
    scale=float(lam)*np.pi**2
    lo=(min(g1,g2)-g.min())/scale; hi=(g.max()-max(g1,g2))/scale; d=abs(g1-g2)/scale
    res.append((a2,lam,modes,d,lo,hi))
    print(f"a2={str(a2):>6} lam/pi2={str(lam):>8} modes={modes} |G1-G2|/lam={d:.4f} min-gap/lam={lo:.4f} max-gap/lam={hi:.4f}",flush=True)
tol=2e-3
n=len(res); A=sum(1 for r in res if r[3]>tol and r[4]>tol); B=sum(1 for r in res if r[3]>tol and r[5]>tol)
AB=sum(1 for r in res if r[3]>tol and r[4]>tol and r[5]>tol)
print(f"TOTAL double eigenvalues: {n}; (a)&(b+): {A}; (a)&(b-): {B}; both: {AB}; either: {A+B-AB}")
from collections import defaultdict
byidx=defaultdict(lambda:[0,0,0]); bya=defaultdict(lambda:[0,0,0])
for (a2,lam,modes,d,lo,hi) in res:
    mx=max(max(m) for m in modes)
    p=(d>tol and lo>tol); q=(d>tol and hi>tol)
    byidx[mx][0]+=1; byidx[mx][1]+=p; byidx[mx][2]+=q
    bya[a2][0]+=1; bya[a2][1]+=p; bya[a2][2]+=q
print("por indice maximo: (casos, b+, b-)",dict(sorted(byidx.items())))
na=len(bya); nap=sum(1 for v in bya.values() if v[1]>0); nam=sum(1 for v in bya.values() if v[2]>0); nboth=sum(1 for v in bya.values() if v[1]>0 and v[2]>0)
print(f"valores de a2 distintos: {na}; con algun caso b+: {nap}; con algun caso b-: {nam}; con ambos: {nboth}")
print("a2 con ambos:",[str(k) for k,v in sorted(bya.items()) if v[1]>0 and v[2]>0])
