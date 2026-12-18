# Informe del árbitro A — Sección 7 ("Boxes: proof of Theorem thm:box") de `borrador_conjetura_local.tex`

Alcance: líneas 958–1543 del borrador (Lemma lem:C1, (R1)–(R4), clase `\cO^j_p`, (eq:inv), Lemma lem:flat,
Proposition prop:odd, Lemma lem:DS en R^n, prueba de Theorem thm:box, Remark rem:box), más el cotejo con
`articulo.tex` ([FBS] Lemma 2.1 = lem:reflection, Lemma 2.2 = lem:gradient, Theorem 1.4 = thm:expansion).
(T1) y (T3) se toman como hipótesis, tal como se pidió. Todo lo demás lo rehíce a mano; las partes
algebraicas además las muestreé numéricamente (scripts en esta carpeta, ver el final).

## Veredicto global

**No encontré ningún error.** La prueba de Theorem thm:box se sostiene, condicional a (T1), (T3) y a los
lemas de [FBS], en toda dimensión n >= 2. Los únicos hallazgos son huecos menores de redacción (todos
rellenables en una o dos líneas) y una imprecisión en Remark rem:box(i). No hay uso oculto de n = 2.

Lo que este informe NO cubre: la corrección de (T1)/(T3) (Lieberman), la prueba de [FBS] Theorem 1.4, y las
Secciones 2–6 del borrador salvo lo estrictamente necesario para (eq:close) (Prop. prop:struct(b) y
Lemma lem:res, que leí y me parecen correctos, pero no los arbitré en detalle).

---

## Veredicto por ítem

### 1. (eq:inv) — CORRECTO
Con v(y) = w(z+σy)/A: ∇v = (σ/A)∇w, |∇v|^{p-2}∇v = σ^{p-1}|A|^{2-p}A^{-1}(|∇w|^{p-2}∇w)(z+σy), una
derivada más da Δ_p v = σ^p|A|^{2-p}A^{-1}(Δ_p w)(z+σy); y |w|^{p-2}w = |A|^{p-2}A|v|^{p-2}v. Los factores
|A|^{2-p}A^{-1} y |A|^{p-2}A se cancelan exactamente, también para A < 0 (ambos lados son impares y
(p-1)-homogéneos). Queda -Δ_p v = σ^p μ |v|^{p-2}v, y σ <= 1 da σ^p μ <= μ. Comprobado además por
diferencias finitas con A = 0.37 y A = -2.1, p = 1.5, 2.4, 3 (`checks.py`, bloque (b): coincidencia a 6 cifras).

### 2. Lemma lem:flat — CORRECTO
- |∇P_j| <= 1 en B_1: para j = 2 es |y'|; para j >= 3, AM–GM da cada sumando <= (j-1)^{1-j}, total
  j(j-1)^{1-j} <= 3/4. (El valor exacto del supremo es j^{(2-j)/2}; la cota del borrador es válida, no óptima.)
- Negación del enunciado: correcta (μ_0 = δ_1 = 1/i, j fijo por ser finitos).
- |w_i| <= 2, |∇w_i| <= 2, |μ_i|w_i|^{p_i-1}| <= 2^{p_i-1}/i <= 4/i: correcto. (T3) con M = 4 da la cota
  C^{1,β}(B_{3/4}) uniforme; Arzelà–Ascoli; el paso al límite en la formulación débil es correcto
  (|ξ|^{p-2}ξ → ξ uniformemente en |ξ| <= 2, incluido ξ = 0).
- El límite hereda imparidad y |∇w - ∇P_j| <= ε_0 en B_{3/4}; q = w - P_j es armónica, impar,
  |q| <= (3/4)ε_0 <= ε_0.
- Taylor: si α_l es par para algún l <= j, ∂^α q es impar en y_l y se anula en 0. Luego todo monomio no nulo
  tiene α_l impar (>= 1) para l <= j, es decir |α| >= j con igualdad sólo para α = (1,…,1,0,…,0), cuyo
  coeficiente es ∂_1…∂_j q(0)/α! con α! = 1. Así T_j q = κP_j. Correcto.
