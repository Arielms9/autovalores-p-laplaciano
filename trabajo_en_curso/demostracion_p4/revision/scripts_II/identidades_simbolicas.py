"""Revision pieza (II): identidades usadas en el argumento, verificadas simbolicamente (sympy) y numericamente.
 1. Pade [2/2] de ln(1+x): R(x) = x(6+3x)/(6+6x+x^2);  d/dx [ln(1+x) - R(x)] = x^4/((1+x)(6+6x+x^2)^2) >= 0, y vale 0 en 0.
 2. Integral de 1/Phi en una celda con Phi afin: len*ln(hi/lo)/(hi-lo) = len*ln(1+x)/(lo*x), x = (hi-lo)/lo.
 3. Young: 4ab <= a^4 + 3 b^(4/3) (a,b >= 0), con igualdad sii b = a^3.
 4. Convexidad de (s^2+t^2)^(2/3): hessiano semidefinido positivo fuera del origen.
 5. Constantes del lema en 1D: int_0^inf ds/(K+3 s^(4/3)) = 1/2 con K = 3 pi^4/4 (primer autovalor 1D del 4-laplaciano
    en (0,1)), es decir el lema es exacto en 1D; y la cota anisotropica (2379/256) pi^4.
 6. L1/2 = sqrt(2/27).
"""
import sympy as sp
import numpy as np
from mpmath import mp, mpf, quad, inf, pi as mpi
x, a, b, s, t, L, lo, hi = sp.symbols("x a b s t L lo hi", positive=True)

R = x * (6 + 3 * x) / (6 + 6 * x + x**2)
d = sp.simplify(sp.diff(sp.log(1 + x) - R, x) - x**4 / ((1 + x) * (6 + 6 * x + x**2)**2))
print("1. derivada de ln(1+x) - R(x) menos x^4/((1+x)(6+6x+x^2)^2)  =", d, " ; (ln(1+x)-R)(0) =", (sp.log(1 + x) - R).subs(x, 0))
print("   serie de ln(1+x) - R(x):", sp.series(sp.log(1 + x) - R, x, 0, 8))
print("   R es el Pade [2/2]:", sp.series(R, x, 0, 5), " vs ", sp.series(sp.log(1 + x), x, 0, 5))
xs = np.concatenate([np.logspace(-8, 8, 2001)])
mp.dps = 40
print("   min numerico de ln(1+x) - R(x) en [1e-8, 1e8]:", min(mp.log(1 + mpf(float(v))) - mpf(float(v)) * (6 + 3 * mpf(float(v))) / (6 + 6 * mpf(float(v)) + mpf(float(v))**2) for v in xs))

I = sp.integrate(1 / (lo + (hi - lo) * s / L), (s, 0, L))
print("2. int_0^L ds/(lo + (hi-lo)s/L) - L ln(hi/lo)/(hi-lo) =", sp.simplify(I - L * sp.log(hi / lo) / (hi - lo)))
print("   (por simetria s -> L-s da lo mismo si Phi decrece de hi a lo)")

f = a**4 + 3 * b**sp.Rational(4, 3) - 4 * a * b
print("3. Young: valor en b = a^3:", sp.simplify(f.subs(b, a**3)), "; d/db =", sp.simplify(sp.diff(f, b)), " (se anula solo en b = a^3; d2/db2 > 0)")
rng = np.random.default_rng(0); A = rng.uniform(0, 5, 10**6); B = rng.uniform(0, 200, 10**6)
print("   min numerico de a^4 + 3 b^(4/3) - 4ab en 1e6 puntos:", (A**4 + 3 * B**(4 / 3) - 4 * A * B).min())

F = (s**2 + t**2)**sp.Rational(2, 3)
H = sp.hessian(F, (s, t))
print("4. hessiano de (s^2+t^2)^(2/3): det =", sp.factor(sp.simplify(H.det())), "; traza =", sp.factor(sp.simplify(H.trace())))

K = 3 * mpi**4 / 4
print("5. int_0^inf ds/(K + 3 s^(4/3)), K = 3pi^4/4:", quad(lambda u: 1 / (K + 3 * u**(mpf(4) / 3)), [0, 1, 100, 10**4, 10**8, inf]), " (debe ser 0.5)")
print("   cota anisotropica K (1 + (27/8)^2) / pi^4 =", sp.Rational(3, 4) * (1 + sp.Rational(27, 8)**2), "=", sp.Rational(2379, 256), "->", float(sp.Rational(2379, 256) * sp.pi**4))
print("6. (sqrt(8/3)/3/2)^2 =", sp.nsimplify((sp.sqrt(sp.Rational(8, 3)) / 3 / 2)**2))
print("   355/113 - pi =", sp.N(sp.Rational(355, 113) - sp.pi, 20), ";  (1907/200) pi^4 =", sp.N(sp.Rational(1907, 200) * sp.pi**4, 15),
      ";  934.123974/pi^4 =", sp.N(sp.Rational(467061987, 500000) / sp.pi**4, 12))
