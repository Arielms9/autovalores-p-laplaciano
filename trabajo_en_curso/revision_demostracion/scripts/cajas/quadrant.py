# Homogeneity exponent k(p) of the positive p-harmonic function r^k f(theta) in the
# quadrant {0<theta<pi/2}, f(0)=f(pi/2)=0.  ODE (derived by hand):
#   f''(k^2 f^2 + (p-1) f'^2) + (p-2) k^2 f f'^2 + k((k-1)(p-1)+1)(k^2 f^2+f'^2) f = 0
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

def first_zero(k, p):
    def rhs(t, y):
        f, g = y
        Q = k*k*f*f + g*g
        num = (p-2)*k*k*f*g*g + k*((k-1)*(p-1)+1)*Q*f
        den = k*k*f*f + (p-1)*g*g
        return [g, -num/den]
    def ev(t, y): return y[0]
    ev.terminal = True; ev.direction = -1
    sol = solve_ivp(rhs, [0, 12], [0.0, 1.0], events=ev, rtol=1e-11, atol=1e-13, max_step=0.01)
    return sol.t_events[0][0]

def kq(p, angle=np.pi/2):
    return brentq(lambda k: first_zero(k, p) - angle, 1.05, 4.0, xtol=1e-12)

print("check half-plane (angle pi): k should be 1 for all p")
for p in [1.5, 2.0, 3.0]:
    print(p, brentq(lambda k: first_zero(k, p) - np.pi, 0.6, 1.8, xtol=1e-12))
print("quadrant:")
for p in [1.5, 1.8, 1.9, 1.99, 2.0, 2.01, 2.1, 2.2, 3.0, 10.0, 100.0, 1000.0]:
    k = kq(p)
    print(f"p={p:8.3f}  k={k:.8f}   (k-2)/(p-2)={(k-2)/(p-2) if p!=2 else float('nan'):.5f}")
