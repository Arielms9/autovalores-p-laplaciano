# Informe unificado de la revisión bibliográfica (18/12/2026)

Objeto: la hipótesis (N) de `borrador_conjetura_local.tex` (lo único que falta
para la conjetura local positiva) y caminos alternativos.

Cinco revisores automáticos trabajaron en paralelo; sus informes completos
(con enunciados exactos y nivel de evidencia afirmación por afirmación) están
en `revision_bibliografica/`:

| Archivo | Tema |
|---|---|
| `A_mercuri.md` | Auditoría de constantes de los dos preprints de Mercuri |
| `B_cuantitativo_plano.md` | Continuación única cuantitativa en el plano |
| `C_damascelli_sciunzi.md` | Estimaciones con peso, conjunto crítico, cualquier dimensión |
| `D_regularidad_uniforme.md` | Regularidad uniforme en `p`; verificación de citas |
| `E_espectral.md` | Novedad de nuestros resultados; caminos alternativos a (N) |

**Cómo leer este informe.** Es una síntesis de lo que dicen los revisores. Yo
verifiqué por mi cuenta solo lo que marco con **[verificado]**; el resto vale
lo que vale el informe de origen, que distingue "leído", "solo resumen" y "de
memoria". Las rutas de ataque son ideas no demostradas.

---

## 1. Resumen ejecutivo

1. **Nadie tiene (N).** Ningún revisor encontró (N), ni su versión débil, ni
   el problema local, ni una continuación única cuantitativa uniforme cuando
   `p → 2`, para autofunciones que cambian de signo, en ninguna dimensión.
   Hasta junio de 2026 la continuación única *cualitativa* en el plano
   figuraba como abierta (lo dice Bobkov en dos preprints); los de Mercuri son
   lo primero y son puramente cualitativos.
2. **Nadie anticipó nuestros teoremas ni la conjetura.** Lo más cercano: la
   derivada en `p` de `λ_1` (Barbatis–Lamberti 2016), un teorema 1D periódico
   de Binding–Rynne (los variacionales son el mínimo y el máximo del racimo) y
   una conjetura numérica de Horák (2011) que es el caso `N = 2` de la nuestra.
3. **Pero las piezas para probar (N) en el plano con `p > 2` existen**, todas
   publicadas o en arXiv, y tres revisores llegaron independientemente al
   mismo esquema (§4, Ruta I). Si cierra, el teorema condicional pasa a ser
   incondicional en rectángulos para `p ∈ (2, 2+δ)`, para **todos** los modos
   (no solo los `(i,1)`), y de paso resuelve en ese rango el aislamiento por
   arriba de `λ_2(p)`, que es un problema abierto conocido.
4. **Hay una segunda ruta, independiente de Mercuri** (lema de tres anillos +
   invariancia por escala, §4, Ruta II) que daría los puntos críticos nodales
   del borde en cualquier dimensión y para los dos signos de `p − 2`.
5. **Tres correcciones al borrador** (§5), una de ellas un error mío: el
   primer caso abierto es `N = 2`, no `N = 3`.
6. `p < 2` y `n ≥ 3` (cruces interiores) quedan sin herramienta clara.

---

## 2. Estado de cada resultado

Evidencia: **L** = el revisor leyó el texto; **L2** = leído reproducido en
otro paper; **R** = solo resumen; **M** = de memoria.

### 2.1 Herramientas que sirven directamente

