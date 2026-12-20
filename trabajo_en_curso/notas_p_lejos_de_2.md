# El papel de "p cerca de 2": qué es técnico y qué no

Nota del 19/12/2026, para la discusión del paper. Material no revisado por
los autores. Cada afirmación lleva su estado: **[demostrado]**,
**[literatura]** (citado; el contenido de algunos teoremas está tomado de
memoria, ver la lista al final), **[heurístico]** o **[conjetura]**.

## Resumen en dos frases

1. **Existencia de autovalores no LS.** Se espera para todo `p ≠ 2` en
   dimensión `n ≥ 2`; la restricción a `p` cerca de 2 es de la técnica
   **[conjetura]**. Demostrado solo cerca de 2.
2. **"Todo autovalor menor o igual que `Λ` es LS"** (dominios con espectro del
   laplaciano simple hasta `Λ`). Vale solo en un entorno `|p − 2| < δ`, con
   `δ` que depende de `Λ` y del dominio (de las brechas entre autovalores),
   y la localidad es genuina: no se puede tomar `δ = ∞`.

## 1. Existencia de no LS

- **[demostrado]** Bobkov (Teorema 1.1), **solo en `n = 2`**: para `p > 2`
  cerca de 2 y rectángulos `R_a`, `1 < a < a*(p)`, uno de los dos
  autovalores reflejados `λ_v`, `λ_h` no es LS (no dice cuál). En esos
  rectángulos el espectro bajo del laplaciano es simple.
- **[demostrado]** Nuestro artículo, **en toda dimensión `n ≥ 2`**: dominios
  fijos (dos rectángulos con degeneración accidental, y cajas en cada
  dimensión) con un autovalor no LS identificado, para todo `p ≠ 2` en
  `(2 − δ, 2 + δ)`, a ambos lados de 2.

Diferencias con Bobkov, para la introducción del paper: dimensión (`n = 2`
contra `n ≥ 2`); dominio fijo contra dominio que depende de `p`; ambos lados
de 2 contra solo `p > 2`; autovalor no LS identificado contra "uno de dos".
Dominios cuyo espectro bajo del laplaciano es simple (corregido el
20/12/2026; antes decía "Bobkov lo tiene y nosotros no", y eso contradecía al
artículo): Bobkov los tiene (rectángulos casi cuadrados, con `a` según `p`) y
nosotros también, por estabilidad en el lado (artículo, observación
"Stability"): rectángulos con `a²` irracional cerca de `√(8/3)` o `√(7/5)`,
para un rango de `p` que no llega a 2. En los dos casos solo en el plano; la
versión con dos parámetros de la sección 4 daría la ley del umbral, y habría
que ver si pasa a `n ≥ 3`.
- **[conjetura]** Para todo `p ≠ 2` hay autovalores no LS (al menos en
  cajas). No está demostrado para ningún `p` lejos de 2, ni se espera que el
  autovalor no LS sea siempre la misma rama.

Por qué creemos que es técnico:

- En cajas la rama candidata ya es global: la reflejada impar de la primera
  autofunción de una subcaja es autofunción para **todo** `p`
  **[demostrado]**. No hay que prolongar ninguna curva.
- Lo que falta lejos de 2 es ubicar los niveles LS. Cerca de 2 se cuentan
  por continuidad en `p`. Lejos de 2 harían falta cotas inferiores para los
  minimax `λ_k`, `k ≥ 3`, y no hay herramienta; solo `λ_2` tiene una
  caracterización global (particiones en dos subdominios).
- Indicio en el cuadrado **[literatura + cuenta propia]**: el orden entre el
  modo paralelo (medio rectángulo) y el diagonal (triángulo) en los extremos
  coincide con el de las pendientes en `p = 2` (conjetura de Kawohl,
  cálculos de Horák):
  - `p → 1`: constantes de Cheeger 5,699 (medio rectángulo) < 5,921
    (triángulo). Fórmulas: rectángulo `a × b`,
    `h = (4 − π)/(a + b − √((a − b)² + πab))`; triángulo,
    `h = (P + √(4πA))/(2A)`.
  - `p → ∞`: inversos del inradio, 4 (medio rectángulo) > 3,414 (triángulo).
  - `p = 2`: `G(paralelo) ∈ [88.019, 88.022]`, `G(diagonal) ∈ [85.927, 85.930]`
    (artículo).

