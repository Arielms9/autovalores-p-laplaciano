# Ideas para retomar: cota inferior, dominios con simetría, dominios genéricos

Nota de trabajo (diciembre de 2026).

**Estado al 16/12/2026.** Las secciones 1 y 2 ya no son ideas: el argumento
de dos lados está escrito con demostración completa **en cajas** y forma
parte del artículo (`articulo.tex`: Lema 2.2, Proposiciones 3.2 y 3.3,
Teoremas 1.4 y 4.2). El punto que figuraba como faltante (cota `L^∞`
uniforme de los minimizantes) se resolvió normalizando en `L^∞`, como para
las autofunciones: el segundo miembro sigue acotado porque
`‖u_p‖_∞ ≥ |Q|^{-1/p}`. La observación de la sección 5 bis está en el
artículo como Observación 3.5. Chequeo de consistencia hecho: en dimensión
uno, la derivada en `p = 2` de `(p-1)(k π_p)^p` coincide numéricamente con
`G(√2 sin kπx)` para `k = 1, 2, 3, 5`.

**Siguen sin verificar ni escribir:** todo lo de dominios con simetría
(sección 3), el barrido (sección 4), los objetivos 3 a 7 de la sección 5 y la
heurística de la sección 6. No certificar casos nuevos sin que se pida.

Notación: la del artículo (`articulo.tex`). `G(u) = d/dp R_p(u)` en `p = 2`;
`λ* = λ_k(2)` con autoespacio `V`; `e_1, …, e_{k-1}` autofunciones por debajo.

## 1. La cota superior del artículo parece ser exacta (argumento de dos lados)

Afirmación (en cajas): si `λ_{k-1}(2) < λ* = λ_k(2)`, entonces

- `λ_k(p) = λ* + (p-2)·min_V G + o(p-2)` para `p ↓ 2`,
- `λ_k(p) = λ* - (2-p)·max_V G + o(2-p)` para `p ↑ 2`.

La cota superior es la Proposición 3.2. Esquema de la inferior:

1. Sea `Y = {u : ∫ u e_j = 0, j < k}` (codimensión `k-1`). Todo conjunto de
   género `≥ k` corta a `Y`, así que `λ_k(p) ≥ Λ(p) := inf_Y R_p`.
2. El ínfimo se alcanza en `u_p` (`‖u_p‖_p = 1`), que cumple
   `-Δ_p u = Λ |u|^{p-2} u + Σ α_j e_j`, con multiplicadores `α_j` acotados
   (se obtienen probando con `e_j`).
3. En una caja, los `e_j` son productos de senos, así que la extensión impar
   de `u_p` resuelve la misma ecuación en todo `R^n` con segundo miembro
   acotado. Estimación interior (Lieberman, Teorema 1.7) ⇒ `|∇u_p| ≤ M`
   uniforme en `p`. **Falta:** una cota `L^∞` de `u_p` uniforme en `p`
   (iteración de Moser para la ecuación no homogénea; aquí no se puede
   normalizar en `L^∞` como en el Lema 2.3).
4. `u_p → u ∈ V` (por subsucesiones; `u` minimiza `R_2` en `Y`), con
   convergencia fuerte de gradientes, como en el Lema 3.1.
5. Como `u_p ∈ Y ∩ H^1_0`, `R_2(u_p) ≥ λ*`. Entonces, para `p > 2`,
   `Λ(p) - λ* ≥ R_p(u_p) - R_2(u_p) = ∫_2^p ∂_r R_r(u_p) dr
   = (p-2)(G(u) + o(1)) ≥ (p-2)(min_V G - o(1))`.
   Para `p < 2` sale `Λ(p) - λ* ≥ -(2-p)(max_V G + o(1))`.

Valor LS más alto del racimo (multiplicidad `m`, `λ_{k+m}(2) > λ*`):

- cota superior con la esfera de `span{e_1..e_{k-1}} ⊕ V` (género `k+m-1`):
  misma prueba que la Proposición 3.2, da pendiente `≤ max_V G` (`p > 2`);
- cota inferior con `Y' = Y ∩ U^⊥`, `U ⊂ V` de dimensión `m-1` elegido de modo
  que `V ∩ U^⊥` sea la dirección donde `G` es máxima: pendiente `≥ max_V G`.

