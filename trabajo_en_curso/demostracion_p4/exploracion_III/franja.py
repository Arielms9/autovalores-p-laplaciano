# nu(strip) = inf { int |grad v|^4 / int v^4 : int |v|^3 v = 0 }  on (0,w) x (0,1), Dirichlet on y = 0, 1,
# lateral sides: 'NN' (Neumann both), 'DN' (Dirichlet at x=0, Neumann at x=w).  Floating point exploration.
import numpy as np, sys
from scipy.optimize import minimize
class Strip:
    def __init__(s, w, kind, M, N, nx=None, ny=None):
        nx = nx or 4*M+8; ny = ny or 4*N+8
        x = (np.arange(nx)+0.5)*w/nx; y = (np.arange(ny)+0.5)/ny
        if kind == 'NN':
            k = np.arange(0, M)*np.pi/w; Bx = np.cos(np.outer(x, k)); dBx = -k*np.sin(np.outer(x, k))
        else:
            k = (np.arange(1, M+1)-0.5)*np.pi/w; Bx = np.sin(np.outer(x, k)); dBx = k*np.cos(np.outer(x, k))
        l = np.arange(1, N+1)*np.pi; By = np.sin(np.outer(y, l)); dBy = l*np.cos(np.outer(y, l))
        s.Bx, s.dBx, s.By, s.dBy, s.M, s.N, s.wq = Bx, dBx, By, dBy, M, N, w/nx/ny
        s.x, s.y = x, y
    def f(s, c):
        C = c.reshape(s.M, s.N)
        u = s.Bx@C@s.By.T; ux = s.dBx@C@s.By.T; uy = s.Bx@C@s.dBy.T
        g2 = ux*ux+uy*uy
        Nn = (g2*g2).sum()*s.wq; D = (u**4).sum()*s.wq; H = (np.abs(u)**3*u).sum()*s.wq
        dN = 4*(s.dBx.T@(g2*ux)@s.By + s.Bx.T@(g2*uy)@s.dBy)*s.wq
        dD = 4*(s.Bx.T@(u**3)@s.By)*s.wq; dH = 4*(s.Bx.T@(np.abs(u)**3)@s.By)*s.wq
        return Nn, D, H, dN.ravel(), dD.ravel(), dH.ravel(), u
def solve(S, c0, verbose=False):
    lam, rho = 0.0, 50.0; c = c0.copy()
    for outer in range(14):
        def obj(c):
            Nn, D, H, dN, dD, dH, _ = S.f(c)
            h = H/D; dh = dH/D - H*dD/D**2
            return np.log(Nn/D) + lam*h + rho/2*h*h, dN/Nn - dD/D + (lam + rho*h)*dh
        r = minimize(obj, c, jac=True, method='L-BFGS-B', options=dict(maxiter=3000, maxcor=30))
        c = r.x/np.abs(r.x).max()
        Nn, D, H, *_ = S.f(c); h = H/D
        lam += rho*h
        if abs(h) < 1e-9: break
        rho *= 2
    return Nn/D, h, c
def run(w, kind, M, N, nrand=6, seed=0):
    S = Strip(w, kind, M, N); rng = np.random.default_rng(seed); res = []
    starts = []
    c = np.zeros((M, N)); c[0, 1] = 1; starts.append(('corte horizontal', c))
    c = np.zeros((M, N)); c[1 if kind == 'NN' else 1, 0] = 1; starts.append(('corte vertical', c))
    c = np.zeros((M, N)); c[1, 0] = 1; c[0, 1] = 0.7; starts.append(('mixto', c))
    for i in range(nrand):
        c = rng.normal(size=(M, N))/(1+np.arange(M)[:, None]+np.arange(N)[None, :])**2; starts.append((f'azar{i}', c))
    for name, c in starts:
        R, h, cc = solve(S, c.ravel())
        res.append((R, name, h)); print(f"   {name:18s} R = {R:9.3f}   h = {h:.1e}", flush=True)
    return min(res)
if __name__ == "__main__":
    a = np.sqrt(8/3); K = 3*np.pi**4/4
    print("16K =", 16*K, "  objetivo > mu31 ~ 1010.5")
    for w in [float(x) for x in sys.argv[1].split(',')]:
        l = (a-w)/2
        for (M, N) in [(8, 10), (12, 14)]:
            print(f"franja central w={w:.4f}  base {M}x{N}"); print("  min:", run(w, 'NN', M, N)[:2])
            print(f"franja lateral l={l:.4f}  base {M}x{N}"); print("  min:", run(l, 'DN', M, N)[:2])
