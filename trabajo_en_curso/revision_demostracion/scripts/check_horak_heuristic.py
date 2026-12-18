#!/usr/bin/env python3
"""HEURISTIC (non rigorous) consistency check between Corollary cor:refl and
Horak's numerical thresholds p0 (EJDE 2011 No. 132, Sec. 4.3).

Two-mode Galerkin model on R = (0,2)x(0,b):  u_theta = cos(theta) e_(2,1) + sin(theta) e_(1,2),
F_p(theta) = R_p(u_theta).  By the symmetry x -> 2-x, F_p is even in theta, so theta=0
(the 'reflected' mode) is a critical point of F_p for every p.  It is a strict local minimum
at p=2 (F_2''(0) = 2(lambda_(1,2)-lambda_(2,1)) > 0).  We look for the first p>2 where F_p''(0)=0:
a crude estimate of the p at which the reflected second eigenfunction stops being the
minimiser among sign-changing competitors, to be compared with Horak's p0.

Expected: p*(b) > 2 for every b<2, and p*(b) -> 2 as b -> 2 (square), consistent with
'delta -> 0 when the gap lambda_3 - lambda_2 does'.
"""
import numpy as np


def gl(n, a, b):
    x, w = np.polynomial.legendre.leggauss(n)
    return 0.5 * (b - a) * x + 0.5 * (b + a), 0.5 * (b - a) * w


def grid(a, b, n, panels):
    xs, ws = [], []
    for i in range(panels):
        x, w = gl(n, a + (b - a) * i / panels, a + (b - a) * (i + 1) / panels)
        xs.append(x); ws.append(w)
    return np.concatenate(xs), np.concatenate(ws)


def setup(b, n=48, panels=8):
    x, wx = grid(0, 2, n, panels)
    y, wy = grid(0, b, n, panels)
    X, Y = np.meshgrid(x, y, indexing="ij")
    W = np.outer(wx, wy)
    k1, k2 = np.pi / 2, np.pi / b
    ea = (np.sin(2*k1*X)*np.sin(k2*Y), 2*k1*np.cos(2*k1*X)*np.sin(k2*Y), k2*np.sin(2*k1*X)*np.cos(k2*Y))
    eb = (np.sin(k1*X)*np.sin(2*k2*Y), k1*np.cos(k1*X)*np.sin(2*k2*Y), 2*k2*np.sin(k1*X)*np.cos(2*k2*Y))
    return ea, eb, W


def F(p, th, ea, eb, W):
    c, s = np.cos(th), np.sin(th)
    u = c*ea[0] + s*eb[0]; ux = c*ea[1] + s*eb[1]; uy = c*ea[2] + s*eb[2]
    return np.sum(W * (ux**2 + uy**2) ** (p / 2)) / np.sum(W * np.abs(u) ** p)


def F2(p, ea, eb, W, th=0.03):
    return (F(p, th, ea, eb, W) + F(p, -th, ea, eb, W) - 2 * F(p, 0.0, ea, eb, W)) / th**2


def root(b):
    ea, eb, W = setup(b)
    ps = np.arange(2.0, 12.01, 0.05)
    vals = [F2(p, ea, eb, W) for p in ps]
    for i in range(len(ps) - 1):
        if vals[i] > 0 >= vals[i + 1]:
            lo, hi = ps[i], ps[i + 1]
            for _ in range(40):
                mid = 0.5 * (lo + hi)
                if F2(mid, ea, eb, W) > 0:
                    lo = mid
                else:
                    hi = mid
            return 0.5 * (lo + hi), vals[0]
    return None, vals[0]


print(" b      a/b     gap l3-l2 (p=2)   F_2''(0) [=2 gap]   p* (2-mode model)   Horak p0 (observed)")
obs = {1.9: "2.44 - 2.48", 1.75: "3.6 - 3.7", 1.6: "5.6 - 6.0"}
for b in (1.99, 1.97, 1.95, 1.9, 1.75, 1.6):
    gap = np.pi**2 * ((0.25 + 4 / b**2) - (1 + 1 / b**2))
    r, f20 = root(b)
    # F is the Rayleigh quotient of unnormalised modes; at p=2, F''(0) = 2*gap exactly
    print(f"{b:5.2f}  {2/b:6.4f}   {gap:10.5f}       {f20:10.5f}          "
          f"{('%.3f' % r) if r else '> 12 / none':>12s}        {obs.get(b, '-')}")
