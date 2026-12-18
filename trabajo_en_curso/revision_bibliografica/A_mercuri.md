# Informe A — Auditoría de constantes de los preprints de C. Mercuri (2026)

Revisor A. Fecha: 18-12-2026.

Fuentes leídas completas (texto + verificación visual de las fórmulas con barras de conjugación en el PDF):

- **[M-I]** C. Mercuri, *Unique continuation, nonexistence and bubbling for the critical p-Laplace equation in the plane*, arXiv:2609.34204**v2** (25-10-2026), 30 pp. Rango 1 < p < 2.
- **[M-II]** C. Mercuri, *Unique continuation, nonexistence and bubbling for the critical p-Laplace equation II: the degenerate elliptic case and higher dimensions*, arXiv:2611.06694**v1** (4-11-2026), 25 pp. Todo p > 1.

Niveles de evidencia: **[LEÍDO]** (leí el texto; doy sección/ecuación), **[RESUMEN]** (abstract/snippet), **[MEMORIA]** (lo recuerdo, no lo abrí). Agrego dos etiquetas propias para no mezclar: **[INFERENCIA]** (no lo dice el paper; lo deduzco leyendo su demostración) e **[IDEA]** (propuesta mía, NO verificada línea por línea).

Aviso de notación: en los preprints K es la constante de distorsión cuasiconforme; en el borrador nuestro K = 4e²(1+M_0)² es otra cosa. Acá K es siempre la de Mercuri. τ := max{1, p−1}.

---

## 0. Conclusiones en una página

1. **Los preprints son puramente cualitativos**: ningún enunciado da constantes uniformes en p ni en la solución. Pero la demostración tiene una estructura muy favorable: **todo es cuantitativo y uniforme cuando p → 2, salvo un único paso**: el factor holomorfo G de la representación R = e^σ (G∘χ) ("los ceros de una función holomorfa son aislados"; cotas c_1 ≤ |Θ| ≤ c_2, radio σ del disco, entero n). [INFERENCIA]
2. Para autofunciones, f = λ|s|^{p−2}s tiene C_M = λ, así que **las cotas de todos los coeficientes (µ, ν, α, β, a, b, A, B), el radio R_0 de la ecuación de Riccati y |v| ≤ 1 dependen solo de (p, Λ) y son uniformes en p ∈ [3/2, 3]; ni siquiera dependen de ||u||_{C^1}** (homogeneidad). K = max{p−1, 1/(p−1)} → 1, k = |p−2|/p → 0. [LEÍDO las fórmulas; INFERENCIA la uniformidad]
3. El paso no cuantitativo **se puede cerrar** en nuestra situación (u_j → e en C^1, e = xy g) con el principio del argumento: R_j tiene número de vueltas 1 sobre un círculo fijo, luego G_j tiene **exactamente un cero simple** (n = 1 forzado) y el factor no nulo queda acotado por arriba y por abajo por el principio del máximo. Resultado: |R_j(z)| ≥ c |z − ẑ_j|^{K_j} en un disco fijo, con c uniforme. En el **caso (a)** (ẑ_j ∈ Σ_0) la Sección 4 de [M-II] da entonces |∇u_j|^{τ} ≥ c|z − z_0|^{K} con c, r_0 uniformes; para p ≥ 2 esto es |∇u_j| ≥ c|z − z_0| (K/τ = 1). [INFERENCIA; pasos listados en §4]
4. Versión cuantitativa del principio de similitud: existe y es estándar. Enunciados exactos en Davey–Kenig–Wang 2017 (Lema 4.8/Cor. 4.9: e^{−C(‖A‖_∞+‖B‖_∞)} ≤ |g| ≤ e^{C(…)}), Kenig–Silvestre–Wang 2015, Alessandrini 2012 (Teor. 3.1, con Hölder de s, χ, χ^{-1}), Guo–Kar 2016 (Teor. 3.1, p-Laplaciano). La cota de σ sale del **mismo** Lema 3.2 de [M-I]. [LEÍDO]
5. **Caso (b)**: los preprints no dicen nada útil sobre puntos críticos a nivel no nulo (solo: "es fácil construir ejemplos, incluso con p = 2, donde no son aislados", [M-II] p. 6). Pero R sigue dando información: la cota |R_j| ≥ c|z − ẑ_j|^K vale igual, y el conjunto "malo" donde |v||ũ| domina a |R| está contenido en {|∇u| ≤ C|u|}, que es exactamente el régimen de Damascelli–Sciunzi (lado derecho con signo que domina al gradiente). [INFERENCIA]
6. **p < 2, término |u|^{−γ}**: el orden finito de anulación (Teor. I(ii)) NO da nada sobre |{|u| < δ}|. Pero hay un argumento elemental: testeando la ecuación con u(u²+ε²)^{−β/2} sale ∫_Q |∇u|^p |u|^{−β} ≤ λ(1−β)^{-1} ∫|u|^{p−β} (uniforme, toda dimensión), y por Hölder **la parte |u|^{−γ} de (N) se sigue de la parte del gradiente** (con κ más grande). [IDEA, verificación de 5 líneas en §6]
7. **Esquema propuesto para (N) en el plano** (§9): (N) ⇐ (i) estimación de subnivel uniforme para R (Mercuri + Bers–Nirenberg cuantitativo + lema de Cartan) + (ii) una estimación tipo Damascelli–Sciunzi con peso, ∫|u|^p |∇u|^{−β} ≤ C, que sale de la estimación del Hessiano con peso de DS04 si ésta es uniforme en p. La suma diádica converge para un γ fijo > 0. [IDEA, no verificada]
8. No hay versiones nuevas de los preprints ni trabajos posteriores que los citen o los hagan cuantitativos (búsqueda al 18-12-2026). **No encontré nada publicado que resuelva (N) ni el problema local.**

---

## 1. Enunciados exactos (pregunta 1)

### 1.1 [M-I], 1 < p < 2, ecuación −Δ_p u = f(u)

**Theorem A (Unique continuation)** [LEÍDO, §1.1]. *Let 1 < p < 2, let Ω ⊂ R² be open and connected, let f: R → R be continuous with |f(s)| ≤ C_M |s|^{p−1} for |s| ≤ M (2), for every M > 0, and let u ∈ C^{1,α}_loc(Ω) be a weak solution of (1). (i) If u vanishes on a nonempty open subset of Ω, then u ≡ 0 in Ω. (ii) If u ≢ 0, then for every z_0 ∈ Ω there are m ≥ 0 and c, ρ_0 > 0 with ∫_{B_ρ(z_0)} |u|^p dx ≥ c ρ^m for 0 < ρ < ρ_0 (3), so that u vanishes to a finite order at each of its zeros. In particular, a solution which vanishes to infinite order at one point, in the sense that the integral in (3) is O(ρ^j) as ρ → 0 for every j ∈ N, vanishes identically.*

- **Corollary** (autofunciones): para −Δ_p u = λ|u|^{p−2}u, 1 < p < 2, vale (i) y (ii). Cubre soluciones que cambian de signo.
- **Remark 1.1**: la prueba se adapta a −Δ_p u = f(x,u,∇u) con |f| ≤ C_M(|s|^{p−1} + |ξ|^{p−1}) (hecho en [M-II]).
- En la prueba (§5, Step 4): m = 2 si u(z_0) ≠ 0; m = p+2 si u(z_0) = 0 ≠ ∇u(z_0); **m = nKp + p + 2 = np/(p−1) + p + 2** si z_0 ∈ Σ_0. La constante c "depending on m and on the previous constants" (no cuantificada).

**Sistema de primer orden** [LEÍDO, §3, (15)–(19)]. Con h = ∂_z u, g = a_ij ∂_ij u = −f(u)|∇u|^{2−p} (a_ij = δ_ij + (p−2)e_i e_j):
- (15) |a_ij ∂_ij u| ≤ C_E(|u| + |∇u|) c.t.p. en E (por Young; C_E = C_M con M = max_E |u|).
- (16) ∂_z̄ h = µ ∂_z h + ν \overline{∂_z h} + αh + βu.
- (17) µ = ((2−p)/(2p)) h̄/h, ν = ((2−p)/(2p)) h/h̄ fuera de Z; 0 en Z; |µ|+|ν| ≤ k = (2−p)/p < 1.
- (18) α = g h̄/(2p(u²+|h|²)), β = g u/(2p(u²+|h|²)) fuera de Σ_0; 0 en Σ_0.
- (19) |α| + |β| ≤ √5 C_E / p en E.
- Regularidad usada: u ∈ W^{2,2}_loc (Tolksdorf 1984 + ∇u acotado), D²u = 0 c.t.p. en Z (Stampacchia). Solo cualitativa.

