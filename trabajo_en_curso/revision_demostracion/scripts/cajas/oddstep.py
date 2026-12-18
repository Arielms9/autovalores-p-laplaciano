# Sampling check of the algebra of Proposition prop:odd (Step 0/Step 1 and Step 3),
# with made-up values for the inductive constants eps_m and for rho, C_1.
import numpy as np, itertools
rng = np.random.default_rng(7)
def gradP(y, idx):
    g = np.zeros_like(y)
    for i in idx:
        others = [l for l in idx if l != i]
        g[:, i] = np.prod(y[:, others], axis=1)
    return g
def run(n, j, rho, C1, eps):   # eps: dict m->eps_m for m<j
    th = {1: rho/(2*np.sqrt(j))}; sg = {}
    for h in range(1, j-1):
        sg[h] = eps[j-h]*th[h]/(10*j); th[h+1] = sg[h]/(8*np.sqrt(n))
    th[j] = th[j-1]
    cands = [1/(8*C1), 0.5*np.prod([th[l] for l in range(1, j)])]
    for h in range(1, j-1):
        cands.append(0.5*eps[j-h]*sg[h]**(j-h-1)*th[h]**h)
    eps0 = min(cands)
    assert all(th[l] > th[l+1] for l in range(1, j-1))
    bad = 0; cases = {}
    N = 200000
    # sample D, biased towards small coordinates (log-uniform) to hit all cases
    yp = np.exp(rng.uniform(np.log(1e-9), 0, size=(N, j)))*rng.choice([-1, 1], size=(N, j))
    r = np.linalg.norm(yp, axis=1); target = rng.uniform(rho/2, 0.5, size=N)
    scale_big = rng.random(N) < 0.5
    yp = np.where(scale_big[:, None], yp*(target/r)[:, None], yp)
    ypp = rng.uniform(-0.5, 0.5, size=(N, n-j)) if n > j else np.zeros((N, 0))
    ok = (np.linalg.norm(yp, axis=1) >= rho/2) & (np.linalg.norm(yp, axis=1) <= 0.5)
    if n > j: ok &= np.linalg.norm(ypp, axis=1) <= 0.5
    yp, ypp = yp[ok], ypp[ok]
    for a in range(len(yp)):
        y = np.concatenate([yp[a], ypp[a]])
        order = np.argsort(-np.abs(yp[a])); srt = np.abs(yp[a])[order]
        assert srt[0] >= th[1]*(1-1e-12)
        h = 0
        while h < j and srt[h] >= th[h+1]: h += 1
        cases[h] = cases.get(h, 0)+1
        if h >= j-1:
            gp = np.linalg.norm(gradP(y[None, :], list(range(j)))[0])
            if gp < 2*eps0*(1-1e-12): bad += 1
        else:
            m = j-h; I = list(order[h:]); L = list(order[:h])
            assert all(abs(y[l]) < th[h+1] for l in I) and all(abs(y[l]) >= th[h] for l in L)
            yh = y.copy(); yh[I] = 0
            if not np.linalg.norm(y-yh) < sg[h]/8: bad += 1
            # yh as centre (worst case |z_l| = th[h] is allowed in Y): test the profile estimate
            z = yh.copy()
            if rng.random() < 0.5:
                for l in L: z[l] = np.sign(z[l])*th[h]
            if not (np.linalg.norm(z)+sg[h] < 1): bad += 1
            x = rng.normal(size=(40, n)); x /= np.linalg.norm(x, axis=1)[:, None]
            Pi = np.prod(z[L]); sig = sg[h]
            lhs = gradP(z+sig*x, list(range(j)))/(sig**(m-1)*Pi)
            d = np.linalg.norm(lhs-gradP(x, I), axis=1).max()
            if d > eps[m]/2: bad += 1
            if eps0/(sig**(m-1)*abs(Pi)) > eps[m]/2*(1+1e-12): bad += 1
    return eps0, cases, bad
for (n, j) in [(2, 2), (3, 2), (3, 3), (4, 4), (5, 3), (5, 5), (6, 6)]:
    eps = {m: 10.0**(-m) for m in range(2, j)}       # fake inductive constants
    e0, cases, bad = run(n, j, 1/8, 1.0, eps)
    print(f"n={n} j={j}: eps0={e0:.3e} cases(h:count)={dict(sorted(cases.items()))} violations={bad}")
    eps = {m: 1.0 for m in range(2, j)}               # extreme: eps_m = 1
    e0, cases, bad = run(n, j, 1/8, 1.0, eps)
    print(f"      eps_m=1: eps0={e0:.3e} cases={dict(sorted(cases.items()))} violations={bad}")
# Step 3 series
for j in range(2, 8):
    rho = 0.25; r = rho**((3*j+1)/4)*(8/7)**0.25
    print("j", j, "ratio", round(r, 5), "sum", round(1/(1-r), 5))
