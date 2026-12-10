#!/usr/bin/env python3
"""Validación rigurosa de los valores del funcional G (Tabla 1 de las notas).

Para u = sum_i c_i sin(j_i pi x/a) sin(k_i pi y) en R_a = (0,a) x (0,1), con
||u||_2 = 1 y todos los modos con el mismo autovalor lambda* del Laplaciano,

    G(u) = I1(u) - lambda* I2(u),
    I1(u) = int |grad u|^2 ln|grad u|,     I2(u) = int u^2 ln|u|.

El script encierra I1 e I2 en intervalos con extremos garantizados, usando la
aritmética de bolas de Arb (paquete python-flint): toda operación devuelve una
bola que contiene al resultado exacto, redondeos incluidos.

Método.  El rectángulo se divide en cajas B (centro c, semilados rx, ry).
Si F es de clase C^2 en B, desarrollando primero en x y después en y,

    int_B F  está en  |B| * ( F(c) + rx^2/6 * [Fxx](B) + ry^2/6 * [Fyy](B) ),

donde [Fxx](B), [Fyy](B) son intervalos que contienen a Fxx, Fyy en B (los
términos lineales se cancelan por simetría).  Los integrandos son
F = phi(g), g = |grad u|^2, phi(s) = (s ln s)/2, y F = psi(u), psi(t) = t^2 ln|t|,
que dejan de ser C^2 donde g = 0 o u = 0.  En las cajas que tocan esos
conjuntos (o están demasiado cerca) se usa la cota burda

    int_B F  está en  |B| * [rango de F en B],

que se calcula con la monotonía de phi y psi.  Las cajas con mayor
incertidumbre se subdividen en cuatro hasta que la suma de los radios es
menor que la tolerancia pedida.

Uso:  python3 validacion_G.py [tol_I1 [tol_I2]]     (por defecto 1e-3 y 1e-6)

Requiere python-flint (pip install python-flint).  Con las tolerancias por
defecto tarda unos minutos y usa del orden de 1 GB de memoria.
"""
import heapq
import sys
import time
from fractions import Fraction

from flint import arb, ctx

ctx.prec = 64

PI = arb.pi()
E_M1 = (-arb(1)).exp()             # phi es decreciente en [0, 1/e] y creciente después
E_M12 = (-arb(1) / 2).exp()        # psi es decreciente en [0, e^(-1/2)] y creciente después
MINIMO = -1 / (2 * arb.const_e())  # valor mínimo de phi y de psi


def cuad(x):
    """Bola que contiene a {t^2 : t en x} (y que no baja de 0 salvo redondeo)."""
    lo, hi = x.abs_lower(), x.abs_upper()
    return (lo * lo).union(hi * hi)


def phi(s):
    """(s ln s)/2 para s >= 0 exacto."""
    return arb(0) if s.is_zero() else s * s.log() / 2


def psi(t):
    """t^2 ln t para t >= 0 exacto."""
    return arb(0) if t.is_zero() else t * t * t.log()


def rango(f, lo, hi, tmin):
    """Bola que contiene a f([lo, hi]), con 0 <= lo <= hi exactos, si f es
    decreciente en [0, tmin], creciente en [tmin, oo) y f(tmin) = MINIMO."""
    r = f(lo).union(f(hi))
    if not (hi < tmin or lo > tmin):     # no es seguro que tmin quede fuera
        r = r.union(MINIMO)
    return r


_TRIG = {}


def trig(m, L, i):
    """sin y cos de m*pi*s para s en la celda [i/2^L, (i+1)/2^L] (bolas S, C)
    y en su punto medio (Sm, Cm)."""
    key = (m, L, i)
    v = _TRIG.get(key)
    if v is None:
        den = 1 << (L + 1)
        medio = arb(m * (2 * i + 1)) / den          # exacto
        celda = arb(medio, arb(m) / den)
        S, C = celda.sin_cos_pi()
        Sm, Cm = medio.sin_cos_pi()
        v = _TRIG[key] = (S, C, Sm, Cm)
    return v


