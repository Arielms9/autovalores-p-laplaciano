"""Pruebas adversarias del certificador DE LOS AUTORES (certifica.py), con formas de respuesta conocida.
Aqui si se importa certifica.py: es el objeto bajo prueba.
Uso: python3 pruebas_adversarias.py DIR_AUTORES"""
import sys, itertools, random, time
from fractions import Fraction as Fr
import numpy as np
sys.dont_write_bytecode = True
sys.path.insert(0, sys.argv[1])
import certifica as C

fallos = []
def check(nombre, obtenido, esperado):
    ok = (obtenido == esperado)
    if not ok: fallos.append(nombre)
    return "ok " if ok else "*** FALLO ***"

def pmul(P, Q):
    out = {}
    for e, v in P.items():
        for f, w in Q.items():
            g = tuple(x + y for x, y in zip(e, f)); out[g] = out.get(g, 0) + v * w
    return out
def pscale(P, a): return {e: a * v for e, v in P.items()}
def lin(w):
    n = len(w); return {tuple(1 if j == i else 0 for j in range(n)): Fr(w[i]) for i in range(n) if w[i] != 0}
def norm2(n): return {tuple(2 if j == i else 0 for j in range(n)): Fr(1) for i in range(n)}

# ---------- A. familia de Cauchy-Schwarz:  P = K |w|^4 |s|^4 - (K+delta) (w.s)^4 -------------------------------
# P > 0 en s != 0  <=>  delta < 0 ;  para delta = 0 hay un cero exacto en s = w ; para delta > 0 un pozo negativo fino.
print("A. P = K|w|^4|s|^4 - (K+delta)(w.s)^4   (positiva sii delta<0)")
def cs_form(w, K, delta):
    n = len(w); L = lin(w); L4 = pmul(pmul(L, L), pmul(L, L)); S4 = pmul(norm2(n), norm2(n))
    ww = sum(Fr(x)**2 for x in w)**2
    out = pscale(S4, K * ww)
    for e, v in L4.items(): out[e] = out.get(e, 0) - (K + delta) * v
    return out
random.seed(7)
ws = [(1, 0, 0), (0, 0, 1), (1, 1, 1), (1, -1, 1), (1, 1, 0), (2, 1, 0), (4, 2, 1), (8, 3, -5), (1, Fr(1, 2), Fr(-1, 4)),
      (3, 3, 2), (7, -7, 1), (1, 0), (1, 1), (3, 2), (5,), (1, 1, 1, 1), (4, 1, -2, 3)]
ws += [tuple(random.randint(-20, 20) or 1 for _ in range(3)) for _ in range(25)]
nA = 0
for w in ws:
    for K, delta in ((10**6, -1), (10**6, 0), (10**6, 1), (10**3, 1), (10**9, 1), (10**9, -1)):
        if len(w) == 4 and K > 10**6: continue
        P = C.Poly(cs_form(w, K, delta), len(w))
        t = time.time(); ok, st = C.certify_positive(P, verbose=False); nA += 1
        res = check("A w=%s K=%g delta=%d" % (w, K, delta), ok, delta < 0)
        if res.startswith("*") or w in ws[:3]:
            print("   w=%s K=1e%d delta=%+d -> certified=%s (esperado %s) cajas=%d %.2fs %s" % (w, len(str(K)) - 1, delta, ok, delta < 0, st['boxes'], time.time() - t, res))
print("   casos A ejecutados:", nA)

# ---------- B. validez de la cota inferior local en cajas (muestreo) ---------------------------------------------
print("B. cota inferior en cajas: low <= min muestreado de P en la caja (formas cuarticas aleatorias, n=2,3,4)")
rng = np.random.default_rng(3); viol = 0; total = 0; holgura_min = None
for trial in range(400):
    n = int(rng.integers(2, 5))
    exps = [e for e in itertools.product(range(5), repeat=n) if sum(e) == 4]
    P = C.Poly({e: Fr(int(rng.integers(-9, 10))) for e in exps}, n)
    grads = [P.diff(i) for i in range(n)]
    face = int(rng.integers(0, n)); free = [i for i in range(n) if i != face]
    H = sum(grads[i].diff(j).abs_bound() for i in free for j in free)        # misma formula que certifica.py
    depth = int(rng.integers(0, 7)); r = Fr(1, 2**depth)
    cen = [Fr(int(rng.integers(-(2**depth) + 1, 2**depth)) | 1, 2**depth) if depth > 0 else Fr(0) for _ in free]
    s = [None] * n; s[face] = Fr(1)
    for i, x in zip(free, cen): s[i] = x
    low = P(s) - r * sum(abs(grads[i](s)) for i in free) - r * r * H / 2
    # muestreo de la caja (incluye vertices)
    pts = np.array([[float(x) for x in s]] * 4000)
    off = rng.uniform(-1, 1, size=(4000, len(free))) * float(r)
    off[:2**len(free)] = np.array(list(itertools.product((-1, 1), repeat=len(free)))) * float(r)
    for kk, i in enumerate(free): pts[:, i] += off[:, kk]
    vals = np.zeros(len(pts))
    for e, cc in P.terms: vals += cc * np.prod(pts ** np.array(e), axis=1)
    total += 1
    if vals.min() < float(low) - 1e-9 * (1 + abs(float(low))): viol += 1
    hol = vals.min() - float(low); holgura_min = hol if holgura_min is None else min(holgura_min, hol)
