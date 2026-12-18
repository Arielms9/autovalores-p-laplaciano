#!/usr/bin/env python3
"""Sanity checks for the first-order functional
   G(u) = [ int |grad u|^2 ln|grad u| - R_2(u) int u^2 ln|u| ] / int u^2
used in borrador_conjetura_local.tex (Corollary cor:refl).

 1. homogeneity: G(c u) = G(u)
 2. reflection: G_Q(e_k) = G_Q'(first eigenfunction of the cell Q')
 3. scaling law G_{tQ}(u(./t)) = t^-2 (G_Q(u) - R_2(u) ln t)
 4. 1D exact test: d/dp [(p-1) pi_p^p] at p=2  vs  G(sin(pi x))
 5. Bobkov's numbers (Lemma 2.7 of arXiv:2604.01138v2): 88.0203 and 85.9285
 6. d/dp R_p(e_k) at p=2 by central differences vs G(e_k)
Only numpy; tensor Gauss-Legendre quadrature (integrands have log singularities
on null sets, which are integrable; convergence is checked by refining).
"""
import numpy as np


def gl(n, a, b):
    x, w = np.polynomial.legendre.leggauss(n)
    return 0.5 * (b - a) * x + 0.5 * (b + a), 0.5 * (b - a) * w


def grid(ax, bx, ay, by, n, px=1, py=1):
    """composite GL: px*py panels with n nodes each direction."""
    xs, wxs, ys, wys = [], [], [], []
    for i in range(px):
        x, w = gl(n, ax + (bx - ax) * i / px, ax + (bx - ax) * (i + 1) / px)
        xs.append(x); wxs.append(w)
    for j in range(py):
        y, w = gl(n, ay + (by - ay) * j / py, ay + (by - ay) * (j + 1) / py)
        ys.append(y); wys.append(w)
    x = np.concatenate(xs); wx = np.concatenate(wxs)
    y = np.concatenate(ys); wy = np.concatenate(wys)
    X, Y = np.meshgrid(x, y, indexing="ij")
    W = np.outer(wx, wy)
    return X, Y, W


def xlogx2(g2):
    """g2 = |xi|^2 >= 0 ; returns |xi|^2 ln|xi| = 0.5*g2*ln(g2) (0 at 0)."""
    out = np.zeros_like(g2)
    m = g2 > 0
    out[m] = 0.5 * g2[m] * np.log(g2[m])
    return out


def G_from_arrays(u, ux, uy, W):
    g2 = ux**2 + uy**2
    I2 = np.sum(W * u**2)
    R2 = np.sum(W * g2) / I2
    num = np.sum(W * xlogx2(g2)) - R2 * np.sum(W * xlogx2(u**2))
    return num / I2, R2


def Rp_from_arrays(u, ux, uy, W, p):
    g2 = ux**2 + uy**2
    return np.sum(W * g2 ** (p / 2)) / np.sum(W * np.abs(u) ** p)


def mode(i1, i2, a1, a2, c=1.0):
    def f(X, Y):
        k1, k2 = i1 * np.pi / a1, i2 * np.pi / a2
        u = c * np.sin(k1 * X) * np.sin(k2 * Y)
        ux = c * k1 * np.cos(k1 * X) * np.sin(k2 * Y)
        uy = c * k2 * np.sin(k1 * X) * np.cos(k2 * Y)
        return u, ux, uy
    return f


print("=== 1. homogeneity G(cu)=G(u)  and  2. reflection G_Q(e_k)=G_Q'(e_1^{Q'}) ===")
for (a1, a2, i1, i2) in [(1.3, 1.0, 2, 1), (1.3, 1.0, 1, 2), (1.3, 1.0, 3, 2), (np.sqrt(8 / 3), 1.0, 3, 1)]:
    n = 60
    # e_k on Q, L2(Q)-normalised: c = 2/sqrt(a1 a2); panels aligned with the nodal lines
    X, Y, W = grid(0, a1, 0, a2, n, px=2 * i1, py=2 * i2)
    cQ = 2 / np.sqrt(a1 * a2)
    GQ, R2Q = G_from_arrays(*mode(i1, i2, a1, a2, cQ)(X, Y), W)
    GQc, _ = G_from_arrays(*mode(i1, i2, a1, a2, 7.3 * cQ)(X, Y), W)
    # first eigenfunction of Q' = (0,a1/i1)x(0,a2/i2), L2(Q')-normalised
    b1, b2 = a1 / i1, a2 / i2
    Xp, Yp, Wp = grid(0, b1, 0, b2, n, px=2, py=2)
    cT = 2 / np.sqrt(b1 * b2)
    GT, R2T = G_from_arrays(*mode(1, 1, b1, b2, cT)(Xp, Yp), Wp)
    # 'unnormalised numerator' N(u) = int|grad u|^2 ln|grad u| - lambda int u^2 ln|u|
    print(f"Q=(0,{a1:.4f})x(0,{a2}) mode ({i1},{i2}):  lambda={R2Q:.8f} (cell: {R2T:.8f})")
    print(f"    G_Q(e_k) = {GQ:.10f}   G_Q(7.3 e_k) = {GQc:.10f}   G_Q'(e_1') = {GT:.10f}"
          f"   diff = {GQ - GT:.2e}")

