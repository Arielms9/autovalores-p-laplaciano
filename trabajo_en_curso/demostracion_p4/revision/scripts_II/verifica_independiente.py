"""Revision independiente de la pieza (II).  NO importa certificado_II.py.

Re-verifica (a), (b), (c) a partir de campo_separable.json con una implementacion distinta:
  (a)  Fractions directas (sin denominadores comunes) en los 641^2 pares de nodos, y ademas con
       aritmetica de intervalos de mpmath (mpmath.iv) sobre la forma original D >= 3 (g_i^2+g_j^2)^(2/3);
  (b)  tres cotas inferiores distintas de int_0^G ds/Phi:
         b1) la de Pade [2/2] reimplementada;
         b2) regla del punto medio sobre K subceldas (cota inferior porque 1/Phi es convexa; es racional
             y NO usa la desigualdad de Pade);
         b3) encierro por intervalos de la formula exacta con logaritmos (mpmath.iv);
  (c)  m >= c (355/113)^4, y pi < 355/113 probado con la serie de Machin en racionales exactos.
Tambien informa holguras.
Uso: python3 verifica_independiente.py [ruta_json] [c]
"""
import json, sys, os, time
from fractions import Fraction as Fr
from mpmath import iv, mp, mpf

aqui = os.path.dirname(os.path.abspath(__file__))
ruta = sys.argv[1] if len(sys.argv) > 1 else os.path.join(aqui, "..", "..", "campo_separable.json")
c = Fr(sys.argv[2]) if len(sys.argv) > 2 else Fr(1907, 200)
ok = True
def exige(cond, msg):
    global ok
    if not cond:
        ok = False
        print("  *** FALLA:", msg)
    return cond

d = json.load(open(ruta))
print("claves del json:", sorted(d.keys()))
print("tipos:", {k: (type(v).__name__, type(v[0]).__name__ if isinstance(v, list) else None) for k, v in d.items()})
g = [Fr(x) for x in d["g"]]; P = [Fr(x) for x in d["Phi1"]]; Q = [Fr(x) for x in d["Phi2"]]; m = Fr(d["m"])
n = len(g)
print("n =", n, " G =", g[-1], " m =", m, "=", float(m))

# ---- hipotesis estructurales
exige(len(P) == n and len(Q) == n, "longitudes")
exige(g[0] == 0, "g_0 != 0")
exige(all(g[i] < g[i + 1] for i in range(n - 1)), "nodos no estrictamente crecientes")
exige(min(P) > 0 and min(Q) > 0, "Phi no positiva")
exige(m > 0 and c > 0, "m, c positivos")
print("min Phi1 = %.6f (nodo %d), min Phi2 = %.6f (nodo %d)" % (float(min(P)), P.index(min(P)), float(min(Q)), Q.index(min(Q))))
print("Phi1 monotona creciente:", all(P[i] <= P[i + 1] for i in range(n - 1)),
      "  Phi2 monotona creciente:", all(Q[i] <= Q[i + 1] for i in range(n - 1)))

# ---- (a) Fractions directas
t0 = time.time()
g2 = [x * x for x in g]
peor_abs = None; peor_rel = None; nfalla = 0
for i in range(n):
    Pi = P[i] - m
    for j in range(n):
        D = Pi + Q[j]
        w = g2[i] + g2[j]
        if not (D >= 0 and D * D * D >= 27 * w * w):
            nfalla += 1
            if nfalla <= 5: print("  *** (a) falla en", i, j)
exige(nfalla == 0, "(a) falla en %d pares" % nfalla)
print("(a) [Fractions]  pares verificados: %d, fallas: %d   (%.1f s)" % (n * n, nfalla, time.time() - t0))

