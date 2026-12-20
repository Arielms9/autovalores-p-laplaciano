"""Arnes de comparacion: ejecuta el exacto.py DE LOS AUTORES y vuelca sus coeficientes a JSON.
(No forma parte de la implementacion independiente; solo sirve para comparar.)
Uso: python3 volcar_autores.py DIR_AUTORES subespacio.json salida.json"""
import sys, json
from fractions import Fraction as Fr
sys.dont_write_bytecode = True
sys.path.insert(0, sys.argv[1])
from exacto import pair_forms, quartic_coeffs
d = json.load(open(sys.argv[2]))
funcs = [{tuple(map(int, k.split(","))): v for k, v in f.items()} for f in d["funcs"]]
pairs, TN, TD = pair_forms(funcs, Fr(d["alpha"]))
k = len(funcs)
cN = quartic_coeffs(pairs, TN, k); cD = quartic_coeffs(pairs, TD, k)
json.dump({"alpha": d["alpha"],
           "N": {",".join(map(str, e)): str(Fr(v)) for e, v in sorted(cN.items())},
           "D": {",".join(map(str, e)): str(Fr(v)) for e, v in sorted(cD.items())}},
          open(sys.argv[3], "w"), indent=1)
print("ok", len(cN), len(cD))