| Resultado | Qué da | Ev. | ¿Uniforme en `p → 2`? | Qué le falta |
|---|---|---|---|---|
| **Mercuri–Riey–Sciunzi**, SIAM J. Math. Anal. 48 (2016), arXiv:1601.07211 | Soluciones **que cambian de signo** de `−Δ_p u = f(u)` (autofunciones incluidas). Prop. 4.1: `∫ u² \|∇u\|^{p−2−β} \|D²u\|² ≤ C`. Prop. 4.2 (`p > 2`): `∫ \|u\|^{2p} \|∇u\|^{−σ} ≤ C` para todo `σ < p−1`. Teor. 1.4: `u ∈ W^{2,q}` si `\|p−2\| < 1/C(n,q)`. Cualquier dimensión. | L (C y D, independientes) | No enunciado; se lee de las pruebas (inferencia de C) | Dominio suave (hay que rehacerlo en la caja reflejada/toro). No dice nada donde `u` y `∇u` son ambos chicos. Potencias negativas solo para `p > 2`. |
| **Mercuri II**, arXiv:2611.06694 (nov. 2026, sin referato), Lemas 2.3–2.4, §4 | Plano, todo `p > 1`: `R = h_p − v u_p` resuelve un Beltrami homogéneo; `R = e^σ (G∘χ)`, `χ` `K`-cuasiconforme, `K = p−1` | L (A, completo) | Coeficientes, radio de existencia de `v`, `K`: **sí** (dependen solo de `(p, Λ)`; inferencia de A sobre fórmulas explícitas). Factor holomorfo `G`: **no** | Hacer cuantitativo el factor holomorfo (ver fila siguiente) |
| **Davey–Kenig–Wang**, Trans. AMS 369 (2017), arXiv:1510.04762, Lema 4.8 y Cor. 4.9 | Principio de similitud **con cotas**: `w = f·g`, `e^{−C(‖A‖+‖B‖)} ≤ \|g\| ≤ e^{C(‖A‖+‖B‖)}`, incluyendo el término `ν·conj(∂w)` | L (A) | Sí cuando la elipticidad `→ 0` (inferencia) | Nada: es la forma exacta que hace falta |
| **Alessandrini 2012** (arXiv:1004.4527, Teor. 3.1); **Alessandrini–Rondi–Rosset–Vessella 2009** (arXiv:0907.2882, Teor. 3.3); **Guo–Kar 2016** (arXiv:1512.00673, Teor. 3.1, Prop. 3.3) | Representación con Hölder bilateral de `χ`, `χ^{-1}` con constantes que dependen solo de `K`; tres círculos para cuasirregulares | L (A, B) | Sí vía `K` | Guo–Kar no admite término de orden cero: sirve como esqueleto, no como teorema |
| **Lieberman 1991**, Teor. 1.7 | Cota `C^{1,β}` interior con constantes en `(δ, g_0, …)` | L (D, sobre las imágenes de página) | **Sí**, del enunciado, para `p ∈ [3/2, 3]` | Nada. Da la convergencia `C^1` de autofunciones cuando `p → 2` |
| **Damascelli–Sciunzi 2004** | `∫ \|∇u\|^{−(p−1)r} \|x−y\|^{−γ} ≤ C`, `r < 1`, para soluciones positivas con `f > 0`; Hessiano con peso; Sobolev con peso | L2 (C: el original no se pudo abrir) | No explota en `p = 2` según la fórmula explícita de Farina–Montoro–Sciunzi (arXiv:1210.1710, (4.8)); prueba local corta en P. Le, arXiv:2609.07877 | Necesita lado derecho con signo lejos de cero. **Con MRS ya no hace falta** para nuestro esquema |

### 2.2 Resultados relacionados que no alcanzan

