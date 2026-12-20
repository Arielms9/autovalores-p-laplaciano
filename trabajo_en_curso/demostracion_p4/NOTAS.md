# Demostración asistida en `p = 4` — estado y bitácora

*Notas de trabajo (19/12/2026). Nada de esto fue revisado por una persona.
"Certificado" quiere decir: un lema demostrado en papel (más abajo) más una
verificación finita hecha en aritmética racional exacta por los scripts de
esta carpeta. "Numérico" quiere decir punto flotante, sin control de error.*

Rectángulo (A): `R = (0,a) × (0,1)`, `a = √(8/3)` (o sea `1/a² = 3/8`).
`λ_k(4)` = autovalores LS del 4-laplaciano Dirichlet en `R`.
`μ_31 = λ_1(4; (0,a/3)×(0,1))`: autovalor de `R` por reflexión (rama pura (3,1)).
`K = 3π⁴/4 ≈ 73.06` es el primer autovalor 1D del 4-laplaciano en `(0,1)`.

**Objetivo.** `λ_3(4) < μ_31 < λ_4(4)`, que da un autovalor no LS en `p = 4`
(lejos de 2) y, por continuidad de `λ_k(p)` y de `μ_31(p)` en `p`, en un
entorno de `p = 4`.

## Estado en una tabla

| pieza | enunciado | estado |
|---|---|---|
| (I) | `λ_3(4) < (1907/200) π⁴ ≈ 928.80` | **certificado** |
| (II) | `μ_31 ≥ 934.123974 > (1907/200) π⁴` | **certificado** |
| (I)+(II) | `λ_3(4) < μ_31` | **certificado** |
| (III) | `λ_4(4) > μ_31` | abierto; reducción nueva + evidencia numérica (abajo) |

Valores numéricos de referencia: `μ_31 ≈ 1010.5`, `μ_12 ≈ 1225`,
`λ_4(4) ≈ 1212–1225` (estimado), mejor cota superior de `λ_3(4)` ≈ 928.4.

Consecuencia ya certificada: en `p = 4` el tercer autovalor LS está
estrictamente por debajo de las dos ramas puras `μ_31 < μ_12` que nacen del
autovalor doble de `p = 2`; su autofunción no es ninguna de las dos
autofunciones reflejadas. Además el objetivo `λ_3(4) < μ_31 < λ_4(4)` equivale
ahora a `λ_4(4) > μ_31`, y esa desigualdad implica que `μ_31` es no LS. (Una
versión anterior de esta nota decía "si y solo si"; la recíproca no sale de
(I) y (II): si fuera `λ_4(4) < μ_31`, `μ_31` todavía podría caer estrictamente
entre dos autovalores LS consecutivos más altos.)

## Pieza (I): cota superior de `λ_3(4)`

*Lema.* Si `V ⊂ W_0^{1,4}(R)` es un subespacio de dimensión 3, entonces
`λ_3(4) ≤ sup_{V∖0} R_4`. *Dem.* `A = {u ∈ V : ∫u⁴ = 1}` es compacto, simétrico
y homeomorfo por una aplicación impar a `S²`, así que tiene género 3 y es
admisible en el ínfimo que define `λ_3`. ∎ Los polinomios de senos están en
`W_0^{1,4}(R)`. La independencia lineal de las tres funciones no se supone: sale
del certificado, porque una combinación nula con `s ≠ 0` daría `N = D = 0` y
entonces `cD − N = 0`. La desigualdad estricta `λ_3(4) < cπ⁴` viene de que el
supremo sobre el compacto `A` se alcanza y la forma es `> 0` en todo `s ≠ 0`.

Para polinomios de senos `u = Σ c_{mn} sin(mπx/a) sin(nπy)` con `c_{mn}`
enteros y `1/a²` racional, `R_4(u)/π⁴` es un número **racional** calculable
exactamente (productos de senos = polinomios de cosenos, ortogonalidad):
`exacto.py`. Para `V = span{u_1,u_2,u_3}`, `c·D(s) − N(s)` es una forma
cuártica en `s ∈ R³` con coeficientes racionales; `certifica.py` prueba que
es `> 0` en la superficie del cubo `max|s_i| = 1` por subdivisión adaptativa
con cotas de Taylor exactas (fracciones, sin redondeo).

