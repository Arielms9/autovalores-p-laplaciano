# Informe de revisión independiente — Pieza (I)

*Fecha: 20/12/2026. Revisor: agente automático (Claude), no una persona. Revisión
adversaria de `trabajo_en_curso/demostracion_p4/` (sección "Pieza (I)" de `NOTAS.md`,
`exacto.py`, `certifica.py`, `certificado_I.py`, `subespacio_16x10.json`).
No se modificó ningún archivo existente; todo lo del revisor está en
`revision/scripts_I/`.*

Archivos revisados (SHA-256):

| archivo | sha256 |
|---|---|
| `exacto.py` | `9fa2b3c712937f12c7dfb4127e3a25da44cb26fd2614833d157269213b418a75` |
| `certifica.py` | `8a500d6fd04896f9e232702959f487f6f850c4e94a208f8e8c14903f982c65fe` |
| `certificado_I.py` | `a6dce66f8dd1dca2f437767610504a367831d10d0cd384ba90d9a7e937aa0256` |
| `subespacio_16x10.json` | `ad311d6774984e2deba81216e04bc2d9e27d74569a2651c82634574caa16796e` |

Entorno: Python 3.13.18, numpy 2.5.3, scipy 1.18.1.

## Veredicto

**La afirmación (I) se sostiene:** `λ_3(4; R) < (1907/200)·π⁴`, con
`R = (0,√(8/3)) × (0,1)`.

No encontré ningún error que afecte la validez. Encontré una imprecisión
numérica en la documentación (el "supremo numérico 9.53088" está subestimado;
el valor real es 9.531047…) y algunas lagunas menores de redacción y de
robustez del código. Ninguna cambia la conclusión: el margen respecto de
9.535 es `3.95·10⁻³` (relativo `4.1·10⁻⁴`).

Además de revisar el argumento y el código de los autores, **volví a demostrar
la desigualdad por un camino completamente distinto** (formas exactas por
polinomios de Laurent + certificado exacto de suma de cuadrados), sin usar
`exacto.py` ni `certifica.py`. Los dos caminos coinciden.

Resultado más fino obtenido de paso (los dos lados son exactos, en aritmética
racional):

```
9.531047  <  sup_{V∖0} R_4/π⁴  <  9.531048        (sup·π⁴ ≈ 928.4107)
```

## Errores y lagunas encontrados

| # | severidad | descripción |
|---|---|---|
| 1 | menor (documentación) | `NOTAS.md` dice "el supremo numérico es 9.53088" y `certificado_I.py` imprime `float sampled sup ... 9.530877862`. Ese número sale de 2·10⁵ muestras gaussianas y **subestima** el supremo. El supremo verdadero está en `(9.531047, 9.531048)`: cota inferior exacta evaluando `N/D` en el punto racional `s = (191157/371354, 121503/191162, 419485/729087)`, cota superior exacta con el certificado SOS del revisor y también con el propio `certificado_I.py 9531048/1000000` (→ `True`). Prueba directa de que 9.53088 no es el supremo: `certificado_I.py 95309/10000` da `False`. No afecta a (I): el margen real con 9.535 es 0.003953 en vez de 0.00412. Conviene corregir el número en las notas. |
| 2 | menor (redacción) | El lema "si `dim V = 3` entonces `λ_3 ≤ sup_V R_4`" está enunciado con una sola frase entre paréntesis. Es correcto y estándar, pero en la versión final hay que escribirlo: (a) los polinomios de senos son suaves en `R̄` y se anulan en `∂R`, luego están en `W_0^{1,4}(R)`; (b) `A = {u ∈ V : ∫u⁴ = 1}` es compacto, simétrico y homeomorfo a `S²` por un homeomorfismo impar, de modo que su género es 3 (Borsuk–Ulam); (c) `sup_A ∫|∇u|⁴ = sup_{V∖0} R_4`. La cota vale igual para las otras variantes usuales de la definición (conjuntos cerrados, índice cohomológico). |
| 3 | menor (redacción) | Las notas no dicen por qué las tres funciones son linealmente independientes (sin eso `V` no tendría dimensión 3). No hace falta un chequeo aparte: se deduce del certificado. Si `Σ s_i u_i = 0` con `s ≠ 0`, entonces `N(s) = D(s) = 0` y `P(s) = 0`, contra `P > 0`. Más aún, `P > 0` y `N ≥ 0` dan `D(s) > 0`, o sea `N/D < c` en todo `s ≠ 0`; la desigualdad es estricta para el supremo porque se alcanza (compacidad). Hay que decirlo explícitamente. Probé que el certificador rechaza tres funciones dependientes para cualquier `c` (prueba D3). |
| 4 | menor (robustez) | `certify_positive` solo cubre las caras `s_cara = +1` y se apoya en que `P` es homogéneo de grado par, pero no lo comprueba. En la cadena real siempre se cumple (verifiqué que los 15 monomios de `N` y de `D` tienen grado 4), así que no hay problema de validez; un `assert` de una línea lo blindaría contra usos futuros con otros polinomios. |
| 5 | cosmético | Un `False` del certificador no siempre exhibe un punto con `P ≤ 0`: por el orden de recorrido (pila, primero el hijo `(+,+)`) puede terminar por límite de profundidad con `P > 0` en el centro (ejemplo: `c = 9.53104` → `FAILED at ... P = 8.6e12`, profundidad 40). Es correcto (no certifica), pero el mensaje no distingue "contraejemplo" de "no concluyente". |
| 6 | cosmético (reproducibilidad) | `genera_subespacio.py` necesita un `Q.npy` que no está en el repositorio, y `prueba_exacto.py` / `prueba_certifica.py` usan una ruta absoluta a `../exploracion_p4/lib`. Nada de eso es parte de la prueba: el certificado depende solo del JSON, que es un dato y no necesita justificación de cómo se obtuvo. |

