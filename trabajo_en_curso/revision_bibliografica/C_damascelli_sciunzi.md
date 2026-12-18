# Informe C — Línea Damascelli–Sciunzi, conjunto crítico en dimensión cualquiera

Revisor C. Fecha: 2026-12-18.

Niveles de evidencia: **[LEÍDO]** = leí el texto (indico archivo y lugar);
**[LEÍDO-2ª]** = leí el enunciado reproducido en OTRO paper (fuente secundaria), no en el original;
**[RESUMEN]** = abstract / snippet de buscador; **[MEMORIA]** = recuerdo, no verificado;
**[INFERENCIA]** = deducción mía a partir de una demostración leída; no está enunciado así en ninguna fuente.

Acceso: sólo `arxiv.org` y `api.crossref.org` respondieron. `www.mat.unical.it` (donde están las
copias de autor de Damascelli–Sciunzi 2004/2006 y de Sciunzi 2007/2014) está bloqueado tanto para
curl como para WebFetch. Por eso **no pude abrir ninguno de los cuatro papers originales de
Damascelli–Sciunzi/Sciunzi ni el de Lou**; todo lo que digo de ellos viene de reproducciones en
papers de arXiv que sí leí. Los textos descargados están en
`/tmp/claude-0/s/479549381670/scratchpad/revision/C_dl/` (archivo `<id-arXiv>.txt`).

---

## 0. Conclusiones en una página

1. **No encontré ningún resultado que dé (N), ni su versión débil, para autofunciones que cambian
   de signo, en ninguna dimensión, con o sin uniformidad en p.** Toda la línea Damascelli–Sciunzi
   obtiene integrabilidad de potencias negativas de |grad u| por un único mecanismo (testear la
   ecuación con |grad u|^{-sigma}), que necesita que el lado derecho tenga signo y esté acotado
   lejos de cero. Donde el lado derecho se anula, lo que sale es una estimación **con peso**.
2. Lo que SÍ existe y sirve (sección 2): para p > 2 y soluciones que cambian de signo de
   -Delta_p u = f(u), f(t) ~ |t|^{k-1}t (autofunciones: k = p-1), Mercuri–Riey–Sciunzi (SIAM J.
   Math. Anal. 2016, arXiv:1601.07211) prueban
   `int |u|^{2(k+1)} |grad u|^{-(p-2)s} dx <= C` para todo s < (p-1)/(p-2), es decir
   **int |u|^{2p} |grad u|^{-sigma} <= C para todo sigma < p-1**, y
   `int u^2 |grad u|^{p-2-beta} |D^2 u|^2 <= C`. Mencionan explícitamente la segunda autofunción
   del p-Laplaciano. Versión local sin signo: Baratta–Sciunzi–Vuono, arXiv:2402.17566, Teor. 2.2.
3. El mismo paper da **regularidad W^{2,q} para p cerca de 2** (|p-2| < 1/C(n,q), C(n,q) la
   constante de Calderón–Zygmund), también para soluciones que cambian de signo. Eso cubre (y
   mejora) la hipótesis "C^{1,alpha} uniforme en p" que el borrador da por esperada. [INFERENCIA:
   la uniformidad en p de la cota hay que leerla de la demostración; es directa.]
4. Cerca de máximos/mínimos de e_k (lado derecho con signo): el enunciado de memoria del borrador
   es correcto. La constante depende de una cota inferior de f(u), de ||grad u||_inf, de la
   distancia sigma-(p-1) y de 1/min{1,p-1}; **no explota cuando p -> 2** (fórmula explícita en
   Farina–Montoro–Sciunzi, arXiv:1210.1710, (4.8)). Brasco–Lindgren y Gatti rehacen la prueba
   justamente porque el original no dice de qué depende la constante.
5. Dimensión n >= 3: la continuación única para el p-Laplaciano sigue abierta (lo afirman
   Alessandrini 2020, Guo–Kar 2016, Grube 2026, Mercuri 2026). Granlund–Marola sólo dan un
   resultado condicional. No hay estimaciones de |{grad u = 0}| para lado derecho que se anula:
   sólo "f = 0 c.t.p. sobre {grad u = 0}" (Lou; Antonini–Ciraolo–Farina), cualitativo.
6. Trabajos que prueban unicidad por linealización con peso |grad u|^{p-2} (Brasco–Lindgren 2023;
   Ke 2023/25, que incluye **m -> 2** para soluciones positivas; He–Ke 2024/25): todos para
   soluciones POSITIVAS, todos por compacidad + Sobolev con peso uniforme, que sale de la
   estimación de Damascelli–Sciunzi con lado derecho positivo. No sortean la degeneración: la
   controlan con el signo. Ninguno trata soluciones nodales.
7. Camino que veo (sección 8, NO verificado): la estimación con peso del punto 2 reduce (N) al
   conjunto donde u y grad u son simultáneamente pequeños, y se combina de manera natural con el
   campo R = h_p - v u_p de Mercuri: `{|h_p| < eps} ⊂ {|R| < 2 eps^a} ∪ {|u|^{p-1} >= eps^a, |h_p| < eps}`.
   El segundo conjunto lo controla Mercuri–Riey–Sciunzi; el primero, la representación
   cuasiconforme de R. Esto atacaría el sub-caso (b) del borrador (silla en nivel no nulo) para
   p > 2, n = 2.

---

## 1. Damascelli–Sciunzi 2004 y 2006

**Citas.** L. Damascelli, B. Sciunzi, *Regularity, monotonicity and symmetry of positive solutions
of m-Laplace equations*, J. Differential Equations 206 (2004), no. 2, 483–515,
DOI 10.1016/j.jde.2004.05.012 (155 citas en Crossref). — L. Damascelli, B. Sciunzi, *Harnack
inequalities, maximum and comparison principles, and regularity of positive solutions of m-Laplace
equations*, Calc. Var. PDE 25 (2006), no. 2, 139–159, DOI 10.1007/s00526-005-0337-6.

**Estado: NO LEÍDOS (PDF inaccesible).** Lo que sigue es reconstrucción a partir de fuentes
secundarias leídas.

### 1.1 Numeración de los teoremas de DS04 [LEÍDO-2ª]

