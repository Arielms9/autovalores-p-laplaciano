#!/usr/bin/env python3
"""Rigorous certificate that g(theta) = G(cos(theta) w1 + sin(theta) w2) is a
Morse function with exactly four critical points per period pi, in the cases
A, B and Square (see explicacion.md for the proofs of the bounds used).

  g'(th)  = 2 int [ ln|Dv| Dv.Dz ]  - 2 lam int v z ln|v|
  g''(th) = 2 int [ ln|Dv| (|Dz|^2-|Dv|^2) + (Dv.Dz)^2/|Dv|^2 ]
            - 2 lam int (z^2-v^2) ln|v| - 2 lam

Arithmetic: vectorised ball arithmetic in IEEE double precision (numpy arrays
of midpoints and radii).  +,-,*,/ are correctly rounded by IEEE 754, so the
error of a midpoint is <= 2^-53 |result|; we add 2^-52 |result| to the radius,
multiply every radius by 1+2^-48 (which absorbs the <= 10 rounded operations
on non-negative numbers that produce it) and add 1e-290 (underflow).  sin and
cos come from Arb (python-flint); ln is computed by our own routine with an
explicit error bound (function ln_f); no libm transcendental is trusted.

Usage: python3 validacion_morse.py [A] [B] [S] [--nocheck]
"""
import sys, time, math, platform
from fractions import Fraction
from multiprocessing import Pool
import numpy as np
import flint
from flint import arb, ctx

ctx.prec = 100
EPS, K, TINY = 2.0**-52, 1 + 2.0**-48, 1e-290
INF = np.inf


# ------------------------------------------------------------------ balls
class B:
    __slots__ = ("m", "r")
    __array_ufunc__ = None

    def __init__(s, m, r):
        s.m, s.r = m, r

    def __add__(a, b):
        m = a.m + b.m
        return B(m, (a.r + b.r + EPS * abs(m)) * K + TINY)

    def __sub__(a, b):
        m = a.m - b.m
        return B(m, (a.r + b.r + EPS * abs(m)) * K + TINY)

    def __mul__(a, b):
        m = a.m * b.m
        return B(m, (abs(a.m) * b.r + a.r * (abs(b.m) + b.r) + EPS * abs(m)) * K + TINY)

    def x(a, k):
        """product by an exact double k"""
        m = a.m * k
        return B(m, (a.r * abs(k) + EPS * abs(m)) * K + TINY)

    def take(a, i):
        return B(a.m[i], a.r[i])

    def lo(a):
        return np.nextafter(a.m - a.r, -INF)

    def hi(a):
        return np.nextafter(a.m + a.r, INF)

    def mag(a):                                   # upper bound of |a|
        return np.nextafter(abs(a.m) + a.r, INF)

    def mig(a):                                   # lower bound of |a|, >= 0
        return np.maximum(np.nextafter(abs(a.m) - a.r, -INF), 0.0)


def LH(lo, hi):
    """ball containing [lo,hi]"""
    m = 0.5 * lo + 0.5 * hi
    return B(m, np.maximum(hi - m, m - lo) * K + TINY)


def sq(a):
    l, h = a.mig(), a.mag()
    return LH(np.maximum(np.nextafter(l * l, -INF), 0.0), np.nextafter(h * h, INF))


def inv(a):
    """1/a for balls with a.lo() > 0"""
    return LH(np.nextafter(1 / a.hi(), 0.0), np.nextafter(1 / a.lo(), INF))


def ball(x):
    """Arb ball -> double ball"""
    m = float(x.mid())
    return B(m, float((x - arb(m)).abs_upper()) * K + TINY)


# ln: x = f 2^e (frexp, exact), 1/2 <= f < 1; c = (n+1/2)/512 with n = floor(512 f)
# (exact), t = (f-c)/(f+c), |t| <= 1/1024, ln f = ln c + 2(t+t^3/3+t^5/5) + R, |R| < t^7 < 1e-21.
# All intermediate quantities other than e ln2 are < 1 in absolute value and there
# are < 20 rounded operations, so the total error is < 20*2^-53 + 4*2^-53*|e ln 2|
# < 1e-14 (1 + |e|).
_LNC = np.array([0.0] * 256 + [float((arb(2 * n + 1) / 1024).log().mid()) for n in range(256, 512)])
_LN2 = float(arb(2).log().mid())