## 2. "Todo es LS": la localidad es real

- **[demostrado, en el borrador, sin revisión humana]** Teorema condicional
  bajo (S) y (N) en dominios `C^{1,α}`, y sin (N) en cajas de toda
  dimensión: para `|p − 2| < δ(Λ, Ω)` todo autovalor menor que `Λ` es LS, y
  en cajas `λ_k(p; Q) = λ_1(p; Q'_k)`.
- **[demostrado]** `δ → 0` cuando el rectángulo tiende al cuadrado: lo fuerza
  el teorema de Bobkov (para `p > 2`).
- **[literatura + cuenta propia]** `δ` es finito aun con brechas grandes. En
  `R_a = (0, a) × (0, 1)` con `1 < a < 2`:
  - `λ_2(p)^{1/p} → 1/r_2`, con `r_2` el radio máximo de dos discos
    disjuntos en `R_a` (Juutinen–Lindqvist 2005). Los discos óptimos van en
    esquinas opuestas: `r_2 = (a + 1 − √(2a))/2`.
  - `λ_1(p; (0, a/2) × (0, 1))^{1/p} → 4/a` (inverso del inradio;
    Juutinen–Lindqvist–Manfredi 1999).
  - `r_2 > a/4` si y solo si `a < 2`. Entonces, para `p` grande,
    `λ_2(p; R_a) < λ_1(p; medio rectángulo)`: la segunda autofunción no es
    la reflejada.
  - Esto prueba que la conclusión del corolario (mismos dominios nodales que
    el laplaciano) falla para `p` grande. No prueba por sí solo que haya un
    autovalor no LS para `p` grande.
- **[literatura, numérico]** Horák: umbrales `p_0` observados 2,44–2,48,
  3,6–3,7 y 5,6–6,0 para razones de lados 2/1,9, 2/1,75 y 2/1,6; por debajo
  de `p_0` (incluido `p < 2`) la segunda autofunción es la reflejada.
- **[heurístico]** Modelo a primer orden con dos parámetros cerca del
  cuadrado, lado `1 + ε`, `p = 2 + t`, en el círculo
  `v = cos θ e_{21} + sin θ e_{12}`:

  `F(θ) = cte − 3π² ε cos 2θ + t G(θ)`,

  con `G` de período `π/2` (simetría del cuadrado). Los modos puros `θ = 0`
  (inferior) y `θ = π/2` (superior) son críticos siempre.
  - Bifurcación de horquilla cuando `12π² ε + t G''(0) = 0` (desde el modo
    inferior) o `−12π² ε + t G''(0) = 0` (desde el superior). Como
    `G(paralelo) > G(diagonal)`, `G''(0) < 0`: para `t > 0` la rama mixta
    nace del modo **inferior**, para `t < 0` del **superior**.
  - Si `G` se aproxima por `g_0 + g_1 cos 4θ` (`2 g_1 ≈ 2,09`), el umbral es
    `|t| ≈ 3π² ε/(4 g_1) ≈ 7,1 ε`, es decir, `0,12 ×` brecha en el cuadrado
    unitario (`0,48 ×` brecha en lado 2). El modelo de Galerkin de dos modos
    de `revision_demostracion/informe_condicional.md` (B5) da `0,51 ×`
    brecha en lado 2 y reproduce los umbrales de Horák.
  - Pasado el umbral: para `p > 2`, `λ_2` es la rama mixta, `λ_3` el modo
    superior, y el modo inferior reflejado queda como máximo local no
    global: **no LS**. Para `p < 2`, `λ_2` sigue siendo el modo inferior
    (coincide con Horák), `λ_3` es la rama mixta y el modo superior queda
    como mínimo local no global: **no LS**.
  - El lado `p > 2` es, en esencia, el teorema de Bobkov, que además no
    necesita conocer la rama mixta. El lado `p < 2` sería nuevo: hace falta
    la cota inferior de `λ_3`, que saldría de la versión con dos parámetros
    del teorema de expansión del artículo.

Conclusión para el paper: en dominios con espectro simple también aparecen
autovalores no LS, por bifurcación secundaria (ruptura de simetría de la rama
reflejada) cuando `|p − 2|` supera un umbral comparable a la brecha. Un
"todo es LS para todo `p`" solo se espera en casos rígidos (`n = 1`,
radial).

## 3. ¿Se puede prolongar la rama en p?

