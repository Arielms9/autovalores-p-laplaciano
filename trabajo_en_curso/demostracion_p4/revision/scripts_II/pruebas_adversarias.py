"""Revision pieza (II): pruebas adversarias de certificado_II.py.
Copia certificado_II.py (sin modificarlo) a un directorio temporal propio, le pone al lado un campo_separable.json
perturbado y lo ejecuta.  Para cada caso compara el veredicto del verificador con un "oraculo" independiente que
decide si los datos satisfacen de verdad las hipotesis del argumento:
   estructura (g_0 = 0, nodos crecientes, longitudes, Phi > 0),
   (a) en todos los pares de nodos (Fractions),
   (b) con la formula exacta con logaritmos (mpmath, 40 digitos; no la cota de Pade),
   (c) m >= c (355/113)^4 y c > 0.
Un caso "ACEPTA con hipotesis falsas" seria un error de solidez del verificador.  "RECHAZA con hipotesis verdaderas" es
solo conservadurismo (la cota de Pade pierde ~1e-7).
"""
import json, os, sys, shutil, subprocess, tempfile, copy
from fractions import Fraction as Fr
from mpmath import mp, mpf
mp.dps = 40
aqui = os.path.dirname(os.path.abspath(__file__))
orig = os.path.abspath(os.path.join(aqui, "..", ".."))
base = json.load(open(os.path.join(orig, "campo_separable.json")))
tmp = tempfile.mkdtemp(prefix="adv_", dir=aqui)
shutil.copy(os.path.join(orig, "certificado_II.py"), os.path.join(tmp, "certificado_II.py"))

def oraculo(d, c):
    try:
        g = [Fr(x) for x in d["g"]]; P = [Fr(x) for x in d["Phi1"]]; Q = [Fr(x) for x in d["Phi2"]]; m = Fr(d["m"]); c = Fr(c)
    except Exception as e:
        return False, "datos ilegibles"
    n = len(g)
    if not (n >= 2 and len(P) == n and len(Q) == n): return False, "longitudes"
    if g[0] != 0 or any(g[i] >= g[i + 1] for i in range(n - 1)): return False, "nodos"
    if min(P) <= 0 or min(Q) <= 0: return False, "positividad"
    # (c): lo que el verificador imprime es "lambda_1 >= m > c pi^4".  Verdad de "m > c pi^4" con cotas racionales de pi
    #      (3.1415926 < pi < 3.1415927):
    pinf, psup = Fr(31415926, 10**7), Fr(31415927, 10**7)
    if c > 0:
        if not m > c * psup**4:
            return False, "(c)" if not m > c * pinf**4 else "(c) indeciso"
    elif c < 0:
        if not m > c * pinf**4: return False, "(c): m <= c pi^4 con c < 0"
    elif not m > 0: return False, "(c)"
    g2 = [x * x for x in g]
    for i in range(n):
        Pi = P[i] - m
        for j in range(n):
            D = Pi + Q[j]; w = g2[i] + g2[j]
            if D < 0 or D * D * D < 27 * w * w: return False, "(a) en (%d,%d)" % (i, j)
    def T(V):
        s = mpf(0)
        for i in range(n - 1):
            a = mpf(V[i].numerator) / V[i].denominator; b = mpf(V[i + 1].numerator) / V[i + 1].denominator
            L = mpf((g[i + 1] - g[i]).numerator) / (g[i + 1] - g[i]).denominator
            s += L / a if a == b else L * mp.log(b / a) / (b - a)
        return s
    t1 = T(P) - mp.sqrt(mpf(2) / 27); t2 = T(Q) - mpf(1) / 2
    if t1 < 0 or t2 < 0: return False, "(b): T1-L1/2 = %s, T2-1/2 = %s" % (mp.nstr(t1, 3), mp.nstr(t2, 3))
    return True, "ok (holguras (b): %s, %s)" % (mp.nstr(t1, 3), mp.nstr(t2, 3))