- Constantes: ∇T_j q = T_{j-1}(∇q), el resto de Taylor usa derivadas de orden j+1 <= n+1 en B_{1/4}
  (distancia >= 1/2 al borde de B_{3/4}); C_2 ε_0 ρ^j = ε_0 ρ^{j-1}(C_2 ρ) = ε_0 ρ^{j-1}/8 con ρ = 1/(8C_2)
  <= 1/8 <= 1/4; |κ| <= C_2 ε_0 = C_1 ε_0. ρ y C_1 dependen sólo de n. Correcto.
- Cierre: sup_{B_ρ}|∇w_i - (1+κ)∇P_j| <= ||∇w_i - ∇w|| + ε_0ρ^{j-1}/8 < ε_0ρ^{j-1}/4 para i grande. Correcto.

### 3. Proposition prop:odd — CORRECTO
- **Orden de las constantes (no circular):** ρ, C_1 (sólo n) → ϑ_1 → (σ_h, ϑ_{h+1}) usando ε_{j-h}, h = 1..j-2,
  es decir ε_{j-1},…,ε_2 (hipótesis inductiva) → ε_0 → (μ_0, δ_1) de lem:flat para ese ε_0 → ε_j, μ_j, δ_j.
  ρ y C_1 no dependen de ε_0. ε_0 <= 1/(8C_1) <= 1/8 ∈ (0,1].
- **Paso 1.** h(y) existe: |y|_(1) >= |y'|/√j >= ρ/(2√j) = ϑ_1.
  Caso h >= j-1: |∇P_j| >= |∂_{(j)}P_j| = |y|_(1)…|y|_(j-1) >= ϑ_1…ϑ_{j-1} >= 2ε_0. Correcto.
  Caso h <= j-2: por maximalidad |y|_(h+1) < ϑ_{h+1} (índice genuino, h+1 <= j-1), y |y_l| >= ϑ_l >= ϑ_h
  para l ∈ L. |y - ŷ| < √m ϑ_{h+1} <= √n σ_h/(8√n) = σ_h/8; ŷ ∈ Y_{h,I}; y ∈ B_{σ_h/4}(z). Correcto.
  v es impar en x_l, l ∈ I (z_l = 0). μ' = σ^p μ <= μ_j <= μ_m. Identidad P_j(z+σx)/(σ^mΠ) = P_IΘ: correcta.
  ϖ = σ_h/ϑ_h = ε_m/(10j), hϖ <= 1/10, así (1+ϖ)^h - 1 <= hϖ e^{0.1} <= 2hϖ y |∇Θ| <= √h ϖ(1+ϖ)^{h-1} <= 2hϖ;
  |∇(P_IΘ) - ∇P_I| <= 4hϖ = (2h/5j)ε_m <= ε_m/2 (usa |P_I|, |∇P_I| <= 1 en B_1, válido pues m >= 2).
  |∇v - ∇(P_IΘ)| <= ε_0/(σ^{m-1}|Π|) <= ε_0/(σ_h^{m-1}ϑ_h^h) <= ε_m/2 por la definición de ε_0. Luego
  v ∈ `\cO^m_p(ε_m, μ_m)` y |p-2| < δ_j <= δ_m. Cambio de variables: ∇u(z+σx) = σ^{m-1}Π∇v(x), jacobiano σ^n:
  la fórmula del borrador es exacta.
