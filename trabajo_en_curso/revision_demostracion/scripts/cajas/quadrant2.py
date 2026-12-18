# Distance in C^1(B_1) between the normalized quadrant p-harmonic function r^k f(theta)
# (f'(0)=1, so f ~ sin(2 theta)/2) and P_2 = xy; and exponent bookkeeping for Remark rem:box(i).
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
def sol(k, p, T=12):
    def rhs(t, y):
        f, g = y; Q = k*k*f*f+g*g
        return [g, -((p-2)*k*k*f*g*g + k*((k-1)*(p-1)+1)*Q*f)/(k*k*f*f+(p-1)*g*g)]
    ev = lambda t, y: y[0]; ev.terminal = True; ev.direction = -1
    return solve_ivp(rhs, [0, T], [0.0, 1.0], events=ev, rtol=1e-11, atol=1e-13, max_step=0.005, dense_output=True)
def kq(p): return brentq(lambda k: sol(k, p).t_events[0][0]-np.pi/2, 1.05, 4.0, xtol=1e-13)
rho = 1/8
print("delta of Remark (i) for rho=1/8: ln(8/7)/ln(8) =", np.log(8/7)/np.log(8))
for p in [1.9, 1.95, 1.99, 2.01, 2.05, 2.1]:
    k = kq(p); s = sol(k, p)
    th = np.linspace(0, np.pi/2, 400); f, fp = s.sol(th)
    r = np.linspace(1e-6, 1, 400)[:, None]
    # polar components of grad: (u_r, u_theta/r) = r^{k-1}(k f, f') ; for xy: r (sin 2th, cos 2th)
    d = np.sqrt((r**(k-1)*k*f - r*np.sin(2*th))**2 + (r**(k-1)*fp - r*np.cos(2*th))**2).max()
    print(f"p={p}: k={k:.6f}, k-1={k-1:.6f}, sup_B1|grad u - grad(xy)|={d:.4f}, "
          f"rho^(k-2)={rho**(k-2):.4f} (must lie in [7/8,9/8]={0.875},{1.125})")
