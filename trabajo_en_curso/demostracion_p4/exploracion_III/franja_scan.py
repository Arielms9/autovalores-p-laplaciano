import numpy as np, sys
from franja import *
a = np.sqrt(8/3)
M, N = int(sys.argv[2]), int(sys.argv[3])
for w in [float(x) for x in sys.argv[1].split(',')]:
    l = (a-w)/2
    import io, contextlib
    with contextlib.redirect_stdout(io.StringIO()):
        rm = run(w, 'NN', M, N, nrand=3); ro = run(l, 'DN', M, N, nrand=3)
    print(f"w={w:.3f}  nu_central={rm[0]:.2f} ({rm[1]})   l={l:.4f}  nu_lateral={ro[0]:.2f} ({ro[1]})", flush=True)
