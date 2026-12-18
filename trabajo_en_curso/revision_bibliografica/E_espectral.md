# Informe del Revisor E — lado espectral

Fecha: 18/12/2026. Objetivos: (I) novedad de nuestros teoremas y de la conjetura local positiva;
(II) caminos alternativos a (N) para la unicidad local de autopares cerca de p = 2.

Niveles de evidencia: **[LEÍDO]** = leí el texto (indico archivo/sección); **[RESUMEN]** = abstract,
reseña o snippet; **[MEMORIA]** = lo recuerdo, no lo pude abrir; **[PROPIO]** = razonamiento mío,
no verificado por nadie (va aparte, en la sección 4).

Textos descargados por mí: `/tmp/claude-0/s/479549381670/scratchpad/revision/E_dl/` (un `.txt` por
identificador de arXiv). Scripts: `/tmp/claude-0/s/479549381670/scratchpad/revision/E_scripts/`.

---

## 0. Resumen ejecutivo

1. **No encontré nada que anticipe nuestros teoremas** (pendientes = valores críticos de G; racimos
   de ancho exp(-c/|p-2|); expansión de lambda_k(p) con min/max de G) **ni la conjetura local
   positiva** enunciada en general. Lo más cercano está en 1.1–1.3 (Barbatis–Lamberti, Bobkov,
   Binding–Rynne, Horák).
2. **Error en el borrador (importante).** La observación "What is known unconditionally" de
   `borrador_conjetura_local.tex` dice que para N <= 2 la parte (i) del teorema condicional vale
   siempre y que el primer caso abierto es N = 3. **Es falso para N = 2.** Anane–Tsouli excluye
   autovalores en (lambda_1(p), lambda_2(p)), pero no en (lambda_2(p), Lambda). El caso N = 2 es
   exactamente el aislamiento de lambda_2(p) por arriba, que está **abierto** (Bobkov–Galimov 2025
   lo dicen explícitamente; ver 1.4). El primer caso abierto de la conjetura es N = 2, y en
   rectángulos coincide con la parte local de una **conjetura numérica de Horák (2011)**.
3. **Frase de Bobkov que hay que atender en la redacción.** El abstract de arXiv:2604.01138 afirma
   que "a simple eigenvalue of the Laplacian can be a common point for several branches of
   eigenvalues of the p-Laplacian as p varies". No contradice la conjetura (las ramas pueden
   coincidir en un entorno de p = 2 y separarse después), pero un árbitro la va a leer como
   evidencia en contra. Además su Lema 2.8 muestra que delta(Lambda) -> 0 cuando el salto espectral
   se cierra (ver 1.3).
4. **No existe un teorema abstracto** de unicidad de la rama para perturbaciones solo
   log-Lipschitz, y no puede existir: doy un contraejemplo en dimensión 2 ([PROPIO], verificado
   numéricamente) con soluciones espurias a distancia exactamente exp(-1/eps). Es decir, nuestro
   Teorema de racimos delgados es óptimo a nivel abstracto, y cualquier demostración de la
   conjetura tiene que usar estructura de EDP (dónde se anula el gradiente), no solo el módulo de
   continuidad.
