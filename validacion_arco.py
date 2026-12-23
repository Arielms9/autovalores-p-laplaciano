#!/usr/bin/env python3
"""Certifica que el extremo intermedio de G en el autoespacio está separado
del extremo global, en TODO un arco de direcciones.

  v(theta) = cos(theta) v1 + sin(theta) v2,   g(theta) = G(v(theta)).

Caso A (a^2=8/3, v1=(1,2), v2=(3,1)): g(theta) < G(v1) para theta en [theta*, pi/2].
Caso B (a^2=7/5, v1=(3,3), v2=(4,2)): g(theta) > G(v1) para theta en [theta*, pi/2].
Por simetría g(pi - theta) = g(theta), así que vale en [theta*, pi - theta*].

El arco se cubre con intervalos de theta; cada uno entra como una bola de Arb
en los coeficientes, y las cotas valen para todos los theta del intervalo.
Usa validacion_G.py.   Uso: python3 validacion_arco.py A|B
"""
import sys
from fractions import Fraction
from flint import arb
from validacion_G import Funcion, extremos

CASOS = {'A': (Fraction(8, 3), [(1, 2), (3, 1)], Fraction(100094, 100000), -1),
         'B': (Fraction(7, 5), [(3, 3), (4, 2)], Fraction(92875, 100000), +1)}

def G(a2, modos, coef, L=6):
    """Encierro de G con la malla fija de 2^L x 2^L cajas."""
    f = Funcion("", a2, modos, coef); N = range(1 << L); I1 = I2 = arb(0)
    for i in N:
        for j in N:
            I1 += f.caja_I1(L, i, j); I2 += f.caja_I2(L, i, j)
    return I1 - f.lam * I2

if __name__ == "__main__":
    a2, modos, th, signo = CASOS[sys.argv[1]]
    ref = G(a2, modos[:1], [arb(1)], 8)
    print(f"Caso {sys.argv[1]}: G(v1) en {extremos(ref, 3)}")
    fin = Fraction(15708, 10000)                 # > pi/2
    n = int(sys.argv[2]) if len(sys.argv) > 2 else 80
    paso = (fin - th) / n; peor = None; ok = True
    for i in range(n):
        m, r = th + paso * (2 * i + 1) / 2, paso / 2
        T = arb(arb(m.numerator) / m.denominator, float(r) * (1 + 1e-9))
        g = G(a2, modos, [T.cos(), T.sin()])
        d = signo * (g - ref)                    # debe ser > 0
        ok &= bool(d > 0)
        lo = float(d.lower()); peor = lo if peor is None else min(peor, lo)
        if not d > 0: print("  falla en", float(m), extremos(g, 3)); break
    print(f"  intervalos: {n};  separación mínima garantizada: {peor:.3f}")
    print("  CERTIFICADO" if ok else "  NO CERTIFICADO"); sys.exit(0 if ok else 1)
