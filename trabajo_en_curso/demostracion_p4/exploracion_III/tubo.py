"""Exploración (punto flotante, sin certificar): problema de UNA fase en tubos.

Tubo T_a = {(x,y): x en (0,X), |y-1/2| < a(x)/2}, con a lineal a trozos,
0 < a <= 1.  Se minimiza el cociente de Rayleigh del 4-laplaciano
    R(u) = int |grad u|^4 / int u^4
con elementos P1 en una malla ajustada al tubo (mitad superior, por simetría),
CONJUNTAMENTE en u y en el perfil a, con restricciones
    int_{S_j} a dx <= |S_j|/2      (j = 1, 2, 3 o una sola),
que son las que salen del lema de bisección de medidas (ver NOTAS.md).

Como los P1 son conformes y la masa se integra exacto, cada valor que sale es
una cota SUPERIOR de lambda_1 de un tubo admisible: sirve para descartar
diseños, no para probar nada.

Requiere jax (pip install jax).  Uso: ver tubo_corridas.py.
"""
import numpy as np
import jax
import jax.numpy as jnp
from scipy.optimize import minimize

jax.config.update("jax_enable_x64", True)

K = 3 * np.pi**4 / 4          # primer autovalor 1D del 4-laplaciano en (0,1)


class Tubo:
    def __init__(self, xs, Ny, dir_izq, dir_der, franjas, amin=0.01):
        """xs: nodos en x (los bordes de las franjas tienen que ser nodos).
        franjas: lista de (i0, i1) índices de nodos; restricción
        int_{x_i0}^{x_i1} a <= (x_i1 - x_i0)/2 en cada una."""
        self.xs = np.asarray(xs, float)
        self.Nx = len(xs) - 1
        self.Ny = Ny
        self.amin = amin
        self.franjas = franjas
        Nx = self.Nx
        idx = np.arange((Nx + 1) * (Ny + 1)).reshape(Nx + 1, Ny + 1)
        libre = np.ones((Nx + 1, Ny + 1), bool)
        libre[:, Ny] = False
        if dir_izq:
            libre[0, :] = False
        if dir_der:
            libre[Nx, :] = False
        self.libre = libre
        self.nlibre = int(libre.sum())
        self.pos = np.flatnonzero(libre.ravel())
        # triángulos: diagonal alternada
        t = []
        for i in range(Nx):
            for j in range(Ny):
                A, B, C, D = idx[i, j], idx[i + 1, j], idx[i + 1, j + 1], idx[i, j + 1]
                if (i + j) % 2 == 0:
                    t += [(A, B, C), (A, C, D)]
                else:
                    t += [(A, B, D), (B, C, D)]
        self.tri = jnp.asarray(np.array(t))
        self.eta = jnp.asarray(np.linspace(0, 1, Ny + 1))
        self.xj = jnp.asarray(self.xs)
        # pesos de trapecios por franja
        W = np.zeros((len(franjas), Nx + 1))
        for k, (i0, i1) in enumerate(franjas):
            for i in range(i0, i1):
                h = self.xs[i + 1] - self.xs[i]
                W[k, i] += h / 2
                W[k, i + 1] += h / 2
        self.W = jnp.asarray(W)
        self.anchos = jnp.asarray([self.xs[i1] - self.xs[i0] for i0, i1 in franjas])
        self._vg = jax.jit(jax.value_and_grad(self._obj))
        self._vg_u = jax.jit(jax.value_and_grad(self._obj_u))
        self._R = jax.jit(self._rayleigh)

    # --- perfil ---
    def perfil(self, th):
        return self.amin + (1 - self.amin) * jax.nn.sigmoid(th)

    def th_de(self, a):
        z = (np.clip(a, self.amin + 1e-6, 1 - 1e-6) - self.amin) / (1 - self.amin)
        return np.log(z / (1 - z))

    # --- cociente ---
    def _rayleigh(self, ul, a):
        u = jnp.zeros((self.Nx + 1) * (self.Ny + 1)).at[self.pos].set(ul)
        X = jnp.repeat(self.xj[:, None], self.Ny + 1, 1).ravel()
        Y = (a[:, None] * self.eta[None, :] / 2).ravel()
        T = self.tri
        x1, x2, x3 = X[T[:, 0]], X[T[:, 1]], X[T[:, 2]]
        y1, y2, y3 = Y[T[:, 0]], Y[T[:, 1]], Y[T[:, 2]]
        u1, u2, u3 = u[T[:, 0]], u[T[:, 1]], u[T[:, 2]]
        det = (x2 - x1) * (y3 - y1) - (x3 - x1) * (y2 - y1)
        gx = ((u2 - u1) * (y3 - y1) - (u3 - u1) * (y2 - y1)) / det
        gy = (-(u2 - u1) * (x3 - x1) + (u3 - u1) * (x2 - x1)) / det
        area = jnp.abs(det) / 2
        E = jnp.sum(area * (gx**2 + gy**2) ** 2)
        p1 = u1 + u2 + u3
        p2 = u1**2 + u2**2 + u3**2
        p3 = u1**3 + u2**3 + u3**3
        p4 = u1**4 + u2**4 + u3**4
        h4 = (p1**4 + 6 * p1**2 * p2 + 3 * p2**2 + 8 * p1 * p3 + 6 * p4) / 24
        M = jnp.sum(area * h4) / 15
        return E / M

    def restr(self, a):
        return (self.W @ a) / self.anchos - 0.5

    def _obj(self, z, lam, mu):
        ul, th = z[: self.nlibre], z[self.nlibre:]
        a = self.perfil(th)
        c = self.restr(a)
        pen = 0.5 * mu * jnp.sum(jnp.maximum(0.0, c + lam / mu) ** 2)
        return jnp.log(self._rayleigh(ul, a)) + pen

    def _obj_u(self, ul, a):
        return jnp.log(self._rayleigh(ul, a))

    # --- resolver con perfil fijo ---
    def autovalor(self, a, u0=None, maxiter=20000):
        a = jnp.asarray(a)
        if u0 is None:
            u0 = self.u_inicial(np.asarray(a))
        f = lambda v: tuple(np.asarray(t, float) for t in self._vg_u(jnp.asarray(v), a))
        r = minimize(f, u0, jac=True, method="L-BFGS-B",
                     options=dict(maxiter=maxiter, maxfun=4 * maxiter, ftol=1e-15, gtol=1e-10, maxcor=30))
        return float(np.exp(r.fun)), r.x

    def u_inicial(self, a):
        eta = np.linspace(0, 1, self.Ny + 1)
        U = np.cos(np.pi * eta / 2)[None, :] * np.maximum(a - 0.3 * a.max(), 1e-3)[:, None] ** 2
        return U.ravel()[self.pos]

    # --- optimización conjunta (lagrangiano aumentado) ---
    def optimiza(self, a0, vueltas=12, mu=200.0, maxiter=4000, verbose=False):
        a0 = np.asarray(a0, float)
        lam0, u0 = self.autovalor(a0, maxiter=3000)
        z = np.concatenate([u0 / np.abs(u0).max(), self.th_de(a0)])
        lam = np.zeros(len(self.franjas))
        for v in range(vueltas):
            f = lambda zz: tuple(np.asarray(t, float) for t in self._vg(jnp.asarray(zz), jnp.asarray(lam), mu))
            r = minimize(f, z, jac=True, method="L-BFGS-B",
                         options=dict(maxiter=maxiter, maxfun=4 * maxiter, ftol=1e-15, gtol=1e-9, maxcor=30))
            z = r.x
            z[: self.nlibre] /= np.abs(z[: self.nlibre]).max()
            a = np.asarray(self.perfil(jnp.asarray(z[self.nlibre:])))
            c = np.asarray(self.restr(jnp.asarray(a)))
            lam = np.maximum(0.0, lam + mu * c)
            R = float(self._R(jnp.asarray(z[: self.nlibre]), jnp.asarray(a)))
            if verbose:
                print(f"   vuelta {v}: R/K = {R / K:.4f}  restr = {np.round(c, 5)}  mult = {np.round(lam, 3)}", flush=True)
            if v >= 3 and np.all(np.abs(np.minimum(c, 0) * lam) < 1e-6) and np.all(c < 2e-5):
                break
        # valor final: se reescala el perfil dentro de cada franja para cumplir exacto
        a_adm = a.copy()
        for k, (i0, i1) in enumerate(self.franjas):
            if c[k] > 0:
                a_adm[i0:i1 + 1] = np.maximum(self.amin, a_adm[i0:i1 + 1] * 0.5 / (0.5 + c[k]) )
        c_adm = np.asarray(self.restr(jnp.asarray(a_adm)))
        Radm, u = self.autovalor(a_adm, u0=z[: self.nlibre])
        return dict(R=Radm, a=a_adm, u=u, restr=c_adm, R_al=R)
