# e(theta) = inf { int_0^1 (theta^2 G^2 + F'^2)^2 dy : F in W_0^{1,4}(0,1), int F^4 = 1, int F^3 G = 1 }
# (slice function of the x-reduction that keeps the cross term).  e(0) = K, e >= K + theta^4, e >= theta^4.
import numpy as np, sys
from scipy.optimize import minimize
K = 3*np.pi**4/4
def e_of(theta, n=64, z0=None):
    h = 1.0/n
    ym = (np.arange(n)+0.5)*h          # cell midpoints: F' and G live there
    def obj(z):
        F = np.concatenate([[0], z[:n-1], [0]]); G = z[n-1:]
        Fm = 0.5*(F[1:]+F[:-1]); dF = np.diff(F)/h
        nF = ((Fm**4).sum()*h)**.25
        Fm, dF = Fm/nF, dF/nF
        c = (Fm**3*G).sum()*h
        G = G/c
        return ((theta**2*G**2 + dF**2)**2).sum()*h
    if z0 is None:
        y = np.linspace(0, 1, n+1)[1:-1]; z0 = np.concatenate([np.sin(np.pi*y), np.sin(np.pi*ym)**3 + 0.1])
    r = minimize(obj, z0, method='L-BFGS-B', options=dict(maxiter=4000, maxfun=10**6))
    return r.fun, r.x
if __name__ == "__main__":
    z = None; out = []
    for th in [0, 0.25, 0.5, 1, 1.5, 2, 3, 4, 6, 8]:
        v, z = e_of(th, z0=z)
        out.append((th, v)); print(f"theta={th}: e = {v:.3f} = {v/K:.4f} K;  (e-K)/theta^2 = {(v-K)/max(th,1e-9)**2:.3f};  K+theta^4 = {K+th**4:.2f}", flush=True)
    np.save("etheta_tab.npy", np.array(out))
