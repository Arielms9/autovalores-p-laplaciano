# sanity checks of exacto.py against floating point quadrature
import sys,numpy as np
from fractions import Fraction as Fr
sys.path.insert(0,'/home/user/autovalores-p-laplaciano/trabajo_en_curso/exploracion_p4')
from lib import Box
from exacto import *
a=np.sqrt(8/3); rng=np.random.default_rng(0)
M,N=5,4
b=Box(a,1,np.arange(1,M+1),np.arange(1,N+1),60,60)
C=rng.integers(-9,10,size=(M,N))
f={(m+1,n+1):int(C[m,n]) for m in range(M) for n in range(N) if C[m,n]!=0}
ex=rayleigh_over_pi4(f,Fr(3,8)); fl=b.R(C.ravel().astype(float),4.0)/np.pi**4
print("single function:",float(ex),fl)
# p=2-type check: e11 -> known closed form?  u=sin X sin Y: Nt=int (alpha cos^2X sin^2Y+sin^2X cos^2Y)^2
print("e11 exact:",rayleigh_over_pi4({(1,1):1},Fr(3,8)), "float:",b.R(b.mode(1,1),4.0)/np.pi**4)
# three functions, random direction
fs=[]; Cs=[]
for i in range(3):
    Ci=rng.integers(-9,10,size=(M,N)); Cs.append(Ci)
    fs.append({(m+1,n+1):int(Ci[m,n]) for m in range(M) for n in range(N) if Ci[m,n]!=0})
pairs,TN,TD=pair_forms(fs,Fr(3,8))
cN=quartic_coeffs(pairs,TN,3); cD=quartic_coeffs(pairs,TD,3)
s=rng.normal(size=3)
ev=lambda c:sum(float(v)*s[0]**e[0]*s[1]**e[1]*s[2]**e[2] for e,v in c.items())
print("3-dim form:",ev(cN)/ev(cD), b.R(sum(s[i]*Cs[i] for i in range(3)).ravel().astype(float),4.0)/np.pi**4)