Resultado: para `p > 2` las pendientes del más bajo y del más alto son
`min_V G` y `max_V G`; para `p < 2` se intercambian. Para `m = 2` eso es la
Conjetura 8.1 completa. Para `m ≥ 3` los valores intermedios quedan entre
anchos "lineales" (max-min sobre subespacios), que no tienen por qué coincidir
con los minimax de género.

Corrección a lo dicho en el artículo y en la nota larga: ahí se afirma que la
dificultad de la cota inferior es que los competidores del minimax son
arbitrarios. Eso vale para los índices intermedios, no para los extremos.

## 2. Consecuencias para los rectángulos (si la sección 1 aguanta)

Criterio nuevo (`m = 2`): toda rama de autovalores que pase por `λ*` con
pendiente estrictamente entre `min_V G` y `max_V G` es no LS, **a ambos lados
de `p = 2`**.

- Caso A (`a² = 8/3`): `G(v*) < G(v_2) < G(v_1)`, o sea
  `min ≤ 72.451 < 73.561 ≤ G(v_2) ≤ 73.563 < 77.281 ≤ max`. El autovalor no LS
  es `λ_1(p; (0, a/3) × (0, 1))` (modo `(3,1)`), para todo
  `p ∈ (2-δ, 2+δ)`, `p ≠ 2`.
- Caso B (`a² = 7/5`): `G(v_1) < G(v_2) < G(v*)`. El no LS es
  `λ_1(p; (0, a/4) × (0, 1/2))` (modo `(4,2)`), también a ambos lados.
- Alcanzan las desigualdades ya certificadas (Proposición 5.1): no hace falta
  cómputo nuevo.
- Responde las preguntas abiertas (2) y (5) del artículo e identifica el
  autovalor (subsección 8.2).
- El criterio se simplifica: basta que algún producto de senos no sea extremo
  global de `G` en `S_V`.
- El cuadrado queda indeciso a primer orden: las ramas de reflexión
  (`G ≈ 88.02` y diagonal `≈ 85.93`) están en los extremos de `G`. Explica por
  qué Bobkov necesita el segundo parámetro.
- El levantamiento a dimensión `n` (Lema 6.1) sigue funcionando igual.

## 3. Dominios con una simetría de reflexión

Enunciado esperado. `Ω` acotado, regular, invariante por una reflexión `σ`.
`λ*` doble con `V = span{e, o}`, `e` par y `o` impar. Sea `μ(p)` el autovalor
LS de la clase impar que pasa por `λ*` (es autovalor de `Ω` por criticidad
simétrica; la clase impar es el problema de Dirichlet en la mitad `Ω⁺`).

> Si `min_V G < G(o) < max_V G`, entonces `μ(p)` es no LS para todo
> `p ∈ (2-δ, 2+δ)`, `p ≠ 2`. Ídem con `e` y la clase par.

- La pendiente de la rama de clase es exactamente `G(o)` por el argumento de
  dos lados hecho dentro de la clase (autovalor simple en la clase). No hace
  falta que `o` sea primera autofunción de ningún subdominio: desaparecen las
  celdas.
- Para las ramas de clase no hace falta la continuidad de Parini: la dan las
  dos cotas. Parini solo se usa para la sucesión LS completa (lema de conteo),
  y pide borde Lipschitz.
- Por la simetría, `G(cos θ e + sin θ o)` es par respecto de `θ = 0` y de
  `θ = π/2`: `e` y `o` siempre son puntos críticos de `G` en el círculo. La
  pregunta es si son extremos globales.
- Vale para cualquier grupo finito de isometrías y cualquier clase definida
  por un carácter `±1` (la elipse tiene cuatro clases).