No alcanza con continuación (función implícita o grado), por tres motivos:

1. Para `p ≠ 2` y `n ≥ 2` no se sabe si el espectro es discreto: no hay una
   curva aislada que seguir.
2. El linealizado degenera donde se anula el gradiente; haría falta (N) a lo
   largo de toda la rama, sin `e_k` como referencia.
3. Ser LS no se conserva al continuar: en las bifurcaciones secundarias el
   nivel minimax cambia de rama, y esas bifurcaciones ocurren (sección 2).

Haría falta una idea distinta: cotas inferiores, lejos de 2, para los
minimax de orden alto.

## 4. Problemas concretos que quedan planteados

- Versión con dos parámetros `(a, p)` del teorema de expansión cerca del
  cuadrado: identificaría el autovalor no LS de Bobkov, daría el lado
  `p < 2` y la ley del umbral `|p − 2| ∼ c ·` brecha.
- En el cuadrado, comparar para todo `p` los primeros autovalores del
  triángulo y del medio rectángulo (conjetura de Kawohl).
- Cota explícita de continuidad en `p` de los niveles LS, para hacer `δ`
  efectivo.

## 5. Pregunta abierta: ¿un ejemplo con espectro no discreto?

Encontrar un dominio y un `p` con espectro no discreto sería un resultado
mayor (la discretitud para `p ≠ 2`, `n ≥ 2`, es un problema abierto
clásico). No cerraría la dicotomía LS/no LS, que es otra pregunta: los LS son
una sucesión que tiende a infinito, así que un punto de acumulación finito
daría infinitos no LS, pero puede haber no LS con espectro discreto (es lo
que tenemos).

Lo que se sabe **[literatura, de memoria salvo lo del borrador]**: el
espectro es cerrado; `λ_1` es simple y aislado; `λ_2` es el ínfimo del
espectro por encima de `λ_1` (Anane–Tsouli); no se sabe en general si `λ_2`
es aislado por arriba; en `n = 1` el espectro es discreto.

En contra de que exista el ejemplo (opinión):

- Cerca de 2 todo apunta a discretitud: racimos exponencialmente delgados,
  pendientes iguales a valores críticos de `G` en la esfera del autoespacio,
  y en cajas con espectro simple solo los LS por debajo de `Λ` (borrador).
- Un intervalo de autovalores es difícil de producir: a lo largo de una curva
  diferenciable de puntos críticos el valor crítico es constante. Las
  simetrías continuas (bola) dan un continuo de autofunciones con el mismo
  autovalor.
- Lo menos implausible sería una sucesión de autovalores que se acumula en un
  valor finito (que también sería autovalor, por ser cerrado el espectro),
  por ejemplo una cascada infinita de bifurcaciones secundarias en un
  intervalo acotado de niveles. No conocemos ningún mecanismo que la fuerce.

### Cómo se podría atacar (19/12/2026, ideas sin verificar)

- **Caso general: fuera de alcance, creo.** Toda vía conocida para aislar un
  autovalor pasa por linealizar en la autofunción, y el linealizado tiene
  peso `|∇u|^{p−2}`. Hace falta controlar el conjunto crítico de `u`, es
  decir, una forma cuantitativa de continuación única, que para el
  `p`-laplaciano está abierta incluso en su forma cualitativa en `n ≥ 3`. Es
  la misma dificultad que (N).
- **Lo que ya tenemos es un resultado de discretitud.** En cajas con espectro
  simple hasta `Λ`, para `|p − 2| < δ` el espectro por debajo de `Λ` es un
  conjunto finito (borrador). No conozco otro resultado de discretitud más
  allá de `λ_2` en dimensión `≥ 2`; habría que confirmarlo en la literatura.
- **Modelos donde la pregunta se decide.**
  - Grafos finitos (`p`-laplaciano discreto): el funcional es definible en
    una estructura o-minimal (`|x|^p = exp(p log|x|)`), y una función `C^1`
    definible tiene finitos valores críticos. El espectro es finito para
    todo `p`.
  - Grafos métricos compactos: en cada arista las soluciones son
    `A sin_p(c(x − x_0))`, así que la condición de autovalor es un sistema
    finito en `(λ, A_e, x_e)`. Si `sin_p` es definible en una estructura
    o-minimal (clausura pfaffiana), el espectro bajo `Λ` es unión finita de
    puntos e intervalos; los intervalos se excluyen porque el cociente de
    Rayleigh es constante a lo largo de una curva `C^1` de puntos críticos.
    Daría discretitud en grafos métricos para todo `p`. Es un esbozo; no sé
    si está en la literatura.
  - Moraleja: la no analiticidad de `|ξ|^p` es "mansa" y no produce por sí
    sola oscilaciones del tipo `e^{−1/x²} sin(1/x)`. Una acumulación de
    autovalores tendría que venir de la dimensión infinita.
