# Informe D — Regularidad uniforme en p cerca de 2 para −Δ_p u = f, y verificación de citas

Revisor D. Fecha: 2026-12-18.
Niveles de evidencia: **[LEÍDO]** (leí el texto; indico página/sección), **[RESUMEN]** (abstract, reseña o snippet), **[MEMORIA]** (no lo pude abrir).
Archivos descargados (datos no confiables, solo lectura): `/tmp/claude-0/s/479549381670/scratchpad/revision/D_descargas/` (arXiv) y páginas renderizadas de Lieberman 1991 en `/tmp/claude-0/s/479549381670/scratchpad/revision/D_img/`.

---

## 0. Conclusiones en una página

1. **El uso de Lieberman 1991, Theorem 1.7, en el Lema 2.2 de `articulo.tex` (líneas 447–507) es correcto.** El teorema da directamente una cota **C^{1,β}** (no solo Lipschitz) con β y C que dependen de p *solo* a través de (δ, g_0, Λ, g(1)); con g(t) = ½ t^{p−1} esas constantes son (½, 2, 4√n, ½) para todo p ∈ [3/2, 3]. La uniformidad en p sale **del enunciado**, sin inspeccionar la demostración. Dos retoques menores sugeridos (sec. 1.4).
2. **Convergencia C^1 de autofunciones cuando p → 2: es gratis.** Sale de (1.11) de Lieberman + Arzelà–Ascoli; además ya está escrita para rectángulos en Bobkov 2026, Lemas 2.1–2.2 (pero Bobkov justifica la uniformidad citando una frase de Lindqvist 1993 que dice explícitamente "omitimos la verificación"; el argumento vía Lieberman 1991 es más sólido).
3. **DiBenedetto 1983 y Tolksdorf 1984 no afirman uniformidad en p**: dicen "constantes que dependen de n, p, …". Fuentes que sí lo dan de forma explícita o estructural: Lieberman 1991 (interior); **Antonini, arXiv:2601.07140 (2026)** (interior y hasta el borde, dominios C^{1,α}, dependencia explícita en (i_a, s_a)); **Ok, arXiv:2611.08635 (2026)** (caso homogéneo, constantes "solo de n, N, p, q" bajo crecimiento (p,q)); Lindqvist 1993, Thm 6.3 (lo afirma, no lo prueba); Danielli–Petrosyan 2006 (citado por Lee–Lee 2026 para estimaciones uniformes con μ ≤ p−1 ≤ 1/μ; no lo abrí).
4. **Serrin 1964**: cita confirmada por Crossref (Acta Math. 111 (1964) 247–302, DOI 10.1007/BF02391014). El enunciado de Theorem 1 no lo pude abrir (hosts bloqueados); lo doy de memoria + paráfrasis leída en otro paper. Ojo: los teoremas de Lieberman 1991 **no** sirven como sustituto porque presuponen u acotada.
5. **Segundo orden**: Cianchi–Maz'ya da |∇u|^{p−2}∇u ∈ W^{1,2}_loc con C = C(n, i_a, s_a); de la demostración (leída) las constantes solo usan una cota inferior de i_a > −1 y una superior de s_a, luego es uniforme en p ∈ [3/2, 3] (inferido, no afirmado). u ∈ W^{2,2} para p < 3: Damascelli–Sciunzi / Mercuri–Riey–Sciunzi / Montoro–Muglia–Sciunzi; uniformidad en p no afirmada.
6. **Hallazgo más relevante para (N)** (no estaba en la lista del brief): **Mercuri–Riey–Sciunzi, "A regularity result for the p-Laplacian near uniform ellipticity", SIAM J. Math. Anal. 48 (2016), arXiv:1601.07211.** Régimen perturbativo p → 2, soluciones que cambian de signo, *menciona explícitamente la segunda autofunción y los puntos críticos nodales en el borde*. Prueba una **versión pesada de (N)**: ∫ |u|^{2p} |∇u|^{−(p−2)s} ≤ C para todo s < (p−1)/(p−2) (o sea exponente γ hasta ≈ p−1, no solo κ|p−2|), y u ∈ W^{2,q} para |p−2| < 1/C(n,q). El peso |u|^{2p} es exactamente lo que falta quitar en los puntos críticos nodales.
7. **Segundo hallazgo**: **Lee–Lee, arXiv:2609.09966 (sept. 2026)**, "The C^{p'}-regularity conjecture near p = 2": compacidad cuando p → 2⁺ con corrector de primer orden −Δw = div(Dh log|Dh|) (la misma estructura que nuestro funcional G), rigidez armónica en puntos críticos y decaimiento del exceso. Es la técnica de blow-up uniforme en p que haría falta para (N).
8. **No encontré ningún resultado que pruebe (N) ni el problema local.** Sí hay un camino que me parece atacable (sec. 7): blow-up + lema de tres anillos usando la invariancia por escala del problema de autovalores y las estimaciones uniformes en p de este informe. En el sub-caso (a) (cero común exacto en el borde de la caja reflejada) daría incluso la forma fuerte de (N). Es una idea mía, **no verificada**.

---

## 1. Lieberman 1991 (pregunta 1)

**Cita.** G. M. Lieberman, *The natural generalization of the natural conditions of Ladyzhenskaya and Ural'tseva for elliptic equations*, Comm. Partial Differential Equations 16 (1991), 311–361. DOI 10.1080/03605309108820761 (Crossref; el título figura allí con la errata "generalizationj"). Los enunciados de abajo los leí en las imágenes de página (el .txt pierde todas las fórmulas).

### 1.1 Hipótesis estructurales [LEÍDO, pp. 315–317, 320]

Operador Qu = div A(x,u,Du) + B(x,u,Du), a^{ij} = ∂A^i/∂p_j. g es una función C^1 con

- (1.1)  0 ≤ t g'(t)/g(t) ≤ g_0 para t > 0;
- (1.1)'  δ ≤ t g'(t)/g(t), con δ > 0;
- G(t) = ∫_0^t g(s) ds; W^{1,G}(Ω) = funciones débilmente diferenciables con ∫_Ω G(|Du|) < ∞.

Para el gradiente (p. 320):

- (1.10a)  a^{ij} ξ_i ξ_j ≥ (g(|p|)/|p|) |ξ|²,
- (1.10b)  |a^{ij}| ≤ Λ g(|p|)/|p|,
- (1.10c)  |A(x,z,p) − A(y,w,p)| ≤ Λ_1 (1 + g(|p|)) [ |x−y|^α + |z−w|^α ],
- (1.10d)  |B| ≤ Λ_1 (1 + g(|p|)|p|).

### 1.2 Theorem 1.7 [LEÍDO, p. 320], textual