def corre(d, c="1907/200", extra_env=None, flags=()):
    json.dump(d, open(os.path.join(tmp, "campo_separable.json"), "w"))
    env = dict(os.environ); env.pop("PYTHONOPTIMIZE", None)
    if extra_env: env.update(extra_env)
    r = subprocess.run([sys.executable, *flags, "certificado_II.py"] + ([c] if c is not None else []), cwd=tmp, env=env,
                       capture_output=True, text=True)
    acepta = (r.returncode == 0 and "CERTIFIED" in r.stdout)
    ult = (r.stderr.strip().splitlines() or r.stdout.strip().splitlines() or [""])[-1]
    return acepta, ult[:110]

def mod(f):
    d = copy.deepcopy(base); f(d); return d
def suma(lista, delta, idx=None):
    def f(v):
        for k in (range(len(v)) if idx is None else idx): v[k] = str(Fr(v[k]) + Fr(delta))
    return f
def caso_m(delta):  return mod(lambda d: d.__setitem__("m", str(Fr(d["m"]) + Fr(delta))))
def caso_P(delta, idx=None): return mod(lambda d: suma("Phi1", delta, idx)(d["Phi1"]))
def caso_Q(delta, idx=None): return mod(lambda d: suma("Phi2", delta, idx)(d["Phi2"]))
def caso_Qm(delta):
    d = caso_Q(delta); d["m"] = str(Fr(d["m"]) + Fr(delta)); return d
def escala(clave, k, factor):
    def f(d): d[clave][k] = str(Fr(d[clave][k]) * Fr(factor))
    return mod(f)
def inter(i, j):
    def f(d): d["g"][i], d["g"][j] = d["g"][j], d["g"][i]
    return mod(f)
def trunca(k):
    def f(d):
        for key in ("g", "Phi1", "Phi2"): d[key] = d[key][:k]
    return mod(f)
def setg(k, val): return mod(lambda d: d["g"].__setitem__(k, val))
def setv(clave, k, val): return mod(lambda d: d[clave].__setitem__(k, val))
def sinnodo(k):
    def f(d):
        for key in ("g", "Phi1", "Phi2"): del d[key][k]
    return mod(f)
def soloP_corta(d): d["Phi1"] = d["Phi1"][:-1]

