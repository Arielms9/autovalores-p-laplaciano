# p=2 sanity check of Prop. prop:odd: w = P_j + eps*q, q harmonic and odd in y_1..y_j.
# Integral of |grad w|^{-1/4} over B_{1/4} by stratified quasi-MC, and the dyadic
# shell accounting  int_{D_i} ~ rho^{i(n-(j-1)/4)} per cell.
import numpy as np
from scipy.stats import qmc
def grad_fd(f, y, h=1e-6):
    g = np.zeros_like(y)
    for i in range(y.shape[1]):
        e = np.zeros(y.shape[1]); e[i] = h
        g[:, i] = (f(y+e)-f(y-e))/(2*h)
    return g
def integral(f, n, N=2**20, seed=0):
    u = qmc.Sobol(n, seed=seed).random(N)
    y = (u-0.5)*0.5
    y = y[np.linalg.norm(y, axis=1) < 0.25]
    g = np.linalg.norm(grad_fd(f, y), axis=1)
    vol = 0.5**n
    return vol*np.sum(g**-0.25)/N, g.min()
c = np.sqrt(1.3**2+0.9**2)
tests = {
 "n=3,j=2: y1y2":                      (3, lambda y: y[:,0]*y[:,1]),
 "n=3,j=2: y1y2 + .2 y1y2y3":          (3, lambda y: y[:,0]*y[:,1]*(1+0.2*y[:,2])),
 "n=3,j=2: y1y2 + .05 sin sin cosh":   (3, lambda y: y[:,0]*y[:,1]+0.05*np.sin(1.3*y[:,0])*np.sin(0.9*y[:,1])*np.cosh(c*y[:,2])),
 "n=3,j=2: y1y2+.1(y1^3y2-y1y2^3)":    (3, lambda y: y[:,0]*y[:,1]+0.1*(y[:,0]**3*y[:,1]-y[:,0]*y[:,1]**3)),
 "n=3,j=3: y1y2y3":                    (3, lambda y: y[:,0]*y[:,1]*y[:,2]),
 "n=3,j=3: P3+.1 P3 (y1^2-y2^2)":      (3, lambda y: y[:,0]*y[:,1]*y[:,2]*(1+0.1*(y[:,0]**2-y[:,1]**2))),
 "n=3,j=3: P3+.05 sin sin sinh":       (3, lambda y: y[:,0]*y[:,1]*y[:,2]+0.05*np.sin(1.3*y[:,0])*np.sin(0.9*y[:,1])*np.sinh(c*y[:,2])),
 "n=4,j=4: y1y2y3y4":                  (4, lambda y: y[:,0]*y[:,1]*y[:,2]*y[:,3]),
 "n=4,j=3: y1y2y3(1+.2y4)":            (4, lambda y: y[:,0]*y[:,1]*y[:,2]*(1+0.2*y[:,3])),
}
for name, (n, f) in tests.items():
    vals = [integral(f, n, seed=s)[0] for s in range(3)]
    print(f"{name:36s} int_(B_1/4)|grad w|^-1/4 ~ {np.mean(vals):.5f} (spread {np.ptp(vals):.1e})")
# exact value for P_2 in n=3 for comparison: int |y'|^{-1/4} over ball radius R=1/4 in R^3
from scipy.integrate import dblquad
R = 0.25
ex = dblquad(lambda z, r: 2*np.pi*r*r**-0.25, 0, R, lambda r: -np.sqrt(R*R-r*r), lambda r: np.sqrt(R*R-r*r))[0]
print("exact for y1y2 in R^3:", ex)
# scaling of shells for P_j: D_i = {rho^{i+1}/4<=|y'|<=rho^i/4, |y''-c''|<=rho^i/4}
