"""Piece (II), generation (floating point, NOT part of the proof): optimises a separable dual field
tau = (alpha(x), beta(y)), alpha' = Phi1(alpha), beta' = Phi2(beta), for the cell (0,L1) x (0,1), L1 = sqrt(8/3)/3,
and writes it with rational data to campo_separable.json.  The proof is the exact check in certificado_II.py.

Parametrisation (stable for huge arguments):  Phi1(g_i) = m1 + 3 g_i^(4/3) + s_i,  Phi2(g_j) = m2 + 3 g_j^(4/3) - r_j,
s_i = max_j (E_ij + r_j),  E_ij = 3[(g_i^2+g_j^2)^(2/3) - g_i^(4/3) - g_j^(4/3)] <= 0,  so that
Phi1(g_i) + Phi2(g_j) - (m1+m2) >= 3 (g_i^2+g_j^2)^(2/3) at all node pairs.
Usage: python3 genera_campo.py [iteraciones] [r0.npy grid0.npy]"""
import sys, json, numpy as np
from fractions import Fraction as Fr
from decimal import Decimal, getcontext
from scipy.optimize import brentq
getcontext().prec = 70
L1 = np.sqrt(8 / 3) / 3; L2 = 1.0
n = 640
gs = ["0"] + sorted(set(f"{v:.3e}" for v in np.exp(np.linspace(np.log(1e-4), np.log(1e18), n))), key=float)
g = np.array([float(s) for s in gs])
p43 = g**(4 / 3)
big = np.maximum(g[:, None], g[None, :]); sml = np.minimum(g[:, None], g[None, :])
with np.errstate(divide='ignore', invalid='ignore'):
    t = np.where(big > 0, (sml / np.where(big > 0, big, 1))**2, 0.0)
E = 3 * (big**(4 / 3) * np.expm1((2 / 3) * np.log1p(t)) - sml**(4 / 3))
dg = np.diff(g)
def T_and_w(P):
    P0, P1 = P[:-1], P[1:]; d = P1 - P0
    with np.errstate(divide='ignore', invalid='ignore'):
        sm = np.abs(d) < 1e-7 * P0
        I = np.where(sm, dg / P0 * (1 - d / (2 * P0)), dg * np.log(P1 / P0) / d)
        dP1 = np.where(sm, -dg / (2 * P0**2), dg * (1 / (P1 * d) - np.log(P1 / P0) / d**2))
        dP0 = np.where(sm, -dg / (2 * P0**2), dg * (-1 / (P0 * d) + np.log(P1 / P0) / d**2))
    w = np.zeros_like(P); w[1:] += dP1; w[:-1] += dP0
    return I.sum(), w
def solve_m(c, L):
    return brentq(lambda m: T_and_w(m + c)[0] - L / 2, -c.min() + 1e-9, 1e6, xtol=1e-12)
def evaluate(r):
    Mx = E + r[None, :]; jstar = Mx.argmax(axis=1); s = Mx.max(axis=1)
    c1 = 3 * p43 + s; c2 = 3 * p43 - r
    m1 = solve_m(c1, L1); m2 = solve_m(c2, L2)
    _, w1 = T_and_w(m1 + c1); _, w2 = T_and_w(m2 + c2)
    V = -w1; W = -w2
    grad = W / W.sum(); np.add.at(grad, jstar, -V / V.sum())      # d(m1+m2)/dr
    return m1 + m2, grad, m1, m2, s
its = int(sys.argv[1]) if len(sys.argv) > 1 else 8000
if len(sys.argv) > 3:
    r0 = np.load(sys.argv[2]); g0 = np.load(sys.argv[3])
    r = np.concatenate([[r0[0]], np.interp(np.log(g[1:]), np.log(g0[1:]), r0[1:])])
else:
    r = np.zeros_like(g)
best = (-1, None)
for it in range(its):
    v, grad, m1, m2, s = evaluate(r)
    if v > best[0]: best = (v, r.copy())
    r = r + 30.0 * grad / np.abs(grad).max() / (1 + it / 300)
    if it % 1000 == 0: print(it, round(v, 4), round(best[0], 4), flush=True)
r = best[1]; v, grad, m1, m2, s = evaluate(r)
print("float optimum of the discretised family:", v, " = %.5f pi^4" % (v / np.pi**4))
np.save("/tmp/claude-0/s/479549381670/scratchpad/p4/sep_r.npy", r); np.save("/tmp/claude-0/s/479549381670/scratchpad/p4/sep_grid2.npy", g)
# ---- rational data with safety margins: 3 g^(4/3) to 1e-12 absolute with 70-digit decimals
eps = 2e-3
gD = [Decimal(x) for x in gs]
R = [Fr(0)] + [Fr((3 * x**(Decimal(4) / 3)).quantize(Decimal("1e-12"))) for x in gD[1:]]
Pq = [R[i] + Fr(f"{m1 - eps + s[i] + 1e-6:.9f}") for i in range(len(g))]
Qq = [R[j] + Fr(f"{m2 - eps - r[j]:.9f}") for j in range(len(g))]
mq = Fr(f"{m1 + m2 - 4 * eps:.6f}")
json.dump(dict(m=str(mq), g=[str(Fr(x)) for x in gD], Phi1=[str(x) for x in Pq], Phi2=[str(x) for x in Qq]),
          open("campo_separable.json", "w"), indent=0)
print("m =", float(mq), " = %.5f pi^4" % (float(mq) / np.pi**4))
