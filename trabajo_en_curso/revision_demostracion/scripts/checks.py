# Sanity checks for the referee report (section "Proof of (N) in the plane").
import numpy as np, math
from scipy.integrate import solve_ivp, quad
from scipy.optimize import brentq
rng = np.random.default_rng(0)

print("== 1. eq:nondeg: 1/2|y| <= |(H0 - g0/2 I) y| <= 3/2|y| ==")
lo, hi = 1e9, 0
for _ in range(200000):
    th = rng.uniform(0, 2*np.pi); a, b = np.cos(th), np.sin(th)
    H0 = np.array([[a, b], [b, -a]]); g0 = rng.uniform(-1, 1)
    A = H0 - g0/2*np.eye(2)
    sv = np.linalg.svd(A, compute_uv=False)
    lo = min(lo, sv.min()); hi = max(hi, sv.max())
print("min sing. value", lo, " max sing. value", hi)

print("== 2. Hoelder inequality | |s|^{p-2}s - |s'|^{p-2}s' | <= 2|s-s'|^{p-1}, p in [3/2,2) ==")
worst = 0
for _ in range(400000):
    p = rng.uniform(1.5, 2.0); s, s2 = rng.uniform(-1, 1, 2)*10**rng.uniform(-6, 1)
    if s == s2: continue
    r = abs(abs(s)**(p-2)*s - abs(s2)**(p-2)*s2)/abs(s-s2)**(p-1)
    worst = max(worst, r)
print("max ratio (should be <= 2^{2-p} <= sqrt2):", worst)

print("== 3. constants of Step 0 ==")
for C2 in [1, 2, 5, 50]:
    rho = 1/(16*C2); delta = math.log(8/7)/math.log(1/rho)
    print("C2=%g rho=%g delta=%.5f  rho^delta=%.6f (=7/8=%.6f)  9/8<=8/7: %s" % (C2, rho, delta, rho**delta, 7/8, 9/8 <= 8/7))

print("== 4. exponents ==")
for p in [1.5, 1.75, 2, 2.25, 3]:
    beta = (3-p)/2
    e1 = 2*(p-2) - (p-1)/2      # exponent of |grad W| in h^{-1/2}|grad h|^2
    print("p=%.2f  beta=(3-p)/2=%.3f  2(p-2)-(p-1)/2=%.3f  p-2-beta=%.3f | (p-1)/2-1/4=%.3f in [0,3/4]" % (p, beta, e1, p-2-beta, (p-1)/2-0.25))
    th = 1/(4*p+1); b = (4*p+1)/20
    print("      theta=%.4f  p*theta/(1-theta)=%.4f  beta*theta=%.4f  beta=%.3f" % (th, p*th/(1-th), b*th, b))
    t = p-2
    if abs(t) <= 0.25:
        d = 0.0482
        print("      Claim A exponent p>=2: 2-t-delta*t=%.4f ; p<2: |t|+2(p-1)=%.4f (=p)" % (2-t-d*t, abs(t)+2*(p-1)))

print("== 5. scaling identity eq:scal checked on a radial explicit solution ==")
# U(x) = b - c|x|^{p/(p-1)} solves -Delta_p U = F (const) in R^2 with (c p/(p-1))^{p-1} * 2 = F
for p in [1.8, 2.3]:
    q = p/(p-1); F = 1.7; c = (F/2)**(1/(p-1))/q
    U = lambda x: 0.3 - c*np.hypot(*x)**q
    def plap(fun, x, h=1e-4):
        # numerical div(|grad|^{p-2} grad)
        def flux(z):
            g = np.array([(fun(z+np.array([h,0]))-fun(z-np.array([h,0])))/(2*h),
                          (fun(z+np.array([0,h]))-fun(z-np.array([0,h])))/(2*h)])
            return np.linalg.norm(g)**(p-2)*g
        return ((flux(x+np.array([h,0]))[0]-flux(x-np.array([h,0]))[0]) + (flux(x+np.array([0,h]))[1]-flux(x-np.array([0,h]))[1]))/(2*h)
    x0 = np.array([0.4, 0.2])
    r, a = 0.37, 1.9; t = p-2
    u = lambda y: (U(r*y)-0.3)/(r*r*a)
    y0 = x0/r
    print("p=%.1f  -Delta_p U=%.5f (F=%.2f);  -Delta_p u_{r,a}=%.5f ; r^{-t} a^{1-p} F=%.5f" % (p, -plap(U, x0), F, -plap(u, y0, 1e-4), r**(-t)*a**(1-p)*F))

print("== 6. quasi-radial p-harmonic functions r^k f(theta) in a quarter plane: k(p) ==")
# (m+1) A k f + (A f')' = 0, A=(k^2 f^2+f'^2)^{(p-2)/2}, m=(k-1)(p-1)
def first_zero(k, p):
    m = (k-1)*(p-1)
    def rhs(th, y):
        f, fp = y
        S = k*k*f*f + fp*fp
        # (A f')' = A f'' + A' f',  A' = (p-2) S^{(p-4)/2} (k^2 f f' + f' f'')
        # => f'' [S + (p-2) f'^2] = -(m+1) k f S - (p-2) k^2 f f'^2
        fpp = (-(m+1)*k*f*S - (p-2)*k*k*f*fp*fp)/(S + (p-2)*fp*fp)
        return [fp, fpp]
    ev = lambda th, y: y[0]; ev.terminal = True; ev.direction = -1
    sol = solve_ivp(rhs, [0, 6], [0, 1], events=ev, rtol=1e-11, atol=1e-13)
    return sol.t_events[0][0]
for p in [1.75, 1.9, 1.99, 2.0, 2.01, 2.1, 2.25]:
    k = brentq(lambda k: first_zero(k, p) - np.pi/2, 1.2, 3.5, xtol=1e-12)
    print("p=%.2f  k=%.6f  k-2=%+.6f  (k-2)/(p-2)=%s" % (p, k, k-2, "%.4f" % ((k-2)/(p-2)) if p != 2 else "-"))
print("   => |grad U| ~ r^{k-1}; k-1 differs from 1 by O(|p-2|), consistent with eq:lower (exponent 1+delta) only for |p-2| small")

print("== 7. Lemma DS on explicit examples (g=1): radial and one-dimensional ==")
for p in [1.5, 1.8, 2.0, 2.5, 3.0]:
    # radial: |grad W| = (r/2)^{1/(p-1)}
    I = quad(lambda r: 2*np.pi*r*(r/2)**(-0.25/(p-1)), 0, 0.5)[0]
    # 1D: W=-c|y1|^{p/(p-1)}, |grad W| = |y1|^{1/(p-1)}; integral of |grad W|^{-(p-1)/2} = int |y1|^{-1/2}
    I2 = quad(lambda s: 2*s**(-0.5), 0, 0.5)[0]
    print("p=%.1f radial int_{B_1/2}|DW|^{-1/4}=%.4f ; 1D int |DW|^{-(p-1)/2} per unit length=%.4f" % (p, I, I2))
