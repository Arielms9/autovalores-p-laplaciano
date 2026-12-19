"""Piece (I):  lambda_3(4; R) <= sup_{u in V} R_4(u) < c * pi^4,   R = (0,sqrt(8/3)) x (0,1),
V = span of the three integer sine polynomials stored in subespacio_16x10.json.   Exact rational arithmetic."""
import json, sys, time
from fractions import Fraction as Fr
from exacto import pair_forms, quartic_coeffs
from certifica import Poly, certify_positive
d = json.load(open("subespacio_16x10.json"))
funcs = [{tuple(map(int, k.split(","))): v for k, v in f.items()} for f in d["funcs"]]
alpha = Fr(d["alpha"]); c = Fr(sys.argv[1]) if len(sys.argv) > 1 else Fr(239, 25)
t = time.time(); pairs, TN, TD = pair_forms(funcs, alpha); print("exact forms: %.1f s" % (time.time() - t), flush=True)
cN = quartic_coeffs(pairs, TN, 3); cD = quartic_coeffs(pairs, TD, 3)
# quick float look at the sup (not part of the proof)
import numpy as np
rng = np.random.default_rng(0); S = rng.normal(size=(200000, 3))
def ev(co): 
    out = np.zeros(len(S))
    for e, v in co.items(): out += float(v) * S[:, 0]**e[0] * S[:, 1]**e[1] * S[:, 2]**e[2]
    return out
print("float sampled sup of R_4/pi^4 on V:", (ev(cN) / ev(cD)).max(), flush=True)
P = Poly({e: c * cD.get(e, 0) - cN.get(e, 0) for e in set(cN) | set(cD)}, 3)
t = time.time(); ok, st = certify_positive(P)
print("c =", c, "=", float(c), " certified:", ok, " boxes:", st['boxes'], " max depth:", st['maxdepth'], " %.1f s" % (time.time() - t))
