"""Piece (II):  lambda_1(4; (0,L1) x (0,1)) >= m,   L1 = sqrt(8/3)/3  (so mu_31 >= m), by an exact check of a
separable dual field.  Data (campo_separable.json): nodes 0 = g_0 < ... < g_n, values P_i = Phi1(g_i) > 0,
Q_j = Phi2(g_j) > 0, and m, all rational.  Phi1, Phi2 = piecewise linear interpolants, extended evenly.  Checks:
 (a) for all i, j:  D = P_i + Q_j - m >= 0  and  D^3 >= 27 (g_i^2 + g_j^2)^2      [D >= 3 (g_i^2+g_j^2)^(2/3)];
 (b) S(P)^2 >= 2/27  [S(P) >= L1/2]  and  S(Q) >= 1/2, where S(.) is a rational lower bound of int_0^{g_n} ds/Phi(s):
     on each cell, with lo = min, x = (max-min)/lo,  int = len*ln(1+x)/(lo*x) >= len*(6+3x)/(lo*(6+6x+x^2))
     (the [2/2] Pade approximant of ln(1+x) is a lower bound for x >= 0);
 (c) m >= c*(355/113)^4 > c*pi^4.
Only Python integers / Fractions are used.  The checks are explicit (they do not depend on `assert`, so they
also run under `python3 -O`); any failure exits with status 1."""
import json, sys
def need(cond, msg):
    if not cond:
        print("NOT CERTIFIED:", msg); sys.exit(1)
from fractions import Fraction as Fr
from math import lcm
d = json.load(open("campo_separable.json"))
g = [Fr(x) for x in d["g"]]; P = [Fr(x) for x in d["Phi1"]]; Q = [Fr(x) for x in d["Phi2"]]; m = Fr(d["m"])
c = Fr(sys.argv[1]) if len(sys.argv) > 1 else Fr(1907, 200)
n = len(g)
need(c > 0, "c must be positive")
need(g[0] == 0 and all(g[i] < g[i + 1] for i in range(n - 1)) and len(P) == n and len(Q) == n, "nodes")
need(all(x > 0 for x in P) and all(x > 0 for x in Q), "positivity of Phi")
# (a) with integers: common denominators
den = 1
for x in P + Q + [m]: den = lcm(den, x.denominator)
dg = 1
for x in g: dg = lcm(dg, x.denominator)
Pi = [int(x * den) for x in P]; Qi = [int(x * den) for x in Q]; mi = int(m * den); gi2 = [int(x * dg)**2 for x in g]
K = 27 * den**3; G4 = dg**4
for i in range(n):
    for j in range(n):
        D = Pi[i] + Qi[j] - mi
        need(D >= 0, ("D < 0", i, j))
        lhs = D**3 * G4; rhs = K * (gi2[i] + gi2[j])**2
        need(lhs >= rhs, ("constraint (a) fails", i, j))
print("(a) verified at", n * n, "node pairs")
def S(V):
    s = Fr(0)
    for i in range(n - 1):
        lo, hi = min(V[i], V[i + 1]), max(V[i], V[i + 1]); x = (hi - lo) / lo
        s += (g[i + 1] - g[i]) * (6 + 3 * x) / (lo * (6 + 6 * x + x * x))
    return s
S1, S2 = S(P), S(Q)
need(27 * S1 * S1 >= 2 and 2 * S2 >= 1, "lengths (b)")
print("(b) verified:  S(Phi1) = %.9f >= L1/2 = %.9f,   S(Phi2) = %.9f >= 1/2" % (float(S1), (2 / 27)**0.5, float(S2)))
need(m >= c * Fr(355, 113)**4, "(c)")
print("(c) verified:  m = %s = %.6f >= c*(355/113)^4,  c = %s = %.4f" % (m, float(m), c, float(c)))
print("CERTIFIED:  mu_31 = lambda_1(4; (0,a/3) x (0,1)) >= %.6f > %.4f pi^4" % (float(m), float(c)))
