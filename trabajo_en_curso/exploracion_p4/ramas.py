import numpy as np
from lib import *
a=np.sqrt(8/3)
modes=[(1,1),(2,1),(3,1),(1,2),(2,2),(4,1),(3,2),(5,1),(4,2),(1,3),(6,1),(2,3),(5,2)]
ps=[2.0,2.25,2.5,3.0,3.5,4.0]
print("mode  "+"  ".join(f"p={p:<8}" for p in ps))
tab={}
for (m,n) in modes:
    row=[lam1_cell(a/m,1/n,p,K=14) for p in ps]; tab[(m,n)]=row
    print((m,n),"  ".join(f"{v:10.3f}" for v in row))
print("order at each p:")
for j,p in enumerate(ps):
    o=sorted(modes,key=lambda k:tab[k][j]); print(p,o[:9])