No encontré errores de severidad crítica ni mayor.

## Qué verifiqué y cómo

### 1. Matemática de (i)–(iii) (lectura línea por línea)

**Escalas.** Con `X = πx/a`, `Y = πy`: `u_x = (π/a)u_X`, `u_y = πu_Y`, luego
`|∇u|² = π²(α u_X² + u_Y²)` con `α = 1/a² = 3/8`. El jacobiano `a/π²` aparece en
numerador y denominador y se cancela, así que `R_4(u) = π⁴·Nt/Dt`. Correcto.
Lo confirmé además numéricamente en coordenadas físicas (punto 2).

**`_cosprod`.** `2 sin(mX) sin(m'X) = cos((m−m')X) − cos((m+m')X)` y
`2 cos(mX) cos(m'X) = cos((m−m')X) + cos((m+m')X)`; el signo `sx = −1` para
senos y `+1` para cosenos es el correcto, y `u_X` se trata como coseno en `X` y
seno en `Y` (`'c','s'`), `u_Y` al revés. El caso `m = m'` cae en `k = 0`
(constante) y se acumula bien. Devuelve `4·f·g`. Correcto.

**`_inner`.** `∫_{[0,π]²} cos(kX)cos(lY)cos(k'X)cos(l'Y) = π² e_k e_l δ_{kk'}δ_{ll'}`
con `e_0 = 1`, `e_k = 1/2`; los pesos `(2 si k=0, 1 si no)` son `2e_k`, así que
devuelve `(4/π²)∫PQ`. Correcto.

**`pair_forms`.** `F = p·A4 + q·B4 = 4q(α u_X^i u_X^j + u_Y^i u_Y^j)`, y
`TN = _inner(F_a,F_b)/(4·16·q²) = (1/π²)∫ f_a f_b`; `TD` análogo con `16·4`.
Correcto.

**Factor 2.** `α u_X² + u_Y² = Σ_{i,j} s_i s_j f_{ij} = Σ_{i≤j} z_{(ij)} f_{(ij)}`
con `z_{(ij)} = s_i s_j` (×2 si `i<j`), por simetría de `f_{ij}`. En
`quartic_coeffs` el peso `w = (1 o 2)(1 o 2)` es exactamente eso. Correcto. Mi
implementación suma sobre las 81 tuplas ordenadas, sin ninguna convención de
factor 2, y da los mismos coeficientes.

**Cota en cajas de `certifica.py`.** Con la coordenada de la cara fija y
`|h_i| ≤ r` en las libres, Taylor con resto integral da
`P(s0+h) = P(s0) + ∇P(s0)·h + ∫_0^1 (1−t) hᵀ Hess(s0+th) h dt`, de donde
`P ≥ P(s0) − r Σ|∂_i P(s0)| − (r²/2) Σ_{i,j} sup|∂_i∂_j P|`. Es la cota del
código y es la adecuada para cajas en norma del supremo. `H` suma, sobre pares
de coordenadas libres, `abs_bound` (suma de valores absolutos de los
coeficientes) de cada derivada segunda: eso acota `|∂_i∂_j P|` en todo
`[-1,1]ⁿ`, incluida la coordenada de la cara. `H` es válido (y grosero, lo que
solo cuesta cajas). El segmento `s0 + th` queda dentro de la caja, que está en
el cubo.