class Funcion:
    """u = sum_i coef_i * (2/sqrt(a)) sin(j_i pi x/a) sin(k_i pi y), a^2 = a2."""

    def __init__(self, nombre, a2, modos, coef):
        self.nombre = nombre
        a2 = Fraction(a2)
        lams = {Fraction(j * j) / a2 + k * k for j, k in modos}
        assert len(lams) == 1, "los modos no tienen el mismo autovalor"
        self.lam_sobre_pi2 = lams.pop()
        self.lam = PI * PI * self.lam_sobre_pi2.numerator / self.lam_sobre_pi2.denominator
        self.a = (arb(a2.numerator) / a2.denominator).sqrt()
        norma = 2 / self.a.sqrt()
        self.modos = modos
        self.K = []                       # constantes c*al^p*be^q por modo
        for (j, k), c in zip(modos, coef):
            c = c * norma
            al, be = j * PI / self.a, k * PI
            self.K.append(dict(
                c=c, a=c * al, b=c * be,
                aa=c * al * al, ab=c * al * be, bb=c * be * be,
                aaa=c * al ** 3, aab=c * al * al * be, abb=c * al * be * be, bbb=c * be ** 3))

    def _geom(self, L):
        area = self.a / (1 << (2 * L))
        rx = self.a / (1 << (L + 1))
        ry = arb(1) / (1 << (L + 1))
        return area, rx * rx / 6, ry * ry / 6

    # ---- I2: F = psi(u) = u^2 ln|u| ------------------------------------
    def caja_I2(self, L, i, j):
        area, qx, qy = self._geom(L)
        u = ux = uy = uxx = uyy = uc = arb(0)
        for (jm, km), K in zip(self.modos, self.K):
            Sx, Cx, Sxm, _ = trig(jm, L, i)
            Sy, Cy, Sym, _ = trig(km, L, j)
            SS = Sx * Sy
            u += K['c'] * SS
            ux += K['a'] * (Cx * Sy)
            uy += K['b'] * (Sx * Cy)
            uxx -= K['aa'] * SS
            uyy -= K['bb'] * SS
            uc += K['c'] * (Sxm * Sym)
        lo, hi = u.abs_lower(), u.abs_upper()
        E = rango(psi, lo, hi, E_M12)
        if lo > 0:                        # u no se anula en la caja: F es C^2
            lnu = lo.log().union(hi.log())
            p1 = u * (2 * lnu + 1)        # psi'(u)
            p2 = 2 * lnu + 3              # psi''(u)
            Fxx = p1 * uxx + p2 * cuad(ux)
            Fyy = p1 * uyy + p2 * cuad(uy)
            E1 = psi(abs(uc)) + qx * Fxx + qy * Fyy
            if E1.rad() < E.rad():
                E = E1
        return area * E

    # ---- I1: F = phi(g), g = |grad u|^2 --------------------------------
    def caja_I1(self, L, i, j):
        area, qx, qy = self._geom(L)
        z = arb(0)
        ux = uy = uxx = uxy = uyy = uxxx = uxxy = uxyy = uyyy = uxc = uyc = z
        for (jm, km), K in zip(self.modos, self.K):
            Sx, Cx, Sxm, Cxm = trig(jm, L, i)
            Sy, Cy, Sym, Cym = trig(km, L, j)
            SS, CS, SC, CC = Sx * Sy, Cx * Sy, Sx * Cy, Cx * Cy
            ux += K['a'] * CS
            uy += K['b'] * SC
            uxx -= K['aa'] * SS
            uxy += K['ab'] * CC
            uyy -= K['bb'] * SS
            uxxx -= K['aaa'] * CS
            uxxy -= K['aab'] * SC
            uxyy -= K['abb'] * CS
            uyyy -= K['bbb'] * SC
            uxc += K['a'] * (Cxm * Sym)
            uyc += K['b'] * (Sxm * Cym)
        g = cuad(ux) + cuad(uy)
        lo, hi = g.lower(), g.upper()
        if not lo > 0:
            lo = arb(0)                   # g >= 0 siempre
        E = rango(phi, lo, hi, E_M1)
        if lo > 0:                        # el gradiente no se anula: F es C^2
            g = lo.union(hi)
            lng = lo.log().union(hi.log())
            p1 = (lng + 1) / 2            # phi'(g)
            p2 = 1 / (2 * g)              # phi''(g)
            gx = 2 * (ux * uxx + uy * uxy)
            gy = 2 * (ux * uxy + uy * uyy)
            gxx = 2 * (cuad(uxx) + ux * uxxx + cuad(uxy) + uy * uxxy)
            gyy = 2 * (cuad(uxy) + ux * uxyy + cuad(uyy) + uy * uyyy)
            Fxx = p1 * gxx + p2 * cuad(gx)
            Fyy = p1 * gyy + p2 * cuad(gy)
            gc = uxc * uxc + uyc * uyc
            E1 = gc * gc.log() / 2 + qx * Fxx + qy * Fyy
            if E1.rad() < E.rad():
                E = E1
        return area * E