- Subespacio: `subespacio_16x10.json` (tres funciones, modos `m ≤ 16`,
  `n ≤ 10`, coeficientes enteros = redondeo ×10⁵ de un subespacio optimizado
  numéricamente con `../exploracion_p4/subespacio.py`).
- `python3 certificado_I.py 1907/200` → `certified: True` (539 cajas, 0.1 s).
  También pasa con `c = 2383/250 = 9.532`. El supremo es `9.531047…` (el revisor
  lo encerró exactamente: `9.531047 < sup < 9.531048`); el `9.53088` que figuraba
  antes venía de un muestreo y lo subestimaba. Margen real con 9.535: `4.1·10⁻⁴`
  relativo.
- Bases más chicas dan cotas peores (12×8: ≈ 940.1); tres arranques
  distintos en 16×10 convergen al mismo 928.41–928.43.

## Pieza (II): cota inferior de `μ_31`

*Lema dual (tipo Barta).* Sea `D` abierto acotado y `τ` un campo Lipschitz en
`D` con `div τ − 3|τ|^{4/3} ≥ m` c.t.p. Entonces `λ_1(4; D) ≥ m`.
*Dem.* Para `u ∈ C_c^∞(D)`: `∫ div τ · u⁴ = −4∫ u³ τ·∇u ≤ ∫|∇u|⁴ + 3∫|τ|^{4/3}u⁴`
(Young: `4ab ≤ a⁴ + 3b^{4/3}`), y se pasa a `W_0^{1,4}(D)` por densidad (los dos
lados del cociente son continuos en `W^{1,4}`). ∎ (La igualdad se alcanza con
`τ = −|∇φ|²∇φ/φ³`, `φ` primera autofunción; ese campo explota en el borde,
pero para cotas inferiores alcanza con campos acotados.)

*Campos separables.* En la celda `(0,L_1)×(0,1)`, `L_1 = a/3`, tomar
`τ = (α(x), β(y))` con `α' = Φ_1(α)`, `β' = Φ_2(β)`, `α(L_1/2) = 0`,
`β(1/2) = 0`, `Φ_i > 0` pares y Lipschitz en `[−G,G]`. Como `Φ_1 > 0`, `α` es
creciente, impar respecto de `L_1/2`, y tarda `∫_0^G ds/Φ_1` en llegar a `G`;
por (b) eso es al menos `L_1/2`, así que `|α| ≤ G` en toda la celda y `τ` es
`C¹` ahí (lo mismo para `β`). Entonces `div τ = Φ_1(α)+Φ_2(β)` y alcanza con

 (a) `Φ_1(s) + Φ_2(t) − m ≥ 3(s²+t²)^{2/3}` para `0 ≤ s,t ≤ G`;
 (b) `∫_0^G ds/Φ_1 ≥ L_1/2` y `∫_0^G dt/Φ_2 ≥ 1/2` (el campo queda definido
     y acotado por `G` en toda la celda).

Con `Φ_i` lineales a trozos sobre nodos `0 = g_0 < … < g_n = G`, el lado
izquierdo de (a) menos el derecho es **cóncavo** en cada celda de la grilla
(afín menos convexa), así que (a) se reduce a los pares de nodos, y ahí es la
desigualdad entre racionales `D³ ≥ 27(g_i²+g_j²)²`, `D = P_i+Q_j−m ≥ 0`.
Para (b), en cada celda `∫ = Δ·ln(1+x)/(lo·x) ≥ Δ(6+3x)/(lo(6+6x+x²))`
(el aproximante de Padé [2/2] de `ln(1+x)` es cota inferior para `x ≥ 0`:
la derivada de la diferencia es `x⁴/((1+x)(6+6x+x²)²)`), y `L_1/2 = √(2/27)`.

- Datos: `campo_separable.json` (641 nodos hasta `G = 10^18`, valores
  racionales). Generación (flotante, no es parte de la prueba):
  `genera_campo.py` (ascenso por subgradiente; `sep_r.npy`, `sep_grid.npy`
  son el punto de arranque guardado).