- **`p` par.** Para `p = 4, 6, …` el cociente de Rayleigh es un cociente de
  polinomios. La finitud local de valores críticos saldría de una reducción
  de Lyapunov–Schmidt analítica, pero falla la propiedad de Fredholm del
  linealizado por la misma degeneración. Es el caso especial más natural
  para intentar algo.
- **Contraejemplo.** Un punto de acumulación exige una autofunción no aislada
  con infinitas ramas a niveles distintos. No tenemos ningún mecanismo.

## 6. ¿Se puede perturbar alrededor de un `p_0 ≠ 2`?

En principio sí: la estructura de la demostración no es específica de 2
(opinión, 19/12/2026; nada de esto está escrito ni verificado).

Qué pasa de `p_0` a `p` cercano sin trabajo:

- **Localización.** Por compacidad (cota Lipschitz uniforme), si
  `λ_n ∈ σ_{p_n}`, `p_n → p_0` y `λ_n → λ`, entonces `λ ∈ σ_{p_0}`. Si el
  espectro en `p_0` es discreto bajo `Λ`, el de `p` cercano vive en racimos
  alrededor de él.
- **Ser no LS es una condición abierta en `p`** cuando la rama existe para
  todo `p` (ramas reflejadas en cajas): los niveles LS y la rama son
  continuos en `p`. No hace falta linealizar.

Qué es gratis en `p = 2` y pasa a ser hipótesis en `p_0`:

1. **Conocer todo el espectro bajo `Λ` en `p_0`.** En 2 lo da la teoría
   lineal. En `p_0 ≠ 2` solo lo tenemos donde ya lo probamos (cajas con
   espectro simple, `|p_0 − 2| < δ`), en `n = 1` y, para `λ_1`, siempre.
2. **No degeneración del linealizado** `−div(A_0 ∇z) − λ_0 c_0 z`, con
   `A_0 ∼ |∇u_0|^{p_0−2}`: que su núcleo sea solo `u_0`. En 2 equivale a que
   el autovalor sea simple. En `p_0` es una hipótesis aparte, y falla justo
   en las bifurcaciones secundarias.
3. **(N) alrededor de `u_0`.** En cajas, cerca de la grilla el perfil ya no
   es `y_1⋯y_j` sino la función `p_0`-armónica homogénea del ortante, de
   exponente `k(p_0)`; habría que rehacer la mejora de planitud con ese
   perfil.

Con 1–3, el argumento de unicidad por linealización y compacidad se repite, y
se obtendría un teorema de continuación: la propiedad "bajo `Λ` solo están
las ramas reflejadas, cada una única salvo signo" vale en un intervalo
abierto maximal alrededor de 2, y en su extremo ocurre una degeneración
(bifurcación desde una rama reflejada, nacimiento de un par de ramas nuevas,
o cruce del nivel `Λ`). Conjetura natural: para `λ_2` en un rectángulo ese
extremo es el umbral de Horák. Sigue sin ser cuantitativo.

Por qué 2 es especial, más allá de que ahí hay información: es el único `p`
donde los conjuntos críticos son esferas enteras (las de los autoespacios
múltiples). Los no LS cerca de 2 nacen del despliegue de esa degeneración.
En `p_0 ≠ 2`, dos ramas no degeneradas que se cruzan dan solo cuatro puntos
críticos `±u_a`, `±u_b`: se cruzan sin crear nada, y los niveles LS
intercambian etiquetas. Lejos de 2 los no LS nuevos nacen en bifurcaciones
secundarias.

Otros puntos de apoyo con información completa para todo `p`: `n = 1` y el
caso radial. Se podría perturbar desde ahí en un parámetro geométrico en
lugar de en `p`; no lo exploramos.

## 7. `p` entero par como punto de apoyo

Idea (19/12/2026): usar `p_0 = 2k` como base y perturbar alrededor. Opinión,
sin verificar.

