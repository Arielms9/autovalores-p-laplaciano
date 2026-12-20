"""Cota inferior EXACTA de sup_V R_4/pi^4: evalua N/D (formas del revisor, Fraction) en un punto racional
cercano al maximizador numerico, y comprueba el mismo punto por cuadratura fisica (flotante).
Sirve para (a) acotar el supremo por los dos lados junto con sos_certificado.py y (b) saber con certeza
para que valores de c el certificador de los autores DEBE fallar.
Uso: python3 cota_inferior_sup.py subespacio.json formas.json sup.json"""
import sys, json
from fractions import Fraction as Fr
forms = json.load(open(sys.argv[2])); sup = json.load(open(sys.argv[3]))
s = [Fr(x).limit_denominator(10**6) for x in sup["s"]]
def ev(co):
    tot = Fr(0)
    for e, v in co.items():
        t = Fr(v)
        for x, k in zip(s, map(int, e.split(","))): t *= x**k
        tot += t
    return tot
N, D = ev(forms["N"]), ev(forms["D"])
q = N / D
print("punto racional s =", [str(x) for x in s])
print("N/D exacto en s = %.15f" % float(q))
for c in ("95310/10000", "953104/100000", "9531047/1000000", "953105/100000", "1907/200"):
    print("   N/D > %s ? %s" % (c, q > Fr(c)))
# cuadratura fisica en el mismo punto
import subprocess, numpy as np
sys.argv = [sys.argv[0], sys.argv[1], sys.argv[2]]
import cuadratura as Q
T = Q.tablas(300, 200)
print("cuadratura GL 300x200 en s: %.15f" % Q.R4(np.array([float(x) for x in s]), T))