- `python3 certificado_II.py 1907/200` verifica (a) en 410 881 pares, (b), y
  `m ≥ c·(355/113)⁴ > c·π⁴`. Resultado: `μ_31 ≥ 934.123974 = 9.5897 π⁴`.
- Pruebas negativas del verificador: subir `m` en 0.01 hace fallar (a);
  subir `Φ_2` y `m` en 0.01 hace fallar (b).

Cotas más débiles que quedaron en el camino (útiles como referencia):

- *Anisotrópica, a mano:* `|∇u|⁴ ≥ u_x⁴+u_y⁴` y Poincaré 1D dan
  `μ_31 ≥ K(1 + 81·9/64) = (2379/256)π⁴ ≈ 905.2`. No alcanza (hace falta
  `> 928.4`). Es el caso `Φ_1 = m_1+3s^{4/3}`, `Φ_2 = m_2+3t^{4/3}` de la
  familia separable.
- El óptimo de la familia separable es ≈ 934.13 (el verdadero `μ_31` es
  ≈ 1010.5): la familia separable pierde 7.5 %, pero sobra para (I)+(II).
- Campos tipo producto con `A = −f'/f`, `B = −g'/g` y un parámetro constante
  de acople fallan (la cota se va a `−∞` cerca de los bordes).

## Revisión automática de (I) y (II) (20/12/2026)

Dos revisores automáticos independientes (informes en `revision/informe_I.md`
y `revision/informe_II.md`, con sus scripts). Veredicto en los dos casos: **se
sostiene**, sin errores críticos ni mayores. Lo más relevante:

- (I): reimplementación exacta por otro método (polinomios de Laurent), mismos
  30 coeficientes racionales; certificado alternativo de positividad por una
  matriz racional 6×6 definida positiva (suma de cuadrados); pruebas adversarias
  del certificador sin falsos positivos.
- (II): (a) y (b) reverificados con otra implementación y por intervalos;
  holgura mínima de (a) 0.0040; holgura de (b) para `Φ_1` solo `5·10⁻⁸`
  (comparación exacta); mínimo de `div τ − 3|τ|^{4/3}` en una grilla de la celda
  934.1378; estimación independiente `μ_31 ≈ 1010.6`.
- Correcciones aplicadas: el supremo numérico de (I); el verificador de (II) ya
  no usa `assert` (con `python3 -O` antes imprimía `CERTIFIED` para cualquier
  dato) y exige `c > 0`; lemas escritos con más detalle.
- Sigue sin verificar: nada fue revisado por una persona ni formalizado; la
  confianza descansa en la aritmética entera y de fracciones de CPython.

## Pieza (III): cota inferior de `λ_4(4)` — lo que hay

### Reducción nueva: "bracketing balanceado"

*Lema.* Sea `Ω = Ω_1 ∪ … ∪ Ω_{k−1}` (salvo medida nula), `Ω_i` abiertos
Lipschitz disjuntos, y
`ν_i = inf { ∫_{Ω_i}|∇v|^p / ∫_{Ω_i}|v|^p : v ∈ W^{1,p}(Ω_i), v = 0 en ∂Ω_i∩∂Ω, ∫_{Ω_i}|v|^{p−1}v = 0 }`.
Entonces `λ_k(p; Ω) ≥ min_i ν_i`.
*Dem.* Si `A` tiene género `≥ k`, la aplicación impar continua
`u ↦ (∫_{Ω_i}|u|^{p−1}u)_i ∈ R^{k−1}` se anula en algún `u ∈ A` (Borsuk–Ulam);
para ese `u`, `∫_Ω|∇u|^p = Σ_i ∫_{Ω_i}|∇u|^p ≥ Σ_i ν_i ∫_{Ω_i}|u|^p`. ∎