print("   cajas probadas: %d   violaciones: %d   holgura minima (min muestreado - low): %.3g  %s" % (total, viol, holgura_min, check("B", viol, 0)))

# ---------- C. formas aleatorias: el certificador nunca debe decir True si el muestreo encuentra P <= 0 --------------
print("C. formas cuarticas aleatorias cerca del umbral de positividad (n=3)")
rng = np.random.default_rng(11); nT = nF = bad = 0
Ssph = rng.normal(size=(200000, 3)); Ssph /= np.abs(Ssph).max(axis=1)[:, None]
exps = [e for e in itertools.product(range(5), repeat=3) if sum(e) == 4]
mon = np.array([np.prod(Ssph ** np.array(e), axis=1) for e in exps])
S4 = pmul(norm2(3), norm2(3))
for trial in range(150):
    co = {e: Fr(int(rng.integers(-30, 31))) for e in exps}
    vals = sum(float(co[e]) * mon[k] for k, e in enumerate(exps)); n4 = (Ssph**2).sum(1)**2
    # el minimo de vals/|s|^4 es mu; se suma lam*|s|^4 con lam justo por encima / por debajo de -mu
    mu = (vals / n4).min()
    for dl, esperado_no_true in ((-0.02, True), (+0.5, False)):
        lam = Fr(round((-mu + dl) * 1000), 1000)
        P = dict(co)
        for e, v in S4.items(): P[e] = P.get(e, 0) + lam * v
        ok, st = C.certify_positive(C.Poly(P, 3), max_depth=25, verbose=False)
        if ok: nT += 1
        else: nF += 1
        if esperado_no_true and ok: bad += 1      # el muestreo exhibe un punto con P<0 y sin embargo certifica
        if (not esperado_no_true) and (not ok): fallos.append("C incompleto (no certifica una forma claramente positiva) trial %d" % trial)
print("   True: %d  False: %d  certificaciones falsas: %d  %s" % (nT, nF, bad, check("C", bad, 0)))

# ---------- D. de punta a punta con certify_sup_below (usa exacto.py de los autores) ---------------------------------
print("D. certify_sup_below en subespacios con supremo conocido")
al = Fr(3, 8)
# D1: dimension 1, sup exacto = 235/192
for dc, esp in ((Fr(0), False), (Fr(1, 10**9), True), (Fr(-1, 10**9), False)):
    ok, st = C.certify_sup_below([{(1, 1): 1}], al, Fr(235, 192) + dc, verbose=False)
    print("   span{e11}, c = 235/192 %+.0e -> %s (esperado %s) %s" % (float(dc), ok, esp, check("D1", ok, esp)))
# D2: modos puros ortogonales: el sup en span{e_mn} es >= max de los R de cada modo (formula cerrada)
def Rmodo(m, n): return (al * m * m)**2 + n**4 + Fr(2, 9) * al * m * m * n * n
for modos in ([(1, 1), (2, 1), (3, 1)], [(1, 1), (1, 2), (3, 1)], [(2, 1), (1, 2)], [(1, 1), (2, 2), (3, 3)]):
    fs = [{mn: 1} for mn in modos]; top = max(Rmodo(*mn) for mn in modos)
    ok1, _ = C.certify_sup_below(fs, al, top, verbose=False)                    # c = valor alcanzado: debe fallar
    ok2, _ = C.certify_sup_below(fs, al, top * Fr(999999, 1000000), verbose=False)
    print("   span%s: c = max R(modo) = %s -> %s ; c*(1-1e-6) -> %s  %s %s" % (modos, top, ok1, ok2, check("D2a", ok1, False), check("D2b", ok2, False)))
# D3: funciones linealmente DEPENDIENTES: nunca debe certificar, para ningun c
fs = [{(1, 1): 1, (2, 1): 3}, {(1, 2): 2, (3, 1): -1}, {(1, 1): 2, (2, 1): 6, (1, 2): 2, (3, 1): -1}]
for c in (Fr(10), Fr(10**6)):
    ok, st = C.certify_sup_below(fs, al, c, verbose=False)
    print("   tres funciones dependientes, c = %s -> %s (esperado False) %s" % (c, ok, check("D3", ok, False)))
# D4: c absurdamente chico / negativo
fs = [{(1, 1): 1}, {(2, 1): 1}, {(3, 1): 1}]
for c in (Fr(0), Fr(-5), Fr(1)):
    ok, st = C.certify_sup_below(fs, al, c, verbose=False)
    print("   span{e11,e21,e31}, c = %s -> %s (esperado False) %s" % (c, ok, check("D4", ok, False)))

print()
print("RESUMEN: fallos =", fallos if fallos else "ninguno")
sys.exit(1 if fallos else 0)
