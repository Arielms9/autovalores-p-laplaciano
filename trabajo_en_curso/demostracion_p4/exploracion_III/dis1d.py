# 1D relaxed two-phase problem obtained by slicing (rigorous lower bound of nu(strip), anisotropic):
#  Dt = inf  int g+'^4 + int g-'^4 + int c(g+^4, g-^4),  g+- >= 0 in W_0^{1,4}(0,1), int g+-^4 = 1
#  central strip (NN): c(A,B) = Q[(A^.2+B^.2)^5 - A - B],  Q = K/(2w)^4
#  lateral strip (DN): c(A,B) = (K/l^4) min[(A^.2 2^-.8 + B^.2)^5, (A^.2 + B^.2 2^-.8)^5]
import numpy as np, sys
from scipy.optimize import minimize
K = 3*np.pi**4/4; kap = 2**-.8
def solve(kind, width, n=160, seeds=2):
    h = 1.0/n; best = None
    def E(z):
        zp, zm = z[:n-1], z[n-1:]
        gp = np.concatenate([[0], zp**2, [0]]); gm = np.concatenate([[0], zm**2, [0]])
        out = 0.0; grads = []
        dp, dm = np.diff(gp), np.diff(gm)
        Np, Nm = (dp**4).sum()/h**3, (dm**4).sum()/h**3
        Dp, Dm = (gp**4).sum()*h, (gm**4).sum()*h
        A = gp**4/Dp; B = gm**4/Dm
        a = np.maximum(A, 1e-200)**.2; b = np.maximum(B, 1e-200)**.2
        if kind == 'NN':
            Q = K/(2*width)**4
            c = Q*((a+b)**5 - a**5 - b**5); cA = Q*(((a+b)/a)**4 - 1); cB = Q*(((a+b)/b)**4 - 1)
        else:
            Q = K/width**4
            c1 = (a*kap+b)**5; c2 = (a+b*kap)**5; first = c1 <= c2
            c = Q*np.where(first, c1, c2)
            cA = Q*np.where(first, (a*kap+b)**4*kap, (a+b*kap)**4)/a**4
            cB = Q*np.where(first, (a*kap+b)**4, (a+b*kap)**4*kap)/b**4
        cA = np.where(A > 1e-150, cA, 0.0); cB = np.where(B > 1e-150, cB, 0.0)
        val = Np/Dp + Nm/Dm + c.sum()*h
        def g_of(g, d, Nn, D, cX, X):
            dN = np.zeros(n+1); dN[1:] += 4*d**3/h**3; dN[:-1] -= 4*d**3/h**3
            dD = 4*g**3*h
            return dN/D - Nn/D**2*dD + h*(cX*4*g**3/D - (cX*X).sum()*dD/D)
        Gp = g_of(gp, dp, Np, Dp, cA, A)[1:-1]*2*zp; Gm = g_of(gm, dm, Nm, Dm, cB, B)[1:-1]*2*zm
        return val, np.concatenate([Gp, Gm])
    y = np.linspace(0, 1, n+1)[1:-1]
    starts = []
    for d in (0.0, 0.03, 0.08, 0.15, 0.3):
        gp = np.where(y < 0.5+d, np.sin(np.pi*y/(0.5+d)), 0); starts.append((gp, gp[::-1].copy()))
    starts.append((np.sin(np.pi*y), np.sin(np.pi*y)))
    for t in (0.35, 0.42):
        gp = np.where(y < t+0.05, np.sin(np.pi*y/(t+0.05)), 0); gm = np.where(y > t-0.05, np.sin(np.pi*(1-y)/(1-t+0.05)), 0); starts.append((gp, gm))
    rng = np.random.default_rng(0)
    for s in range(seeds):
        starts.append((np.abs(np.sin(np.pi*y)*(1+0.5*rng.normal(size=n-1))), np.abs(np.sin(np.pi*y)*(1+0.5*rng.normal(size=n-1)))))
    for gp, gm in starts:
        z0 = np.sqrt(np.concatenate([gp, gm])+1e-3)
        r = minimize(E, z0, jac=True, method='L-BFGS-B', options=dict(maxiter=40000, maxfun=10**6, ftol=1e-14, gtol=1e-10))
        if best is None or r.fun < best[0]: best = (r.fun, r.x)
    return best[0], best[1]
if __name__ == "__main__":
    a = np.sqrt(8/3)
    # gradient check
    z = np.random.default_rng(1).random(2*39)+0.2
    for kind in ('NN', 'DN'):
        import scipy.optimize as so
        f = lambda z: 0
    print("need (value/2)/K > 13.83")
    for w in [float(x) for x in sys.argv[1].split(',')]:
        l = (a-w)/2
        vc, _ = solve('NN', w); vl, _ = solve('DN', l)
        print(f"w={w:.3f}: central Dt/2 = {vc/2/K:.3f} K = {vc/2:.1f}    l={l:.4f}: lateral Dt/2 = {vl/2/K:.3f} K = {vl/2:.1f}", flush=True)