def ln_f(x):
    """(approximation, error bound) of ln x for doubles x > 0 (normal)"""
    f, e = np.frexp(x)
    n = np.floor(f * 512).astype(np.int64)
    c = (n + 0.5) / 512
    t = (f - c) / (f + c)
    t2 = t * t
    return e * _LN2 + (_LNC[n] + 2 * t * (1 + t2 * (1 / 3 + t2 / 5))), 1e-14 * (1 + abs(e))


def ln_lo(x):
    """lower bound of ln x, -inf where x <= 1e-280"""
    ok = x > 1e-280
    y, e = ln_f(np.where(ok, x, 1.0))
    return np.where(ok, y - 2 * e, -INF)


def ln_hi(x):
    y, e = ln_f(np.maximum(x, 1e-280))
    return y + 2 * e


def ln_b(a):
    return LH(ln_lo(a.lo()), ln_hi(a.hi()))


# ------------------------------------------ second order jets in one variable
class Jet:
    __slots__ = ("a", "b", "c")

    def __init__(s, a, b, c):
        s.a, s.b, s.c = a, b, c

    def __add__(p, q):
        return Jet(p.a + q.a, p.b + q.b, p.c + q.c)

    def __sub__(p, q):
        return Jet(p.a - q.a, p.b - q.b, p.c - q.c)

    def __mul__(p, q):
        return Jet(p.a * q.a, p.a * q.b + p.b * q.a, p.a * q.c + (p.b * q.b).x(2.0) + p.c * q.a)

    def scal(p, k):
        return Jet(p.a * k, p.b * k, p.c * k)

    def x(p, k):
        return Jet(p.a.x(k), p.b.x(k), p.c.x(k))


def jsq(p):
    return Jet(sq(p.a), (p.a * p.b).x(2.0), (sq(p.b) + p.a * p.c).x(2.0))


def jlog(p, i):
    """ln p, given i = 1/p.a"""
    u = p.b * i
    return Jet(ln_b(p.a), u, p.c * i - sq(u))


def jinv(p, i):
    u = p.b * i
    return Jet(i, B(-(u * i).m, (u * i).r), (sq(u).x(2.0) - p.c * i) * i)


# ------------------------------------------------------------ trigonometry
_TAB = {}


def table(kind, j, p, L, thick):
    """p-th derivative in s of sin(j pi s) (kind 'S') or of U_{j-1}(cos pi s) =
    sin(j pi s)/sin(pi s) = sum cos(m pi s), m = j-1, j-3, ..., 1-j (kind 'U'),
    on the 2^L cells of [0,1] (thick) or at their midpoints"""
    key = (kind, j, p, L, thick)
    if key not in _TAB:
        n = 1 << L
        M, R = np.empty(n), np.empty(n)
        pi = arb.pi()
        if kind == 'S':
            terms = [(1, j, 0)]
        else:
            terms = [(1 if m == 0 else 2, m, 1) for m in range(j - 1, -1, -2)]
        for i in range(n):
            t = arb(0)
            for w, m, q in terms:
                s = arb(2 * i + 1) / (2 * n)
                if thick:
                    s = arb(s, arb(1) / (2 * n))
                S, C = (m * s).sin_cos_pi()
                t += w * (m * pi) ** p * (S, C, -S, -C)[(p + q) % 4]
            b = ball(t)
            M[i], R[i] = b.m, b.r
        _TAB[key] = B(M, R)
    return _TAB[key]