**Lemma 3.2 (Solvability of the Beltrami equation on a disk)** [LEÍDO]. *Let 0 ≤ k < 1. There are q > 2 and C_0 > 0, depending only on k, with the following property. Let B_R ⊂ C be a disk, µ, ν measurable on B_R with |µ|+|ν| ≤ k, Lv = ∂_z̄ v − µ∂_z v − ν \overline{∂_z v}. Then for every ψ ∈ L^∞(B_R) the equation Lv = ψ has a solution v ∈ W^{1,q}(B_R) ∩ C(B̄_R), which depends real-linearly on ψ and satisfies ‖v‖_{L^∞(B_R)} ≤ C_0 R ‖ψ‖_{L^∞(B_R)} (20).* En la prueba: v = Cω (transformada de Cauchy), ω − µBω − ν\overline{Bω} = ψ, q tal que k‖B‖_q < 1, ‖ω‖_q ≤ (1 − k‖B‖_q)^{-1}(πR²)^{1/q}‖ψ‖_∞ (23), **C_0 = π^{1/q} c(q) (1 − k‖B‖_q)^{-1}** con c(q) explícita (24).

**Lemma 3.3 (Cancelling βu via a fixed point of L^{-1}Q)** [LEÍDO]. *… For every z_0 ∈ Ω there exists R_0 > 0 such that, for every 0 < R ≤ R_0, writing B_R = B_R(z_0), there exists v ∈ W^{1,q}(B_R) ∩ C(B̄_R), with |v| ≤ 1, such that R = h − vu solves ∂_z̄ R = µ∂_z R + ν\overline{∂_z R} + A R + B R̄ a.e. in B_R, A = α + µv, B = ν v̄ − v (25), with A and B bounded on B_R. Moreover R ∈ W^{1,2}(B_R) ∩ L^∞(B_R) (26), and if u(z_0) = 0 and u ≢ 0 on every disk B_r(z_0), then R ≢ 0 in B_r(z_0) for every 0 < r ≤ R.*
- Riccati (28): **Lv = Q(v), Q(v) = β + αv − |v|² + µv² + ν v̄²**. Punto fijo de v ↦ L^{-1}Q(v) en la bola unidad X de L^∞(B_R); "Q is bounded and Lipschitz, with constants depending only on Λ" (Λ = cota de |α|+|β|). Contracción "once R is small enough".
- Step 3: R ≡ 0 en B_r(z_0) ⇒ |∇u| ≤ 2|u| ⇒ (Gronwall en rayos desde z_0, u(z_0) = 0) u ≡ 0.

**Lemma 4.1 (Representation of R and isolatedness of its zeros)** [LEÍDO]. *Let u, v, R = h − vu, B_R = B_R(z_0) be as in Lemma 3.3, k = (2−p)/p, K = (1+k)/(1−k). Then there are a K-quasiconformal homeomorphism χ of C onto C and a continuous function F on χ(B_R) such that R = F∘χ in B_R (29). If moreover u(z_0) = 0 and u ≢ 0 on every disk B_r(z_0), then near each zero ζ_1 of F it holds that F(ζ) = (ζ − ζ_1)^n Θ(ζ), for some integer n ≥ 1 and some continuous Θ which does not vanish; in particular, the zeros of F are isolated, as well as those of R in B_R.* En la prueba: R = e^σ (G∘χ), "σ continuous on B̄_R, G holomorphic on χ(B_R), χ the normalized solution of the associated Beltrami equation [Bojarski (3.5), p. 464], whose coefficient is extended by 0 outside B_R"; F = e^{σ∘χ^{-1}} G; Θ = e^{σ∘χ^{-1}} g con G = (ζ−ζ_1)^n g. Acá K = 1/(p−1).

**Lemma 4.2 (Hölder distortion)** [LEÍDO]. *Let χ be a K-quasiconformal homeomorphism of C onto C. Then for every R > 0 there is c > 0 such that |χ(z) − χ(z′)| ≥ c|z − z′|^K for every z, z′ ∈ B_R(0) (30).* (Mori vía Lehto–Virtanen Teor. 4.3; **c depende de χ tal como está enunciado**.)

**Corollary 4.3** [LEÍDO; agregado en v2]. *Let u ≢ 0 be a solution as in Theorem A. Then Σ_0 = Z ∩ {u = 0} consists of isolated points.* (aislados dentro de Σ_0; no dice aislados en Z.)

### 1.2 [M-II], todo p > 1, ecuación −Δ_p u = f(x,u,∇u)

**Theorem I (Unique continuation in the plane)** [LEÍDO, §1]. *Let p > 1, let Ω ⊂ R² be open and connected, let f = f(x,s,ξ) be measurable in x, continuous in (s,ξ), and such that, for every M > 0, |f(x,s,ξ)| ≤ C_M(|s|^{p−1} + |ξ|^{p−1}) for a.e. x ∈ Ω, |s| ≤ M, |ξ| ≤ M (2), and let u ∈ C^{1,α}_loc(Ω) be a weak solution of (1). (i) If u vanishes on a nonempty open subset of Ω, then u ≡ 0 in Ω. (ii) If u ≢ 0, then for every z_0 ∈ Ω there are m ≥ 0 and c, ρ_0 > 0 with ∫_{B_ρ(z_0)}|u|^p dx ≥ cρ^m for 0 < ρ < ρ_0 (3) […]. (iii) If u ≢ 0, then every point z_0 of Σ_0 = Z ∩ {u = 0} is an isolated point of Z, and the index of ∇u at z_0 is −n, for some integer n ≥ 1.*
- Aplicación explícita a autofunciones (p. 7): para todo p > 1, una solución u ≢ 0 de −Δ_p u = λ|u|^{p−2}u en un dominio plano "has a nodal set with empty interior, has a finite order of vanishing at each of its zeros, and its critical points on the nodal set are isolated in the critical set, each of index −n for some integer n ≥ 1".
- Para p ≥ 2: m = np + p + 2 en z_0 ∈ Σ_0 (§3).

