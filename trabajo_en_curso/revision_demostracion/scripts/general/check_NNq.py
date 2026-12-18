# Referee B: random test of the pointwise bounds of Lemma lem:NNq and exponents of Lemma lem:upart.
import numpy as np
from scipy import integrate
rng = np.random.default_rng(0)

def m_val(xi, xip, expo):
    # m = int_0^1 |xi' + s(xi-xi')|^expo ds, with care for the singular point
    d = xi - xip; l2 = d@d
    f = lambda s: np.linalg.norm(xip + s*d)**expo
    pts = None
    if l2 > 0:
        s0 = -(xip@d)/l2
        if 0 < s0 < 1: pts = [s0]
    val, err = integrate.quad(f, 0, 1, points=pts, limit=400)
    return val

worst_inv, worst_m, worst_c = 0, 0, 0
for trial in range(20000):
    n = rng.integers(1, 4)
    tau = rng.uniform(0.001, 0.5)
    # magnitudes spread over many scales, directions random; include near-opposite / near-equal pairs
    def rv():
        v = rng.normal(size=n); v /= np.linalg.norm(v)
        return v*10**rng.uniform(-8, 0.5)
    xi, xip = rv(), rv()
    r = rng.uniform()
    if r < 0.2: xip = -xi*(1+rng.normal()*1e-3)
    elif r < 0.4: xip = xi*(1+rng.normal()*1e-3)
    elif r < 0.5: xip = -xi*rng.uniform(0, 3)
    a = max(np.linalg.norm(xi), np.linalg.norm(xip))
    # p>2: 1/m <= 8 a^{-tau}
    m_plus = m_val(xi, xip, tau)
    worst_inv = max(worst_inv, (1/m_plus)/(a**(-tau)))
    # p<2: m <= 4 a^{-tau}
    m_minus = m_val(xi, xip, -tau)
    worst_m = max(worst_m, m_minus/(a**(-tau)))
    if n == 1:
        worst_c = max(worst_c, (1-tau)*m_minus/(a**(-tau)))
print("sup of (1/m) a^tau  for p>2 (claimed <= 8):", worst_inv)
print("sup of m a^tau      for p<2 (claimed <= 4):", worst_m)
print("sup of c a^tau, n=1 for p<2 (claimed <= 4):", worst_c)

# extremal configuration for p<2: xi' = -xi (s0 = 1/2), tau = 1/2: m = (a)^{-tau} * int |2s-1|^{-tau} ds = a^{-tau}/(1-tau)
for tau in (0.1, 0.3, 0.5):
    print("tau", tau, " m a^tau at xi'=-xi:", 1/(1-tau), "  bound used in text 4^tau/(1-tau) =", 4**tau/(1-tau))

# Lemma upart exponents
for p in (1.5, 2.0, 3.0):
    for gam in (0.05, 0.25, 1.0):
        th = gam/(p+gam); beta = 0.5
        assert abs(p*th/(1-th) - gam) < 1e-12
        assert beta*th >= gam/8 - 1e-15, (p, gam)
print("upart exponents OK: p*theta/(1-theta)=gamma and beta*theta>=gamma/8 on p in [3/2,3], gamma in (0,1]")

# concavity of s -> theta_t(sqrt s)^2 on (0, K^2 e^-4]
M0 = 1.0
for M0 in (1.0, 5.0, 50.0):
    K = 4*np.e**2*(1+M0)**2
    for tm in (0.0, 0.1, 0.3, 0.5):
        s = np.exp(np.linspace(np.log(1e-300), np.log(K**2*np.e**-4), 200001))
        f = s**(1-tm)*(1+np.log(K)-0.5*np.log(s))**2
        d1 = np.diff(f)/np.diff(s)
        assert np.all(d1 > 0) and np.all(np.diff(d1) <= 1e-12*np.abs(d1[:-1])), (M0, tm)
print("theta_t(sqrt s)^2 increasing & concave on (0,K^2 e^-4]: OK; and 4 M0^2 <= K^2 e^-4:", all(4*M**2 <= (4*np.e**2*(1+M)**2)**2*np.e**-4 for M in (1,5,50,1e3)))