**Cobertura.** La caja inicial (centro 0, semiancho 1) es toda la cara; los
`2^{n−1}` hijos de semiancho `r/2` cubren al padre. Solo se devuelve `True` si
toda caja terminal tiene cota inferior `> 0`. `Poly` multiplica por el m.c.m.
de los denominadores (positivo), así que no cambia signos. Todo en `int` y
`Fraction`: no hay redondeo.

**Caras `+1`.** `P` es homogéneo de grado 4, luego `P(−s) = P(s)` y
`P(ts) = t⁴P(s)`; todo `s ≠ 0` es múltiplo positivo de un punto con
`max|s_i| = 1`, y las caras `−1` son las opuestas de las `+1`. Suficiente.

**Independencia lineal.** Se deduce de `P > 0` (ver laguna 3).

### 2. Implementación independiente

- `laurent_exacto.py`: formas `N(s)`, `D(s)` exactas por otro método
  (polinomios de Laurent en `z = e^{iX}`, `w = e^{iY}` y término constante),
  solo enteros y `Fraction`. **Los 15 + 15 coeficientes racionales coinciden
  exactamente** con los de `exacto.py` (`comparar.py`: 0 diferencias).
- `prueba_cruzada.py`: forma cerrada a mano `R_4(sin X sin Y)/π⁴ = α² + 1 + 2α/9
  = 235/192`; fórmula cerrada `(αm²)² + n⁴ + (2/9)αm²n²` para modos puros
  (60 casos, tres valores de `α`); y 60 subespacios aleatorios de dimensión 1 a
  4 con `α` racional aleatorio: coincidencia exacta con `exacto.py` en todos.
- `cuadratura.py`: cuadratura de Gauss–Legendre en coordenadas físicas
  `(x,y) ∈ (0,a)×(0,1)`, con derivadas reales y división por `π⁴` al final, sin
  fórmulas de producto. Para las tres funciones del JSON y 300 combinaciones
  aleatorias la diferencia relativa máxima con la forma exacta es `2.0·10⁻¹⁴`
  (dos resoluciones de cuadratura difieren en `6·10⁻¹⁴`).

  | función | `R_4/π⁴` |
  |---|---|
  | `u_1` | 5.285908773776 |
  | `u_2` | 5.319136095296 |
  | `u_3` | 3.923427865438 |

- `supremo.py`: 4·10⁶ puntos aleatorios en la esfera, malla esférica
  2001×2001 y optimización local desde unos 100 arranques. Hay un único máximo
  global (salvo signo), en `s/max|s| ≈ (0.809873, 1, 0.905215)`, con valor
  **9.531047404848**; el otro máximo local vale 8.3902. `cota_inferior_sup.py`
  lo confirma evaluando exactamente en un punto racional cercano
  (9.531047404847829) y por cuadratura física en ese punto (9.5310474048477).
- `sos_certificado.py` + `verifica_sos.py`: certificado exacto e independiente
  de `c·D − N > 0`. Se exhibe una matriz racional `Q` de 6×6 con
  `z(s)ᵀ Q z(s) ≡ (c·D(s) − N(s))/escala` (identidad comprobada coeficiente a
  coeficiente) y `Q` definida positiva (los 6 pivotes exactos son positivos),
  con `z = (s_1², s_2², s_3², s_1s_2, s_1s_3, s_2s_3)`. La búsqueda de `Q` usa
  punto flotante; la verificación (`verifica_sos.py`) usa solo la biblioteca
  estándar y aritmética racional. Resultado: `True` para `c = 1907/200` y para
  `c = 9.531048`; no se encuentra certificado para `c = 9.53104`, como debe ser.
  Las matrices están en `scripts_I/salidas/sos_1907_200.json` y
  `sos_9531048.json`.

### 3. Pruebas adversarias del certificador (`pruebas_adversarias.py`)

Ninguna certificación falsa en ninguna prueba.

- **A.** Familia `P = K|w|⁴|s|⁴ − (K+δ)(w·s)⁴`, positiva si y solo si `δ < 0`
  (Cauchy–Schwarz), con cero exacto o pozo negativo finísimo en `s ∥ w`.
  248 casos: 42 vectores `w` (centro de cara, vértice, arista, puntos diádicos
  que caen en centros o bordes de cajas, 25 aleatorios; dimensiones 1 a 4),
  `K` hasta 10⁹, `δ ∈ {−1, 0, +1}`. El certificador devuelve `True`
  exactamente cuando `δ < 0`.