# ---- (a) con intervalos, forma original, y holguras
iv.dps = 60; mp.dps = 60
t0 = time.time()
gI = [iv.mpf([x.numerator, x.numerator]) / x.denominator for x in g]
g2I = [x * x for x in gI]
PI = [iv.mpf(x.numerator) / x.denominator for x in P]
QI = [iv.mpf(x.numerator) / x.denominator for x in Q]
mI = iv.mpf(m.numerator) / m.denominator
dos3 = iv.mpf(2) / 3
min_h = None; arg = None; min_rel = None; argrel = None; nf = 0
for i in range(n):
    for j in range(n):
        w = g2I[i] + g2I[j]
        rhs = 3 * iv.exp(dos3 * iv.log(w)) if (i or j) else iv.mpf(0)
        h = PI[i] + QI[j] - mI - rhs          # holgura (intervalo)
        if not (h.a >= 0): nf += 1
        ha = h.a
        if min_h is None or ha < min_h: min_h = ha; arg = (i, j)
        r = (ha / (rhs.b + mI.b)).a
        if min_rel is None or r < min_rel: min_rel = r; argrel = (i, j)
exige(nf == 0, "(a) por intervalos falla en %d pares" % nf)
print("(a) [intervalos]  fallas: %d;  holgura minima (cota inferior) = %s en (i,j) = %s, g_i = %s, g_j = %s   (%.1f s)"
      % (nf, mp.nstr(mpf(min_h), 12), arg, float(g[arg[0]]), float(g[arg[1]]), time.time() - t0))
print("     holgura relativa minima = %s en %s" % (mp.nstr(mpf(min_rel), 6), argrel))
# cuantas restricciones estan "activas" (holgura < 0.0041)
# (el generador deja 2*eps + 1e-6 = 0.004001 en las activas)

# ---- (b)
def S_pade(V):
    s = Fr(0)
    for i in range(n - 1):
        a, b = V[i], V[i + 1]
        lo = a if a <= b else b; hi = b if a <= b else a
        x = (hi - lo) / lo
        s += (g[i + 1] - g[i]) * (3 * x + 6) / (lo * (x * x + 6 * x + 6))
    return s
def S_medio(V, K):
    # Phi afin en la celda => en K subceldas iguales, el valor en el punto medio de la subcelda k es
    # a + (b-a)(2k+1)/(2K);   int_subcelda ds/Phi >= (len/K)/Phi(medio)  (Jensen / Hermite-Hadamard, 1/Phi convexa)
    s = Fr(0)
    for i in range(n - 1):
        a, b = V[i], V[i + 1]; h = (g[i + 1] - g[i]) / K
        if a == b:
            s += (g[i + 1] - g[i]) / a; continue
        t = Fr(0)
        for k in range(K):
            t += 1 / (a + (b - a) * Fr(2 * k + 1, 2 * K))
        s += h * t
    return s
def S_iv(V):
    s = iv.mpf(0)
    for i in range(n - 1):
        a, b = V[i], V[i + 1]; L = g[i + 1] - g[i]
        LI = iv.mpf(L.numerator) / L.denominator
        aI = iv.mpf(a.numerator) / a.denominator; bI = iv.mpf(b.numerator) / b.denominator
        if a == b: s += LI / aI
        else:
            dI = iv.mpf((b - a).numerator) / (b - a).denominator
            s += LI * iv.log(bI / aI) / dI
    return s
S1, S2 = S_pade(P), S_pade(Q)
exige(S1 > 0 and 27 * S1 * S1 >= 2, "(b) Pade: S1 < L1/2"); exige(2 * S2 >= 1, "(b) Pade: S2 < 1/2")
L1m = mp.sqrt(mpf(2) / 27)
print("(b) [Pade, Fractions]   S1 = %s  (L1/2 = %s, holgura %s);  S2 = %s (holgura %s)" % (
    mp.nstr(mpf(S1.numerator) / S1.denominator, 15), mp.nstr(L1m, 15), mp.nstr(mpf(S1.numerator) / S1.denominator - L1m, 5),
    mp.nstr(mpf(S2.numerator) / S2.denominator, 15), mp.nstr(mpf(S2.numerator) / S2.denominator - mpf(1) / 2, 5)))
