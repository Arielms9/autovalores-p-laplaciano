"""Verificador EXACTO y autonomo (solo biblioteca estandar) del certificado de suma de cuadrados.

Lee el subespacio, recalcula N(s), D(s) con laurent_exacto.py (revisor), lee la matriz racional Q guardada y comprueba:
  (1) z(s)^T Q z(s) == (c*D(s) - N(s))/escala  como polinomios, con z = (s1^2, s2^2, s3^2, s1 s2, s1 s3, s2 s3), escala > 0;
  (2) Q es definida positiva (los 6 pivotes de la eliminacion simetrica exacta son > 0).
Conclusion: c*D(s) - N(s) > 0 para todo s != 0, es decir sup_{V\\0} R_4/pi^4 < c.   Sin punto flotante.
Uso: python3 verifica_sos.py subespacio.json certificado_sos.json"""
import sys, json
from fractions import Fraction as Fr
sys.dont_write_bytecode = True
import laurent_exacto as L
funcs, alpha = L.cargar(sys.argv[1])
cert = json.load(open(sys.argv[2]))
c = Fr(cert["c"]); sc = Fr(cert["escala"]); Q = [[Fr(x) for x in row] for row in cert["Q"]]
assert len(funcs) == 3 and sc > 0 and len(Q) == 6 and all(len(r) == 6 for r in Q)
assert all(Q[i][j] == Q[j][i] for i in range(6) for j in range(6)), "Q no simetrica"
cN, cD = L.formas(funcs, alpha)
P = {e: (c * cD.get(e, 0) - cN.get(e, 0)) / sc for e in set(cN) | set(cD)}
Z = [(2, 0, 0), (0, 2, 0), (0, 0, 2), (1, 1, 0), (1, 0, 1), (0, 1, 1)]
ident = {}
for i in range(6):
    for j in range(6):
        e = tuple(a + b for a, b in zip(Z[i], Z[j])); ident[e] = ident.get(e, Fr(0)) + Q[i][j]
ok_id = all(ident.get(e, Fr(0)) == P.get(e, Fr(0)) for e in set(ident) | set(P))
A = [r[:] for r in Q]; piv = []
for k in range(6):
    d = A[k][k]; piv.append(d)
    if d <= 0: break
    for i in range(k + 1, 6):
        f = A[i][k] / d
        for j in range(k, 6): A[i][j] -= f * A[k][j]
ok_pd = len(piv) == 6 and all(d > 0 for d in piv)
print("alpha =", alpha, " c =", c, "=", float(c))
print("identidad polinomial exacta:", ok_id)
print("pivotes (aprox.):", ["%.4g" % float(d) for d in piv])
print("Q definida positiva (exacto):", ok_pd)
print("VERIFICADO: sup_V R_4/pi^4 < %s : %s" % (c, ok_id and ok_pd))
sys.exit(0 if ok_id and ok_pd else 1)