La restricción dice que en cada pieza las partes positiva y negativa tienen
la misma masa `L^p`. Por homogeneidad,
`ν_i = inf` sobre 2-particiones `(D⁺,D⁻)` de `Ω_i` de
`[λ_1(D⁺)+λ_1(D⁻)]/2` (Dirichlet en la interfase y en `∂Ω`, Neumann en los
cortes entre piezas). Euler–Lagrange: `−Δ_p v = (ν+κ)(v⁺)^{p−1} − (ν−κ)(v⁻)^{p−1}`,
un punto de la primera curva de Fučík del problema mixto. Es un problema de
"segundo autovalor" en una pieza simple, con **una** sola restricción.

*Aplicación.* `k = 4`, tres franjas verticales de anchos `ℓ, w, ℓ`,
`2ℓ + w = a`: central (Neumann en los dos lados) y laterales (Dirichlet en el
lado exterior). El modo puro (3,1) queda excluido automáticamente (tiene
signo constante en cada tercio), y por eso hay que tomar `w < a/3`.

Numérico (`exploracion_III/franja.py`, Galerkin 12×14, lagrangiano
aumentado, varios arranques; son cotas superiores de `ν`, sub-resueltas ~1–2 %):

| `w` | `ν_central` | minimizante | `ℓ` | `ν_lateral` |
|---|---|---|---|---|
| 0.20 | 16K = 1168.9 | corte horizontal (1D, exacto) | 0.7165 | ≈ 1153 |
| 0.25 | 16K | corte horizontal | 0.6915 | ≈ 1208 |
| 0.30 | 16K | corte horizontal | 0.6665 | ≈ 1256 |
| 0.35 | 16K | corte horizontal | 0.6415 | ≈ 1288 |
| 0.40 | ≈ 1156 | interfase inclinada | 0.6165 | ≈ 1299 |
| 0.45 | ≈ 1065 | interfase inclinada | 0.5915 | ≈ 1312 |
| 0.50 | ≈ 946 | interfase inclinada | 0.5665 | ≈ 1327 |

Con `w ≈ 0.25–0.35` saldría `λ_4(4) ≥ ≈ 1169 > μ_31 ≈ 1010.5` (margen 15 %),
compatible con el estimado `λ_4(4) ≈ 1212–1225`. **Lo que falta es una cota
inferior rigurosa de `ν_central(w)` y `ν_lateral(ℓ)` por encima de `μ_31`**
(o de su cota superior certificable): dos problemas de dos fases en franjas.

### Intentos de probar la cota de `ν` que no alcanzan

- *Rebanado anisotrópico.* `|∇v|⁴ ≥ v_x⁴+v_y⁴`, Faber–Krahn 1D en cada
  línea horizontal (tasa `K/(2s)⁴` si la fase ocupa longitud `s` y hay un
  cero) y en cada vertical, da la relajación 1D rigurosa
  `ν ≥ ½ inf { ∫g₊'⁴ + ∫g₋'⁴ + ∫ c(g₊⁴,g₋⁴) }` con
  `c(A,B) = Q[(A^{1/5}+B^{1/5})⁵ − A − B]`, `Q = K/(2w)⁴` (franja central).
  Numérico (`exploracion_III/dis1d.py`): 14.45K (w=0.05), 13.1K (0.1),
  11.9K (0.15), 10.9K (0.2), 9.1K (0.3); laterales ≈ 5.6–6.8K. Hace falta
  `> 13.83K`: **no alcanza**. Causa: al tirar el término cruzado
  `2v_x²v_y²` la rigidez en `x` pasa a ser cuártica y una interfase ondulada
  de amplitud ~`w` ya no se paga. El término cruzado es esencial.
- *Dualidad lagrangiana* (`∫|∇v|⁴ ≥ a∫(v⁺)⁴ + b∫(v⁻)⁴` para todo `v`) es
  falsa si `a` o `b` supera `λ_1`: el problema es de punto silla.
- *Dos campos duales, uno por fase,* dan a lo sumo el promedio de los ínfimos
  de los potenciales, que no supera `λ_1` de la pieza: los campos no ven que
  los soportes son disjuntos.
- *Relajación convexa en densidades* `ρ_± = (v^±)⁴`: la energía es convexa en
  `ρ`, pero "soportes disjuntos" no, y al relajarla el ínfimo cae a `λ_1`.

### Otros caminos para (III) ya descartados (sesiones anteriores)

