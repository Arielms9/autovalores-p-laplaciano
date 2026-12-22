"""Estabilidad de los casos más claros al cambiar grado N y cuadratura."""
import sys
from scipy.optimize import brentq
from triangulos import *
casos=[(4.0009,2,0),(0.6052,2,1),(5.6354,4,1),(1.9327,5,3),(2.4466,6,3),(3.9705,7,3)]
N,nq=int(sys.argv[1]),int(sys.argv[2]); T=Tri(N,N+14,nq)
for h0,i,j in casos:
    f=lambda h:T.eig('e',h,i+1)[0][i]-T.eig('o',h,j+1)[0][j]
    h=brentq(f,h0*.998,h0*1.002,xtol=1e-12); lam,th,g=T.G(h,i,j,361)
    E=np.sort(np.r_[T.eig('e',h,12)[0],T.eig('o',h,12)[0]]); k=np.searchsorted(E,lam*(1-1e-6))
    print(f'N={N} nq={nq} h={h:.8f} k={k+1} vecinos/pi2={np.round(E[max(k-1,0):k+3]/np.pi**2,3)} G(e)-min={g[0]-g.min():.5f} max-G(e)={g.max()-g[0]:.5f} G(o)-min={g[-1]-g.min():.5f} max-G(o)={g.max()-g[-1]:.5f}')
