# FK-type lower bound in the Neumann strip (0,w)x(0,1) via reflection to the cylinder of circumference L=2w:
#  lambda_1(D) >= mu(2|D|),  mu(B) = inf int_0^B I(s)^4 phi'^4 / int_0^B phi^4, phi(B)=0, I(s)=min(2 sqrt(pi s), 2L).
# Dual form: mu(B) = sup{ m : tau' = m + 3 I^(-4/3) tau^(4/3), tau(0)=0, has no blow-up on [0,B) }.
import numpy as np, sys
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
K = 3*np.pi**4/4
def blowup(m, w, Bmax):
    L = 2*w; s0 = L*L/np.pi
    # phase 1: disc regime, variable s, from eps
    def f(s, t): return [m + 3*min(2*np.sqrt(np.pi*s), 2*L)**(-4/3)*abs(t[0])**(4/3)]
    ev = lambda s, t: t[0]-1e9
    ev.terminal = True
    eps = 1e-12
    sol = solve_ivp(f, [eps, Bmax], [m*eps], events=ev, rtol=1e-10, atol=1e-12, method='LSODA')
    if sol.t_events[0].size: 
        tb = sol.t_events[0][0]
        # remaining time to blow-up from tau=1e9: int dtau/(3 c tau^(4/3)) = 1/(c) tau^(-1/3), c=I^-4/3
        c = min(2*np.sqrt(np.pi*tb), 2*L)**(-4/3)
        return tb + 1e-3/c
    return np.inf
def mu(B, w):
    f = lambda m: (blowup(m, w, B*1.0000001) - B)
    lo, hi = 1e-3, 1e7
    # blowup time decreasing in m
    return brentq(lambda lm: (1 if blowup(np.exp(lm), w, B*1.001) >= B else -1) , np.log(lo), np.log(hi), xtol=1e-7) if False else bis(B, w)
def bis(B, w):
    lo, hi = 1.0, 1e7
    for _ in range(60):
        mid = np.sqrt(lo*hi)
        if blowup(mid, w, B*1.0001) >= B: lo = mid
        else: hi = mid
    return lo
if __name__ == "__main__":
    print("check band limit: w=1e-3:", bis(1e-3, 1e-3)/K, "(should be ~16)")
    for w in [float(x) for x in sys.argv[1].split(',')]:
        vals = []
        for fr in (0.2, 0.3, 0.4, 0.45, 0.5):
            A = fr*w; vals.append((fr, (bis(2*A, w)+bis(2*(w-A), w))/2/K))
        print(f"w={w}: mu(w)/K = {bis(w, w)/K:.4f};  [mu(2A)+mu(2(w-A))]/2K for A/w =", ", ".join(f"{fr}: {v:.3f}" for fr, v in vals), flush=True)
