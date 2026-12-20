# x-reduced two-phase problem (rigorous lower bound of nu(strip), anisotropic version e(theta) >= K + theta^4):
#   J = [ int P'^4 + N'^4 + K (P^.8 + N^.8)^5 dx ] / int (P^4+N^4),   int P^4 = int N^4,   x in (0,w)
#   NN: free ends.  DN: P(0) = N(0) = 0.
import numpy as np, sys
from scipy.optimize import minimize
K = 3*np.pi**4/4
def solve(kind, w, n=80, verbose=False):
    h = w/n
    def build(z):
        P = z[:n+1]**2; N = z[n+1:]**2
        if kind == 'DN': P = P.copy(); N = N.copy(); P[0] = 0; N[0] = 0
        return P, N
    wq = np.ones(n+1); wq[0] = wq[-1] = 0.5
    def J(z):
        P, N = build(z)
        mp = (wq*P**4).sum()*h; mn = (wq*N**4).sum()*h
        N = N*(mp/mn)**.25
        en = ((np.diff(P)**4).sum() + (np.diff(N)**4).sum())/h**3 + K*(wq*(P**.8+N**.8)**5).sum()*h
        return en/(2*mp)
    x = np.linspace(0, w, n+1); best = None
    starts = [(np.ones(n+1), np.ones(n+1)), (1+0.5*np.cos(np.pi*x/w), 1-0.5*np.cos(np.pi*x/w)),
              (1+0.9*np.cos(np.pi*x/w), 1-0.9*np.cos(np.pi*x/w)), (np.cos(np.pi*x/w/2)+.01, np.sin(np.pi*x/w/2)+.01),
              (1+0.5*np.cos(2*np.pi*x/w), 1-0.5*np.cos(2*np.pi*x/w))]
    if kind == 'DN':
        s = np.sin(np.pi*x/w/2)
        starts = [(s, s), (s*(1+0.5*np.cos(np.pi*x/w)), s*(1-0.5*np.cos(np.pi*x/w))), (np.sin(np.pi*x/w)+.01, s**3+.01), (s**3+.01, np.sin(np.pi*x/w)+.01),
                  (np.where(x < w/2, np.sin(2*np.pi*x/w), 0)+.01, np.where(x > w/3, np.sin(np.pi*(x-w/3)/(4*w/3)), 0)+.01)]
    for P0, N0 in starts:
        r = minimize(J, np.sqrt(np.abs(np.concatenate([P0, N0]))), method='L-BFGS-B', options=dict(maxiter=3000, maxfun=2*10**6))
        if verbose: print("    ", r.fun/K)
        if best is None or r.fun < best[0]: best = (r.fun, build(r.x))
    return best
if __name__ == "__main__":
    kind = sys.argv[1]
    for w in [float(v) for v in sys.argv[2].split(',')]:
        v, (P, N) = solve(kind, w)
        print(f"{kind} w={w}: inf J / K = {v/K:.4f}   ({v:.1f});  P range [{P.min():.3f},{P.max():.3f}]", flush=True)