- **Paso 2.** ∇P_j(c+x/2) = 2^{1-j}∇P_j(x) (c' = 0 y P_j no depende de y''), de donde
  ∇u_0 - ∇P_j = 2^{j-1}(∇w - ∇P_j)(c + x/2), sup <= 2^{j-1}ε_j = ε_0. τ_i ∈ [7/8, 9/8] por |κ_i| <= C_1ε_0 <= 1/8.
  sup_{B_1}|∇u_{i+1} - ∇P_j| <= ε_0/(4τ_i) <= 2ε_0/7. (eq:ui) correcta.
- **Paso 3.** D_i(c) = c + (ρ^i/2)D: correcto. Integral por celda: (ρ^i/2)^n (2^{1-j}ρ^{i(j-1)}a_i)^{-1/4} C_*
  y 2^{-n+(j-1)/4} <= 1. Cardinal de Z_i: bolas disjuntas de radio ρ^i/8 dentro de la bola de radio
  1/4 + ρ^i/8 dan <= (2ρ^{-i}+1)^{n-j} <= 3^n ρ^{-i(n-j)}. Todo y ∈ B_{1/4} con y' ≠ 0 cae en algún D_i(c).
  Razón de la serie ρ^{(3j+1)/4}(8/7)^{1/4} <= 4^{-7/4}·1.034 = 0.0914 < 1/2. {y' = 0} tiene medida nula.
- **Inclusiones:** D ⊂ B_{1/√2} ⊂ B_{3/4}; |z| <= 1/√2 y σ_h <= ϑ_1/(10j) << 1/20, así B_σ(z) ⊂ B_1;
  B_{1/2}(c) ⊂ B_{3/4} pues |c| < 1/4. Todas valen.
- **j = n:** no hay y''; c = 0, Z_i = {0}; todo funciona literalmente. **j = 2:** sólo ocurre el caso
  h >= j-1 = 1; no se usa hipótesis inductiva; ε_0 = min{1/(8C_1), ϑ_1/2}. Correcto.
- Muestreo numérico de toda el álgebra del Paso 1 con constantes inductivas ficticias (`oddstep.py`):
  0 violaciones en ~10^6 puntos para (n,j) ∈ {(2,2),(3,2),(3,3),(4,4),(5,3),(5,5),(6,6)}.

### 4. Lemma lem:DS en R^n — CORRECTO (un hueco menor de redacción, G1)
- 𝒟(ξ,ξ) >= min{1,p-1}|∇W|^{p-2}|ξ|^2 >= ½|…| y |𝒟(ξ,ζ)| <= (1+|p-2|)|…| <= 2|…|: correcto, sin dimensión.
- **Paso 1.** G_ε' >= κ_ε, χ_ε >= (1-β)κ_ε; ∇ψ como se indica (usa G_ε(s)sgn(s)/|s| = κ_ε(s)). sop ψ ⊂
  {|W_i| >= ε} ∩ sop φ, compacto en B_1 \ Z: admisible. Las tres líneas de la cadena de desigualdades son
  correctas (Cauchy–Schwarz con |W_i|^{2-β} <= |∇W|^{2-β}; M^{p-β} <= M^3; M^{1-β} <= M). Fatou; |W_i|^{-β} >=
  |∇W|^{-β}; ∇W_i = 0 c.t.p. en {W_i = 0} \ Z. La dimensión entra sólo por |B_1| y por la suma en i.
- **Paso 2.** |∇h| <= (p-1)|∇W|^{p-2}|D²W|; p < 2: β = 2-p ∈ (0, ½], exponente p-2-β = 2(p-2); p >= 2: β = 0 y
  |∇W|^{2(p-2)} <= M|∇W|^{p-2}. Truncaciones (h-ε)_+ acotadas en W^{1,2}(B_{3/4}): correcto.
- **Paso 3.** ψ = φ_1²(h+ε)^{-1/2} >= 0, acotada, en W^{1,2}_0; admisible porque |∇W|^{p-2}∇W ∈ L^∞.
  Exponentes: h^{-1/2}|∇h|² <= 4|∇W|^{(3p-7)/2}|D²W|² y p-2-β = (3p-7)/2 con β = (3-p)/2 ∈ [0, ¾]. Correcto.
  |∇W|^{-1/4} <= M^{(p-1)/2-1/4}|∇W|^{-(p-1)/2}, exponente en [0, ¾]. Correcto.
- Nada se rompe para n >= 3. Chequeo de plausibilidad con la solución radial de -Δ_pW = 1
  (|∇W| ~ r^{1/(p-1)}): el peso de (eq:hess) es integrable sii β < 2-p+n(p-1), y β < 1 lo implica para todo
  n >= 1; ∫|∇W|^{-(p-1)/2} ~ ∫ r^{-1/2} converge en toda dimensión.

### 5. Prueba de Theorem thm:box — CORRECTA
- **Paso 0.** |A| >= c_E Π_{l∈I}(π/b_l) Π_{l∉I}(2θ/b_l) >= c_E(2θ/b_max)^n (π >= 2θ pues θ <= 1). Factorización
  con 𝔤_l, 𝔥_l: correcta (sin β_l = 0, cos β_l = ±1 para l ∈ I). |𝔤_l - τ| <= α_l²/6, |𝔤_l' - 1| <= α_l²/2;
  |𝔥_l - 1| + |𝔥_l'| <= 2α_l/|sin β_l| <= πs/θ usando |sin β_l| >= 2θ/b_l; α_l² <= s/θ equivale a
  π² sθ <= b_min², y sθ <= θ²/2 <= b_min²/32. (eq:Eprofile) se sigue con C_4 = C_4(n). Muestreo numérico
  (`checks.py` (c)): err/(s/θ) <= 0.1, 0.6, 0.92, 1.18 para n = 2, 3, 4, 5.
- **Paso 1.** θ_h <= θ_0 = min{1, b_min/4}: sí, θ_h está en el rango del Paso 0. s_h <= θ_h/2 <= ½ <= 1: sí
  (se necesita para σ <= 1 en (eq:inv) y para s^p <= s^{3/2}). V_int ∪ V_face ∪ V_grid = cl(Q).
- **Paso 2.** d_{l_0} < θ_n <= b_min/8 da |cos| >= cos(π/8) > ½; d_l >= θ_{n-1} para l ≠ l_0. Correcto.
- **Paso 3.** |E| >= (3/2)c_0 en B_{2d}(x); |Φ| >= c_0 con signo constante; -Δ_pW = (2d)^p λ*|Φ|^{p-1} por
  (eq:inv) con A = ς = ±1; g_min = (2d)^3(λ_1/2)c_0² (usa 2d <= 1, c_0 <= 1, λ* >= λ_1/2); M = M_0 >= 1;
  M_1 = 2Λ' max{M_0, c_0^{-1}} M_0 (|Φ|^{p-2} <= M_0 si p >= 2, <= c_0^{-1} si p < 2); g es Lipschitz porque
  |Φ| >= c_0. Factor (2d)^{n+1/4}: correcto.
- **Paso 4.** d_l(x) < θ_{h+1} (l ∈ I), >= θ_h (l ∉ I); |x - x̂| < √n θ_{h+1} = s_h/8; x̂ ∈ X_{h,I} ⊂ cl(Q).
  v impar en y_l, l ∈ I, por (R2); s^pλ* <= s^{3/2}Λ' <= μ_m; |∇v - ∇P_I| <= η/(s_h^{m-1}|A|) + C_4 s_h/θ_h
  <= ε_m si η <= (ε_m/2)s_h^{m-1}c_E(2θ_h/b_max)^n. Cambio de variables correcto.
- **Consistencia de las pequeñeces:** η <= min{c_2, c_0/2, min_h (ε_m/2)s_h^{m-1}c_E(2θ_h/b_max)^n}, todo
  función de Q, Λ (y de k <= N, finitos); luego δ_0 = min{δ_η, δ_2,…,δ_n, umbral de (R3)}. Sin circularidad.
- **n = 2:** sólo h = 0; V_grid = entornos de los vértices. Funciona.

### 6. (R1)–(R4) y Lemma lem:C1 aplicado a Φ — CORRECTO
- Numeración: en `articulo.tex` los teoremas se numeran por sección con contador común; thm:expansion es
  1.4, lem:reflection es 2.1 y lem:gradient es 2.2 (no hay otro entorno numerado antes en la Sección 2).
- (R1): es literalmente el "In particular" de [FBS] Lemma 2.1 con T = Q', j = (i_1..i_n), f = 0.
- (R2): de la prueba de [FBS] Lemma 2.1, U(x) = ε_m u(g_m^{-1}x): en cada coordenada es el plegado
  2b_l-periódico y par, con signo (-1)^{m_l}. La reflexión x_l → 2jb_l - x_l conserva el plegado y cambia la
  paridad de m_l (m_l → 2j-1-m_l). Luego Φ es impar respecto de cada {x_l = jb_l}. Como las caras de Q
  y de sus trasladados son hiperplanos de la malla (a_l = i_l b_l), Φ coincide con la extensión impar de
  Φ|_Q. Correcto.
- (R3): λ_1(2;Q') = π² Σ b_l^{-2} = π² Σ i_l²/a_l² = λ_k; continuidad por (T2) en Q' ([FBS] Thm 1.4 con
  k = 1, m = 1, o Lindqvist). Correcto.
- (R4): φ_p > 0 y Π sin > 0 en Q', ambos extendidos con el mismo patrón de signos ε_m. Luego Φ E >= 0 en
  todo punto, ∫_Q Φ e_k > 0. c_E² |Q| 2^{-n} = 1, así que E|_Q = e_k con ||e_k||_2 = 1.
- lem:C1: (eq:close) requiere par propio normalizado en Q, |λ - λ_k| <= g_k/2, λ_k simple, ∫u e_k >= 0 y
  λ <= Λ' (para (T1) en Q). Φ|_Q cumple todo por (R1), (R3), (R4), y U = Φ por (R2). |f(U)| <= Λ' M_0^{p-1}
  <= Λ' M_0². El límite C^1 se identifica con E_k porque u_i → e_k en H^1_0(Q). Correcto.
- (T1) según [FBS] Lemma 2.2: dice exactamente lo que el borrador usa (p ∈ [3/2,3], 0 <= λ <= Λ,
  ||u||_p = 1 ⇒ ||∇u||_∞ <= M(T,Λ)), en R^n.

### 7. Uso oculto de n = 2 o de hechos no enunciados — NINGUNO SUSTANCIAL
No hay uso de n = 2. Hechos usados sin enunciar, todos estándar: positividad de la primera autofunción;
∇f = 0 c.t.p. en conjuntos de nivel de funciones W^{1,1}; estimaciones interiores de funciones armónicas;
regularidad Hölder de ∇W lejos de Z (ver G1); la convención ||∇e_k||_∞ <= M_0, que se fija dentro de la
prueba de Thm thm:weak(i) (l. 511–512) y se usa en el Paso 3 (ver M3).

### 8. Plausibilidad — CONFIRMADA
- **p = 2:** ∫_{B_{1/4}}|∇w|^{-1/4} para w = P_j + (perturbación armónica impar pequeña), n = 3, 4, j = 2, 3, 4
  (`p2check.py`, cuasi-Monte Carlo): valores finitos y estables (0.110 para y_1y_2 en R^3, que coincide
  con el valor exacto 0.109695; 0.198 para y_1y_2y_3; las perturbaciones cambian el valor en < 3 %).
- **Exponentes:** ∫|∇P_j|^{-γ} converge cerca de 0 sii γ < j/(j-1) (y γ < m/(m-1) en los estratos con m
  coordenadas nulas); γ = 1/4 está muy lejos del umbral. La serie del Paso 3 reproduce esa cuenta: celdas
  ρ^{-i(n-j)} × volumen ρ^{in} × gradiente ρ^{-iγ(j-1)} a_i^{-γ}, razón ρ^{j-γ(j-1)}(8/7)^γ, que con
  γ = 1/4 es <= 0.092. El argumento es holgado.
- **p-armónicas en el cuadrante (Remark rem:box(i)):** resolví por tiro la EDO de las soluciones
  separadas r^k f(θ) con f(0) = f(π/2) = 0 (`quadrant.py`). Validación: ángulo π da k = 1 para todo p; p → ∞
  da k → 4/3 (Aronsson). Resultado: k(1.5) = 2.4574, k(1.9) = 2.0548, k(1.99) = 2.00504, k(2.01) = 1.99504,
  k(2.1) = 1.9540, k(3) = 1.7287; es decir **k(p) = 2 - (p-2)/2 + O((p-2)²)** (confirmado también por un
  cálculo perturbativo a mano: condición de resolubilidad 4k_1 + 2 = 0). La afirmación "la homogeneidad
  no es 2" es correcta. Además (`quadrant2.py`) la solución normalizada dista de xy en C^1(B_1) en
  ~0.25|p-2|, y ρ^{k-2} ∈ [7/8, 9/8] para |p-2| <= 0.1 con ρ = 1/8: coherente con lem:flat y con (eq:ui).
  No verifiqué que el blow-up de Φ en un vértice sea efectivamente esa solución (no se usa en la prueba).

---

## ERRORES (afirmaciones falsas tal como están escritas)

Ninguno en la Sección 7.

## HUECOS (pasos que necesitan una línea más; todos rellenables)

- **G1. lem:DS, párrafo de regularidad (l. 1291–1300).** Se dice que W_i resuelve una ecuación lineal "with
  Hölder continuous coefficients", pero la hipótesis es sólo W ∈ C^1; la continuidad Hölder de ∇W en
  B_1 \ Z no está justificada en el texto. Se rellena de inmediato: tras los cocientes incrementales,
  W_i ∈ W^{1,2}_loc(B_1 \ Z) resuelve una ecuación uniformemente elíptica con coeficientes continuos y
  segundo miembro acotado, luego es Hölder (De Giorgi–Nash) y después C^{1,α} (Schauder); o bien se invoca
  (T3). De hecho la prueba sólo usa W ∈ W^{2,2}_loc(B_1 \ Z) ∩ C^1, no C²: bastaría decir eso.
- **G2. lem:C1 (l. 986–990).** En la negación, k puede depender de i; hay que pasar a una subsucesión con k
  fijo (k <= N). Trivial. Conviene también decir explícitamente que (eq:close) se aplica con λ_k simple y
  λ <= Λ', y que da u_i → e_k en H^1_0(Q), lo que identifica el límite C^1.
- **G3. prop:odd, Paso 0 (l. 1137–1151).** ε_0, μ_0, δ_1 dependen de j (y de n), pero la notación no lo
  muestra, y δ_1 (de lem:flat) convive con δ_2,…,δ_{j-1} (de la inducción). No hay circularidad, pero
  conviene escribir ε_0^{(j)}, μ_0^{(j)}, δ_*^{(j)} o decir "for this j". Sólo redacción.

No hay ningún hueco que afecte a la validez.

## PUNTOS MENORES

- **M1. Remark rem:box(i) (l. 1522–1524), impreciso.** "For p ≠ 2 one cannot expect the exponent 1" es
  cierto sólo en un sentido bilateral. Como k(p) < 2 para p > 2, allí |∇Φ| ~ dist^{k-1} con k-1 < 1, y la
  cota inferior con exponente 1 sí es esperable; lo que falla es la cota superior. Es para p < 2
  (k > 2) cuando la cota inferior necesita exponente > 1. Sugerencia: "the expected behaviour is
  dist^{k(p)-1} with k(p) = 2 - (p-2)/2 + O((p-2)²), so the exponent 1 is not attained for p ≠ 2; a lower
  bound with exponent 1 can hold only for p >= 2".
- **M2. l. 1030.** La cota j(j-1)^{1-j} es válida; el supremo exacto de |∇P_j|² en B_1 es j^{2-j}. Sin
  consecuencias.
- **M3. Paso 3 de la prueba (l. 1456).** "recall |∇E| <= M_0" remite a una convención hecha en l. 511–512
  dentro de otra prueba; conviene repetirla en la Sección 7 (o usar la cota explícita c_E π/b_min).
- **M4. Enunciado de prop:odd y de lem:flat.** Falta decir p ∈ [3/2, 3] (está implícito en la definición de
  la clase).
- **M5. l. 1134.** Sólo se usa D ⊂ B_1; la inclusión D ⊂ B_{3/4} es cierta pero innecesaria.
- **M6. Paso 2 (l. 1446–1451).** Se usa |cos(π x_{l_0}/b_{l_0})| >= ½ sin decirlo (vale: d_{l_0} < b_{l_0}/8).
- **M7. (T3) (l. 311–315).** Tal como está enunciado, β no depende de M. No lo comprobé (se pidió tomar (T3)
  como dado); en la Sección 7 se aplica con M fijo, así que es irrelevante para thm:box.

## Scripts (todos en `scripts/cajas/`)

- `checks.py`: sup de |∇P_j|; (eq:inv) por diferencias finitas con A de ambos signos; (eq:Eprofile) y la
  cota inferior de |A| por muestreo aleatorio.
- `oddstep.py`: muestreo del análisis de casos del Paso 1 de prop:odd y de la serie del Paso 3.
- `p2check.py`: integrales de |∇w|^{-1/4} en B_{1/4} para perfiles armónicos impares (p = 2).
- `quadrant.py`, `quadrant2.py`: exponente de homogeneidad k(p) en el cuadrante y cercanía C^1 a xy.

Entorno: python3 con numpy 2.5.3 y scipy 1.18.1; sympy y mpmath no están instalados (no se instaló nada).