| Resultado | Por qué no alcanza | Ev. |
|---|---|---|
| Mercuri I, arXiv:2609.34204 (`1 < p < 2`, campo `R = h − v u`) | Cualitativo; para `p < 2` falta además la estimación con peso | L (A) |
| Guo–Kar 2016 | Otra ecuación (deriva de primer orden, sin `f(u)`); da orden de anulación en norma sup | L (A, B) |
| Granlund–Marola (tres trabajos) | Cualitativos y condicionales (frecuencia acotada, sin probar) | L (B) |
| Lou 2008; Antonini–Ciraolo–Farina arXiv:2112.09087 | `f = 0` c.t.p. sobre `{∇u = 0}`: cualitativo | L (C, el segundo) |
| Cianchi–Maz'ya 2018 | Campo de tensiones en `W^{1,2}`: cotas superiores | L (preprint) |
| Brasco–Lindgren arXiv:2201.03394; Ke arXiv:2312.15007 | Unicidad por linealización con peso, **mismo esquema que nuestro teorema condicional**, pero solo para soluciones positivas; vuelve a pedir (N) | L (C, E) |
| J. Oh, arXiv:2612.13058 (8/12/2026) | Constantes uniformes cuando `p ↓ 2` en puntos críticos, pero para `p`-armónicas (sin lado derecho) y cotas superiores | L parcial (B) |
| Lee–Lee, arXiv:2609.09966 | `C^{1,1/(p−1)}` con `f ∈ L^∞` y corrector `−Δw = div(Dh log\|Dh\|)` (la estructura de nuestro `G`); cotas superiores | L (D) |
| Grado (del Pino–Manásevich), Morse (Cingolani–Degiovanni–Vannella), teoría abstracta (Chiappinelli y otros), 1D/radial | Ninguno evita (N): todos piden Poincaré con peso `\|∇u\|^{p−2}` o la condición "`∇u = 0 ⇒ f ≠ 0`", que es justo lo que falla en los puntos críticos nodales | L/M mezclado (E) |

### 2.3 Novedad y contexto espectral (revisor E)

- **Aislamiento de `λ_2(p)` por arriba: abierto** (Bobkov–Galimov,
  arXiv:2504.12836, leído). Cingolani–Degiovanni–Vannella (arXiv:1611.02640,
  leído): "nobody has so far excluded the possibility that
  `σ(−Δ_p) = {λ_1} ∪ [λ_2, +∞)`".
- **Horák 2011**, Sec. 4.3: conjetura numérica que es el caso `N = 2` de la
  nuestra en rectángulos.
- **Frase de Bobkov a discutir**: su abstract dice que un autovalor simple del
  Laplaciano puede ser punto común de varias ramas. No contradice la conjetura
  (las ramas se separan para `p ≥ p_0(a) > 2`), pero hay que explicarlo. Su
  Lema 2.8 muestra que `δ(Λ) → 0` cuando el salto espectral se cierra.
- **Contraejemplo abstracto (del revisor E, con chequeo numérico suyo):** en
  `R²`, una perturbación gradiente, impar, 1-homogénea y log-Lipschitz de
  tamaño `ε` de una matriz con autovalor simple produce autovectores espurios
  a distancia `exp(−1/ε)`. O sea: **nuestro teorema de racimos delgados es
  óptimo a nivel abstracto**, y cualquier prueba de la conjetura tiene que
  usar dónde se anula el gradiente. Buen material para el paper.
- **Cota de un lado [verificado el argumento]:** si `(1,1), …, (i,1)` son los
  primeros `i` modos, toda autofunción del racimo de `(i,1)` tiene al menos
  `i` dominios nodales para `p` cerca de 2 (tiene el signo de `e` sobre las
  rectas medias de las celdas, que separan `Q`), luego su autovalor es
  `≥ λ_i(p)`. Con el teorema de racimos: el racimo está en
  `[λ_i(p), λ_i(p) + exp(−c/|p−2|)]`. Incondicional.

---

## 3. Dónde queda el problema después de la revisión

Con MRS (`p > 2`, cualquier `n`), por Chebyshev:

    |{ |∇u| < ε, |u| ≥ η }| ≤ C ε^σ η^{−2p}.

Entonces (N) queda reducida al conjunto de **ceros comunes aproximados**
`{ |u| < ε^a, |∇u| < ε }`, con `a > 0` tan chico como se quiera. En
particular los máximos y mínimos ya no necesitan a Damascelli–Sciunzi.

