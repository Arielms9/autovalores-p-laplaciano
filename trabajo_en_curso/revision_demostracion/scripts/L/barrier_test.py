# Numerical test of the barrier in lem:dist (eq:sprop and -Delta_p v >= F)
import numpy as np
rng = np.random.default_rng(12345)

def test(n, alpha, L, p, F, M0, r=None, N=200000):
    rmax = min(1.0, (1.0/(8*L))**(1.0/alpha))
    if r is None: r = rmax
    assert r**alpha <= 1/(8*L)+1e-15 and r <= 1 and L >= 1
    k = 8*(8*(n+1)*L+1)/alpha
    sigma0 = min((4*k)**(-1/alpha), L*r**(1+alpha)/2)
    K = max(4, 2*F**2, 8*M0/sigma0)
    # sample points in B_r∩{x_n >= -L|x'|^{1+alpha}}, concentrated at all scales (log-uniform radius)
    # radii down to scales where s<sigma0: |x| <= (sigma0/L)^{1/(1+alpha)}
    Rtop = min(r, (sigma0/L)**(1/(1+alpha)))
    logr = rng.uniform(np.log(Rtop)-40, np.log(Rtop), size=N)   # 17 decades
    rad = np.exp(logr)
    d = rng.normal(size=(N, n)); d /= np.linalg.norm(d, axis=1)[:, None]
    # bias half of samples close to the lower boundary x_n = -L|x'|^{1+alpha}
    x = d*rad[:, None]
    half = N//2
    xp = x[:half, :n-1]
    t = rng.uniform(0, 1, size=half)**4
    x[:half, n-1] = -L*np.linalg.norm(xp, axis=1)**(1+alpha) + t*rad[:half]
    nx = np.linalg.norm(x, axis=1)
    xpn = np.linalg.norm(x[:, :n-1], axis=1)
    ok = (nx < r) & (x[:, n-1] >= -L*xpn**(1+alpha)) & (nx > 0)
    x = x[ok]; nx = nx[ok]
    s = x[:, n-1] + 2*L*nx**(1+alpha)
    # eq:sprop
    e1 = np.min(s - L*nx**(1+alpha))            # >= 0 (up to rounding)
    e2 = np.max(s/nx)                           # <= 5/4
    gs = 2*L*(1+alpha)*nx[:, None]**(alpha-1)*x
    gs[:, n-1] += 1
    ngs = np.linalg.norm(gs, axis=1)
    e3 = (ngs.min(), ngs.max())                 # in [1/2,3/2]
    lam_rad = 2*L*(1+alpha)*alpha*nx**(alpha-1)
    lam_tan = 2*L*(1+alpha)*nx**(alpha-1)
    e4 = np.max(lam_tan/(4*L*nx**(alpha-1)))    # <=1
    pos = s > 0
    e5 = np.max((4*L*nx[pos]**(alpha-1))/(8*L*s[pos]**(alpha-1)))  # <=1
    # p-Laplacian of v on D
    inD = (s < sigma0) & (s > 0)
    x = x[inD]; nx = nx[inD]; s = s[inD]; gs = gs[inD]; ngs = ngs[inD]
    lam_rad = lam_rad[inD]; lam_tan = lam_tan[inD]
    nu = gs/ngs[:, None]
    xr = x/nx[:, None]
    lap_s = lam_rad + (n-1)*lam_tan
    nur = np.sum(nu*xr, axis=1)
    D2s_nunu = lam_tan*(1-nur**2) + lam_rad*nur**2
    psi1 = K*(1-k*(1+alpha)*s**alpha)
    psi2 = -K*k*alpha*(1+alpha)*s**(alpha-1)
    gv = psi1*ngs
    Dp = gv**(p-2)*((p-1)*psi2*ngs**2 + psi1*(lap_s+(p-2)*D2s_nunu))
    v = K*(s-k*s**(1+alpha))
    res = dict(n=n, alpha=alpha, L=L, p=p, F=F, M0=M0, K=K, sigma0=sigma0, npts=len(s),
               min_s_minus=e1, max_s_over_x=e2, grad_s=e3, hess1=e4, hess2=e5,
               psi1=(psi1.min()/K, psi1.max()/K), gradv=(gv.min()/K, gv.max()/K),
               min_minus_Dp_over_F=(-Dp).min()/F if F > 0 else np.inf,
               min_minus_Dp_over_sqrtK2=(-Dp).min()/np.sqrt(K/2),
               min_v_over_Ks2=(v/(K*s/2)).min(), max_v_over_Ks=(v/(K*s)).max(),
               psi_sigma0_over_4M0=K*(sigma0-k*sigma0**(1+alpha))/(4*M0))
    bad = []
    if e1 < -1e-14*1: bad.append('s>=L|x|^{1+a}')
    if e2 > 1.25+1e-12: bad.append('s<=5/4|x|')
    if e3[0] < 0.5-1e-12 or e3[1] > 1.5+1e-12: bad.append('|grad s|')
    if e4 > 1+1e-12 or e5 > 1+1e-12: bad.append('hess')
    if psi1.min() < K/2*(1-1e-12) or psi1.max() > K: bad.append('psi1')
    if gv.min() < K/4*(1-1e-12) or gv.max() > 1.5*K*(1+1e-12): bad.append('gradv')
    if (-Dp).min() < F: bad.append('-Dp>=F')
    if (-Dp).min() < np.sqrt(K/2): bad.append('-Dp>=sqrt(K/2)')
    if res['min_v_over_Ks2'] < 1 or res['max_v_over_Ks'] > 1: bad.append('v bounds')
    if res['psi_sigma0_over_4M0'] < 1: bad.append('psi(sigma0)>=4M0')
    res['bad'] = bad
    return res

allbad = 0; cnt = 0
worst = np.inf
for n in [2, 3, 4, 7]:
    for alpha in [0.05, 0.3, 0.5, 0.9, 1.0]:
        for L in [1.0, 3.0, 50.0]:
            for p in [1.5, 1.75, 2.0, 2.5, 3.0]:
                for (F, M0) in [(1.0, 1.0), (7.0, 2.0), (1e3, 10.0), (0.3, 1.0)]:
                    for rfac in [1.0, 0.3]:
                        rmax = min(1.0, (1.0/(8*L))**(1.0/alpha))
                        res = test(n, alpha, L, p, F, M0, r=rmax*rfac, N=20000)
                        cnt += 1
                        worst = min(worst, res['min_minus_Dp_over_sqrtK2'])
                        if res['bad'] or res['npts'] < 100:
                            allbad += 1
                            print('BAD', res)
print('cases', cnt, 'bad', allbad, 'worst (-Dp)/sqrt(K/2)', worst)
r = test(3, 0.5, 2.0, 1.5, 5.0, 2.0)
print(r)
