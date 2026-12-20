# Informe de revisión independiente — Pieza (II)

*Revisión adversaria de `NOTAS.md` (sección "Pieza (II)"), `certificado_II.py` y
`campo_separable.json`. Fecha: 20/12/2026. Ningún archivo existente del
repositorio fue modificado; todo lo mío está en `revision/scripts_II/`.*

**Enunciado revisado.** `D = (0,L1) × (0,1)`, `L1 = √(8/3)/3`. Afirmación:
`λ_1(4; D) ≥ 934.123974` y `934.123974 > (1907/200) π⁴`.

## Veredicto

**Se sostiene.** No encontré ningún error en la matemática ni en la
verificación exacta. Reproduje la verificación completa con una implementación
propia y con tres métodos distintos para (b), y todos los chequeos numéricos de
consistencia son compatibles. Hay huecos menores de redacción y de robustez del
script (abajo); ninguno afecta la validez de la afirmación tal como se ejecuta
con `python3 certificado_II.py 1907/200`.

## Errores y huecos, por severidad

No hay errores de severidad alta ni media en la demostración.

| # | severidad | qué |
|---|---|---|
| 1 | baja–media (robustez, no validez) | `certificado_II.py` hace **todas** las comprobaciones con `assert`. Con `python3 -O` o con `PYTHONOPTIMIZE=1` en el entorno los `assert` se eliminan y el script imprime `CERTIFIED` para cualquier dato. Lo demostré: con `m + 50` (o sea 984.12, que estos datos no certifican) termina con código 0 y `CERTIFIED: ... >= 984.123974`. En la ejecución normal los `assert` están activos (lo comprobé en este entorno). Arreglo: comprobaciones explícitas con `sys.exit(1)`. |
| 2 | baja | La prueba del lema está escrita solo para `u ∈ C_c^∞(D)`; falta decir el paso de densidad (`C_c^∞` es denso en `W_0^{1,4}` y los dos funcionales son continuos en `W^{1,4}`). Es estándar y correcto. |
| 3 | baja | En "campos separables" se pide `Φ_i > 0` pares, pero hace falta además que sean continuas (Lipschitz) para tener `α ∈ C¹` y unicidad; los interpolantes lineales a trozos lo son. Que `|α| ≤ G` en toda la celda se afirma entre paréntesis sin argumento; el argumento es corto y correcto (abajo). |
| 4 | baja | `355/113 > π` no lo verifica el código; es un hecho clásico. Lo probé aparte con la serie de Machin en racionales exactos. |
| 5 | muy baja | El script no exige `c > 0`. Para `c < 0` la cadena `m ≥ c(355/113)⁴ > cπ⁴` es falsa. Caso rebuscado construido: `m = −97.4091`, `c = −1` imprime `>= -97.409100 > -1.0000 pi^4`, que es falso (`−π⁴ = −97.409091`). Irrelevante para `c = 1907/200`. |
| 6 | muy baja | Los datos no están fijados por un hash y el script los lee del directorio de trabajo. Para referencia, sha256 de lo revisado: `campo_separable.json` = `f4a7d97e…2bedbf`, `certificado_II.py` = `34f998f9…919e3428`. |
| 7 | cosmética | Variable `worst` sin uso; los `%.9f` impresos son flotantes informativos (las comparaciones son exactas). |

Observación sobre holguras (no es un defecto): la holgura de (b) para `Φ_1` es
muy chica, `5.4·10⁻⁸` con la cota de Padé (`1.6·10⁻⁷` con la integral exacta),
pero la comparación es exacta en racionales. La holgura mínima de (a) es
`0.0040013`, en el par de nodos `(389, 70)` (`g = 2.282·10⁹`, `0.02375`).

## 1. La matemática