Además **[verificado]**: testeando la ecuación con `u (u² + ε²)^{−β/2}`,

    ∫ |∇u|^p |u|^{−β} ≤ λ (1−β)^{−1} ∫ |u|^{p−β}      (0 < β < 1),

uniforme en `p` y en `n`; por Hölder, `∫|u|^{−γ}` está acotada si
`∫|∇u|^{−γ_1}` lo está (`γ < γ_1/(p+γ_1)`). **La parte de `|u|` en (N) sobra:
(N) es una condición solo sobre el gradiente**, para los dos signos de `p−2`.

---

## 4. Rutas de ataque

### Ruta I — plano, `p > 2`: campo de Mercuri + estimación con peso

Propuesta, con variantes, por A, B y C. Notación: `h = ∂_z u`,
`h_p = |h|^{p−2}h`, `u_p = |u|^{p−2}u`, `R = h_p − v u_p`, `|v| ≤ 1`.

- **(E1) Subnivel de `R`.** Cerca de un punto crítico nodal de `e_k`
  (`e ≈ x y g`), `R_j` está uniformemente cerca de `h_e − v_j e`, que cumple
  `|h_e − v_j e| ≥ c|z|` solo porque `|v_j| ≤ 1`. Por el principio del
  argumento `R_j` tiene **un único cero simple** `ẑ_j` en un disco fijo; con
  la similitud cuantitativa (DKW) y el principio del máximo para el factor
  holomorfo: `c|z − ẑ_j|^K ≤ |R_j| ≤ C|z − ẑ_j|^{1/K}`, constantes uniformes.
  Luego `|{|R_j| < δ}| ≤ C δ^{2/K}`. **El cero de `R_j` no necesita ser punto
  crítico de `u_j`**: eso era lo que rompía el caso de la silla a nivel no
  nulo.
- **(E2) Peso.** MRS Prop. 4.2, uniforme en `p`.
- **Cierre [verificada la lógica, no las constantes]:** para `0 < a ≤ 1`,

      { |h_p| < ε } ⊂ { |R| < 2ε^a } ∪ { |u|^{p−1} ≥ ε^a, |h_p| < ε },

  porque si `|R| ≥ 2ε^a` y `|h_p| < ε ≤ ε^a` entonces `|v u_p| ≥ ε^a`. El
  primer conjunto lo mide (E1), el segundo (E2). Resultado:
  `|{|∇u_j| < η} ∩ B| ≤ C η^c` con `c > 0` fijo: la **forma fuerte** de (N),
  local, en los tres tipos de punto (esquinas, pies, cruces interiores).

Qué hay que escribir:
1. MRS Props. 4.1–4.2 para autofunciones en la caja reflejada (toro),
   rastreando `p`. Rutina según C.
2. La representación de `R` con cotas (reprobarla con DKW Lema 4.8 es más
   seguro que citar a Bojarski, que no se pudo abrir) y Mori normalizado.
3. Releer línea por línea los Lemas 2.1–2.3 de Mercuri II: es un preprint de
   noviembre sin referato y todo descansa ahí.

Riesgos: (i) Mercuri II; (ii) la uniformidad en `p` de MRS es inferencia;
(iii) solo `p > 2`.

### Ruta II — tres anillos e invariancia por escala (idea del revisor D)

`v_r(x) = u(rx)/N_r` resuelve `−Δ_p v_r = λ r^p |v_r|^{p−2} v_r`: misma
familia, mismo `p`. Un lema de tres anillos por compacidad (Lieberman) se
aplica **en cada escala desde cero**, sin acumular el factor `1 + C|p−2|`
que origina la barrera `exp(−c/|p−2|)`. Daría duplicación uniforme en todas
las escalas y blow-ups armónicos de grado 2.

- **Puntos del borde (esquinas, aristas, pies):** por imparidad el blow-up es
  `c x_1 x_2`, luego `|∇u_j| ≥ c dist^{1+δ}`: forma fuerte de (N), **en
  cualquier dimensión y para `p` a ambos lados de 2**, sin usar a Mercuri.
