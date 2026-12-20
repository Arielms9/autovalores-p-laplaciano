"""Revision pieza (II): chequeo numerico directo (alta precision, mpmath; NO es una prueba).
 A. Construye alpha(x), beta(y) resolviendo alpha' = Phi1(alpha), alpha(L1/2) = 0 (idem beta) de dos maneras:
      - por cuadratura exacta celda a celda e inversion (x - L1/2 = int_0^alpha ds/Phi1);
      - por Runge-Kutta 4 directo sobre la EDO (hasta |alpha| ~ 1e7), y compara.
 B. Evalua  div tau - 3|tau|^(4/3) - m  en una grilla fina de la celda (0,L1) x (0,1) (uniforme + puntos pegados al borde)
    y verifica que es >= 0 y que |alpha|,|beta| <= G.  div tau se calcula tambien por diferencias finitas en una muestra.
 C. Evalua F(s,t) = Phi1(s)+Phi2(t)-m-3(s^2+t^2)^(2/3) en puntos aleatorios INTERIORES a las celdas de la grilla de nodos
    (chequeo del argumento de concavidad: el minimo debe estar en los nodos).
"""
import json, os, sys, bisect, random, time
from fractions import Fraction as Fr
from mpmath import mp, mpf
mp.dps = 50
aqui = os.path.dirname(os.path.abspath(__file__))
ruta = sys.argv[1] if len(sys.argv) > 1 else os.path.join(aqui, "..", "..", "campo_separable.json")
d = json.load(open(ruta))
def q(x):
    f = Fr(x); return mpf(f.numerator) / f.denominator
g = [q(x) for x in d["g"]]; P = [q(x) for x in d["Phi1"]]; Q = [q(x) for x in d["Phi2"]]; m = q(d["m"])
n = len(g); G = g[-1]
L1 = mp.sqrt(mpf(8) / 3) / 3; L2 = mpf(1)

def Phi(V, s):
    s = abs(s)
    assert s <= G, "argumento fuera de [-G, G]"
    k = min(bisect.bisect_right(g, s) - 1, n - 2)
    return V[k] + (V[k + 1] - V[k]) * (s - g[k]) / (g[k + 1] - g[k])
def tiempos(V):
    T = [mpf(0)]
    for k in range(n - 1):
        a, b = V[k], V[k + 1]; L = g[k + 1] - g[k]
        T.append(T[-1] + (L / a if a == b else L * mp.log(b / a) / (b - a)))
    return T
def inversa(V, T, h):
    """s >= 0 con int_0^s dsigma/Phi = h  (h >= 0)."""
    assert h <= T[-1], "h excede int_0^G: el campo saldria de [-G,G]"
    k = min(bisect.bisect_right(T, h) - 1, n - 2)
    a, b = V[k], V[k + 1]; L = g[k + 1] - g[k]; r = h - T[k]
    if a == b: return g[k] + a * r
    sig = (b - a) / L
    return g[k] + a * mp.expm1(sig * r) / sig
def directa(V, T, s):
    """int_0^s dsigma/Phi  (s >= 0)."""
    k = min(bisect.bisect_right(g, s) - 1, n - 2)
    a = V[k]; sig = (V[k + 1] - V[k]) / (g[k + 1] - g[k]); r = s - g[k]
    return T[k] + (r / a if sig == 0 else mp.log1p(sig * r / a) / sig)
T1 = tiempos(P); T2 = tiempos(Q)
print("T1 = int_0^G ds/Phi1 = %s   (L1/2 = %s,  T1 - L1/2 = %s)" % (mp.nstr(T1[-1], 18), mp.nstr(L1 / 2, 18), mp.nstr(T1[-1] - L1 / 2, 6)))
print("T2 = int_0^G dt/Phi2 = %s   (T2 - 1/2 = %s)" % (mp.nstr(T2[-1], 18), mp.nstr(T2[-1] - mpf(1) / 2, 6)))
def alpha(x):
    h = x - L1 / 2; s = inversa(P, T1, abs(h)); return s if h >= 0 else -s
def beta(y):
    h = y - L2 / 2; s = inversa(Q, T2, abs(h)); return s if h >= 0 else -s
print("alpha(L1) = %s, beta(1) = %s  (deben ser <= G = 1e18)" % (mp.nstr(alpha(L1), 10), mp.nstr(beta(L2), 10)))

# ---- A. RK4 directo
def rk4(V, smax):
    x = mpf(0); s = mpf(0); pasos = 0; out = []
    while s < smax:
        f = lambda z: Phi(V, z)
        h = mpf("0.0005") * max(s, mpf("0.01")) / f(s)
        k1 = f(s); k2 = f(s + h * k1 / 2); k3 = f(s + h * k2 / 2); k4 = f(s + h * k3)
        s += h * (k1 + 2 * k2 + 2 * k3 + k4) / 6; x += h; pasos += 1
        if pasos % 2000 == 0: out.append((x, s))
    out.append((x, s)); return out