- **B.** 400 cajas aleatorias (formas cuárticas aleatorias, `n = 2, 3, 4`,
  profundidades 0 a 6): la cota inferior del código nunca supera el mínimo
  muestreado en la caja (4000 puntos más los vértices).
- **C.** 150 formas cuárticas aleatorias desplazadas justo por debajo y por
  encima del umbral de positividad: 150 `False` donde el muestreo exhibe
  `P < 0`, 150 `True` donde la forma es claramente positiva.
- **D.** De punta a punta con `certify_sup_below`: `span{e_11}` con
  `c = 235/192` (falla), `235/192 + 10⁻⁹` (pasa), `235/192 − 10⁻⁹` (falla);
  cuatro subespacios de modos puros con `c` igual al valor alcanzado por un
  modo (falla); tres funciones linealmente dependientes (falla para `c = 10` y
  `c = 10⁶`); `c ≤ 1` (falla).
- **Sobre el subespacio real:** el supremo es `> 9.531047` (exacto). El
  certificador de los autores falla con `c = 9.531047` y con `c = 9.53104`, y
  pasa con `c = 9.531048`. Es decir, no certifica nada por debajo del supremo
  y es fino hasta la sexta decimal.

### 4. Ejecución pedida

```
$ python3 certificado_I.py 1907/200
exact forms: 0.4 s
float sampled sup of R_4/pi^4 on V: 9.530877862001947
c = 1907/200 = 9.535  certified: True  boxes: 539  max depth: 7  0.1 s
```

Coincide con lo que dicen las notas (539 cajas, 0.1 s). También confirmé
`c = 2383/250 = 9.532` → `True` (603 cajas). `(1907/200)π⁴ = 928.7957`, que las
notas redondean a 928.80.

También verifiqué que el JSON contiene solo enteros no nulos, con
`1 ≤ m ≤ 16`, `1 ≤ n ≤ 10`, sin claves duplicadas, 159/160/159 modos por
función y `alpha = "3/8"`.

## Qué no pude verificar

- **No hay verificación formal.** La confianza descansa en la aritmética de
  enteros y `Fraction` de CPython y en unas 150 líneas de código. La mitiga que
  dos implementaciones independientes den exactamente los mismos racionales y
  que dos métodos de positividad sin relación entre sí (subdivisión y suma de
  cuadrados) den el mismo resultado; pero las dos corrieron en el mismo
  intérprete y la misma máquina.
- **Solo revisé la pieza (I).** No revisé la pieza (II) ni la cadena
  `(I)+(II) ⇒ λ_3(4) < μ_31`, ni si la definición de `λ_3` usada aquí es la
  misma que se usa en el resto del proyecto.
- **No revisé la optimización que produjo el subespacio**
  (`../exploracion_p4/subespacio.py`) ni las afirmaciones numéricas laterales
  de las notas ("12×8 da ≈ 940.1", "tres arranques convergen a
  928.41–928.43"). No son parte de la prueba. El valor 928.4107 que obtuve
  para el subespacio redondeado es compatible con ese rango.
- **Ninguna persona revisó este informe.** El lema (i) lo comprobé por
  razonamiento, no contra una referencia bibliográfica concreta.

## Cómo reproducir la revisión

```bash
bash trabajo_en_curso/demostracion_p4/revision/scripts_I/ejecutar_todo.sh
```

Tarda cerca de 1 min 40 s y escribe solo en `revision/scripts_I/salidas/`
(el registro de mi ejecución está en `salidas/registro_ejecucion.txt`).

| script | qué hace |
|---|---|
| `laurent_exacto.py` | formas `N`, `D` exactas, método independiente |
| `volcar_autores.py`, `comparar.py` | vuelcan las formas de `exacto.py` y las comparan como fracciones |
| `prueba_cruzada.py` | formas cerradas y subespacios aleatorios contra `exacto.py` |
| `cuadratura.py` | cuadratura de Gauss–Legendre en coordenadas físicas |
| `supremo.py`, `cota_inferior_sup.py` | supremo numérico y cota inferior exacta |
| `sos_certificado.py`, `verifica_sos.py` | certificado exacto de suma de cuadrados y su verificador autónomo |
| `pruebas_adversarias.py` | pruebas del certificador de los autores con respuesta conocida |