Regularidad. Lipschitz o `C^1` no alcanza: hace falta gradiente acotado hasta
el borde, uniforme en `p` cerca de 2, para autofunciones y para los
minimizantes con restricciones. Debería alcanzar con `C^{1,α}` (Lieberman
1988, regularidad hasta el borde; Barbatis–Lamberti ya usan regularidad
uniforme en `p` en dominios `C^{1,α}`) o con convexidad (Cianchi–Maz'ya 2011).
**Falta verificar la uniformidad en `p` en esas referencias.**

Lo que la simetría no resuelve:

- Hace falta una degeneración accidental par/impar; no es genérica ni entre
  dominios simétricos. Familia a un parámetro (elipses): el cruce existe por
  valor intermedio pero no es explícito.
- Hay que verificar la desigualdad de `G` en el cruce. En la elipse las
  autofunciones son de Mathieu: explorar es fácil, certificar es pesado.
- Degeneraciones forzadas por la simetría (cuadrado; presumiblemente simetría
  diedral y la bola): las ramas simétricas caen en los extremos de `G`, no se
  separan a primer orden. Esto último es una expectativa, no un cálculo.
- Familias con autofunciones explícitas donde buscar cruces accidentales:
  cajas, cilindros disco × intervalo (Bessel × seno, parámetro la altura),
  sectores y anillos, elipses (Mathieu).

Relación con los rectángulos: ninguno contiene al otro. El teorema simétrico
cubre A y B (los modos tienen paridades distintas). No cubre degeneraciones
entre modos de la misma paridad, donde el rectángulo conserva las celdas.

## 4. Exploración numérica en rectángulos (sin certificar)

`barrido_G.py J` barre los autovalores exactamente dobles de `R_a` con
`1 ≤ a² ≤ 6` e índices de modo `≤ J`, y evalúa `G` en 72 direcciones del
círculo. Con `J = 5` (17 s) reproduce los 47 casos de la nota larga: 11
cumplen el criterio para `p > 2` y 6 para `p < 2`. Con `J = 9` tarda más de
diez minutos; se cortó en `a² ≈ 5.4`, con 516 racimos en 228 valores de `a²`:

| | Cantidad |
|---|---|
| Racimos con el criterio para `p > 2` | 143 de 516 |
| Racimos con el criterio para `p < 2` | 96 de 516 |
| Valores de `a²` con algún racimo que lo cumple | 155 de 228 |
| Entre los `a²` con ≥ 3 racimos: alguno lo cumple | 54 de 56 |
| Entre esos: uno para `p > 2` y otro para `p < 2` | 34 de 56 |

- La proporción (40–50 %) y los márgenes relativos a `λ` no decaen con el
  índice (6 a 9).
- El cuadrado: 0 de 29 (la simetría iguala los dos valores de `G`).
- Con el criterio nuevo de la sección 2, "cumple para `p > 2` o para `p < 2`"
  pasa a significar "no LS a ambos lados".
- `a² = 7/5` cumple también para `p > 2` con los modos `(2,4)`, `(5,1)`
  (`λ*/π² = 132/7`). Con la sección 2 ya no hace falta para tener ambos lados.
- Todo `a²` racional `m/n` tiene autovalores al menos dobles: los modos
  `(m-1, n+1)` y `(m+1, n-1)` coinciden.

## 5. Escalera de objetivos

1. Escribir en detalle la cota inferior (sección 1). Todo lo demás depende de
   ella. Punto delicado: cota `L^∞` uniforme en `p` de los minimizantes.
2. Rehacer el criterio y el Teorema 1.2 con la versión de dos lados
   (identificación del autovalor, ambos lados de `p = 2`).
3. Teorema abstracto para dominios simétricos regulares (sección 3), con las
   cajas como aplicación certificada. Requiere la regularidad uniforme hasta
   el borde.
4. Todo `a²` racional: reemplazar el caso por caso por una asintótica de `G`
   en familias de modos altos (límite de dos escalas) y certificar el perfil
   límite. Con Baire daría: para `a` genérico (espectro lineal simple), `R_a`
   tiene autovalores no LS para `p_n → 2`.
5. Evidencia numérica en elipses (localizar un cruce par/impar, evaluar `G`).
6. Abierto de dominios sin simetría alrededor de un rectángulo: hace falta
   fabricar la rama extra con un minimax local, porque los puntos críticos
   restringidos a `Y` no son autofunciones (aparecen multiplicadores). No lo
   veo cerrado. Es la pregunta abierta de Bobkov (Remark 3.5).
7. Todo dominio: sin camino a la vista.

## 5 bis. Observación posterior: para `p > 2` la cota inferior no usa regularidad

Agregado el 16/12/2026, al repasar el estado. **Sin escribir en detalle.**
Modifica el punto "Falta" del paso 3 de la sección 1 y el párrafo
"Regularidad" de la sección 3.

Para `u ∈ Y ∩ W^{1,p}_0`, `p > 2`, sean `f(r) = ln ∫|∇u|^r` y
`g(r) = ln ∫|u|^r`. Las dos son convexas en `r`, así que

`ln R_p(u) - ln R_2(u) = [f(p)-f(2)] - [g(p)-g(2)] ≥ (p-2) [f'(2) - g'(p)]`,

con `f'(2) = ∫|∇u|² ln|∇u| / ∫|∇u|²` y `g'(p) = ∫|u|^p ln|u| / ∫|u|^p`.
Aplicado al minimizante `u_p` de `R_p` en `Y` (no hace falta su ecuación):

- `R_2(u_p) ≥ λ*` porque `u_p ∈ Y ∩ H^1_0`;
- `u_p → u ∈ V` fuerte en `H^1_0` (Hölder + semicontinuidad, usando
  `Λ(p) ≤ λ* + o(1)`);
- `liminf ∫|∇u_p|² ln|∇u_p| ≥ ∫|∇u|² ln|∇u|` por Fatou (`t² ln t` está
  acotada por debajo);
- `g'(p)` converge por la inmersión de Sobolev.

Sale `Λ(p) ≥ λ* + (p-2)(min_V G - o(1))` sin ninguna estimación de
regularidad de `u_p`. Lo mismo para el más alto del racimo (con `Y'`) y dentro
de una clase de simetría.

Consecuencias, si esto aguanta:

- Para `p ↓ 2` solo hace falta que `G` sea finito y continuo en la esfera de
  los autoespacios lineales involucrados y que valga la cota superior
  (Proposición 3.2 con resto `o(p-2)`). Alcanza con `∇e_j ∈ L^{2+ε}`
  (Meyers), que vale en dominios Lipschitz.
- Para `p ↑ 2` la convexidad da la desigualdad en el otro sentido y hace falta
  una cota **superior** de `∫|∇u_p|² ln|∇u_p|`: integrabilidad superior del
  gradiente uniforme en `p` (Gehring/Meyers global para
  `-Δ_p u = Λ|u|^{p-2}u + Σ α_j e_j`). Debería valer en Lipschitz; **falta
  verificar** una referencia con constantes uniformes en `p`.
- En ningún caso haría falta gradiente acotado ni Lieberman.
- Tampoco hace falta el lema de conteo ni la continuidad de Parini: si
  `λ_k(p) < μ(p) < λ_{k+1}(p)` por las pendientes, la monotonía de la sucesión
  LS ya dice que `μ(p)` no es LS.

## 6. Heurística para dominios genéricos (opinión, nada demostrado)

- Ya es riguroso (Observación 4.3 del artículo): los rectángulos `R_a` con `a`
  cerca de `√(8/3)` y `a²` irracional tienen espectro lineal simple y
  autovalores no LS para `p` en un intervalo que no llega a 2. En el plano
  `(p, a)` la región no LS es una "lengua" abierta con vértice en `(2, a_0)`.
- Reducción heurística cerca de dos autovalores con hueco `η`:
  `R_p ≈ λ' cos²θ + λ'' sin²θ + (p-2) G(θ)` en el círculo. Si `|p-2|` es chico
  frente a `η`, dos valores críticos y todo es LS; si es grande, mandan los
  puntos críticos de `G`.
- La variación de `G` en un autoespacio crece como `λ` (observación de
  escala), y en dimensión 2 los huecos medios son constantes (Weyl). Para
  `p ≠ 2` fijo, a energías `λ ≳ 1/|p-2|` la no linealidad domina: ahí cabría
  esperar autovalores no LS en cualquier dominio. Falta una reducción a
  dimensión finita rigurosa (no hay Lyapunov–Schmidt para el `p`-Laplaciano).
- En un dominio genérico fijo y un autovalor fijo, cabría esperar que el
  fenómeno **no** llegue hasta `p = 2`.

## 7. Conjetura local positiva (18/12/2026; esquema, sin escribir en detalle)

Conjetura. Sea `Q` una caja (o un dominio regular) y `Λ` tal que todos los
autovalores del Laplaciano por debajo de `Λ` son **simples**. Entonces existe
`δ(Λ) > 0` tal que, si `|p-2| < δ`, todo autovalor `λ < Λ` del `p`-Laplaciano
es LS.

- La hipótesis de simplicidad es necesaria: en `R_a` con `a² = 8/3` el
  Teorema 1.2 da un autovalor no LS cerca de `35π²/8` para todo `p ≠ 2`
  cercano a 2.

Versión débil, que parece salir con lo que ya está en el artículo. Sea
`(λ, u)` un autopar con `λ < Λ`, `‖u‖_p = 1`. Por el Lema 2.2 (con `f = 0`),
`‖∇u‖_∞ ≤ M` uniforme en `p`. Como `|s^{p-1} - s| ≤ C|p-2|` para `s ∈ [0, M]`,

`|⟨(-Δ - λ)u, ψ⟩| ≤ C |p-2| ‖ψ‖_{H^1}` para toda `ψ`.

1. Localización: descomponiendo `u` en la base de autofunciones y probando
   con `ψ = u_+ - u_-` (partes por encima y por debajo de `λ`), sale que `λ`
   está a distancia `O(|p-2|)` del espectro lineal.
2. Cerca de `λ*` simple con autofunción `e`: `u = αe + r`, `r ⊥ e`. La misma
   prueba con `ψ = r_+ - r_-` da `‖r‖_{H^1} ≤ C|p-2|`; con `ψ = e`,
   `|λ - λ*| ≤ C|p-2|`.
3. Desarrollo: `λ = R_p(u) = R_2(u) + ∫_2^p ∂_r R_r(u) dr`, con
   `R_2(u) - λ* = O(‖r‖²)` y `|G(u) - G(e)| ≤ C ω(‖u - e‖_{H^1})`
   (log-Lipschitz y Jensen). Resultado:
   `λ = λ* + (p-2) G(e) + O((p-2)² |ln|p-2||)`.

Conclusión de la versión débil: por debajo de `Λ` y para `|p-2| < δ`, todo
autovalor está a distancia `O((p-2)² |ln|p-2||)` de algún `λ_k(p)`.

Refinamiento esperado: para dos autopares cercanos al mismo `(λ*, e)`, la
diferencia `D = ‖u - u'‖_{H^1}` cumple `D ≤ C|p-2| ω(D)`, con
`ω(s) = s(1 + |ln s|)`, lo que da `D ≤ exp(-c/|p-2|)` y lo mismo para
`|λ - λ'|`. No da `D = 0`.

Qué falta para la unicidad exacta: una linealización Lipschitz. La derivada
de `ξ ↦ |ξ|^{p-2} ξ - ξ` es `(p-2)(ln|ξ| + …)`, no acotada en `ξ = 0`, así
que hay que controlar los puntos críticos de las autofunciones del
`p`-Laplaciano (integrabilidad de `|∇u|^{-γ}` con `γ` chico, uniforme en
`p`). Lejos del conjunto nodal hay estimaciones tipo Damascelli–Sciunzi;
cerca de los cruces nodales no conozco nada, y el tema toca la continuación
única para el `p`-Laplaciano, que está abierta. **Referencias sin verificar.**

Subproducto para autovalores múltiples (heurístico): proyectando la misma
identidad sobre `V`, la parte principal `v ∈ V` de cualquier autofunción
cercana es, a primer orden, un punto crítico de `G` en la esfera de `V`, y la
pendiente de la rama es el valor crítico. Es decir: las pendientes posibles
en `λ*` serían los valores críticos de `G|_{S_V}`. En el caso A son tres:
el máximo (`v_1`), un máximo local (`v_2`, la rama no LS) y el mínimo.
Sugiere la versión general de la conjetura: todo es LS cerca de `λ*` si y
solo si los valores críticos de `G` en `S_V` son los minimax.

**Actualización (18/12/2026).** Todo lo de esta sección quedó escrito con
demostraciones en `borrador_conjetura_local.tex` (9 páginas, en inglés):
pendientes = valores críticos de `G` (teorema), racimos exponencialmente
delgados (teorema), hipótesis faltante (N) con su versión débil (N'), y el
teorema condicional (S)+(N) ⇒ todo autovalor `< Λ` es LS y simple. Corrección
a lo dicho arriba: la continuación única **en el plano** ya no está abierta
(Mercuri, arXiv:2609.34204 y arXiv:2611.06694, 2026, sin referato): su
representación cuasiconforme del campo de tensiones modificado da una cota
`|∇u|^{p-1} ≥ c|z - z_0|^{nK}` en los puntos críticos nodales, que es del
tipo (N) pero sin uniformidad en `p`. El caso más accesible de la conjetura
parece ser `n = 2`, `p > 2`, `Λ` por debajo del modo `(2,2)`.

**Actualización (18/12/2026, tarde).** La hipótesis (N) quedó **demostrada en
dimensión 2** (sección "Proof of (N) in the plane" del borrador, 17 páginas):
la conjetura local positiva vale en rectángulos, a ambos lados de `p = 2`, y
las autofunciones son las reflejadas de la primera autofunción del
subrectángulo. No se usa continuación única: es un argumento perturbativo
(mejora de aproximación por compacidad, iterada en escalas alrededor de cada
punto crítico nodal) más la estimación de Damascelli–Sciunzi localizada. Lo
de "caso más accesible: `p > 2`, por debajo del modo `(2,2)`" quedó superado.
Pendiente: dimensión `n ≥ 3` (cruces interiores de hiperplanos nodales) y
otros dominios planos (hace falta la versión del lema de iteración hasta el
borde, sin reflexión).

**Actualización (18/12/2026, noche).** Cuarta versión del borrador (24 páginas):

- El teorema condicional está ahora en un dominio Lipschitz acotado de `R^n`
  con cota Lipschitz uniforme de las autofunciones (propiedad (L); vale en
  cajas), bajo (S) y (N).
- (N) quedó debilitada: alcanza con que **una** autofunción de cada racimo
  cumpla `∫|∇u|^{-γ} ≤ C` uniforme en `p` (la demostración compara cualquier
  otra con esa, y los coeficientes del linealizado se controlan con el máximo
  de los dos gradientes); la parte sobre `|u|` sale de la del gradiente.
- En **cajas de cualquier dimensión** (N) está demostrada tomando la
  reflejada impar de la primera autofunción de la subcaja: la imparidad fija
  el perfil `y_1⋯y_j` en todas las escalas y el nivel crítico es cero, así
  que no hay regla de parada; inducción en `j` para las caras de codimensión
  menor. La conjetura local vale entonces en cajas, en toda dimensión, y las
  autofunciones tienen el mismo conjunto nodal que las del laplaciano.
- Corrección al enunciado de la conjetura: hay que pedir que sean simples los
  autovalores del laplaciano **menores o iguales** que `Λ` (contraejemplo con
  `Λ = 35π²/8` en el rectángulo del artículo, para `p < 2`).
- Pendiente: dominios sin estructura de reflexión (ahí (N) vuelve a ser
  continuación única cuantitativa; en el plano, el apéndice da el modelo para
  la estimación interior, falta el borde); verificar (L) en dominios
  `C^{1,α}`; constantes no efectivas.

**Actualización (18/12/2026, más tarde): (L) en dominios `C^{1,α}`.**
El borrador (26 páginas) tiene un Apéndice B que prueba que todo dominio
acotado `C^{1,α}` cumple (L); con eso los teoremas generales (pendientes,
racimos delgados y el condicional bajo (S) y (N)) valen en esos dominios.

- Lieberman 1991 da la estimación `C^{1,β}` **interior** con constantes que
  no dependen de `p ∈ [3/2, 3]` (Teorema 1.7, dependencia de constantes
  explícita). La versión hasta el borde está solo anunciada (p. 320), sin
  enunciado; por eso no se la cita.
- Como (L) pide solo una cota Lipschitz, se prueba directo: cota del supremo
  por Moser; `|u(x)| ≤ C·dist(x, ∂Ω)` con una barrera explícita
  `K(s − k s^{1+α})`, `s = x_n + 2L|x|^{1+α}`, constantes independientes de
  `p`; y Lieberman interior aplicado al reescalado `u(x + ϱy)/ϱ`.
- Lo leyó un árbitro automático (`revision_demostracion/informe_L.md`): sin
  errores, cuatro huecos menores ya completados, barrera probada
  numéricamente. No revisó la demostración del teorema de Lieberman. Ninguna
  persona lo revisó todavía.
- Sigue pendiente: (N) en dominios sin estructura de reflexión; constantes no
  efectivas.
