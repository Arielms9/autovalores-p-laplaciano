"""Implementacion INDEPENDIENTE (revisor) de las formas cuarticas exactas N(s), D(s).

No importa exacto.py ni certifica.py.  Metodo distinto al de los autores:
polinomios de Laurent en z = e^{iX}, w = e^{iY} y "termino constante".

  sin(mX) = (z^m - z^-m)/(2i),   cos(mX) = (z^m + z^-m)/2.
  U_i :=  sum c (z^m - z^-m)(w^n - w^-n)   = -4 u_i
  A_i :=  sum c m (z^m + z^-m)(w^n - w^-n) = 4i d_X u_i
  B_i :=  sum c n (z^m - z^-m)(w^n + w^-n) = 4i d_Y u_i
  alpha = p/q:   alpha u_X^i u_X^j + u_Y^i u_Y^j = -(p A_i A_j + q B_i B_j)/(16 q) =: -E_ij/(16 q)

Para g polinomio trigonometrico par en X y en Y:
  int_{[0,pi]^2} g = (1/4) int_{[0,2pi]^2} g = pi^2 * CT(g)      (CT = coeficiente de z^0 w^0).
Por lo tanto, para u = sum_i s_i u_i,
  Dt(s)/pi^2 = sum_{ijkl} s_i s_j s_k s_l CT(U_i U_j U_k U_l) / 256
  Nt(s)/pi^2 = sum_{ijkl} s_i s_j s_k s_l CT(E_ij E_kl) / (256 q^2)
La suma es sobre las 3^4 tuplas ORDENADAS: no hay ninguna convencion de factor 2.
Todo con enteros de Python y Fraction.
"""
import json, sys, itertools
from fractions import Fraction as Fr


def cargar(path):
    d = json.load(open(path))
    funcs = [{tuple(int(t) for t in k.split(",")): int(v) for k, v in f.items()} for f in d["funcs"]]
    return funcs, Fr(d["alpha"])


def laurent(f, kind):
    """kind: 'U', 'A' o 'B' (ver docstring)."""
    out = {}
    for (m, n), c in f.items():
        assert m >= 1 and n >= 1
        if kind == 'U':
            w, sx, sy = c, -1, -1
        elif kind == 'A':
            w, sx, sy = c * m, +1, -1
        else:
            w, sx, sy = c * n, -1, +1
        for (k, ex) in ((m, 1), (-m, sx)):
            for (l, ey) in ((n, 1), (-n, sy)):
                out[(k, l)] = out.get((k, l), 0) + w * ex * ey
    return out


def mul(P, Q):
    out = {}
    for (k, l), v in P.items():
        for (k2, l2), v2 in Q.items():
            key = (k + k2, l + l2)
            out[key] = out.get(key, 0) + v * v2
    return out


def comb(a, P, b, Q):
    out = {}
    for k, v in P.items():
        out[k] = out.get(k, 0) + a * v
    for k, v in Q.items():
        out[k] = out.get(k, 0) + b * v
    return out


def ct_prod(P, Q):
    """termino constante de P*Q"""
    s = 0
    for (k, l), v in P.items():
        w = Q.get((-k, -l))
        if w is not None:
            s += v * w
    return s


def formas(funcs, alpha):
    """Devuelve (cN, cD): dict {exponentes: Fraction} con Nt(s)/pi^2 y Dt(s)/pi^2."""
    alpha = Fr(alpha)
    p, q = alpha.numerator, alpha.denominator
    k = len(funcs)
    U = [laurent(f, 'U') for f in funcs]
    A = [laurent(f, 'A') for f in funcs]
    B = [laurent(f, 'B') for f in funcs]
    UU, EE = {}, {}
    for i in range(k):
        for j in range(i, k):
            UU[(i, j)] = UU[(j, i)] = mul(U[i], U[j])
            EE[(i, j)] = EE[(j, i)] = comb(p, mul(A[i], A[j]), q, mul(B[i], B[j]))
    # cache de terminos constantes por par de pares
    ctU, ctE = {}, {}
    cN, cD = {}, {}
    for idx in itertools.product(range(k), repeat=4):
        i, j, a, b = idx
        key = (min(i, j), max(i, j), min(a, b), max(a, b))
        if key not in ctU:
            ctU[key] = ct_prod(UU[(i, j)], UU[(a, b)])
            ctE[key] = ct_prod(EE[(i, j)], EE[(a, b)])
        e = [0] * k
        for t in idx:
            e[t] += 1
        e = tuple(e)
        cD[e] = cD.get(e, 0) + Fr(ctU[key], 256)
        cN[e] = cN.get(e, 0) + Fr(ctE[key], 256 * q * q)
    return cN, cD


def rayleigh(f, alpha):
    cN, cD = formas([f], alpha)
    return cN[(4,)] / cD[(4,)]


def evalua(co, s):
    tot = 0
    for e, v in co.items():
        t = v
        for x, kk in zip(s, e):
            t = t * x ** kk
        tot += t
    return tot


if __name__ == "__main__":
    path = sys.argv[1]
    out = sys.argv[2]
    funcs, alpha = cargar(path)
    cN, cD = formas(funcs, alpha)
    json.dump({"alpha": str(alpha),
               "N": {",".join(map(str, e)): str(v) for e, v in sorted(cN.items())},
               "D": {",".join(map(str, e)): str(v) for e, v in sorted(cD.items())}},
              open(out, "w"), indent=1)
    print("monomios N:", len(cN), " D:", len(cD))
    for i in range(len(funcs)):
        e = tuple(4 if t == i else 0 for t in range(len(funcs)))
        r = cN[e] / cD[e]
        print("R_4(u_%d)/pi^4 = %.15f" % (i + 1, float(r)))