def integra(caja, tol, L0=3):
    """Suma de las bolas de todas las cajas, refinando hasta radio total < tol.
    Devuelve (bola, número de cajas, nivel máximo)."""
    monton, total, n = [], 0.0, 0
    for i in range(1 << L0):
        for j in range(1 << L0):
            E = caja(L0, i, j)
            r = float(E.rad())
            total += r
            heapq.heappush(monton, (-r, L0, i, j, E))
    while total > tol:
        # se refinan de una vez las cajas que acumulan la mitad del error
        lote, acum, objetivo = [], 0.0, total / 2
        while monton and acum < objetivo:
            it = heapq.heappop(monton)
            lote.append(it)
            acum -= it[0]
        total -= acum
        for _, L, i, j, _E in lote:
            for di in (0, 1):
                for dj in (0, 1):
                    E = caja(L + 1, 2 * i + di, 2 * j + dj)
                    r = float(E.rad())
                    total += r
                    heapq.heappush(monton, (-r, L + 1, 2 * i + di, 2 * j + dj, E))
        n += 1
        if n % 20 == 0:   # el total en coma flotante solo guía el refinamiento
            total = sum(-it[0] for it in monton)
    S = arb(0)
    for it in monton:
        S += it[4]
    return S, len(monton), max(it[1] for it in monton)


def extremos(x, d=6):
    """Cotas decimales garantizadas de la bola x: '[inf, sup]' con d decimales."""
    p = 10 ** d
    lo = int((x.lower() * p).lower().floor().unique_fmpz())
    hi = int((x.upper() * p).upper().ceil().unique_fmpz())

    def dec(n):
        s, n = ("-" if n < 0 else ""), abs(n)
        return f"{s}{n // p}.{n % p:0{d}d}"
    return f"[{dec(lo)}, {dec(hi)}]"


def G_validado(f, tol1, tol2, verbose=True):
    t0 = time.time()
    I1, n1, L1 = integra(f.caja_I1, tol1)
    I2, n2, L2 = integra(f.caja_I2, tol2)
    G = I1 - f.lam * I2
    if verbose:
        print(f"  {f.nombre}")
        print(f"    I1 en {extremos(I1)}   ({n1} cajas, nivel máx. {L1})")
        print(f"    I2 en {extremos(I2, 8)}   ({n2} cajas, nivel máx. {L2})")
        if len(f.modos) == 1:
            # para un modo puro, I2 = 1 - ln 2 - (ln a)/2 (forma cerrada)
            exacto = 1 - arb(2).log() - f.a.log() / 2
            assert I2.contains(exacto), "¡I2 no contiene al valor exacto!"
            print(f"       (forma cerrada 1 - ln 2 - (ln a)/2 = {exacto.str(12, radius=False)}: dentro)")
        print(f"    G  en {extremos(G)}   [{time.time() - t0:.0f} s]")
        sys.stdout.flush()
    return G


