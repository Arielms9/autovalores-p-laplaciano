"""Pruebas cruzadas del metodo de Laurent (revisor) contra:
  (a) forma cerrada a mano:  R_4(sin X sin Y)/pi^4 = alpha^2 + 1 + 2 alpha/9   (=235/192 para alpha=3/8);
  (b) formula cerrada para modo puro (m,n): R/pi^4 = (alpha m^2)^2 + n^4 + (2/9) alpha m^2 n^2;
  (c) exacto.py de los autores, en subespacios aleatorios de dimension 1..4, con alpha racional aleatorio
      (igualdad EXACTA de todos los coeficientes).
Uso: python3 prueba_cruzada.py DIR_AUTORES"""
import sys, random
from fractions import Fraction as Fr
sys.dont_write_bytecode = True
import laurent_exacto as L
al = Fr(3, 8)
r = L.rayleigh({(1, 1): 1}, al)
print("(a) R(e11)/pi^4 =", r, " esperado", al**2 + 1 + 2 * al / 9, r == al**2 + 1 + 2 * al / 9 == Fr(235, 192))
ok = True
for m in range(1, 6):
    for n in range(1, 5):
        for al2 in (Fr(3, 8), Fr(7, 5), Fr(1)):
            ok &= L.rayleigh({(m, n): -3}, al2) == (al2 * m * m)**2 + n**4 + Fr(2, 9) * al2 * m * m * n * n
print("(b) modos puros:", ok)
sys.path.insert(0, sys.argv[1])
import exacto as E
random.seed(12345)
allok = True; cnt = 0
for trial in range(60):
    k = random.randint(1, 4); M = random.randint(1, 6); N = random.randint(1, 5)
    al2 = Fr(random.randint(1, 12), random.randint(1, 12))
    fs = []
    for i in range(k):
        f = {}
        while not f:
            f = {(m, n): random.randint(-9, 9) for m in range(1, M + 1) for n in range(1, N + 1) if random.random() < 0.6}
            f = {kk: v for kk, v in f.items() if v != 0}
        fs.append(f)
    cN, cD = L.formas(fs, al2)
    pairs, TN, TD = E.pair_forms(fs, al2)
    aN = E.quartic_coeffs(pairs, TN, k); aD = E.quartic_coeffs(pairs, TD, k)
    same = all(Fr(cN.get(e, 0)) == Fr(aN.get(e, 0)) for e in set(cN) | set(aN)) and \
           all(Fr(cD.get(e, 0)) == Fr(aD.get(e, 0)) for e in set(cD) | set(aD))
    allok &= same; cnt += 1
    if k == 1:
        allok &= (E.rayleigh_over_pi4(fs[0], al2) == L.rayleigh(fs[0], al2))
print("(c) %d subespacios aleatorios, coincidencia exacta con exacto.py:" % cnt, allok)