casos = [
    ("datos originales", base, "1907/200"),
    ("datos originales, sin argumento c", base, None),
    ("m + 0.01  (NOTAS: debe fallar (a))", caso_m("1/100"), "1907/200"),
    ("m + 0.0041  (apenas por encima de la holgura minima 0.0040013)", caso_m("41/10000"), "1907/200"),
    ("m + 0.0039  (por debajo de la holgura: sigue siendo valido)", caso_m("39/10000"), "1907/200"),
    ("m + 1", caso_m(1), "1907/200"),
    ("m = 1010.6 (por encima del autovalor verdadero ~1010.5)", mod(lambda d: d.__setitem__("m", "10106/10")), "1907/200"),
    ("Phi2 + 0.01 y m + 0.01  (NOTAS: debe fallar (b))", caso_Qm("1/100"), "1907/200"),
    ("Phi1 - 0.01 en todos los nodos", caso_P("-1/100"), "1907/200"),
    ("Phi2 - 0.01 en todos los nodos", caso_Q("-1/100"), "1907/200"),
    ("Phi1 - 0.0041 solo en el nodo 389 (par critico (389,70))", caso_P("-41/10000", [389]), "1907/200"),
    ("Phi1 - 0.0039 solo en el nodo 389 (sigue siendo valido)", caso_P("-39/10000", [389]), "1907/200"),
    ("Phi2 - 0.0041 solo en el nodo 70", caso_Q("-41/10000", [70]), "1907/200"),
    ("Phi1 + 0.002 en todos los nodos (rompe (b) de verdad)", caso_P("2/1000"), "1907/200"),
    ("Phi1 + 0.0005 en todos los nodos ((b) sigue valiendo)", caso_P("5/10000"), "1907/200"),
    ("Phi1 + 0.001 en todos los nodos ((b) verdadera por 8e-8; Pade no alcanza)", caso_P("1/1000"), "1907/200"),
    ("Phi2 + 0.001 en todos los nodos ((b) sigue valiendo)", caso_Q("1/1000"), "1907/200"),
    ("Phi2 + 0.003 en todos los nodos (rompe (b) de verdad)", caso_Q("3/1000"), "1907/200"),
    ("Phi1[600] * 0.999", escala("Phi1", 600, "999/1000"), "1907/200"),
    ("Phi2[640] * 0.5", escala("Phi2", 640, "1/2"), "1907/200"),
    ("Phi1[0] * 0.9", escala("Phi1", 0, "9/10"), "1907/200"),
    ("Phi1[300] * 100 (un pico: (a) vale, (b) pierde masa)", escala("Phi1", 300, 100), "1907/200"),
    ("Phi1[200] = -Phi1[200] (signo)", escala("Phi1", 200, -1), "1907/200"),
    ("Phi2[5] = 0", setv("Phi2", 5, "0"), "1907/200"),
    ("nodos 100 y 101 intercambiados", inter(100, 101), "1907/200"),
    ("nodo duplicado g[100] = g[101]", setg(100, base["g"][101]), "1907/200"),
    ("g[0] = 1/100000 (no es 0)", setg(0, "1/100000"), "1907/200"),
    ("g[0] = -1/100000", setg(0, "-1/100000"), "1907/200"),
    ("g[640] = 1e17 (desordenado al final)", setg(640, "100000000000000000"), "1907/200"),
    ("truncado a 600 nodos (G = %.2e)" % float(Fr(base["g"][599])), trunca(600), "1907/200"),
    ("truncado a 640 nodos (G = %.3e)" % float(Fr(base["g"][639])), trunca(640), "1907/200"),
    ("truncado a 1 nodo", trunca(1), "1907/200"),
    ("sin el nodo 70 (interpolacion mas gruesa)", sinnodo(70), "1907/200"),
    ("sin el nodo 1 (primera celda [0, 1.083e-4])", sinnodo(1), "1907/200"),
    ("Phi1 con un valor menos (longitudes)", mod(soloP_corta), "1907/200"),
    ("Phi1 y Phi2 intercambiadas", mod(lambda d: d.update(Phi1=d["Phi2"], Phi2=d["Phi1"])), "1907/200"),
    ("m como float JSON 934.123974", mod(lambda d: d.__setitem__("m", 934.123974)), "1907/200"),
    ("c = 9.59 (demasiado grande)", base, "959/100"),
    ("c = 9.5896 (cabe)", base, "95896/10000"),
    ("c = 9.5897 (m/pi^4 = 9.589700, pero (355/113)^4 > pi^4)", base, "95897/10000"),
    ("c = -1 (la cadena c(355/113)^4 > c pi^4 es falsa para c < 0; conclusion trivial)", base, "-1"),
    ("c = -1 y m = -97.4091 (rebuscado: -97.409124 <= m < -pi^4 = -97.409091)", mod(lambda d: d.__setitem__("m", "-974091/10000")), "-1"),
    ("c = 0", base, "0"),
]
print("%-82s %-9s %-9s %s" % ("caso", "verific.", "oraculo", "detalle"))
malos = 0
for nombre, d, c in casos:
    acepta, ult = corre(d, c)
    verdad, det = oraculo(d, c if c is not None else "1907/200")
    marca = ""
    if acepta and not verdad: marca = "  <== ERROR DE SOLIDEZ"; malos += 1
    if (not acepta) and verdad: marca = "  (conservador)"
    print("%-82s %-9s %-9s %s | %s%s" % (nombre, "ACEPTA" if acepta else "rechaza", "valido" if verdad else "invalido", det, ult, marca))

print()
print("Modo optimizado de Python (los assert se eliminan):")
d = caso_m(50)
for etiqueta, flags, env in (("python3 -O", ("-O",), None), ("PYTHONOPTIMIZE=1", (), {"PYTHONOPTIMIZE": "1"})):
    json.dump(d, open(os.path.join(tmp, "campo_separable.json"), "w"))
    e = dict(os.environ); e.pop("PYTHONOPTIMIZE", None)
    if env: e.update(env)
    r = subprocess.run([sys.executable, *flags, "certificado_II.py", "1907/200"], cwd=tmp, env=e, capture_output=True, text=True)
    print("  m + 50 (falso: 984.12 no esta certificado por estos datos) con %-18s -> codigo %d, ultima linea: %s" % (
        etiqueta, r.returncode, (r.stdout.strip().splitlines() or r.stderr.strip().splitlines() or [""])[-1]))
shutil.rmtree(tmp)
print("\ncasos con ACEPTA e hipotesis falsas (ejecucion normal):", malos)