def theta(num, den):
    t = arb(num) / den
    return [t.cos(), t.sin()]


if __name__ == "__main__":
    tol1 = float(sys.argv[1]) if len(sys.argv) > 1 else 1e-3
    tol2 = float(sys.argv[2]) if len(sys.argv) > 2 else 1e-6
    uno = [arb(1)]
    r2 = 1 / arb(2).sqrt()
    ok = True

    print(f"Precisión de trabajo: {ctx.prec} bits; tolerancias {tol1:g} (I1), {tol2:g} (I2)\n")

    print("Caso A: a^2 = 8/3, modos (1,2) y (3,1), theta* = 1.00094")
    mA = [(1, 2), (3, 1)]
    GA1 = G_validado(Funcion("v1 = modo (1,2)", Fraction(8, 3), mA[:1], uno), tol1, tol2)
    GA2 = G_validado(Funcion("v2 = modo (3,1)", Fraction(8, 3), mA[1:], uno), tol1, tol2)
    GAs = G_validado(Funcion("v* = cos(theta*) v1 + sin(theta*) v2", Fraction(8, 3), mA,
                             theta(100094, 100000)), tol1, tol2)
    a = bool(GAs < GA2) and bool(GA2 < GA1)
    ok &= a
    print(f"  G(v*) < G(v2) < G(v1): {'CERTIFICADO' if a else 'NO CERTIFICADO'}")
    print(f"  G(v2) - G(v*) en {extremos(GA2 - GAs, 4)},  G(v1) - G(v2) en {extremos(GA1 - GA2, 4)}\n")

    print("Caso B: a^2 = 7/5, modos (3,3) y (4,2), theta* = 0.92875")
    mB = [(3, 3), (4, 2)]
    GB1 = G_validado(Funcion("v1 = modo (3,3)", Fraction(7, 5), mB[:1], uno), tol1, tol2)
    GB2 = G_validado(Funcion("v2 = modo (4,2)", Fraction(7, 5), mB[1:], uno), tol1, tol2)
    GBs = G_validado(Funcion("v* = cos(theta*) v1 + sin(theta*) v2", Fraction(7, 5), mB,
                             theta(92875, 100000)), tol1, tol2)
    b = bool(GB1 < GB2) and bool(GB2 < GBs)
    ok &= b
    print(f"  G(v1) < G(v2) < G(v*): {'CERTIFICADO' if b else 'NO CERTIFICADO'}")
    print(f"  G(v*) - G(v2) en {extremos(GBs - GB2, 4)},  G(v2) - G(v1) en {extremos(GB2 - GB1, 4)}\n")

    print("Cuadrado: a = 1, modos (2,1) y (1,2)")
    mC = [(2, 1), (1, 2)]
    GC1 = G_validado(Funcion("semicuadrado: modo (2,1)", 1, mC[:1], uno), tol1, tol2)
    GCd = G_validado(Funcion("diagonal: (modo (2,1) + modo (1,2))/sqrt(2)", 1, mC, [r2, r2]),
                     tol1, tol2)
    c = bool(GCd < GC1)
    ok &= c
    print(f"  G(diagonal) < G(semicuadrado): {'CERTIFICADO' if c else 'NO CERTIFICADO'}")
    print(f"  G(semicuadrado) - G(diagonal) en {extremos(GC1 - GCd, 4)}\n")

    print("TODAS LAS DESIGUALDADES CERTIFICADAS" if ok else "ALGUNA DESIGUALDAD NO SE CERTIFICÓ")
    sys.exit(0 if ok else 1)