- **Cruce interior:** el lado derecho reescalado tiene un término
  `(|τ|/N_r)^{p−1} r^p` (`τ` = nivel de la silla). Para `p > 2` deja de ser
  chico por debajo de `r_* = |τ|^{(p−1)/(p−2)}` y hay que empalmar con MRS.
  Para `p < 2` el revisor dice que es chico en todas las escalas; **mi
  reserva:** eso usa `N_r ~ r²` exacto, y con el exponente verdadero el
  margen es `O(|p−2|)`, del mismo orden que el `δ` del lema. Hay que hacerlo
  con cuidado antes de creerlo.

### Qué ruta primero

Recomiendo **Ruta I para el teorema principal** (plano, `p > 2`, todos los
modos) y **Ruta II para el borde** como respaldo independiente y como única
vía a la vista para `p < 2` y `n ≥ 3`. Orden de trabajo:

1. Corregir el borrador (§5). *Hecho en esta misma tanda.*
2. Escribir MRS uniforme en la caja reflejada (da también `W^{2,q}` uniforme).
3. Escribir (E1) y el cierre: teorema en rectángulos para `p ∈ (2, 2+δ)`.
4. Tres anillos en el borde (`n = 2` primero).
5. `p < 2`: buscar el análogo de MRS Prop. 4.2 (el obstáculo es que
   `f'(u) = λ(p−1)|u|^{p−2}` deja de ser acotada).

---

## 5. Correcciones al borrador y al artículo

1. **Error (mío) en "What is known unconditionally".** Para `N = 2` la parte
   (i) del teorema condicional **no** se sigue de Anane–Tsouli: ellos excluyen
   autovalores en `(λ_1(p), λ_2(p))`, no en `(λ_2(p), Λ)`. Solo `N = 1` es
   incondicional. El primer caso abierto es `N = 2` = aislamiento por arriba
   de `λ_2(p)`. **[verificado]**
2. **(N) para `p < 2`:** la parte de `|u|^{−γ}` se deduce de la del gradiente
   (§3). **[verificado]**
3. **`C^{1,α}` uniforme:** no es una expectativa; sale del mismo teorema de
   Lieberman que ya usa el artículo (revisor D, leído sobre las páginas).
4. **Artículo, Lema 2.2:** el uso de Lieberman es correcto. Sugerencias:
   mencionar la hipótesis (1.10c) (trivial acá) y enunciar el lema con cota
   `C^{1,β}`.
5. **Serrin 1964:** la cita bibliográfica está confirmada por Crossref
   (Acta Math. 111, 247–302, DOI 10.1007/BF02391014); el número de teorema no
   se pudo confirmar (PDF inaccesible). Alternativa ya leída y uniforme en
   `p`: Lindqvist 1993, Lema 4.1.
6. **Para la redacción final:** discutir la frase de Bobkov, citar a Horák
   (conjetura numérica) y a Bobkov–Galimov (aislamiento de `λ_2` abierto), y
   considerar incluir el contraejemplo abstracto y la cota de un lado (§2.3).

---

## 6. Artículos que no se pudieron abrir

Prioridad alta (deciden pasos de las rutas):

| Artículo | DOI | Para qué |
|---|---|---|
| Damascelli, Sciunzi, J. Differential Equations 206 (2004) 483–515 | 10.1016/j.jde.2004.05.012 | Texto literal de los Teor. 1.1, 2.2, 2.3, 3.1, 3.2 y Cor. 2.1 (Hessiano con peso sin signo); hoy solo de segunda mano |
| Sciunzi, Commun. Contemp. Math. 16 (2014) 1450013 | 10.1142/S0219199714500138 | Único trabajo dedicado a lado derecho que se anula; hipótesis desconocidas |
| Bojarski, Mat. Sb. 43(85) (1957) 451–503; trad. inglesa Univ. Jyväskylä Report 118 (2009) | sin DOI | Teorema de representación (¿4.3 o 4.4?) y si trae cotas |
| Serrin, Acta Math. 111 (1964) 247–302 | 10.1007/BF02391014 | Confirmar el teorema que cita el artículo |
| Anane, Tsouli, Pitman Res. Notes Math. 343 (1996) 1–9 | sin DOI | Enunciado exacto (lo citamos) |

