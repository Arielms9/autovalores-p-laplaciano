import numpy as np
from lib import *
a=np.sqrt(8/3)
# G on the circle of V=span{e31,e12} at p=2, and two-mode F_p(theta)
b=Box(a,1,[1,2,3],[1,2],400,300)
e31=b.l2n(b.mode(3,1)); e12=b.l2n(b.mode(1,2))
def G(c):
    u,ux,uy=b.fields(c); g=ux*ux+uy*uy
    lam=b.w*g.sum()/(b.w*(u*u).sum())
    return (b.w*np.sum(0.5*g*np.log(g+1e-300))-lam*b.w*np.sum(u*u*np.log(np.abs(u)+1e-300)))/(b.w*(u*u).sum())
th=np.linspace(0,np.pi/2,19)
print("theta/deg   G(theta)   F_4(theta) [two-mode Rayleigh quotient at p=4]")
for t in th:
    c=np.cos(t)*e31+np.sin(t)*e12
    print(f"{np.degrees(t):6.1f} {G(c):10.4f} {b.R(c,4.0):10.2f}")
