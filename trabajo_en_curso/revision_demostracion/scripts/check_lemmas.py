#!/usr/bin/env python3
"""Numerical spot checks of the elementary inequalities of borrador_conjetura_local.tex
(Lemma lem:h, concavity used in eq:theta, eq:A, Lemma lem:NNq).  Random sampling with
log-uniform magnitudes, so that very small |xi| are tested.  These are sanity checks of
computations that were also done by hand; they prove nothing."""
import numpy as np
from scipy.integrate import quad

rng = np.random.default_rng(12345)
M0 = 3.0
K = 4 * np.e**2 * (1 + M0) ** 2


def rand_vec(n, dim):
    r = M0 * 10 ** rng.uniform(-30, 0, size=n)
    v = rng.normal(size=(n, dim))
    v /= np.linalg.norm(v, axis=1, keepdims=True)
    return v * r[:, None]


def h(xi, t):
    r = np.linalg.norm(xi, axis=-1, keepdims=True)
    return xi - np.where(r > 0, r**t, 0.0) * xi


def theta(d, t):
    tm = max(-t, 0.0)
    return d ** (1 - tm) * (1 + np.log(K / d))


print("== Lemma lem:h ==  sup of  |h(xi)|/|t| ,  |h(xi)+t xi ln|xi||/t^2 ,  |h(xi)-h(xi')|/(|t| theta_t(d))")
for t in (-0.5, -0.2, -0.01, 0.01, 0.2, 0.5, 0.9, 1.0):
    n = 200000
    xi = rand_vec(n, 3)
    # second point: half the time close to xi (relative distance log-uniform), half independent
    xi2 = rand_vec(n, 3)
    close = rng.random(n) < 0.5
    pert = rand_vec(n, 3) * (np.linalg.norm(xi, axis=1, keepdims=True) / M0)
    xi2[close] = (xi + pert)[close]
    xi2 *= np.minimum(1.0, M0 / np.linalg.norm(xi2, axis=1, keepdims=True))
    r = np.linalg.norm(xi, axis=1)
    a1 = np.max(np.linalg.norm(h(xi, t), axis=1) / abs(t))
    a2 = np.max(np.linalg.norm(h(xi, t) + t * xi * np.log(r)[:, None], axis=1) / t**2)
    d = np.linalg.norm(xi - xi2, axis=1)
    ok = d > 0
    a3 = np.max(np.linalg.norm(h(xi, t) - h(xi2, t), axis=1)[ok] / (abs(t) * theta(d[ok], t)))
    # the bound written in the text for (a):  0.5 t^2 |xi|^(1-|t|) L^2 max(1,|xi|^(2|t|))
    txt = np.max(0.5 * r ** (1 - abs(t)) * np.log(r) ** 2 * np.maximum(1, r ** (2 * abs(t))))
    print(f" t={t:+.2f}:  {a1:8.3f}   {a2:8.3f}   {a3:8.3f}     [text's majorant for (a)/t^2: {txt:10.3e}]")

print()
print("== concavity/monotonicity of s -> theta_t(sqrt s)^2 on (0, K^2 e^-4] ==")
s = np.exp(np.linspace(np.log(1e-300), np.log(K**2 * np.exp(-4)), 400001))
for tm in (0.0, 0.1, 0.25, 0.5):
    a = 1 - tm
    L = 1 + np.log(K) - 0.5 * np.log(s)
    d1 = s ** (a - 1) * L * (a * L - 1)                      # phi'
    d2s = a * (a - 1) * L**2 - (2 * a - 1) * L + 0.5         # phi'' * s^(2-a)
    print(f" t_-={tm:.2f}: min phi' sign ok: {np.all(d1 > 0)},  max of s^(2-a) phi'' = {d2s.max():+.4f} (must be <0)")
print(f" (K^2 e^-4 = {K**2*np.exp(-4):.2f}  >=  (2 M0)^2 = {(2*M0)**2:.2f})")

print()
print("== eq:A and Lemma lem:NNq ==")