print()
print("=== 3. scaling law  G_{tQ}(u(./t)) = t^-2 (G_Q(u) - R_2(u) ln t) ===")
a1, a2, t = 1.3, 1.0, 0.37
X, Y, W = grid(0, a1, 0, a2, 60, 2, 2)
G1, R1 = G_from_arrays(*mode(1, 1, a1, a2)(X, Y), W)
X, Y, W = grid(0, t * a1, 0, t * a2, 60, 2, 2)
Gt, Rt = G_from_arrays(*mode(1, 1, t * a1, t * a2)(X, Y), W)
print(f"    lhs = {Gt:.10f}   rhs = {(G1 - R1 * np.log(t)) / t**2:.10f}")

print()
print("=== 4. 1D exact test on (0,1): lambda_1(p) = (p-1) pi_p^p, pi_p = 2 pi/(p sin(pi/p)) ===")
lam = lambda p: (p - 1) * (2 * np.pi / (p * np.sin(np.pi / p))) ** p
h = 1e-4
fd = (lam(2 + h) - lam(2 - h)) / (2 * h)
x, w = [np.concatenate(z) for z in zip(gl(200, 0, 0.5), gl(200, 0.5, 1))]
u = np.sqrt(2) * np.sin(np.pi * x); du = np.sqrt(2) * np.pi * np.cos(np.pi * x)
G1d = (np.sum(w * xlogx2(du**2)) - np.pi**2 * np.sum(w * xlogx2(u**2))) / np.sum(w * u**2)
print(f"    d/dp lambda_1(p)|_2 (central diff) = {fd:.8f}   G(sin) = {G1d:.8f}   pi^2 ln pi = {np.pi**2*np.log(np.pi):.8f}")

print()
print("=== 5. Bobkov, Lemma 2.7: d/dp lambda_1(p;R_{1/2}) = 88.0203, d/dp lambda_1(p;T_1) = 85.9285 ===")
for n in (40, 80, 160):
    X, Y, W = grid(0, 1, 0, 1, n, 4, 4)
    k = np.pi
    # u1 = sqrt(8) sin(2 pi x) sin(pi y) on the unit square
    G_u1, R_u1 = G_from_arrays(*mode(2, 1, 1, 1, np.sqrt(8))(X, Y), W)
    # u2 = 2 (sin 2pi x sin pi y + sin pi x sin 2pi y)
    u = 2 * (np.sin(2*k*X)*np.sin(k*Y) + np.sin(k*X)*np.sin(2*k*Y))
    ux = 2 * (2*k*np.cos(2*k*X)*np.sin(k*Y) + k*np.cos(k*X)*np.sin(2*k*Y))
    uy = 2 * (k*np.sin(2*k*X)*np.cos(k*Y) + 2*k*np.sin(k*X)*np.cos(2*k*Y))
    G_u2, R_u2 = G_from_arrays(u, ux, uy, W)
    print(f"    n={n:4d}/panel:  G(u1) = {G_u1:.5f}   G(u2) = {G_u2:.5f}   (R2: {R_u1:.6f}, {R_u2:.6f}; 5 pi^2 = {5*np.pi**2:.6f})")

print()
print("=== 6. d/dp R_p(e_k) at p=2 (central differences) vs G(e_k) ===")
a1, a2, i1, i2 = 1.3, 1.0, 2, 1
X, Y, W = grid(0, a1, 0, a2, 80, 2 * i1, 2 * i2)
arr = mode(i1, i2, a1, a2, 2 / np.sqrt(a1 * a2))(X, Y)
h = 1e-4
fd = (Rp_from_arrays(*arr, W, 2 + h) - Rp_from_arrays(*arr, W, 2 - h)) / (2 * h)
print(f"    (R_(2+h) - R_(2-h))/2h = {fd:.8f}    G = {G_from_arrays(*arr, W)[0]:.8f}")
