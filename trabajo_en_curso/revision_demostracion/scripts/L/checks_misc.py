# Misc numerical checks: lem:sup exponents/product, structure conditions (1.1)', (1.10a,b) for A=|xi|^{p-2}xi
import numpy as np
rng = np.random.default_rng(1)
# lem:sup
worst = 0
for n in range(2, 12):
    for p in np.linspace(1.5, 3, 31):
        p0 = n*p/(n-1+p); kap = n/(n-1)
        assert 1 <= p0 <= p+1e-14 and p0 < n
        worst = max(worst, abs(n*p0/(n-p0)-kap*p), abs(p0*(n-1)/(n-p0)-p))
        e = 1/p0-1/p
        assert abs(e-(p-1)/(n*p)) < 1e-14 and 0 < e <= 2/(3*n)+1e-14
    i = np.arange(0, 4000)
    S1 = np.sum(kap**(-i.astype(float))); S2 = np.sum(i*kap**(-i.astype(float)))
    assert abs(S1-n) < 1e-8*n and abs(S2-n*(n-1)) < 1e-8*n*n
print('lem:sup exponent identities OK, max err', worst, '; product = (S Lam^{2/3})^n * kappa^{n(n-1)}')
# structure conditions with g(t)=t^{p-1}/2
mn, mx, mf = np.inf, 0, 0
for n in [2, 3, 5, 10]:
    for p in np.linspace(1.5, 3, 16):
        for _ in range(200):
            xi = rng.normal(size=n)*10**rng.uniform(-3, 3)
            a = np.linalg.norm(xi)**(p-2)*(np.eye(n)+(p-2)*np.outer(xi, xi)/(xi@xi))
            gg = 0.5*np.linalg.norm(xi)**(p-2)       # g(|xi|)/|xi|
            ev = np.linalg.eigvalsh(a)
            mn = min(mn, ev[0]/gg); mx = max(mx, ev[-1]/gg)
            mf = max(mf, np.linalg.norm(a)/(gg*4*np.sqrt(n)))
print('min eig/(g/|xi|) =', mn, '(must be >=1);  max eig/(g/|xi|) =', mx, '(<=4);  Frobenius/(4 sqrt n g/|xi|) =', mf, '(<=1)')
print('t g\'/g = p-1 in [0.5, 2];  g(1)=1/2')
