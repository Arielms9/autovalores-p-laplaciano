"""Certificado INDEPENDIENTE y EXACTO de positividad:  P(s) = c*D(s) - N(s) > 0 para todo s != 0.

Metodo totalmente distinto al de certifica.py (subdivision): suma de cuadrados.
Con z(s) = (s1^2, s2^2, s3^2, s1 s2, s1 s3, s2 s3), se busca una matriz simetrica RACIONAL Q (6x6) con
    (1)  z(s)^T Q z(s) == P(s)   como polinomios (identidad exacta, comprobada coeficiente a coeficiente),
    (2)  Q definida positiva     (comprobado exactamente: pivotes de la eliminacion LDL^T en Fraction, todos > 0).
Entonces P(s) = z^T Q z > 0 si z(s) != 0, es decir si s != 0.
(Por el teorema de Hilbert toda cuartica ternaria no negativa es suma de cuadrados, asi que el metodo no
pierde nada.)  La busqueda de Q usa punto flotante (6 parametros libres, se maximiza el autovalor minimo);
la VERIFICACION es exacta y no depende de como se hallo Q.
Usa las formas cuarticas del revisor (laurent_exacto.py), no las de los autores.
Uso: python3 sos_certificado.py formas.json c [salida.json]
"""
import sys, json
from fractions import Fraction as Fr
import numpy as np
from scipy.optimize import minimize

forms = json.load(open(sys.argv[1])); c = Fr(sys.argv[2])
keys = set(forms["N"]) | set(forms["D"])
P = {tuple(int(t) for t in k.split(",")): c * Fr(forms["D"].get(k, "0")) - Fr(forms["N"].get(k, "0")) for k in keys}
# normalizacion positiva (no cambia el signo): dividir por el coeficiente de D mas grande
sc = max(Fr(v) for v in forms["D"].values()); assert sc > 0
P = {e: v / sc for e, v in P.items()}
Z = [(2, 0, 0), (0, 2, 0), (0, 0, 2), (1, 1, 0), (1, 0, 1), (0, 1, 1)]
g = lambda e: P.get(e, Fr(0))

def Qmat(t, F=Fr):
    """Matriz de Gram general: 6 parametros libres t = (Q12, Q13, Q23, Q16, Q25, Q34)."""
    t = [F(x) for x in t]
    h = F(1) / F(2)
    Q = [[F(0)] * 6 for _ in range(6)]
    def put(i, j, v): Q[i][j] = v; Q[j][i] = v
    put(0, 0, F(g((4, 0, 0)))); put(1, 1, F(g((0, 4, 0)))); put(2, 2, F(g((0, 0, 4))))
    put(0, 3, h * F(g((3, 1, 0)))); put(0, 4, h * F(g((3, 0, 1))))
    put(1, 3, h * F(g((1, 3, 0)))); put(1, 5, h * F(g((0, 3, 1))))
    put(2, 4, h * F(g((1, 0, 3)))); put(2, 5, h * F(g((0, 1, 3))))
    put(0, 1, t[0]); put(3, 3, F(g((2, 2, 0))) - 2 * t[0])
    put(0, 2, t[1]); put(4, 4, F(g((2, 0, 2))) - 2 * t[1])
    put(1, 2, t[2]); put(5, 5, F(g((0, 2, 2))) - 2 * t[2])
    put(0, 5, t[3]); put(3, 4, h * F(g((2, 1, 1))) - t[3])
    put(1, 4, t[4]); put(3, 5, h * F(g((1, 2, 1))) - t[4])
    put(2, 3, t[5]); put(4, 5, h * F(g((1, 1, 2))) - t[5])
    return Q

def expand(Q):
    out = {}
    for i in range(6):
        for j in range(6):
            e = tuple(a + b for a, b in zip(Z[i], Z[j]))
            out[e] = out.get(e, Fr(0)) + Q[i][j]
    return out

def pivotes(Q):
    """pivotes de la eliminacion gaussiana simetrica sin pivoteo (exacta). Q es PD sii todos > 0."""
    A = [row[:] for row in Q]; n = len(A); piv = []
    for k in range(n):
        d = A[k][k]; piv.append(d)
        if d <= 0: return piv, False
        for i in range(k + 1, n):
            f = A[i][k] / d
            for j in range(k, n): A[i][j] -= f * A[k][j]
    return piv, True

lam = lambda t: np.linalg.eigvalsh(np.array(Qmat(t, float)))[0]
best = None
rng = np.random.default_rng(0)
for trial in range(12):
    t0 = np.zeros(6) if trial == 0 else rng.normal(size=6) * 0.3
    r = minimize(lambda t: -lam(t), t0, method="Nelder-Mead", options=dict(xatol=1e-12, fatol=1e-14, maxiter=20000, maxfev=20000))
    r = minimize(lambda t: -lam(t), r.x, method="Powell", options=dict(xtol=1e-12, ftol=1e-14, maxiter=20000))
    if best is None or -r.fun > best[0]: best = (-r.fun, r.x)
print("busqueda flotante: mejor autovalor minimo de Q = %.6e (norma de Q ~ %.3e)" % (best[0], np.abs(np.array(Qmat(best[1], float))).max()))
t = [Fr(float(x)).limit_denominator(10**9) for x in best[1]]
Q = Qmat(t)
ident = expand(Q)
ok_id = all(ident.get(e, Fr(0)) == P.get(e, Fr(0)) for e in set(ident) | set(P))
piv, ok_pd = pivotes(Q)
print("c =", c, "=", float(c))
print("identidad exacta z^T Q z == P:", ok_id)
print("pivotes exactos (float):", [float(x) for x in piv])
print("Q definida positiva (exacto):", ok_pd)
print("CERTIFICADO SOS:", ok_id and ok_pd)
if len(sys.argv) > 3:
    json.dump({"c": str(c), "escala": str(sc), "t": [str(x) for x in t], "Q": [[str(x) for x in row] for row in Q],
               "ok": bool(ok_id and ok_pd)}, open(sys.argv[3], "w"), indent=1)
sys.exit(0 if (ok_id and ok_pd) else 1)