> "Suppose conditions (1.10) are satisfied for some positive constants α ≤ 1, Λ, Λ_1 whenever x and y are in Ω, z and w are in [−M_0, M_0] for some positive constant M_0, and p ∈ R^n. Then any W^{1,G}(Ω) solution u of Qu = 0 in Ω with |u| ≤ M_0 in Ω is in C^{1,β}(Ω) for some positive β depending on α, Λ, δ, g_0, n, and
> (1.11)  |u|_{1+β; Ω'} ≤ C(α, Λ, δ, g_0, n, Λ_1, g(1), dist(Ω', ∂Ω), M_0)  for open Ω' ⊂⊂ Ω."

Observaciones [LEÍDO]:

- **Exige solución acotada**: |u| ≤ M_0 es hipótesis. M_0 entra en C (no en β) y delimita el rango de (z,w) donde se piden (1.10c,d).
- (1.1)' no aparece escrita en el enunciado pero δ figura entre las constantes y la demostración (Lemma 5.2, p. 342) la usa. Hay que suponerla.
- p. 347: "the constant C in (1.11) can be expressed as C = C' dist(Ω', ∂Ω)^{−1−β} with C' independent of Ω'".
- p. 347–349: (1.10d) se puede relajar a lado derecho en L^q, q > n; (1.10c) se puede relajar si Du es localmente acotado.
- p. 320: los resultados de borde (Dirichlet y conormal) "are proved similarly and we omit their statements and proofs except to point out that Theorems 1 and 2 of [15] remain valid with our conditions (1.10a-d) replacing (0.3a-d) of that work" ([15] = Lieberman 1988).
- Vecinos: **Theorem 1.2** (p. 316; principio del máximo local): para u ∈ **L^∞** ∩ W^{1,G}(B_R), Qu ≥ 0, |u| ≤ M, bajo (1.3a–c), sup_{B_{σR}} u_+ ≤ C (1−σ)^{−m/s} [ (R^{−n} ∫_{B_R} u_+^s)^{1/s} + χR ], m = 2n(g_0+1), C = C(a_1, a_3, a_4, b_0 M, b_1, g_0, n, s), para todo s > 0. **Theorem 1.3 / Corollary 1.4** (Harnack débil y Harnack, constantes (…, g_0, n, δ)). **Corollary 1.5** (Hölder, α y C dependen de a_3, b_0 M, g_0, n, δ). **Lemma 2.1** (cota global L^∞, pero *suponiendo u ∈ L^∞*, p. 321).
- Estructura de la demostración de 1.7 (Sec. 5): comparación con la solución v de div Ā(Dv) = 0 (Lemma 5.1, tomado de Lieberman 1988 Lemmata 1 y 5, constantes C(n, g_0, Λ)); Lemma 5.2 quita la hipótesis g(t) ≥ εt por aproximación usando (1.1)'; iteración tipo Campanato. Nada depende de p salvo a través de δ, g_0, Λ.

### 1.3 Verificación para el p-Laplaciano [cálculo mío]

A(ξ) = |ξ|^{p−2}ξ, a^{ij} = |ξ|^{p−2}(δ_ij + (p−2) ξ_i ξ_j/|ξ|²): autovalores |ξ|^{p−2} y (p−1)|ξ|^{p−2}. Con **g(t) = ½ t^{p−1}** y p ∈ [3/2, 3]:

- t g'/g = p−1 ∈ [½, 2]  ⇒ δ = ½, g_0 = 2;
- autovalor mínimo = min{1, p−1}|ξ|^{p−2} ≥ ½|ξ|^{p−2} = g(|ξ|)/|ξ|  ⇒ (1.10a);
- norma de Frobenius ≤ √n · max{1,p−1}|ξ|^{p−2} ≤ 2√n |ξ|^{p−2} = 4√n g(|ξ|)/|ξ|  ⇒ (1.10b) con Λ = 4√n;
- (1.10c) trivial (A no depende de x, z), cualquier α ≤ 1;
- (1.10d): |B| ≤ Λ_1 basta;
- g(1) = ½.

Como el teorema es una afirmación "para toda g con estas constantes", **la misma β y la misma C valen para todo p ∈ [3/2, 3]**. Esto es una consecuencia lógica del enunciado; no hace falta rastrear la prueba. Vale igual en cualquier compacto [p_1, p_2] ⊂ (1, ∞) con g(t) = min{1, p_1 − 1} t^{p−1}, δ = p_1 − 1, g_0 = p_2 − 1.

Cubre soluciones que cambian de signo (no hay hipótesis de signo).

### 1.4 ¿Es correcto el Lema 2.2 de `articulo.tex`?

Sí. Detalle por líneas:

- l. 467–472 (acotación cualitativa de U vía Morrey / Serrin / Lindqvist): correcto como estrategia; es necesario porque Thm 1.7 presupone |u| ≤ M_0. Ver sec. 3 sobre la cita de Serrin.
- l. 473–479: Ψ = U/‖u‖_∞, |Ψ| ≤ 1 (M_0 = 1); ‖u‖_∞^{1−p} ≤ |T|^{(p−1)/p} ≤ max{1,|T|} porque ‖u‖_∞ ≥ |T|^{−1/p}. Correcto.
- l. 481–490: las cuatro condiciones escritas son (1.1)', (1.10a), (1.10b), (1.10d). Correcto. **Falta mencionar (1.10c)** (trivial acá) y que la constante depende también de α y de dist(Ω', ∂Ω) (irrelevante con bolas unitarias dentro de bolas de radio 2).
- l. 491–494: g = ½ t^{p−1}, δ = ½, g_0 = 2, L = 4√n: verificado arriba. "C = C(n, Λ_1)": correcto.
- l. 496–503: argumento de la bola B_{1/(2C)}(x_0): correcto.

Sugerencias (no son errores):

1. Agregar media frase: "(1.10c) holds trivially since A does not depend on (x,z)".
2. Enunciar el lema con **‖u‖_{C^{1,β}(T̄)} ≤ M, β = β(n) ∈ (0,1)** independiente de p: es exactamente (1.11) y no cuesta nada. Con eso la convergencia C^1 cuando p → 2 es Arzelà–Ascoli.
3. Curiosidad: Lieberman 1991 cita a Serrin como "Acta Math. 111 (1964), 302–347" [LEÍDO, ref. 23]: está mal en el original; lo correcto es 247–302.

**Qué aporta a (N):** la compacidad C^1 uniforme en p (imprescindible para cualquier argumento de blow-up) y, vía Thm 1.2, la estimación L^∞–L^s uniforme en p. **Qué le falta:** es una cota superior; (N) es una cota inferior de |∇u|.

---

## 2. Uniformidad en p de las constantes C^{1,α} (pregunta 2)

### 2.1 DiBenedetto 1983 [LEÍDO, pp. 829–830]

