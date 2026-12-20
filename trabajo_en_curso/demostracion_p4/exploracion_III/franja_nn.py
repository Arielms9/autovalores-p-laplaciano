import numpy as np, sys, io, contextlib
from franja import *
for w in [float(x) for x in sys.argv[1].split(',')]:
    for (M, N) in [(12, 14), (14, 20)]:
        with contextlib.redirect_stdout(io.StringIO()):
            rm = run(w, 'NN', M, N, nrand=3)
        S = Strip(w, 'NN', M, N); c = np.zeros((M, N)); c[0, 1] = 1
        with contextlib.redirect_stdout(io.StringIO()):
            Rh = solve(S, c.ravel())[0]
        print(f"NN w={w:.4f} base {M}x{N}: nu ~ {rm[0]:.2f} ({rm[1]}); corte horizontal en la misma base: {Rh:.2f}", flush=True)
