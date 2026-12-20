"""Modelo 1D (cota inferior del problema de una fase en tubos, sin certificar):
    Psi_mod = inf_{a, phi} int phi^4 a^-4 e(a phi'/phi) dx / int phi^4,
con e(theta) ~ K + c2 theta^2 + theta^4 (c2 ~ 5.5: ver etheta.py), o sea
    int [ K phi^4/a^4 + c2 phi^2 phi'^2/a^2 + phi'^4 ] / int phi^4,
y las restricciones  media de a en cada franja <= 1/2,  0 < a <= 1.
Con c2 = 0 es el rebanado anisótropo."""
import sys
import numpy as np, jax, jax.numpy as jnp
from scipy.optimize import minimize
jax.config.update("jax_enable_x64", True)
K = 3 * np.pi**4 / 4
A = np.sqrt(8 / 3)

def resuelve(xs, fr, dir_izq, dir_der, c2, a0, vueltas=15, mu=200.0, amin=1e-3):
    N = len(xs) - 1
    h = jnp.asarray(np.diff(xs))
    W = np.zeros((len(fr), N))
    for k, (i0, i1) in enumerate(fr):
        W[k, i0:i1] = np.diff(xs)[i0:i1] / (xs[i1] - xs[i0])
    W = jnp.asarray(W)
    def partes(z):
        ps, th = z[:N + 1], z[N + 1:]
        phi = jnp.exp(ps)
        if dir_izq: phi = phi.at[0].set(0.0)
        if dir_der: phi = phi.at[N].set(0.0)
        a = amin + (1 - amin) * jax.nn.sigmoid(th)
        pm = 0.5 * (phi[1:] + phi[:-1]); dp = (phi[1:] - phi[:-1]) / h
        E = jnp.sum(h * (K * pm**4 / a**4 + c2 * pm**2 * dp**2 / a**2 + dp**4))
        M = jnp.sum(h * (phi[1:]**4 + phi[1:]**3 * phi[:-1] + phi[1:]**2 * phi[:-1]**2 + phi[1:] * phi[:-1]**3 + phi[:-1]**4) / 5)
        return E / M, W @ a - 0.5
    def obj(z, lam):
        R, c = partes(z)
        return jnp.log(R) + 0.5 * mu * jnp.sum(jnp.maximum(0.0, c + lam / mu)**2)
    vg = jax.jit(jax.value_and_grad(obj))
    pj = jax.jit(partes)
    xm = 0.5 * (xs[1:] + xs[:-1])
    z = np.concatenate([np.zeros(N + 1), np.log((np.clip(a0(xm), amin + 1e-4, 1 - 1e-4) - amin) / (1 - np.clip(a0(xm), amin + 1e-4, 1 - 1e-4)))])
    lam = np.zeros(len(fr))
    for v in range(vueltas):
        r = minimize(lambda zz: tuple(np.asarray(t, float) for t in vg(jnp.asarray(zz), jnp.asarray(lam))), z, jac=True,
                     method="L-BFGS-B", options=dict(maxiter=20000, maxfun=80000, ftol=1e-15, gtol=1e-10, maxcor=30))
        z = r.x
        R, c = pj(jnp.asarray(z)); c = np.asarray(c)
        lam = np.maximum(0.0, lam + mu * c)
    a = amin + (1 - amin) / (1 + np.exp(-z[N + 1:]))
    return float(R), c, a

def global_(e, c2, n=240):
    s = (A - 2 * e) / 3
    cortes = [0, e, e + s, e + 2 * s, e + 3 * s, A]
    ns = [max(8, round(n * (cortes[k + 1] - cortes[k]) / A)) for k in range(5)]
    xs = [0.0]
    for k in range(5): xs += list(np.linspace(cortes[k], cortes[k + 1], ns[k] + 1)[1:])
    xs = np.array(xs); i = np.cumsum([0] + ns)
    fr = [(i[1], i[2]), (i[2], i[3]), (i[3], i[4])]
    best = None
    for nombre, a0 in [('banda', lambda x: np.where((x < e) | (x > A - e), 0.99, 0.5)),
                       ('borde', lambda x: np.where(x < e + s / 2, 0.99, 0.05)),
                       ('borde2', lambda x: np.where(x < e, 0.99, np.where(x < e + s, 0.7 - 0.4 * (x - e) / s, 0.05))),
                       ('corte', lambda x: np.where(np.abs(x - e - s) < s / 2, 0.9, 0.05)),
                       ('centro', lambda x: np.where(np.abs(x - A / 2) < s / 2, 0.6, 0.3))]:
        R, c, a = resuelve(xs, fr, True, True, c2, a0)
        if best is None or R < best[0]: best = (R, nombre, c, a)
    return best

def franja(s, c2, n=120):
    xs = np.linspace(0, s, n + 1)
    best = None
    for a0 in [lambda x: 0.5 + 0 * x, lambda x: 0.8 - 0.6 * x / s, lambda x: np.where(x < s / 2, 0.95, 0.05)]:
        R, c, a = resuelve(xs, [(0, n)], False, False, c2, a0)
        if best is None or R < best[0]: best = (R, c, a)
    return best

if __name__ == '__main__':
    print("franja Neumann, una fase (área <= s/2): modelo / K")
    for s in [0.2, 0.25, 0.30, 0.3643]:
        print(f"  s={s}: c2=0: {franja(s, 0.0)[0]/K:.3f}   c2=5.5: {franja(s, 5.5)[0]/K:.3f}", flush=True)
    print("global (tres franjas, bordes e): modelo / K   [umbral 13.83]")
    for e in [0.2721, 0.30, 0.33, 0.36, 0.39]:
        r0 = global_(e, 0.0); r1 = global_(e, 5.5)
        print(f"  e={e:.4f} s={(A-2*e)/3:.4f}: c2=0: {r0[0]/K:.3f} ({r0[1]})   c2=5.5: {r1[0]/K:.3f} ({r1[1]})", flush=True)