Prioridad media:

| Artículo | DOI | Para qué |
|---|---|---|
| Iwaniec, Manfredi, Rev. Mat. Iberoam. 5 (1989) 1–19 | 10.4171/RMI/82 | Exponente óptimo y `h = χ^n` |
| Tolksdorf, Comm. PDE 8 (1983) 773–817 | 10.1080/03605308308820285 | Asintótica en esquinas |
| Dobrowolski, J. reine angew. Math. 394 (1989) 186–195 | 10.1515/crll.1989.394.186 | Ídem con lado derecho |
| Kar, Wang, DCDS-B 26 (2021) 2011–2024 | 10.3934/dcdsb.2020188 | Posible "`\|∇u\|^p ∈ A_p`" en el plano |
| Damascelli, Sciunzi, Calc. Var. 25 (2006) 139–159 | 10.1007/s00526-005-0337-6 | Harnack y comparación |
| Lieberman, Nonlinear Anal. 12 (1988) 1203–1219 | 10.1016/0362-546X(88)90053-3 | Regularidad hasta el borde (dominios generales) |
| del Pino, Manásevich, J. Differential Equations 92 (1991) 226–251 | 10.1016/0022-0396(91)90048-E | Homotopía en `p` (subproducto de bifurcación) |
| Cingolani, Degiovanni, Sciunzi, J. Funct. Anal. 286 (2024) 110346 | 10.1016/j.jfa.2024.110346 | Grupos críticos para el `p`-Laplaciano |
| Barbatis, Lamberti, Israel J. Math. 215 (2016) 1011–1024 | 10.1007/s11856-016-1400-z | Teor. 9 (derivada de `λ_1` en `p`), para citarlo bien |

Las listas completas (unos 50 títulos) están al final de cada informe
individual. Los PDF no se guardan en el repositorio.

---

## 7. Lo que NO está verificado

- La uniformidad en `p` de MRS, de Guo–Kar y de las constantes de Mercuri II
  son lecturas de las demostraciones hechas por los revisores, no enunciados
  de los papers.
- (E1), el cierre de la Ruta I y toda la Ruta II son esquemas, no pruebas.
- Los preprints de Mercuri (sept./nov. 2026), Oh (dic. 2026), Lee–Lee y Le
  (sept. 2026) no tienen referato.
- La numeración de los teoremas de Damascelli–Sciunzi 2004 viene de citas
  cruzadas coincidentes, no del original.
- El rastreo de "trabajos que citan" se hizo sin índice de citas (búsqueda web
  y arXiv): puede haber omisiones.

---

## 8. Addenda (18/12/2026, tarde): lectura de los cinco PDF subidos

Leídos por mí directamente (los PDF no se copian al repositorio).

