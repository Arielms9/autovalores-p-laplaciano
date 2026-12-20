# lambda_1(4; unit disc): radial problem (r |u'|^2 u')' + lam r u^3 = 0, u'(0)=0, u(1)=0, by scaling: solve with lam=1 and find first zero R: lam_1 = R^4
import numpy as np
from scipy.integrate import solve_ivp
def f(r, z):
    u, v = z                      # v = r |u'|^2 u'  (<= 0)
    du = -np.cbrt(-v/r) if r > 0 else 0.0
    return [du, -r*u**3]
ev = lambda r, z: z[0]; ev.terminal = True
eps = 1e-6
# series near 0: v ~ -r^2/2, u ~ 1 - (3/4)(1/2)^(1/3) r^(4/3)
sol = solve_ivp(f, [eps, 10], [1 - 0.75*0.5**(1/3)*eps**(4/3), -eps**2/2], events=ev, rtol=1e-11, atol=1e-13)
R = sol.t_events[0][0]; print("first zero R =", R, " lambda_1(4; B_1) =", R**4)
K = 3*np.pi**4/4
for w in (0.3, 0.35, 0.3643):
    r = np.sqrt(w/np.pi); print(f"w={w}: disco de area w (semidisco de area w/2): lambda = {R**4/r**4:.1f} = {R**4/r**4/K:.2f} K")
