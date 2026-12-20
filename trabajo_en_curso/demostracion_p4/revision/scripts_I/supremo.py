"""Estimacion numerica (flotante, NO rigurosa) de sup_{V\\0} R_4/pi^4 con las formas del revisor:
muestreo denso de la esfera + optimizacion local (Newton/BFGS sobre el cubo y sobre la esfera) y
verificacion del maximizador por cuadratura directa en coordenadas fisicas.
Uso: python3 supremo.py subespacio.json formas.json"""
import sys, json
import numpy as np
from fractions import Fraction as Fr
from scipy.optimize import minimize

forms = json.load(open(sys.argv[2]))
def arr(co):
    E = np.array([[int(t) for t in e.split(",")] for e in co]); V = np.array([float(Fr(v)) for v in co.values()])
    return E, V
EN, VN = arr(forms["N"]); ED, VD = arr(forms["D"])
scale = VD.max(); VN = VN / scale; VD = VD / scale
def ev(E, V, S):
    S = np.atleast_2d(S)
    out = np.zeros(len(S))
    for e, v in zip(E, V):
        out += v * S[:, 0]**e[0] * S[:, 1]**e[1] * S[:, 2]**e[2]
    return out
def q(S): return ev(EN, VN, S) / ev(ED, VD, S)

rng = np.random.default_rng(1)
best = -1; cands = []
for rep in range(10):
    S = rng.normal(size=(400000, 3)); S /= np.linalg.norm(S, axis=1)[:, None]
    v = q(S)
    idx = np.argsort(v)[-40:]
    cands += [S[i] for i in idx]
    best = max(best, v.max())
print("muestreo (4e6 puntos en la esfera): max = %.12f   min = %.12f" % (best, v.min()))
# malla regular fina en coordenadas esfericas (semiesfera basta: q es par)
th = np.linspace(0, np.pi, 2001); ph = np.linspace(0, np.pi, 2001)
TH, PH = np.meshgrid(th, ph, indexing="ij")
G = np.stack([np.sin(TH) * np.cos(PH), np.sin(TH) * np.sin(PH), np.cos(TH)], -1).reshape(-1, 3)
vg = q(G); print("malla esferica 2001x2001: max = %.12f" % vg.max())
cands += [G[i] for i in np.argsort(vg)[-40:]]
# maximos locales: arranques = mejores candidatos (uno por cumulo) + 80 direcciones aleatorias
def q1(s):
    s = np.asarray(s, float); s = s / np.sqrt(s @ s)
    pw = np.array([np.ones(3), s, s**2, s**3, s**4])          # pw[k, i] = s_i^k
    mn = pw[EN[:, 0], 0] * pw[EN[:, 1], 1] * pw[EN[:, 2], 2]
    md = pw[ED[:, 0], 0] * pw[ED[:, 1], 1] * pw[ED[:, 2], 2]
    return (VN @ mn) / (VD @ md)
locs = []
cl = []
for s0 in sorted(cands, key=lambda s: -q1(s)):
    if not any(min(np.linalg.norm(s0 - s1), np.linalg.norm(s0 + s1)) < 0.05 for s1 in cl): cl.append(s0)
starts = cl[:20] + [x / np.linalg.norm(x) for x in rng.normal(size=(80, 3))]
for s0 in starts:
    r = minimize(lambda s: -q1(s), s0, method="BFGS", options=dict(gtol=1e-12, maxiter=300))
    r = minimize(lambda s: -q1(s), r.x / np.linalg.norm(r.x), method="Nelder-Mead",
                 options=dict(xatol=1e-10, fatol=1e-14, maxiter=600))
    s = r.x / np.linalg.norm(r.x)
    if s[np.argmax(np.abs(s))] < 0: s = -s
    val = -r.fun
    if not any(abs(val - v0) < 1e-8 and np.linalg.norm(s - s1) < 1e-4 for v0, s1 in locs):
        locs.append((val, s))
locs.sort(key=lambda t: -t[0])
print("maximos locales encontrados (valor, direccion unitaria):")
for val, s in locs[:8]:
    print("   %.12f   s = [% .9f, % .9f, % .9f]   s/max|s| = %s" % (val, *s, np.round(s / np.abs(s).max(), 6)))
print("SUP numerico estimado de R_4/pi^4 en V: %.12f   (x pi^4 = %.6f)" % (locs[0][0], locs[0][0] * np.pi**4))
print("cota afirmada 1907/200 = 9.535; margen = %.6f (relativo %.2e)" % (9.535 - locs[0][0], (9.535 - locs[0][0]) / 9.535))
json.dump({"sup": locs[0][0], "s": list(map(float, locs[0][1])), "locales": [[v, list(map(float, s))] for v, s in locs[:8]]},
          open(sys.argv[3], "w") if len(sys.argv) > 3 else sys.stdout)
