"""Verificacion numerica INDEPENDIENTE por cuadratura en coordenadas fisicas (x,y) en R=(0,a)x(0,1).

No usa formulas de producto ni ortogonalidad: evalua u, u_x, u_y en nodos de Gauss-Legendre
y calcula  R_4(u) = int |grad u|^4 / int u^4  directamente, luego divide por pi^4.
Comprueba asi tambien las convenciones de escala (alpha = 1/a^2, potencias de pi).
Compara con las formas cuarticas exactas (volcado JSON; por defecto el del revisor).
Uso: python3 cuadratura.py subespacio.json formas.json [nx ny]
"""
import sys, json
import numpy as np
from fractions import Fraction as Fr

d = json.load(open(sys.argv[1]))
alpha = Fr(d["alpha"]); a = float(1 / alpha) ** 0.5
forms = json.load(open(sys.argv[2]))
nx = int(sys.argv[3]) if len(sys.argv) > 3 else 260
ny = int(sys.argv[4]) if len(sys.argv) > 4 else 180
funcs = [{tuple(map(int, k.split(","))): v for k, v in f.items()} for f in d["funcs"]]
M = max(m for f in funcs for (m, n) in f); N = max(n for f in funcs for (m, n) in f)

def gl(n, lo, hi):
    t, w = np.polynomial.legendre.leggauss(n)
    return 0.5 * (hi - lo) * t + 0.5 * (hi + lo), 0.5 * (hi - lo) * w

def tablas(nx, ny):
    x, wx = gl(nx, 0.0, a); y, wy = gl(ny, 0.0, 1.0)
    ms = np.arange(1, M + 1)[:, None]; ns = np.arange(1, N + 1)[:, None]
    Sx = np.sin(ms * np.pi * x[None, :] / a); Cx = (ms * np.pi / a) * np.cos(ms * np.pi * x[None, :] / a)
    Sy = np.sin(ns * np.pi * y[None, :]);     Cy = (ns * np.pi) * np.cos(ns * np.pi * y[None, :])
    U, Ux, Uy = [], [], []
    for f in funcs:
        C = np.zeros((M, N))
        for (m, n), v in f.items(): C[m - 1, n - 1] = v
        U.append(Sx.T @ C @ Sy); Ux.append(Cx.T @ C @ Sy); Uy.append(Sx.T @ C @ Cy)
    W = wx[:, None] * wy[None, :]
    return np.array(U), np.array(Ux), np.array(Uy), W

def R4(s, T):
    U, Ux, Uy, W = T
    u = np.tensordot(s, U, 1); ux = np.tensordot(s, Ux, 1); uy = np.tensordot(s, Uy, 1)
    return float(((ux**2 + uy**2)**2 * W).sum() / ((u**4) * W).sum()) / np.pi**4

def forma(co, s):
    tot = 0.0
    for e, v in co.items():
        ee = [int(t) for t in e.split(",")]
        tot += float(Fr(v)) * np.prod([si**k for si, k in zip(s, ee)])
    return tot

if __name__ == "__main__":
    T = tablas(nx, ny); T2 = tablas(nx + 60, ny + 40)
    k = len(funcs)
    print("a =", a, " nodos GL:", nx, "x", ny, "(control con", nx + 60, "x", ny + 40, ")")
    worst = 0.0; worstq = 0.0
    rng = np.random.default_rng(20261220)
    S = [np.eye(k)[i] for i in range(k)] + [rng.normal(size=k) for _ in range(300)]
    # direcciones cerca del maximo estimado tambien
    for idx, s in enumerate(S):
        q = R4(s, T); q2 = R4(s, T2); ex = forma(forms["N"], s) / forma(forms["D"], s)
        worst = max(worst, abs(q - ex) / ex); worstq = max(worstq, abs(q - q2) / q)
        if idx < k + 3:
            print("s =", np.round(s, 4), " cuadratura: %.13f  forma exacta: %.13f  dif.rel: %.2e" % (q, ex, abs(q - ex) / ex))
    print("max dif. relativa cuadratura vs forma exacta en %d direcciones: %.3e" % (len(S), worst))
    print("max dif. relativa entre las dos cuadraturas: %.3e" % worstq)