class Case:
    def __init__(s, name, a2, m1, m2, half, N, Lmax2, tau2, Lmax1, tau1):
        s.name, s.a2, s.m1, s.m2 = name, Fraction(a2), m1, m2
        s.half = half                              # partition of [0, half*pi/2]
        s.N = N                                    # number of theta-intervals
        s.par = {2: (Lmax2, tau2), 1: (Lmax1, tau1)}
        l1, l2 = [Fraction(j * j) / s.a2 + k * k for j, k in (m1, m2)]
        assert l1 == l2
        s.lam_q = l1
        s.lam = arb.pi() ** 2 * l1.numerator / l1.denominator
        s.al2 = ball(arb(s.a2.denominator) / s.a2.numerator)     # 1/a^2
        s.lnal2 = ln_lo(np.array([np.nextafter(float(s.al2.m - s.al2.r), 0)]))[0]
        s.s0 = float(s.lam.mid()) / 4               # harmless scaling of |Dv|^2
        j1, k1 = m1
        j2, k2 = m2
        # both modes are, up to a common sign, invariant under the reflection x->a-x
        # (j1,j2 odd) or under the rotation by pi, so that x in (0,a/2) suffices
        assert (j1 % 2 and j2 % 2) or (j1 + k1 - j2 - k2) % 2 == 0
        assert j1 != j2 and k1 != k2
        s.kappa = (Fraction(1, j2) + Fraction(1, k2) - Fraction(1, j1) - Fraction(1, k1)) / 2


def field(kind, cs, i, j, L, thick, p, q, T):
    """d_s^p d_y^q of T[0]*w1 + T[1]*w2, modes without the factor 2/sqrt(a)
    (kind 'S'), or of the same with the factor sin(pi s) sin(pi y) removed ('U')"""
    (j1, k1), (j2, k2) = cs.m1, cs.m2
    A = table(kind, j1, p, L, thick).take(i) * table(kind, k1, q, L, thick).take(j)
    C = table(kind, j2, p, L, thick).take(i) * table(kind, k2, q, L, thick).take(j)
    return A * T[0] + C * T[1]


LFACT = [None] + [ln_hi(np.array([float(math.factorial(k) * 2 ** (k - 1))]))[0] for k in (1, 2, 3)]


def lemma_lower(D, k, h, loss):
    """Lemma 2: lower bound of the mean of ln|f| over the box when |d^k f| >= D.mig(),
    d = derivative along an edge (loss k) or along a diagonal (loss 3k/2)"""
    assert math.frexp(h ** k)[0] == 0.5
    y = ln_lo(D.mig() * h ** k)                     # h = 2^-(L+1), scaling exact
    return np.nextafter(y - LFACT[k] - loss - 1e-12, -INF)


def crude(W, U, l):
    """mean of W*Lambda over the box, where Lambda <= U and mean(Lambda) >= l"""
    fin = np.isfinite(l)
    rho = LH(np.zeros_like(U), np.nextafter(U - np.where(fin, l, U), INF))
    E = W * B(U, 0 * U) - W * rho
    E.r = np.where(fin, E.r, INF)                   # no bound available on this box
    return E


