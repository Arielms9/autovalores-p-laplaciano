"""Rounds a numerically optimised 3-dimensional subspace (float coefficients, basis sin(m pi x/a) sin(n pi y),
m = 1..M, n = 1..N, m-major order) to integer coefficients and stores it in subespacio_16x10.json.
Usage: python3 genera_subespacio.py Q.npy M N escala"""
import sys, json, numpy as np
Q = np.load(sys.argv[1]); M, N, sc = int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
funcs = []
for k in range(Q.shape[1]):
    c = Q[:, k].reshape(M, N)
    f = {f"{m+1},{n+1}": int(round(sc * c[m, n])) for m in range(M) for n in range(N) if round(sc * c[m, n]) != 0}
    funcs.append(f)
json.dump(dict(M=M, N=N, escala=sc, alpha="3/8", funcs=funcs), open("subespacio_16x10.json", "w"), indent=0)
print([len(f) for f in funcs])