**Lemma 2.1 (Regularity of the stress field)** [LEÍDO; **vale para todo N ≥ 2**]. *Let p > 1 and u a solution of (1). Then F = |∇u|^{p−2}∇u ∈ W^{1,2}_loc(Ω), div F = −g a.e. (4), and ∂_i F = 0 (i = 1..N) and g = 0 a.e. on Z (5).* (g = f(x,u,∇u); usa Cianchi–Maz'ya 2018 Teor. 2.1 + Stampacchia.)
> Observación útil para nosotros [INFERENCIA inmediata de (5)]: para una autofunción, g = λ|u|^{p−2}u = 0 c.t.p. en Z, luego **|Z ∩ {u ≠ 0}| = 0 en toda dimensión N ≥ 2 y todo p > 1**. En el plano además Σ_0 es discreto (Teor. I(iii)) ⇒ |{∇u = 0}| = 0 y |{u = 0}| = 0: la versión cualitativa de (N). En N ≥ 3 queda abierto solo |Σ_0| = 0.

**Proposition 2.2 (The Beltrami-type system)** [LEÍDO, verificado en el PDF]. N = 2, p ≥ 2. h_p = |h|^{p−2}h = 2^{1−p}(F_1 − iF_2), u_p = |u|^{p−2}u, |h_p| = 2^{1−p}|∇u|^{p−1} (6). Fuera de Σ_0:
(a,b) = (∂_z u_p/(|h_p|²+u_p²)) (h̄_p, u_p), (α,β) = −(g/(2^p(|h_p|²+u_p²))) (h̄_p, u_p) (7); fuera de Z: µ = −((p−2)/(2p)) h̄_p/h_p, ν = ((p−2)/(2p)) h_p/h̄_p (8); ceros en Σ_0, resp. Z. Entonces h_p ∈ W^{1,2}_loc ∩ C, u_p ∈ C^1 y c.t.p.
 ∂_z̄ h_p − µ ∂_z h_p − ν \overline{∂_z h_p} = α h_p + β u_p, ∂_z u_p = a h_p + b u_p (9),
con **|µ|+|ν| ≤ k = (p−2)/p, |a|+|b| ≤ 2(p−1) en Ω, |α|+|β| ≤ C_E en todo E ⊂⊂ Ω** (10), "where C_E is the constant of (2) relative to M = max{1, max_Ē(|u|+|∇u|)}". Claves: |∂_z u_p| ≤ (p−2)|u_p| + |h_p| (11); |g| ≤ C_E(|u_p| + 2^{p−1}|h_p|) (12).

**Lemma 2.3 (Reduction to a homogeneous system for R)** [LEÍDO, verificado en el PDF]. *Let u be a solution of (1) and z_0 ∈ Ω. There is R_0 > 0 such that, for 0 < R ≤ R_0 and B_R = B_R(z_0), the modified stress field R = h_p − v u_p satisfies ∂_z̄ R = µ ∂_z R + ν \overline{∂_z R} + A R + B R̄ a.e. in B_R (16), for some v ∈ W^{1,q}(B_R) ∩ C(B̄_R), q > 2, with |v| ≤ 1, where A = α + µ a v, B = ā(ν v̄ − v) are bounded on B_R. Moreover, R ∈ W^{1,2}(B_R) ∩ C(B̄_R) and, if u(z_0) = 0 and z_0 is not an interior point of {u = 0}, R does not vanish identically on any disc B_r(z_0), 0 < r ≤ R.*
- Riccati (15): **Lv = Q(v), Q(v) = β + αv + (µb − b̄)v + ν b̄ v̄ + µ a v² + ν ā v̄² − ā|v|²**.
- Prueba: "‖Q(v)‖_∞ ≤ M_Q, ‖Q(v) − Q(w)‖_∞ ≤ L_Q‖v − w‖_∞ (v,w ∈ X), with M_Q, L_Q depending only on p and C_E, while the right inverse of L satisfies, for some q > 2, ‖L^{-1}φ‖_∞ ≤ C_0 R‖φ‖_∞"; contracción si **C_0 R max{M_Q, L_Q} < 1**.

**Lemma 2.4 (Representation of R)** [LEÍDO]. *Let z_0, B_R, v, R = h_p − v u_p be as in Lemma 2.3, and K = p − 1. Then there are a K-quasiconformal homeomorphism χ of C onto C and a continuous function F on χ(B_R) such that R = F∘χ in B_R. If moreover u(z_0) = 0 and z_0 is not an interior point of {u = 0}, then near each zero ζ_1 of F it holds that F(ζ) = (ζ − ζ_1)^n Θ(ζ), for some integer n ≥ 1 and a nonvanishing continuous function Θ; in particular, the zeros of R in B_R are isolated.* Texto previo: "By the representation theorem of Bers and Nirenberg, see Bojarski [4, Theorem 4.4], every solution of (16), with |µ|+|ν| ≤ k < 1 and A, B bounded, is of the form R = F∘χ, where F is a holomorphic function times a continuous nonvanishing one, and χ is a quasiconformal homeomorphism with distortion constant K = (1+k)/(1−k) = p−1."

**Sección 4 (ambos rangos a la vez)** [LEÍDO]. (h̃, ũ) = (h, u) si 1 < p < 2, (h_p, u_p) si p ≥ 2; R = h̃ − vũ; K = max{p−1, 1/(p−1)}; R = F∘χ, F(ζ) = (ζ−ζ_0)^n Θ(ζ), "c_1 ≤ |Θ| ≤ c_2 on a disc B_σ(ζ_0) ⊂ χ(B_R(z_0)), for some constants 0 < c_1 ≤ c_2". Para r con B̄_r(z_0) ⊂ χ^{-1}(B_σ(ζ_0)) (18): S(r) = max_{B̄_r(z_0)}|R|, m(r) = min_{∂B_r(z_0)}|R|.
- Mori circular [AIM (3.45)]: χ manda ∂B_r(z_0) a un anillo centrado en ζ_0 de razón de radios ≤ C_K, "a constant depending only on K". ⇒ **S(r) ≤ C_* m(r), C_* = (c_2/c_1) C_K^n** (19).
- **Lemma 4.1 (Smallness of ũ)**: *For every r > 0 satisfying (18), max_{B̄_r(z_0)}|ũ| ≤ ε(r) S(r), where ε(r) = (2r e^{2r})^τ and τ = max{1, p−1}* (20). (Gronwall en rayos: |∇u| ≤ 2S(r)^{1/τ} + 2|u|.)
- Conclusión: en ∂B_r(z_0), |h̃ − R| = |v||ũ| ≤ ε(r)C_*|R|; si ε(r)C_* < 1, h̃ ≠ 0 y Ind_{h̃∘γ_r}(0) = Ind_{R∘γ_r}(0) = n; ind_{z_0}(∇u) = −n.

---

## 2. Auditoría de constantes (pregunta 2)

"Uniforme" = acotada para p ∈ [3/2, 3] (en particular p → 2 por ambos lados), autofunciones con λ ≤ Λ. Columna "¿quién lo dice?": P = lo afirma el paper; I = inferencia mía de la demostración.

| Constante | Dónde | Depende de | ¿Uniforme p→2? | ¿Quién? |
|---|---|---|---|---|
| k = \|p−2\|/p | (17) M-I; (10) M-II | p | sí, k → 0; k ≤ 1/3 en [3/2,3] | P (fórmula) |
| K = max{p−1, 1/(p−1)} | Lema 4.1 M-I; 2.4 M-II; §4 | p | sí, K → 1; K ≤ 2 en [3/2,3] | P (fórmula) |
| C_E | (2), (15), (10) | f, y M = max_E(\|u\|+\|∇u\|) | **para f = λ\|s\|^{p−2}s: C_M = λ para todo M** ⇒ C_E ≤ Λ, independiente de u | P da la dependencia; I el caso autofunción (M-I lo nota: "(2) holds with equality") |
| \|α\|+\|β\| | (19): ≤ √5 C_E/p (p<2); (10): ≤ C_E (p≥2) | p, C_E | sí | P |
| \|a\|+\|b\| (solo p ≥ 2) | (10): ≤ 2(p−1) | p | sí (≤ 4), **pero no tiende a 0** | P |
| q, C_0 | Lema 3.2 M-I | "only on k" | sí: fijar q con k_max‖B‖_q < 1 (p. ej. q = 5/2 si k ≤ 1/3, usando ‖B‖_q ≤ 1.575(q−1) [MEMORIA, Bañuelos–Janakiraman]); C_0 = π^{1/q}c(q)(1−k‖B‖_q)^{-1} es creciente en k | P: "depending only on k"; I: monotonía/uniformidad |
| M_Q, L_Q | Lema 3.3 M-I; 2.3 M-II | p<2: Λ′ = √5C_E/p y k (M_Q ≤ Λ′+1+k, L_Q ≤ Λ′+2(1+k)); p≥2: "only on p and C_E" (M_Q ≤ C_E + 2(1+k)(p−1), L_Q ≤ C_E + 4(1+k)(p−1)) | sí | P la dependencia; I las cotas explícitas |
| **R_0** | Lema 3.3 / 2.3 | C_0 R_0 max{M_Q, L_Q} < 1 y B̄_{R_0}(z_0) ⊂ Ω | **sí**: R_0 ≥ 1/(2C_0 max{M_Q,L_Q}) =: R_0(Λ) (tras la reflexión impar Ω = R²) | I (el paper solo dice "there is R_0 > 0") |
| v | íd. | \|v\| ≤ 1; más aún ‖v‖_∞ ≤ C_0 R M_Q (chico si R chico); ‖∂_z̄ v‖_q ≤ C R^{2/q} M_Q ⇒ v Hölder C^{1−2/q} uniforme | sí | P: \|v\| ≤ 1; I: el resto |
| A, B | (25) M-I: A = α+µv, B = νv̄ − v; (16) M-II: A = α+µav, B = ā(νv̄−v) | \|A\| ≤ \|α\| + k\|a\|, \|B\| ≤ (1+k)\|a\|\|v\| (a ≡ 1 si p<2) | sí | P: "bounded"; I: cotas |
| χ | Bojarski (3.5), solución normalizada, coef. extendido por 0 | coeficiente de Beltrami medible \|µ̃\| ≤ k (depende de la solución), pero las cotas de distorsión solo de K | sí: χ_j → id uniformemente si k_j → 0 [MEMORIA, estándar] | P: K-cuasiconforme; I/MEMORIA: uniformidad |
| c de Hölder (Lema 4.2 M-I) | \|χ(z)−χ(z′)\| ≥ c\|z−z′\|^K | **tal como está enunciado, de χ y R** | uniformizable: con la normalización de Bers–Nirenberg χ: B_1 → B_1, χ(0) = 0, Mori da 16^{−K}\|z−z′\|^K ≤ \|χ(z)−χ(z′)\| ≤ 16\|z−z′\|^{1/K} [MEMORIA]; cf. Alessandrini–Rondi–Rosset–Vessella 2009, Teor. 3.3: "C_1 and β depend upon k only" [LEÍDO] | I |
| C_K (distorsión circular) | §4 M-II, AIM (3.45) | "only on K" | sí (→ 1) | P |
| σ (exponente de e^σ) | prueba del Lema 4.1 M-I | el paper solo dice "σ continuous on B̄_R" | **sí, con cota explícita**: \|σ\| ≤ C_0 R(‖A‖_∞+‖B‖_∞) y σ ∈ W^{1,q} ⇒ Hölder (ver §3) | **I**; el paper NO da cotas |
| **n** | Lema 4.1 M-I / 2.4 M-II | multiplicidad del cero de G en ζ_0: **depende de la solución** | no controlado en el paper; forzado a 1 por el principio del argumento en nuestra situación (§4) | P: "some integer n ≥ 1"; I |
| **c_1, c_2, σ(radio)** | §4 M-II; Step 2 de §5 M-I | cotas de Θ = e^{σ∘χ^{-1}} g en B_σ(ζ_0); g = G/(ζ−ζ_0)^n holomorfa no nula: **dependen de la solución** (distancia al próximo cero de G, tamaño de G) | **NO cuantitativo en el paper**; uniformizable (§4) | P: "for some constants"; I |
| C_* = (c_2/c_1)C_K^n | (19) M-II | lo anterior | hereda | P (fórmula) |
| ε(r) = (2re^{2r})^τ | (20) M-II | r, τ = max{1,p−1} | **sí, explícita** | P |
| m, c, ρ_0 de Teor. A/I (ii) | §5 M-I; §3 M-II | n, K, c_1, constante de Caccioppoli C(p, C_E) | heredan de c_1, n | P: "m = m(u, z_0)" |
| Caccioppoli (17)/(32) | C = C(p, C_E) | p, C_E | sí | P |

Resumen: **la única fuente de no-uniformidad es el factor holomorfo** (n, c_1, c_2, radio σ). Todo lo demás es uniforme y casi explícito. Las regularidades usadas (W^{2,2} para p<2; F ∈ W^{1,2} de Cianchi–Maz'ya para p≥2) entran solo cualitativamente (para que el sistema valga c.t.p. y R sea "solución generalizada"); sus normas no aparecen en ninguna constante. [INFERENCIA]

---

## 3. La representación de Bers–Nirenberg/Bojarski (pregunta 3)

### 3.1 Cómo la cita Mercuri [LEÍDO]
- [M-I] Introducción: "the representation theorem of Bers and Nirenberg [7, p. 116] (see also Bojarski [8, Theorem 4.4, p. 477]): R = F∘χ, with χ a quasiconformal homeomorphism of the plane and F a holomorphic function times a nonvanishing continuous factor."
- [M-I] §4: "R = e^σ (G∘χ), with σ continuous, G holomorphic and χ a homeomorphism"; remite a Bojarski p. 478 y Bers–John–Schechter §§6.3–6.4. Hipótesis verificadas: |µ|+|ν| ≤ k < 1, A, B ∈ L^s para todo s, R ∈ W^{1,2} ∩ L^∞ "generalized solution in the sense of Bojarski".
- Astala–Iwaniec–Martin se cita solo para la definición de K-cuasiconforme (p. 24) y la distorsión circular (3.45); **no** para la representación.
- **Mercuri nunca afirma que σ sea acotada/Hölder en términos de ‖A‖_∞, ‖B‖_∞, k.** Solo "continuous".
- No pude abrir Bojarski 1957 (el host de la traducción, www.math.jyu.fi, está bloqueado) ni Bers–Nirenberg 1955. Nota: Alessandrini 2012 cita "Bojarski [11, Theorem 4.3]" y Davey–Kenig–Wang "Lemmas 4.1, 4.3 [1]" para lo mismo; Mercuri cita "Theorem 4.4". Conviene que un humano confirme la numeración.

### 3.2 ¿Θ = exp(s) con s acotada/Hölder? Sí, es estándar [INFERENCIA + LEÍDO en terceros]
Prueba estándar (es literalmente la de DKW Lema 4.8): dado w solución de ∂_z̄ w = µ∂_z w + ν\overline{∂_z w} + Aw + Bw̄, poner µ̃ = µ + ν \overline{∂_z w}/∂_z w, Ã = A + B w̄/w (|µ̃| ≤ k, |Ã| ≤ |A|+|B|); resolver L̃σ := ∂_z̄ σ − µ̃ ∂_z σ = Ã con σ = Cω, ω − µ̃Bω = Ã; entonces Φ = w e^{−σ} cumple ∂_z̄ Φ = µ̃ ∂_z Φ y por Stoilow Φ = G∘χ. La cota es **la del Lema 3.2 de [M-I]** aplicada a L̃: 

 ‖σ‖_{L^∞(B_R)} ≤ C_0(k) R (‖A‖_∞ + ‖B‖_∞), ‖∂σ‖_{L^q(B_R)} ≤ C(k) R^{2/q}(‖A‖_∞+‖B‖_∞).

Luego Θ = e^{σ∘χ^{-1}}·g con e^{−S} ≤ |e^σ| ≤ e^{S}, S = C_0 R(‖A‖_∞+‖B‖_∞), y g holomorfa no nula: **la parte exponencial es cuantitativa; la parte g no** (salvo información adicional sobre los ceros de G).

### 3.3 Versiones cuantitativas en la literatura (enunciados exactos)

1. **C. Kenig, L. Silvestre, J.-N. Wang, *On Landis' conjecture in the plane*, Comm. PDE 40 (2015) 766–789, DOI 10.1080/03605302.2014.978015; arXiv:1404.2496.** [LEÍDO §2] Para ∂̄u = V u en B_2, ‖V‖_∞ ≤ M: "any solution can be written as u = exp(w) f, w(z) = −(1/π)∫_{B_2} V(ζ)/(ζ−z) dζ, |w(z)| ≤ C‖V‖_{L^∞(B_2)} ≤ CM", f holomorfa; luego Hadamard de tres círculos ⇒ ‖u‖_{L^∞(B_r)} ≥ r^{CM} (2.3). Caso µ = ν = 0 (p = 2). Constantes: absolutas. Aporta: el modelo exacto de "similitud + tres círculos" con constantes. No trata p ≠ 2 ni potencias negativas.

2. **B. Davey, C. Kenig, J.-N. Wang, *The Landis conjecture for variable coefficient second-order elliptic PDEs*, Trans. AMS 369 (2017) 8209–8237, DOI 10.1090/tran/7073; arXiv:1510.04762.** [LEÍDO §4.4]
 **Lemma 4.8 (see Lemmas 4.1, 4.3 [Bojarski]).** *Let w be a generalized solution (possibly admitting isolated singularities) to ∂̄w + q_1(z)∂w + q_2(z)\overline{∂w} = A(z)w + B(z)w̄ in a bounded domain Ω ⊂ R². Assume that |q_1(z)| + |q_2(z)| ≤ α_0 < 1 in Ω, and A, B are bounded functions. Then w(z) is given by w(z) = f(z)e^{Tω(z)} = f(z)e^{φ(z)}, where f is a solution to ∂̄f + q_0(z)∂f = 0 and φ(z) = Tω(z). Here ω solves ω + q_0 Sω = h (4.15) and q_0 is defined by (4.14).*
 **Corollary 4.9.** *[mismas hipótesis] Then w(z) = f(z)g(z), where f is a solution to ∂̄f + q_0∂f = 0 and exp[−C(‖A‖_{L^∞(Ω)} + ‖B‖_{L^∞(Ω)})] ≤ |g(z)| ≤ exp[C(‖A‖_{L^∞(Ω)} + ‖B‖_{L^∞(Ω)})].* ("C depends on Ω"; en la prueba también de α_0 vía p con C_p α_0 < 1.)
 Además prueban un "Hadamard three-quasi-circle theorem" (Teor. 4.5) para soluciones de D̂f = 0. **Es exactamente la forma que necesitamos de la representación, con el coeficiente ν \overline{∂w} incluido.** Uniforme cuando α_0 → 0 [INFERENCIA].

3. **G. Alessandrini, *Strong unique continuation for general elliptic equations in 2D*, J. Math. Anal. Appl. 386 (2012) 669–676, DOI 10.1016/j.jmaa.2011.08.029; arXiv:1004.4527.** [LEÍDO §3]
 **Theorem 3.1.** *[f ∈ W^{1,t}(B_R;C) solución de f_z̄ = µ f_z + ν \overline{f_z} + αf + β f̄ en B_R, |µ|+|ν| ≤ k < 1 (3.7), ‖α‖_{L^t(B_R)} + ‖β‖_{L^t(B_R)} ≤ C (3.8), t > 2.] There exist a k-quasiconformal mapping χ from C onto itself, a holomorphic function F on χ(B_R) and a complex valued Hölder continuous function s on B_R such that f = e^s F(χ) (3.9). Moreover […] |χ(z) − χ(ζ)| ≤ C|z−ζ|^η for any z, ζ ∈ B_R (3.10), |χ^{-1}(z) − χ^{-1}(ζ)| ≤ C|z−ζ|^η for any z, ζ ∈ χ(B_R) (3.11), and |s(z) − s(ζ)| ≤ C|z−ζ|^η for any z, ζ ∈ B_R (3.12), where C and η, 0 < η < 1, only depend on K, κ and q.* Prueba: "This is a celebrated theorem of Bers and Nirenberg [9, page 116], see also Bojarski [11, Theorem 4.3] and the book [10, Section 6.3]." Coeficientes solo en L^t, t > 2 (más general que acotados). El "Concluding Remark" dice que con esta representación se obtienen desigualdades de duplicación y de tres esferas (Alessandrini–Escauriaza; ARRV).
 Es la fuente que usa Mercuri como inspiración para la transformada R (multiplicador positivo construido por contracción en discos chicos).

4. **G. Alessandrini, L. Rondi, E. Rosset, S. Vessella, *The stability for the Cauchy problem for elliptic equations*, Inverse Problems 25 (2009) 123004, DOI 10.1088/0266-5611/25/12/123004; arXiv:0907.2882.** [LEÍDO Teor. 3.3] Caso homogéneo (sin A, B): *f = F∘χ, χ: B_1 → B_1 k-cuasiconforme, χ(0) = 0, |χ(x)−χ(y)| ≤ C_1|x−y|^β, |χ^{-1}(x)−χ^{-1}(y)| ≤ C_1|x−y|^β for any x,y ∈ B_1, where C_1 and β, 0 < β < 1, depend upon k only.* Con esto derivan tres esferas y duplicación (Teor. 3.9 y ss.).

5. **C.-Y. Guo, M. Kar, *Quantitative uniqueness estimates for p-Laplace type equations in the plane*, Nonlinear Anal. 143 (2016) 19–44, DOI 10.1016/j.na.2016.04.015; arXiv:1512.00673v2.** [LEÍDO §§1, 3] Ecuación div(|∇u|^{p−2}∇u) + W·|∇u|^{p−2}∇u = 0, 1 < p < ∞ (**sin término de orden cero**; W localmente Lipschitz, en L^q). Usan F = |G|^{(p−2)/2}G, G = v_x − i v_y (¡potencia (p−2)/2, no el campo de tensiones!).
 **Theorem 3.1.** *F satisface ∂_z̄F = q_1 ∂_z F + q_2 \overline{∂_z F} + q_3 F en B_8 […]. Then F(z) = h(φ(z))e^{ω(z)} in B_8, where φ: B_8 → φ(B_8) is a K-quasiconformal mapping, h: φ(B_8) → R² is holomorphic, and ω(z) = T(g)(z) = −(1/π)∫_{B_8} g(ξ)/(ξ−z) dξ for some g ∈ L^δ(B_8) with δ ∈ [2, min{p_0, q}) […]. Moreover, the quasiconformality coefficient K and the constant p_0 > 2 depending, explicitly, only on p.* Remark 3.2: **k = (p−2)/(p+2) si p ≥ 2, k = (2−p)/(3p−2) si 1 < p ≤ 2**, p_0 = 1 + 1/k. En la prueba del Teor. 3.5: ‖ω‖_{L^∞(B_8)} ≤ c(q,k)‖A‖_{L^q(B_8)} ≤ c(q,k)M.
 **Proposition 3.3** (tres círculos para cuasirregulares): *φ: B_8 → R² K-cuasirregular; para r ∈ (0,1/4) existe θ = E/log(E′/r) ∈ (0,1), E, E′ solo dependientes de K, tal que ‖φ‖_{L^∞(B_1)} ≤ C(r^{-1}‖φ‖_{L²(B_{r/2})})^θ ‖φ‖_{L²(B_7)}^{1−θ}.* (Usa cuasisimetría: C_0^{-1}|x−y|^{1/α} ≤ |f(x)−f(y)| ≤ C_0|x−y|^α, C_0, α solo dependientes de K.)
 **Theorem 3.5.** *Let v ∈ W^{1,p}_loc(B_8) be a real solution of (3.1) [con ‖A‖_{L^q(B_8)} ≤ M, q > max{2,p}]. Assume ‖v‖_{L^∞(B_8)} ≤ C_0 and sup_{B_1}|∇v| ≥ 1. Then ‖v‖_{L^∞(B_r)} ≥ C_0^{C_1} r^{C_2 log C_0} r^{C_3 M} (3.9), where C_1, C_2, C_3 are positive constants depending only on p and q.*
 Constantes: dependen de p solo a través de k(p) → 0; el paper no afirma uniformidad cuando p → 2, pero la prueba la da [INFERENCIA]. Cubre soluciones con cambio de signo. **Qué aporta a (N)**: es el único antecedente cuantitativo para el p-Laplaciano plano; el esqueleto (similitud con ω acotada + tres círculos cuasirregular + Caccioppoli) es el que hay que copiar. **Qué le falta**: no admite término de orden cero (justo lo que agrega la transformada R de Mercuri); da cotas de sup en bolas (orden de anulación), no integrabilidad de potencias negativas ni medida de subniveles.

6. Otros de la línea Landis, vistos solo por abstract [RESUMEN]: Davey–Wang, J. Differential Equations 268 (2020) 977–1042 (arXiv:1709.09042); Davey–Zhu, arXiv:1704.00632 (órdenes de anulación con potenciales singulares en el plano, Carleman L^p–L^q); Logunov–Malinnikova–Nadirashvili–Nazarov, arXiv:2007.07034; Le Balc'h–Souza, arXiv:2401.00441 (Stoilow generalizado + transformada de Cauchy + Carleman para ∂̄). Todos lineales (p = 2).

7. Estimaciones cuantitativas de Jacobianos vía cuasiconformes: **Alessandrini–Nesi, arXiv:0707.0727** [LEÍDO parcialmente §4]: para aplicaciones σ-armónicas, det DU es un peso A_∞ con constantes solo dependientes de la elipticidad (Gehring + distorsión acotada). Es el tipo de enunciado "potencia negativa integrable con constantes uniformes" en el contexto lineal; pertinente como modelo, no aplica directo (necesita inyectividad).

---

## 4. ¿Se puede extraer la cota inferior uniforme? (pregunta 4)

### 4.1 Qué se extrae tal cual de los preprints [LEÍDO + INFERENCIA inmediata]
En z_0 ∈ Σ_0, para r ≤ r_0 con ε(r_0)C_* ≤ 1/2 y (18): sobre ∂B_r(z_0),
 |h̃| ≥ (1 − ε(r)C_*)|R| ≥ ½ c_1 |χ(z) − ζ_0|^n ≥ ½ c_1 c^n |z − z_0|^{nK},
es decir **|∇u|^τ ≥ c′|z − z_0|^{nK} en B_{r_0}(z_0)**, τ = max{1, p−1}. Para p ≥ 2, K = τ = p−1, así que **|∇u| ≥ c″|z − z_0|^n** (sin pérdida de exponente); para p < 2, |∇u| ≥ c″|z − z_0|^{n/(p−1)}. El paper no lo enuncia así (enuncia la versión integral (3) y el índice), pero es exactamente lo que prueba en §4.

### 4.2 Pasos cuantitativos vs. cualitativos

| Paso | Carácter |
|---|---|
| Sistema de Beltrami y cotas de coeficientes | cuantitativo, uniforme |
| Riccati: R_0, v, A, B | cuantitativo, uniforme (R_0 = R_0(Λ)) |
| Regularidad W^{2,2} / F ∈ W^{1,2} | cualitativo, pero no entra en constantes |
| χ: Hölder (Mori), distorsión circular C_K | cuantitativo si se normaliza χ (el Lema 4.2 de M-I, como está, no lo es) |
| e^σ | cuantitativo (no lo dice el paper; §3.2) |
| "R ≢ 0" (Lema 3.3 Step 3 / 2.3) | cualitativo en el enunciado, **pero el Lema 4.1 de M-II es su versión cuantitativa**: sup_{B_r(z_0)}|R| ≥ (sup_{B_r(z_0)}|u| / (2re^{2r}))^τ si u(z_0) = 0 |
| **G holomorfa: n, ceros aislados, c_1 ≤ |Θ| ≤ c_2 en B_σ(ζ_0)** | **cualitativo; único obstáculo** |
| Gronwall ε(r) | cuantitativo, explícito |
| Caccioppoli | cuantitativo |

### 4.3 Cómo hacerlo uniforme para u_j → e = xy g en C^1, p_j → 2 [INFERENCIA; plausible, NO verificado línea por línea]

Sea z_* = 0 el punto nodal crítico de e, R ≤ R_0(Λ) fijo, v_j y R_j = h̃_j − v_j ũ_j en B_R(0) (existen para todo j con las cotas uniformes de §2). No hace falta pasar a subsucesiones:

1. **Comparación con el límite sin controlar v_j.** h_e = ∂_z e = −(i/2) g(0) z + O(|z|²) y |v_j e| ≤ |e| = O(|z|²). Luego existe r_1 = r_1(e) ≤ R/2 con |h_e − t v_j e| ≥ (|g(0)|/4)|z| en B_{r_1}, para todo t ∈ [0,1] y todo j. Además ‖R_j − (h_e − v_j e)‖_{L^∞(B_R)} ≤ ‖h̃_j − h_e‖_∞ + ‖ũ_j − e‖_∞ =: η_j → 0 (convergencia C^1 y | |ξ|^{p−2}ξ − ξ | ≤ C|p−2|).
2. **Principio del argumento ⇒ n = 1.** Para η_j < |g(0)|r_1/8: R_j ≠ 0 en ∂B_{r_1} y su número de vueltas alrededor de 0 es el de h_e, o sea 1. Como R_j = e^{σ_j}(G_j∘χ_j), e^{σ_j} no da vueltas y χ_j es un homeomorfismo que preserva orientación, **G_j tiene exactamente un cero, simple, en χ_j(B_{r_1})**: ζ_j = χ_j(ẑ_j), con |ẑ_j| ≤ 4η_j/|g(0)| → 0. En particular: a lo sumo un punto de Σ_0(u_j) en B_{r_1} (todo punto de Σ_0 es cero de R_j), y si lo hay, n = 1. **Sí: n queda forzado a ser 1**, pero el argumento limpio es este (vueltas de R_j), no la estabilidad del índice de ∇u_j (que necesitaría saber de antemano que no hay otros puntos críticos en un disco de radio uniforme: circular).
3. **Cotas del factor no nulo por el principio del máximo.** g_j(ζ) = G_j(ζ)/(ζ − ζ_j) es holomorfa y no nula en χ_j(B_{r_1}). Sobre la curva χ_j(∂B_{r_1}): |G_j| = |R_j| e^{−Re σ_j} ∈ [(|g(0)|r_1/8)e^{−S}, C e^{S}] y |ζ − ζ_j| ∈ [c(K) r_1^K, C(K) r_1^{1/K}] (Mori bilateral). Principio del máximo para g_j y 1/g_j ⇒ c_1 ≤ |Θ_j| ≤ c_2 en **todo** χ_j(B_{r_1}), con c_1, c_2 uniformes. Ya no hace falta el disco B_σ(ζ_0) del paper.
4. **Conclusión general (casos (a) y (b))**: c|z − ẑ_j|^{K_j} ≤ |R_j(z)| ≤ C|z − ẑ_j|^{1/K_j} en B_{r_1}, con c, C, r_1 independientes de j.
5. **Caso (a)** (ẑ_j = z_0 ∈ Σ_0(u_j); pasa en las esquinas, y cerca de cada pie hay un punto de Σ_0(u_j) sobre el lado, que por el paso 2 es el único cero de R_j): se aplica §4 de [M-II] con C_* = (c_2/c_1)C_K uniforme y ε(r) explícita ⇒ **|∇u_j(z)|^{τ_j} ≥ c|z − z_0|^{K_j} en B_{r_0}(z_0), c y r_0 uniformes**. Para p_j ≥ 2: |∇u_j| ≥ c|z − z_0|. Para p_j < 2: |∇u_j| ≥ c|z − z_0|^{1/(p_j−1)}. En ambos casos ∫_{B_{r_0}} |∇u_j|^{−γ} ≤ C para cualquier γ < 2(p−1) fijo: mucho más que lo que pide (N).

Constantes: dependen de Λ, |g(0)|, ‖e‖_{C²} cerca de 0, y requieren |p_j − 2| + ‖u_j − e‖_{C^1(B_R)} ≤ η_0. Puntos a verificar por quien lo escriba: (i) la representación con cota de σ (reprobarla con el Lema 3.2 de M-I es más seguro que citar a Bojarski); (ii) Stoilow para Φ = R e^{−σ} ∈ W^{1,2}; (iii) Mori normalizado; (iv) que la reflexión impar da una solución de la misma ecuación en un entorno del punto de borde.

Observación sobre escalas: una χ K-cuasiconforme con K = 1 + O(|p−2|) puede rotar un ángulo ~ (K−1) log(1/r) a escala r (ejemplo z|z|^{iε}), o sea O(L) a escala e^{−L/|p−2|}: la **dirección** de ∇u_j no queda controlada a esas escalas, solo el módulo (factor r^{K−1} = e^{−cL}). Es la misma escala e^{−c/|p−2|} del Teorema "clusters are thin" del borrador.

---

## 5. Caso (b): silla a nivel pequeño no nulo (pregunta 5)

**Qué dicen los preprints** [LEÍDO]:
- [M-II] p. 6: "by Theorem I(iii) below, each of them [points of Σ_0] is an isolated point of the whole critical set Z, that is, no other critical point of u, at any level, accumulates at it […]. **It is easy to construct examples, even for p = 2, in which isolatedness fails at critical points at nonzero levels, that is at points of Z \ Σ_0.**" Es la única mención. No hay ningún resultado, pregunta abierta ni "related question" sobre puntos críticos a nivel no nulo.
- [M-I] Related question 2) recuerda que para ecuaciones lineales planas **sin término de orden cero** todo punto crítico es aislado con índice −m (Alessandrini–Magnanini); con término de orden cero eso se pierde.
- Lema 2.1 de [M-II] ⇒ |Z ∩ {u ≠ 0}| = 0 (ver §1.2). Es lo único que los preprints dan sobre Z \ Σ_0.

**¿R sigue dando información?** [INFERENCIA] Sí, parcialmente:
- Los pasos 1–4 de §4.3 no usan Σ_0 ≠ ∅: R_j tiene un único cero simple ẑ_j en B_{r_1} y c|z−ẑ_j|^K ≤ |R_j| ≤ C|z−ẑ_j|^{1/K}. Pero si s_j := u_j(ẑ_j) ≠ 0, ẑ_j **no** es punto crítico (ahí h̃_j = v_j ũ_j), y la silla z_j de u_j no es cero de R_j.
- |h̃_j| ≥ |R_j| − |v_j||ũ_j|. El conjunto malo 𝔅 = {|R_j| < 2|v_j||ũ_j|} cumple: (i) 𝔅 ⊂ {|∇u_j| ≤ C|u_j|} ⊂ {u_j ≠ 0}; (ii) por Gronwall en rayos desde ẑ_j (misma cuenta que el Lema 4.1 de M-II con dato inicial s_j): |u_j| ≤ (|s_j| + C r^{1+1/(Kτ)})e^{2r} en B_r(ẑ_j), de donde 𝔅 ∩ B_{r_0} ⊂ B_{ρ_j}(ẑ_j) con ρ_j ≤ C|s_j|^{τ/K} (= C|s_j| si p ≥ 2; C|s_j|^{p−1} si p < 2; válido para p > (1+√5)/2), y en esa bola u_j = s_j(1 + o(1)).
- O sea: **fuera de una bola de radio ~|s_j|^{τ/K} vale la cota del gradiente como en el caso (a); dentro, u_j tiene signo, |u_j| ≈ |s_j| y |∇u_j| ≲ |u_j|: lado derecho λ|u_j|^{p−2}u_j con signo y de tamaño ≈ λ|s_j|^{p−1}: situación Damascelli–Sciunzi con dato chico.** Como |B_{ρ_j}| ~ |s_j|^{2τ/K} es diminuto y solo se necesita el exponente κ|p−2| → 0, por Hölder alcanza cualquier cota **polinomial** en 1/|s_j| para ∫_{B_{ρ_j}}|∇u_j|^{−β} con algún β > 0 fijo: ∫_B|∇u|^{−s} ≤ |B|^{1−s/β}(∫_B|∇u|^{−β})^{s/β}. Esto reubica la dificultad de (b): ya no es "uniformidad respecto del nivel de la silla" en la representación cuasiconforme, sino el seguimiento de la dependencia en inf f de la estimación de DS04 (ver §9 para una formulación que evita incluso eso).
- Advertencia estructural para p > 2 [IDEA/heurística]: donde f(u) ≠ 0 y p > 2, un punto crítico aislado no puede ser una silla no degenerada C² (Δ_p u → 0 en un punto crítico C² si p > 2). El exponente de la solución cuasi-radial p-armónica de 4 sectores es κ_2(p) = (7 + s + √(1+14s+s²))/6, s = 1/(p−1) [MEMORIA, Iwaniec–Manfredi/Aronsson], y κ_2(p) > p′ si p > 2, κ_2(p) < p′ si p < 2; así que para p > 2 el término forzado r^{p′} domina cerca del punto crítico y la "silla" a nivel no nulo debe degenerar (segmentos de puntos críticos, sillas de índice 0). Coincide con **Grossi–Montoro–Sciunzi–Wang, *An extension of Cabré–Chanillo theorem to the p-laplacian*, Calc. Var. PDE 65 (2026), DOI 10.1007/s00526-026-03393-3, arXiv:2511.01542** [RESUMEN]: para p > 2, f > 0, soluciones estables en dominios planos con curvatura de borde ≥ 0, "a stable solution u admits, as its only critical point, the internal absolute maxima and possibly saddle points with zero index. Moreover, Argmax(u) is a point or segment". Moraleja: en (b) con p > 2 no esperar un punto crítico aislado de índice −1; cualquier argumento por índices es delicado. La estimación integral (DS) no necesita esa estructura.

---

## 6. p < 2 y el término |u|^{−γ} (pregunta 6)

- **Teor. I(ii)/A(ii)** [LEÍDO]: ∫_{B_ρ(z_0)}|u|^p ≥ cρ^m. Es una cota inferior de una integral en bolas centradas; **no controla |{|u| < δ}|** (ni siquiera con c uniforme). Con las constantes uniformes de §4.3 daría ∫_{B_ρ(z_0)}|u_j|^p ≥ cρ^{Kp′+p+2} en el caso (a), que sigue sin ser una estimación de subnivel.
- El Lema 4.1 de [M-II] (|ũ| ≤ ε(r)S(r)) es una cota **superior** de u por R: dirección contraria.
- **Argumento elemental que sí da lo que se necesita** [IDEA; cuenta verificada a mano]: para una autofunción u ∈ W^{1,p}_0(Q) Lipschitz, 0 < β < 1, ε > 0, testear con φ = u(u²+ε²)^{−β/2} ∈ W^{1,p}_0(Q): ∇φ = ∇u (u²+ε²)^{−β/2}[1 − βu²/(u²+ε²)] y el corchete es ≥ 1−β, luego
 (1−β)∫_Q |∇u|^p (u²+ε²)^{−β/2} ≤ λ∫_Q |u|^p(u²+ε²)^{−β/2} ≤ λ∫_Q|u|^{p−β},
 y con ε → 0: **∫_Q |∇u|^p |u|^{−β} dx ≤ λ(1−β)^{-1}∫_Q|u|^{p−β} ≤ C(Λ, M_0, |Q|)/(1−β)**, para todo p > 1 y toda dimensión n, uniforme en p. Por Hölder, para 0 < γ < θ < 1:
 ∫_Q|u|^{−γ} ≤ (∫_Q|u|^{−γ/θ}|∇u|^p)^θ (∫_Q|∇u|^{−pθ/(1−θ)})^{1−θ}.
 **Conclusión: la parte |u|^{−γ} de (N) se sigue de la parte del gradiente**: si ∫|∇u|^{−γ_1} ≤ C entonces ∫|u|^{−γ} ≤ C′ para todo γ < γ_1/(p+γ_1). En la versión débil: gradiente con κ_1|p−2| ⇒ u con cualquier exponente < κ_1|p−2|/(p+κ_1|p−2|) ≈ κ_1|p−2|/2; basta κ_1 > 2κ(1+o(1)). Si esto es correcto (es de 5 líneas, conviene que alguien lo recontrole), **(N) para p < 2 se reduce a la estimación del gradiente** y la frase del borrador "which does not follow directly from the lower bound for the gradient" se puede reemplazar.

---

## 7. Preguntas abiertas y referencias clave de los preprints (pregunta 7)

### 7.1 "Related questions" de [M-I] (§1.1) [LEÍDO]
1. Continuación única débil en N ≥ 3, incluso f = 0: abierta. Propuesta: versión simétrica (grupo compacto de isometrías con espacio de órbitas bidimensional) → **resuelta bajo simetría axial en [M-II], Teor. II**.
2. ¿Vale en los puntos de Σ_0, p ≠ 2, una fórmula del tipo Alessandrini–Magnanini (multiplicidad finita m, índice −m)? → **respondida en [M-II], Teor. I(iii)** (índice −n).
3. Versión parabólica u_t = Δ_p u + f(u): abierta; el método falla porque u_t no cumple |u_t||∇u|^{2−p} ≤ C(|u|+|∇u|).

### 7.2 Otras preguntas/observaciones abiertas [LEÍDO]
- [M-II] p. 8: continuación única para funciones p-armónicas en N ≥ 3 sin simetría sigue siendo "a well-known open problem" (Lindqvist, Notes, cap. 11).
- [M-II] p. 9: sin simetría, el Teor. III(i) extendería Esteban–Lions al p-Laplaciano; "The latter is thus reduced to a symmetry question."
- [M-II] p. 8: grupos compactos con espacio de órbitas bidimensional: "it is possible to show" la reducción (no hecho).
- [M-II] p. 6: no-aislamiento de puntos críticos a nivel no nulo (solo mencionado).
- **Ninguna pregunta sobre versiones cuantitativas, uniformidad en p, ni p → 2.**

### 7.3 Referencias clave y para qué las usan [LEÍDO salvo indicación]
- **Guo–Kar 2016** ([15] en M-II): (a) antecedente de SUCP cuantitativo para −Δ_p u = A·|∇u|^{p−2}∇u con A Lipschitz; Mercuri dice que sus resultados lo incluyen "also in the presence of a zeroth-order term" (cualitativamente); (b) técnica de §4: "as in the proof of [15, Proposition 3.3]", los cuasiconformes mandan círculos chicos a curvas entre dos círculos concéntricos de radios comparables.
- **Alessandrini 2012** ([2] en M-I): inspiración de la transformada R (multiplicadores positivos por contracción en discos chicos; Mercuri usa la derivada logarítmica v = ∂_zφ/φ, que resuelve la Riccati, sin construir φ).
- **Alessandrini–Magnanini 1992** (Ann. SNS Pisa (4) 19, 567–589): fórmula del índice para ecuaciones lineales sin término de orden cero (p. 570), y para p = 2, f = f(u) bajo hipótesis de aislamiento (Teor. 3.5). Motiva Related question 2 y Teor. I(iii).
- **Iwaniec–Manfredi 1989** (Rev. Mat. Iberoam. 5, DOI 10.4171/RMI/82): p-armónicas planas, h = χ^n cerca de un punto crítico, K = max{p−1, 1/(p−1)} ((12)–(15)).
- **Manfredi 1988**; **Bojarski–Iwaniec 1987**: cuasirregularidad del gradiente complejo de p-armónicas; puntos críticos aislados.
- **Cianchi–Maz'ya 2018** (ARMA 229, DOI 10.1007/s00205-018-1223-7), Teor. 2.1: F = |∇u|^{p−2}∇u ∈ W^{1,2}_loc para todo p > 1 con dato en L²; **es la única regularidad que usa [M-II]** (Lema 2.1). En [M-I] se menciona pero no se usa.
- **Damascelli–Sciunzi 2004** (JDE 206, DOI 10.1016/j.jde.2004.05.012): [M-II] cita Cor. 2.2 (regularidad del campo de tensiones para soluciones positivas) y Prop. 2.2 (para p ≥ 3 las derivadas segundas pueden no ser L²). **Mercuri no usa las estimaciones de potencias negativas del gradiente de DS04.**
- **Tolksdorf 1984 / DiBenedetto 1983**: C^{1,α}; W^{2,2} para p < 2 ([M-I] §2, vía (2.2.7) de Tolksdorf).
- **Bers–Nirenberg 1955** (p. 116), **Bojarski 1957** (Teor. 4.4; (1.19); (3.5)), **Bers–John–Schechter** (§§6.3–6.4; p. 260), **Ahlfors**, **Lehto–Virtanen** (Mori, Teor. 4.3), **Astala–Iwaniec–Martin** ((3.45)), **Mori 1956**: herramientas cuasiconformes.
- **Vázquez 1984**: optimalidad de la hipótesis |f(s)| ≤ C|s|^{p−1} (núcleos muertos si el crecimiento es q < p−1). Relevante: confirma que para autofunciones (crecimiento exactamente p−1) estamos en el borde admisible.
- **Lindqvist 2008** (*A nonlinear eigenvalue problem*): referencia general para el problema de autovalores.

---

## 8. Versiones nuevas y trabajos posteriores (pregunta 8)

- arXiv:2609.34204: v1 28-09-2026, **v2 25-10-2026** (comentario: "In version 2 the isolatedness of the simultaneous zeros has been stated explicitly and a related question written more clearly"). El texto local es la v2. [LEÍDO, página de arXiv]
- arXiv:2611.06694: **v1 4-11-2026**, única versión. El texto local es la v1. [LEÍDO, página de arXiv]
- Búsquedas (web, 18-12-2026) por el título, los identificadores, "Part III", versiones cuantitativas/parabólicas: **no encontré ningún trabajo que cite a los preprints ni que los mejore cuantitativamente**, ni una parte III. (Límite: no tengo acceso a un índice de citas; export.arxiv.org está bloqueado.)
- Trabajos 2025–2026 cercanos encontrados: Grossi–Montoro–Sciunzi–Wang (arXiv:2511.01542, ver §5); "Inverse Robin spectral problem for the p-Laplace operator" (arXiv:2603.07613, [RESUMEN], menciona la continuación única plana por métodos cuasiconformes; es anterior a Mercuri). Nada sobre uniformidad en p → 2.
- **No encontré nada que resuelva (N) ni el problema local.**

---

## 9. Camino propuesto (aparte; [IDEA], NO verificado)

Juntando lo anterior, (N) en el plano (incluso con γ fijo > 0, no solo κ|p−2|) parece reducirse a dos estimaciones uniformes independientes:

**(E1) Subnivel de R.** En cada disco B = B_{R/2}(z_i) de un cubrimiento finito (R ≤ R_0(Λ)), con R = h̃ − vũ: |{z ∈ B : |R(z)| < δ}| ≤ C δ^{c′}. Ingredientes: representación R = e^σ(G∘χ) con |σ| ≤ S uniforme; χ normalizada con Mori bilateral; cota inferior sup_B|R| ≥ m > 0 (si u tiene un cero en el disco, es el Lema 4.1 de [M-II] en forma cuantitativa; lejos del conjunto nodal no hace falta R, ver abajo); número de ceros de G acotado por Jensen (~ log(M/m)) y lema de Cartan para polinomios [MEMORIA] ⇒ c′ ≈ 2/(N K). Cerca de un cruce simple, §4.3 da directamente c′ = 2/K.

**(E2) DS con peso.** ∫_B |u|^p |∇u|^{−β} ψ ≤ C para algún β > 0 fijo, uniforme en p cerca de 2. Formalmente, testeando con φ = u(ε+|∇u|)^{−β}ψ:
 λ∫|u|^p|∇u|_ε^{−β}ψ ≤ ∫|∇u|^{p−β}ψ + β∫|u||∇u|^{p−2−β}|D²u|ψ + (término con ∇ψ),
 y el segundo término ≤ βM_0 (∫|∇u|^{p−2−β′}|D²u|²)^{1/2}(∫|∇u|^{p−2−2β+β′})^{1/2}, acotado si β ≤ (β′+p−2)/2, usando la estimación del Hessiano con peso de Damascelli–Sciunzi (∫|∇u|^{p−2−β′}|D²u|² ≤ C para β′ < 1 [MEMORIA; hay que verificar enunciado, que vale para soluciones con cambio de signo y f(u) = λ|u|^{p−2}u, y la uniformidad en p → 2]). La ventaja de poner el factor u en la función test: f(u)·u = λ|u|^p ≥ 0 **sin hipótesis de signo**.

**Cierre.** Conjunto bueno {|v||ũ| ≤ ½|R|}: |∇u|^{−s} ≤ C|R|^{−s/τ}, integrable por (E1) si s/τ < c′. Conjunto malo 𝔅 = {|R| < 2|v||ũ|}: descomponer 𝔅_k = 𝔅 ∩ {2^{−k−1} < |u| ≤ 2^{−k}}. Por (E1), |𝔅_k| ≤ C2^{−kτc′}; por (E2), ∫_{𝔅_k}|∇u|^{−β} ≤ C2^{kp}. Hölder: ∫_{𝔅_k}|∇u|^{−s} ≤ C 2^{−kτc′(1−s/β) + kps/β}, sumable si **s < βτc′/(p + τc′)** (umbral fijo, ≈ β/2 cerca de un cruce simple). Lejos del conjunto nodal de e_k (|u_j| ≥ c > 0) (E2) ya da ∫|∇u|^{−β} ≤ C sin usar R. Y por §6 la parte |u|^{−γ} sale gratis.

Esto trataría a la vez los casos (a) y (b), los máximos/mínimos y todos los modos (i_1, i_2), sin clasificar puntos críticos. Riesgos: (1) uniformidad en p de la estimación del Hessiano de DS04 y su validez para f no Lipschitz en 0 cuando p < 2; (2) admisibilidad de la función test (hecho en DS04 por regularización); (3) escribir con cuidado (E1); (4) todo es dimensión 2.

---

## 10. Observaciones menores sobre los preprints

- Preprints recientes, sin arbitraje. No detecté errores en las partes leídas (Secciones 1–5 de M-I, 1–4 de M-II); las cuentas (13)–(15) de M-II y (27)–(28) de M-I cierran, y K p′ = p, |R|^{p′} ≤ |∇u|^p + 2|u|^p en §3 de M-II también.
- El Lema 4.2 de [M-I] se usa "applied on a disk centred at 0 containing B̄_{ρ_0}(z_0)" con c dependiente de χ: correcto para el resultado cualitativo; para nosotros hay que reemplazarlo por Mori normalizado.
- En [M-II] la constante de (10) usa M = max{1, max(|u|+|∇u|)}; irrelevante para autofunciones.
- La extracción a texto pierde las barras de conjugación en (7), (8), (15) de [M-II]; las fórmulas de §1.2 de este informe fueron verificadas mirando el PDF.

---

## 11. Qué leer / qué intentar primero

1. **Recontrolar §6** (5 líneas): si está bien, (N) para p < 2 pierde el término |u|^{−γ}.
2. **Escribir §4.3** (caso (a) uniforme, n = 1 por el principio del argumento). Leer para eso: DKW 2017 §4.4 (similitud con cotas; 2 páginas), Alessandrini 2012 Teor. 3.1, y Guo–Kar 2016 §3 (esqueleto cuantitativo para el p-Laplaciano).
3. **Leer Damascelli–Sciunzi 2004** buscando: enunciado exacto de la estimación del Hessiano con peso, si exige signo de f o de u, dependencia de las constantes en p y en inf f. Es lo que decide (E2) y el caso (b).
4. Intentar el cierre diádico de §9 en el caso modelo e = xy g + nivel pequeño.
5. Conseguir Bojarski 1957 (traducción) para citar bien el teorema de representación (¿4.3 o 4.4?) y ver si ya trae las cotas de σ.

## 12. PDFs que no pude abrir y conviene conseguir

- B. Bojarski, *Generalized solutions of a system of differential equations of the first order and elliptic type with discontinuous coefficients*, Mat. Sb. 43(85) (1957) 451–503; trad. inglesa: Univ. Jyväskylä Dept. Math. Stat. Report 118 (2009) (host www.math.jyu.fi bloqueado; sin DOI).
- L. Bers, L. Nirenberg, *On a representation theorem for linear elliptic systems with discontinuous coefficients and its applications*, Convegno Trieste 1954, Cremonese 1955, 111–140 (sin DOI).
- K. Astala, T. Iwaniec, G. Martin, *Elliptic PDE and quasiconformal mappings in the plane*, Princeton 2009 (libro; necesitamos (3.45), Mori, Stoilow Teor. 5.5.1, distorsión de área).
- L. Damascelli, B. Sciunzi, J. Differential Equations 206 (2004) 483–515, DOI 10.1016/j.jde.2004.05.012.
- A. Cianchi, V. Maz'ya, Arch. Ration. Mech. Anal. 229 (2018) 569–599, DOI 10.1007/s00205-018-1223-7 (dependencia en p de la constante del Teor. 2.1).
- G. Alessandrini, R. Magnanini, Ann. Sc. Norm. Sup. Pisa (4) 19 (1992) 567–589 (Numdam; sin DOI).
- T. Iwaniec, J. Manfredi, Rev. Mat. Iberoam. 5 (1989) 1–19, DOI 10.4171/RMI/82.
- M. Grossi, L. Montoro, B. Sciunzi, Z. Wang, Calc. Var. PDE 65 (2026), DOI 10.1007/s00526-026-03393-3 (arXiv:2511.01542 accesible; solo leí el abstract).

Leídos desde arXiv (texto completo de las partes citadas): 1404.2496, 1510.04762, 1512.00673, 1004.4527, 0907.2882, 0707.0727. Copias en `/tmp/claude-0/s/479549381670/scratchpad/revision/A_dl/`.