def cell_grad(cs, i, j, L, TT, T0, order, dth):
    """density enclosures for F = (1/2)ln(s) D (order 1) or
    F = (1/2)ln(s)(q-s)+D^2/s (order 2) ; returns (E0, E1): the integral mean at
    theta belongs to E0 + (theta-theta0) E1 for every theta of the interval"""
    h = 2.0 ** -(L + 1)
    f = lambda p, q, T, th=True: field('S', cs, i, j, L, th, p, q, T)
    zT = (B(-TT[1].m, TT[1].r), TT[0])
    z0 = (B(-T0[1].m, T0[1].r), T0[0])
    a2 = cs.al2
    v = {pq: f(*pq, TT) for pq in ((1, 0), (0, 1), (2, 0), (1, 1), (0, 2), (3, 0), (2, 1), (1, 2), (0, 3))}
    z = {pq: f(*pq, zT) for pq in v}
    s = sq(v[1, 0]) * a2 + sq(v[0, 1])
    q = sq(z[1, 0]) * a2 + sq(z[0, 1])
    D = v[1, 0] * z[1, 0] * a2 + v[0, 1] * z[0, 1]
    # --- crude enclosure (Lambda = (1/2) ln(s/s0))
    ls0 = ln_f(np.array([cs.s0]))[0][0]
    hi = np.maximum(s.hi(), 1e-280)
    U = 0.5 * ln_hi(hi) - 0.5 * ls0 + 1e-12
    low = 0.5 * ln_lo(s.lo())
    lx = 0.5 * cs.lnal2 - 1e-12                     # (1/2)ln s >= ln|v_s| + (1/2) ln(1/a^2)
    for add, g in ((lx, (1, 0)), (0.0, (0, 1))):
        for d in ((1, 0), (0, 1)):
            for k in (1, 2):
                w = v[g[0] + k * d[0], g[1] + k * d[1]]
                low = np.maximum(low, add + lemma_lower(w, k, h, k))
    bad = np.flatnonzero(~np.isfinite(low))
    if bad.size and L >= 7:                         # third derivatives, only if needed
        ib, jb = i[bad], j[bad]
        lb = low[bad]
        for add, g in ((lx, (1, 0)), (0.0, (0, 1))):
            for d in ((1, 0), (0, 1)):
                w = field('S', cs, ib, jb, L, True, g[0] + 3 * d[0], g[1] + 3 * d[1], TT)
                lb = np.maximum(lb, add + lemma_lower(w, 3, h, 3))
        low[bad] = lb
    low = np.minimum(low - 0.5 * ls0 - 1e-12, U)
    W = D if order == 1 else q - s
    E0 = crude(W, U, low)
    if order == 2:
        E0 = E0 + LH(np.zeros_like(U), q.hi())      # 0 <= D^2/s <= q
    E1 = B(np.zeros_like(U), np.zeros_like(U))
    # --- second order enclosure where s > 0
    ok = np.flatnonzero(s.lo() > 1e-6)
    if ok.size:
        t = lambda b: b.take(ok)
        res = None
        i0 = inv(t(s))
        for d in ((1, 0), (0, 1)):
            jet = lambda w, g: Jet(*[t(w[g[0] + n * d[0], g[1] + n * d[1]]) for n in (0, 1, 2)])
            vx, vy, zx, zy = jet(v, (1, 0)), jet(v, (0, 1)), jet(z, (1, 0)), jet(z, (0, 1))
            S = jsq(vx).scal(a2) + jsq(vy)
            S.a = t(s)
            DD = (vx * zx).scal(a2) + vy * zy
            lg = jlog(S, i0)
            lg.a = lg.a - B(ls0, 0.0)
            if order == 1:
                F = (lg * DD).x(0.5)
            else:
                Q = jsq(zx).scal(a2) + jsq(zy)
                F = (lg * (Q - S)).x(0.5) + jsq(DD) * jinv(S, i0)
            res = F.c if res is None else res + F.c
        res = res.x(h * h).x(1 / 6)
        res.r = res.r + abs(res.m) * 1e-15
        # value at the centre, theta = theta0
        io, jo = i[ok], j[ok]
        g0 = lambda p, q, T: field('S', cs, io, jo, L, False, p, q, T)
        vx, vy, zx, zy = g0(1, 0, T0), g0(0, 1, T0), g0(1, 0, z0), g0(0, 1, z0)
        s_ = sq(vx) * a2 + sq(vy)
        D_ = vx * zx * a2 + vy * zy
        lg = ln_b(s_) - B(ls0, 0.0)
        if order == 1:
            C = (lg * D_).x(0.5)
        else:
            C = (lg * (sq(zx) * a2 + sq(zy) - s_)).x(0.5) + sq(D_) * inv(s_)
        C = C + res
        if dth > 0:                                 # F_theta over box x interval
            sT, qT, DT = t(s), t(q), t(D)
            lT = ln_b(sT) - B(ls0, 0.0)
            e = DT * i0
            if order == 1:
                Ft = (lT * (qT - sT)).x(0.5) + DT * e
            else:
                w = qT - sT
                Ft = (e * w).x(3.0) - (DT * lT).x(2.0) - (DT * sq(e)).x(2.0)
        else:
            Ft = B(0 * C.m, 0 * C.m)
        merge(E0, E1, ok, C, Ft, dth)
    return E0, E1


def merge(E0, E1, ok, C, Ft, dth):
    """keep the second order enclosure where it is better than the crude one"""
    better = C.r + dth * Ft.r < E0.r[ok]
    b = ok[better]
    E0.m[b], E0.r[b] = C.m[better], C.r[better]
    E1.m[b], E1.r[b] = Ft.m[better], Ft.r[better]


