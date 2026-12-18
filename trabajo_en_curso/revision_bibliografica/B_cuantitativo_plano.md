# Informe B — Continuación única cuantitativa y puntos críticos para ecuaciones tipo p-Laplaciano en el plano

Revisor B. Fecha: 2026-12-18.
Textos descargados (arXiv): `/tmp/claude-0/s/479549381670/scratchpad/revision/B_dl/` (un `.pdf` y un `.txt` por identificador arXiv).

Niveles de evidencia: **[LEÍDO]** = leí el texto (indico sección); **[RESUMEN]** = solo abstract, snippet de búsqueda o cita de segunda mano en un paper que sí leí (digo cuál); **[MEMORIA]** = lo recuerdo, no lo pude abrir. Lo que es deducción mía y no está enunciado en ningún paper va marcado **[INFERENCIA]**.

Acceso: en esta sesión solo responden `arxiv.org` y `api.crossref.org`. Están bloqueados (curl y WebFetch) `ams.org`, `numdam.org`, `acadsci.fi`, `ems-ph.org`, por lo que los clásicos de 1983–2001 que no están en arXiv NO los pude leer; lo que digo de ellos es [RESUMEN] o [MEMORIA]. Lista con DOI al final (§9).

---

## 0. Conclusiones en una página

1. **No encontré ningún resultado que pruebe (N), ni el problema local, ni una continuación única cuantitativa uniforme cuando p → 2 para autofunciones del p-Laplaciano** (ni para −Δ_p u = f(u) con cambio de signo). Hasta junio de 2026 la propia continuación única *cualitativa* para autofunciones planas figuraba como abierta (Bobkov, arXiv:2602.01210, nota al pie 2; arXiv:2606.31305, introducción) [LEÍDO esas líneas]; los preprints de Mercuri (sept./nov. 2026) son lo primero, y no son uniformes en p.
2. **Guo–Kar (2016)** da orden de anulación cuantitativo, pero para **otra ecuación**: div(|∇u|^{p−2}∇u) + W·|∇u|^{p−2}∇u = 0 (deriva de primer orden, homogénea de grado p−1 en ∇u) y div(σ|∇u|^{p−2}∇u) = 0. **No admite término de orden cero ni lado derecho f(u).** Sí cubre cambio de signo. Las constantes "dependen solo de p, q"; el paper no afirma uniformidad en p, pero inspeccionando la demostración todo es continuo en p cerca de 2 (K = p/2 → 1) [INFERENCIA]. Su mecanismo (F = h∘φ·e^ω + tres círculos) sí alcanza para acotar la medida de {|∇u| < ε}, combinado con una desigualdad tipo Remez (§4.4) [INFERENCIA].
3. **La pregunta del punto 4 tiene respuesta afirmativa "por combinación"**: para una solución R de un sistema de Beltrami *homogéneo* con |μ|+|ν| ≤ k y coeficientes de orden cero acotados en L^q (q>2), vale R = e^{s}·F∘χ con ‖s‖_∞ ≤ C(k, q, cotas); de ahí |{z ∈ B_{1/2} : |R| < ε·sup_{B_{1/2}}|R|}| ≤ C ε^{c/(NK)}, con N el índice de duplicación, y por lo tanto ∫_{B_{1/2}} |R|^{−γ} ≤ C para γ < c/(NK). Ningún paper lo enuncia exactamente así; las piezas están en Guo–Kar (Thm 3.1, Prop. 3.3), Zhu 2025 (Prop. 2.3), De Philippis–Guerra–Tione 2024 (Thm 1.4, que es literalmente una cota de potencia negativa integrable con constantes controladas por una cota inferior de la norma) y Alessandrini–Nesi 2009 (A_∞). **El obstáculo para (N) no es esta parte: es el término inhomogéneo λ|u|^{p−2}u** (o, en el lenguaje de Mercuri, la comparación entre h_p y R = h_p − v u_p).
4. **Hallazgo nuevo más relevante (10 días de antigüedad):** J. Oh, *Sharp regularity of p-harmonic functions near p = 2*, arXiv:2612.13058 (8 dic. 2026). Es el primer resultado que encontré con **constantes uniformes cuando p ↓ 2 sobre la estructura en puntos críticos**: en un punto crítico los reescalados de orden 1+γ(p) convergen a una solución homogénea plana, con tasa (r/s)^{c(p−2)} y constantes que dependen solo de n. Es para funciones **p-armónicas** (sin lado derecho), p > 2. De sus desigualdades diferenciales (4.3)–(4.5) se deduce, creo, una cota inferior uniforme |∇h(x)| ≥ c|x−x_0|^{γ(p)} en una silla no degenerada [INFERENCIA, a verificar], que es exactamente el "problema local" del brief para p-armónicas. Falta el lado derecho.
5. **Esquinas:** el exponente del sector de apertura π/2 es explícito y coincide con el exponente óptimo de Iwaniec–Manfredi: k(2,p) = 1+γ(p) = (7p−6+√(p²+12p−12))/(6(p−1)) = 2 − (p−2)/2 + O((p−2)²) (Lundström–Singh 2023, (1.5), y Oh (1.2)) [LEÍDO]. Las cotas de crecimiento existen con constantes c(ν,p) sin uniformidad declarada. Tolksdorf 1983 y Dobrowolski 1989 no los pude abrir.
6. Granlund–Marola (los tres): resultados **cualitativos y condicionales**; no aportan a (N).

---

## 1. Guo–Kar: estimaciones cuantitativas de unicidad (PRIORIDAD MÁXIMA)

**Cita.** C.-Y. Guo, M. Kar, *Quantitative uniqueness estimates for p-Laplace type equations in the plane*, Nonlinear Anal. 143 (2016), 19–44, DOI 10.1016/j.na.2016.04.015; arXiv:1512.00673v2. **[LEÍDO completo]** (`B_dl/1512.00673.txt`).

### 1.1 Qué ecuación exactamente

- (1.1): div(|∇u|^{p−2}∇u) + W·(|∇u|^{p−2}∇u) = 0 en R², 1<p<∞, W campo real **localmente Lipschitz** con ‖W‖_{L^q(R²)} ≤ M̃, q ≥ max{p,2}.
- (1.10): div(σ|∇u|^{p−2}∇u) = 0, σ localmente positiva y localmente Lipschitz.
- **No hay término de orden cero** V|u|^{p−2}u, ni lado derecho f(u). El término inferior es q_3·F en la ecuación de Beltrami (lineal en F), que es lo que mantiene el sistema *homogéneo*. La ecuación de autovalores NO está cubierta. Mercuri II lo dice igual (p. 2: "Our results therefore include strong unique continuation in this case, also in the presence of a zeroth-order term") [LEÍDO].
- Cambio de signo: sí; no se asume signo de u (las constantes son soluciones; los enunciados son sobre v − v(z_0)).

### 1.2 Enunciados

**Theorem 1.1** (cuantitativo en infinito). u ∈ W^{1,p}_loc(R²) solución débil de (1.1), W localmente Lipschitz.
- (i) q > max{2,p}: si ‖u‖_∞ ≤ C_0, |∇u(0)| = 1, ‖W‖_{L^q} ≤ M̃, entonces inf_{|z_0|=R} sup_{|z−z_0|<1} |u(z)| ≥ exp(−C R^{1−2/q} log R) para R ≫ 1, con C = C(p,q,M̃,C_0).
- (ii) q = p > 2: lo mismo con exponente R^{1−2/p}.
- (iii) q = 2, 1<p≤2: si ‖u‖_∞ ≤ C_0, ‖∇u‖_{L^p(B_1)} ≥ 1, ‖W‖_{L²} ≤ M̃: cota inferior R^{−C}; con crecimiento polinomial |u| ≤ |z|^m: C_1 exp(−C_2 (log R)²).

**Theorem 1.2** (SUCP con deriva): si |v(z) − v(z_0)| ≤ C_N|z−z_0|^N para todo N, entonces v ≡ v(z_0). **Theorem 1.3**: lo mismo para (1.10). **Theorem 5.4**: para 1<p≤2 basta σ ∈ L^∞ (p=2) o C^{0,α} (p<2).

**Los enunciados locales, que son los que importan para nosotros:**

- **Theorem 3.1 (representación).** F = |G|^{(p−2)/2} G, G = v_x − i v_y, cumple ∂_{z̄}F = q_1 ∂_zF + q_2 \overline{∂_zF} + q_3 F en B_8, con
  q_1 = −½[(p−2)/(p+2) + (p−2)/(3p−2)]·(F̄/F), q_2 = −½[(p−2)/(3p−2) − (p−2)/(p+2)]·(F/F̄), q_3 = −(2p/(3p−2))[A_1(1+F̄/F) + iA_2(1−F̄/F)].
  Entonces **F(z) = h(φ(z)) e^{ω(z)}**, φ K-cuasiconforme, h holomorfa, ω = T(g) transformada de Cauchy de g ∈ L^δ(B_8), δ ∈ [2, min{p_0,q}).