**Lema dual.** Correcto. Para `u ∈ C_c^∞(D)` y `τ` Lipschitz, `τu⁴` es
Lipschitz de soporte compacto, así que `∫ div τ · u⁴ = −4∫ u³ τ·∇u`. Young con
exponentes `4` y `4/3`, `a = |∇u|`, `b = |u|³|τ|`: `4ab ≤ a⁴ + 3b^{4/3}` y
`b^{4/3} = u⁴|τ|^{4/3}`. Queda `m∫u⁴ ≤ ∫(div τ − 3|τ|^{4/3})u⁴ ≤ ∫|∇u|⁴`. Por
densidad vale en `W_0^{1,4}(D)`, y `λ_1` es el ínfimo del cociente. Los signos
son coherentes (`α` creciente, negativa a la izquierda, como
`−|∇φ|²∇φ/φ³`). Control de las constantes: en 1D el mismo lema con
`Φ = K + 3s^{4/3}` da `∫_0^∞ ds/Φ = 1/2` exactamente para `K = 3π⁴/4`, el
primer autovalor 1D (lo comprobé a mano y numéricamente: 0.4999999999999983).

**Campo separable.** Correcto. `Φ_1` es continua, lineal a trozos, positiva y
par en `[−G, G]`. La solución de `α' = Φ_1(α)`, `α(L1/2) = 0` está dada por
`∫_0^{α(x)} ds/Φ_1 = x − L1/2`; como `Φ_1` es par, `α` es impar respecto de
`L1/2`. Si `T_1 = ∫_0^G ds/Φ_1 ≥ L1/2`, entonces `|α(x)| ≤ G` en `[0, L1]`, de
modo que (b) es exactamente lo que hace falta. `α ∈ C¹` con
`α' = Φ_1(α) ≤ max Φ_1 < ∞`, así que `τ` es Lipschitz y
`div τ = Φ_1(|α|) + Φ_2(|β|)` en todo punto; los quiebres de `Φ_i` no molestan
(solo hacen discontinua `α''`). Con (a) aplicada a `s = |α|`, `t = |β|` sale la
hipótesis del lema.

**Reducción de (a) a los nodos.** Correcta. En cada celda
`[g_i, g_{i+1}] × [g_j, g_{j+1}]`, `Φ_1(s) + Φ_2(t)` es afín en `(s,t)`.
`(s²+t²)^{2/3} = |(s,t)|^{4/3}` es convexa (norma compuesta con `r^{4/3}`,
convexa creciente; el hessiano tiene determinante `16/(27 r^{4/3})` y traza
positiva). Afín menos convexa es cóncava, y su mínimo en el rectángulo está en
un vértice. Las celdas cubren `[0,G]²` porque `g_0 = 0` y los nodos son
crecientes. En los nodos, `D ≥ 3w^{2/3}` equivale a `D ≥ 0` y `D³ ≥ 27w²`.

**(b).** La fórmula de la celda es exacta: `∫ = Δ·ln(hi/lo)/(hi−lo)`
(simétrica si `Φ` decrece; `Δ/lo` si `hi = lo`, que coincide con la cota en
`x = 0`). La desigualdad de Padé es verdadera: verifiqué a mano y con sympy que
`d/dx[ln(1+x) − x(6+3x)/(6+6x+x²)] = x⁴/((1+x)(6+6x+x²)²) ≥ 0` y que la
diferencia vale 0 en `x = 0`. `(L1/2)² = (8/3)/36 = 2/27`, y `S_1 > 0`, así que
`27 S_1² ≥ 2` equivale a `S_1 ≥ L1/2`.

**(c).** `m ≥ c(355/113)⁴ > cπ⁴` para `c > 0`. Con Machin en racionales:
`π < 3.14159265358980 < 355/113`. Además `m − (1907/200)π⁴ ≈ 5.328`, es decir
`m = 9.58970 π⁴` frente a `9.535 π⁴`.

## 2. El código `certificado_II.py`

Comprueba exactamente lo que el argumento necesita:

- Línea 17: `g_0 = 0`, nodos estrictamente crecientes, longitudes iguales.
  Línea 18: `P_i, Q_j > 0`.
- (a): los 641² = 410 881 pares. El escalado entero es correcto: `den` es el
  mcm de los denominadores de `P`, `Q`, `m`, y `dg` el de `g`, de modo que
  `int(x*den)` es exacto y `D³·dg⁴ ≥ 27·den³·(G_i² + G_j²)²` es la desigualdad
  original multiplicada por `den³ dg⁴ > 0`. Se exige `D ≥ 0` antes.
