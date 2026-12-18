# (a) independent check of the formula for Delta_p(psi(s)) by symbolic differentiation (n=2,3)
# (b) stress test with K at its minimal admissible values (K=4, K=2F^2), ignoring 8M0/sigma0
import numpy as np
rng = np.random.default_rng(7)


def flux(x, n, alpha, L, p, K, k):
    nx = np.linalg.norm(x)
    s = x[-1] + 2*L*nx**(1+alpha)
    gs = 2*L*(1+alpha)*nx**(alpha-1)*x; gs[-1] += 1
    gv = K*(1-k*(1+alpha)*s**alpha)*gs
    return np.linalg.norm(gv)**(p-2)*gv

def formula(x, n, alpha, L, p, K, k):
    nx = np.linalg.norm(x)
    s = x[-1] + 2*L*nx**(1+alpha)
    gs = 2*L*(1+alpha)*nx**(alpha-1)*x; gs[-1] += 1
    ngs = np.linalg.norm(gs); nu = gs/ngs
    H = 2*L*(1+alpha)*nx**(alpha-1)*(np.eye(n)+(alpha-1)*np.outer(x, x)/nx**2)
    psi1 = K*(1-k*(1+alpha)*s**alpha); psi2 = -K*k*alpha*(1+alpha)*s**(alpha-1)
    return (psi1*ngs)**(p-2)*((p-1)*psi2*ngs**2+psi1*(np.trace(H)+(p-2)*nu@H@nu))

mx = 0
for n in [2, 3, 5]:
    for alpha in [1/3, 0.5, 1.0]:
        for p in [1.5, 2.5, 3.0]:
            L = 2.0; k = 8*(8*(n+1)*L+1)/alpha; K = 5.0
            sig0 = (4*k)**(-1/alpha)
            cnt = 0
            while cnt < 20:
                rad = (sig0/L)**(1/(1+alpha))*rng.uniform(0.01, 1)
                d = rng.normal(size=n); d /= np.linalg.norm(d); x = d*rad
                sv = x[-1] + 2*L*rad**(1+alpha)
                if x[-1] > -L*np.linalg.norm(x[:-1])**(1+alpha) and 0 < sv < sig0:
                    h = 1e-5*min(rad, sv)
                    div = 0.0
                    for i in range(n):
                        e = np.zeros(n); e[i] = h
                        div += (flux(x+e, n, alpha, L, p, K, k)[i]-flux(x-e, n, alpha, L, p, K, k)[i])/(2*h)
                    f = formula(x, n, alpha, L, p, K, k)
                    mx = max(mx, abs(div-f)/abs(f)); cnt += 1
print('max rel diff: finite-difference divergence of |Dv|^{p-2}Dv vs formula of the draft:', mx)
def stress(n, alpha, L, p, K, N=200000):
    r = min(1.0, (1.0/(8*L))**(1.0/alpha))
    k = 8*(8*(n+1)*L+1)/alpha
    sigma0 = min((4*k)**(-1/alpha), L*r**(1+alpha)/2)
    Rtop = min(r, (sigma0/L)**(1/(1+alpha)))
    rad = Rtop*rng.uniform(0, 1, size=N)**rng.choice([1, 3, 10], size=N)
    d = rng.normal(size=(N, n)); d /= np.linalg.norm(d, axis=1)[:, None]
    x = d*rad[:, None]
    nx = np.linalg.norm(x, axis=1); xpn = np.linalg.norm(x[:, :n-1], axis=1)
    s = x[:, n-1] + 2*L*nx**(1+alpha)
    ok = (x[:, n-1] >= -L*xpn**(1+alpha)) & (s < sigma0) & (s > 0)
    x = x[ok]; nx = nx[ok]; s = s[ok]
    gs = 2*L*(1+alpha)*nx[:, None]**(alpha-1)*x; gs[:, n-1] += 1
    ngs = np.linalg.norm(gs, axis=1); nu = gs/ngs[:, None]; xr = x/nx[:, None]
    lr = 2*L*(1+alpha)*alpha*nx**(alpha-1); lt = 2*L*(1+alpha)*nx**(alpha-1)
    nur = np.sum(nu*xr, axis=1)
    psi1 = K*(1-k*(1+alpha)*s**alpha); psi2 = -K*k*alpha*(1+alpha)*s**(alpha-1)
    Dp = (psi1*ngs)**(p-2)*((p-1)*psi2*ngs**2 + psi1*(lr+(n-1)*lt+(p-2)*(lt*(1-nur**2)+lr*nur**2)))
    # also the intermediate bound: Dp <= -|grad v|^{p-2} K s^{alpha-1}
    inter = np.max(Dp/((psi1*ngs)**(p-2)*K*s**(alpha-1)))   # should be <= -1
    return len(s), (-Dp).min()/np.sqrt(K/2), inter

w = np.inf; wi = -np.inf
for n in [2, 3, 5, 10]:
    for alpha in [0.1, 0.5, 1.0]:
        for L in [1.0, 10.0]:
            for p in [1.5, 1.6, 2.0, 2.9, 3.0]:
                for K in [4.0, 50.0, 1e6]:
                    N, a, b = stress(n, alpha, L, p, K)
                    w = min(w, a); wi = max(wi, b)
                    if a < 1 or b > -1 or N < 1000: print('BAD', n, alpha, L, p, K, N, a, b)
print('worst (-Dp)/sqrt(K/2):', w, '   worst Dp/(|gv|^{p-2}K s^{a-1}) (must be <=-1):', wi)
