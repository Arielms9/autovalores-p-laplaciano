# Referee B: heuristic two-mode (Galerkin) picture near the square, to see how
# "two branches for |p-2| << gap" (draft) and "a third, lower branch for p>2 fixed, a close to 1" (Bobkov) coexist.
# F(theta) = R_p(cos(theta) v1 + sin(theta) v2), v1 = mode (2,1), v2 = mode (1,2) in R_a = (0,a)x(0,1).
import numpy as np
from numpy.polynomial.legendre import leggauss

def setup(a, npts=48, P=6):
    g, w = leggauss(npts)
    def comp(L):
        e = np.linspace(0, L, P+1)
        x = np.concatenate([(e[i]+e[i+1])/2+(e[i+1]-e[i])/2*g for i in range(P)])
        ww = np.concatenate([(e[i+1]-e[i])/2*w for i in range(P)])
        return x, ww
    x, wx = comp(a); y, wy = comp(1.0)
    X, Y = np.meshgrid(x, y, indexing='ij'); W = np.outer(wx, wy)
    c = 2/np.sqrt(a)
    def mode(j, k):
        u = c*np.sin(j*np.pi*X/a)*np.sin(k*np.pi*Y)
        ux = c*j*np.pi/a*np.cos(j*np.pi*X/a)*np.sin(k*np.pi*Y)
        uy = c*k*np.pi*np.sin(j*np.pi*X/a)*np.cos(k*np.pi*Y)
        return u, ux, uy
    return W, mode(2, 1), mode(1, 2)

def F(theta, p, W, m1, m2):
    ct, st = np.cos(theta), np.sin(theta)
    u = ct*m1[0]+st*m2[0]; ux = ct*m1[1]+st*m2[1]; uy = ct*m1[2]+st*m2[2]
    return np.sum(W*(ux*ux+uy*uy)**(p/2))/np.sum(W*np.abs(u)**p)

for a in (1.02, 1.05):
    W, m1, m2 = setup(a)
    gap = np.pi**2*3*(1-1/a**2)
    print(f"a={a}: gap lambda(1,2)-lambda(2,1) = {gap:.4f}")
    th = np.linspace(0, np.pi, 2001)
    for p in (1.6, 1.8, 1.95, 2.02, 2.05, 2.1, 2.2, 2.4, 2.8):
        v = np.array([F(t, p, W, m1, m2) for t in th])
        d = np.diff(v)
        # count sign changes of the derivative on [0,pi) (theta and theta+pi give the same function up to sign)
        s = np.sign(d); s = s[s != 0]
        ncrit = int(np.sum(s[1:] != s[:-1])) + (1 if s[0] != s[-1] else 0)
        imin = np.argmin(v)
        print(f"  p={p}: #critical points of F on [0,pi) = {ncrit}; argmin theta = {th[imin]:.3f}; F(0)={v[0]:.4f} (mode (2,1)), min F={v[imin]:.4f}, F(pi/2)={v[1000]:.4f}")