- Neumann puro por piezas: hacen falta ~8 restricciones, hay 3.
- Evaluaciones puntuales (válidas porque `p = 4 > n = 2`):
  `λ_k ≥ λ_1(Ω ∖ {k−1 puntos})`, certificable pero muy débil.
- Comparación con `p = 2` (Hölder + Ladyzhenskaya): `λ_4(4) ≳ 53`.
  Monotonía de `p λ_k(p)^{1/p}`: `λ_4(4) ≥ λ_4(2)²/16 ≈ 116`.
- Conteo/palomar: falla asintóticamente. Separación par/impar: el término
  cruzado `6s²t²` no se controla.
- Reducción a dimensión finita con cola: ~4000 modos con cotas crudas;
  el truco de contracción con núcleos positivos (Fejér/Jackson) da un factor
  limpio `(1+δ_N c^{1/4})^{−4}` pero pide grado de cientos.
- Índice de Morse: no distingue. Cerca de `p = 2` (`p > 2`) las autofunciones
  de `μ_31` y de `μ_12` tienen las dos índice 3, el que correspondería a `λ_4`.
- Restricciones lineales duales (`c_4` de `../exploracion_p4/cotas.py`,
  ≈ 1212–1220): buena cota numérica, pero ínfimo no convexo con 3
  restricciones globales; la reducción a franjas lo parte en tres problemas
  con una restricción cada uno.

### Ataque a la franja Neumann (20/12/2026)

`S_w = (0,w)×(0,1)`, Neumann en `x = 0, w`, Dirichlet en `y = 0, 1`;
`ν(w)` = ínfimo balanceado. Numéricamente `ν(w) = 16K` para `w ≤ 0.35`
(`w = 0.3643`: ≈ 1168; `w = 0.38`: algo menos).

**Dos reducciones rigurosas** (los lemas están completos salvo la cota del
problema 1D final, que por ahora es numérica):

1. *Faber–Krahn en el cilindro.* Reflejando par en `x`, cada fase es una
   función en el cilindro de circunferencia `L = 2w`, con soporte de área
   `2|D|`. La desigualdad isoperimétrica del cilindro plano es
   `P(E) ≥ I(|E|)`, `I(s) = min(2√(πs), 2L)` (si `E` corta casi toda vertical,
   cada rebanada aporta al menos 2 puntos de borde y `P ≥ 2L`; si no, se corta
   el cilindro por una vertical que no toca a `E` y vale la isoperimétrica
   plana). Coárea + reordenamiento (tipo Talenti) dan
   `λ_1(D) ≥ μ(2|D|)`, `μ(B) = inf ∫_0^B I⁴φ'⁴ / ∫_0^B φ⁴`, `φ(B) = 0`. Luego
   `ν(w) ≥ min_A [μ(2A) + μ(2(w−A))]/2`, y el mínimo está en `A = w/2`
   (`exploracion_III/fk.py`):

   | `w` | 0.05 | 0.10 | 0.20 | 0.25 | 0.30 | 0.35 |
   |---|---|---|---|---|---|---|
   | `μ(w)/K` | 15.91 | 15.56 | 13.93 | 12.77 | 11.50 | 10.22 |

   Hace falta `> 13.83`: alcanza para `w ≲ 0.19`. La pérdida viene del régimen
   de discos del perfil isoperimétrico, y es intrínseca a usar solo áreas: para
   `w = 0.35` un semidisco de área `w/2` apoyado en el lado Neumann ya tiene
   `λ_1` comparable a `16K`; lo que lo descarta en el problema verdadero es que
   su complemento es malo, y Faber–Krahn fase por fase no lo ve.
   El problema modelo 1D es certificable con un campo dual lineal a trozos
   (`τ' − 3I^{−4/3}τ^{4/3} ≥ m`, con `τ²/s` convexa en cada celda), no hecho aún.