E. DiBenedetto, *C^{1+α} local regularity of weak solutions of degenerate elliptic equations*, Nonlinear Anal. 7 (1983), 827–850.
Theorems 1 y 2: para u ∈ W^{1,p}_loc ∩ L^∞_loc solución de −div a(x,u,∇u) + b(x,u,∇u) = 0 bajo [A_1]–[A_5], |∇u| ∈ L^∞_loc y ∇u localmente Hölder, con constantes "depending only upon γ_0, γ_1, **p**, N, M and dist(K, ∂Ω')". Remark: valen con b no homogéneo y término en L^q, q > p'N. **No afirma uniformidad en p**; hay que inferirla. Exige solución acotada (M).

### 2.2 Tolksdorf 1984 [LEÍDO, pp. 127–128]

P. Tolksdorf, *Regularity for a more general class of quasilinear elliptic equations*, J. Differential Equations 51 (1984), 126–150.
Theorem 1: |∇u(x)| ≤ c R^{λ−1}, |∇u(x) − ∇u(x')| ≤ c R^{λ−1−α}|x − x'|^α en B_R(x_0), con "α > 0 and a constant c depending only on n, **p**, γ, Γ, λ and g_0", donde (λ, g_0) son el exponente y la constante Hölder de u (de Ladyzhenskaya–Ural'tseva, que dependen de ‖u‖_∞). **No afirma uniformidad en p.**

Dato lateral útil [LEÍDO, p. 128]: tabla de exponentes λ(p) de las soluciones p-armónicas u = r^λ φ(θ) en el cuarto de plano con dato cero en los dos lados: p = 1.5 → 2.46; 2 → 2.0; 3 → 1.73; 4 → 1.62. Ver sec. 7.4.

### 2.3 Quién lo afirma explícitamente

| Fuente | Qué dice sobre la dependencia en p | Evidencia |
|---|---|---|
| **Lieberman 1991, Thm 1.7** | β = β(α, Λ, δ, g_0, n), C = C(…, g(1), dist, M_0). Uniforme en p por estructura del enunciado. Interior; lado derecho con crecimiento natural; cambia de signo. | [LEÍDO] |
| **Antonini, arXiv:2601.07140v3 (2026)**, *Local and global C^{1,β}-regularity for uniformly elliptic quasilinear equations of p-Laplace and Orlicz-Laplace type* | Thm 1.1 (interior), Thm 1.2 (Dirichlet local al borde), Cor. 1.4 (global). −div A(x,Du) = f, f ∈ L^d, d > n; a(t) con −1 < i_a ≤ t a'/a ≤ s_a < ∞, normalizada a(1) = 1; λ a(|ξ|)|η|² ≤ ∂_ξ A η·η, |∂_ξ A| ≤ Λ a(|ξ|). β = β(n, λ, Λ, i_a, s_a, α, d [, L_Ω]); ‖u‖_{C^{1,β}(Ω'')} ≤ C(n, λ, Λ, Λ_h, i_a, s_a, α, d, ‖f‖_{L^d}, dist, diam, ∫|u| + ∫B(|Du|)). Para a(t) = t^{p−2}: i_a = s_a = p−2. Como (1.6) es una desigualdad, para p ∈ [3/2,3] se toma i_a = −½, s_a = 1 y las constantes son las mismas. El autor dice (p. 9): "Our estimates … provide explicit dependence of the quantitative constants with respect to the structural parameters … particularly well-suited for compactness arguments". **No exige u acotada** (depende de ∫|u| + ∫B(|Du|)). | [LEÍDO, pp. 1–9] |
| **Ok, arXiv:2611.08635 (nov. 2026)**, *Regularity of elliptic systems with Uhlenbeck structure* | Thm 1.1: −div(a(|Du|)Du) = 0 con λ^{p−2}a(t) ≤ a(λt) ≤ λ^{q−2}a(t) (λ ≥ 1): decaimiento del exceso y sup|Du| + r^γ[Du]_{C^{0,γ}(B_r)} ≤ c φ^{−1}(⨍_{B_{2r}} φ(|Du|)) con σ, c "depending only on n, N, p, q". El r-Laplaciano con r ∈ [p,q] cumple la hipótesis ⇒ uniforme en r. Solo homogéneo. | [LEÍDO, pp. 1–3] |
| **Lindqvist 1993, Thm 6.3** (Potential Anal. 2, 199–218) | Textual: "The dependence of s for the constants in these estimates is of a continuous nature: The family {∇u_s} is equicontinuous when s is restricted to any fixed closed interval [a,b] in ]1,∞[. Especially, inf α(s) > 0 … This requires a thorough analysis of the regularity proofs and some minor adjustments are necessary especially when n ∈ ]a,b[. **We skip this lengthy routine verification, here.**" Lo afirma, no lo prueba. Primeras autofunciones. | [LEÍDO, p. 214] |
| **Bobkov 2026, arXiv:2604.01138, Lemma 2.1** | C^{1,β*} uniforme para p ∈ [p_1,p_2] en rectángulos, toda autofunción normalizada con autovalor acotado; la uniformidad se justifica con "As noted in the proof of [Lindqvist 1993, Thm 6.3], the dependence … on p in the arguments of [Tolksdorf] is of continuous nature". Hereda el hueco de Lindqvist. | [LEÍDO, p. 5] |
| **Lee–Lee, arXiv:2609.09966 (2026), Lemma 3.1** | "γ_0 = γ_0(μ, d) ∈ (0,1), independent of p ∈ (2, 2+ε_0)" y ‖·‖_{C^{1,γ_0}(B_{2/3})} ≤ C_d‖·‖_{L^∞(B_{7/8})} para p-armónicas, citando **Danielli–Petrosyan 2006, Lemmas 2.5 y 2.8** con μ = (p_0 − 1)^{−1}. | [LEÍDO en Lee–Lee, pp. 7–8]; D–P no abierto |
| Diening–Stroffolini–Verde 2009 (Manuscripta Math. 129, 449–481) | C^{1,α} y decaimiento del exceso para minimizadores con φ-crecimiento; constantes en términos de las "características" de φ. Homogéneo. | [MEMORIA]; Ok 2026 lo describe como "C^{1,γ} under (p,q)-growth" [LEÍDO, p. 2] |
| Fan 2007 (J. Differential Equations 235, 397–417) | C^{1,α} global para exponente variable p(x) ∈ [p^−, p^+] Hölder, soluciones acotadas, Dirichlet/Neumann; aplicado a p constante daría constantes que dependen de (p^−, p^+). | [RESUMEN] del alcance; la dependencia exacta es [MEMORIA] |
| Lindqvist 1987 (J. Math. Anal. Appl. 127, 93–102, DOI 10.1016/0022-247X(87)90142-9) | Estabilidad en espacios de Sobolev de las soluciones del problema de Dirichlet cuando p varía; no C^1. Lindqvist 1993 agradece a Touzani "for pointing out a flaw in our paper [7]". | Cita [RESUMEN/Crossref]; contenido [MEMORIA]; la frase sobre el "flaw" [LEÍDO] |
| Li–Martio 1998 (Indiana Univ. Math. J. 47), Manfredi 1988 (JDE 76), Lindqvist *Notes on the p-Laplace equation* | Estabilidad W^{1,p} / constantes "C(n,p)". No recuerdo ninguna afirmación de uniformidad local en p. | [MEMORIA] |
| Lieberman 1988 | Ver sec. 6. | [MEMORIA] |

**Conclusión de la pregunta 2.** Con DiBenedetto/Tolksdorf la uniformidad hay que inferirla (y Lindqvist advierte que requiere "minor adjustments", sobre todo cuando n ∈ [a,b]). Para citar algo que no requiera releer demostraciones: Lieberman 1991 Thm 1.7 (interior, alcanza para la caja por reflexión) y Antonini 2026 (interior y borde).

---

## 3. Serrin 1964 (pregunta 3)

**Cita confirmada** [Crossref]: J. Serrin, *Local behavior of solutions of quasi-linear equations*, Acta Math. 111 (1964), 247–302, DOI 10.1007/BF02391014. La entrada `Ser64` de `articulo.tex` (l. 1440–1441) es correcta.

**Enunciado.** No pude abrir el PDF (projecteuclid.org y el espejo están fuera de la red permitida). Lo que sigue combina [MEMORIA] con una paráfrasis [LEÍDO] en H. Castro, arXiv:2412.07866 (pp. 2 y 5, que reproduce la estructura de Serrin con un peso w; con w ≡ 1 es el caso de Serrin):

- Ecuación div A(x,u,∇u) = B(x,u,∇u) con
  |A| ≤ a|z|^{p−1} + b|u|^{p−1} + e,  |B| ≤ c|z|^{p−1} + d|u|^{p−1} + f,  A·z ≥ a^{−1}|z|^p − d|u|^p − g,
  a constante; b, e ∈ L^{n/(p−1)}; c ∈ L^{n/(1−ε)}; d, f, g ∈ L^{n/(p−ε)}, algún ε ∈ (0,1]; 1 < p < n.
- **Theorem 1** (acotación local): si u es solución débil en B_{2R}, ‖u‖_{L^∞(B_R)} ≤ C ( R^{−n/p} ‖u‖_{L^p(B_{2R})} + k R ), con k = (‖e‖ + ‖f‖)^{1/(p−1)} + ‖g‖^{1/p} y C dependiente de p, n, ε, a y de las normas (escaladas) de b, c, d. El número "Theorem 1" lo confirma un snippet de búsqueda ("By Theorem 1 the solution is bounded on any compact subset…") [RESUMEN].
- El caso p = n lo trata aparte (creo que Theorem 2, con las clases de integrabilidad modificadas) [MEMORIA]; p > n es Morrey.

**¿Aplica a nuestro caso?** Sí: A = |z|^{p−2}z y B = −λ|u|^{p−2}u − f, o sea a = 1, b = c = e = g = 0, d = λ y f acotada; todos los coeficientes están en L^∞. No hay hipótesis de signo. **Pendiente para un humano**: confirmar en el PDF el número exacto del teorema para p = n (relevante: n = 2 con p = 2 y n = 3 con p = 3 caen en "p ≤ n").

**Alternativas.**

- **Lindqvist 1993, Lemma 4.1** [LEÍDO, pp. 208–209]: ‖u_p‖_∞ ≤ 4^n λ_p^{n/p} ‖u_p‖_1 para la primera autofunción, en cualquier dominio acotado, por truncación (u − k)_+ y [LU, Lemma 5.1, p. 71]. La prueba solo usa la función test (u−k)_+ en {u > k}, así que vale para u_+ y u_− de cualquier autofunción (así lo usa Bobkov 2026, Lemma 2.1 [LEÍDO]). Es **cuantitativa y uniforme en p**. Con el término f adicional del Lema 2.2 hay que adaptarla (el artículo ya lo dice, l. 471).
- Ladyzhenskaya–Ural'tseva, *Linear and Quasilinear Elliptic Equations*, 1968 (Cap. 4) [MEMORIA]; Trudinger 1967 (Comm. Pure Appl. Math. 20, 721–747, DOI 10.1002/cpa.3160200406) [cita por Crossref; contenido MEMORIA].
- **No sirven** como fuente de acotación cualitativa: Lieberman 1991 Thm 1.2 y Lemma 2.1 (ambos suponen u ∈ L^∞ [LEÍDO, pp. 316, 321]). Sí sirven como estimación a priori uniforme en p una vez que se sabe que u es acotada.
- Antonini 2026 Thm 1.1 no pide u acotada, pero pide f ∈ L^d; con f = λ|u|^{p−2}u habría que hacer bootstrap.

---

## 4. Convergencia de autovalores y autofunciones cuando p → p_0 (pregunta 4)

| Fuente | Resultado | Topología / tasa | Evidencia |
|---|---|---|---|
| Lindqvist 1993 | Primer autovalor y primera autofunción. lim_{s→p+} ∫|∇u_s − ∇u_p|^p = 0 siempre (Thm 3.6); por izquierda puede fallar en dominios irregulares (Sec. 7). Thm 6.1: convergencia uniforme en Ω̄ si todo punto de borde es Wiener-regular. **Thm 6.3: u_{s_j} → u y ∇u_{s_j} → ∇u localmente uniformemente** (subsucesión; el límite puede ser la solución "equivocada"); apoyado en la uniformidad no verificada de 2.3. | W^{1,p}; C^0; C^1_loc (subsucesiones). Sin tasas. | [LEÍDO] |
| Parini 2011 (Bull. Aust. Math. Soc. 83, 376–381) | Continuidad en p de **todos** los autovalores variacionales (género de Krasnoselskii), Ω Lipschitz, vía Γ-convergencia (Champion–De Pascale). | Solo autovalores. Sin autofunciones, sin tasas. | [LEÍDO] |
| Degiovanni–Marzocchi 2015 (arXiv:1504.07403) | Sin regularidad de ∂Ω: caracteriza la continuidad por izquierda; λ_s^{(m)} → λ_p^{(m)} para todo m ⇔ λ_s^{(1)} → λ_p^{(1)} (Cor. 6.2); responde la pregunta abierta de Lindqvist (Cor. 4.4). | Autovalores; primera autofunción en W^{1,s}. Sin C^1, sin tasas. | [LEÍDO, intro] |
| Huang 1997 (Proc. AMS 125, 3347–3354, DOI 10.1090/S0002-9939-97-03961-0) | Continuidad en p de los dos primeros autovalores (así lo resume Parini: "In [4] it was shown that λ_1 and λ_2 depend continuously on p"), y comportamiento asintótico de λ_1 cuando p → 1 y p → ∞. | Autovalores. | Parini [LEÍDO]; abstract [RESUMEN]; paper no abierto |
| Littig–Schuricht 2014 (Calc. Var. 49, 707–727, DOI 10.1007/s00526-013-0597-5) | Convergencia de los autovalores variacionales cuando p → 1. | No toca p → 2. | [RESUMEN] |
| **Bobkov 2026 (arXiv:2604.01138), Lemma 2.2** | En rectángulos: si p_n → p, a_n → a, λ_n → λ, las autofunciones normalizadas (extendidas por reflexión) convergen **en C^1** a una autofunción, salvo subsucesión. | **C^1**. Sin tasa. | [LEÍDO, p. 6] |
| Barbatis–Lamberti 2016 (Israel J. Math. 215, 1011–1024, DOI 10.1007/s11856-016-1400-z), Thm 9, según Bobkov Lemma 2.4 | Ω de clase C^{1,α}: p ↦ λ_1(p;Ω) es C^1 y ∂_p λ_1 = ∫|∇v|^p ln|∇v| − λ_1 ∫|v|^p ln|v| (Bobkov advierte que la fórmula original trae un factor p de más). Es nuestro G para el primer autovalor. | Derivada de λ_1; solo primer autovalor. | Bobkov [LEÍDO, p. 7]; B–L no abierto |

**Respuesta.** Convergencia C^1 (por subsucesiones) sí: Lindqvist Thm 6.3 (local, primera autofunción) y Bobkov Lemma 2.2 (rectángulos, cualquier autofunción). **Tasas: no encontré ninguna** para autofunciones, ni para autovalores superiores; para λ_1 solo la derivabilidad C^1 de Barbatis–Lamberti. Una búsqueda extendida de "expansión de autovalores superiores del p-Laplaciano cerca de p = 2" no devolvió nada aparte de Bobkov 2026. Nuestro teorema de pendientes (valores críticos de G) parece nuevo para autovalores superiores.

---

## 5. Estimaciones de segundo orden uniformes en p (pregunta 5)

### 5.1 Cianchi–Maz'ya 2018

A. Cianchi, V. Maz'ya, *Second-order two-sided estimates in nonlinear elliptic problems*, Arch. Ration. Mech. Anal. 229 (2018), 569–599, DOI 10.1007/s00205-018-1223-7. Leí el preprint arXiv:1703.07446v1 (título "Second-order L²-regularity in nonlinear elliptic problems"); la numeración puede diferir de la versión publicada.

- Marco: −div(a(|∇u|)∇u) = f, a ∈ C^1(0,∞), −1 < i_a ≤ s_a < ∞ con i_a = inf t a'/a, s_a = sup t a'/a. p-Laplaciano: i_a = s_a = p − 2.
- **Theorem 2.1 (local)** [LEÍDO, p. 3]: Ω abierto cualquiera, n ≥ 2, f ∈ L²_loc, u solución local generalizada. Entonces a(|∇u|)∇u ∈ W^{1,2}_loc(Ω) y
  ‖a(|∇u|)∇u‖_{W^{1,2}(B_R)} ≤ C ( ‖f‖_{L²(B_{2R})} + R^{−n/2} ‖a(|∇u|)∇u‖_{L¹(B_{2R})} ),  **C = C(n, i_a, s_a)**.
- **Theorem 2.3 (global, Ω convexo)** [LEÍDO, p. 4]: Dirichlet o Neumann homogéneo, f ∈ L²: C_1‖f‖_{L²} ≤ ‖a(|∇u|)∇u‖_{W^{1,2}(Ω)} ≤ C_2‖f‖_{L²}, C_1 = C_1(n, s_a), C_2 = C_2(Ω, i_a, s_a).
- **Theorem 2.4 (global, dominios mínimamente regulares)** [LEÍDO, pp. 4–5]: Ω Lipschitz con ∂Ω ∈ W²L^{n−1,∞} (n ≥ 3) o W²L^{1,∞}log L (n = 2) y una condición de pequeñez (2.11)/(2.12) sobre la segunda forma fundamental; misma conclusión. Basta ∂Ω ∈ W^{2,n−1} (Remark 2.6).
- **Dependencia en p**: enunciada como C(n, i_a, s_a), o sea C(n, p). **No se afirma uniformidad.** La infiero de la prueba: en el Lemma 3.1 [LEÍDO, pp. 6–8] la constante es min ψ(i_a, ω, H) con ψ estrictamente creciente en ϑ ≥ −1 y solo se usa ϑ_u ≥ i_a; es decir, sirve cualquier cota inferior de i_a mayor que −1. El resto de las constantes son C(n, i_a), C(n, s_a) del mismo tipo. Para p ∈ [3/2, 3] se toma i_a = −½, s_a = 1. **[inferido de la demostración, no afirmado por los autores]**
- Aplicación a la caja: U (reflexión impar) resuelve −Δ_p U = λ|U|^{p−2}U en R^n con lado derecho acotado ⇒ |∇U|^{p−2}∇U ∈ W^{1,2}_loc con cota uniforme en p. Cubre cambio de signo.
- **u ∈ W^{2,2}** [LEÍDO, Remark 2.7, p. 5]: vale si inf_{[0,M]} a > 0 (o sea p ≤ 2) y hay cota del gradiente; "these conclusions may fail if (2.15) is dropped", con el ejemplo u = |x_1|^β para p grande. Para p ≤ 2 es elemental: ∇u = |V|^{(2−p)/(p−1)}V con V = |∇u|^{p−2}∇u, así que |D²u| ≤ C|∇u|^{2−p}|DV| ≤ C M^{2−p}|DV|, uniforme en p ∈ [3/2, 2] [cálculo mío].

### 5.2 W^{2,2} y W^{2,q} para p > 2 cerca de 2

- **Mercuri–Riey–Sciunzi 2016** (SIAM J. Math. Anal. 48, 2059–2075, DOI 10.1137/16M1058546; arXiv:1601.07211v2) [LEÍDO, pp. 1–5, 7–10, 14–16]:
  - Prop. 1.1: −Δ_p u = f en Ω suave, u = 0 en ∂Ω, **∇u ≠ 0 en ∂Ω**, f ∈ W^{1,r}, r > n. Para todo β < 1: ∫_Ω |∇u|^{p−2−β}|D²u|² < C_β(n,p,f). "This implies in particular u ∈ W^{2,2}(Ω) if 1 < p < 3. Note that no sign assumption on u nor on the source term f is required." (Remite a Damascelli–Sciunzi 2004, Cor. 2.1.)
  - Prop. 1.2: p > 2, 1 ≤ q < (p−1)/(p−2): ∫_Ω f² / |∇u|^{(p−2)q} ≤ C(n,p,q,f).
  - **Thm 1.3**: si |p − 2| < 1/C(n,q) (C(n,q) = constante de Calderón–Zygmund ‖D²w‖_q ≤ C(n,q)‖Δw‖_q), entonces u ∈ W^{2,q}(Ω) (para p > 2 además q < (p−1)/(p−2)); en consecuencia, para todo γ ∈ (0,1) hay p_1 < 2 < p_2 con u ∈ C^{1,γ}(Ω̄) para p ∈ (p_1,p_2).
  - **Thm 1.4** (lo que nos toca): −Δ_p u = f(u), u = 0 en ∂Ω, **sin suponer ∇u ≠ 0 en ∂Ω**; para p > 2, f localmente Lipschitz con H1) f(t)/(|t|^{k−1}t) → γ > 0 cuando t → 0 y H2) f(0) = 0, f(t)t > 0. Misma conclusión W^{2,q} si max{2(k+1)/k, q} < (p−1)/(p−2). Los autores lo aplican explícitamente a la **segunda autofunción** (k = p−1): u_2 ∈ W^{2,q} si p < min{2 + 1/C(n,q), 1 + √2}. Motivación textual: "if … we consider a sign-changing solution whose nodal line touches the boundary, then necessarily, at the touching point, the gradient of u vanishes. This is the case when the second eigenfunction…".
  - Herramientas para Thm 1.4 (p > 2): Prop. 4.1: ∫ |∇u|^{p−2−β}|D²u|² **u²** ≤ C(β,p,n,f), β ∈ [0,1). Prop. 4.2: ∫ |u|^{2(k+1)} / |∇u|^{(p−2)s} ≤ C para 1 ≤ s < (p−1)/(p−2). Prop. 4.3: ∫ (|f(u)|/|∇u|^{p−2})^r ≤ C si max{2(k+1)/k, r} < (p−1)/(p−2).
  - Para 1 < p ≤ 2 la prueba es explícita: ‖D²u‖_q ≤ C(n,q)‖f |∇u|^{2−p}‖_q / (1 − C(n,q)(2−p)); con la cota Lipschitz uniforme M esto es **uniforme en p** [se lee de la prueba, p. 10].
  - Dependencia en p para p > 2: "C(n,p,q,f)", no se afirma uniformidad cuando p → 2⁺; plausible pero hay que verificarla.
  - Dominio: "bounded smooth domain" y condición de Dirichlet (usan Calderón–Zygmund global). En la caja, por reflexión, habría que rehacerlo en el toro o localmente.