5. **Todos los caminos alternativos que encontré (grado, Morse/grupos críticos, función implícita
   en 1D/radial, linealización de Lin–Brasco–Lindgren, escuela de Takáč) pasan por la misma
   información que (N)**: una desigualdad de Poincaré/Sobolev con peso |grad u|^{p-2} para el
   linealizado. Ninguno la evita. Lo que sí aportan: (a) un precedente metodológico casi idéntico
   a nuestro teorema condicional (Brasco–Lindgren 2022, con las constantes de Damascelli–Sciunzi
   rastreadas uniformemente); (b) la condición exacta que hace funcionar 1D/radial ("donde se anula
   el gradiente, el lado derecho no se anula"), que es justo lo que falla en los puntos críticos
   nodales; (c) una reformulación limpia vía Poincaré–Hopf (sección 2.5).

---

## 1. (I) Novedad

### 1.1 Derivada en p de autovalores

**G. Barbatis, P. D. Lamberti, "Monotonicity, continuity and differentiability results for the
L^p Hardy constant", Israel J. Math. 215 (2016), 1011–1024; arXiv:1509.09107.**
[LEÍDO: `E_dl/1509.09107.txt`, Introducción y Apéndice.]
- Teorema 9 (Apéndice): Omega dominio acotado de clase C^{1,beta}; entonces p -> lambda_p (primer
  autovalor) es C^1 en (1, infinito) y
  lambda_p' = int |grad v_p|^p ln|grad v_p| - lambda_p int v_p^p ln v_p, con v_p > 0, int v_p^p = 1.
- Los autores dicen (Introducción): "our differentiability result can also be proved, with
  obvious simplifications, for the dependence of lambda_p on p. Since we have not found such
  result in the literature, we find it natural to state it in the Appendix." O sea: en 2015 la
  fórmula para lambda_1 no estaba en la literatura según ellos.
- Bobkov (arXiv:2604.01138, Lema 2.4, nota al pie 2) [LEÍDO] señala que la fórmula publicada tiene
  un factor p de más (proviene de su Lema 4) y la usa corregida; la extiende a rectángulos con la
  regularidad C^{1,beta} uniforme de su Lema 2.1.
- Solo primer autovalor. Nada sobre autovalores superiores ni sobre multiplicidad.

**P. Lindqvist, "On non-linear Rayleigh quotients", Potential Anal. 2 (1993), 199–218.**
[LEÍDO: `biblio1/lindqvist1993.txt`.] Teorema 3.2: p lambda_p^{1/p} < s lambda_s^{1/s} para
1 < p < s; Teorema 3.5: continuidad por derecha de lambda_1 en p; Teoremas 3.6, 6.1, 6.3:
convergencia de autofunciones. **No hay derivada.**

**Y. X. Huang, "On the eigenvalues of the p-Laplacian with varying p", Proc. AMS 125 (1997),
3347–3354** (DOI 10.1090/S0002-9939-97-03961-0). [MEMORIA] Continuidad de lambda_1 y lambda_2 en p.
No hay derivada.

**E. Parini 2011; M. Degiovanni, M. Marzocchi, Potential Anal. 43 (2015), arXiv DM15.**
[LEÍDO: `arxiv/DM15/DM15.txt`, Teorema 6.1 y Corolario 6.2.] Continuidad de todos los autovalores
variacionales en p si y solo si lambda_1 es continuo por izquierda. Solo continuidad.

**G. Ercole, J. Math. Anal. Appl. 404 (2013) 420–428; G. Anello, F. Faraci, A. Iannizzotto, Ann.
Mat. Pura Appl. 194 (2015), 767–779.** [RESUMEN] Tratan la dependencia en **q** (exponente del
espacio de llegada) de la mejor constante de W_0^{1,p} en L^q, no la dependencia en p del
autovalor. No son antecedente de nuestro G. No los pude abrir.

**Conclusión 1.1.** La derivada en p existe en la literatura **solo para lambda_1** (y por lo tanto
para autovalores de reflexión, que son primeros autovalores de celdas; así la usa Bobkov). No
encontré ninguna expansión de lambda_k(p), k >= 2, cerca de p = 2, ni el funcional G sobre un
autoespacio, ni la afirmación "pendiente = valor crítico de G". Búsquedas hechas: web (varias
formulaciones), buscador de arXiv por abstract. Resultado negativo honesto.

### 1.2 Trabajos que tratan p cerca de 2, ramas, o estructura de racimos

**V. Bobkov, "Non-Ljusternik–Schnirelman eigenvalues of the pure p-Laplacian exist",
arXiv:2604.01138v2.** [LEÍDO completo: `arxiv/Bob26a/Bob26a.txt`.]
- Teorema 1.1; Lema 2.2 (convergencia C^1 de las extensiones impares de autofunciones cuando
  p_n -> p, a_n -> a: sirve para nosotros, da convergencia C^1 hasta el borde); Lema 2.7 (en el
  cuadrado, para p cerca de 2: lambda_2 <= lambda_diag < lambda_vert si p > 2, y al revés si p < 2;
  basado en dos integrales numéricas no validadas, 88.0203 y 85.9285); Lema 2.8; Lema 2.13
  (**brecha espectral uniforme**: no hay autovalores del p-Laplaciano en un intervalo compacto
  libre de autovalores del Laplaciano, para (p,a) cerca de (2,1); es nuestra Proposición de
  localización, parte (a), en versión cualitativa por compacidad).
- No hay cota cuantitativa del tipo dist(lambda, sigma(-Delta)) <= C|p-2|, ni pendiente, ni
  racimos.
- Preguntas abiertas que plantea: Observación 3.5 (estabilidad del autovalor no LS frente a
  perturbaciones no simétricas del dominio); Observación 3.6 (conjetura de Horák, ver abajo, más
  la conjetura de Bobkov p*(a) = infinito para a >= 2); Sección 4 (expectativa
  lambda_2(p;cuadrado) < lambda_3(p;cuadrado) para p != 2; Teorema 4.1: lambda_3 < lambda_vert
  para p grande). **No enuncia nada equivalente a nuestra conjetura.**

**J. Horák, "Numerical investigation of the smallest eigenvalues of the p-Laplace operator on
planar domains", EJDE 2011, No. 132.** [LEÍDO: `arxiv/Hor11/Hor11.txt`, Sección 4.3 y conclusiones.]
- Conjetura (Sec. 4.3): "for a rectangle R = (0,a) x (0,b) with 0 < b < a there exists p_0 > 2
  such that u_2 has two nodal domains which for p < p_0 are rectangles with sides a/2 and b. For
  p > p_0 the nodal domains are not rectangular..."
- Datos (Tabla 4 y texto): cociente a/b = 2/1.9: pérdida de simetría entre p = 2.44 y 2.48;
  a/b = 2/1.75: entre 3.6 y 3.7; a/b = 2/1.6: entre 5.6 y 6.0. Para p < p_0, lambda_2 y el
  autovalor simétrico coinciden en todas las cifras calculadas.
- **Esto es exactamente el caso N = 2 de nuestra conjetura en rectángulos** (parte local: existe
  p_0 > 2), con evidencia numérica, y además muestra delta(Lambda) creciente con el salto
  espectral, como predice la heurística del borrador. Nuestra conjetura es mucho más general
  (todo k, todo n, ambos lados de 2) y hasta donde vi nadie la enunció así.

**P. A. Binding, B. P. Rynne, "Variational and non-variational eigenvalues of the p-Laplacian",
J. Differential Equations 244 (2008), 24–39.** [LEÍDO: `biblio1/binding2008.txt`, Secs. 4–6.]
- Problema periódico 1D con potencial q o peso r. Teorema 4.3: con coeficientes constantes todo
  autovalor es variacional. Teorema 4.5: para p != 2, k, n >= 1 y eps > 0 existe q periódico C^1
  con |q|_1 < eps tal que hay al menos n autovalores no variacionales en
  (lambda_k^0 - eps, lambda_k^0 + eps) con autofunciones de 2k ceros.
- **Teorema 5.1**: el conjunto sigma_{2k} de autovalores con autofunciones de 2k ceros es compacto
  no vacío y **los autovalores variacionales mu_{2k-1}, mu_{2k} son su mínimo y su máximo**.
- Proposiciones 6.2–6.3: el conjunto de autofunciones normalizadas de lambda_k^0 es un círculo
  (género 2) que genera un espacio de dimensión infinita; eso explica el desdoblamiento.
- Relación con lo nuestro: es el **análogo estructural más cercano** a nuestro Teorema de
  expansión (los LS son el mínimo y el máximo del racimo; lo que queda adentro no es LS). Pero el
  parámetro de perturbación es el potencial, no p; el problema no perturbado es no lineal con un
  círculo de autofunciones; y la técnica es de EDO (Prüfer, problemas separados). No hay
  funcional reducido tipo G ni pendientes. Conviene citarlo como antecedente del mecanismo.

**P. Drábek, P. Takáč, J. London Math. Soc. 81 (2010), 625–649.** [LEÍDO: Teorema 1.1.] Problema
periódico 1D con potencial eps q: dos autovalores LS mu_1^eps < mu_2^eps y un tercero entre ambos,
caracterizado por un minimax sobre una clase especial de curvas. Usa desigualdades de Poincaré
mejoradas (cuadratización alrededor de la autofunción). **P. Drábek, Abstr. Appl. Anal. 2012,
434631** [LEÍDO parcial]: survey; dice que en 1D se prueba que los LS agotan el espectro con
"ODE techniques (uniqueness of the solution of an associated initial value problem)".

**V. Bobkov, P. Drábek, J. Differential Equations 263 (2017), 1755–1772; arXiv:1605.01175.**
[LEÍDO: `arxiv/BD18/BD18.txt`, Teoremas 1.1, 1.3, 1.5, Corolario 1.4.] Disco. lambda_k < mu_k
(radial) para k >= 2; cruces de ramas lejos de p = 2 (Corolario 1.4: existe p_2 < 2 con
lambda_radial(p_2) = lambda_⊕(p_2), multiplicidad >= 3; Teorema 1.5: mu_k(p_k) = tau_n(p_k) para
algún p_k > 2). **No hay análisis perturbativo en p = 2**; cerca de 2 solo usa continuidad. Los
cruces ocurren lejos de 2 y son compatibles con la conjetura local.

**B. Audoux, V. Bobkov, E. Parini, Topol. Methods Nonlinear Anal. 51 (2018), 565–582;
arXiv:1704.03194.** [LEÍDO: `E_dl/1704.03194.txt`.] lambda_2 <= ... <= lambda_{N+1} <= lambda_⊖ en
la bola. "We are not aware of any multiplicity results for higher eigenvalues of the
p-Laplacian." Problemas abiertos (Sec. 4), ninguno es nuestra conjetura.

**T. V. Anoop, P. Drábek, S. Sasi, Proc. AMS 144 (2016); arXiv:1506.05184.** [LEÍDO:
`arxiv/ADS16/ADS16.txt`.] Segundas autofunciones de la bola no son radiales, para todo p; prueba
variacional (caracterización de lambda_2 + lema de deformación), no perturbativa. Problemas
abiertos (Obs. 4.2): ¿lambda_2 = tau_1?; ¿toda autofunción con autovalor > gamma_2 tiene al menos
tres dominios nodales?

**J. Benedikt, P. Drábek, P. Girg, Nonlinear Anal. 75 (2012), 4422–4435**
(DOI 10.1016/j.na.2011.06.012). [RESUMEN: abstract de una charla de Drábek hallado en búsqueda.]
La prueba **no es perturbativa en p = 2**: cálculo autovalidado para 1.01 <= p <= 226, asintótica
para p grande, y Parini para p cerca de 1. No lo pude abrir.

**L. Brasco, G. Franzina, Adv. Nonlinear Anal. 8 (2019); arXiv:1707.00867** [`arxiv/BF17`]:
problema subhomogéneo en conjunto disconexo; no es p cerca de 2. **C. Liu, M. Zhang,
arXiv:2104.05941** [LEÍDO: abstract y Sec. 6]: p-Laplaciano vectorial periódico (EDO); para p != 2
hay infinitas sucesiones de autovalores; conjeturan informalmente que "as p -> 2 ... each branch of
eigenvalues will shrink into a single eigenvalue of the Laplacian". Es el fenómeno de racimo en
otro problema (autovalor múltiple del problema lineal); sin expansión.

**Conclusión 1.2.** Ningún resultado del tipo "para p cerca de 2 el espectro debajo de un nivel
es LS", ni "ramas que nacen de autovalores simples", ni unicidad/simplicidad de autovalores
superiores cerca de 2. Los únicos tratamientos perturbativos en p = 2 son los de Bobkov (primer
orden, solo para ramas de reflexión) y el nuestro.

### 1.3 Trabajos posteriores a Bobkov 2604.01138; ¿alguien enunció la conjetura?

Búsqueda: buscador de arXiv (abstracts: "Ljusternik", "Schnirelman", "non-variational", "close to
2", "third eigenvalue", "higher eigenvalues") y web. Lo que cita o roza a Bobkov:

- **V. Bobkov, "On Pleijel-type nodal domain bounds for the p-Laplacian", arXiv:2606.31305.**
  [LEÍDO: abstract, índice, Obs. 3.4 y final.] Autovalores de cogénero; cota tipo Pleijel
  (asintótica en k), ley de Weyl, continuidad en p, y lambda_2 <= ... <= lambda_{N+1} <= lambda_⊖
  en la bola. Dice que la ley de Weyl para los autovalores de género sigue abierta. Usa
  lambda_k^{género} <= lambda_k^{cogénero}. **Nada sobre p cerca de 2 ni sobre nuestra conjetura.**
  Es asintótico en k: no reemplaza a (N) (ver 2.7).
- **R. Hynd, P. Lindqvist, "Isolation of the first eigenvalue of the vectorial p-Laplacian",
  arXiv:2612.14120 (8/12/2026).** [LEÍDO: Introducción.] Cita a Bobkov; solo aislamiento de
  lambda_1 (vectorial). "Even the set of scalar eigenvalues is not fully understood when p != 2
  and n >= 2." (También arXiv:2612.06366, Volkov–Voinalovych, mismo tema.)
- **N. Yessirkegenov, A. Zhangirbayev, arXiv:2610.27281 (11/2026).** [LEÍDO: Introducción.]
  Estabilidad en gradiente de la desigualdad de Poincaré L^p con exponente max{2,p}, confirma una
  conjetura de Fleckinger-Pellé–Takáč, cotas del salto lambda_2 - lambda_1. Cita a Bobkov. No
  toca autovalores superiores.
- **L. Brasco, L. Briani, F. Prinari, arXiv:2602.21118 (2/2026).** [LEÍDO parcial.] Niveles LS
  debajo del "espectro esencial" en abiertos generales; recuerda que es "a major open problem" si
  los LS agotan el espectro (anterior a Bobkov).
- **V. Bobkov, T. Galimov, "Inverse iteration method for higher eigenvalues of the p-Laplacian",
  arXiv:2504.12836.** [LEÍDO: Obs. tras Teorema 3.2 y Sec. 7.] Ver 1.4.
- S. Shimoyama, arXiv:2606.16376 (flujos espejo): no relevante.

**No encontré ningún trabajo que extienda Bobkov a p < 2, a ambos lados, a dimensión >= 3, ni que
enuncie una conjetura positiva.** (El buscador de arXiv solo busca en metadatos; no puedo
descartar algo que cite a Bobkov solo en el cuerpo del texto.)

**Sobre la frase de Bobkov** ("a simple eigenvalue ... common point for several branches").
[LEÍDO: abstract y p. 4.] Lo que demuestra: para p_0 > 2 cerca de 2 y a en (1, a*(p_0)),
lambda_2(p_0; R_a) < lambda_vert(p_0; R_a), mientras que ambas funciones de p tienden al autovalor
simple lambda_2(2; R_a). Como a*(p) depende de p (Lema 2.8, obtenido por continuidad en a desde el
cuadrado), para a > 1 fijo la desigualdad estricta se obtiene solo para p >= algún p_0(a) > 2; nada
impide lambda_2 = lambda_vert en [2, p*(a)], que es justamente la conjetura de Horák que Bobkov
cita en la Obs. 3.6 ("If this is true, then p*(a) -> 2 as a -> 1 by Lemma 2.8"). Consecuencias
para nosotros:
- la conjetura es compatible con Bobkov, pero **delta(Lambda) no puede ser uniforme cuando el
  salto espectral tiende a 0** (esto ya está demostrado por el Lema 2.8); conviene decirlo;
- cualquier demostración tiene que ser perturbativa con umbral dependiente del salto: un
  argumento "blando" de simetría (planos móviles, simetrización) que no vea el salto no puede
  funcionar, porque para a cerca de 1 la segunda autofunción **no** es la simétrica.

### 1.4 Qué se sabe incondicionalmente (y corrección al borrador)

- lambda_1 simple y aislado: Anane 1987; Lindqvist 1990 (+ addendum 1992). [MEMORIA; citado así
  en todos los textos leídos.]
- No hay autovalores en (lambda_1, lambda_2): Anane–Tsouli 1996 (Pitman Res. Notes 343). [MEMORIA;
  no lo pude abrir.] Caracterización de paso de montaña de lambda_2 y que toda segunda
  autofunción tiene exactamente dos dominios nodales: Cuesta–de Figueiredo–Gossez, J. Differential
  Equations 159 (1999), 212–238 [MEMORIA; citado en `E_dl/2610.27281.txt` ec. (1.7) y en
  `E_dl/1704.03194.txt`]. Teorema nodal: una autofunción de lambda_k tiene a lo sumo 2k - 2
  dominios nodales, Drábek–Robinson, J. Differential Equations 181 (2002), 58–71 [RESUMEN vía
  `E_dl/1704.03194.txt`].
- El espectro es cerrado [MEMORIA; en rectángulos sale del Lema 2.2 de Bobkov, LEÍDO].
- **Aislamiento de lambda_2: abierto.** Bobkov–Galimov, arXiv:2504.12836, observación 3 tras el
  Teorema 3.2 [LEÍDO]: "Suppose that the second eigenvalue lambda_2(Omega,p) is isolated in
  sigma(-Delta_p) ... the required isolatedness assumption does not seem to be proved for p != 2
  and D >= 2."
- Cingolani–Degiovanni–Vannella, arXiv:1611.02640, Introducción [LEÍDO]: "To our knowledge,
  nobody has so far excluded the possibility that sigma(-Delta_p) = {lambda_1} ∪ [lambda_2,
  +infinity)." y "it is not known if they [las tres sucesiones minimax] agree for m >= 3".
- Simplicidad de lambda_2: abierta en general. En la bola, si lambda_2 = lambda_⊖ la multiplicidad
  (en sentido LS) es al menos N [LEÍDO: Audoux–Bobkov–Parini]. Sobre lambda_3: nada general; en el
  cuadrado, Bobkov, Teorema 4.1 [LEÍDO]: lambda_3 < lambda_vert para p grande.
- En 1D y en el caso radial todo autovalor (radial) es simple y LS: ver 2.7.

**Corrección al borrador.** Con (S) y N = 2, la parte (i) del teorema condicional afirma que no
hay autovalores en (lambda_2(p), Lambda). Eso **no** se sigue de Anane–Tsouli; es el aislamiento
por arriba de lambda_2(p), abierto. Ejemplo concreto: en R_a con a > 1 no se sabe si
lambda_1(p; (0,a/2) x (0,1)) = lambda_2(p; R_a) para p cerca de 2 (conjetura de Horák). Lo que sí
es incondicional es el caso N = 1. Entonces:
- el primer caso abierto de la conjetura es **N = 2**;
- nuestro Teorema de racimos delgados ya da algo nuevo ahí: todo autovalor en (lambda_2(p),
  Lambda) está a distancia <= exp(-c/|p-2|) de lambda_2(p) ("casi aislamiento" de lambda_2);
- la conjetura implicaría, en cajas con lambda_2 simple y p cerca de 2, el aislamiento de
  lambda_2(p), que es un problema abierto conocido. Es un buen argumento de venta.

Otra consecuencia que conviene decir: bajo (S), las sucesiones minimax de género, índice
cohomológico y cogénero (= Drábek–Robinson) satisfacen
lambda_k^{gén} <= lambda_k^{índ} <= lambda_k^{cogén} (Bobkov 2606.31305, ecs. (1.6)–(1.7) [LEÍDO])
y caen en el mismo racimo; nuestro teorema las deja a distancia exp(-c/|p-2|), y la conjetura
implicaría que coinciden debajo de Lambda, cosa que tampoco se sabe para k >= 3. (Sub-conjetura
más débil y quizá más accesible: las tres sucesiones coinciden debajo de Lambda para p cerca de 2.)

---

## 2. (II) Caminos alternativos a (N)

### 2.5 Grado topológico y teoría de Morse

**M. del Pino, M. Elgueta, R. Manásevich, J. Differential Equations 80 (1989), 1–13**
(DOI 10.1016/0022-0396(89)90093-4). [MEMORIA + RESUMEN de catálogo; no lo pude abrir.]
Dimensión **1** (problema de Dirichlet en (0,T)). Calculan el grado de Leray–Schauder de
I - T_p^lambda en una bola centrada en 0 cuando lambda no es autovalor, deformando p hasta 2 (los
autovalores 1D son explícitos y continuos en p); recuerdo el valor (-1)^k para lambda entre el
k-ésimo y el (k+1)-ésimo autovalor. **Enunciado exacto y número de teorema: no verificados.**

**M. del Pino, R. Manásevich, J. Differential Equations 92 (1991), 226–251**
(DOI 10.1016/0022-0396(91)90048-E). [RESUMEN: descripción en Genoud, arXiv:1202.4654, Introducción,
LEÍDA; + MEMORIA.] Bifurcación global (alternativa de Rabinowitz) desde lambda_1(p) en un dominio
acotado general de R^N, y desde **todo** autovalor en el caso radial (bola), con propiedades
nodales a lo largo de los continuos. Método: salto del grado, calculado por homotopía en p hasta
p = 2. Da el **índice de la solución trivial** de u = T_p(lambda |u|^{p-2}u), no el índice de las
autofunciones. En dimensión N >= 2 no radial solo llega a lambda_1 porque hace falta saber que
lambda no es autovalor a lo largo de toda la homotopía.

Qué se puede extraer para nosotros:
- La homotopía en p solo necesita "lambda no es autovalor de -Delta_q para q entre p y 2", y eso
  es exactamente nuestra Proposición de localización (o el Lema 2.13 de Bobkov). Ver idea 4.2.
- Para **contar** autopares: grado local = ±1 en un entorno fijo de (lambda_k, e_k) da existencia
  y "número impar contado con índice", no unicidad. Lo más fino disponible es la fórmula de
  Poincaré–Hopf para funcionales C^1 en espacios de Banach: **S. Cingolani, M. Degiovanni, "On
  the Poincaré–Hopf theorem for functionals defined on Banach spaces", Adv. Nonlinear Stud. 9
  (2009), 679–699** [MEMORIA; citado en la tesis de Borgia, arXiv:2605.31165, ref. [56], LEÍDO el
  listado], que identifica el grado (de Browder, para operadores (S)_+) con la característica de
  Euler de los grupos críticos; extensión a sistemas: Borgia–Cingolani–Vannella, Nonlinear Anal.
  RWA 87 (2026) 104443. Con eso, la unicidad se reduce a: **cada** autofunción del racimo es punto
  crítico aislado con grupos críticos concentrados en grado k-1 (rango 1). Si hubiera dos pares,
  la relación de Morse sum P_u(t) = t^{k-1} + (1+t)Q(t) evaluada en t = -1 daría contradicción.

**S. Cingolani, M. Degiovanni, G. Vannella, "Amann–Zehnder type results for p-Laplace problems",
Ann. Mat. Pura Appl. 197 (2018), 605–640; arXiv:1611.02640.** [LEÍDO: Introducción y Sección 2.]
Funcional f(u) = int Psi(grad u) - int G(x,u), con Psi comparable a
Psi_{p,kappa}(xi) = (1/p)[(kappa^2+|xi|^2)^{p/2} - kappa^p]; kappa = 0 es el p-Laplaciano puro.
- Cómo tratan la falta de C^2: no usan la segunda derivada en W_0^{1,p}. Definen la forma
  cuadrática Q_{u_0}(v) = int Psi''(grad u_0)[grad v]^2 - int D_s g(x,u_0) v^2 en un **espacio de
  Hilbert auxiliar**: W_0^{1,2} si kappa > 0 o p > 2; y, si kappa = 0 y 1 < p < 2, el espacio con
  peso X_{u_0} = {v en W_0^{1,2}: grad v = 0 c.t.p. en Z_{u_0} = {grad u_0 = 0},
  |grad v|^2/|grad u_0|^{2-p} integrable}. Índices de Morse m(f,u_0) <= m*(f,u_0) definidos con
  Q_{u_0}. Prueba por reducción finito-dimensional.
- Teorema 2.2 (kappa > 0, 1 < p < infinito): C_m(f,u_0) = 0 si m < m(f,u_0) o m > m*(f,u_0).
- **Teorema 2.3** (kappa > 0): si m(f,u_0) = m*(f,u_0), entonces u_0 es punto crítico **aislado**
  y C_m = G para m = m(f,u_0), 0 en otro caso. (Este es el enunciado que querríamos.)
- Observación 2.5: "In the case kappa = 0 and p != 2, we cannot provide such a complete
  description." Solo: para p > 2 y f de clase C^2, C_m = 0 si m < m(f,u_0) (Lancelotti, Adv.
  Differential Equations 7 (2002), 99–128); "there is no information, in general, when p > 2 and
  m > m*". Para 1 < p < 2, **Teorema 2.6** (kappa = 0): C_m(f,u_0) = 0 si m > m*(f,u_0), y nada
  para m < m(f,u_0). Caso radial positivo con grad u_0 != 0 fuera del origen: Aftalion–Pacella,
  Trans. AMS 356 (2004), 4255–4272.
- Constantes: nada es uniforme en p ni se estudia p -> 2. Cubre puntos críticos que cambian de
  signo (son resultados abstractos sobre un punto crítico), pero solo de un lado.

Sobre "Cingolani–Vannella, p-Laplace como perturbación de Laplace con p cerca de 2": **no
encontré un resultado con ese contenido.** Lo que hay: (i) Cingolani–Degiovanni–Vannella, J.
Elliptic Parabol. Equ. 1 (2015), 75–87 (DOI 10.1007/BF03377369) [RESUMEN]: estimaciones de grupos
críticos en puntos no regulares "when p lies in a suitable left neighborhood of 2" (es el anuncio
de los Teoremas 2.6–2.7 anteriores; el "entorno izquierdo de 2" parece ser una restricción de
inmersión, no un argumento perturbativo); (ii) Cingolani–Vannella, Ann. Mat. Pura Appl. 186
(2007), 155–183 (resultados tipo Marino–Prodi: se perturba **el funcional** para volver no
degenerados los puntos críticos, p > 2) [RESUMEN]; (iii) Cingolani–Vannella–Visetti, Commun.
Contemp. Math. 17 (2015) (2 <= p < n) [RESUMEN]; (iv) Vannella, arXiv:2108.07609 [LEÍDO parcial]:
1 < p < 2, regulariza con alfa > 0 y usa el Teorema 2.3 de CDV para los problemas aproximantes,
más un teorema de estabilidad de la "multiplicidad" de un punto crítico aislado bajo
perturbaciones C^1 pequeñas (su Teorema 3.8, tomado de Cingolani–Vannella 2007).

**S. Cingolani, M. Degiovanni, B. Sciunzi, "Weighted Sobolev spaces and Morse estimates for
quasilinear elliptic equations", J. Funct. Anal. 286 (2024), 110346**
(DOI 10.1016/j.jfa.2024.110346). [RESUMEN de repositorios; no lo pude abrir.] Estimaciones de
grupos críticos vía índice de Morse para soluciones de -Delta_p u = f(x,u) con f positiva para
s > 0, usando los espacios con peso de Damascelli–Sciunzi y "new uniform Sobolev inequalities for
approximating problems"; también bolas y anillos con f que cambia de signo. **Es el paper a leer
de este bloque**: hace para kappa = 0 lo que CDV no podían, pero (según el resumen) en la
situación de Damascelli–Sciunzi (lado derecho con signo), es decir, sin puntos críticos nodales.

**Valoración.** El camino Morse/grado reduce la conjetura a: (M1) no degeneración de Q_u en el
espacio con peso para cada autofunción del racimo, uniforme para p cerca de 2; (M2) un "lema de
Morse" tipo CDV Teorema 2.3 para kappa = 0 en autofunciones que cambian de signo. (M1) es una
desigualdad de Poincaré con peso |grad u|^{p-2} (y |u|^{p-2} si p < 2): la misma información que
(N'), aunque para una sola autofunción en vez de un par. (M2) no está en la literatura. **No evita
(N).** Lo que sí hay sin (N) son las estimaciones de un solo lado (Lancelotti para p > 2, CDV
Teorema 2.6 para p < 2), que no alcanzan para contar: son compatibles con pares "silla–nodo" de
índices k-1 y k a distancia exponencialmente pequeña, que es justo lo que no sabemos excluir.

### 2.6 Teoría espectral no lineal abstracta

**R. Chiappinelli, "Isolated connected eigenvalues in nonlinear spectral theory", Nonlinear Funct.
Anal. Appl. 8 (2003), 557–579.** [RESUMEN: descripción en Benevieri–Calamai–Furi–Pera,
arXiv:1912.07021, Introducción, LEÍDA.] L autoadjunto, lambda* autovalor simple aislado, N
**Lipschitz** en la esfera unidad: existen curvas Lipschitz eps -> x_eps, lambda_eps con
L x_eps + eps N(x_eps) = lambda_eps x_eps, |x_eps| = 1.

**P. Benevieri, A. Calamai, M. Furi, M. P. Pera, "Global persistence of the unit eigenvectors of
perturbed eigenvalue problems in Hilbert spaces", arXiv:1912.07021.** [LEÍDO: Introducción,
Lema 3.2, Corolario 3.3.] Problema L x + eps N(x) = lambda C x, |x| = 1.
- Teorema 3.10 / Aserción 1.1: si (x*,0,lambda*) es "simple" y N, C son compactos (N solo
  **continuo**), el conjunto de soluciones no triviales tiene un subconjunto conexo cuya clausura
  contiene a (x*,0,lambda*) y es no acotado o llega a otra solución trivial. Es persistencia
  (existencia de un continuo), **no unicidad**.
- Corolario 3.3: si N es **Lipschitz**, hay una curva Lipschitz de soluciones, única localmente
  (contracción q = eps f(q), necesita eps Lip(f) < 1).
- Misma línea: Chiappinelli–Furi–Pera (Glasgow Math. J. 2008 y 2013; Appl. Math. Lett. 2010; Z.
  Anal. Anwend. 2014), Benevieri–Calamai–Furi–Pera, "On the persistence of the eigenvalues of a
  perturbed Fredholm operator of index zero under nonsmooth perturbations", Z. Anal. Anwend. 36
  (2017), 99–128 (DOI 10.4171/ZAA/1581) [no abierto; "nonsmooth" = continuo o Lipschitz, según las
  descripciones]; arXiv:2101.02910 (multiplicidad impar).

**Conclusión 2.6.** En la teoría abstracta hay exactamente dos regímenes: N continuo => existe un
continuo de autopares (sin unicidad); N Lipschitz con constante pequeña => unicidad por
contracción. **No encontré ningún resultado intermedio (log-Lipschitz, Osgood, Dini)**, ni en esta
línea ni en Appell–De Pascale–Vignoli, "Nonlinear Spectral Theory" (de Gruyter 2004) [MEMORIA: el
libro trata nociones de espectro para operadores no lineales y el p-Laplaciano como ejemplo, sin
teoremas de unicidad de ramas]. Sobre "Benci–Micheletti": no pude identificar ni abrir un trabajo
pertinente; no afirmo nada. Y el contraejemplo 4.1 muestra que tal resultado intermedio es falso
en general. La analogía con Osgood no se transfiere: Osgood da unicidad para el problema de valores
iniciales porque la ecuación integral es de Volterra (Gronwall–Bihari); un problema de autovalores
es de tipo Fredholm, y la desigualdad d <= eps C d ln(1/d) admite d = exp(-1/(C eps)). El análogo
correcto del problema de valores iniciales en EDP es la continuación única desde datos de Cauchy,
lo que es coherente con que (N) sea continuación única cuantitativa.

### 2.7 El caso unidimensional y radial como guía

Cómo se prueba ahí que todo autovalor es LS [MEMORIA para Otani 1984 y Drábek–Manásevich, Differ.
Integral Equ. 12 (1999), 773–788; confirmado en lo esencial por Drábek 2012, LEÍDO]: unicidad del
problema de valores iniciales => toda autofunción es un múltiplo de sin_p reescalado, cada
autovalor es simple, el conjunto de autofunciones normalizadas de cada autovalor es {±u} (género
1); el lema de multiplicidad LS impide lambda_k = lambda_{k+1}; k dominios nodales dan
lambda_k^{LS} <= k-ésimo autovalor; se concluye igualdad. El ingrediente decisivo es la
clasificación de **todas** las autofunciones por disparo, que no existe en dimensión >= 2.

La versión "función implícita" es más instructiva para nosotros:

**P. A. Binding, B. P. Rynne, "The spectrum of the periodic p-Laplacian", J. Differential
Equations 235 (2007), 199–218** (DOI 10.1016/j.jde.2006.11.019) [no abierto; descrito en Genoud];
**J. García-Melián, J. Sabina de Lis, "A local bifurcation theorem for degenerate elliptic
equations with radial symmetry", J. Differential Equations 179 (2002), 27–43**
(DOI 10.1006/jdeq.2001.4031) [no abierto; Genoud dice que su discusión de diferenciabilidad es
incompleta]; **F. Genoud, "Bifurcation along curves for the p-Laplacian with radial symmetry",
arXiv:1202.4654** [LEÍDO: Introducción, Teorema 7, Obs. 8, Teorema 10].
- Genoud, Teorema 7: S_p = inverso del p-Laplaciano radial, de C^0[0,1] en B_p. (i) Si
  1 < p < 2, S_p es C^1. (ii) Si p > 2 y h_0 cumple **"u(h_0)'(r) = 0 implica h_0(r) != 0"**,
  entonces S_p es C^1 en un entorno de h_0, con D S_p(h) hbar = solución del linealizado con peso
  |u(h)'|^{p-2}, y h -> |u(h)'|^{2-p} es continua a L^1.
- Teorema 10 (p > 2): Crandall–Rabinowitz local con **unicidad** de la rama cerca de (lambda_0, 0).
- Moraleja: en 1D/radial el teorema de la función implícita funciona en todas las autofunciones
  porque los ceros de u son simples: donde u' = 0 se tiene u != 0, y el lado derecho
  lambda |u|^{p-2}u no se anula. **Esa condición es exactamente la negación de "punto crítico
  nodal"**. En cajas vale lejos de {e_k = 0, grad e_k = 0} y falla en esquinas, pies de líneas
  nodales y cruces. Es la misma localización de la dificultad que hace el borrador, vista desde la
  diferenciabilidad del operador solución. No aparece un mecanismo nuevo.

**Precedente metodológico en dimensión N (el más útil que encontré):**
**L. Brasco, E. Lindgren, "Uniqueness of extremals for some sharp Poincaré–Sobolev constants",
arXiv:2201.03394 (Trans. AMS).** [LEÍDO: Introducción 1.3–1.4, Teorema 2.7, Teorema C.5.]
- Teorema 1.1: p > 2, Omega acotado conexo C^{1,alpha}; existe qbar(N,p,Omega) > p tal que para
  p <= q < qbar los extremales de lambda_{p,q} son únicos salvo signo.
- Método (Sec. 1.4): contradicción + linealización a la C.-S. Lin: la diferencia de dos
  extremales resuelve -div(A_n grad psi) = lambda V_n psi con A_n comparable a
  (|grad u_n|^{p-2} + |grad v_n|^{p-2}) Id; compacidad de la diferencia reescalada en un espacio
  de Sobolev con peso; contradicción con una identidad de Picone con peso. **Es el esquema de
  nuestro teorema condicional.**
- Teorema C.5 (= Damascelli–Sciunzi 2004, Teorema 2.3, con constantes rastreadas): para
  minimizantes positivos u_q, p <= q <= q_0, y todo r < p - 1,
  sup_x int |grad u_q(y)|^{-r} |y-x|^{-gamma} dy <= S con S = S(alpha, N, p, q_0, Omega, r, gamma),
  **uniforme en q**. Teorema 2.7: desigualdad de Sobolev con peso |grad u_q|^{p-2} uniforme en q.
  Ellos mismos dicen que tuvieron que rehacer las pruebas de Damascelli–Sciunzi porque allí las
  constantes no están explícitas.
- Límites: p fijo (> 2) y varía q, no p; soluciones **positivas** (lado derecho con signo), borde
  C^{1,alpha} (usan Hopf; declaran no saber si es necesario). Uniformidad en p cerca de 2: no la
  afirman; del Apéndice C se ve que las constantes dependen de p de manera continua, pero habría
  que revisarlo [inferencia mía, no afirmación del paper].
- Aporte a (N): resuelve, con constantes rastreables, la zona de máximos y mínimos de e_k (segundo
  punto de "Where the difficulty is located" del borrador) y da el modelo de redacción. No dice
  nada en puntos críticos nodales.

**Escuela de Takáč (linealización en la primera autofunción).** J. Fleckinger-Pellé, P. Takáč,
Adv. Differential Equations 7 (2002), 951–971; P. Takáč, Indiana Univ. Math. J. 51 (2002),
187–238. [RESUMEN: enunciado citado en Bobkov, arXiv:2609.25768, Sec. 5, LEÍDO.] Para p > 2 y
Omega de clase C^{1,alpha}: con u = t phi_1 + v, int phi_1^{p-1} v = 0,
int |grad u|^p - lambda_1 int |u|^p >= C_P ( |t|^{p-2} int |grad phi_1|^{p-2}|grad v|^2 + int |grad v|^p ),
y el espacio con peso D_{phi_1} se inyecta en L^2. Es la no degeneración cuantitativa en la primera
autofunción (da aislamiento y unicidad local ahí). Versión con constantes explícitas y exponente
max{2,p}: arXiv:2610.27281. Solo primera autofunción (positiva). No hay análogo para autofunciones
que cambian de signo; sería exactamente (M1).

**Dominios nodales en rectángulos, modos (i,1).** Ni el conteo de dominios nodales ni las cotas
tipo Pleijel de Bobkov 2606.31305 (asintóticas en k) reemplazan a (N): dan desigualdades, no
unicidad. Lo que sí dan es una cota de un lado, ver 4.3.

---

## 3. Qué aporta cada cosa a (N) y qué falta (tabla corta)

| Fuente | Aporta | Falta |
|---|---|---|
| Brasco–Lindgren 2022 + Damascelli–Sciunzi | (N) uniforme cerca de máx./mín. (lado derecho con signo); esquema completo de linealización | puntos críticos nodales; uniformidad en p -> 2 por revisar; borde C^{1,alpha} |
| CDV 2018, CDS 2024 | marco Hilbert con peso para la "Hessiana"; lema de Morse si kappa > 0; un lado si kappa = 0 | lema de Morse para kappa = 0 con cambio de signo; no degeneración = (N') |
| del Pino–Manásevich | homotopía en p del grado; aplicable a nuestros huecos | cuenta con signo, no unicidad |
| Genoud / García-Melián–Sabina / Binding–Rynne | TFI si "grad u = 0 implica lado derecho != 0" | exactamente los puntos críticos nodales |
| Teoría abstracta (Chiappinelli, BCFP) | unicidad si Lipschitz; continuo si solo continuo | nada para log-Lipschitz; contraejemplo 4.1 |
| Fleckinger–Takáč | no degeneración cuantitativa en phi_1 | autofunciones superiores |

**No encontré nada que resuelva (N) ni el problema local** (no era mi foco; lo anoto porque el
brief lo pide).

---

## 4. Ideas propias [PROPIO — no verificadas por terceros; revisar antes de usar]

### 4.1 Contraejemplo abstracto: log-Lipschitz no alcanza, y exp(-c/eps) es óptimo
En R^2, A = diag(0,1) (autovalor simple 0, autovector e_1). Sea b(r,theta) = r^2 beta(theta) con
beta de clase C^1, pi-periódica, beta'(theta) = theta ln|theta| cerca de 0 (beta(theta) =
theta^2 ln|theta|/2 - theta^2/4). Entonces grad b es impar, positivamente homogéneo de grado 1 y
log-Lipschitz (no Lipschitz). Los autovectores unitarios de A u + eps grad b(u) = lambda u son los
puntos críticos en el círculo de F(theta) = (1/2) sin^2(theta) + eps beta(theta):
sin(theta)cos(theta) + eps theta ln|theta| = 0, cuyas soluciones cerca de 0 son theta = 0 y
theta = ± theta*, con theta* ~ exp(-1/eps). Chequeo numérico (script `E_scripts/ce.py`):

| eps | theta* | exp(-1/eps) | F(theta*) - F(0) |
|---|---|---|---|
| 0.2 | 6.738967e-03 | 6.737947e-03 | -2.270e-06 |
| 0.1 | 4.539993e-05 | 4.539993e-05 | -5.153e-11 |
| 0.05 | 2.061154e-09 | 2.061154e-09 | -5.310e-20 |

Hay tres pares de autovectores y dos autovalores distintos a distancia ~ (eps/4) exp(-2/eps) cerca
del autovalor simple. Además theta = 0 resulta un máximo local y ± theta* mínimos: el autovector
"no perturbado" es el que queda como valor crítico no minimax. Consecuencias: (a) la escala
exp(-c/|p-2|) de nuestro Teorema de racimos no se puede mejorar con un argumento que solo use
`|h_p(xi)-h_p(xi')| <= C|t| theta_t(|xi-xi'|)`; (b) vale la pena decirlo en el paper como
justificación de por qué hace falta (N). Diferencia con la EDP: en el ejemplo la singularidad
logarítmica está en la variable "desviación" theta; en la EDP está en el espacio físico, donde
grad u(x) = 0, que es un conjunto chico. Esa es la estructura a explotar.

### 4.2 Subproducto: grado y bifurcación global desde racimos, para p cerca de 2
Por la Proposición de localización (a), para |p-2| < delta todo lambda en un compacto de un hueco
de sigma(-Delta) debajo de Lambda no es autovalor de -Delta_q para ningún q entre p y 2. La
homotopía en p de del Pino–Manásevich daría entonces ind(I - T_p^lambda, 0) = (-1)^k con k = número
de autovalores del Laplaciano debajo de lambda (con multiplicidad), y por lo tanto bifurcación
global a la Rabinowitz para -Delta_p u = lambda|u|^{p-2}u + f(x,u,lambda), f = o(|u|^{p-1}), desde
cada racimo de multiplicidad total impar. En dimensión >= 2 no radial, del Pino–Manásevich solo
llegan a lambda_1. Hay que leer el paper para ver en qué espacio fijo hacen la homotopía. No ayuda
a la unicidad, pero es un corolario barato.

### 4.3 Cota de un lado en modos "Courant-agudos": los satélites están arriba del LS
Hecho estándar: si una autofunción de autovalor lambda tiene al menos i dominios nodales, el
conjunto {sum c_j u 1_{D_j}} de género i da lambda_i^{LS}(p) <= lambda. Supongamos que los modos
(1,1), ..., (i,1) son los primeros i autovalores de R_a (equivale a a^2 > (i^2-1)/3). Si u_n son
autofunciones del racimo del modo (i,1) con p_n -> 2, por el Lema 2.2 de Bobkov u_n -> ±e en
C^1(clausura de Q). Como u_n - e se anula en el borde, |u_n - e| <= eta_n dist(x, borde); sobre la
recta media vertical de cada celda |e| >= c dist(x, borde); luego u_n tiene el signo de e sobre
esas i rectas y por lo tanto al menos i dominios nodales. Conclusión: para |p-2| chico, todo
autovalor del racimo i es >= lambda_i(p); junto con el Teorema de racimos, el racimo está en
[lambda_i(p), lambda_i(p) + exp(-c/|p-2|)]. En particular el autovalor de reflexión de la celda
es >= lambda_i(p). Ojo: el argumento usa que las líneas nodales no se cruzan; en un modo con cruces
interiores (por ejemplo (2,2)) una perturbación C^1 puede fusionar dominios nodales en diagonal y
el conteo baja, así que **no** se extiende tal cual a todo modo Courant-agudo. Es poco, pero es
incondicional y generaliza el caso N = 2.

### 4.4 Las esquinas de Q quizá salgan sin continuación única
Cerca de una esquina, una autofunción del racimo no puede tener dominios nodales chicos
(Faber–Krahn), así que tiene signo en Q ∩ B_r(esquina). Es una solución positiva en un sector de
ángulo pi/2 que se anula en los lados. Por blow-up y la unicidad de funciones p-armónicas
positivas en conos que se anulan en el borde (Tolksdorf, Comm. PDE 8 (1983), 773–817 [MEMORIA]),
u debería comportarse como r^{beta(p)} phi(theta) con beta(p) -> 2, y |grad u| >= c r^{beta(p)-1}
con constantes uniformes por compacidad. Eso daría (N) en las esquinas. En los pies de las líneas
nodales no hay signo y este argumento no aplica: ahí sí hace falta algo tipo Mercuri. No lo
verifiqué; si es correcto, el caso (a) del borrador se reduce a los pies.

---

## 5. Respuestas explícitas

**(i) ¿Hay algo que anticipe nuestros teoremas o la conjetura?** No encontré nada. Lo más cercano:
Barbatis–Lamberti (derivada de lambda_1 en p), Bobkov (uso de esa derivada en ramas de reflexión;
brecha espectral uniforme cualitativa), Binding–Rynne Teorema 5.1 (en el problema periódico 1D
los variacionales son el mínimo y el máximo del racimo), Horák (conjetura numérica que es el caso
N = 2 de la nuestra en rectángulos), Liu–Zhang (expectativa informal de que las ramas colapsan a
un autovalor del Laplaciano cuando p -> 2, en el problema vectorial periódico). Ninguno contiene
"pendientes = valores críticos de G", ni los racimos exponencialmente delgados, ni la conjetura.
Reserva: no pude abrir Benedikt–Drábek–Girg, Anane–Tsouli, ni los dos del Pino–Manásevich; el
buscador de arXiv no busca en el cuerpo de los textos.

**(ii) Camino alternativo más prometedor.** Ninguno evita (N); el contraejemplo 4.1 explica por
qué no puede haber uno puramente abstracto. Si hay que elegir, propongo **no cambiar de camino
sino acotarlo**, en este orden:
1. Atacar primero el **caso N = 2 en un rectángulo no cuadrado** (aislamiento por arriba de
   lambda_2(p) cerca de p = 2 = parte local de la conjetura de Horák). Razones: es un problema
   abierto reconocido; el modo es (2,1), sin cruces interiores, así que solo hay puntos críticos
   nodales de borde (las cuatro esquinas y dos pies); se sabe además que todo el racimo está
   arriba de lambda_2(p) (es el menor autovalor mayor que lambda_1), que las autofunciones de
   lambda_2(p) tienen exactamente dos dominios nodales (Cuesta–de Figueiredo–Gossez) y, por 4.3,
   que toda autofunción del racimo tiene al menos dos.
2. Para la parte "con signo" de (N), copiar el esquema de **Brasco–Lindgren, Apéndice C**
   (Damascelli–Sciunzi con constantes rastreadas) y verificar la uniformidad cuando p -> 2.
3. Para las esquinas, probar 4.4 (comparación en sectores). Quedarían solo los pies de líneas
   nodales, que es donde hace falta la herramienta plana de Mercuri.
4. Como formulación de respaldo, la vía **Poincaré–Hopf / grupos críticos** (Cingolani–Degiovanni
   2009; CDV 2018; CDS 2024): pide lo mismo que (N) pero para una sola autofunción y en un marco ya
   publicado; puede simplificar la escritura del teorema condicional y da gratis el aislamiento.

---

## 6. Qué leer / qué intentar primero

1. Corregir la observación "What is known unconditionally" del borrador (N = 2 está abierto) y
   agregar la discusión de la frase de Bobkov y de la conjetura de Horák.
2. Brasco–Lindgren, arXiv:2201.03394, Secciones 2.3–2.4, 3 y Apéndice C (ya descargado).
3. Cingolani–Degiovanni–Sciunzi, J. Funct. Anal. 2024 (conseguir PDF).
4. del Pino–Manásevich 1991 (conseguir PDF) para el subproducto 4.2.
5. Verificar 4.3 y 4.4; decidir si 4.1 y 4.3 entran al paper.
6. Genoud, arXiv:1202.4654, Sección 3 (diferenciabilidad del inverso; ya descargado).

## 7. PDFs que no pude abrir y conviene conseguir

- del Pino, Elgueta, Manásevich, J. Differential Equations 80 (1989) 1–13. DOI 10.1016/0022-0396(89)90093-4
- del Pino, Manásevich, J. Differential Equations 92 (1991) 226–251. DOI 10.1016/0022-0396(91)90048-E
- Cingolani, Degiovanni, Sciunzi, J. Funct. Anal. 286 (2024) 110346. DOI 10.1016/j.jfa.2024.110346
- Cingolani, Degiovanni, Vannella, J. Elliptic Parabol. Equ. 1 (2015) 75–87. DOI 10.1007/BF03377369
- Cingolani, Degiovanni, Adv. Nonlinear Stud. 9 (2009) 679–699 (Poincaré–Hopf; DOI no verificado)
- Cingolani, Vannella, Ann. Mat. Pura Appl. 186 (2007) 155–183. DOI 10.1007/s10231-005-0176-2
- Lancelotti, Adv. Differential Equations 7 (2002) 99–128. DOI 10.57262/ade/1356651877
- Aftalion, Pacella, Trans. AMS 356 (2004) 4255–4272. DOI 10.1090/S0002-9947-04-03628-1
- García-Melián, Sabina de Lis, J. Differential Equations 179 (2002) 27–43. DOI 10.1006/jdeq.2001.4031
- Binding, Rynne, J. Differential Equations 235 (2007) 199–218. DOI 10.1016/j.jde.2006.11.019
- Fleckinger-Pellé, Takáč, Adv. Differential Equations 7 (2002) 951–971. DOI 10.57262/ade/1356651685
- Takáč, Indiana Univ. Math. J. 51 (2002) 187–238. DOI 10.1512/iumj.2002.51.2156
- Benedikt, Drábek, Girg, Nonlinear Anal. 75 (2012) 4422–4435. DOI 10.1016/j.na.2011.06.012
- Benevieri, Calamai, Furi, Pera, Z. Anal. Anwend. 36 (2017) 99–128. DOI 10.4171/ZAA/1581
- Chiappinelli, Nonlinear Funct. Anal. Appl. 8 (2003) 557–579 (sin DOI)
- Anane, Tsouli, Pitman Res. Notes Math. 343 (1996) 1–9 (sin DOI)
- Cuesta, de Figueiredo, Gossez, J. Differential Equations 159 (1999) 212–238. DOI 10.1006/jdeq.1999.3645
- Drábek, Manásevich, Differ. Integral Equ. 12 (1999) 773–788. DOI 10.57262/die/1367241475
- Huang, Proc. AMS 125 (1997) 3347–3354. DOI 10.1090/S0002-9939-97-03961-0

Hosts que el entorno rechazó (no insistí): `portal.mardi4nfdi.de`, `www.dma.unifi.it`. Funcionaron
`arxiv.org` (PDF y buscador) y `api.crossref.org`.
