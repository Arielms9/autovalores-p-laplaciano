"""Exploración (punto flotante, SIN cotas de error): triángulos isósceles.
Triángulo de vértices (-1,0),(1,0),(0,h), simétrico en x.  Se buscan los h en
que un autovalor par del laplaciano coincide con uno impar, y ahí se compara
G en la función par e y en la impar o con min y max de G en span{e,o}.
Ritz polinomial en la mitad derecha (o: Dirichlet en el eje; e: Neumann)."""
import sys
import numpy as np
from scipy.linalg import eigh
from scipy.special import eval_jacobi, roots_legendre, roots_jacobi
from scipy.optimize import brentq

def quad(n):
    a, wa = roots_legendre(n); b, wb = roots_jacobi(n, 1, 0)
    A, B = np.meshgrid(a, b, indexing='ij'); W = np.outer(wa, wb) / 8
    return (1 + A).ravel() * (1 - B).ravel() / 4, (1 + B).ravel() / 2, W.ravel()

def dubiner(N, r, s):
    """base ortogonal y derivadas en el triángulo r,s>=0, r+s<=1"""
    x = 2 * r + s - 1; y = 1 - s                    # P_i(x/y) y^i por recurrencia
    Q = [np.ones_like(r), x]; Qr = [0 * r, 0 * r + 2]; Qs = [0 * r, 0 * r + 1]
    for i in range(1, N):
        c1, c2 = (2 * i + 1) / (i + 1), i / (i + 1)
        Q.append(c1 * x * Q[i] - c2 * y * y * Q[i - 1])
        Qr.append(c1 * (2 * Q[i] + x * Qr[i]) - c2 * y * y * Qr[i - 1])
        Qs.append(c1 * (Q[i] + x * Qs[i]) - c2 * (y * y * Qs[i - 1] - 2 * y * Q[i - 1]))
    F, Fr, Fs = [], [], []; t = 2 * s - 1
    for i in range(N + 1):
        for j in range(N + 1 - i):
            J = eval_jacobi(j, 2 * i + 1, 0, t)
            dJ = (j + 2 * i + 2) * eval_jacobi(j - 1, 2 * i + 2, 1, t) if j else 0 * t
            c = np.sqrt(2.0 * (2 * i + 1) * (i + j + 1))
            F.append(c * Q[i] * J); Fr.append(c * Qr[i] * J); Fs.append(c * (Qs[i] * J + Q[i] * dJ))
    return np.array(F).T, np.array(Fr).T, np.array(Fs).T

class Base:
    def __init__(self, N, nq):
        r, s, self.w = quad(nq); P, Pr, Ps = dubiner(N, r, s); self.d = {}
        l = 1 - r - s
        for par in 'eo':
            b, br, bs = (s * l, -s, l - s) if par == 'e' else (r * s * l, s * (l - r), r * (l - s))
            b, br, bs = b[:, None], br[:, None], bs[:, None]
            self.d[par] = (b * P, br * P + b * Pr, bs * P + b * Ps)
class Tri:
    def __init__(self, N=22, nq=36, nqG=160):
        self.B = Base(N, nq); self.N, self.nqG, self.BG = N, nqG, None
        self.M, self.Kr, self.Ks = {}, {}, {}
        w = self.B.w[:, None]
        for p in 'eo':
            F, Fr, Fs = self.B.d[p]
            self.M[p] = F.T @ (w * F); self.Kr[p] = Fr.T @ (w * Fr); self.Ks[p] = Fs.T @ (w * Fs)
    def eig(self, p, h, k):                          # r=x, s=y/h ; jacobiano h (se cancela)
        return eigh(self.Kr[p] + self.Ks[p] / h**2, self.M[p], subset_by_index=[0, k - 1])
    def G(self, h, ie, io, nth=181):
        if self.BG is None: self.BG = Base(self.N, self.nqG)
        w = self.BG.w * 2 * h; val = {}               # 2: ambas mitades
        for p, i in (('e', ie), ('o', io)):
            lam, V = self.eig(p, h, i + 1); v = V[:, i]
            F, Fr, Fs = self.BG.d[p]; u, ux, uy = F @ v, Fr @ v, Fs @ v / h
            n = np.sqrt(np.sum(w * u * u)); val[p] = (lam[i], u / n, ux / n, uy / n)
        lam = (val['e'][0] + val['o'][0]) / 2
        def g(th):
            c, s = np.cos(th), np.sin(th); tot = 0
            for sg in (1, -1):
                u, ux, uy = (c * val['e'][m] + sg * s * val['o'][m] for m in (1, 2, 3))
                q = ux * ux + uy * uy
                tot += .5 * np.sum(w * (.5 * q * np.log(q + 1e-300) - .5 * lam * u * u * np.log(u * u + 1e-300)))
            return tot
        ths = np.linspace(0, np.pi / 2, nth); return lam, ths, np.array([g(t) for t in ths])

if __name__ == '__main__':
    T = Tri(); K = 9
    eq = T.eig('e', np.sqrt(3), 2)[0]; ex = 16 * np.pi**2 / (9 * 4) * np.array([3, 7])
    print('control equilátero:', eq / ex - 1)
    hs = np.geomspace(0.15, 8, 160)
    E = np.array([T.eig('e', h, K)[0] for h in hs]); O = np.array([T.eig('o', h, K)[0] for h in hs])
    out = []
    for i in range(K):
        for j in range(K):
            d = E[:, i] - O[:, j]
            for m in np.flatnonzero(d[1:] * d[:-1] < 0):
                h = brentq(lambda h: T.eig('e', h, i + 1)[0][i] - T.eig('o', h, j + 1)[0][j], hs[m], hs[m + 1], xtol=1e-11)
                out.append((i + j + 1, h, i, j))
    print('h      ápice(°)  k   (par,impar)  lam/pi^2 |  G(e)  G(o)  min  max | intermedia  márgenes')
    for k, h, i, j in sorted(out):
        lam, th, g = T.G(h, i, j); a, b = g.min(), g.max(); s = b - a
        m = lambda x: min(x - a, b - x)
        q = [n for n, x in (('PAR', g[0]), ('IMPAR', g[-1])) if m(x) > .01 * s and s > 1e-3 * lam]
        print(f'{h:.6f} {2*np.degrees(np.arctan(1/h)):7.2f} {k:3d}  ({i+1},{j+1}) {lam/np.pi**2:8.3f} | {g[0]:9.3f} {g[-1]:9.3f} {a:9.3f} {b:9.3f} | {"+".join(q) or "-":9s} {m(g[0]):.3f} {m(g[-1]):.3f}', flush=True)
