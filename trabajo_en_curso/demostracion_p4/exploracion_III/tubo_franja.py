"""Una fase en la franja Neumann (0,s)x(0,1): inf de lambda_1 mixto entre
tubos de área <= s/2.  Conjetura a testear: vale min(semidisco, banda)."""
import sys, time
import numpy as np
from tubo import Tubo, K

def corre(s, Nx=40, Ny=24, semillas=3, verbose=False):
    xs = np.linspace(0, s, Nx + 1)
    T = Tubo(xs, Ny, False, False, [(0, Nx)])
    r = np.sqrt(s / np.pi)
    ini = {
        'banda': 0.5 * np.ones(Nx + 1),
        'semidisco': np.maximum(np.where(xs < r, 2 * np.sqrt(np.maximum(r * r - xs * xs, 0)), 0), 0.01),
        'lineal': np.clip(0.9 - 0.8 * xs / s, 0.01, 1),
        'escalon': np.where(xs < s / 2, 0.98, 0.02),
        'coseno': 0.5 + 0.3 * np.cos(np.pi * xs / s),
    }
    rng = np.random.default_rng(0)
    for k in range(semillas):
        c = rng.uniform(-0.25, 0.25, 4)
        ini[f'azar{k}'] = np.clip(0.5 + sum(c[m] * np.cos((m + 1) * np.pi * xs / s) for m in range(4)), 0.02, 1)
    out = {}
    for nombre, a0 in ini.items():
        t = time.time()
        res = T.optimiza(a0, verbose=verbose)
        out[nombre] = res
        a = res['a']
        print(f"s={s:.4f} {nombre:10s} R/K={res['R']/K:8.4f}  restr={res['restr'][0]:+.1e}  "
              f"a(0)={a[0]:.3f} a(s/2)={a[Nx//2]:.3f} a(s)={a[-1]:.3f}  [{time.time()-t:.0f}s]", flush=True)
    return out

if __name__ == '__main__':
    s = float(sys.argv[1]) if len(sys.argv) > 1 else 0.3643
    r = np.sqrt(s / np.pi)
    print(f"referencias: banda 16K; semidisco de área s/2: {14.6816 / r**4 / K:.4f} K (radio {r:.4f}, cabe si <= s y <= 1/2)")
    corre(s)