- (b): `S(.)` es la cota de Padé con `lo/hi` bien tomados (`Φ_1` y `Φ_2` **no**
  son monótonas en los datos, y el código lo trata bien). `27 S1² ≥ 2` y
  `2 S2 ≥ 1` son las comparaciones correctas.
- Solo usa enteros y `Fraction`; los flotantes aparecen únicamente al imprimir.

No encontré forma de que acepte datos que violen las hipótesis en una ejecución
normal con `c > 0` (ver pruebas adversarias). Las dos salvedades son los puntos
1 y 5 de la tabla.

## 3. Verificación independiente (scripts propios, sin importar el certificado)

`revision/scripts_II/verifica_independiente.py` (≈ 70 s), salida en
`salida_verifica_independiente.txt`:

- (a) con `Fraction` directas, sin denominadores comunes: 410 881 pares, 0 fallas.
- (a) en su forma original `D − 3(g_i²+g_j²)^{2/3} ≥ 0` con aritmética de
  intervalos (`mpmath.iv`, 60 dígitos): 0 fallas; holgura mínima `0.0040013`.
- (b) por tres vías: Padé reimplementado (`S_1 − L1/2 = 5.41·10⁻⁸`,
  `S_2 − 1/2 = 2.56·10⁻⁶`, coincide con el certificado); regla del punto medio
  en 60 subceldas, racional y **sin usar Padé** (cota inferior porque `1/Φ` es
  convexa): `1.15·10⁻⁷` y `2.70·10⁻⁶`; fórmula exacta con logaritmos por
  intervalos: `T_1 − L1/2 ≥ 1.61·10⁻⁷`, `T_2 − 1/2 ≥ 2.79·10⁻⁶`.
- (c) y `π < 355/113` en racionales exactos.

`identidades_simbolicas.py`: Padé, fórmula de la celda, Young, convexidad,
constantes 1D, `L1/2 = √(2/27)`.

`sanidad_numerica.py` (mpmath, 50 dígitos; chequeo numérico, no prueba):

- Construí `α(x)`, `β(y)` por cuadratura exacta por celdas e inversión, y
  aparte por Runge–Kutta 4 directo sobre la EDO hasta `|α| ≈ 10⁷`: coinciden
  (error máximo en `x` de `5·10⁻¹¹`).
- `α(L1) = 6.39·10¹⁷` y `β(1) = 1.84·10¹⁶`, ambos `≤ G = 10¹⁸`.
- `div τ − 3|τ|^{4/3}` en una grilla de 491 × 491 puntos de la celda (uniforme
  más puntos a distancia `10⁻³ … 10⁻²⁵` del borde y de la línea media): mínimo
  `934.1378 ≥ m`. `α' = Φ_1(α)` comprobado por diferencias finitas.
- `F(s,t)` en 150 000 puntos aleatorios interiores a las celdas de nodos:
  mínimo `0.0040013`, alcanzado en un vértice; concavidad (centro ≥ promedio de
  vértices) sin violaciones en 20 000 celdas.

`cota_superior.py` (flotante): estimación independiente de `λ_1(4; D)`.

| función de prueba | cociente de Rayleigh |
|---|---|
| `sin(πx/L1) sin(πy)` | 1280.02 |
| producto de autofunciones 1D | 1069.60 |
| Galerkin senos impares 16 × 16 | 1010.97 |
| elementos Q1 64 × 64 (cuarto de celda, cuadratura exacta) | 1010.76 |

Los Q1 dan 1012.99, 1011.23, 1010.76 para 16, 32, 64 (convergencia `O(h²)`);
Richardson sobre los dos últimos da ≈ 1010.60, compatible con el ≈ 1010.5 de
los autores. La cota certificada 934.12 queda por debajo de todas las cotas
superiores y por encima de la anisotrópica `(2379/256)π⁴ = 905.22`.

## 4. Pruebas adversarias

`pruebas_adversarias.py` copia el certificado a un directorio temporal propio,
le pone un JSON perturbado y compara el veredicto con un oráculo independiente
(43 casos más dos ejecuciones en modo `-O`, salida en
`salida_pruebas_adversarias.txt`).

