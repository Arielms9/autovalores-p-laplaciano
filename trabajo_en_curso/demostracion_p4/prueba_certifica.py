import sys,numpy as np,time
from fractions import Fraction as Fr
sys.path.insert(0,'/home/user/autovalores-p-laplaciano/trabajo_en_curso/exploracion_p4')
from certifica import *
# toy check: span{e11,e21,e31}: float sup vs certification just above / just below
from lib import Box
a=np.sqrt(8/3); b=Box(a,1,[1,2,3],[1],60,60)
rng=np.random.default_rng(0); S=rng.normal(size=(20000,3)); S/=np.abs(S).max(axis=1)[:,None]
vals=np.array([b.R(s,4.0) for s in S])/np.pi**4; print("float sup ~",vals.max())
fs=[{(1,1):1},{(2,1):1},{(3,1):1}]
for c in (Fr(str(round(vals.max()*1.01,4))),Fr(str(round(vals.max()*0.99,4)))):
    t=time.time(); ok,st=certify_sup_below(fs,Fr(3,8),c); print("c =",float(c),"certified:",ok,st['boxes'],"boxes",round(time.time()-t,2),"s")