- **Teor. 1.1 de DS04** = enunciado global de la introducción (Hessiano con peso + sumabilidad de
  1/|Du|). Fuente: P. Le, arXiv:2609.07877, Teor. 12 y Obs. 13 ("Estimate (7) is proved in
  [6, Theorem 1.1] under the global hypotheses that Omega be bounded and smooth and that
  u in C^1(closure Omega) solve the Dirichlet problem (2)"); P. Le, arXiv:2408.15574, Teor. 2
  ("The proof ... is almost the same as that of [8, Theorem 1.1]").
- **Teor. 2.2 de DS04** = estimación del Hessiano con peso; **Teor. 2.3 de DS04** = sumabilidad
  de 1/|Du|. Fuentes: M. Gatti, arXiv:2502.11759, Sec. 3.2 y Apéndice A ("This is essentially
  Theorem 2.3 in [15]"; "adaptation of ... Theorem 2.2 and Theorem 2.3 in [15]"); W. Ke,
  arXiv:2312.15007, Teor. A.5 ("This is [8, Theorem 2.3]"); Brasco–Lindgren, arXiv:2201.03394,
  Apéndice C.
- **Corolario 2.1 de DS04** = Hessiano con peso en abiertos interiores, sin hipótesis de signo.
  Fuente: Mercuri–Riey–Sciunzi, arXiv:1601.07211, prueba de la Prop. 1.1.
- **Teor. 3.1 y 3.2 de DS04** = desigualdades de Sobolev y Poincaré con peso. Fuentes: Gatti
  (Sec. 2.2: "originally proven in Theorem 3.1 and Theorem 3.2 of [15]"); Le 2408.15574, Teor. 3.

### 1.2 Enunciados (como aparecen reproducidos) [LEÍDO-2ª]

Marco: Omega dominio acotado suave de R^N, N >= 2, 1 < m < infinito, u en C^1(closure Omega)
solución débil de -Delta_m u = f(u), u > 0 en Omega, u = 0 en el borde, f localmente Lipschitz.

**(a) Hessiano con peso** (Le 2609.07877, Teor. 12, citando [DS04, Teor. 1.1 y (1.2)]): u_{x_i}
pertenece a H^{1,2}_{rho,loc} con rho = |Du|^{m-2}, |Du|^{m-2} Du pertenece a W^{1,2}_loc, las
derivadas u_{x_i} resuelven la ecuación linealizada L_u(u_{x_i}, phi) = 0, y para todo
Omega' ⋐ Omega, todo beta < 1 y todo gamma < N-2 (gamma = 0 si N = 2)

    sup_y  int_{Omega'}  |Du|^{m-2-beta} ||D^2 u||^2 / |x-y|^gamma  dx  <=  C.

Esta parte **no usa signo de f** (confirmado en Montoro–Muglia–Sciunzi–Vuono, arXiv:2311.05388,
Teor. 1.1 y el comentario posterior; en Mercuri–Riey–Sciunzi, Prop. 1.1: "no sign assumption on u
nor on the source term f is required"). Rango de beta en 2311.05388: 0 <= alpha < p-1 si
1 < p <= 2, alpha en [0,1) si p > 2.

**(b) Sumabilidad de 1/|Du|** (Le 2609.07877, (7); Le 2408.15574, (3); Gatti Teor. 3.1; Ke
Teor. A.5; Baratta–Sciunzi–Vuono Teor. 2.3): si además f(s) > 0 para s > 0,

    sup_x  int_{Omega}  |Du|^{-(m-1) r}  |x-y|^{-gamma}  dy  <=  C,    para todo r < 1, gamma < N-2
                                                                     (gamma = 0 si N = 2),

en particular |Z_u| = 0. **El enunciado de memoria del borrador es correcto.** Vale para todo
1 < m < infinito (no hay restricción en m en esta parte). Es global en Omega porque, con f > 0 y
u > 0, el lema de Hopf da |Du| > 0 cerca del borde; la parte interior es local.

Versiones locales explícitas [LEÍDO]:
- Baratta–Sciunzi–Vuono, arXiv:2402.17566, Teor. 2.3 ("see [10]" = DS04): Omega dominio, p > 1,
  u en C^{1,beta}_loc solución de -Delta_p u = f(x), f en W^{1,1}_loc ∩ C^{0,beta'}_loc,
  **f >= tau > 0 en Omega (o f <= tau < 0)**. Entonces para Omega~ ⋐ Omega, |Z_u| = 0 e
  int_{Omega~} |grad u|^{-(p-1)r} <= C para todo r < 1, C = C(p, r, Omega~, f, ||grad u||_{L^inf_loc}).
- Montoro–Muglia–Sciunzi–Vuono, arXiv:2311.05388, Teor. 1.2 (caso vectorial): exponente
  sigma < 2p-3 si 1 < p <= 2, sigma < p-1 si p > 2; C = C(f, n, p, gamma, sigma, tau, Omega~).
- P. Le, arXiv:2609.07877, Teor. 5 y Lemas 16–17 (prueba completa, 3 páginas, la leí entera):
  para 1 < p < 2, 0 <= sigma < p-1, int_{B_r(x0)} |Du|^{-sigma} <= C r^{N-2+kappa} con
  kappa = min{1, tau(p-beta)}, beta = max{0, sigma+2-p}; **C depende sólo de N, p, sigma,
  ||Du||_inf, [Du]_{C^{0,tau}}, min f(u) y sup |f'(u)|** sobre Omega'. Dice que los argumentos
  se extienden a 2 <= p < 3 literalmente. (Preprint de septiembre de 2026, sin referato; el autor
  declara uso de herramientas de IA en la redacción. Los Lemas 16–17 son elementales y los
  verifiqué línea por línea: son correctos.)
- Spadaro–Vuono, arXiv:2507.16402, Teor. 1.7–1.8: versión global **en dominios convexos sin
  regularidad del borde** (sirve para la caja), para operadores a(|grad u|), con f >= tau_x > 0
  o f <= -tau_x < 0 en B_rho(x) ∩ Omega.

**(c) Sobolev con peso** (Gatti 2502.11759, Teor. 2.1; Farina–Montoro–Sciunzi 1210.1710,
Teor. 5.1): Omega acotado, rho >= 0 con

    sup_x  int_Omega  rho^{-t} |x-y|^{-gamma} dy  <=  C*,   t = (p-1) r/(p-2),  r en ((p-2)/(p-1), 1),
                                                           gamma < n-2 (gamma = 0 si n = 2).

Entonces ||w||_{L^q(Omega)} <= C_S ||grad w||_{L^2(rho)} para w en H^{1,2}_{0,rho} y todo
q < 2*(t), con 1/2*(t) = 1/2 - 1/n + (1/t)(1/2 - gamma/(2n)), y **C_S = C^ (C*)^{1/(2t)}
(C_M)^{1/(2t)'}** explícita. El mayor exponente es 2_M con 1/2_M = 1/2 - 1/n + (p-2)/((p-1) n) > 2.
Poincaré con peso: int w^2 <= C_P(Omega) C_S^2 int rho |grad w|^2, con C_P -> 0 si |Omega| -> 0.

Lectura para (N): con rho = |grad u|^{p-2} la hipótesis es int |grad u|^{-(p-2)t} <= C* con
(p-2)t = (p-1)r < p-1. Cuando p -> 2+, t puede tomarse tan grande como se quiera; la condición
"kappa > n/2" del brief es exactamente la condición rho^{-1} en L^t, t > n/2 (Trudinger).

**(d) DS06** (enunciados leídos en Le 2609.07877, Sec. 1.1): Teor. 1.1 = desigualdad de Harnack
débil para el linealizado L_u; Teor. 1.2 = principio del máximo fuerte para L_u; Teor. 1.3 =
Z_u = {0} en dominios convexos y simétricos; Teor. 1.4 = principio de comparación fuerte
("Teorema A" en Le): u, v en C^1(closure Omega), (2N+2)/(N+2) < p < 2 o p > 2, una de las dos
solución de (2) con f positiva y localmente Lipschitz, -Delta_p u + Lambda u <= -Delta_p v + Lambda v,
u <= v; entonces u ≡ v o u < v. La restricción p > (2N+2)/(N+2) viene de exigir rho en L^t con
t > N/2 (para p < 2 el peso es no acotado). Le la reemplaza por 3/2 < p < 2 y muestra con el
ejemplo u = c - |x_1|^{p'}/p' que el exponente p-1 en (b) es óptimo (Prop. 9).

### 1.3 De qué depende la constante. ¿Uniforme cuando m -> 2?

- **El paper original no lo dice** [LEÍDO en Brasco–Lindgren 2201.03394, Sec. 1.4: "the results
  in [11] are stated for positive solutions ... without explicit a priori estimates, thus it is not
  clear whether these regularity estimates hold uniformly or not ... a non-negligible part of the
  paper is devoted to reprove these results"]. Lo mismo Gatti (Obs. A.1): "the dependence on f of
  the constant C ... is clear and through min_{[u_0, C_0]} f".
- **Fórmula explícita** [LEÍDO: Farina–Montoro–Sciunzi, arXiv:1210.1710 (Math. Ann. 357 (2013)),
  Prop. 4.2, ec. (4.8)]: para -Delta_p u = h(x), h en C^1, 0 < mu <= inf h en Omega'_delta,
  max{p-2, 0} <= tau < p-1,

      int_{Omega'} |grad u|^{-tau} |x-y|^{-gamma} <= C*,

  con C* combinación explícita de: 1/mu y 1/mu^2 (cota inferior del lado derecho),
  1/(p-tau-1), max{p-1,1}^2, potencias K^{p-1-tau}, K^{2p-2-tau} de K = sup|grad u|,
  W = sup|grad h|, 1/delta^2, gamma, N y el número S de bolas del cubrimiento.
- [INFERENCIA, de (4.8) y de los Lemas 16–17 de Le] Nada explota en p = 2: las únicas
  singularidades son tau -> p-1, mu -> 0 y p -> 1. **Para sigma = kappa|p-2| (lo que pide la
  versión débil de (N)) la constante es uniforme para p en un entorno de 2**, siempre que el lado
  derecho esté acotado lejos de cero en la región. En el proyecto: cerca de los máximos y mínimos
  de e_k, donde lambda|u|^{p-1} >= c_0 > 0, la versión débil (y la fuerte, con cualquier
  gamma < p-1) de (N) vale con constantes uniformes. Esto confirma el segundo ítem de "Where the
  difficulty is located" del borrador. Falta escribirlo, pero es rutina (2 lemas).
- El mecanismo, para que se vea dónde entra el signo (Le, Lema 17): se testea la ecuación con
  psi^2 (|Du|^2 + eps^2)^{-sigma/2}; queda
  `c_0 int psi^2 g_eps <= 2 int psi |Dpsi| |Du|^{p-1-sigma} + sigma int psi^2 (...)^{-sigma/2-1} |Du|^p ||D^2 u||`
  y el último término se absorbe con Cauchy–Schwarz y el Hessiano con peso (beta >= sigma+2-p < 1).
  Sin f(u) >= c_0 > 0 el lado izquierdo no controla nada.

**No cubre soluciones que cambian de signo**: (b) necesita f(u) con signo en la región. (a) sí.

---

## 2. Lado derecho que se anula: Sciunzi 2007, Sciunzi 2014 y, sobre todo, Mercuri–Riey–Sciunzi 2016

### 2.1 B. Sciunzi, NoDEA 14 (2007), 315–334, DOI 10.1007/s00030-007-5047-7 — NO LEÍDO

[RESUMEN, snippet del PDF del autor] El abstract dice que extiende "to the case of changing sign
nonlinearities some results known in the case f(s) > 0 for s > 0". Es decir: **soluciones
positivas, no linealidad f que cambia de signo** (no soluciones que cambian de signo).
[LEÍDO-2ª en 1601.07211, 2402.17566, 1710.07506] Se lo cita, junto con DS04 y Sciunzi 2014, para:
u en W^{2,2}_loc si 1 < p < 3; si p >= 3 y el lado derecho es estrictamente positivo,
u en W^{2,q}_loc para q < (p-1)/(p-2), óptimo.

### 2.2 B. Sciunzi, Commun. Contemp. Math. 16 (2014), no. 6, 1450013, DOI 10.1142/S0219199714500138 — NO LEÍDO

[RESUMEN, Crossref] "We prove some sharp estimates on the summability properties of the second
derivatives of solutions to the equation -Delta_p u = f(x), under suitable assumptions on the
source term. As an application, we deduce some strong comparison principles for the p-Laplacian,
in the case of vanishing source terms."
[LEÍDO-2ª en Le 2609.07877] Teor. 3.1 = estimación de sumabilidad de |Du|^{-sigma} con exponente
sigma < p-1; Teor. 4.1 = Sobolev con peso; Teor. 1.3–1.4 = comparación fuerte "extended to
possibly vanishing source terms but where one of the two functions is still required to solve the
equation and the exponent is still constrained to (2N+2)/(N+2) < p < infinito"; Ejemplo 5.2 =
conjunto crítico que es una hipersuperficie con |Du| ~ dist^{1/(p-1)}; las funciones test llevan un
factor extra |x - x_0|^{-mu} con x_0 en Z_u (usa la regularidad óptima de Teixeira).
[RESUMEN, snippet] "It is an open problem to understand if the positivity assumption on the source
term ... can be removed. We will show here that in general it is not necessary"; "it is a common
feeling that, at least in the case p > 2, the strong comparison principle could fail if the source
term change sign".
**No pude determinar la hipótesis exacta sobre f** (creo [MEMORIA, poca confianza] que es
f(x) >= 0 con una condición sobre cómo se anula). Tampoco sé si admite f con cambio de signo;
los snippets sugieren que no. **Hay que conseguir este PDF** (es el más cercano a nuestro caso
entre los que no pude abrir).

Cómo trata la literatura posterior los ceros de f(u) [LEÍDO: Esposito–Farina–Montoro–Sciunzi,
arXiv:2002.11970 (Math. Ann. 2022) y arXiv:2112.09552 (Calc. Var. 2022)]: trabajan sólo en las
componentes de Omega \ Z_{f(u)}, donde f(u) tiene signo ("under the assumption (f_u) ... |grad u|^{-1}
has the summability properties exposed by Theorem 3.1 in [24]"), y cruzan Z_{f(u)} con argumentos
geométricos (planos móviles), no con estimaciones. No hay estimación a través del conjunto de
ceros de f(u).

### 2.3 C. Mercuri, G. Riey, B. Sciunzi, *A regularity result for the p-Laplacian near uniform ellipticity*, SIAM J. Math. Anal. 48 (2016), no. 3, 2059–2075, DOI 10.1137/16M1058546, arXiv:1601.07211 — **[LEÍDO completo: `C_dl/1601.07211.txt`]**

**Es la referencia más útil que encontré.** Trata explícitamente soluciones que cambian de signo
y p cerca de 2, y nombra la segunda autofunción del p-Laplaciano ((1.8), pág. 4).

Marco de la Sec. 4: Omega acotado suave, u en C^{1,alpha}(closure Omega) ∩ W^{1,p}_0 solución de
-Delta_p u = f(u), u = 0 en el borde; **sin hipótesis de signo sobre u**; para p > 2, f localmente
Lipschitz con

    H1)  lim_{t->0} f(t)/(|t|^{k-1} t) = gamma > 0  para algún k > 0,     H2)  f(0) = 0, f(t) t > 0 si t != 0.

(Autofunciones: f(t) = lambda |t|^{p-2} t, k = p-1.)

- **Prop. 4.1 (Hessiano con peso).** Para todo beta en [0,1):
  `int_Omega (eps + |grad u_eps|^2)^{(p-2-beta)/2} |D^2 u_eps|^2 u^2 <= C`, C = C(beta, p, n, f)
  independiente de eps; vale para eps = 0: **int_Omega |grad u|^{p-2-beta} |D^2 u|^2 u^2 <= C.**
  (Global, hasta el borde, sin pedir grad u != 0 en el borde: el peso u^2 mata el borde.)
- **Prop. 4.2.** Para p > 2 y 1 <= s < (p-1)/(p-2):
  `int_Omega |u|^{2(k+1)} / (eps + |grad u_eps|^2)^{(p-2)s/2} <= C`; vale para eps = 0.
  Con k = p-1 y sigma = (p-2)s: **int_Omega |u|^{2p} |grad u|^{-sigma} <= C para todo sigma < p-1.**
  Prueba: test psi = |u|^{k+1} u (eps + |grad u_eps|^2)^{-(p-2)s/2}, H1–H2 dan f(u) psi >= lambda' |u|^{2(k+1)} (...),
  Young y Prop. 4.1 con beta = (p-2)(s-1).
- **Prop. 4.3.** Si max{2(k+1)/k, r} < (p-1)/(p-2): `int_Omega (|f(u)| / |grad u|^{p-2})^r <= C`.
- **Teor. 1.4.** q >= 2, |p-2| < 1/C(n,q) (C(n,q) = constante de ||D^2 w||_q <= C ||Delta w||_q
  en W^{2,q}_0). Si 1 < p <= 2: u en W^{2,q}(Omega). Si p > 2: lo mismo si además
  max{2(k+1)/k, q} < (p-1)/(p-2). Consecuencia: para todo gamma en (0,1) hay p_1 < 2 < p_2 tales
  que u en C^{1,gamma}(closure Omega) si p en (p_1, p_2). Para la segunda autofunción (k = p-1):
  vale si p < min{2 + 1/C(n,q), 1 + sqrt 2}.
- Versión sin signo para f = f(x) (Prop. 1.2/2.3): `int_Omega f^2 / |grad u|^{(p-2)q} <= C` para
  1 <= q < (p-1)/(p-2), p > 2, si grad u != 0 en el borde. Test: psi = f phi^2 (eps+|grad u_eps|^2)^{-(p-2)q/2}.
- Problema abierto C) del paper: si vale (1.3) (Hessiano con peso SIN el factor u^2) hasta el
  borde cuando el gradiente se anula en el borde (línea nodal que toca el borde).

Versión local publicada de la última estimación [LEÍDO: Baratta–Sciunzi–Vuono, arXiv:2402.17566,
Teor. 2.2 y Teor. 1.3]: Omega dominio cualquiera, f(x) en W^{1,1}_loc ∩ C^{0,beta'}_loc, **sin
signo**: `int_{Omega~} f^2 (eps + |grad u_eps|^2)^{-q(p-2)/2} <= C` para p > 2, 1 <= q < (p-1)/(p-2);
y u en W^{2,q}_loc si |p-2| < 1/C(n,q) (para p > 2, además q < (p-1)/(p-2)).

**De qué dependen las constantes.** Los enunciados dicen C = C(p, n, f) o
C = C(p, q, Omega~, f, ||grad u||_{L^inf_loc}). [INFERENCIA, leyendo las pruebas de las Props.
4.1–4.3 y de los Teor. 1.3–1.4] Entran: M = sup ||u_eps||_{W^{1,inf}}, la constante de Lipschitz
de f en [-||u||_inf, ||u||_inf], la constante lambda' de H1–H2, 1/(1-beta), y en el Teor. 1.4 el
factor 1/(1 - C(n,q)|p-2|). Para f(t) = lambda|t|^{p-2}t con p en [2, 2+delta] todo eso es
uniforme (f' = lambda(p-1)|t|^{p-2} acotada, lambda' = lambda). **No está enunciado como uniforme
en p; hay que escribirlo.** Para p < 2 la prueba del Teor. 1.4 es trivial (los pesos no son
singulares) y da ||D^2 u||_q <= C(n,q) ||f(u)||_q M^{2-p} / (1 - C(n,q)(2-p)).

**Qué aporta a (N).**
(i) Estimación con peso, válida a través del conjunto nodal, en cualquier dimensión, para p > 2:
por Chebyshev, `|{ |grad u| < eps, |u| >= eta }| <= C eps^sigma eta^{-2p}` (sigma < p-1). Con
eps = e^{-L/|p-2|} esto es doblemente exponencial salvo donde |u| es también exponencialmente
pequeño. **(N) queda reducida al conjunto { |u| < eps^a, |grad u| < eps }**, con a > 0 fijo tan
chico como se quiera (por ejemplo a = sigma/(4p)): un entorno de los "ceros comunes aproximados".
(ii) Cotas W^{2,q} uniformes para p cerca de 2: reemplazan la hipótesis de C^{1,alpha} uniforme
del borrador ("we expect this") por un teorema publicado, modulo adaptar el dominio (la caja no
es suave; tras la reflexión impar se puede usar la versión local de Baratta–Sciunzi–Vuono, o
Calderón–Zygmund periódico).
(iii) [INFERENCIA] Convergencia fuerte u_j -> e en W^{2,q} para todo q < infinito: en
-Delta u_eps = (p-2) Delta_inf u_eps/(eps+|grad u_eps|^2) + f/(...)^{(p-2)/2} el primer término
tiene norma L^q <= |p-2| ||D^2 u||_q -> 0 y el segundo converge c.t.p. a lambda e y está acotado
en L^r con r > q (Prop. 4.3), luego converge en L^q.

**Qué le falta.** No dice nada donde u y grad u son ambos pequeños: el peso |u|^{2p} (o f^2) se
anula justo ahí. Es p > 2; para p < 2 no hay enunciado con potencia negativa del gradiente y lado
derecho que se anula (la prueba debería adaptarse, pero f'(u) = lambda(p-1)|u|^{p-2} deja de ser
acotada: no es automático). Dominio suave.

---

## 3. Lou 2008 y la medida del conjunto crítico

**Cita.** H. Lou, *On singular sets of local solutions to p-Laplace equations*, Chinese Ann. Math.
Ser. B 29 (2008), no. 5, 521–530, DOI 10.1007/s11401-007-0312-y. **NO LEÍDO** (sin copia abierta;
Crossref no tiene abstract).

- [RESUMEN, snippet del abstract en la página de la revista] "the right-hand term of a p-Laplace
  equation is zero on the singular set of a local solution"; se aplica a un problema de control
  óptimo.
- [LEÍDO-2ª: Attouchi–Ruosteenoja, arXiv:1710.07506, pág. ~15] "For g in L^r(Omega) with
  r > max(2, n/p) and p in (1, infinito), Lou proved in [49] that weak solutions [de -Delta_p u = g]
  satisfy |Du|^{p-1} in W^{1,2}_loc(Omega)."
- [LEÍDO-2ª: Antonini–Ciraolo–Farina, arXiv:2112.09087, nota 3 y texto antes de la Prop. 1.6] Lou
  prueba sólo |grad u|^{p-1} en H^1_loc (no el campo vectorial), y "the measure of critical points
  ... was firstly proved in [18] in the Euclidean case and under more restrictive assumptions on f".

**Enunciado limpio (sucesor que sí leí).** C. A. Antonini, G. Ciraolo, A. Farina, *Interior
regularity results for inhomogeneous anisotropic quasilinear equations*, arXiv:2112.09087
(Math. Ann. 2023) [LEÍDO, Teor. 1.1, Prop. 1.6, Cor. 1.7]: u en W^{1,p}_loc solución local de
-div(a(grad u)) = f, f en L^q_loc con q = 2 si p >= 2n/(n+2), q = (p*)' si no. Entonces
a(grad u) en H^1_loc con estimación cuantitativa
||grad a(grad u)||_{L^2(B_{R/2})} <= C [R^{-n/2-1} ||a(grad u)||_{L^1(B_2R \ B_R)} + ||f||_{L^2(B_2R)}],
C = C(n, p, H); **Prop. 1.6: f(x) = 0 c.t.p. en {grad u = 0}; Cor. 1.7: si f != 0 c.t.p.,
|{grad u = 0}| = 0.**

**¿Cuantitativo? No.** Es la observación "el gradiente de una función de Sobolev se anula c.t.p.
en sus conjuntos de nivel" aplicada al campo de tensiones: div(V) = -f y grad V = 0 c.t.p. en
{V = 0}. No da ninguna tasa para |{|grad u| < eps}|.

**Para autofunciones:** f = lambda|u|^{p-2}u, así que sale {grad u = 0} ⊂ {u = 0} salvo medida
nula. Como además grad u = 0 c.t.p. en {u = 0}, queda |{grad u = 0}| = |{u = 0}|: el conjunto
crítico tiene medida nula si y sólo si el conjunto nodal la tiene, que es continuación única
(abierta en n >= 3). No aporta a (N) más que esa equivalencia.

---

## 4. Estimaciones de segundo orden para el campo de tensiones

Respuesta corta a las tres preguntas:
(1) **¿Cotas W^{1,2} del campo uniformes en p cerca de 2? Sí**, y sin signo del lado derecho.
(2) **¿Integrabilidad de |grad u|^{-gamma}? Sólo con lado derecho con signo** (siempre el
mecanismo de DS).
(3) **Lado derecho con cambio de signo:** se sabe todo lo "superior" (regularidad del campo,
Hessiano con peso, W^{2,q} para p cerca de 2) y nada "inferior" salvo las estimaciones con peso
f^2 o |u|^{2(k+1)} de la Sec. 2.3.
Observación estructural: todas estas estimaciones son cotas superiores de derivadas; (N) es una
cota inferior del gradiente. Ninguna la implica.

- **A. Cianchi, V. Maz'ya**, *Second-order two-sided estimates in nonlinear elliptic problems*,
  Arch. Ration. Mech. Anal. 229 (2018), 569–599; arXiv:1703.07446 (título del preprint:
  "Second-order L^2-regularity in nonlinear elliptic problems"; la identificación con el artículo
  de ARMA es por contenido, no la vi declarada). [LEÍDO: Teor. 2.1 y 2.3 del preprint]
  -div(a(|grad u|) grad u) = f, -1 < i_a <= s_a < infinito (p-Laplaciano: i_a = s_a = p-2).
  Teor. 2.1 (local): f en L^2_loc implica a(|grad u|) grad u en W^{1,2}_loc y
  `||a(|grad u|) grad u||_{W^{1,2}(B_R)} <= C (||f||_{L^2(B_2R)} + R^{-n/2} ||a(|grad u|) grad u||_{L^1(B_2R)})`,
  **C = C(n, i_a, s_a)**. Teor. 2.3: **en cualquier convexo acotado** (la caja), Dirichlet o Neumann,
  `C_1 ||f||_{L^2} <= ||a(|grad u|) grad u||_{W^{1,2}(Omega)} <= C_2 ||f||_{L^2}`,
  C_1 = C_1(n, s_a), C_2 = C_2(Omega, i_a, s_a). Las constantes dependen de p sólo a través de
  p-2 > -1: son uniformes para p cerca de 2 [INFERENCIA razonable; el paper no escribe la palabra
  "uniforme", pero la dependencia declarada es ésa]. Sin signo de f. No da potencias negativas.
- **Antonini–Ciraolo–Farina**, arXiv:2112.09087: ver Sec. 3. Además Teor. 1.4: f en L^r_loc,
  r > n, implica int_{B_{R/2} \ Z} H^2(grad u)^{p-2} ||D^2 u||^2 <= C. Sin signo.
- **Montoro–Muglia–Sciunzi**, *Optimal second order boundary regularity for solutions to
  p-Laplace equations*, arXiv:2305.08447 [RESUMEN: abstract e introducción]: f en W^{1,1} ∩ L^q,
  q > N, dominio suave, Dirichlet o Neumann; estimaciones óptimas de segundo orden del campo hasta
  el borde. Según Spadaro–Vuono (2507.16402, leído): |grad u|^{alpha-1} grad u en W^{1,2}(Omega)
  para alpha > (p-1)/2, dominios C^3, y u en W^{2,2}(Omega) para 1 < p < 3.
- **Montoro–Muglia–Sciunzi–Vuono**, arXiv:2311.05388 (vectorial) [LEÍDO: Teor. 1.1, 1.2]: ver 1.2.
- **Baratta–Sciunzi–Vuono**, *Third order estimates and the regularity of the stress field for
  solutions to p-Laplace equations*, arXiv:2402.17566 (aceptado en Commun. Contemp. Math.)
  [LEÍDO: Teor. 1.1–1.4, 2.2, 2.3]: para p cerca de 2 (rangos en términos de C(n,q)):
  |grad u|^{k-1} grad u en W^{2,1}_loc; |grad u|^{p-2} grad u en W^{1,alpha~}_loc (Teor. 1.2,
  p <= 2, sin signo); estimaciones de terceras derivadas con peso. Con signo de f mejoran los
  exponentes. Teor. 1.3 = W^{2,q}_loc local sin signo (ya citado).
- **Iandoli–Vuono**, arXiv:2502.06273 [LEÍDO: Teor. 1.1]: f en W^{2,l}_loc, l > n/2, k > 0; si
  |p-2| < C(k,l,n) entonces || |grad u|^k D^2 u ||_{L^inf(B_R)} <= C. Sin signo. Para autofunciones
  f = lambda|u|^{p-2}u está en W^{2,l} con l > n/2 sólo si n = 2 y p > 2 (y l -> 1 cuando p -> 2:
  no uniforme). Es cota superior; no ayuda a (N).
- **Iandoli–Spadaro–Vuono**, arXiv:2602.01926 (nov. 2026) [RESUMEN: abstract]: orden superior,
  |grad u|^{m-2} grad u en W^{m-1,q}_loc para p suficientemente cerca de 2.
- **Sciunzi–Spadaro–Vuono**, arXiv:2502.17067 (vectorial, global) [RESUMEN]; **Spadaro–Vuono**,
  arXiv:2507.16402 [LEÍDO: Teor. 1.1, 1.6–1.8]: global en convexos; integrabilidad de
  1/a(|grad u|)^beta sólo con f >= tau > 0 local.
- **Miao–Peng–Zhou**, arXiv:2207.06143 [RESUMEN]: ||D[|Du|^{p-2}Du]||_{L^2(Omega)} <= C||f||_{L^2}
  en convexos, coeficientes variables.
- **Dong–Peng–Zhang–Zhou**, *Hessian estimates for equations involving p-Laplacian via a
  fundamental inequality*, Adv. Math. 370 (2020) 107212 — NO LEÍDO, no encontré el preprint.
  [MEMORIA] Sobolev W^{1,2}_loc de |Du|^{(p-2+s)/2} Du para p-armónicas (f = 0) en R^n vía una
  desigualdad puntual para |D^2 v Dv|^2; no trata lado derecho ni potencias negativas.
  **S. Sarsa**, arXiv:2009.10102 [RESUMEN]: mejora de esa desigualdad elemental.

---

## 5. Dimensión n >= 3

**Estado de la continuación única: ABIERTA**, para p-armónicas y con más razón para autofunciones.
- G. Alessandrini, *A small collection of open problems*, arXiv:2003.11441 [LEÍDO, Sec. 1]:
  Problemas 1.1 (débil) y 1.2 (fuerte) para div(|grad u|^{p-2} grad u) = 0; "If n = 2 the strong
  unique continuation property holds true for any p > 1" (Bojarski–Iwaniec; Alessandrini; Manfredi).
- C.-Y. Guo, M. Kar, arXiv:1512.00673 (Nonlinear Anal. 143 (2016)) [LEÍDO, intro]: "it remains
  unknown even for the p-Laplace equations in higher dimensions".
- F. Grube, arXiv:2604.18571 (abril 2026) [LEÍDO, intro]: "For the p-Laplacian, the problem of
  unique continuation is open and only in spatial dimension d = 2 is it partially resolved"; su
  resultado para el p-Laplaciano fraccionario es puramente no local ("no real hope of proving the
  UCP for the p-Laplacian using this result asymptotically").
- C. Mercuri, arXiv:2611.06694 [LEÍDO parcialmente]: en N >= 3 sólo soluciones con simetría axial
  (se reduce al plano fuera del eje).

**Función de frecuencia.** S. Granlund, N. Marola, *On the problem of unique continuation for the
p-Laplace equation*, arXiv:1105.1241 (Nonlinear Anal. 2014) [LEÍDO, Sec. 2]:
F_p(r) = r int_{B_r} |grad u|^p / int_{∂B_r} |u|^p. Teor. 2.4: si F_p está definida y acotada en
(r_b, R_b], vale un doubling débil int_{∂B_{r*}} |u|^p <= 4 int_{∂B_r} |u|^p. Teor. 2.7: si F_p es
localmente acotada siempre que esté definida, vale la continuación única débil. "It remains an
open problem whether the frequency function F_p(r) is locally bounded." **Resultado condicional;
no encontré ningún trabajo posterior que pruebe la acotación de F_p ni una monotonía** (busqué
2015–2026).

**Medida de {grad u = 0} o de {|grad u| < eps} con u que cambia de signo, n cualquiera:** sólo lo
de la Sec. 3 (cualitativo, reduce a |{u = 0}|) y las estimaciones con peso de la Sec. 2.3. Nada
más. Las afirmaciones de "strong unique continuation of eigenfunctions for p-Laplacian" con
potenciales (Hadi–Tsouli y continuaciones; Castillo–Chaparro arXiv:2308.04049) aparecieron en la
búsqueda (sólo snippets); **no las abrí ni las verifiqué, y no las usaría como base sin leerlas**:
trabajos posteriores (Grube 2026, Mercuri 2026) siguen declarando el problema abierto en n >= 3.

**En el plano, lo cuantitativo que existe** (por si el Revisor de la línea Mercuri no lo trae):
Guo–Kar, arXiv:1512.00673 [LEÍDO: Teor. 1.1, 3.1, 3.5, Prop. 3.3] para
div(|grad u|^{p-2} grad u) + W·(|grad u|^{p-2} grad u) = 0 (deriva, sin término de orden cero):
F = |G|^{(p-2)/2} G, G = u_x - i u_y, resuelve una ecuación de Beltrami cuasilineal y
F = h(phi(z)) e^{omega(z)}, phi K-cuasiconforme, h holomorfa, omega transformada de Cauchy de
g en L^delta; "K and p_0 depend, explicitly, only on p" (k = (p-2)/(p+2) si p >= 2,
(2-p)/(3p-2) si p <= 2, así que K -> 1 cuando p -> 2). Prop. 3.3: **tres círculos de Hadamard
para aplicaciones K-cuasirregulares con constantes que dependen sólo de K**. Teor. 3.5: orden
máximo de anulación ||v||_{L^inf(B_r)} >= C_0^{C_1} r^{C_2 log C_0 + C_3 M}. Es el tipo de
cuantificación (representación con cotas) que el borrador pide para el sub-caso (a).

---

## 6. Unicidad / no degeneración vía el linealizado con peso

Ninguno trata soluciones que cambian de signo. Todos siguen el esquema de C.-S. Lin: por
contradicción, dos soluciones u_n != v_n, w_n = (u_n - v_n)/||u_n - v_n||_2 resuelve
-div(A_n grad w_n) = V_n w_n con A_n comparable a (|grad u_n|^{p-2} + |grad v_n|^{p-2}) Id;
compacidad de w_n en L^2 vía **Sobolev con peso uniforme**; el límite es una autofunción (o
solución del linealizado) que no puede existir.

- **L. Brasco, E. Lindgren**, *Uniqueness of extremals for some sharp Poincaré–Sobolev constants*,
  Trans. AMS 376 (2023); arXiv:2201.03394 [LEÍDO: intro, Sec. 1.4, Apéndice C]. p > 2 FIJO,
  q -> p+: los extremales de lambda_{p,q} son únicos para q cerca de p (Teor. 1.1; Omega de clase
  C^{1,alpha}). Problema límite = primera autofunción (positiva). **Cómo sortean la degeneración:**
  no la sortean; rehacen DS04 con constantes uniformes (Prop. C.2: Hessiano con peso; Prop. C.4 y
  Teor. C.5: int |grad u|^{-r}|x-y|^{-gamma} uniforme, usando inf_E u > 0 lejos del borde y Hopf +
  C^{1,chi} uniforme cerca del borde), obtienen inmersión compacta del espacio con peso en L^t, y
  cierran con una identidad de Picone con peso. Dicen que no pudieron extenderlo a todas las
  soluciones positivas.
- **W. Ke**, *Uniqueness of positive solutions for m-Laplacian equations with polynomial
  non-linearity*, arXiv:2312.15007 (v2, junio 2025) [LEÍDO: Teor. 1.1–1.2, 2.3–2.4, A.5, Sec. 5].
  **Teor. 1.1 es exactamente "el m-Laplaciano como perturbación del Laplaciano":** si
  -Delta u = lambda u + u^{p-1} tiene una única solución positiva no degenerada, entonces existe
  delta_1 tal que para m en (2, 2+delta_1] el problema -Delta_m u = lambda u^{m-1} + u^{p-1} tiene
  una única solución positiva. Prueba: contradicción con m_k -> 2, cota L^inf uniforme por blow-up
  y Liouville, C^{1,beta} uniforme, w_k compacto en L^2 y débil en W^{1,theta} por Sobolev con
  peso uniforme (Teor. 2.4, válido para m en [1+delta_1, 1+1/delta_1]: afirma uniformidad en m),
  paso al límite en int <A_k grad w_k, grad phi> usando |{grad u = 0}| = 0 para el límite u.
  Soluciones positivas, m > 2, dominio C^2. Es un preprint; no verifiqué los detalles (el paso al
  límite está escrito de forma muy sucinta).
- **R. He, W. Ke**, arXiv:2411.15227 (v2, sept. 2025) [LEÍDO: enunciados]: p-Laplaciano de Finsler,
  3/2 < p < 2, -Delta_p^F u = u^q; unicidad para q cerca de p-1 y bajo perturbación de la norma F.
  Soluciones positivas. Trabajan en X^{1,2}_0(Omega; |grad u|^{p-2}).
- **A. Pistoia, G. Vaira**, *Nondegeneracy of the bubble for the critical p-Laplace equation*,
  arXiv:1903.11011 [RESUMEN]: linealizado en el espacio con peso |grad U|^{p-2} para la burbuja
  explícita (un solo punto crítico, peso explícito): no hace falta ninguna estimación tipo (N).
- **Kaufmann–Ramos Quoirin–Umezu**, arXiv:2001.11318 [RESUMEN]: unicidad de minimizantes para q
  cerca de p con peso indefinido; no es un argumento de no degeneración del linealizado.
- **Hynd–Lindqvist**, arXiv:2612.14120 (dic. 2026) [RESUMEN]: aislamiento del primer autovalor
  vectorial; no usa linealización con peso; cita los ejemplos de Bobkov.

**Lectura para el proyecto.** El esquema por compacidad (Lin/Brasco–Lindgren/Ke) aplicado a dos
autofunciones nodales u_k != u'_k con p_k -> 2 necesitaría compacidad en L^2 de w_k, o sea un
Sobolev con peso uniforme, o sea int |grad u|^{-(p-2)t} acotada con t > n/2: **es otra vez la
versión débil de (N) con kappa > n/2**. No es un camino alternativo; es el mismo obstáculo. Lo
único que cambiaría es que la compacidad sólo hace falta "sin concentración de masa L^2 de w_k
en los puntos críticos nodales", que es más débil que (N) pero tampoco está en la literatura.

---

## 7. Rastreo 2015–2026

Revisados (todos descargados y al menos hojeados): 1601.07211 (2016), 1512.00673 (2016),
1703.07446 (2017), 1709.01281 (2017), 1710.07506 (2018), 2002.11970, 2002.11973 (2020),
2003.11441 (2020), 2112.09087, 2112.09552 (2021), 2201.03394 (2022), 2207.06143 (2022),
2305.08447, 2311.05388, 2312.15007 (2023), 2402.17566, 2408.15574, 2411.15227 (2024),
2502.06273, 2502.11759, 2502.17067, 2507.16402, 2511.01542 (2025), 2602.01926, 2604.18571,
2607.00617, 2609.07877, 2611.06694, 2612.14120 (2026).

Novedades respecto de DS04 que importan aquí:
- constantes explícitas / uniformes: FMS 2013 (fórmula), Brasco–Lindgren 2023, Gatti 2025
  (Calc. Var. 64 (2025), art. 261), Ke 2023/25, Le 2026;
- versiones locales, vectoriales, anisótropas, en convexos: BSV 2024, MMSV 2024, ACF 2023,
  Spadaro–Vuono 2025;
- estimación de Morrey int_{B_r} |Du|^{-sigma} <= C r^{N-2+kappa} (Le 2026);
- **lado derecho que se anula / u que cambia de signo: sólo Sciunzi 2014 y Mercuri–Riey–Sciunzi
  2016.** No encontré continuación de la Prop. 4.1–4.3 de MRS entre 2016 y 2026: los trabajos
  posteriores del grupo (BSV, MMSV, Spadaro–Vuono, Iandoli–Vuono) vuelven a f = f(x) y a "si f
  tiene signo, entonces 1/|grad u| es sumable";
- Grossi–Montoro–Sciunzi–Wang, arXiv:2511.01542 (2025): puntos críticos de soluciones estables
  positivas en el plano, p > 2 (los únicos puntos críticos son máximos y eventualmente sillas de
  índice cero). Positivas.

**Declaración explícita.** No encontré ningún resultado que dé (N) ni su versión débil para
autofunciones (o soluciones de -Delta_p u = f(u)) que cambian de signo, en ninguna dimensión, ni
para p fijo ni uniforme en p. Tampoco encontré el problema local del brief resuelto ni planteado.
Lo más cercano es: (i) MRS 2016 (estimación con peso |u|^{2p}, y W^{2,q} para p cerca de 2);
(ii) en el plano, la cota inferior puntual que se deduce de Mercuri 2026 en puntos de Sigma_0
(ya está en el borrador); (iii) Guo–Kar 2016 para la ecuación con deriva en el plano.

---

## 8. Caminos que veo (anotado aparte; NADA de esto está verificado)

**8.1 Reducción general (cualquier n, p > 2).** De MRS Prop. 4.2 (o BSV Teor. 2.2 con
f(x) = lambda|u|^{p-2}u): int |u|^{2p} |grad u|^{-sigma} <= C, sigma < p-1, uniforme en p cerca
de 2 [a escribir]. Entonces |{|grad u| < eps, |u| >= eps^a}| <= C eps^{sigma - 2pa}. Con
a = sigma/(4p): <= C eps^{sigma/2}. Resta sólo { |u| < eps^a, |grad u| < eps }.

Variante que da peso |u|^p en vez de |u|^{2p} y no necesita absorción [derivación propia, 10
líneas, a verificar]: testear con u psi^2 (|grad u|^2+eps^2)^{-sigma/2}; como f(u) u = lambda|u|^p >= 0,
`lambda int psi^2 |u|^p |grad u|^{-sigma} <= int psi^2 |grad u|^{p-sigma} + 2 int psi|grad psi||u||grad u|^{p-1-sigma} + C sigma H^{1/2}`,
H = int psi^2 |grad u|^{p-2-beta}|D^2 u|^2, beta = max{0, 2 sigma + 2 - p} < 1 si sigma < (p-1)/2.
H está acotado por el Hessiano con peso sin signo (DS04 Cor. 2.1) cuando f' es acotada (p >= 2).

**8.2 Plano, p > 2: combinación con el campo R de Mercuri (ataca el sub-caso (b)).** Con
h_p = |h|^{p-2}h, u_p = |u|^{p-2}u, R = h_p - v u_p, |v| <= 1 (Mercuri II, Lema 2.3, que vale en
discos chicos alrededor de CUALQUIER z_0, no sólo de ceros de u [LEÍDO]):

    { |h_p| < eps }  ⊂  { |R| < 2 eps^a }  ∪  { |u|^{p-1} >= eps^a,  |h_p| < eps }      (0 < a <= 1),

porque si |R| >= 2 eps^a y |h_p| < eps <= eps^a entonces |u|^{p-1} >= |v u_p| >= eps^a.
- Segundo conjunto: por 8.1 mide <= C eps^{c}, uniforme en p y en el nivel de la silla.
- Primer conjunto: R = F∘chi con chi K-cuasiconforme, K = p-1 (Lema 2.4); si se escribe, como en
  Guo–Kar Teor. 3.1, R = h(chi(z)) e^{omega(z)} con h holomorfa y ||omega||_inf controlada por las
  cotas de los coeficientes, y si R_j -> R_0 = ∂_z e - v_0 e uniformemente (R_0 tiene un cero
  simple en el cruce: ∂_z(x_1 x_2) = -i z/2), el principio del argumento da exactamente un cero
  simple zeta_j de h_j, |h_j(zeta)| >= c|zeta - zeta_j|, y por la distorsión Hölder de chi_j
  |{|R_j| < delta}| <= C delta^{2/K_j}.
  El cero de R_j NO necesita ser punto crítico de u_j: eso es lo que rompía el argumento del
  borrador en (b), y acá no se usa.
- Conclusión esperada: |{|grad u_j| < eps} ∩ B_r| <= C eps^{c} uniforme, que da (N) FUERTE local.
- Puntos a verificar: uniformidad en p de R_0 (radio) y de las cotas de A, B en el Lema 2.3;
  continuidad de v respecto de p (v es punto fijo de una contracción: plausible); forma
  cuantitativa de Bers–Nirenberg/Bojarski; todo para p > 2. Para p < 2 Mercuri I usa otro campo
  (R = h - v u) y además hace falta int |u|^{-gamma}.

**8.3 Lo que NO alcanza.** La convergencia fuerte en W^{2,q} (Sec. 2.3 (iii)) da
|{|grad u_j| < eps}| <= C (eps + ||grad u_j - grad e||_inf)^n, que sirve sólo para
eps >= |p-2|^{c}; para eps = e^{-L/|p-2|} con L grande no dice nada, porque D^2 u_j converge en
L^q pero no uniformemente (y no puede: u_j no es C^2 en los puntos críticos). No hay atajo
"blando".

**8.4 n >= 3.** 8.1 vale igual. El conjunto restante es un entorno del conjunto crítico nodal de
codimensión 2. No hay campo R ni cuasirregularidad. No encontré ninguna técnica; coincide con el
borrador.

---

## 9. Qué leer / qué intentar primero

1. **Mercuri–Riey–Sciunzi, arXiv:1601.07211, Sec. 4 (4 páginas).** Escribir las Props. 4.1–4.3 y
   el Teor. 1.4 para autofunciones en la caja reflejada, rastreando la dependencia en p:
   da (a) W^{2,q} y C^{1,gamma} uniformes para p cerca de 2 (cierra un "expected" del borrador) y
   (b) int |u|^{2p}|grad u|^{-sigma} <= C uniforme.
2. **Probar 8.2** (plano, p > 2, cruce interior): es corto si la representación de R es
   cuantificable. Guo–Kar, arXiv:1512.00673, Sec. 3 (Teor. 3.1, Prop. 3.3) es el modelo de cómo
   escribir la representación con constantes que dependen sólo de K.
3. **Escribir (N) cerca de máximos y mínimos** con constantes uniformes: Le, arXiv:2609.07877,
   Lemas 16–17 (más corto y local que DS04) o FMS, arXiv:1210.1710, Prop. 4.2 (fórmula (4.8)).
4. Conseguir y leer **Sciunzi, CCM 2014** (Teor. 3.1 y Ejemplo 5.2): es el único paper de la línea
   dedicado al lado derecho que se anula y no sé su hipótesis exacta.
5. Brasco–Lindgren, arXiv:2201.03394, Apéndice C y Sec. 2.4, como plantilla de "DS con constantes
   uniformes + inmersión compacta con peso variable"; Ke, arXiv:2312.15007, Sec. 5, como
   antecedente directo de "perturbación del Laplaciano" (para citar; soluciones positivas).

## 10. PDFs que no pude abrir y conviene que un humano consiga

| Paper | DOI | Copia de autor (host bloqueado aquí) |
|---|---|---|
| Damascelli–Sciunzi, JDE 206 (2004) 483–515 | 10.1016/j.jde.2004.05.012 | `www.mat.unical.it/~sciunzi/PDFPub/Regularity.pdf` |
| Damascelli–Sciunzi, Calc. Var. 25 (2006) 139–159 | 10.1007/s00526-005-0337-6 | `www.mat.unical.it/~sciunzi/PDFPub/Harnack_inequalities.pdf` |
| Sciunzi, NoDEA 14 (2007) 315–334 | 10.1007/s00030-007-5047-7 | `www.mat.unical.it/~sciunzi/PDFPub/Some_results.pdf` |
| **Sciunzi, Commun. Contemp. Math. 16 (2014) 1450013** (prioridad) | 10.1142/S0219199714500138 | `www.mat.unical.it/~sciunzi/PDFPub/Sciunzi%20CCM%20revised.pdf` |
| Lou, Chinese Ann. Math. Ser. B 29 (2008) 521–530 | 10.1007/s11401-007-0312-y | — |
| Dong–Peng–Zhang–Zhou, Adv. Math. 370 (2020) 107212 | no lo verifiqué; buscar por título | — |
| Cianchi–Maz'ya, ARMA 229 (2018) 569–599 (versión publicada; leí el preprint 1703.07446) | no lo verifiqué | — |

Qué verificar en DS04 cuando se consiga: texto literal de los Teor. 1.1, 2.2, 2.3, 3.1, 3.2 y del
Cor. 2.1 (la numeración de arriba viene de citas cruzadas coincidentes de Gatti, Ke, Le y MRS, no
del original), y la hipótesis exacta sobre f en cada uno.
