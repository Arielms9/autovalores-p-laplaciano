"""Una fase en el rectángulo entero R = (0,a)x(0,1), a = sqrt(8/3):
    Psi(e) = inf { lambda_1(4; D) : D en R, |D ∩ S_j| <= |S_j|/2, j=1,2,3 },
con S_j tres franjas verticales iguales que cubren (e, a-e).  Por Steiner en
y alcanza con tubos.  Por el lema de bisección, lambda_4(4;R) >= Psi(e).
Umbral a superar: mu_31 = 13.83 K.  Cota trivial por arriba: mu_12 = 16.77 K
(la media banda es admisible)."""
import sys, time
import numpy as np
from tubo import Tubo, K

A = np.sqrt(8 / 3)

def malla(e, ne, ns):
    s = (A - 2 * e) / 3
    cortes = [0, e, e + s, e + 2 * s, e + 3 * s, A]
    n = [ne, ns, ns, ns, ne]
    xs = [0.0]
    for k in range(5):
        xs += list(np.linspace(cortes[k], cortes[k + 1], n[k] + 1)[1:])
    fr = [(ne, ne + ns), (ne + ns, ne + 2 * ns), (ne + 2 * ns, ne + 3 * ns)]
    return np.array(xs), fr, s

def disco(xs, c, r, amin=0.01):
    return np.maximum(2 * np.sqrt(np.maximum(r * r - (xs - c) ** 2, 0)), amin)

def corre(e, dx=0.03, Ny=14, semillas=2, verbose=False, vueltas=8, maxiter=1500):
    s = (A - 2 * e) / 3
    ne, ns = max(4, round(e / dx)), max(6, round(s / dx))
    xs, fr, s = malla(e, ne, ns)
    T = Tubo(xs, Ny, True, True, fr)
    en_borde = (xs < e) | (xs > A - e)
    ini = {
        'banda': np.where(en_borde, 0.99, 0.5),
        'banda_izq': np.where(xs < e, 0.99, np.where(xs > A - e, 0.3, 0.5)),
        'rect_borde': np.where(xs < e + s / 2, 0.99, 0.02),
        'rect_medio': np.where(np.abs(xs - (e + s)) < s / 2, 0.99, 0.02),
        'disco_borde': disco(xs, 0.34, 0.34),
        'disco_corte': disco(xs, e + s, 0.31),
        'disco_centro': disco(xs, A / 2, 0.30),
        'onda': np.where(en_borde, 0.99, 0.5 + 0.2 * np.cos(2 * np.pi * (xs - e) / s)),
        'onda2': np.where(en_borde, 0.99, 0.5 + 0.2 * np.cos(np.pi * (xs - e) / s)),
    }
    rng = np.random.default_rng(1)
    for k in range(semillas):
        c = rng.uniform(-0.2, 0.2, 6)
        ini[f'azar{k}'] = np.clip(0.55 + sum(c[m] * np.cos((m + 1) * np.pi * xs / A) for m in range(6)), 0.02, 0.99)
    mejor = None
    for nombre, a0 in ini.items():
        t = time.time()
        res = T.optimiza(a0, verbose=verbose, vueltas=vueltas, maxiter=maxiter)
        res['xs'] = xs
        print(f"e={e:.4f} s={s:.4f} {nombre:12s} R/K={res['R']/K:8.4f} restr={np.round(res['restr'],4)} [{time.time()-t:.0f}s]", flush=True)
        if mejor is None or res['R'] < mejor['R']:
            mejor = res; mejor['nombre'] = nombre
    return mejor

if __name__ == '__main__':
    es = [float(t) for t in sys.argv[1:]] or [A / 6]
    for e in es:
        m = corre(e)
        np.save(f"/tmp/claude-0/s/479549381670/scratchpad/p4/global_e{e:.3f}.npy", np.vstack([m['xs'], m['a']]))
        print(f"==> e={e:.4f}: Psi/K <= {m['R']/K:.4f} ({m['nombre']});  umbral 13.83, tope 16.77", flush=True)
        print('    perfil:', np.round(m['a'][::2], 2), flush=True)
