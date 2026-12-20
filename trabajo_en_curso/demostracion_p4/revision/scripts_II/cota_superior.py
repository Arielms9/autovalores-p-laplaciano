"""Revision pieza (II): estimacion numerica independiente de lambda_1(4; (0,L1)x(0,1)), L1 = sqrt(8/3)/3 (punto flotante).
Toda funcion de prueba da una cota SUPERIOR (salvo error de cuadratura); la cota inferior certificada 934.12 debe quedar
por debajo.
 1. u = sin(pi x/L1) sin(pi y): cociente exacto pi^4 (1/L1^4 + 1 + 2/(9 L1^2)).
 2. u = sin_4(x) sin_4(y)-like: producto de las autofunciones 1D del 4-laplaciano (por cuadratura).
 3. Galerkin: minimizacion del cociente de Rayleigh sobre senos impares sin((2k-1) pi x/L1) sin((2l-1) pi y), k,l <= M,
    cuadratura de Gauss-Legendre en el cuarto de celda (la primera autofuncion es simetrica).
 4. Diferencias finitas / elementos Q1 no se usan; como segundo metodo independiente: minimizacion sobre productos
    tensoriales de B-splines lineales (elementos finitos Q1 en malla uniforme del cuarto de celda), tambien cota superior.
"""
import numpy as np
from scipy.optimize import minimize
from scipy.integrate import solve_ivp
L1 = np.sqrt(8 / 3) / 3; pi = np.pi
print("1. producto de senos: %.4f  (= %.6f pi^4)" % (pi**4 * (1 / L1**4 + 1 + 2 / (9 * L1**2)), 1 / L1**4 + 1 + 2 / (9 * L1**2)))
print("   referencia: cota inferior anisotropica (2379/256) pi^4 = %.4f;  cota certificada = 934.123974" % (2379 / 256 * pi**4))

def gauss(a, b, nq):
    z, w = np.polynomial.legendre.leggauss(nq); return 0.5 * (b - a) * z + 0.5 * (a + b), 0.5 * (b - a) * w
def compuesta(a, b, npan, nq):
    X = []; W = []
    for k in range(npan):
        x, w = gauss(a + (b - a) * k / npan, a + (b - a) * (k + 1) / npan, nq); X.append(x); W.append(w)
    return np.concatenate(X), np.concatenate(W)
xq, wx = compuesta(0, L1 / 2, 12, 12); yq, wy = compuesta(0, 0.5, 12, 12)
Wq = wx[:, None] * wy[None, :]

def rayleigh_factory(Bx, dBx, By, dBy):
    """Bx: (nbx, nqx) valores de la base en x; idem derivadas."""
    nbx, nby = Bx.shape[0], By.shape[0]
    def fun(cf):
        C = cf.reshape(nbx, nby)
        u = Bx.T @ C @ By; ux = dBx.T @ C @ By; uy = Bx.T @ C @ dBy
        g2 = ux**2 + uy**2
        N = np.sum(Wq * g2**2); D = np.sum(Wq * u**4)
        gNx = 4 * Wq * g2 * ux; gNy = 4 * Wq * g2 * uy; gD = 4 * Wq * u**3
        dN = dBx @ gNx @ By.T + Bx @ gNy @ dBy.T; dD = Bx @ gD @ By.T
        R = N / D
        return R, ((dN - R * dD) / D).ravel()
    return fun

# 2. producto de autofunciones 1D:  (|w'|^2 w')' + lam |w|^2 w = 0 en (0,1), lam = K = 3 pi^4/4; primera integral
#    w'^4 + K w^4/... ; se integra numericamente w' = (1 - w^4)^(1/4) * pi_4/..., aqui via EDO de primer orden.
K = 3 * pi**4 / 4
# primera integral: 3 w'^4/4 + K w^4/4 = cte  => con max w = 1: w' = (K/3)^(1/4) (1 - w^4)^(1/4)
def sin4(tt):                                 # en (0, 1/2], w(0) = 0, w(1/2) = 1
    sol = solve_ivp(lambda t, w: (K / 3)**0.25 * np.maximum(1 - w**4, 0)**0.25, (0, 0.5), [0.0], t_eval=np.sort(tt),
                    rtol=1e-12, atol=1e-14, method="DOP853")
    w = sol.y[0]; return w, (K / 3)**0.25 * np.maximum(1 - w**4, 0)**0.25
wy_, dwy_ = sin4(yq); wx_, dwx_ = sin4(xq / L1); dwx_ = dwx_ / L1
u = wx_[:, None] * wy_[None, :]; ux = dwx_[:, None] * wy_[None, :]; uy = wx_[:, None] * dwy_[None, :]
print("2. producto de autofunciones 1D sin_4: %.4f" % (np.sum(Wq * (ux**2 + uy**2)**2) / np.sum(Wq * u**4)))

# 3. Galerkin de senos impares
for M in (4, 8, 12, 16):
    k = 2 * np.arange(1, M + 1) - 1
    Bx = np.sin(k[:, None] * pi * xq[None, :] / L1); dBx = (k[:, None] * pi / L1) * np.cos(k[:, None] * pi * xq[None, :] / L1)
    By = np.sin(k[:, None] * pi * yq[None, :]); dBy = (k[:, None] * pi) * np.cos(k[:, None] * pi * yq[None, :])
    fun = rayleigh_factory(Bx, dBx, By, dBy)
    c0 = np.zeros((M, M)); c0[0, 0] = 1
    res = minimize(fun, c0.ravel(), jac=True, method="L-BFGS-B", options=dict(maxiter=20000, ftol=1e-15, gtol=1e-10))
    print("3. Galerkin senos impares %2d x %2d: R = %.5f  (= %.5f pi^4), |grad| = %.1e" % (M, M, res.fun, res.fun / pi**4, np.abs(res.jac).max()))

# 4. elementos Q1 en el cuarto de celda (Dirichlet en x=0, y=0; simetria en x=L1/2, y=1/2): cuadratura exacta por paneles
for Nel in (16, 32, 64):
    xqe, wxe = compuesta(0, L1 / 2, Nel, 4); yqe, wye = compuesta(0, 0.5, Nel, 4)
    Wq = wxe[:, None] * wye[None, :]
    def sombreros(xx, L, Nel):
        h = L / Nel; nod = h * np.arange(1, Nel + 1)          # nodos 1..Nel (el 0 es Dirichlet)
        B = np.maximum(1 - np.abs(xx[None, :] - nod[:, None]) / h, 0)
        dB = np.where(np.abs(xx[None, :] - nod[:, None]) < h, -np.sign(xx[None, :] - nod[:, None]) / h, 0.0)
        return B, dB
    Bx, dBx = sombreros(xqe, L1 / 2, Nel); By, dBy = sombreros(yqe, 0.5, Nel)
    fun = rayleigh_factory(Bx, dBx, By, dBy)
    h1 = (L1 / 2) / Nel * np.arange(1, Nel + 1); h2 = 0.5 / Nel * np.arange(1, Nel + 1)
    c0 = np.sin(pi * h1 / L1)[:, None] * np.sin(pi * h2)[None, :]
    res = minimize(fun, c0.ravel(), jac=True, method="L-BFGS-B", options=dict(maxiter=50000, maxfun=200000, ftol=1e-15, gtol=1e-9))
    print("4. elementos Q1 %3d x %3d (cuarto de celda): R = %.5f, |grad| = %.1e" % (Nel, Nel, res.fun, np.abs(res.jac).max()))
print("   (Q1 converge desde arriba con error O(h^2): la extrapolacion de Richardson de las dos ultimas da el valor estimado)")