I1, I2 = S_iv(P), S_iv(Q)
exige(I1.a ** 2 * 27 >= 2 and I1.a > 0, "(b) intervalos: T1 < L1/2"); exige(I2.a * 2 >= 1, "(b) intervalos: T2 < 1/2")
print("(b) [intervalos, formula exacta con log]  T1 en [%s, %s], T1 - L1/2 >= %s;   T2 - 1/2 >= %s" % (
    mp.nstr(mpf(I1.a), 18), mp.nstr(mpf(I1.b), 18), mp.nstr(mpf(I1.a) - L1m, 6), mp.nstr(mpf(I2.a) - mpf(1) / 2, 6)))
exige(mpf(S1.numerator) / S1.denominator <= mpf(I1.b) and mpf(S2.numerator) / S2.denominator <= mpf(I2.b),
      "la cota de Pade supera a la integral exacta (!)")
print("     perdida de la cota de Pade:  T1 - S1 <= %s,  T2 - S2 <= %s" % (
    mp.nstr(mpf(I1.b) - mpf(S1.numerator) / S1.denominator, 4), mp.nstr(mpf(I2.b) - mpf(S2.numerator) / S2.denominator, 4)))
t0 = time.time(); K = 60
M1, M2 = S_medio(P, K), S_medio(Q, K)
exige(27 * M1 * M1 >= 2, "(b) punto medio K=%d: no alcanza para Phi1" % K); exige(2 * M2 >= 1, "(b) punto medio: no alcanza para Phi2")
print("(b) [punto medio racional, K = %d subceldas, sin Pade]  M1 - L1/2 = %s,  M2 - 1/2 = %s   (%.1f s)" % (
    K, mp.nstr(mpf(M1.numerator) / M1.denominator - L1m, 5), mp.nstr(mpf(M2.numerator) / M2.denominator - mpf(1) / 2, 5), time.time() - t0))

# ---- (c) y pi < 355/113 con Machin en racionales
def atan_cotas(q, N):
    """cotas racionales (inf, sup) de arctan(1/q): serie alternada con terminos decrecientes."""
    x = Fr(1, q); s = Fr(0); parc = []
    for k in range(N):
        s += Fr((-1) ** k, 2 * k + 1) * x ** (2 * k + 1); parc.append(s)
    pares = [parc[k] for k in range(N) if k % 2 == 0]     # sumas con ultimo termino positivo: cotas superiores
    imp = [parc[k] for k in range(N) if k % 2 == 1]       # cotas inferiores
    return max(imp), min(pares)
l5, u5 = atan_cotas(5, 14); l239, u239 = atan_cotas(239, 6)
pi_sup = 16 * u5 - 4 * l239; pi_inf = 16 * l5 - 4 * u239
exige(pi_sup < Fr(355, 113), "pi < 355/113")
print("(c) Machin racional:  %.15f < pi < %.15f  <  355/113 = %.15f :  %s" % (float(pi_inf), float(pi_sup), 355 / 113, pi_sup < Fr(355, 113)))
exige(m >= c * Fr(355, 113) ** 4, "m < c (355/113)^4")
print("    m - c (355/113)^4 = %.6f;  m - c*pi_sup^4 = %.6f;   m/pi_sup^4 = %.6f, m/pi_inf^4 = %.6f" % (
    float(m - c * Fr(355, 113) ** 4), float(m - c * pi_sup ** 4), float(m / pi_sup ** 4), float(m / pi_inf ** 4)))
exige(Fr(8, 3) == 9 * 4 * Fr(2, 27), "L1/2 = sqrt(2/27)")   # (L1/2)^2 = (8/3)/36 = 2/27
print("    (L1/2)^2 = (8/3)/36 = %s" % (Fr(8, 3) / 36))
print("RESULTADO GLOBAL:", "TODO VERIFICADO" if ok else "HAY FALLAS")
sys.exit(0 if ok else 1)