def cell_log(cs, i, j, L, TT, T0, order, dth):
    """same for H = v z ln|P| (order 1), H = (z^2-v^2) ln|P| (order 2), where
    v = sin(pi s) sin(pi y) P, z = sin(pi s) sin(pi y) Q"""
    h = 2.0 ** -(L + 1)
    zT = (B(-TT[1].m, TT[1].r), TT[0])
    z0 = (B(-T0[1].m, T0[1].r), T0[0])
    keys = ((0, 0), (1, 0), (0, 1), (2, 0), (0, 2))
    P = {pq: field('U', cs, i, j, L, True, *pq, TT) for pq in keys}
    v = {pq: field('S', cs, i, j, L, True, *pq, TT) for pq in keys}
    z = {pq: field('S', cs, i, j, L, True, *pq, zT) for pq in keys}
    P11 = field('U', cs, i, j, L, True, 1, 1, TT)
    p = P[0, 0]
    W = v[0, 0] * z[0, 0] if order == 1 else sq(z[0, 0]) - sq(v[0, 0])
    U = ln_hi(np.maximum(p.mag(), 1e-280))
    low = ln_lo(p.mig())
    lap = P[2, 0] + P[0, 2]
    for w, k, loss in ((P[1, 0], 1, 1), (P[0, 1], 1, 1), (P[1, 0] + P[0, 1], 1, 1.5), (P[1, 0] - P[0, 1], 1, 1.5),
                       (P[2, 0], 2, 2), (P[0, 2], 2, 2), (lap + P11.x(2.0), 2, 3), (lap - P11.x(2.0), 2, 3)):
        low = np.maximum(low, lemma_lower(w, k, h, loss))
    low = np.minimum(low, U)
    E0 = crude(W, U, low)
    E1 = B(np.zeros_like(U), np.zeros_like(U))
    ok = np.flatnonzero(p.mig() > 1e-6)
    if ok.size:
        t = lambda b: b.take(ok)
        sg = np.sign(p.m[ok])                       # replace P by |P|
        ap = lambda b: B(t(b).m * sg, t(b).r)
        i0 = inv(ap(p))
        res = None
        for d in ((1, 0), (0, 1)):
            jet = lambda w: Jet(*[t(w[n * d[0], n * d[1]]) for n in (0, 1, 2)])
            V, Z = jet(v), jet(z)
            lg = jlog(Jet(ap(p), ap(P[d]), ap(P[2 * d[0], 2 * d[1]])), i0)
            F = lg * (V * Z if order == 1 else jsq(Z) - jsq(V))
            res = F.c if res is None else res + F.c
        res = res.x(h * h).x(1 / 6)
        res.r = res.r + abs(res.m) * 1e-15
        io, jo = i[ok], j[ok]
        v_, z_ = field('S', cs, io, jo, L, False, 0, 0, T0), field('S', cs, io, jo, L, False, 0, 0, z0)
        p_ = field('U', cs, io, jo, L, False, 0, 0, T0)
        p_ = B(p_.m * sg, p_.r)
        C = (v_ * z_ if order == 1 else sq(z_) - sq(v_)) * ln_b(p_) + res
        if dth > 0:
            Q = field('U', cs, io, jo, L, True, 0, 0, zT)
            e = B(Q.m * sg, Q.r) * i0
            lT, vT, zT_ = ln_b(ap(p)), t(v[0, 0]), t(z[0, 0])
            w = sq(zT_) - sq(vT)
            if order == 1:
                Ft = w * lT + vT * zT_ * e
            else:
                Ft = w * e - (vT * zT_ * lT).x(4.0)
        else:
            Ft = B(0 * C.m, 0 * C.m)
        merge(E0, E1, ok, C, Ft, dth)
    return E0, E1


CHUNK = 8192
MIN1 = 0.25


