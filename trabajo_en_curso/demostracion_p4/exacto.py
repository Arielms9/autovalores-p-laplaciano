"""Exact arithmetic for the 4-Laplacian Rayleigh quotient of sine polynomials.

Rectangle (0,L1) x (0,1) with 1/L1^2 = alpha (a rational number).  For
    u = sum_{m,n} c[m,n] sin(m pi x/L1) sin(n pi y)          (integer c[m,n])
we have, with X = pi x/L1, Y = pi y,
    |grad u|^2 = pi^2 (alpha u_X^2 + u_Y^2),
    R_4(u) = int |grad u|^4 / int u^4 = pi^4 * Nt(u)/Dt(u),
    Nt(u) = int_{[0,pi]^2} (alpha u_X^2 + u_Y^2)^2,   Dt(u) = int_{[0,pi]^2} u^4.
Products of two such functions are cosine polynomials in X and Y, and
    int_{[0,pi]^2} cos(kX)cos(lY) cos(k'X)cos(l'Y) = pi^2 e_k e_l [k=k'][l=l'],  e_0 = 1, e_k = 1/2.
So R_4(u)/pi^4 is a rational number, computed here with Python integers and Fractions only.
"""
from fractions import Fraction as Fr
from itertools import combinations_with_replacement as cwr

def _cosprod(f, g, kindx, kindy):
    """4 * (f g) as a cosine polynomial {(k,l): coeff}.  f, g: dicts {(m,n): int}; in X both factors are
    sin(mX) (kindx='s') or cos(mX) ('c'); the same in Y."""
    sx = -1 if kindx == 's' else 1
    sy = -1 if kindy == 's' else 1
    out = {}
    for (m, n), c in f.items():
        for (m2, n2), c2 in g.items():
            cc = c * c2
            for k, wx in ((abs(m - m2), 1), (m + m2, sx)):
                for l, wy in ((abs(n - n2), 1), (n + n2, sy)):
                    key = (k, l)
                    out[key] = out.get(key, 0) + cc * wx * wy
    return out

def _lin(a, P, b, Q):
    out = {}
    for k, v in P.items(): out[k] = out.get(k, 0) + a * v
    for k, v in Q.items(): out[k] = out.get(k, 0) + b * v
    return out

def _inner(P, Q):
    """4 * (1/pi^2) int P Q for cosine polynomials (the factor 4 clears the halves)."""
    s = 0
    for (k, l), v in P.items():
        w = Q.get((k, l))
        if w is None: continue
        s += v * w * (2 if k == 0 else 1) * (2 if l == 0 else 1)
    return s

def pair_forms(funcs, alpha):
    """funcs: list of dicts {(m,n): int}.  Returns the list of index pairs (i<=j) and the two Gram matrices
    TN, TD (lists of lists of Fractions) such that, for u = sum s_i funcs[i] and z_(ij) = s_i s_j (times 2 if i<j),
        Nt(u) = pi^2 * z^T TN z,      Dt(u) = pi^2 * z^T TD z."""
    alpha = Fr(alpha); p, q = alpha.numerator, alpha.denominator
    dX = [{mn: c * mn[0] for mn, c in f.items()} for f in funcs]
    dY = [{mn: c * mn[1] for mn, c in f.items()} for f in funcs]
    pairs = list(cwr(range(len(funcs)), 2))
    F, G = [], []
    for i, j in pairs:
        A4 = _cosprod(dX[i], dX[j], 'c', 's')      # 4 u_X^i u_X^j
        B4 = _cosprod(dY[i], dY[j], 's', 'c')      # 4 u_Y^i u_Y^j
        F.append(_lin(p, A4, q, B4))               # 4 q (alpha u_X u_X + u_Y u_Y)
        G.append(_cosprod(funcs[i], funcs[j], 's', 's'))   # 4 u^i u^j
    n = len(pairs)
    TN = [[Fr(_inner(F[a], F[b]), 4 * 16 * q * q) for b in range(n)] for a in range(n)]
    TD = [[Fr(_inner(G[a], G[b]), 4 * 16) for b in range(n)] for a in range(n)]
    return pairs, TN, TD

def rayleigh_over_pi4(f, alpha):
    """Exact value of R_4(u)/pi^4 for one sine polynomial."""
    _, TN, TD = pair_forms([f], alpha)
    return TN[0][0] / TD[0][0]

def quartic_coeffs(pairs, T, nvar):
    """Monomial coefficients {exponent tuple: Fraction} of the quartic form z^T T z, z_(ij) = s_i s_j (x2 if i<j)."""
    out = {}
    for a, (i, j) in enumerate(pairs):
        for b, (k, l) in enumerate(pairs):
            e = [0] * nvar
            for t in (i, j, k, l): e[t] += 1
            w = (1 if i == j else 2) * (1 if k == l else 2)
            out[tuple(e)] = out.get(tuple(e), 0) + w * T[a][b]
    return out