- **Remark 3.2.** k = ‖q_1‖_∞+‖q_2‖_∞ = (p−2)/(p+2) si p ≥ 2; = (2−p)/(3p−2) si 1<p≤2; p_0 = 1+1/k; K = (1+k)/(1−k). [Cuenta mía: K = p/2 si p ≥ 2, K = p/(2(p−1)) si p ≤ 2; K → 1 cuando p → 2.]
- **Proposition 3.3 (tres círculos de Hadamard para cuasirregulares).** Si φ: B_8 → R² es K-cuasirregular, para r ∈ (0,1/4) existe θ = E/log(E'/r) ∈ (0,1), E, E' dependientes solo de K, con
  ‖φ‖_{L^∞(B_1)} ≤ C (r^{−1}‖φ‖_{L²(B_{r/2})})^θ ‖φ‖_{L²(B_7)}^{1−θ}.
  (Demostración: factorización de Stoilow + cuasisimetría C_0^{−1}|x−y|^{1/α} ≤ |f(x)−f(y)| ≤ C_0|x−y|^α + Hadamard clásico.)
- **Lemma 3.4 (Caccioppoli).** ∫_{B_r}|∇v|^p ≤ C(p)‖A‖^p_{L^p(B_8)}(ρ−r)^{−p}‖v‖^p_{L^∞(B_ρ)}.
- **Theorem 3.5 (orden máximo de anulación, q > max{p,2}).** v solución real de div(|∇v|^{p−2}∇v) + A·|∇v|^{p−2}∇v = 0 en B_8, A Lipschitz, ‖A‖_{L^q(B_8)} ≤ M, M ≥ 1, ‖v‖_{L^∞(B_8)} ≤ C_0, sup_{B_1}|∇v| ≥ 1. Entonces
  ‖v‖_{L^∞(B_r)} ≥ C_0^{C_1} r^{C_2 log C_0} r^{C_3 M}  (así está impreso, (3.9)), con C_1, C_2, C_3 > 0 dependientes solo de p y q.
  En la demostración: ‖ω‖_{L^∞(B_8)} ≤ c(q,k) M, y la desigualdad intermedia (3.11) es en realidad una **desigualdad de tres círculos para el gradiente**:
  e^{−2CM}‖∇v‖^p_{L^∞(B_1)} ≤ C [r^{−2} e^{2CM} C²M^p r^{−p}‖v‖^p_{L^∞(B_r)}]^θ [C² e^{2CM} M^p‖v‖^p_{L^∞(B_8)}]^{1−θ}.
- **Theorem 4.2** (q = 2, 1<p≤2): ‖v‖_{L^∞(B_r)} ≥ C_1 C_0^{−C_2} r^{C_3 log C_0} r^{C_4 M²}, C_i = C_i(p). **Theorem 5.2**: análogo para div(A|∇v|^{p−2}∇v)=0 con A ≥ c_0 y M-Lipschitz.

### 1.3 Dependencia de las constantes en p

- **Lo que dice el paper:** "C_1, C_2, C_3 depending only on p and q"; "K and p_0 depending, explicitly, only on p". **No dice nada sobre uniformidad cuando p → 2.**
- **Lo que se ve en la demostración [INFERENCIA]:** los ingredientes son (a) Caccioppoli con c(p) ~ p^p; (b) invertibilidad del operador de Beltrami I − q_1 S − q_2 \overline{S} en L^δ para 1+k < δ < 1+1/k (Astala–Iwaniec–Saksman), con k → 0; (c) T: L^δ → L^∞, δ>2; (d) constantes de cuasisimetría (C_0, α) de un K-qc con K → 1; (e) estimación L^∞–L² interior para funciones A-armónicas de tipo 2 con elipticidad controlada por K. Todo es continuo en p y está acotado en un entorno de p = 2 (en p=2 se reduce a Kenig–Wang 2015). No veo ningún punto donde la constante explote cuando p → 2. **No lo verifiqué línea por línea con constantes explícitas.**

### 1.4 ¿Sirve para acotar la medida de {|∇u| < ε}?

- **Tal cual, no:** los teoremas acotan sup_{B_r}|v| en torno de un punto (orden de anulación), no la medida de subniveles de |∇v|.
- **Su maquinaria, sí [INFERENCIA]:** de F = h∘φ·e^ω con ‖ω‖_∞ ≤ cM se tiene e^{−cM}|h∘φ| ≤ |∇v|^{p/2} ≤ e^{cM}|h∘φ|. Para h holomorfa con índice de duplicación N (sup_{B_{4R}}|h| ≤ e^N sup_{B_R}|h|): número de ceros en B_{2R} ≤ CN (Jensen); h = P·g con g sin ceros y log|g| armónica (Harnack: osc_{B_R} log|g| ≤ CN); desigualdad de Pólya/Cartan/Remez para el polinomio P ⇒ |{ζ ∈ B_R: |h| < ε sup_{B_R}|h|}| ≤ C R² ε^{c/N}. Esto es exactamente la prueba de Zhu, Prop. 2.3 (§4.4). Con la distorsión de área de φ^{−1} (Hölder 1/K, o Astala 1994) queda
  |{z ∈ B_1 : |∇v|^{p/2} < ε sup_{B_1}|∇v|^{p/2}}| ≤ C ε^{c/(NK)}, C, c dependientes de (K, M).
  Como el exponente c/(NK) **no depende de p**, esto daría la forma *fuerte* de (N) (γ fijo), no solo la débil con exponente κ|p−2|.
- **Lo que le falta para (N):** que la ecuación de autovalores tenga la forma (1.1). Si uno escribe λ|u|^{p−2}u = W·|∇u|^{p−2}∇u con W = λ|u|^{p−2}u ∇u/|∇u|^p, entonces |W| = λ(|u|/|∇u|)^{p−1}, que **no** está en L^q, q>2, cerca de un punto crítico con u ≠ 0 (máximos, mínimos, silla a nivel no nulo: caso (b)). Cerca de un cero común (caso (a)) W sería acotado *si* se supiera de antemano |u| ≤ C|z−z_0||∇u|, que es justamente lo que hay que probar (el Gronwall radial de Mercuri II, §4). Además Guo–Kar piden W Lipschitz (solo para Lemma 2.1, F ∈ W^{1,2}; en §6 conjeturan que sobra).

### 1.5 Continuaciones de Guo–Kar

- **C.-Y. Guo, M. Kar, M. Salo**, *Inverse problems for p-Laplace type equations under monotonicity assumptions*, Rend. Istit. Mat. Univ. Trieste 48 (2016), 79–99; arXiv:1602.02591. [LEÍDO §2 y Apéndice A.3]. Theorem 2.3: continuación única *débil* para div(σ|A∇u·∇u|^{(p−2)/2}A∇u) = 0 en el plano, A, σ ∈ W^{1,∞} (citan Alessandrini–Sigalotti, Prop. 3.3). A.3: deducción del sistema de Beltrami para F_a = |f|^a f, f = σu_x − iσu_y. Observación útil (p. 3): "C(u) for nonconstant u is the set of zeros of a quasiregular map and hence has measure zero". Nada cuantitativo ni con orden cero.
- **M. Kar, J.-N. Wang**, *Size estimates for the weighted p-Laplace equation with one measurement*, Discrete Contin. Dyn. Syst. B 26 (2021), 2011–2024, DOI 10.3934/dcdsb.2020188. **No lo pude abrir** (no lo encontré en arXiv). [MEMORIA, no verificada]: las "size estimates" con una medición requieren precisamente que |∇u|^p sea un peso doubling/A_p con constantes controladas; es el candidato natural a contener, para div(σ|∇u|^{p−2}∇u)=0 en el plano, un enunciado del tipo "|∇u|^p ∈ A_∞ con constantes explícitas". **Conviene que un humano lo consiga.**
- **C. Mercuri**, arXiv:2609.34204 y 2611.06694: los cubre otro revisor. Solo anoto que II cita a Guo–Kar como el antecedente con deriva y que su lista de referencias no contiene ningún otro trabajo cuantitativo.
- No encontré ninguna otra continuación (búsquedas: "quantitative unique continuation p-Laplace plane", "vanishing order p-Laplacian eigenfunction", "doubling p-Laplace quasiregular", 2016–2026).

---

## 2. Los clásicos planos: gradiente complejo cuasirregular, puntos críticos, índice

Ninguno de estos está en arXiv; **no pude abrir ninguno**. Doy lo que se lee en papers que sí abrí.

### 2.1 Bojarski–Iwaniec 1987; Manfredi 1988

- B. Bojarski, T. Iwaniec, *p-harmonic equation and quasiregular mappings*, Banach Center Publ. 19 (1987), 25–38, DOI 10.4064/-19-1-25-38.
- J. J. Manfredi, *p-harmonic functions in the plane*, Proc. Amer. Math. Soc. 103 (1988), 473–479, DOI 10.1090/S0002-9939-1988-0943069-2.
- [RESUMEN, vía Guo–Kar §1 y §3.1, Guo–Kar–Salo §2, Mercuri II p. 2, Alessandrini–Sigalotti (snippet), Oh §1]: para u p-armónica en el plano, el gradiente complejo f = ∂_z u es cuasirregular (B–I para p > 2 con F = |∇u|^{(p−2)/2}∇u ∈ W^{1,2}_loc; Manfredi para todo 1<p<∞, "Theorem 1 and Corollary 1"), con K = max{p−1, 1/(p−1)} (Mercuri II p. 17, citando Iwaniec–Manfredi (13); snippet: "K-quasiregular gradient mapping with K = p−1"). Consecuencias: los puntos críticos de una p-armónica no constante son aislados (Manfredi, Cor. 1); continuación única.
- [MEMORIA] La ecuación es f_{z̄} = (1/p − 1/2)[(f̄/f) f_z + (f/f̄)\overline{f_z}], de donde |f_{z̄}| ≤ |1−2/p||f_z|, k = |p−2|/p, K = max{p−1, 1/(p−1)}. Es consistente con lo anterior.
- **Dependencia en p:** K → 1 cuando p → 2. **Orden cero / f(u):** no. **Cambio de signo:** sí (irrelevante: solo entra ∇u).
- **Sobre "|∇u| es A_∞/doubling" [INFERENCIA + referencias leídas]:** como f = F∘χ (Stoilow), log|f| = log|F|∘χ ∈ BMO_loc (BMO es invariante por cuasiconformes: Reimann 1974, Thm 4, citado como Theorem 3.4 en Alessandrini–Nesi 2009 [LEÍDO allí]); luego |∇u|^{−γ} ∈ L¹_loc para γ pequeño, con γ y la cota controlados por K y el índice de duplicación de |∇u| (§4.4). **Para funciones p-armónicas en el plano, entonces, la versión de (N) es esencialmente conocida, con constantes que dependen de p solo a través de K.** No conozco un paper que lo enuncie con esas palabras para p-armónicas (posible excepción: Kar–Wang 2021, no leído).

### 2.2 Iwaniec–Manfredi 1989

- T. Iwaniec, J. J. Manfredi, *Regularity of p-harmonic functions on the plane*, Rev. Mat. Iberoamericana 5 (1989), 1–19, DOI 10.4171/RMI/82. No abierto.
- [RESUMEN vía Oh (1.2), (1.9); Lee–Lee §1; Manfredi–Sobral–Teixeira–Urbano §1; Mercuri II p. 6]: regularidad óptima C^{1,γ(p)} con
  γ(p) = (p + √(p²+12p−12))/(6(p−1)) (forma de Oh (1.2), p>2), equivalente a (1/6)(p/(p−1) + √(1+14/(p−1)+1/(p−1)²)) (Lee–Lee). Método: transformación de hodógrafa cerca de puntos críticos. Cerca de un punto crítico, h = ∂_z u = χ^n con χ homeomorfismo cuasiconforme que se anula allí y n ≥ 1 entero, de modo que el índice de ∇u es −n (Mercuri II p. 6, citando I–M (12)–(15)).
- **Punto importante señalado por la literatura reciente:** "the proof in [13] does not provide the quantitative control of the C^{1,α*} norm" (Lee–Lee, p. 2) [LEÍDO]. Es decir, I–M es cualitativo; lo cuantitativo es de 2017–2026 (§6).
- **A (N):** da el modelo local (|∇u| ≈ |χ|^n, con |χ(z)| ≥ c|z−z_0|^{K}), una solución a la vez, sin uniformidad.

### 2.3 Alessandrini 1987 (Boll. UMI) y 1987 (Annali SNS)

- G. Alessandrini, *Critical points of solutions to the p-Laplace equation in dimension two*, Boll. Un. Mat. Ital. A (7) 1 (1987), 239–246. **Sin DOI en Crossref; no abierto.**
- [RESUMEN]: "gave local estimates on the number of critical points for all 1<p<∞, using real analytic methods" (intro de Alessandrini–Sigalotti, snippet); "The proof of Alessandrini involves a linear equation for log|∇u|" (Guo–Kar–Salo §2) [LEÍDO allí]. No pude ver el enunciado ni el número de teorema.
- [MEMORIA] La ecuación lineal es L(log|∇u|) = 0 fuera del conjunto crítico, con L = div(|∇u|^{p−2}(I + (p−2)ν⊗ν)∇·), ν = ∇u/|∇u|: en dimensión 2, log|∇u| es solución del linealizado. (Es la misma identidad que usan Bennewitz–Lewis y Lewis–Nyström–Poggi-Corradini para la medida p-armónica.) **Si esto es correcto, es otra vía hacia "log|∇u| ∈ BMO" sin Stoilow; habría que ver qué término extra aparece con lado derecho λ|u|^{p−2}u.** No verificado.
- G. Alessandrini, *Critical points of solutions of elliptic equations in two variables*, Ann. Scuola Norm. Sup. Pisa (4) 14 (1987), 229–256: caso lineal; es la base de los teoremas de conteo de Magnanini (survey arXiv:1604.00530, Thm 3.1) [LEÍDO el survey §3].

### 2.4 Alessandrini–Magnanini 1992 y 1994

- G. Alessandrini, R. Magnanini, *The index of isolated critical points and solutions of elliptic equations in the plane*, Ann. Scuola Norm. Sup. Pisa Cl. Sci. (4) 19 (1992), 567–589 (Numdam, bloqueado). No abierto.
- [LEÍDO en el survey de Magnanini, arXiv:1604.00530, Thm 3.2, atribuido a este paper]: para u armónica en Ω (y, en forma general, soluciones de a u_xx + 2b u_xy + c u_yy + d u_x + e u_y = 0, **sin término de orden cero**), con ℓ un campo unitario C¹ sobre Γ = ∂Ω de grado D: (a) si M es finito y u no tiene puntos críticos en Γ, Σ_{z_j ∈ Ω} m(z_j) ≤ M − D; (b) Σ m(z_j) ≤ [(M⁺+M⁻)/2] − D, donde M, M^± cuentan cambios de signo de u_ℓ en el borde.
- [RESUMEN vía Mercuri II p. 6–7]: para p = 2 y Δu = f(u), la fórmula del índice (índice −n) está en A–M, Theorem 3.5, "under assumptions which include the isolatedness of the critical points". O sea: **cubre lado derecho f(u) solo para p = 2 y suponiendo de antemano puntos críticos aislados.**
- G. Alessandrini, R. Magnanini, *Elliptic equations in divergence form, geometric critical points of solutions, and Stekloff eigenfunctions*, SIAM J. Math. Anal. 25 (1994), 1259–1268, DOI 10.1137/S0036141093249080: div(A∇u)=0 con A ∈ L^∞: u = U∘χ, U armónica, χ cuasiconforme; "puntos críticos geométricos" aislados con multiplicidad finita [LEÍDO en el survey §2.3].
- **A (N):** conteo topológico del número total (con multiplicidad) de puntos críticos interiores en términos de datos de borde. Para e_k = seno·seno y u cercana en C¹ esto fija cuántos puntos críticos hay, pero **no da cotas inferiores de |∇u|**. Y no cubre nuestro orden cero para p ≠ 2.

### 2.5 Alessandrini–Lupo–Rosset 1993; Alessandrini–Sigalotti 2001

- G. Alessandrini, D. Lupo, E. Rosset, *Local behavior and geometric properties of solutions to degenerate quasilinear elliptic equations in the plane*, Appl. Anal. 50 (1993), 191–215, DOI 10.1080/00036819308840193. No abierto. [LEÍDO en survey de Magnanini §2.4]: para div(A(|∇u|)∇u) = 0 con 0 < λ ≤ 1 + sA'(s)/A(s) ≤ Λ (incluye p-Laplaciano), el análisis local de puntos críticos (aislados, multiplicidad finita, estructura de líneas de nivel) se replica.
- G. Alessandrini, M. Sigalotti, *Geometric properties of solutions to the anisotropic p-Laplace equation in dimension two*, Ann. Acad. Sci. Fenn. Math. 26 (2001), 249–266 (acadsci.fi / afm.journal.fi, bloqueados). No abierto. [RESUMEN: abstract por snippet]: estudian puntos críticos y líneas de nivel de soluciones de div(|A∇u·∇u|^{(p−2)/2}A∇u) = 0 en dimensión 2 y obtienen generalizaciones del principio de comparación fuerte de Manfredi y del teorema de univalencia de Radó. Prop. 3.3 = continuación única (citado así por Guo–Kar–Salo) [LEÍDO allí].
- **Ninguno admite orden cero / f(u). Ninguno declara dependencia en p.** No vi ningún enunciado tipo A_∞/Muckenhoupt en lo que pude leer de segunda mano.

---

## 3. Granlund–Marola (los tres) — [LEÍDOS]

### 3.1 arXiv:1105.1241, *On the problem of unique continuation for the p-Laplace equation*, Nonlinear Anal. 101 (2014), 89–97 (`ds/1105.1241.txt`)

- Función de frecuencia F_p(r) = r∫_{B(z,r)}|∇u|^p dx / ∫_{∂B(z,r)}|u|^p dS, en R^n.
- **Theorem 2.4.** u ∈ C¹(G); si existen bolas concéntricas B_{r_b} ⊂ B̄_{R_b} ⊂ G con I(r) > 0 en (r_b,R_b] y ‖F_p‖_{L^∞((r_b,R_b])} < ∞, existe r* ∈ (r_b,R_b] con ∫_{∂B_{r_1}}|u|^p dS ≤ 4∫_{∂B_{r_2}}|u|^p dS para r_1, r_2 ∈ (r_b, r*] (duplicación débil).
- **Theorem 2.7.** Si para toda pareja de bolas la frecuencia es acotada siempre que esté definida, entonces u = 0 en una bola ⇒ u ≡ 0.
- Dicen explícitamente: "It remains an open problem whether the frequency function F_p(r) is locally bounded". **Condicional.** Solo p-armónicas; sin constantes.

### 3.2 arXiv:1205.0785, *Vanishing properties of sign changing solutions to p-Laplace type equations in the plane* (`B_dl/1205.0785.txt`)

- Ecuación: −div(|∇u|^{p−2}∇u) = λ|u|^{p−2}u en G ⊂ R² acotado, u = 0 en ∂G. **Es nuestra ecuación**, pero solo la **segunda** autofunción.
- **Theorem 4.1.** Sea u autofunción del segundo autovalor λ_2 en G acotado simplemente conexo. *Supóngase además* que para todo x ∈ G existe r_x > 0 tal que para r ≤ r_x el conjunto {z ∈ B_r(x) : u(z) = 0} es conexo. Entonces, si u = 0 en un abierto, u ≡ 0.
- Remark 4.3: se puede reemplazar "conexo" por "finitas componentes". Remark 4.5: ejemplo de Alessandrini (espirales) que muestra por qué hace falta la hipótesis extra; "It is an open research question whether this assumption could be omitted".
- **Theorem 5.3**: lo mismo para autofunciones de Fučík sobre la curva C_2.
- Método: dos dominios nodales (Cuesta–de Figueiredo–Gossez) + Harnack + Hopf + topología plana. **Cualitativo, condicional, sin constantes, sin información sobre ∇u.** Remark 3.3 útil: el conjunto {x ∈ ∂N⁺ : accesible, ∇u(x) ≠ 0} es denso en ∂N⁺ (Hopf).

### 3.3 arXiv:1206.1474, *Some remarks on sign changing solutions of a quasilinear elliptic equation in two variables* (`B_dl/1206.1474.txt`)

- Ecuación: ∇·A(x,∇u) = B(x,∇u) con A·h ≥ a_0|h|^p, |A| ≤ a_1|h|^{p−1}, |B| ≤ b_1|h|^{p−1} (o b_0|h|^p + b_1|h|^{p−1}). **B no depende de u**: sin orden cero.
- **Theorem 2.3.** G dominio de Jordan acotado simplemente conexo, u = g en ∂G, g ∈ W^{1,p}(G)∩C(Ḡ) con un número finito de máximos y mínimos relativos en ∂G; misma hipótesis extra de conexidad local del conjunto de ceros. Entonces u = 0 en un abierto ⇒ u ≡ 0. **Lemma 2.4**: el número de dominios nodales es finito (sin la hipótesis extra).
- Cualitativo y condicional.

**Aporte a (N): ninguno directo.** Confirman el estado del arte en 2012–2014: ni siquiera UCP débil incondicional para la segunda autofunción.

---

## 4. Cuasirregulares, Beltrami con términos inferiores, Landis en el plano, A_∞

### 4.1 Representación con términos de orden inferior (Bers–Nirenberg / Bojarski)

- **G. Alessandrini**, *Strong unique continuation for general elliptic equations in 2D*, J. Math. Anal. Appl. 386 (2012), 669–676, DOI 10.1016/j.jmaa.2011.08.029; arXiv:1004.4527. **[LEÍDO completo]**.
  - Operador: Lu = −div(A∇u + uB) + C·∇u + du, A ∈ L^∞ elíptica con constante K (posiblemente no simétrica), B, C ∈ L^q, d ∈ L^{q/2}, q > 2, ‖B‖_q+‖C‖_q+‖d‖_{q/2} ≤ κ. **Theorem 1.1**: L tiene la SUCP.
  - Mecanismo: dos multiplicadores positivos m, w (soluciones "en pequeño" de ecuaciones auxiliares, Prop. 2.4: ½ ≤ m, w ≤ 2 en discos de radio R_1, R_2 dependientes solo de K, κ, q) tales que L̂v = wL(mv) es de divergencia pura con término uB̂ (Prop. 2.7); luego f = v + iṽ cumple f_{z̄} = μ f_z + ν \overline{f_z} + α f + β f̄ con |μ|+|ν| ≤ k(K) < 1, ‖α‖_{L^t}+‖β‖_{L^t} ≤ C(K,κ,q).
  - **Theorem 3.1** (Bers–Nirenberg, Bojarski): f = e^{s} F(χ), χ k-cuasiconforme, F holomorfa, s Hölder; χ, χ^{−1}, s Hölder con C, η dependientes solo de K, κ, q.
  - **Concluding Remark** (clave para nosotros): "when lower order terms are absent, or when the operator L is in the self-adjoint form Lu = −div(A∇u)+du, with A symmetric, the representation Theorem 3.1 enables also to obtain quantitative estimates of unique continuation, such as doubling inequalities [Alessandrini–Escauriaza 2008, Proposition 2], three-spheres inequalities [ibid., Prop. 1] and [ARRV 2009, Theorem 1.10], estimates of propagation of smallness [ARRV, Thms 5.1, 5.3] ... In view of the reduction ... all such types of results can be extended to equations of the form (1.1), (1.2) treated here."
  - **Es lineal.** El orden cero d·u se elimina con el truco del multiplicador positivo (u = m v). **Ese truco no existe para el p-Laplaciano** (no hay "transformada del estado fundamental" exacta: Picone solo da desigualdad). El sustituto no lineal es precisamente la ecuación de Riccati de Mercuri.
- **G. Alessandrini, L. Rondi, E. Rosset, S. Vessella**, *The stability for the Cauchy problem for elliptic equations*, Inverse Problems 25 (2009), 123004; arXiv:0907.2882. [LEÍDO parcialmente: §1.5, §3]. §3: caso bidimensional con A ∈ L^∞: representación, Theorem 3.9 (tres círculos para funciones k-cuasiconformes), Theorem 3.11 (tres esferas 2D). También usan la factorización u = w·v con w > 0 solución local.
- **G. Alessandrini, L. Escauriaza**, *Null-controllability of one-dimensional parabolic equations*, ESAIM COCV 14 (2008), 284–293, DOI 10.1051/cocv:2007055: Prop. 1 (tres esferas) y Prop. 2 (**duplicación**) para div(A∇u)=0 en 2D con A ∈ L^∞ [RESUMEN vía la Concluding Remark anterior]. No abierto.

### 4.2 Landis en el plano

- **C. Kenig, L. Silvestre, J.-N. Wang**, *On Landis' conjecture in the plane*, Comm. PDE 40 (2015), 766–789, DOI 10.1080/03605302.2014.978015; arXiv:1404.2496. [LEÍDO §1].
  - **Theorem 1.1.** W, V medibles reales en B_2, **V ≥ 0**, ‖W‖_∞ ≤ K, ‖V‖_∞ ≤ M (K, M ≥ 1); u solución real de Δu − ∇(Wu) − Vu = 0 en B_2 con ‖u‖_{L^∞(B_2)} ≤ exp(C_0(√M+K)) y ‖u‖_{L^∞(B_1)} ≥ 1. Entonces ‖u‖_{L^∞(B_r)} ≥ r^{C(√M+K)} para r pequeño, C = C(C_0). **Theorem 1.3**: lo mismo para Δu + W·∇u − Vu = 0.
  - La hipótesis de signo V ≥ 0 es para tener un multiplicador positivo global en B_2. Con orden de anulación explícito √M: es el prototipo de "cotas explícitas en términos de las cotas de los coeficientes".
- **C. Kenig, J.-N. Wang**, *Quantitative uniqueness estimates for second order elliptic equations with unbounded drift*, Math. Res. Lett. 22 (2015), 1159–1175; arXiv:1407.1536: el caso p = 2 de Guo–Kar (deriva en L^q). [RESUMEN vía Guo–Kar §1.]
- **A. Logunov, E. Malinnikova, N. Nadirashvili, F. Nazarov**, *The Landis conjecture on exponential decay*, Invent. Math. 241 (2025), 465–508; arXiv:2007.07034. [LEÍDO §1–2 inicio].
  - **Theorem 1.2.** u real, Δu + Vu = 0 en B(0,2R) ⊂ R², V real, |V| ≤ 1 (**sin signo**), |u(0)| = sup_{B(0,2R)}|u| = 1. Entonces para |x_0| = R/2 > 2: sup_{B(x_0,1)}|u| ≥ exp(−CR log^{3/2}R). Theorem 2.2: versión de tres bolas.
  - Método: cuasiconformes + dos trucos con el **conjunto nodal** y **agujeros en los dominios nodales** (para tener Poincaré y un multiplicador positivo en el dominio perforado). Es la técnica que trata potencial con signo cambiante en el plano. Es sobre |u|, no sobre |∇u|, y es lineal.
- Continuaciones lineales [RESUMEN, abstracts/snippets]: B. Davey, J. Zhu, Calc. Var. 57 (2018), arXiv:1704.00632 (potenciales singulares en 2D, orden de anulación); Davey–Kenig–Wang, St. Petersburg Math. J. 31 (2020) (parte negativa de V con decaimiento exponencial); B. Davey, arXiv:1809.01520 y arXiv:2512.09839 (potenciales con signo cambiante / con decaimiento). Todas lineales.
- **Landis cuasilineal:** solo encontré Guo–Kar (plano, deriva). [MEMORIA, sin identificador verificado]: hay trabajos de Das y Pinchover sobre Landis vía principio de comparación de Liouville/teoría de criticalidad, que hasta donde recuerdo requieren hipótesis de positividad y no dan información sobre ∇u; no los abrí.

### 4.3 Jacobianos, A_∞, potencias negativas integrables

- **G. Alessandrini, V. Nesi**, *Beltrami operators, non-symmetric elliptic equations and quantitative Jacobian bounds*, Ann. Acad. Sci. Fenn. Math. 34 (2009), 47–67; arXiv:0707.0727. [LEÍDO §3–4].
  - **Theorem 3.1.** σ ∈ L^∞ elíptica en Ω ⊂ R², U aplicación σ-armónica localmente inyectiva que preserva orientación ⇒ log(det DU) ∈ BMO(D) para D ⋐ Ω.
  - Citan: **Theorem 3.3 (Reimann)**: f cuasirregular ⇒ log(det Df) ∈ BMO(D') [Reimann, Comment. Math. Helv. 49 (1974), Thm 1, Remark 2]; **Theorem 3.4 (Reimann)**: f cuasiconforme ⇒ ‖v∘f‖_* ≤ C‖v‖_*.
  - **Theorem 4.1** (caso periódico): det DU ∈ A_∞, con constantes dependientes solo de K (vía Gehring + distorsión acotada). Remark 4.7: versiones locales posibles pero "a quantitative evaluation of the constants might be more involved".
  - Es sobre det DU de aplicaciones *inyectivas*; lineal; sin términos inferiores.
- **G. Alessandrini, V. Nesi**, *Quantitative estimates on Jacobians for hybrid inverse problems*, arXiv:1501.03005 (Bull. SUSU MMCS 2015). [LEÍDO §1–2]. **Theorem 2.9**: cota inferior |∇u| ≥ C > 0 en todo Ω para div(σ∇u)=0, σ Hölder, dato de borde "cuantitativamente unimodal". Sin puntos críticos por hipótesis sobre el dato: no es nuestro caso.
- **G. De Philippis, A. Guerra, R. Tione**, *Unique continuation for differential inclusions*, Ann. Inst. H. Poincaré C Anal. Non Linéaire (volumen 43, pp. 127–154 según Crossref; año de volumen a confirmar), DOI 10.4171/AIHPC/146; arXiv:2312.05022. [LEÍDO §1, §2.1, §4].
  - **Theorem 1.4 (cuantitativo).** Γ ⊂ R^{n×n} con estimación de rigidez, u ∈ W^{1,n}(Ω,R^n) con Du ∈ E_Γ (envolvente K-cuasiconforme), Ω' ⋐ Ω, y M > 0 con 0 < M^{−1} ≤ ∫_{Ω'} dist(Du,Γ)^n dx y ∫_Ω |Du|^n ≤ M. Entonces existen ε = ε(n,Γ,M,K,Ω') > 0 y C = C(n,Γ,M,K,Ω') tales que **∫_{Ω'} dist(Du,Γ)^{−ε} dx ≤ C**.
  - Con Γ = {0}: u K-cuasirregular ⇒ ∫_{Ω'}|Du|^{−ε} ≤ C(n,K,M,Ω'). **Es exactamente la forma de (N)**: potencia negativa integrable, uniforme en una clase definida por una cota superior y una cota inferior de la energía. Demostración: Hölder inversa (Martio; Lemma 2.3: constante C(n,K,N(f,Ω)), N = multiplicidad) + **Prop. 4.1: cota uniforme de la multiplicidad por compacidad** en la clase X_M + teoría A_p (Thm 2.6). Constantes no explícitas (compacidad), pero uniformes para K en compactos.
  - Corolario 1.7 (Beltrami reducida ∂_{z̄}u = μ Im(∂_z u)): Im ∂_z u ≠ 0 c.t.p. o u afín (antes: Jääskeläinen, J. reine angew. Math. 2013, DOI 10.1515/crelle-2012-0041, vía "reverse Hölder with increasing supports").
  - Sin términos de orden cero; es sobre |Du| (derivada de la cuasirregular), no sobre |u|.
- **F. Di Plinio, A. W. Green, B. D. Wick**, *Quantitative Sobolev regularity of quasiregular maps*, arXiv:2310.14089: cuantifica la norma del resolvente de Beltrami (I − μS)^{−1} en Sobolev; por snippet, usa que potencias del jacobiano son pesos A_p. [RESUMEN: abstract.] Útil si se quiere hacer explícita la dependencia en k de la contracción.

### 4.4 Remez / propagación de pequeñez en el plano

- **Y. Zhu**, *Propagation of smallness for solutions of elliptic equations in the plane*, Math. Eng. 7 (2025), 1–12, DOI 10.3934/mine.2025001; arXiv:2304.09800. [LEÍDO completo].
  - **Lemma 2.2** (representación): toda K-cuasirregular f: B_4 → C es f = F∘χ, F holomorfa, χ: B_4 → B_4 K-qc con M^{−1}|z−z'|^{1/β} ≤ |χ(z)−χ(z')| ≤ M|z−z'|^β, β = 1/K, M = M(K).
  - **Proposition 2.3.** θ > 0, R ∈ (0,1/4), G ⊂ B_R con contenido de Hausdorff H_θ(G) > 0. Existe C = C(θ, H_θ(G)) tal que para toda F holomorfa en B_{5R}: sup_{B_R}|F| ≤ (sup_G|F|)^{1/(1+C)} (sup_{B_{4R}}|F|)^{C/(1+C)}. (Demostración: F = P·h, Jensen para el número de ceros N ≤ C log(sup_{B_{4R}}|F|/|F(ζ_0)|), Harnack para log|h|, Remez sup_{B_R}|P| ≤ (20/H_θ(G))^{N/θ} sup_G|P|.)
  - **Theorem 1.2.** Ω ⊂ B_1 con H_δ(Ω) > 0. Para u solución de div(A∇u) = 0 con A elíptica (constante Λ) y Hölder C^γ: sup_{B_1}|∇u| ≤ C (sup_Ω|∇u|)^α (sup_{B_2}|∇u|)^{1−α}, C, α dependientes solo de Λ, δ, γ, H_δ(Ω). Lo mismo para ecuaciones en forma no divergencia con coeficientes solo medibles (allí el gradiente es directamente cuasirregular, §3.2).
  - **[INFERENCIA]** Tomando Ω = {|∇u| < ε·sup_{B_1}|∇u|} y siguiendo la dependencia en H_2(Ω) en la demostración, sale |Ω∩B_1| ≤ C ε^{c/N}, N = log(sup_{B_2}|∇u|/sup_{B_1}|∇u|). Es la estimación de subniveles que necesita (N), con constantes que dependen solo de K y N. El paper no la enuncia así.
  - Lineal, sin términos inferiores. La prueba para gradientes en forma divergencia usa un argumento perturbativo tipo Schauder (congelar coeficientes), que es la parte que no se traslada gratis.

### 4.5 Respuesta a la pregunta del punto 4

> Si R resuelve un sistema de Beltrami homogéneo con K cerca de 1 y coeficientes de orden cero acotados, ¿hay una cota uniforme de ∫|R|^{−γ} en términos de (K, cotas, y una cota inferior de sup|R|)?

**Sí, pero como combinación de resultados; no lo encontré enunciado en un solo lugar.** [INFERENCIA, cada paso con referencia leída]:
1. R_{z̄} = μR_z + ν\overline{R_z} + aR + bR̄ en B_1, |μ|+|ν| ≤ k, ‖a‖_{L^q}+‖b‖_{L^q} ≤ κ, q > 2 ⇒ R = e^{s}F∘χ con ‖s‖_{L^∞} ≤ C(k,q)κ (Guo–Kar, prueba de Thm 3.1 y Thm 3.5; Alessandrini 2012, Thm 3.1).
2. F∘χ es K-cuasirregular; tres círculos (Guo–Kar Prop. 3.3; ARRV Thm 3.9) y Remez (Zhu Prop. 2.3) ⇒ |{z ∈ B_{1/2}: |R(z)| < ε m}| ≤ C ε^{c/(N K)}, m = sup_{B_{1/2}}|R|, N ≤ log(sup_{B_1}|R|/m) + 2‖s‖_∞.
3. ⇒ ∫_{B_{1/2}}|R|^{−γ} ≤ C(K,κ,q,N) m^{−γ} para γ < c/(NK).

Uniformidad en K → 1: todas las constantes son monótonas/continuas en K. En nuestro marco, N está acotado porque u → ±e_k en C¹ (cota inferior de sup|∇u| en toda bola de radio fijo). **Por lo tanto: si el campo de tensiones de la autofunción resolviera un sistema homogéneo con coeficientes acotados uniformemente en discos de radio fijo, (N) saldría en su forma fuerte.** Lo que hay (Mercuri) es que R = h_p − v u_p lo resuelve; lo que falta es pasar de |R|^{−γ} a |h_p|^{−γ}.

---

## 5. Esquinas, sectores y caso (b)

### 5.1 Soluciones cuasi-radiales y exponentes — lo que pude leer

- **N. L. P. Lundström, J. Singh**, *Estimates of p-harmonic functions in planar sectors*, Ark. Mat. 61 (2023), 141–175, DOI 10.4310/ARKIV.2023.v61.n1.a8; arXiv:2111.02721. [LEÍDO §1, §4, §5, §7, §9 enunciados].
  - Sector S_ν = {|φ| < π/(2ν)}, apertura π/ν. Exponente (1.5):
    k(ν,p) = [(ν−1)√((1−2ν)(p−2)² + ν²p²) + (2−p)(1−2ν) + ν²p] / [2(p−1)(2ν−1)].
    k(ν,2) = ν; k(1,p) = 1. **Para la esquina del rectángulo (ν = 2): k(2,p) = (7p−6+√(p²+12p−12))/(6(p−1))** [cuenta mía a partir de (1.5); verifiqué k(2,2) = 2], que coincide con 1+γ(p) de Iwaniec–Manfredi/Oh. Expansión: k(2, 2+d) = 2 − d/2 + O(d²) (por Oh, Cor. 1.6).
  - **Theorem 4.1.** ω_p = medida p-armónica de ∂B(0,R)∩S_ν respecto de B(0,R)∩S_ν: c^{−1}(|x|/R)^{k} ≤ ω_p(x) ≤ c(|x|/R)^{k} para x ∈ B(0,R)∩S_{2ν}, c = c(ν,p).
  - **Corollary 5.1.** u p-subarmónica en Ω, u ≤ 0 en ∂Ω∩B(w,R), Ω∩B(w,R) contenido en un sector de vértice w y apertura π/ν ⇒ u(x) ≤ cM(|x−w|/R)^{k(ν,p)}. Si un cono C_ν∩B(w,R) ⊂ Ω y v es p-superarmónica no negativa: v(x) ≥ c^{−1}m(|x−w|/R)^{k(ν,p)} en B(w,R/2)∩C_{2ν}.
  - **Theorem 7.1.** p ∈ (1,∞), ν > 1/2: toda p-armónica positiva en S_ν que se anula en ∂S_ν es c·r^k f_{p,ν}(φ) (unicidad módulo constante; usa la desigualdad de Harnack de borde de Lewis–Nyström).
  - Constantes c(ν,p): **uniformidad en p no declarada.** Solo p-armónicas / sub-/super-armónicas. **Sirve para la esquina de Q con p > 2**: cerca de la esquina u_j > 0 [INFERENCIA: por comparación en Q∩B_r, ya que λ < λ_1(p; Q∩B_r) para r chico], y −Δ_p u_j = λu_j^{p−1} ≥ 0, así que u_j es p-superarmónica y vale la cota inferior u_j ≥ c^{−1}m(|x|/R)^{k(2,p)} en el cono interior. Es una cota sobre **u**, no sobre ∇u.
- **Lemma 2.1 de Oh** (arXiv:2612.13058) [LEÍDO]: construcción de la solución homogénea plana de grado k = 1+γ con cotas **uniformes cuando p ↓ 2**: |DU_C(x)| ≍ |C||x'|^γ, |D²U_C(x)| ≲ |C||x'|^{−δ}, δ = 1−γ; parte angular f con f(φ+π/2) = −f(φ) (cuatro rayos nodales: es exactamente el modelo de la esquina reflejada y del cruce interior).
- **G. Aronsson**, *Construction of singular solutions to the p-harmonic equation and its limit equation for p = ∞*, Manuscripta Math. 56 (1986), 135–158, DOI 10.1007/BF01172152. No abierto. [RESUMEN vía Oh y Lundström–Singh]: soluciones cuasi-radiales r^k f(φ) en el plano; funciones de corriente q-armónicas r^λ g(φ), λ = (p−1)(k−1)+1 (Lundström–Singh Lemma 9.2).
- **I. N. Krol', V. G. Maz'ya** (1972) y **Krol'** (1973): [MEMORIA] construcción de r^λ f(θ) en ángulos planos; no los encontré en Crossref ni los pude abrir. Citados como origen por Kauranen–Siltakoski ("Król's construction") [LEÍDO allí].

### 5.2 Tolksdorf 1983, Dobrowolski 1989 — NO abiertos

- P. Tolksdorf, *On the Dirichlet problem for quasilinear equations in domains with conical boundary points*, Comm. PDE 8 (1983), 773–817, DOI 10.1080/03605308308820285.
- M. Dobrowolski, *On quasilinear elliptic equations in domains with conical boundary points*, J. reine angew. Math. 394 (1989), 186–195, DOI 10.1515/crll.1989.394.186.
- [RESUMEN, snippets]: "Tolksdorf and Dobrowolski have proved existence and asymptotic expansion of the solution near conical points. They first determine an explicit singularity using the standard ansatz"; para Tolksdorf: desarrollos asintóticos en puntos de esquina no reentrantes.
- [MEMORIA, no verificada]: Tolksdorf: existencia y unicidad de (λ, φ) con r^λφ(ω) p-armónica positiva en el cono, nula en el borde; para u p-armónica positiva nula en el borde cerca del vértice, u = c r^λφ + O(r^{λ+δ}) con c > 0 **y la estimación correspondiente para el gradiente**. Dobrowolski: extensión a −Δ_p u = f. Si el enunciado del gradiente es como lo recuerdo, da |∇u| ≥ c r^{λ−1} cerca de la esquina para una solución fija; **la uniformidad en p de c y del resto no la puedo afirmar.** Hay que leerlos.

### 5.3 Desigualdad fundamental |∇u| ≈ u/d en dominios planos

- **J. L. Lewis, K. Nyström, P. Poggi-Corradini**, *p harmonic measure in simply connected domains*, Ann. Inst. Fourier 61 (2011), 689–715, DOI 10.5802/aif.2626; arXiv:0902.0013. [LEÍDO §1].
  - **Theorem 2.** p ≠ 2, Ω ⊂ C acotado simplemente conexo, z_0 ∈ Ω, D = Ω∖B̄(z_0, d(z_0,∂Ω)/2), u la función p-capacitaria de D (u = 0 en ∂Ω, u = 1 en ∂B). Existe c_1 = c_1(p) ≥ 1 con c_1^{−1}u(z)/d(z,∂Ω) ≤ |∇u(z)| ≤ c_1 u(z)/d(z,∂Ω) para todo z ∈ D.
  - Es **global** (función capacitaria, anillo entero), solo p-armónica. No es local: el contraejemplo armónico u = c + x_1x_2 (silla a distancia √c del conjunto nodal) muestra que una versión local es falsa. Lo anoto porque describe bien el caso (b): la silla está en un "cuello" de ancho ~√|c| entre dos ramas del conjunto nodal.
  - Versiones locales en dominios Lipschitz con constante pequeña: Lewis–Nyström, Ann. Sci. ENS 40 (2007), DOI 10.1016/j.ansens.2007.09.001, y Ann. of Math. 172 (2010), DOI 10.4007/annals.2010.172.1907 [MEMORIA / citados en LNPC y Lundström–Singh]. Podrían dar |∇u| ≈ u/d cerca de los lados de Q (lejos de esquinas) para la parte p-armónica; con lado derecho habría que adaptarlas.

### 5.4 Caso (b) (silla a nivel pequeño no nulo) y conjunto nodal cerca de p = 2

**No encontré ningún resultado.** Ningún paper trata la estructura del conjunto nodal ni del conjunto crítico de autofunciones del p-Laplaciano para p cerca de 2, ni una estimación uniforme respecto del nivel de la silla. Lo más cercano:
- Oh 2026 (uniforme en p, p-armónica, punto crítico = centro del reescalado; ver §6.1).
- Lee–Lee 2026 (regularidad con lado derecho acotado cerca de p = 2; cotas *superiores*).
- La línea Damascelli–Sciunzi (cuando f tiene signo), que corresponde a otro revisor; solo señalo B. Sciunzi, *Regularity and comparison principles for p-Laplace equations with vanishing source term*, Commun. Contemp. Math. 16 (2014), 1450013, DOI 10.1142/S0219199714500138 [RESUMEN: abstract por snippet: "sharp estimates on the summability properties of the second derivatives of solutions to −Δ_p u = f(x) ... strong comparison principles ... in the case of vanishing source terms"], que es el único trabajo de esa línea que encontré con fuente que se anula. No abierto.

---

## 6. Rastreo 2015–2026

### 6.1 J. Oh, *Sharp regularity of p-harmonic functions near p = 2*, arXiv:2612.13058v1 (8 dic. 2026) — **preprint de hace 10 días, sin referato** [LEÍDO §1, §2 (lemas), §3 (planteo y Prop. 3.2), §4 (prueba de Thm 1.1)]

- **Theorem 1.1.** n ≥ 3: existen d_0(n) > 0, K_n tales que si 2 < p < 2+d_0 y h es p-armónica, r^γ[Dh]_{C^{0,γ}(½B)} ≤ K_n M_2(h;B) para toda bola B ⋐ Ω, γ = γ(p) de Iwaniec–Manfredi. "The constant in (1.3) stays bounded as γ(p) → 1. Extending planar solutions to dimension three ... gives the same estimate for n = 2."
- **Theorem 1.2.** n ≥ 3, 2 < p < 2+d_0(n), Dh(x_0) = 0, h_{x_0,r}(x) = (h(x_0+rx) − h(x_0))/r^{1+γ}. Existe un único U con h_{x_0,r} → U en C^{1,α}_loc; U = 0 o U es (1+γ)-homogénea p-armónica dependiente de dos variables. Con q_0 = 2n/(n+1) y ν = c_n(p−2):
  ‖h_{x_0,r} − U‖_{W^{2,q_0}(B_2)} ≤ K_n s^{−γ}M_2(h;B_s(x_0))(r/s)^ν, ‖h_{x_0,r} − U‖_{C¹(B_1)} ≤ K_n s^{−γ}M_2(h;B_s(x_0))(r/s)^{ν/(n+1)}, 0 < r ≤ s/8.
- **Theorem 1.8** (p < 2, plano, por dualidad): existen ε, K tales que para 2−ε < q < 2 toda q-armónica plana cumple Σ_{j≤2}‖D^jv‖_{L^∞(B_{1/2})} + [D²v]_{C^{0,θ}(B_{1/2})} ≤ K‖v‖_{L^q(B_1)}, θ = s(q)−2, **K independiente de q**.
- **Lemma 2.3**: estimaciones interiores con constantes independientes de p: ‖Dv‖_{C^{0,1/2}(B_1)} + ‖D²v‖_{L^{2n}(B_1)} ≤ K‖Dv‖_{L²(B_2)}, y Δv = −(p−2)P(Dv,D²v) c.t.p. (**esto es el p-Laplaciano como perturbación de tamaño (p−2) del Laplaciano, igual que en nuestro borrador**).
- Mecanismo: A(r) = proyección sobre armónicos esféricos de grado 2 del reescalado; R(r) ≈ tamaño de la parte "silla plana", D(r) = distancia de A(r) a las cuadráticas armónicas de dos variables. En la variable log r, en un punto crítico (Γ = 0, X = r^μ, μ = 3/4), para 0 < D ≤ ηR: **Ṙ = L:Z, Ḋ = (d/2)D + (E/D):Z, |Z| ≤ (d/8)D + KdX** (p. 17), de donde Ṙ ≥ −(d/8)D − KdX, Ḋ ≥ (3d/8)D − KdX (4.5). Prop. 3.2 (3.6): ‖u − U_C − |x|^{−δ}P_E‖_X ≲ d|E| + r^μ + d√(RΓ).
- **Qué aporta a (N):** es el único resultado que encontré con uniformidad en p → 2 *en un punto crítico*. Lo enunciado son cotas superiores y convergencia; la tasa (r/s)^{c(p−2)} solo es efectiva a escalas r/s < e^{−C/(p−2)} (la misma escala exponencial que aparece en la Remark sobre κ de la §5 del borrador).
- **[INFERENCIA — no está en el paper, hay que verificarla]:** de |Ṙ| ≤ (d/8)D + KdX y Ḋ ≥ (3d/8)D − KdX se sigue, integrando hacia adentro, D(r) ≤ (r/r_*)^{3d/8}(D(r_*) + K'd r_*^μ) y R(r) ≥ R(r_*) − D(r_*)/3 − K''d r_*^μ para todo r ≤ r_*. Es decir: **si a escala r_* el punto crítico es una silla plana no degenerada (D ≤ ηR/2, R ≥ c_0), lo sigue siendo a todas las escalas menores, uniformemente en p ∈ (2, 2+d_0)**. Con (3.6), el Lemma 2.1 (|DU_C| ≍ R|x'|^γ) y una interpolación con la cota C^{1,1/2}, eso daría |∇h(x)| ≥ c|x−x_0|^{γ(p)} en B_{r_1}(x_0), y por lo tanto ∫_{B_{r_1}}|∇h|^{−κ(p−2)} ≤ C uniforme. **Sería la solución del "problema local" del brief para funciones p-armónicas, p ↓ 2.** Para una función de dos variables extendida a R³ la hipótesis D ≤ ηR a escala fija se cumple si h está cerca en C¹ de x_1x_2·g(0).
- **Qué le falta:** (i) lado derecho: Δ_p h = −f con f = λ|u|^{p−2}u. En la ecuación reescalada el término fuente tiene tamaño relativo ~ r^{−(p−2)/2}|f| [cuenta mía]: es perturbativo a escalas r ≫ |f|^{2/(p−2)} y domina por debajo. En el caso (a) (u(x_0) = 0) f = O(|x−x_0|^{k(p−1)}) y debería ser integrable en dr/r; en el caso (b) f ≈ λc^{p−1} ≠ 0 y aparece otra vez la escala exponencial r_* ~ exp(−(2/(p−2))·log(R/|f|)). (ii) p < 2: solo por dualidad plana (función de corriente), que se rompe con lado derecho. (iii) es un preprint reciente; no verifiqué sus demostraciones.

### 6.2 Otros preprints 2026 del mismo grupo de problemas [LEÍDO: abstracts y enunciados principales]

- **S.-C. Lee, T. Lee**, *The C^{p'}-regularity conjecture near p = 2*, arXiv:2609.09966. Theorem 1.2: d ≥ 2, existe ε_d con: p ∈ (2,2+ε_d), −Δ_p u = f ∈ L^∞(B_1) ⇒ ‖u‖_{C^{1,1/(p−1)}(B_{1/2})} ≤ C(‖u‖_{L^p(B_1)} + ‖f‖_{L^∞}^{1/(p−1)}), **C = C(d,p)** (no declaran uniformidad). Theorem 1.3: p-armónicas en C^{1,1/(p−1)+c(p−2)} para c < 1/2. **Con lado derecho acotado**; método de compacidad + "harmonic rigidity of the limiting profiles" + "sharp uniform gap estimate for the first variation of the gradient excess". Cotas superiores.
- **J. Manfredi, A. Sobral, E. Teixeira, J. M. Urbano**, *Higher-order estimates for p-harmonic functions in the plane*, arXiv:2611.24842. Theorem 1.1: 1<p<2, C^{k,β} uniformes para k+β < s(p), C = C(p,k,β); Remark 1.2: compacidad, "gives no explicit information on the constant". Cor. 4.1: decaimiento |u(x)−u(x_0)| ≤ C‖u‖_{L^p}|x−x_0|^σ en puntos críticos (cota superior).
- **A. Sobral, E. Teixeira, J. M. Urbano**, *Qualitative-to-quantitative regularity for degenerate equations*, arXiv:2610.13137. Cor. 1.2: p-armónicas planas, C^{1,β} para todo β < α_IM(p), C = C(p,β). Remark 3.3: decaimiento en puntos críticos (cota superior).
- **E. Kauranen, J. Siltakoski**, arXiv:2609.29122: p-armónicas homogéneas enteras con un único punto crítico en toda dimensión.
- **D. Araújo, E. Teixeira, J. M. Urbano**, *A proof of the C^{p'}-regularity conjecture in the plane*, Adv. Math. 316 (2017), versión corregida arXiv:1901.03827: C^{p'} para −Δ_p u = f ∈ L^∞ en el plano (cota superior del crecimiento cerca del conjunto crítico).
- **E. Pimentel, G. Rampasso, M. Santos**, Nonlinearity 33 (2020): C^{1,α} para cada α < 1 si 0 < p−2 < ε(d,α) [RESUMEN vía Lee–Lee y Oh].
- **Todas son cotas superiores (regularidad). Ninguna da cotas inferiores de |∇u| ni integrabilidad de potencias negativas.** Pero muestran que en 2026 hay actividad intensa exactamente en el régimen perturbativo p → 2 con técnicas (compacidad + rigidez armónica + EDO en log r) que son las naturales para el problema local.

### 6.3 Autofunciones / conjunto nodal del p-Laplaciano

- **V. Bobkov**, arXiv:2602.01210 (feb. 2026), nota 2: "Since the unique continuation property for eigenfunctions of the p-Laplacian with p ≠ 2 is unknown..."; arXiv:2606.31305 (jun. 2026): la cota tipo Courant vale "if either φ_k satisfies the unique continuation property (which is unknown even for the second ...)". [LEÍDO esas líneas.] Confirma que antes de Mercuri no había ni la versión cualitativa.
- No encontré nada sobre medida/dimensión del conjunto crítico de autofunciones con cambio de signo, ni sobre |∇u|^{−γ} integrable para soluciones con cambio de signo, en el plano o en dimensión mayor (búsquedas: "critical set p-Laplacian eigenfunction", "negative power gradient integrability sign-changing p-Laplace", "weighted Sobolev linearized p-Laplacian sign changing", 2015–2026).

### 6.4 Respuesta explícita al punto 6

**Hasta donde pude ver, NO existe un resultado uniforme cuando p → 2** del tipo: |∇u|^{−γ} integrable, conjunto crítico de medida/dimensión controlada, o continuación única cuantitativa, para autofunciones del p-Laplaciano o para −Δ_p u = f(u) con cambio de signo en el plano. Existen:
- no uniforme, cualitativo, ecuación correcta: Mercuri 2026 (otro revisor);
- uniforme por inspección, cuantitativo, ecuación equivocada (deriva, sin orden cero): Guo–Kar 2016;
- uniforme declarado, estructura en puntos críticos, sin lado derecho, p > 2: Oh 2026;
- uniforme, lineal: toda la teoría cuasiconforme de §4.

---

## 7. Síntesis: qué aporta cada cosa a (N) y qué falta

| Fuente | Ecuación | ¿Orden cero / f(u)? | ¿Cambio de signo? | Tipo | ¿Uniforme p→2? |
|---|---|---|---|---|---|
| Guo–Kar 2016 | Δ_p u + W·|∇u|^{p−2}∇u = 0; div(σ|∇u|^{p−2}∇u)=0 | No | Sí | orden de anulación; tres círculos para |∇u|^{p/2} | No declarado; sí por inspección |
| Manfredi / B–I / I–M | Δ_p u = 0 | No | Sí | ∂_zu cuasirregular; h = χ^n | K → 1; cualitativo |
| A–M 1992 | lineal sin orden cero; Δu = f(u) (p=2) | Solo p = 2 | Sí | índice / conteo | — |
| A–S 2001, A–L–R 1993 | p-Laplace anisotrópico / A(|∇u|) | No | Sí | puntos críticos aislados | No declarado |
| Granlund–Marola | autovalores (2ª autofunción) | Sí | Sí | UCP débil condicional | — |
| Alessandrini 2012, ARRV | lineal general 2D | Sí (lineal) | Sí | SUCP, duplicación, tres esferas | — |
| KSW 2015 / LMNN 2025 | Δu − Vu = 0 (V≥0) / Δu + Vu = 0 | Sí (lineal) | Sí | orden de anulación de u | — |
| DPGT 2024 | Du ∈ E_Γ (cuasirregulares) | No | — | ∫ dist(Du,Γ)^{−ε} ≤ C | uniforme en K acotado |
| Zhu 2025 | lineal 2D | No | Sí | Remez para ∇u | — |
| Lundström–Singh 2023 | Δ_p u = 0 en sectores | sub/super | positivas | u ≈ r^{k(ν,p)} | c(ν,p) |
| Oh 2026 | Δ_p u = 0, p > 2 | No | Sí | blow-up en puntos críticos | **Sí, declarado** |
| Lee–Lee 2026 | −Δ_p u = f ∈ L^∞, p > 2 | f acotada | Sí | C^{1,1/(p−1)} | C(d,p) |

**Diagnóstico.** La parte "cuasiconforme" de (N) está resuelta por herramientas existentes: para cualquier cantidad que satisfaga un sistema de Beltrami homogéneo con coeficientes acotados, las potencias negativas son integrables con control uniforme (§4.5). La dificultad genuina y no cubierta por la bibliografía es el **término de orden cero no lineal**:
- En el caso lineal se elimina con un multiplicador positivo (Alessandrini, KSW) o perforando dominios nodales (LMNN). Ninguno de los dos trucos tiene versión conocida para p ≠ 2.
- El sustituto de Mercuri (R = h_p − v u_p) funciona cualitativamente; la comparación h_p ↔ R es lo que no es uniforme.

### Caminos posibles (ideas mías, NO verificadas; van aparte como pide el brief)

**(A) Caso (a), p > 2: extender Oh al problema de autovalores en un cero común.** En x_0 ∈ Σ_0 el lado derecho es O(|x−x_0|^{k(p−1)}) y en la ecuación para Ȧ aportaría un término integrable en dr/r. Habría que rehacer Prop. 3.2 con Δu = −dP(Du,D²u) − r^{δ}f|Dh|^{−(p−2)} y controlar el factor |Dh|^{−(p−2)} con un argumento de continuidad en r (se tiene |Dh| ≳ Rρ^γ r^γ mientras R no degenere). Daría |∇u| ≥ c|x−x_0|^{γ(p)} uniforme. Es, me parece, más directo que hacer cuantitativo Bers–Nirenberg.

**(B) Caso (b): estrategia de dos escalas.** Sea x_s la silla de u_j, c = u_j(x_s) ≠ 0 pequeño, f_0 = λ|c|^{p−2}c.
- Escalas |x−x_s| ≫ ρ_* := |c|^{(p−1)/(p−2)} (exponencialmente pequeña): el lado derecho es perturbativo; usar (A) o la representación de Mercuri eligiendo la solución de Riccati normalizada con **v(x_s) = 0**, de modo que R(x_s) = 0 y |h_p − R| = |v||u_p| ≤ C|x−x_s|^α|c|^{p−1} (α < 1, 1−α = O(p−2)), frente a |R| ≥ c_0|x−x_s|^{K}. La comparación falla solo para |x−x_s| ≲ ρ_*' ~ exp(−C log(1/|c|)/(p−2)).
- Escalas |x−x_s| ≲ Λρ_*: allí u ≈ c, así que **f tiene signo** y está acotada inferiormente por |f_0|/2; reescalando h̃(y) = (u(x_s+ρ_*y) − c)/A con A^{p−1} = ρ_*^p|f_0| se obtiene −Δ_p h̃ ≈ ±1 con |∇h̃| ≲ 1, que es el marco de Damascelli–Sciunzi (el argumento usa el signo de f, no el de u). Eso daría ∫_{B_{Λρ_*}}|∇u|^{−κ(p−2)} controlada.
- No sé si las dos regiones se solapan con constantes compatibles. Requiere (i) poder prescribir v(x_s) = 0 en la contracción de Mercuri con constantes uniformes; (ii) uniformidad en p de las constantes de Damascelli–Sciunzi; (iii) cota uniforme |∇u(x)| ≲ |x−x_s|^{γ} en la silla con lado derecho (Lee–Lee da C^{1,1/(p−1)} con C(d,p)).

**(C) Vía "log|∇u| resuelve el linealizado" (Alessandrini 1987, [MEMORIA]).** Si en el plano L(log|∇u|) = (términos con f) con L el linealizado, quizá se obtenga log|∇u| ∈ BMO con peso, directamente para la ecuación con lado derecho. No lo calculé.

---

## 8. Qué leer / qué intentar primero (priorizado)

1. **Oh, arXiv:2612.13058, §3–§4** — verificar la [INFERENCIA] de §6.1 (persistencia de R(r) hacia adentro ⇒ |∇h| ≥ c|x|^γ uniforme) y ver si Prop. 3.2 tolera un lado derecho que se anula en el punto crítico (camino A). Es lo más cercano a resolver el caso (a) para p > 2. Atención: preprint de diciembre de 2026.
2. **Guo–Kar §3 + Zhu Prop. 2.3 + DPGT Thm 1.4** — escribir el lema "Beltrami homogéneo con coeficientes acotados ⇒ ∫|R|^{−γ} ≤ C(K, κ, N)" (§4.5). Es rutina y reduce (N) a la comparación h_p ↔ R. Con K = p−1 → 1 da γ independiente de p.
3. **Mercuri II, Lemmas 2.3–2.4 y §4** (otro revisor): ¿se puede normalizar v(z_0) = 0 en un punto prescrito con constantes uniformes? (camino B).
4. **Kar–Wang 2021** (conseguir el PDF): probable enunciado explícito "|∇u|^p es A_p/doubling" para p-Laplace con peso en el plano.
5. **Tolksdorf 1983 y Dobrowolski 1989** (conseguir): asintótica del *gradiente* en esquinas, con lado derecho; ver si las constantes se pueden seguir en p.
6. **Lee–Lee, arXiv:2609.09966**: su "sharp uniform gap estimate" y la reducción ATU para lado derecho acotado; ver si las constantes son uniformes en p ∈ (2, 2+ε) (declaran C(d,p)).
7. **Alessandrini 1987 (Boll. UMI)**: la ecuación para log|∇u| (camino C).
8. **LMNN §2** (truco de perforar dominios nodales): por si inspira un sustituto no lineal del multiplicador positivo.

No vale la pena: Granlund–Marola (condicional/cualitativo); KSW/Davey para nuestro fin (lineales, sobre |u|).

---

## 9. PDFs que no pude abrir y conviene conseguir

| Referencia | DOI / ubicación | Para qué |
|---|---|---|
| Kar, Wang, DCDS-B 26 (2021) 2011–2024 | 10.3934/dcdsb.2020188 | posible "|∇u|^p ∈ A_p" explícito para p-Laplace con peso, plano |
| Tolksdorf, Comm. PDE 8 (1983) 773–817 | 10.1080/03605308308820285 | asintótica u = c r^λφ + resto, y del gradiente, en esquinas |
| Dobrowolski, J. reine angew. Math. 394 (1989) 186–195 | 10.1515/crll.1989.394.186 | ídem con lado derecho |
| Iwaniec, Manfredi, Rev. Mat. Iberoam. 5 (1989) 1–19 | 10.4171/RMI/82 | (12)–(15): representación h = χ^n, K |
| Manfredi, Proc. AMS 103 (1988) 473–479 | 10.1090/S0002-9939-1988-0943069-2 | Thm 1, Cor. 1; ecuación de Beltrami exacta |
| Bojarski, Iwaniec, Banach Center Publ. 19 (1987) 25–38 | 10.4064/-19-1-25-38 | F ∈ W^{1,2}; sistema para F |
| Alessandrini, Boll. UMI A (7) 1 (1987) 239–246 | sin DOI (no está en Crossref) | ecuación lineal para log|∇u|; conteo local de puntos críticos |
| Alessandrini, Magnanini, Ann. SNS Pisa (4) 19 (1992) 567–589 | Numdam: ASNSP_1992_4_19_4_567_0 | Thm 3.5 (índice con f(u), p = 2) |
| Alessandrini, Sigalotti, Ann. Acad. Sci. Fenn. Math. 26 (2001) 249–266 | afm.journal.fi (vol. 26) | Prop. 3.3 y enunciados sobre puntos críticos |
| Alessandrini, Lupo, Rosset, Appl. Anal. 50 (1993) 191–215 | 10.1080/00036819308840193 | comportamiento local, ecuaciones degeneradas planas |
| Aronsson, Manuscripta Math. 56 (1986) 135–158 | 10.1007/BF01172152 | soluciones cuasi-radiales |
| Krol'–Maz'ya, Trudy Moskov. Mat. Obšč. 26 (1972); Krol', Trudy MIAN 125 (1973) | sin DOI | origen de r^λf(θ) en ángulos |
| Sciunzi, Commun. Contemp. Math. 16 (2014) 1450013 | 10.1142/S0219199714500138 | integrabilidad con fuente que se anula |
| Alessandrini, Escauriaza, ESAIM COCV 14 (2008) 284–293 | 10.1051/cocv:2007055 | duplicación 2D con A ∈ L^∞ (Prop. 2) |
| Reimann, Comment. Math. Helv. 49 (1974) 260–276 | 10.1007/BF02566734 | log J_f ∈ BMO; invariancia de BMO |
| Astala, Acta Math. 173 (1994) 37–60 | 10.1007/BF02392568 | distorsión de área (exponente 1/K) |

Hosts que habría que habilitar para leerlos desde la sesión: `www.ams.org`, `www.numdam.org`, `afm.journal.fi` / `www.acadsci.fi`, `ems.press`.

---

## 10. Cosas que NO verifiqué (para que nadie las cite como hechas)

- La uniformidad en p de las constantes de Guo–Kar: inspección de la estructura de la prueba, no seguimiento de constantes.
- La cota de subniveles |{|R| < ε m}| ≤ Cε^{c/(NK)} (§1.4, §4.5): argumento estándar armado por mí con piezas leídas; no está enunciada en ninguna de las fuentes.
- La consecuencia que saco de Oh (4.3)–(4.5) (§6.1): no está en el paper; además el paper tiene 10 días y no revisé sus demostraciones.
- Todo lo marcado [MEMORIA], en particular los enunciados de Tolksdorf/Dobrowolski, la ecuación para log|∇u| de Alessandrini 1987 y el contenido de Kar–Wang.
- Los caminos (A), (B), (C) de §7 son heurísticos; las cuentas de escalas (ρ_* ~ |c|^{(p−1)/(p−2)}, tamaño relativo r^{−(p−2)/2}|f|) las hice a mano una sola vez.
- Los preprints de 2026 (Oh, Lee–Lee, Manfredi–Sobral–Teixeira–Urbano, Sobral–Teixeira–Urbano, Kauranen–Siltakoski, Mercuri) no tienen referato hasta donde sé.