| PDF | Qué se confirmó | Consecuencia |
|---|---|---|
| Damascelli–Sciunzi, JDE 206 (2004) 483–515 | **[verificado, pp. 1–22]** Enunciados: Teorema 1.1 / 2.2 (estimación con peso de las derivadas segundas, `∫ |Du|^{m-2-β} |D²u|² |x-y|^{-γ} < C`, `β < 1`, para soluciones positivas con `f` localmente Lipschitz en `(0,∞)`; las constantes dependen de la solución) y Teorema 2.3 (`∫ |Du|^{-(m-1)r} |x-y|^{-γ} ≤ C`, `r < 1`, si además `f(s) > 0`). La demostración son dos funciones test: `G_ε(u_i)|u_i|^{-β}φ` en la ecuación linealizada y `φ/(|Du|^{m-1}+ε)^r` en la ecuación. | La cita "de memoria" del borrador era correcta. El argumento es local y sus constantes **son uniformes en `p ∈ [3/2,3]`** si se sigue la cuenta: es el Lema `lem:DS` del borrador nuevo (con `γ = 0`, sin el núcleo `|x-y|^{-γ}`). No usa la positividad de `u`, solo que el lado derecho sea Lipschitz y esté lejos de cero. |
| Sciunzi, CCM 16 (2014) 1450013 | Teoremas 1.1, 2.1, 3.1: versión con fuente que se anula (`−Δ_p u = f(x)`, condición `(I_μ)`), local, con constantes que dependen de `u` y del punto crítico. | No da uniformidad en `p`; no se usa. |
| Serrin, Acta Math. 111 (1964) 247–302 | **[verificado, pp. 247–251 y Teorema 1]** El Teorema 1 es la acotación local de soluciones débiles de `div A(x,u,u_x) = B(x,u,u_x)` bajo (6)–(7) (`α < n`) u (8) (`α = n`). | La cita de `articulo.tex` (prueba del Lema 2.2, caso `p ≤ n`) es correcta; se puede precisar "Theorem 1". |
| Bojarski, Report 118 (Jyväskylä, 2009) | Teorema 4.4: toda solución generalizada de la ecuación (4.6) se escribe `w = f(χ(z)) e^{φ(z)}` con `f` analítica, `χ` homeomorfismo solución de la Beltrami, y `φ` Hölder con `‖φ_z‖_{L^p}`, `‖φ_{\bar z}‖_{L^p}` acotadas **independientemente de la solución**. | Es la forma cuantitativa del principio de similitud que pedía la Ruta I. Ya no hace falta: la Ruta I quedó reemplazada (ver abajo). |
| Archivo `804823.pdf` | **No es** Anane–Tsouli 1996 (Pitman 343), sino Anane–Tsouli, *On a nonresonance condition between the first and the second eigenvalues for the p-Laplacian*, IJMMS 26:10 (2001) 625–634. Cita al de 1996 como referencia [4] para "a variational characterization of λ₂". | El enunciado exacto del trabajo de 1996 sigue sin verse (lo citamos en el artículo y en el borrador para "no hay autovalores entre λ₁(p) y λ₂(p)"). Prioridad baja. |

### Qué cambió con esta lectura

Al seguir la demostración de Damascelli–Sciunzi se ve que, lejos del conjunto
nodal, su estimación es todo lo que hace falta y es uniforme en `p`. Lo que
quedaba, los puntos críticos nodales de `e_k`, se resuelve **en dimensión 2**
con la Ruta II llevada hasta el final (mejora de aproximación por compacidad,
iterada en escalas, con una regla de parada cuando el lado derecho
`λ|u(x_c)|^{p-2}u(x_c)` pasa a dominar; debajo de esa escala vuelve a valer
Damascelli–Sciunzi). No se usa continuación única ni los preprints de
Mercuri. Está escrito en la sección "Proof of (N) in the plane" de
`borrador_conjetura_local.tex`: **(N) vale en el plano, para los dos signos
de `p − 2`, y con eso la conjetura local positiva queda demostrada en
rectángulos** (módulo la revisión de la demostración). En `n ≥ 3` (N) sigue
abierta (Observación `rem:n3` del borrador).

Las secciones 3 y 4 de este informe (Ruta I, Ruta II, orden de trabajo)
quedan como registro histórico.

**Revisión de la demostración.** Dos revisores automáticos independientes
leyeron el borrador nuevo (informes en `revision_demostracion/`): uno la
sección de la demostración de (N) en el plano y el otro las secciones 2, 4 y
el teorema condicional, más la consistencia con Bobkov y Horák. Ninguno
encontró errores; los huecos menores que señalaron (diez en total) están
corregidos en el borrador. No reemplaza la lectura de los autores.
