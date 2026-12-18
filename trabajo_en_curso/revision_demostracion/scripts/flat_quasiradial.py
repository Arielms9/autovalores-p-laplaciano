# How flat (in the sense of the class K_p, with g0=0) is the exact quasi-radial p-harmonic
# solution u = r^k f(theta) vanishing on the two axes?  sup_{B_1}|grad u - H0 y| after optimal
# normalisation, H0 y = (y2, y1).  Also the per-scale factor tau = rho^{k-2}.
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq, minimize_scalar
def prof(k, p, dense=False):
    m = (k-1)*(p-1)
    def rhs(th, y):
        f, fp = y; S = k*k*f*f + fp*fp
        return [fp, (-(m+1)*k*f*S - (p-2)*k*k*f*fp*fp)/(S + (p-2)*fp*fp)]
    ev = lambda th, y: y[0]; ev.terminal = True; ev.direction = -1
    return solve_ivp(rhs, [0, 6], [0, 1], events=ev, rtol=1e-11, atol=1e-13, dense_output=dense)
for p in [1.8, 1.9, 1.95, 1.99, 2.01, 2.05, 2.1, 2.2]:
    k = brentq(lambda k: prof(k, p).t_events[0][0] - np.pi/2, 1.2, 3.5, xtol=1e-12)
    sol = prof(k, p, True)
    th = np.linspace(0, np.pi/2, 2001); f, fp = sol.sol(th)
    rr = np.linspace(1e-4, 1, 400)
    def err(c):
        R, T = np.meshgrid(rr, th, indexing='ij')
        er = c*R**(k-1)*k*f[None, :] - R*np.sin(2*T)
        et = c*R**(k-1)*fp[None, :] - R*np.cos(2*T)
        return np.sqrt(er**2+et**2).max()
    res = minimize_scalar(err, bounds=(0.1, 5), method='bounded')
    rho = 1/16
    print("p=%.2f k=%.5f  flatness sup_B1|Du-H0y|=%.4f   tau=rho^(k-2)=%.4f (rho=1/16; must lie in [7/8,9/8])" % (p, k, res.fun, rho**(k-2)))