def integrate(cell, cs, TT, T0, order, dth, L0, Lmax, tau):
    """mean over s in (0,1/2), y in (0,1), as an Arb pair (I0, I1): the value at
    theta is in I0 + (theta-theta0) I1.  Boxes of level L have sides 2^-L and are
    split in four while  (radius * area) > tau  and L < Lmax."""
    n = 1 << L0
    I, J = np.meshgrid(np.arange(n // 2), np.arange(n), indexing='ij')
    I, J = I.ravel(), J.ravel()
    A0 = A1 = arb(0)
    nb = 0
    for L in range(L0, Lmax + 1):
        area = 4.0 ** -L
        ni, nj = [], []
        for c in range(0, I.size, CHUNK):
            i, j = I[c:c + CHUNK], J[c:c + CHUNK]
            E0, E1 = cell(cs, i, j, L, TT, T0, order, dth)
            err = (E0.r + dth * E1.r) * area
            split = ~(err <= tau) if L < Lmax else np.zeros(i.size, bool)
            keep = ~split
            nb += int(keep.sum())
            for q, E in ((0, E0), (1, E1)):
                # fsum is correctly rounded; the radius sums are inflated
                m, r = math.fsum(E.m[keep]), math.fsum(E.r[keep])
                t = arb(m, (r + EPS * abs(m)) * K + TINY) * arb(area)
                if q == 0:
                    A0 += t
                else:
                    A1 += t
            ni.append(i[split])
            nj.append(j[split])
        i, j = np.concatenate(ni), np.concatenate(nj)
        if not i.size:
            break
        I = np.concatenate([2 * i, 2 * i + 1, 2 * i, 2 * i + 1])
        J = np.concatenate([2 * j, 2 * j, 2 * j + 1, 2 * j + 1])
    return 2 * A0, 2 * A1, nb                       # 2: symmetry


def trig_theta(q, rad):
    """balls for (cos, sin)(theta), theta in (q +- rad) pi/2"""
    t = arb(arb(q.numerator) / q.denominator, arb(rad.numerator) / rad.denominator) * arb.pi() / 2
    for e in (q - rad, q + rad):                    # consistency check; arb(mid, rad) covers the closed interval by construction
        d = t - arb(e.numerator) / e.denominator * arb.pi() / 2
        assert d.contains(0)
    return ball(t.cos()), ball(t.sin()), t


def deriv(cs, q, rad, order, par=None):
    """enclosure of g' (order 1) or g'' (order 2) for theta in (q +- rad) pi/2"""
    Lmax, tau = par or cs.par[order]
    c, s, t = trig_theta(q, rad)
    c0, s0, _ = trig_theta(q, Fraction(0))
    dth = float((arb.pi() / 2 * rad.numerator / rad.denominator).upper()) * K
    lam = float(cs.lam.mid())
    a0, a1, n1 = integrate(cell_grad, cs, (c, s), (c0, s0), order, dth, 4, Lmax, tau)
    b0, b1, n2 = integrate(cell_log, cs, (c, s), (c0, s0), order, dth, 4, Lmax, tau / lam)
    dt = arb(0, dth)
    kap = arb(cs.kappa.numerator) / cs.kappa.denominator
    # 4 = (2/sqrt a)^2 * a (Jacobian of x = a s)
    I = 4 * (a0 - cs.lam * b0 + dt * (a1 - cs.lam * b1))
    if order == 1:
        return 2 * I - cs.lam * kap * (2 * t).sin(), n1 + n2
    return 2 * I - 2 * cs.lam * (1 + kap * (2 * t).cos()), n1 + n2


CASES = {
    'A': Case('A', Fraction(8, 3), (1, 2), (3, 1), Fraction(1), 80, 10, 3e-6, 9, 1e-6),
    'B': Case('B', Fraction(7, 5), (3, 3), (4, 2), Fraction(1), 200, 11, 3e-6, 10, 1e-6),
    'S': Case('Square', 1, (1, 2), (2, 1), Fraction(1, 2), 40, 10, 3e-6, 9, 1e-6),
}


def task(a):
    key, q, rad, order = a
    t0 = time.time()
    E, n = deriv(CASES[key], q, rad, order)
    return float(E.lower()) - 1e-9, float(E.upper()) + 1e-9, n, time.time() - t0


# -------------------------------------------- independent check, not rigorous
def quadrature(cs, th, n=3000, k=10):
    """midpoint rule for the original formulas, v with its factor 2/sqrt(a)"""
    a = math.sqrt(cs.a2)
    x = (np.arange(n) + 0.5) / n * a
    y = (np.arange(n + k) + 0.5) / (n + k)
    pi, am = math.pi, 2 / math.sqrt(a)
    lam = float(cs.lam.mid())

    def mode(j, k):
        X, Y = j * pi / a, k * pi
        return (am * np.outer(np.sin(X * x), np.sin(Y * y)), am * X * np.outer(np.cos(X * x), np.sin(Y * y)),
                am * Y * np.outer(np.sin(X * x), np.cos(Y * y)))
    w1, w2 = mode(*cs.m1), mode(*cs.m2)
    c, s = math.cos(th), math.sin(th)
    v, vx, vy = [c * p + s * q for p, q in zip(w1, w2)]
    z, zx, zy = [c * q - s * p for p, q in zip(w1, w2)]
    dA = a / (n * (n + k))
    g2 = vx**2 + vy**2
    l1, l2, D = 0.5 * np.log(g2), np.log(abs(v)), vx * zx + vy * zy
    g = dA * (np.sum(g2 * l1) - lam * np.sum(v * v * l2))
    gp = 2 * dA * (np.sum(l1 * D) - lam * np.sum(v * z * l2))
    gpp = 2 * (dA * (np.sum(l1 * (zx**2 + zy**2) + D**2 / g2) - lam * np.sum((l2 + 1) * z * z)) - g)
    return g, gp, gpp


def crosscheck(key):
    cs = CASES[key]
    out = [f"  Cross-check (NOT rigorous): midpoint rule 3000x3010, original formulas"]
    ref = {'A': 1.00094, 'B': 0.92873, 'S': 0.4}[key]
    good = True
    for th in (0.0, 0.3, ref, float(cs.half) * math.pi / 2):
        q = Fraction(th / (math.pi / 2)).limit_denominator(10**6)
        E1, _ = deriv(cs, q, Fraction(0), 1)
        E2, _ = deriv(cs, q, Fraction(0), 2)
        t = float(q) * math.pi / 2
        g, gp, gpp = quadrature(cs, t)
        e = 1e-4
        fd = (quadrature(cs, t + e)[0] - quadrature(cs, t - e)[0]) / (2 * e)
        # tolerance 0.02: error of the midpoint rule itself
        good &= abs(gp - float(E1.mid())) < float(E1.rad()) + .02 and abs(gpp - float(E2.mid())) < float(E2.rad()) + .05
        out.append(f"    theta={t:.5f}  g': quad {gp:9.4f}, diff.quot. of g {fd:9.4f}, enclosure [{float(E1.lower()):.4f},{float(E1.upper()):.4f}]"
                   f" | g'': quad {gpp:9.4f}, enclosure [{float(E2.lower()):.4f},{float(E2.upper()):.4f}]")
    out.append("    consistent" if good else "    INCONSISTENT")
    return "\n".join(out)


def certify(key, pool):
    cs = CASES[key]
    N, t0 = cs.N, time.time()
    rad = cs.half / (2 * N)
    mids = [cs.half * (2 * i + 1) / (2 * N) for i in range(N)]
    dth = float(rad) * math.pi / 2 * (1 + 1e-12)
    print(f"Case {cs.name}: a^2={cs.a2}, w1={cs.m1}, w2={cs.m2}, lambda={cs.lam_q} pi^2")
    print(f"  J_i = [i,i+1]*{cs.half}*pi/{2 * N}, i=0..{N - 1} (half-width {dth:.6f}).  Parameters (Lmax, tau): g'' {cs.par[2]}, g' {cs.par[1]}")
    R = pool.map(task, [(key, q, rad, 2) for q in mids] + [(key, q, Fraction(0), 1) for q in mids], chunksize=1)
    R2, R1 = R[:N], R[N:]
    s2, s1, Q1 = [], [], []
    for i in range(N):
        lo2, hi2 = R2[i][:2]
        M = max(abs(lo2), abs(hi2))
        lo, hi = R1[i][0] - dth * M * (1 + 1e-12) - 1e-12, R1[i][1] + dth * M * (1 + 1e-12) + 1e-12
        Q1.append((lo, hi))                         # g' on J_i, mean value theorem
        s2.append((lo2 > 0) - (hi2 < 0))
        # signs of g' with margin < MIN1 are not used (g'' takes over there)
        s1.append((lo > MIN1) - (hi < -MIN1))
        c = float(mids[i]) * math.pi / 2
        print(f"  J_{i:<3d} [{c - dth:.5f},{c + dth:.5f}]  g''(J) in [{lo2:9.3f},{hi2:9.3f}] {' -0+'[s2[-1] + 2]}   g'(mid) in "
              f"[{R1[i][0]:9.4f},{R1[i][1]:9.4f}]   g'(J) in [{lo:9.4f},{hi:9.4f}] {' -0+'[s1[-1] + 2]}   boxes {R2[i][2]}+{R1[i][2]}, {R2[i][3] + R1[i][3]:.1f}s")
    mar = lambda i: min(abs(R2[i][0]), abs(R2[i][1]))
    mar1 = lambda i: min(abs(Q1[i][0]), abs(Q1[i][1]))
    ok, msg, used2, used1 = False, "", [], []
    if s2[0] and s2[-1]:
        # end blocks: from the end, up to the first interval where g' has a sign
        a = next((i for i in range(N) if s1[i]), N)
        b = next((i for i in range(N - 1, -1, -1) if s1[i]), -1)
        ends = all(s2[i] == s2[0] for i in range(a)) and all(s2[i] == s2[-1] for i in range(b + 1, N)) and a <= b
        und = [i for i in range(a, b + 1) if not s1[i]]
        if ends:
            used2 = list(range(max(a, 1))) + list(range(min(b + 1, N - 1), N))
            used1 = [i for i in range(a, b + 1) if s1[i]]
            if key == 'S':
                ok = not und
                msg = (f"g' != 0 on (0,pi/4), g'' != 0 at 0 and pi/4 (g'' has a sign on J_0..J_{a - 1} and J_{b + 1}..J_{N - 1}, g' on the rest)")
            elif und:
                u, w = und[0], und[-1]
                sg = {s2[i] for i in range(u, w + 1)}
                left, right = {s1[i] for i in range(a, u)}, {s1[i] for i in range(w + 1, b + 1)}
                ok = len(sg) == 1 and 0 not in sg and len(left) == 1 and len(right) == 1 and left != right
                used2 += range(u, w + 1)
                used1 = [i for i in used1 if i < u or i > w]
                msg = (f"g' has exactly one zero in (0,pi/2); it lies in J_{u}..J_{w} = [{u * 2 * dth:.5f},{(w + 1) * 2 * dth:.5f}], where g'' has a sign;"
                       f" g'' has a sign on J_0..J_{a - 1} and J_{b + 1}..J_{N - 1}, g' on the rest")
    if ok:
        m2 = min(used2, key=mar)
        m1 = min(used1, key=mar1)
        print(f"  smallest margins: |g''| >= {mar(m2):.3f} (J_{m2}) on the g''-blocks; |g'| >= {mar1(m1):.4f} (J_{m1}) on the g'-blocks")
        print(f"  {msg}")
    print(f"  VERDICT {cs.name}: {'CERTIFIED: four critical points per period pi, all nondegenerate' if ok else 'NOT CERTIFIED'}   [{time.time() - t0:.0f} s]")
    sys.stdout.flush()
    return ok


if __name__ == "__main__":
    keys = [k for k in sys.argv[1:] if k in CASES] or list(CASES)
    t0 = time.time()
    print(f"python {platform.python_version()}, numpy {np.__version__}, python-flint {flint.__version__} (FLINT {flint.__FLINT_VERSION__})\n")
    with Pool() as pool:
        good = [certify(k, pool) for k in keys]
        if '--nocheck' not in sys.argv:
            for k, r in zip(keys, pool.map(crosscheck, keys, chunksize=1)):
                print(f"\nCase {CASES[k].name}\n{r}")
    print(f"\n{'ALL CASES CERTIFIED' if all(good) else 'SOME CASE NOT CERTIFIED'}   total time {time.time() - t0:.0f} s")
    sys.exit(0 if all(good) else 1)
