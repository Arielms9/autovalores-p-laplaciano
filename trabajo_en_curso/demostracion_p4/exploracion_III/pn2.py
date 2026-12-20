# x-reduced two-phase problem keeping the cross term through e(theta) >= K + c2 theta^2 + theta^4 (c2 ~ 5.5, numerical):
#  J = int [ K(P^4/a^4 + N^4/(1-a)^4) + c2 (P^2 P'^2/a^2 + N^2 N'^2/(1-a)^2) + P'^4 + N'^4 ] dx / int (P^4+N^4),  int P^4 = int N^4
import numpy as np, sys
from scipy.optimize import minimize
K = 3*np.pi**4/4
def solve(kind, w, c2, n=48):
    h = w/n
    def build(z):
        P = z[:n+1]**2; N = z[n+1:2*n+2]**2; a = 1/(1+np.exp(-z[2*n+2:]))      # a on cell midpoints
        if kind == 'DN': P = P.copy(); N = N.copy(); P[0] = 0; N[0] = 0
        return P, N, a
    def J(z):
        P, N, a = build(z)
        Pm = 0.5*(P[1:]+P[:-1]); Nm = 0.5*(N[1:]+N[:-1]); dP = np.diff(P)/h; dN = np.diff(N)/h
        mp = (Pm**4).sum()*h; mn = (Nm**4).sum()*h
        t = (mp/mn)**.25; Nm = Nm*t; dN = dN*t
        b = 1-a
        en = (K*(Pm**4/a**4 + Nm**4/b**4) + c2*(Pm**2*dP**2/a**2 + Nm**2*dN**2/b**2) + dP**4 + dN**4).sum()*h
        return en/(2*mp)
    x = np.linspace(0, w, n+1); xm = 0.5*(x[1:]+x[:-1]); best = None
    c = np.cos(np.pi*x/w); s = np.sin(np.pi*x/w/2)
    env = s if kind == 'DN' else np.ones(n+1)
    starts = [(env, env, 0*xm), (env*(1+0.5*c), env*(1-0.5*c), 0.5*np.cos(np.pi*xm/w)), (env*(1+0.9*c), env*(1-0.9*c), 2*np.cos(np.pi*xm/w)),
              (env*(1-0.9*c), env*(1+0.9*c), -2*np.cos(np.pi*xm/w)), (env*(1.02+c), env*(1.02-c), 4*np.cos(np.pi*xm/w)), (env*(1.02-c), env*(1.02+c), -4*np.cos(np.pi*xm/w))]
    for P0, N0, a0 in starts:
        r = minimize(J, np.concatenate([np.sqrt(np.abs(P0)+1e-3), np.sqrt(np.abs(N0)+1e-3), a0]), method='L-BFGS-B', options=dict(maxiter=4000, maxfun=3*10**6))
        if best is None or r.fun < best[0]: best = (r.fun, build(r.x))
    return best
if __name__ == "__main__":
    kind = sys.argv[1]; c2 = float(sys.argv[3])
    for w in [float(v) for v in sys.argv[2].split(',')]:
        v, (P, N, a) = solve(kind, w, c2)
        print(f"{kind} w={w} c2={c2}: inf J / K = {v/K:.4f} ({v:.1f});  P in [{P.min():.3f},{P.max():.3f}], a in [{a.min():.3f},{a.max():.3f}]", flush=True)