Qué **no** mejora por ser `p_0` par:

- El paso perturbativo. El residuo
  `|ξ|^{p−2}ξ − |ξ|^{p_0−2}ξ = O(|p − p_0|)` y la fórmula de la pendiente
  valen igual en cualquier `p_0`.
- La regularidad y (N). Las autofunciones siguen siendo solo `C^{1,β}` en los
  puntos críticos, con exponentes de homogeneidad no enteros.
- La bifurcación analítica global en `p`: para `p` cerca de `2k` no par el
  operador no es analítico en `u` donde `∇u = 0`, y `∇u` siempre se anula en
  algún punto.

Qué **sí** mejora: conseguir la información en la base. Para `p = 2k` el
cociente de Rayleigh es un cociente de polinomios homogéneos, y entonces:

- En cajas, con base de senos, las integrales de Galerkin son exactas
  (racionales por potencias de `π`).
- El desarrollo de Taylor de `∫|∇(u_0 + v)|^{2k}` es finito y exacto; los
  términos intermedios se interpolan entre la forma cuadrática con peso
  `|∇u_0|^{2k−2}` y `∫|∇v|^{2k}`.
- Las desigualdades a probar son polinomiales, certificables por computadora
  (sumas de cuadrados, aritmética de intervalos).

Programa concreto: **un autovalor no LS en `p = 4`, en un rectángulo fijo,
con demostración asistida por computadora**. Por ejemplo, en el rectángulo
(A) del artículo, probar `λ_3(4) < μ(4) < λ_4(4)` con `μ` el primer autovalor
de la celda:

- `λ_3(4) < μ(4)`: cota superior con un subespacio explícito de dimensión 3
  (optimización polinomial en una esfera).
- Encierro de `μ(4)`: función de prueba por arriba; por abajo, desigualdad de
  tipo Barta/Picone con una supersolución positiva explícita.
- `μ(4) < λ_4(4)`: es la parte difícil. Vale para todo `p` la cota
  `λ_k(p) ≥ inf{R_p(u) : ℓ_1(u) = … = ℓ_{k−1}(u) = 0}` para funcionales
  lineales cualesquiera (todo conjunto de género `≥ k` corta al subespacio;
  es el mismo recurso de restricciones lineales del artículo). Habría que
  probar una desigualdad polinomial integral sobre un subespacio de
  codimensión 3: reducción a dimensión finita más cota de la cola.

Como ser no LS es abierto en `p`, eso daría no LS para `p` cerca de 4: sería
el primer resultado lejos de 2.

Riesgos: no se sabe si en `p = 4` el orden de las ramas es el mismo que cerca
de 2 (puede haber bifurcaciones secundarias antes), ni si la cota por
restricciones lineales es lo bastante fina lejos de 2 (cerca de 2 lo es a
primer orden). Lo primero es una exploración numérica, sin certificar nada.

### Exploración numérica en el rectángulo (A), `2 < p ≤ 4` (19/12/2026)

Punto flotante, Galerkin con base de senos, **nada certificado**. Scripts en
`exploracion_p4/`. Rectángulo `(0, √(8/3)) × (0, 1)`; `μ_31` y `μ_12` son los
primeros autovalores de las celdas de los modos `(3,1)` y `(1,2)`.

| `p` | cota sup. de `λ_3` | `μ_31` | estimación de la cota inf. de `λ_4` | `μ_12` |
|---|---|---|---|---|
| 2,2 | 60,12 | 60,45 | 61,53 | 61,53 |
| 2,5 | 97,59 | 98,84 | 103,5 | 103,4 |
| 3 | 212,2 | 218,8 | 240,9 | 240,3 |
| 4 | 940,1 | 1010,5 | ≈ 1212–1220 | 1224,7 |

- Columna 2: máximo del cociente de Rayleigh en la esfera de un subespacio
  de dimensión 3 (`cotas.py` para 2,2 y 2,5; subespacio optimizado con
  `subespacio.py` para 3 y 4). Es una cota superior genuina de `λ_3`, salvo
  redondeo y salvo que el máximo en la esfera esté bien localizado.
- Columna 4: mínimo numérico del cociente con tres restricciones lineales
  (dualidad con las dos primeras autofunciones y ortogonalidad `L²` con la
  reflejada `(3,1)`). **No es una cota**: es un mínimo local hallado desde
  varios arranques en una base truncada. Baja al refinar la base (1274,
  1238, 1227, 1220 para bases de 96 a 704 funciones, `estabilidad_c4.py`) y
  parece estabilizarse unos 12 por debajo de `μ_12`.