- **Montoro–Muglia–Sciunzi 2025** (Calc. Var. 64, DOI 10.1007/s00526-024-02902-6; arXiv:2305.08447) [LEÍDO, pp. 1–2]: Ω de clase C³, f ∈ W^{1,1} ∩ L^q, q > N, Dirichlet o Neumann: V_α = |∇u|^{α−1}∇u ∈ W^{1,2}(Ω) para α > (p−1)/2; corolario: u ∈ W^{2,2}(Ω) si p < 3. Thm 1.3: si además |f| ≥ τ > 0 y p ≥ 3, u ∈ W^{2,q}, q < (p−1)/(p−2). Sin dependencia explícita en p.
- Damascelli–Sciunzi 2004 (J. Differential Equations 206, 483–515, DOI 10.1016/j.jde.2004.05.012): origen de las estimaciones pesadas; no lo abrí (lo cubre otro revisor) [MEMORIA + lo que cita MRS].
- Balci–Cianchi–Diening–Maz'ya (arXiv:2102.09423) y Cianchi–Maz'ya sistemas (arXiv:1810.08144): descargados, no los leí en detalle; extienden 5.1 a sistemas.

**Respuesta a la pregunta 5.** (i) |∇u|^{p−2}∇u ∈ W^{1,2} con lado derecho L²: probado (Cianchi–Maz'ya), constante C(n, i_a, s_a); uniforme en p cerca de 2 por inspección de la prueba, no por afirmación. (ii) u ∈ W^{2,2} para p < 3: probado en varias versiones (lado derecho W^{1,1} ∩ L^q o f(u)); para p ≤ 2 uniforme y elemental; para 2 < p < 3 uniformidad no afirmada. (iii) Más fuerte: W^{2,q} con q grande para |p−2| pequeño (MRS), incluyendo autofunciones que cambian de signo.

**Qué aporta a (N):** MRS Prop. 4.2 es (N) con peso |u|^{2p} y exponente hasta casi p−1. **Qué le falta:** el peso se anula justo en los puntos críticos nodales, que es donde está nuestra dificultad; y la uniformidad de C(p,n,f) cuando p → 2⁺.

---

## 6. Dominios generales y rastreo 2015–2026 (pregunta 6)

### 6.1 Hasta el borde

- **Lieberman 1988**, *Boundary regularity for solutions of degenerate elliptic equations*, Nonlinear Anal. 12 (1988), 1203–1219, DOI 10.1016/0362-546X(88)90053-3. **No lo pude abrir.** [MEMORIA]: Theorem 1: Ω acotado con ∂Ω ∈ C^{1,α}, estructura tipo p-Laplaciano con exponente m (= p − 2) > −1, |B| de crecimiento natural, dato de Dirichlet φ ∈ C^{1,α}, u acotada (|u| ≤ M_0) ⇒ u ∈ C^{1,β}(Ω̄) con β y la norma dependientes de (α, Λ/λ, m, n, M_0, datos, Ω). Theorem 2: problema conormal. La dependencia es "en m", no afirma uniformidad. Lo único [LEÍDO] es la frase de Lieberman 1991, p. 320: esos dos teoremas "remain valid with our conditions (1.10a-d)", lo que daría dependencia vía (δ, g_0), pero el enunciado de borde está omitido.
- **Antonini 2026, Thm 1.2 y Cor. 1.4** [LEÍDO, pp. 3–4]: ∂Ω ∩ U de clase **C^{1,α}**, g ∈ C^{1,α}, f ∈ L^d, d > n ⇒ u ∈ C^{1,β}(Ω̄ ∩ U') con β = β(n, λ, Λ, i_a, s_a, α, d, L_Ω) y cota explícita; "the dependence … enters only through upper bounds". Es la referencia citable para "C^{1,β} global uniforme en p" en dominios C^{1,α}. Para el problema de autovalores hay que entrar con f = λ|u|^{p−2}u ∈ L^∞ (previa cota L^∞ uniforme, p. ej. Lindqvist Lemma 4.1).
- **Lipschitz global con menos regularidad**: Cianchi–Maz'ya, *Global Lipschitz regularity for a class of quasilinear elliptic equations*, Comm. PDE 36 (2011), 100–133, DOI 10.1080/03605301003657843, y los trabajos que Antonini cita como [33–36]: cota global de ‖∇u‖_∞ para dato de borde cero con f ∈ L^{n,1}, en dominios convexos o con ∂Ω ∈ W²L^{n−1,1}. [Cita por Crossref; hipótesis leídas en Cianchi–Maz'ya 2017, Remark 2.6, y en Antonini p. 9; enunciado exacto no abierto.]
- En polígonos/cajas generales no hay C^{1,α} hasta el vértice en general; en la caja la reflexión impar lo evita.

### 6.2 Rastreo 2015–2026 ("uniforme en p", "estable cuando p → 2")

| Trabajo | Relevancia | Evidencia |
|---|---|---|
| Mercuri–Riey–Sciunzi 2016 | Ver 5.2. El más cercano a nuestro problema. | [LEÍDO] |
| Pimentel–Rampasso–Santos 2020 (Nonlinearity 33, 3050–3061; arXiv:2005.10941) | −Δ_p u = f ∈ L^∞, p > 2 cerca de 2: C^{1,α} para cada α < 1 fijo si p − 2 < ε(d, α), por "estabilidad secuencial" hacia funciones armónicas. | [LEÍDO, abstract e intro]; resumen también en Lee–Lee |
| **Lee–Lee, arXiv:2609.09966 (2026)** | Thm 1.2: conjetura C^{p'} para p ∈ (2, 2+ε_d). Thm 1.3: p-armónicas en C^{1,β}, β = 1/(p−1) + c(p−2), c < ½. Cor. 1.4: lim_{p→2+} (α_opt(d,p) − 1/(p−1))/(p−2) = ½. Método: normalización por exceso de gradiente en un punto crítico, reemplazo armónico h_ε, **corrector w_ε = (v_ε − h_ε)/ε → w con −Δw = div(Dh log|Dh|)** (Lemma 3.2), rigidez armónica (el caso de igualdad es h = xᵀHx, H simétrica sin traza), "uniform gap" para el coeficiente μ(H). Constantes C(d,p,c), no uniformes declaradas. Solo p > 2 y solo cotas superiores. | [LEÍDO, pp. 1–9] |
| Sobral–Teixeira–Urbano, arXiv:2610.13137 (2026) | Regularidad cualitativa C^{1,γ} de todas las soluciones ⇒ estimaciones uniformes C^{1,β}, β < γ (p > 2 fijo). Compacidad + mejora de planitud a escalas variables. | [LEÍDO, abstract] |
| Antonini 2026; Ok 2026 | Ver 2.3. | [LEÍDO] |
| Araújo–Teixeira–Urbano 2017/2018 (Adv. Math. 316; IMRN) | Conjetura C^{p'} en el plano; esquema de reducción. | Vía Lee–Lee [LEÍDO] |
| Cianchi–Maz'ya 2018; Montoro–Muglia–Sciunzi 2025 | Ver sec. 5. | [LEÍDO] |
| arXiv:2612.23646 (C^{1,α} de borde para el sistema p-Laplaciano), arXiv:2612.05326 (C^{p'} para exponentes grandes), arXiv:2601.11495 (C^{1,α} global Musielak–Orlicz) | Aparecieron en la búsqueda; no los abrí. | [RESUMEN] |

**¿Algo resuelve (N) o el problema local?** **No.** Todo lo encontrado son cotas superiores (regularidad) o versiones de (N) con peso que se anula en el conjunto nodal. No encontré ninguna continuación única cuantitativa uniforme cuando p → 2.

---

## 7. Aparte: qué sugiere esto para (N) (ideas mías, no verificadas)

Lo marco como especulativo. No demostré nada de esta sección.

### 7.1 Por qué aparece la barrera exp(−c/|p−2|) y cómo podría evitarse

Tratar Δ_p como perturbación aditiva de Δ de tamaño |p−2| con error log-Lipschitz pierde un factor (1 + C|p−2|) por escala diádica; tras J escalas la deriva es C|p−2|J, lo que controla hasta r ≈ exp(−c/|p−2|). Pero el problema de autovalores es **invariante por escala**: si u resuelve −Δ_p u = λ|u|^{p−2}u y u(0) = 0, entonces v_r(x) = u(rx)/N_r resuelve −Δ_p v_r = λ r^p |v_r|^{p−2} v_r, para cualquier normalización N_r. Entonces se puede aplicar *en cada escala, desde cero* un lema de compacidad con p → 2, sin acumular error:

- **Lema de tres anillos (L. Simon) perturbado.** Para h armónica, i ↦ log ‖h‖_{L²(B_{2^i})} es convexa (suma de exponenciales por grados), con ganancia estricta lejos de grados enteros: si ‖h‖_{B_2} ≥ 2^{d+n/2}‖h‖_{B_1} con d no entero, entonces ‖h‖_{B_4} ≥ 2^{d+n/2+η}‖h‖_{B_2}. Por compacidad (cota L^∞–L² uniforme en p: Lieberman Thm 1.2; cota C^{1,β} uniforme: Lieberman Thm 1.7) lo mismo vale, sin la η, para soluciones de −Δ_p v = μ|v|^{p−2}v con |p−2| < ε_0(d) y μ acotado.
- **Consecuencia.** Contrarrecíproco: crecimiento lento en la escala grande ⇒ crecimiento lento en la escala chica. En la escala r_0 fija, u_j ≈ e ≈ cuadrática, crecimiento ≈ 2^{2+n/2} < 2^{2+δ+n/2}. Por inducción, **duplicación uniforme en todas las escalas**: ‖u_j‖_{L²(B_{2r})} ≤ 2^{2+δ+n/2}‖u_j‖_{L²(B_r)} para todo r ≤ r_0, uniforme en p cerca de 2. Esto es una continuación única cuantitativa uniforme, sin pérdida exponencial.
- **Blow-ups.** Los límites de v_{r_j} con p_j → 2, r_j → 0 son armónicos enteros con crecimiento entre grados < 3 en infinito y orden de anulación > 1 en 0 (lo segundo en el sub-caso (a) viene gratis de la imparidad respecto de las dos caras), es decir polinomios armónicos homogéneos de grado 2.

### 7.2 Sub-caso (a): cero común exacto en el borde de la caja

Tras la reflexión, u_j es impar respecto de {x_1 = 0} y {x_2 = 0}, así que todo blow-up es armónico, impar en x_1 y x_2, de grado 2: **h = c x_1 x_2, c ≠ 0** (vale en cualquier dimensión; en n ≥ 3 la arista {x_1 = x_2 = 0} es entera de ceros comunes exactos y se puede centrar en cualquiera de sus puntos). Entonces |∇h| = |c| dist(x, arista) y, para p cerca de 2 y toda escala, |∇u_j(x)| ≥ c' N_r / r en el anillo correspondiente, con N_r ≥ c r^{2+δ}. Daría |∇u_j(x)| ≥ c dist(x, arista)^{1+δ} en un entorno de tamaño fijo: **la forma fuerte de (N)** (γ fijo < 2/(1+δ)), y de paso que no hay otros puntos críticos cerca. Para los pies de líneas nodales el punto base z_j (cero de ∂_1 u_j sobre la cara) depende de p pero es un cero común exacto y el argumento es el mismo, usando solo imparidad en x_1 y la cota de crecimiento.

### 7.3 Sub-caso (b): cruce interior con silla en nivel τ ≠ 0

Sea x_j el punto crítico de u_j cerca del cruce (existe por grado) y w = u_j − u_j(x_j), τ = u_j(x_j). El lado derecho reescalado es del orden λ r^p (1 + (|τ|/N_r)^{p−1}), despreciable mientras |τ|^{p−1} ≪ r^{p−2}:

- p < 2: se cumple para todo r ≤ 1 si τ es chico; el argumento de 7.1 corre en todas las escalas.
- p > 2: solo para r ≫ r_* = |τ|^{(p−1)/(p−2)}. Por debajo de r_* manda el término constante y el modelo es −Δ_p W ≈ ±1 con ∇W(0) = 0 (perfil tipo C^{p'}); ahí el lado derecho tiene signo y aplican las estimaciones tipo Damascelli–Sciunzi (∫|∇W|^{−(p−1)s} < ∞, s < 1), que alcanzan de sobra para la versión débil de (N) si las constantes son uniformes. El empalme en r ≈ r_* es la parte delicada.
- n ≥ 3: los blow-ups cuadráticos pueden ser degenerados (H singular) y haría falta estratificación.

### 7.4 El modelo exacto en el plano

La fórmula de Iwaniec–Manfredi (Rev. Mat. Iberoamericana 5 (1989), citada en Lee–Lee y PRS [LEÍDO]) α*(2,p) = (1/6)( p/(p−1) + √(1 + 14/(p−1) + 1/(p−1)²) ) cumple 1 + α*(2,p) = λ(p) de la tabla de Tolksdorf 1984, p. 128: lo comprobé numéricamente (p = 1.25: 3.257 vs 3.26; 1.5: 2.457 vs 2.46; 3: 1.729 vs 1.73; 4: 1.623 vs 1.62; 10: 1.452 vs 1.45; 100: 1.346 vs 1.35). Es decir, la solución p-armónica "tipo x_1x_2" (cero en los dos ejes) es r^{λ(p)}φ(θ) con **λ(p) = 2 − (p−2)/2 + O((p−2)²)** (dλ/dp(2) = −½, calculado numéricamente). Para este modelo |∇u| ≈ r^{λ(p)−1} y la forma fuerte de (N) vale con γ < 2/(λ(p)−1) ≈ 2. Coincide con el exponente K-cuasiconforme de Mercuri pero con dependencia explícita en p. [La identificación de ambas fuentes es mía.]

### 7.5 Forma no divergente (idea de MRS)

Dividiendo por |∇u|^{p−2}: −Δu − (p−2) Δ_∞u/|∇u|² = λ u (|u|/|∇u|)^{p−2}. El operador de la izquierda es uniformemente elíptico, perturbación de tamaño |p−2| de −Δ **sin peso degenerado**; el lado derecho es inofensivo en los puntos críticos nodales (|u| ≲ r|∇u|) y solo es singular en máximos/mínimos, donde f tiene signo. La linealización en esta forma tiene coeficientes de primer orden ~ |p−2| |D²u|/|∇u| ~ |p−2|/dist(x, Z_u): crítico de Hardy pero con constante pequeña. Con Hardy en W^{1,q} (q < 2 = codimensión del conjunto crítico) + Calderón–Zygmund se cerraría un argumento de unicidad local en W^{2,q}, **si** se tiene la no degeneración invariante por escala r|D²u| ≲ |∇u| cerca de Z_u, que es lo que daría 7.1–7.2. Reemplaza (N) por una condición invariante por escala. No lo verifiqué.

---

## 8. Qué leer / qué intentar primero

1. **Mercuri–Riey–Sciunzi 2016** (arXiv:1601.07211), Secciones 2 y 4: estimaciones pesadas para autofunciones que cambian de signo cerca de p = 2; ver si las constantes de Prop. 4.1–4.3 son uniformes cuando p → 2⁺ y si la forma no divergente evita (N).
2. **Lee–Lee 2026** (arXiv:2609.09966), Secciones 3–6: plantilla de blow-up con p → 2 y corrector −Δw = div(Dh log|Dh|). Ver si su Lemma 6.3/6.4 (régimen casi crítico / no degenerado) se puede dar vuelta para cotas inferiores.
3. Intentar el **lema de tres anillos uniforme en p** (7.1) en el sub-caso (a) con n = 2: es corto, usa solo Lieberman Thm 1.2 y 1.7 y la homogeneidad.
4. Para el artículo: enunciar el Lema 2.2 con C^{1,β} y agregar la media frase sobre (1.10c); citar Antonini 2026 para dominios C^{1,α}.
5. Confirmar en el PDF de Serrin el número de teorema para p = n.
6. Si se quiere W^{1,2} uniforme del campo de tensiones: Cianchi–Maz'ya Thm 2.1 con la observación de monotonía en i_a (5.1).

## 9. PDFs que no pude abrir (convendría que un humano los consiga)

Hosts que respondieron "fuera de la red permitida": projecteuclid.org, archive.ymsc.tsinghua.edu.cn, www.ams.org. No insistí.

| Documento | DOI | Para qué |
|---|---|---|
| Serrin 1964, Acta Math. 111, 247–302 | 10.1007/BF02391014 (acceso abierto en Project Euclid) | Enunciado exacto de Theorem 1 y caso p = n |
| Lieberman 1988, Nonlinear Anal. 12, 1203–1219 | 10.1016/0362-546X(88)90053-3 | Enunciado de Theorems 1–2 (borde) y dependencia de constantes |
| Danielli–Petrosyan 2006, Math. Res. Lett. 13, 667–681 | 10.4310/MRL.2006.v13.n4.a14 | Lemmas 2.5 y 2.8: estimaciones uniformes para μ ≤ p−1 ≤ 1/μ |
| Damascelli–Sciunzi 2004, J. Differential Equations 206, 483–515 | 10.1016/j.jde.2004.05.012 | Cor. 2.1 y dependencia en p de las estimaciones pesadas |
| Lindqvist 1987, J. Math. Anal. Appl. 127, 93–102 | 10.1016/0022-247X(87)90142-9 | Qué prueba exactamente (y el "flaw") |
| Huang 1997, Proc. AMS 125, 3347–3354 | 10.1090/S0002-9939-97-03961-0 | Topología de la convergencia de autofunciones |
| Barbatis–Lamberti 2016, Israel J. Math. 215, 1011–1024 | 10.1007/s11856-016-1400-z | Thm 9 (derivada de λ_1 en p) |
| Fan 2007, J. Differential Equations 235, 397–417 | 10.1016/j.jde.2007.01.008 | Dependencia en (p^−, p^+) |
| Diening–Stroffolini–Verde 2009, Manuscripta Math. 129, 449–481 | 10.1007/s00229-009-0277-0 | Constantes en términos de las características de φ |
| Cianchi–Maz'ya 2018 (versión publicada), ARMA 229, 569–599 | 10.1007/s00205-018-1223-7 | Cotejar numeración con el preprint leído |
| Cianchi–Maz'ya 2011, Comm. PDE 36, 100–133 | 10.1080/03605301003657843 | Lipschitz global en dominios convexos |
| Lieberman 1992, Banach Center Publ. 27, 295–308 (survey del mismo tema) | 10.4064/-27-2-295-308 | Posible enunciado de los resultados de borde con la función g |
