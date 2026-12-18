import numpy as np, itertools
rng = np.random.default_rng(1)

# ---------- (a) sup of |grad P_j| on B_1 and AM-GM bound ----------
def gradP(y, idx):
    # gradient of prod_{l in idx} y_l ; y shape (N,n)
    N, n = y.shape
    g = np.zeros_like(y)
    for i in idx:
        others = [l for l in idx if l != i]
        g[:, i] = np.prod(y[:, others], axis=1)
    return g
print("(a) sup |grad P_j| on unit sphere vs bounds")
for j in range(2, 7):
    y = rng.normal(size=(400000, j)); y /= np.linalg.norm(y, axis=1)[:, None]
    s = np.linalg.norm(gradP(y, list(range(j))), axis=1).max()
    exact = 1.0 if j == 2 else np.sqrt(j**(2-j))
    print(j, "sampled sup", round(s, 5), "exact sqrt(j^(2-j))", round(exact, 5),
          "draft bound sqrt(j (j-1)^(1-j))", round(np.sqrt(j*(j-1.0)**(1-j)), 5))

# ---------- (b) eq:inv by finite differences ----------
def plap(fun, y, p, h=1e-3):
    # p-Laplacian via divergence of flux with central differences
    n = len(y)
    def grad(x):
        g = np.zeros(n)
        for i in range(n):
            e = np.zeros(n); e[i] = h
            g[i] = (fun(x+e)-fun(x-e))/(2*h)
        return g
    d = 0.0
    for i in range(n):
        e = np.zeros(n); e[i] = h
        gp = grad(y+e); gm = grad(y-e)
        d += (np.linalg.norm(gp)**(p-2)*gp[i] - np.linalg.norm(gm)**(p-2)*gm[i])/(2*h)
    return d
print("(b) eq:inv: Delta_p v(y) vs sigma^p |A|^(2-p) A^-1 (Delta_p w)(z+sigma y)")
w = lambda x: np.sin(1.3*x[0])*np.cosh(0.7*x[1])*(1+0.3*x[2]) + 0.2*x[0]*x[1]*x[2]
for p in [1.5, 2.4, 3.0]:
    for A in [0.37, -2.1]:
        z = np.array([0.1, -0.2, 0.3]); sig = 0.45; y = np.array([0.3, 0.2, -0.4])
        v = lambda x: w(z+sig*x)/A
        lhs = plap(v, y, p); rhs = sig**p*abs(A)**(2-p)/A*plap(w, z+sig*y, p, h=1e-3*sig)
        # and |w|^{p-2}w = |A|^{p-2}A |v|^{p-2} v
        a1 = abs(w(z+sig*y))**(p-2)*w(z+sig*y); a2 = abs(A)**(p-2)*A*abs(v(y))**(p-2)*v(y)
        print(f"p={p} A={A}: {lhs:.6f} {rhs:.6f} | {a1:.6f} {a2:.6f}")

# ---------- (c) eq:Eprofile: find sup of error/(s/theta) ----------
print("(c) eq:Eprofile: max over samples of  err / (s/theta)")
def Eprofile_ratio(n, trials=4000):
    worst = 0
    for _ in range(trials):
        b = rng.uniform(0.3, 3.0, size=n)
        bmin = b.min()
        theta = rng.uniform(0.01, 1.0)*min(1.0, bmin/4)
        m = rng.integers(2, n+1)
        I = rng.choice(n, size=m, replace=False)
        notI = [l for l in range(n) if l not in I]
        z = np.zeros(n)
        for l in I: z[l] = b[l]*rng.integers(-2, 3)
        for l in notI:
            d = rng.uniform(theta, b[l]/2) if rng.random() < 0.7 else theta
            z[l] = b[l]*rng.integers(-2, 3) + rng.choice([-1, 1])*d
        s = rng.uniform(0.001, 1.0)*theta/2
        if rng.random() < 0.3: s = theta/2
        A = np.prod([np.pi/b[l]*np.cos(np.pi*z[l]/b[l]) for l in I])*np.prod([np.sin(np.pi*z[l]/b[l]) for l in notI])
        # lower bound on |A| (c_E = 1)
        assert abs(A) >= (2*theta/b.max())**n*(1-1e-12)
        y = rng.normal(size=(300, n)); y /= np.linalg.norm(y, axis=1)[:, None]
        y *= rng.uniform(0, 1, size=(300, 1))**(1.0/n)
        y[:100] /= np.linalg.norm(y[:100], axis=1)[:, None]
        X = z + s*y
        S = np.sin(np.pi*X/b); Cc = np.cos(np.pi*X/b)*np.pi/b
        gE = np.zeros_like(X)
        for i in range(n):
            gE[:, i] = Cc[:, i]*np.prod(np.delete(S, i, axis=1), axis=1)
        err = np.linalg.norm(s*gE/(s**m*A) - gradP(y, list(I)), axis=1).max()
        worst = max(worst, err/(s/theta))
    return worst
for n in [2, 3, 4, 5]:
    print("n =", n, " worst ratio ~", round(Eprofile_ratio(n), 3))