- Entre las ramas reflejadas no hay cruces en `(2, 4]` cerca de estos
  niveles (`ramas.py`): en `p = 4` valen 95, 284, 1011, 1226, 1521, …
- Con el subespacio ingenuo `span{Φ_11, Φ_21, modo mixto}` la cota superior
  de `λ_3` falla para `p ≥ 3,5`; hay que optimizar el subespacio.

Lectura: en `p = 4` el orden `λ_3 < μ_31 < λ_4` se mantiene numéricamente,
con margen de un 7 % por abajo y un 20 % por arriba. La parte que parecía
difícil (cota inferior de `λ_4`) es la que tiene más margen. El programa de
demostración asistida en `p = 4` parece viable.

**Actualización (19/12/2026, más tarde): estado de la demostración asistida.**
Detalle completo, lemas y bitácora de intentos en `demostracion_p4/NOTAS.md`.

- **Certificado** (aritmética racional exacta): `λ_3(4) < (1907/200)π⁴ ≈ 928.80`
  (subespacio de dimensión 3 de polinomios de senos con coeficientes enteros) y
  `μ_31 ≥ 934.12` (campo dual separable, lema tipo Barta). Luego
  `λ_3(4) < μ_31` en `p = 4`: el tercer autovalor LS queda estrictamente debajo
  de las dos ramas puras, y `μ_31` es no LS si y solo si `λ_4(4) > μ_31`.
- **Abierto**: `λ_4(4) > μ_31`. La frase de arriba ("tiene más margen, parece
  viable") era optimista: margen numérico hay, pero no hay todavía un método
  riguroso. Reducción nueva ("bracketing balanceado"): `λ_4(4) ≥ min ν_i`, con
  `ν_i` el ínfimo del cociente en cada una de tres franjas entre funciones cuyas
  partes positiva y negativa tienen igual masa `L⁴` (un problema de dos fases /
  Fučík por franja). Numéricamente `min ν_i ≈ 16K = 1168.9 > μ_31 ≈ 1010.5`
  con franja central de ancho 0.25–0.35. Falta la cota inferior rigurosa de
  esos dos problemas de dos fases; la relajación anisotrópica por rebanadas no
  alcanza (pierde el término cruzado `2u_x²u_y²`).

Para "todo es LS bajo `Λ`" cerca de `2k` haría falta el espectro completo en
`2k`, y ahí la estructura polinomial solo ofrece una esperanza (reducción de
Lyapunov–Schmidt con el desarrollo finito), no un camino claro.

En dimensión finita (grafos, o truncamientos de Galerkin) `p = 2k` es el
problema de autovalores de tensores simétricos, con cotas de tipo Bézout
para la cantidad de autovalores (Cartwright–Sturmfels; citado de memoria):
finita pero exponencial en la dimensión, contra solo `N` niveles LS.

## A verificar antes de citar

Datos bibliográficos confirmados en Crossref; el **contenido** de los
teoremas está citado de memoria y hay que cotejarlo con los artículos:

- P. Juutinen, P. Lindqvist, *On the higher eigenvalues for the
  ∞-eigenvalue problem*, Calc. Var. PDE 23 (2005), 169–192
  (`λ_2(p)^{1/p} → 1/r_2`).
- P. Juutinen, P. Lindqvist, J. Manfredi, *The ∞-eigenvalue problem*, Arch.
  Ration. Mech. Anal. 148 (1999), 89–105 (`λ_1(p)^{1/p} → 1/`inradio).
- Límite `λ_1(p) → h(Ω)` cuando `p → 1` (Kawohl–Fridman 2003; datos
  bibliográficos sin confirmar) y fórmula de la constante de Cheeger de
  polígonos convexos (Kawohl–Lachand-Robert 2006; ídem).
- E. Parini, *The second eigenvalue of the p-Laplacian as p goes to 1*,
  Int. J. Differ. Equ. 2010 (`λ_2(p) → h_2`), por si se quiere el extremo
  `p → 1` para `λ_2`.

Las cuentas propias de esta nota (`r_2`, constantes de Cheeger, modelo de dos
parámetros) están hechas a mano y no fueron revisadas.