for nombre, V, T in (("alpha", P, T1), ("beta", Q, T2)):
    tr = rk4(V, mpf(10)**7); err = max(abs(inversa(V, T, x) - s) / max(s, 1) for x, s in tr)
    errx = max(abs(directa(V, T, s) - x) for x, s in tr)
    print("A. RK4 vs cuadratura+inversion (%s): %d puntos de control, x final = %s, s final = %s, error relativo max en s = %s, error max en x = %s"
          % (nombre, len(tr), mp.nstr(tr[-1][0], 12), mp.nstr(tr[-1][1], 8), mp.nstr(err, 3), mp.nstr(errx, 3)))

# ---- B. grilla en la celda
def malla(L, N):
    pts = [L * mpf(i) / N for i in range(1, N)]
    for k in range(3, 26):
        e = mpf(10)**(-k) * L
        pts += [e, L - e, L / 2 - e, L / 2 + e]
    pts.append(L / 2)
    return sorted(set(pts))
N = 400
xs = malla(L1, N); ys = malla(L2, N)
t0 = time.time()
al = [alpha(x) for x in xs]; be = [beta(y) for y in ys]
p1 = [Phi(P, a_) for a_ in al]; p2 = [Phi(Q, b_) for b_ in be]
print("B. grilla %d x %d;  max|alpha| = %s, max|beta| = %s" % (len(xs), len(ys), mp.nstr(max(abs(v) for v in al), 8), mp.nstr(max(abs(v) for v in be), 8)))
# div tau por diferencias finitas en una muestra (comprueba alpha' = Phi1(alpha))
errd = 0
for idx in range(0, len(xs), 7):
    x = xs[idx]; dl = min(x, L1 - x) * mpf(10)**(-12)
    fd = (alpha(x + dl) - alpha(x - dl)) / (2 * dl); errd = max(errd, abs(fd - p1[idx]) / p1[idx])
for idx in range(0, len(ys), 7):
    y = ys[idx]; dl = min(y, L2 - y) * mpf(10)**(-12)
    fd = (beta(y + dl) - beta(y - dl)) / (2 * dl); errd = max(errd, abs(fd - p2[idx]) / p2[idx])
print("   error relativo max de alpha' - Phi1(alpha), beta' - Phi2(beta) por diferencias centradas:", mp.nstr(errd, 3))
a2 = [v * v for v in al]; b2 = [v * v for v in be]; dos3 = mpf(2) / 3
mn = None; where = None; cnt = 0
for i in range(len(xs)):
    for j in range(len(ys)):
        w = a2[i] + b2[j]
        val = p1[i] + p2[j] - (3 * w**dos3 if w else 0) - m
        cnt += 1
        if mn is None or val < mn: mn = val; where = (i, j)
i, j = where
print("   min de div tau - 3|tau|^(4/3) - m sobre %d puntos = %s  en x/L1 = %s, y = %s (alpha = %s, beta = %s)   (%.0f s)"
      % (cnt, mp.nstr(mn, 10), mp.nstr(xs[i] / L1, 8), mp.nstr(ys[j], 8), mp.nstr(al[i], 8), mp.nstr(be[j], 8), time.time() - t0))
print("   => inf estimado de div tau - 3|tau|^(4/3) en la celda = %s  (m = %s)" % (mp.nstr(mn + m, 12), mp.nstr(m, 12)))
assert mn >= 0

# ---- C. puntos interiores a las celdas de nodos
random.seed(12345); t0 = time.time()
def F(s, t):
    w = s * s + t * t
    return Phi(P, s) + Phi(Q, t) - m - (3 * w**dos3 if w else 0)
mnC = None; argC = None; M = 150000
for it in range(M):
    i = random.randrange(n - 1); j = random.randrange(n - 1)
    if it % 3 == 0:                       # sesgo hacia la zona donde las restricciones estan activas
        j = random.randrange(0, 200); i = random.randrange(0, n - 1)
    u = mpf(random.random()); v = mpf(random.random())
    if it % 5 == 0: u = mpf(random.choice([0, 1, 0.5]));
    if it % 7 == 0: v = mpf(random.choice([0, 1, 0.5]))
    s = g[i] + u * (g[i + 1] - g[i]); t = g[j] + v * (g[j + 1] - g[j])
    val = F(s, t)
    if mnC is None or val < mnC: mnC = val; argC = (i, j, float(u), float(v))
print("C. min de F en %d puntos aleatorios dentro de las celdas = %s  en (celda i, celda j, u, v) = %s   (%.0f s)" % (M, mp.nstr(mnC, 10), argC, time.time() - t0))
# concavidad en cada celda: F(punto medio) >= promedio de las 4 esquinas, en una muestra
viol = 0
for it in range(20000):
    i = random.randrange(n - 1); j = random.randrange(n - 1)
    c4 = (F(g[i], g[j]) + F(g[i + 1], g[j]) + F(g[i], g[j + 1]) + F(g[i + 1], g[j + 1])) / 4
    mid = F((g[i] + g[i + 1]) / 2, (g[j] + g[j + 1]) / 2)
    if mid < c4: viol += 1
print("   concavidad (F(centro) >= promedio de esquinas) violada en %d de 20000 celdas" % viol)
assert mnC >= 0 and viol == 0
print("SANIDAD NUMERICA: OK")
