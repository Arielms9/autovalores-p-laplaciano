# Referee B: check G_Q(e_k) = G_{Q'}(first eigenfunction of Q') in dim 2 and 3,
# sign of G for the mode (3,1) of R_{sqrt(8/3)} (FBS case A), and the 1D consistency.
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy import integrate, optimize

def G_box(sides, mode, npts=60, panels=None):
    """G(e) for e = prod sin(i_l pi x_l / a_l) on prod (0,a_l), tensor composite Gauss-Legendre.
    panels: number of equal panels per axis (deliberately NOT aligned with the nodal grid if chosen so)."""
    n = len(sides)
    if panels is None:
        panels = [1]*n
    xs, ws = [], []
    g, w = leggauss(npts)
    for a, P in zip(sides, panels):
        edges = np.linspace(0, a, P+1)
        x = np.concatenate([(edges[i]+edges[i+1])/2 + (edges[i+1]-edges[i])/2*g for i in range(P)])
        ww = np.concatenate([(edges[i+1]-edges[i])/2*w for i in range(P)])
        xs.append(x); ws.append(ww)
    grids = np.meshgrid(*xs, indexing='ij')
    W = ws[0]
    for l in range(1, n):
        W = np.multiply.outer(W, ws[l])
    S = [np.sin(m*np.pi*X/a) for m, X, a in zip(mode, grids, sides)]
    Cc = [m*np.pi/a*np.cos(m*np.pi*X/a) for m, X, a in zip(mode, grids, sides)]
    e = np.ones_like(grids[0])
    for s in S: e = e*s
    g2 = np.zeros_like(e)
    for l in range(n):
        d = Cc[l]
        for j in range(n):
            if j != l: d = d*S[j]
        g2 += d*d
    lam = sum((m*np.pi/a)**2 for m, a in zip(mode, sides))
    with np.errstate(divide='ignore', invalid='ignore'):
        t1 = np.where(g2 > 0, 0.5*g2*np.log(g2), 0.0)
        t2 = np.where(e != 0, e*e*np.log(np.abs(e)), 0.0)
    num = np.sum(W*t1) - lam*np.sum(W*t2)
    den = np.sum(W*e*e)
    R2 = np.sum(W*g2)/den
    return num/den, R2, lam

print("=== dimension 2: G_Q(mode) vs G_{Q'}(1,1) ===")
for sides, mode in [((1.3, 1.0), (2, 1)), ((1.3, 1.0), (1, 2)), ((np.sqrt(8/3), 1.0), (3, 1)),
                    ((np.sqrt(8/3), 1.0), (1, 2)), ((1.7, 0.9), (3, 2))]:
    # panels chosen not aligned with nodal lines (7 and 5 panels) -> honest check of additivity
    GQ, R2, lam = G_box(sides, mode, npts=40, panels=[7, 5])
    sub = tuple(a/m for a, m in zip(sides, mode))
    Gs, R2s, lams = G_box(sub, (1, 1), npts=120)
    print(f"sides={np.round(sides,4)}, mode={mode}: G_Q={GQ:.5f}  G_Q'={Gs:.5f}  diff={GQ-Gs:+.2e}  lam/pi^2={lam/np.pi**2:.5f} (R2 check {R2/np.pi**2:.5f})")

print("=== dimension 3 ===")
for sides, mode in [((1.3, 1.0, 0.8), (2, 1, 1)), ((1.3, 1.0, 0.8), (2, 2, 1)), ((1.5, 1.1, 0.7), (3, 2, 2))]:
    GQ, R2, lam = G_box(sides, mode, npts=16, panels=[7, 5, 5])
    sub = tuple(a/m for a, m in zip(sides, mode))
    Gs, R2s, lams = G_box(sub, (1, 1, 1), npts=60)
    print(f"sides={sides}, mode={mode}: G_Q={GQ:.5f}  G_Q'={Gs:.5f}  diff={GQ-Gs:+.2e}")

print("=== FBS case A: a^2=8/3, values of G (compare Table: 77.28253, 73.56215) ===")
a = np.sqrt(8/3)
for mode in [(1, 2), (3, 1)]:
    sub = (a/mode[0], 1/mode[1])
    Gs, _, lam = G_box(sub, (1, 1), npts=200)
    print(f"mode {mode}: G = {Gs:.5f}, lambda/pi^2 = {lam*0+ (mode[0]**2/a**2+mode[1]**2):.5f}")
print("=> G(mode (3,1)) > 0: for p<2 the non-LS reflection eigenvalue mu(p)=35pi^2/8+(p-2)G+o lies BELOW 35pi^2/8.")

print("=== 1D: d/dp lambda_k(p) at p=2 vs G(sin k pi x) on (0,1) ===")
def lam1d(p, k):
    pip = 2*np.pi/(p*np.sin(np.pi/p))
    return (p-1)*(k*pip)**p
for k in (1, 2, 3):
    h = 1e-5
    d = (lam1d(2+h, k)-lam1d(2-h, k))/(2*h)
    Gk, _, _ = G_box((1.0,), (k,), npts=200, panels=[k])
    print(f"k={k}: d lambda_k/dp = {d:.6f}, G = {Gk:.6f}")