2. *Reducción en `x` con término cruzado.* Tras simetrizar Steiner en `y` cada
   fase, con `P(x)⁴ = ∫(v⁺)⁴dy`, `a(x)` = longitud de la rebanada,
   `∫(v_x²+v_y²)²dy ≥ P⁴a^{−4} e(aP'/P)`, donde
   `e(θ) = inf{∫_0^1(θ²G²+F'²)² : ∫F⁴ = 1, ∫F³G = 1}`. Numéricamente
   (`etheta.py`) `e(θ) ≈ K + 5.5θ² + θ⁴` por abajo: **hay rigidez cuadrática**
   (la versión anisotrópica `e ≥ K + θ⁴` no la tiene). El problema reducido en
   `x` (`pn.py`, `pn2.py`):

   | `w` | 0.10 | 0.20 | 0.30 | 0.36 |
   |---|---|---|---|---|
   | anisotrópico (`inf J/K`) | 15.85 | 14.01 | 10.06 | 7.72 |
   | con término cruzado | — | 15.84 | 12.71 | 10.01 |

   Mejora, pero para `w ≥ 0.3` no alcanza: el minimizante del problema reducido
   es una interfase inclinada (`a(x)` de 0.27 a 0.73), y la reducción por
   rebanadas no cobra la inclinación.

**Conclusión.** Con las herramientas actuales se prueba la cota de dos fases
en franjas Neumann de ancho hasta ≈ 0.2 (quizá 0.25), y nada para la franja
lateral de ancho ≈ 0.72. Para cerrar (III) hay dos configuraciones posibles:

- *Tres piezas* (`ℓ, w, ℓ`): central angosta (probable) y dos laterales
  Dirichlet–Neumann de ancho ≈ 0.72–0.74, `ν_lateral ≈ 1130–1150` numérico,
  sin método.
- *Cinco piezas*: dos piezas de borde `(0,e)×(0,1)` **sin restricción**, con
  `e < a/6` (su primer autovalor mixto es `λ_1((0,2e)×(0,1)) > μ_31` por
  monotonía de dominios), y tres franjas Neumann iguales de ancho
  `(a−2e)/3 ≈ 0.364`. Queda **un solo lema**: `ν(0.364) > μ_31`
  (numéricamente `ν ≈ 1168`, margen 15 %). El hueco a cubrir es pasar de
  ancho 0.2–0.25 a 0.364 en la cota de dos fases de la franja Neumann.

**Dos observaciones más que acotan lo que falta.**

- *Reordenamientos que conservan la complementariedad.* En la franja Neumann
  se puede simetrizar Steiner en `y` cada fase y después reordenar en `x` la
  fase `+` de modo decreciente y la fase `−` de modo creciente (los dos lados
  son Neumann, así que las dos direcciones son legítimas). Como el
  reordenamiento creciente de `1−a` es `1` menos el decreciente de `a`, la
  relación `a₊(x)+a₋(x) ≤ 1` se conserva. Resultado riguroso:
  `ν(w) ≥ inf_a [Λ(a) + Λ(ã)]/2`, con `a:(0,w)→[0,1]` decreciente,
  `ã(x) = 1−a(w−x)`, y `Λ(h) = λ_1` del tubo `{|y| < h(x)/2}` (Dirichlet arriba
  y abajo, Neumann en los extremos). Queda una optimización de forma sobre
  **una** función monótona.
- *Discos contra bandas.* `λ_1(4; B_1) ≈ 14.68` (`exploracion_III/disco.py`,
  radial). Para `w = 0.3643` el semidisco de área `w/2` tiene
  `λ_1 ≈ 1092 = 14.94K` y la banda `16K`: los dos por encima de `13.83K`.
  Es decir, si en el cilindro plano de circunferencia `2w` valiera un
  Faber–Krahn con perfil `min(disco, banda)` (o cualquier cota a menos de 7 %
  de eso), la configuración de cinco piezas cerraría (III) con
  `λ_4(4) ≥ ≈ 1092`. La cota por perfil isoperimétrico da solo `10.2K` ahí: la
  pérdida es del método (mezcla discos para los niveles altos con bandas para
  los bajos), no del problema. **El lema que falta es, entonces, un
  Faber–Krahn afinado en el cilindro plano para el 4-laplaciano.**

### Ideas para cerrar `ν`