def m_and_A(xi, xi2, p):
    """m = int_0^1 |xi_s|^(p-2) ds and A = int_0^1 Dphi(xi_s) ds by adaptive quadrature."""
    dxi = xi - xi2
    l2 = dxi @ dxi
    s0 = -(xi2 @ dxi) / l2 if l2 > 0 else 0.5
    pts = [s0] if 0 < s0 < 1 else None

    def f_m(s):
        r = np.linalg.norm(xi2 + s * dxi)
        return r ** (p - 2) if r > 0 else 0.0
    m = quad(f_m, 0, 1, points=pts, limit=400, epsabs=0, epsrel=1e-10)[0]
    dim = len(xi)
    A = np.zeros((dim, dim))
    for i in range(dim):
        for j in range(i, dim):
            def f(s, i=i, j=j):
                z = xi2 + s * dxi
                r = np.linalg.norm(z)
                if r == 0:
                    return 0.0
                return r ** (p - 2) * ((i == j) + (p - 2) * z[i] * z[j] / r**2)
            A[i, j] = A[j, i] = quad(f, 0, 1, points=pts, limit=400, epsabs=0, epsrel=1e-10)[0]
    return m, A


import warnings
warnings.simplefilter("ignore")
phi = lambda z, p: np.linalg.norm(z) ** (p - 2) * z if np.linalg.norm(z) > 0 else 0 * z
worst = dict(A_id=0.0, eig_lo=np.inf, eig_hi=0.0, m_lower_pgt2=np.inf, m_upper_plt2=0.0, m_trivial=0.0)
for trial in range(4000):
    p = 2 + rng.choice([-1, 1]) * rng.uniform(0.005, 0.5)
    tau = abs(p - 2)
    kind = trial % 4
    r1 = M0 * 10 ** rng.uniform(-12, 0)
    v = rng.normal(size=2); v /= np.linalg.norm(v)
    xi = r1 * v
    if kind == 0:      # independent second point
        w = rng.normal(size=2); w /= np.linalg.norm(w)
        xi2 = M0 * 10 ** rng.uniform(-12, 0) * w
    elif kind == 1:    # segment through the origin
        xi2 = -rng.uniform(0.01, 100) * xi
    elif kind == 2:    # segment almost through the origin
        w = np.array([-v[1], v[0]])
        xi2 = -rng.uniform(0.01, 100) * xi + r1 * 10 ** rng.uniform(-8, -1) * w
    else:              # nearby points
        xi2 = xi * (1 + 10 ** rng.uniform(-6, -0.5) * rng.normal())
    nrm = max(np.linalg.norm(xi), np.linalg.norm(xi2))
    if nrm > M0:
        xi, xi2 = xi * M0 / nrm, xi2 * M0 / nrm
    a = max(np.linalg.norm(xi), np.linalg.norm(xi2))
    m, A = m_and_A(xi, xi2, p)
    ev = np.linalg.eigvalsh(A)
    worst["eig_lo"] = min(worst["eig_lo"], ev[0] / (min(1, p - 1) * m))
    worst["eig_hi"] = max(worst["eig_hi"], ev[1] / (max(1, p - 1) * m))
    res = np.linalg.norm(A @ (xi - xi2) - (phi(xi, p) - phi(xi2, p))) / np.linalg.norm(phi(xi, p) - phi(xi2, p))
    worst["A_id"] = max(worst["A_id"], res)
    if p > 2:
        worst["m_lower_pgt2"] = min(worst["m_lower_pgt2"], m / a**tau)          # claim: >= 1/8
        worst["m_trivial"] = max(worst["m_trivial"], m / M0**tau)               # claim: <= 1
    else:
        worst["m_upper_plt2"] = max(worst["m_upper_plt2"], m * a**tau)          # claim: <= 4
        worst["m_trivial"] = max(worst["m_trivial"], M0**(-tau) / m)            # claim: <= 1
print(f" relative error in  A(xi-xi') = phi(xi)-phi(xi')        : {worst['A_id']:.2e}")
print(f" min  lambda_min(A)/(min(1,p-1) m)   (claim >= 1)        : {worst['eig_lo']:.6f}")
print(f" max  lambda_max(A)/(max(1,p-1) m)   (claim <= 1)        : {worst['eig_hi']:.6f}")
print(f" p>2: min m/a^tau   (claim >= 1/8)                       : {worst['m_lower_pgt2']:.4f}")
print(f" p<2: max m*a^tau   (claim <= 4)                         : {worst['m_upper_plt2']:.4f}")
print(f" trivial bounds m<=M0^tau (p>2), m>=M0^-tau (p<2), ratio : {worst['m_trivial']:.4f}")
