"""Rigorous verification that  sup { R_4(u)/pi^4 : u in span(funcs), u != 0 } < c.

P(s) = c*Dt(s) - Nt(s) is a quartic form in s in R^k with rational coefficients (exacto.py).  We prove P > 0 on the
surface of the cube max|s_i| = 1 (enough, by homogeneity and P(-s) = P(s)) by adaptive subdivision.  On a box with
centre s0 and half-width r in the free coordinates,
    P(s) >= P(s0) - r * sum_i |d_i P(s0)| - (r^2/2) * H,
where H bounds sum_{i,j} |d_i d_j P| on the whole cube.  All numbers are Fractions: there is no rounding.
"""
from fractions import Fraction as Fr
from math import lcm
import itertools

class Poly:
    def __init__(self, coeffs, nvar):
        den = 1
        for v in coeffs.values(): den = lcm(den, Fr(v).denominator)
        self.terms = [(e, int(Fr(v) * den)) for e, v in coeffs.items() if v != 0]   # positive multiple of the form
        self.nvar = nvar
    def __call__(self, s):
        tot = 0
        for e, c in self.terms:
            t = c
            for x, k in zip(s, e):
                if k: t *= x ** k
            tot += t
        return tot
    def diff(self, i):
        d = {}
        for e, c in self.terms:
            if e[i]:
                e2 = list(e); e2[i] -= 1
                d[tuple(e2)] = d.get(tuple(e2), 0) + c * e[i]
        return Poly(d, self.nvar)
    def abs_bound(self):
        """bound of |poly| on the cube [-1,1]^nvar"""
        return sum(abs(c) for _, c in self.terms)

def certify_positive(P, max_depth=40, verbose=True):
    n = P.nvar
    grads = [P.diff(i) for i in range(n)]
    stats = dict(boxes=0, maxdepth=0, minlower=None)
    for face in range(n):
        free = [i for i in range(n) if i != face]
        H = sum(grads[i].diff(j).abs_bound() for i in free for j in free)
        stack = [(tuple(Fr(0) for _ in free), Fr(1), 0)]
        while stack:
            c, r, depth = stack.pop()
            s = [None] * n; s[face] = Fr(1)
            for i, x in zip(free, c): s[i] = x
            val = P(s)
            low = val - r * sum(abs(grads[i](s)) for i in free) - r * r * H / 2
            stats['boxes'] += 1
            if low > 0:
                stats['maxdepth'] = max(stats['maxdepth'], depth)
                if stats['minlower'] is None or low < stats['minlower']: stats['minlower'] = low
                continue
            if val <= 0 or depth >= max_depth:
                if verbose: print("FAILED at s =", [float(x) for x in s], "P =", float(val))
                return False, stats
            h = r / 2
            for sg in itertools.product((-1, 1), repeat=len(free)):
                stack.append((tuple(x + sgi * h for x, sgi in zip(c, sg)), h, depth + 1))
    return True, stats

def certify_sup_below(funcs, alpha, c, verbose=True):
    from exacto import pair_forms, quartic_coeffs
    pairs, TN, TD = pair_forms(funcs, alpha)
    k = len(funcs)
    cN = quartic_coeffs(pairs, TN, k); cD = quartic_coeffs(pairs, TD, k)
    coeffs = {e: Fr(c) * cD.get(e, 0) - cN.get(e, 0) for e in set(cN) | set(cD)}
    return certify_positive(Poly(coeffs, k), verbose=verbose)