- Rechaza, correctamente: `m + 0.01`, `m + 0.0041`, `m + 1`, `m = 1010.6`;
  `Φ_2` y `m` `+ 0.01` (falla (b), como dicen las notas); `Φ_1 − 0.01` y
  `Φ_2 − 0.01`; `Φ_1 − 0.0041` solo en el nodo 389; `Φ_2 − 0.0041` solo en el
  nodo 70; `Φ_1[600]·0.999`; `Φ_2[640]·0.5`; `Φ_1[0]·0.9`; `Φ_1 + 0.002` y
  `Φ_2 + 0.003` (rompen (b)); un pico `Φ_1[300]·100`; valor negativo o nulo;
  nodos intercambiados, duplicados o desordenados; `g_0 ≠ 0` (positivo y
  negativo); truncado a 600 nodos o a 1 nodo; longitudes distintas; `Φ_1` y
  `Φ_2` intercambiadas; `c = 9.59`.
- Acepta, y el oráculo confirma que los datos siguen siendo válidos:
  `m + 0.0039` (certificaría 934.127874), `Φ_1 − 0.0039` en el nodo 389,
  `Φ_1 + 0.0005`, `Φ_2 + 0.001`, truncado a 640 nodos, sin el nodo 70, sin el
  nodo 1, `m` como flotante JSON, `c = 9.5896`; y `c = 0`, `c = −1` con los
  datos originales (conclusión trivialmente cierta).
- Conservador (rechaza algo verdadero): `Φ_1 + 0.001`, donde (b) vale por
  `8·10⁻⁸` y la cota de Padé no alcanza; y `c = 9.5897`, donde
  `m = 9.58970014 π⁴` pero `355/113` es una cota de `π` demasiado gruesa. No es
  un problema.
- Acepta con conclusión falsa: solo el caso rebuscado `c = −1`, `m = −97.4091`
  (punto 5) y el modo `-O` (punto 1).

El umbral entre aceptar y rechazar coincide con la holgura exacta calculada
aparte, así que el verificador no es vacío.

## 5. Ejecución pedida

```
$ python3 certificado_II.py 1907/200
(a) verified at 410881 node pairs
(b) verified:  S(Phi1) = 0.272165581 >= L1/2 = 0.272165527,   S(Phi2) = 0.500002563 >= 1/2
(c) verified:  m = 467061987/500000 = 934.123974 >= c*(355/113)^4,  c = 1907/200 = 9.5350
CERTIFIED:  mu_31 = lambda_1(4; (0,a/3) x (0,1)) >= 934.123974 > 9.5350 pi^4
```

Código de salida 0, 0.4 s, Python 3.13.18. Coincide con lo que dicen las notas
(641 nodos, `G = 10¹⁸`, 410 881 pares, `9.5897 π⁴`), y reproduje las dos
pruebas negativas que mencionan.

## Qué no verifiqué

- Que `μ_31` sea un autovalor de `R` por reflexión, y la pieza (I): fuera del
  alcance de este informe. Aquí `μ_31` es, por definición, `λ_1(4; D)`.
- La afirmación "el óptimo de la familia separable es ≈ 934.13": no hace falta
  para la cota.
- El valor `≈ 1010.5`: solo lo confirmé con ~10⁻⁴ de precisión relativa
  (obtengo ≈ 1010.6 por extrapolación y 1010.76 como cota superior).
- `genera_campo.py` no lo revisé como prueba (no lo es). Noto que su aritmética
  flotante no sería fiable para `g ~ 10¹⁸`, pero eso no importa: el chequeo
  exacto es el que cuenta y pasa.
- Confío en la aritmética entera y `Fraction` de CPython y, en mis chequeos
  por intervalos, en `mpmath.iv`. Nada fue formalizado en un asistente de
  pruebas.

## Archivos

En `revision/scripts_II/`: `verifica_independiente.py`,
`identidades_simbolicas.py`, `sanidad_numerica.py`, `cota_superior.py`,
`pruebas_adversarias.py`, y las salidas `salida_*.txt` de cada uno.