1. *Faber–Krahn en la franja.* Si `Φ(A) = inf{λ_1(D): D ⊂ franja, |D| = A}`
   (Neumann en los lados) fuera convexa con `Φ(w/2) = 16K`, entonces
   `λ_1(D⁺)+λ_1(D⁻) ≥ 2Φ(w/2) = 32K`. Simetrización de Steiner en `y` y
   reordenamiento monótono en `x` reducen a `D = {|y−½| < h(x)/2}`, `h`
   monótona. Competidor a descartar: semidisco apoyado en el lado Neumann
   (con `λ_1(4; B_1) ≈ 14–17`, para `w = 0.3` da ≈ 1500–1800 > 16K).
2. *Demostración asistida de la cota de dos fases* en cada franja, reteniendo
   el término cruzado (por ejemplo, campos duales que dependan de la
   interfase parametrizada como gráfico tras el reordenamiento monótono).
3. Elegir otras piezas u otras aplicaciones impares `W_0^{1,4} → R³` cuyo
   conjunto de ceros sea más manejable.

### Faber–Krahn en el cilindro: reformulación de una fase y tests (20/12/2026, tarde)

Todo lo de esta subsección es exploración: un lema nuevo con demostración de
pocas líneas (no revisada por nadie) y numérica en punto flotante.

**Lema (bisección de medidas).** Sean `m_1, …, m_{k−1}` medidas finitas en `Ω`,
absolutamente continuas respecto de Lebesgue. Entonces

    λ_k(p; Ω) ≥ Ψ := inf { λ_1(p; D) : D ⊂ Ω,  m_j(D) ≤ m_j(Ω)/2  para todo j }.

*Dem.* Sea `A` simétrico compacto de género `≥ k` y `T_ε(s) = max(−1, min(1, s/ε))`.
La aplicación impar continua `u ↦ (∫ T_ε(u) dm_j)_j ∈ R^{k−1}` se anula en algún
`u_ε ∈ A`. Con `ε → 0` y compacidad, `u_ε → u ∈ A` y
`|m_j{u>0} − m_j{u<0}| ≤ m_j{u=0}`, o sea `m_j{u>0} ≤ m_j(Ω)/2` y lo mismo para
`{u<0}`. Como `R(u) ≥ min(R(u_+), R(u_−))`, queda `sup_A R ≥ Ψ`. ∎

Con `k = 2` y `m` = Lebesgue es la demostración de Hong–Krahn–Szegő. Frente al
bracketing balanceado tiene tres ventajas: el problema que queda es de **una
fase** (un Faber–Krahn con restricciones de área), no hay cortes Neumann (`D`
es un abierto del rectángulo entero con Dirichlet en todo su borde) y las
medidas son libres. Si las `m_j` dependen sólo de `x`, la simetrización de
Steiner en `y` reduce a tubos `T_a = {|y − 1/2| < a(x)/2}` con
`∫ a ω_j ≤ ½ ∫ ω_j`. No encontré este lema en la bibliografía (dos búsquedas
rápidas, no exhaustivas).

**Bibliografía sobre Faber–Krahn en el cilindro plano.** No apareció ningún
resultado que diga qué dominio minimiza `λ_1` a área fija en el cilindro. Lo
que hay: la cota por perfil isoperimétrico (la misma que usamos; un artículo
de 2023 sobre dominios en cadena, arXiv:2305.16452, la usa y aclara que
"probablemente no es óptima"), y los dominios extremales periódicos de
Schlenk–Sicbaldi que bifurcan de la banda recta (arXiv:1101.3988). Esto último
ya avisa que la banda deja de ser mínimo local cuando el período es largo.

**Test numérico** (`exploracion_III/tubo.py`: P1 en malla ajustada al tubo,
optimización conjunta en `u` y en el perfil `a`; cada valor es una cota
superior de `λ_1` de un tubo admisible). Validación: rectángulo `(a/3) × 1`
13.86K (referencia 13.83K), banda 16.004K, semidisco 14.98K (exacto 14.94K).

*Franja Neumann `(0,s) × (0,1)`, área `≤ s/2`* (`tubo_franja.py`):

