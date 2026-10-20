import numpy as np
def gl(a,b,panels,q=6):
    x,w=np.polynomial.legendre.leggauss(q)
    e=np.linspace(a,b,panels+1); X=[];W=[]
    for i in range(panels):
        h=(e[i+1]-e[i])/2; X.append(e[i]+h*(x+1)); W.append(h*w)
    return np.concatenate(X),np.concatenate(W)
def slog(s2):  # s2 * ln(sqrt(s2)) = 0.5 s2 ln s2
    out=np.zeros_like(s2); m=s2>0; out[m]=0.5*s2[m]*np.log(s2[m]); return out
def G_rect(a,modes,coef,N=600):
    """u = sum c_i sin(j pi x/a) sin(k pi y) on (0,a)x(0,1)"""
    x,wx=gl(0,a,N); y,wy=gl(0,1,N)
    X,Y=np.meshgrid(x,y,indexing='ij'); W=np.outer(wx,wy)
    u=np.zeros_like(X); ux=np.zeros_like(X); uy=np.zeros_like(X)
    for (j,k),c in zip(modes,coef):
        sx,cx=np.sin(j*np.pi*X/a),np.cos(j*np.pi*X/a); sy,cy=np.sin(k*np.pi*Y),np.cos(k*np.pi*Y)
        u+=c*sx*sy; ux+=c*(j*np.pi/a)*cx*sy; uy+=c*k*np.pi*sx*cy
    g2=ux**2+uy**2
    I2=(W*u**2).sum(); R=(W*g2).sum()/I2
    G=((W*slog(g2)).sum()-R*(W*slog(u**2)).sum())/I2
    return R,G
if __name__=="__main__" and False:
    # Bobkov check: half-square (0,1/2)x(0,1): eigenfunction sin(2pi x) sin(pi y) on unit square
    for N in [200,400,800]:
        print(N, G_rect(1,[(2,1)],[1],N), G_rect(1,[(2,1),(1,2)],[1,-1],N))

# ---- refinamiento de los casos A y B ----
import numpy as np
from scipy.optimize import minimize_scalar
cases={'A (p>2): a^2=8/3':(np.sqrt(8/3),[(1,2),(3,1)],'min'),
       'B (p<2): a^2=7/5':(np.sqrt(7/5),[(3,3),(4,2)],'max')}
for name,(a,modes,kind) in cases.items():
    for N in [150,300,600]:
        f=lambda t: G_rect(a,modes,[np.cos(t),np.sin(t)],N)[1]
        g0,g1=f(0),f(np.pi/2)
        sgn=1 if kind=='min' else -1
        r=minimize_scalar(lambda t: sgn*f(t),bounds=(0.05,np.pi/2-0.05),method='bounded',options={'xatol':1e-5})
        print(name,N,'G(v1)=%.5f G(v2)=%.5f ext=%.5f at t=%.5f'%(g0,g1,f(r.x),r.x))
