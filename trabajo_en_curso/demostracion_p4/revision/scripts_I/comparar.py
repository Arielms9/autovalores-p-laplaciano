"""Compara EXACTAMENTE (como fracciones) dos volcados de coeficientes."""
import sys, json
from fractions import Fraction as Fr
a = json.load(open(sys.argv[1])); b = json.load(open(sys.argv[2]))
ok = True
for name in ("N", "D"):
    ka, kb = set(a[name]), set(b[name])
    keys = ka | kb
    dif = [k for k in keys if Fr(a[name].get(k, "0")) != Fr(b[name].get(k, "0"))]
    print(name, ": monomios", len(keys), " diferencias exactas:", len(dif))
    for k in dif[:5]:
        print("   ", k, a[name].get(k), b[name].get(k))
    ok = ok and not dif
print("IDENTICOS" if ok else "DISTINTOS")
sys.exit(0 if ok else 1)