| `s` | ínfimo numérico | forma | semidisco de área `s/2` |
|---|---|---|---|
| 0.25 | 16.00K | banda plana | no cabe |
| 0.30 | 16.00K | banda plana | no cabe |
| 0.33 | 16.00K | banda plana | 18.21K |
| 0.3643 | 14.77K | banda ondulada, `a` de 0.62 a 0.30 | 14.94K |
| 0.40 | 12.46K | semidisco (deformado) | 12.40K |
| 0.45 | 9.87K | semidisco (deformado) | 9.80K |

Conclusiones: (1) la conjetura "el mínimo es `min(disco, banda)`" es **falsa**
en `s = 0.3643`: gana una banda ondulada, aunque por poco (1 %); (2) la banda
plana es punto crítico y deja de ser mínimo entre `s = 0.33` y `0.36`, así que
el problema es genuinamente no convexo y no puede haber un certificado dual
único (intenté la variable `ℓ(x,t) = |{y : u(x,y) > t}|`, en la que masa y
restricciones son lineales: la energía es convexa sólo entre funciones con el
mismo máximo por columna `T(x) = u(x, 1/2)`); (3) con la configuración de
cinco piezas el margen sobre el umbral 13.83K es 6.8 %.

*Rectángulo entero, tres franjas iguales que cubren `(e, a − e)`*
(`tubo_global.py`, malla gruesa, sesgo `≈ +0.5 %`):

| `e` | `s` | `Ψ/K ≤` | forma que gana |
|---|---|---|---|
| 0.15 | 0.444 | 10.22 | disco a caballo de dos franjas |
| 0.20 | 0.411 | 11.95 | ídem |
| 0.24 | 0.384 | 13.65 | ídem |
| 0.2721 (`a/6`) | 0.363 | 15.07 | banda ondulada |
| 0.30 | 0.344 | 14.67 | borde lleno con cola que se afina |
| 0.33 | 0.324 | 13.28 | ídem |
| 0.36 | 0.304 | 12.03 | ídem |
| 0.39 | 0.284 | 10.94 | ídem |

El umbral es 13.83K y el tope es `μ_12 = 16.77K` (la media banda siempre es
admisible). El mejor diseño de esta familia es `e ≈ a/6`, con margen `≈ 9 %`;
la ventana de diseños que sirven es angosta (`e` entre 0.25 y 0.32
aproximadamente). Quedan sin probar franjas desiguales, huecos sin peso entre
franjas y densidades no uniformes.

**Modelo 1D con término cruzado** (`modelo1d.py`, cota inferior, sin
certificar): en la franja Neumann de una fase da 15.84K (`s = 0.2`) y 14.69K
(`s = 0.25`), prácticamente los mismos valores que en la versión de dos
fases. Sigue perdiendo cerca de 20 % en `s ≥ 0.3`, y en rectángulos pierde
5 %: no alcanza. Lo que el modelo ignora es el costo de cambiar la forma de la
sección (el término con `a'`); una reducción con un segundo momento
(`∫ y² u⁴ dy`) lo recuperaría en parte, a costa de un problema 1D con dos
funciones de estado.

**Estado.** El lema que falta se reformula así: *todo abierto `D` del
rectángulo con `|D ∩ S_j| ≤ |S_j|/2` (`j = 1, 2, 3`) tiene
`λ_1(4; D) > μ_31`*, con valor numérico del ínfimo `≈ 15.0K` contra 13.83K.
Sigue sin haber un método riguroso: el perfil isoperimétrico y el rebanado
pierden 20–30 %, y el problema no es convexo.

## Cómo reproducir

```bash
python3 certificado_I.py 1907/200
```

```bash
python3 certificado_II.py 1907/200
```

Solo usan la biblioteca estándar (salvo una evaluación flotante informativa
en `certificado_I.py`, que usa numpy). `prueba_exacto.py` y
`prueba_certifica.py` comparan la aritmética exacta con cuadratura flotante.

Para los tests de una fase (requieren `pip install jax`):

    cd exploracion_III
    python3 tubo_franja.py 0.3643      # franja Neumann, un ancho
    python3 tubo_global.py 0.2721 0.30 # rectángulo entero, anchos de borde e
    python3 modelo1d.py                # modelo 1D (lento)
