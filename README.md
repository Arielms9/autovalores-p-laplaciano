# Autovalores del p-Laplaciano con condición de Dirichlet

Notas (en castellano) sobre el espectro del problema

  −div(|∇u|^{p−2}∇u) = λ|u|^{p−2}u en Ω ⊂ ℝⁿ,  u = 0 en ∂Ω,

y la pregunta de si los autovalores de Ljusternik–Schnirelmann agotan el espectro.

Contenido:

- herramientas explicadas desde cero (formulación débil, cociente de Rayleigh, género, minimax);
- estado del arte;
- pruebas completas de los casos positivos (p = 2, dimensión uno, parte baja del espectro);
- qué falla en dimensión ≥ 2 con p ≠ 2;
- la prueba de Bobkov (2026) del primer autovalor no LS, lema por lema, y qué da y qué no da;
- un análisis de primer orden en p = 2 que da autovalores no LS en cajas de toda dimensión para p cerca de 2
  (prueba asistida por computadora: doce integrales acotadas con aritmética de intervalos);
- (actualización, en el artículo) el desarrollo a primer orden del valor LS más bajo y del más alto de cada
  racimo, que identifica el autovalor no LS y lo da a ambos lados de p = 2;
- una comparación de los dos métodos (qué es nuevo respecto de Bobkov);
- apéndices con las pruebas de los resultados auxiliares (incluido el lema de deformación).

Archivos:

- `articulo.tex`, `articulo.pdf` — artículo (en inglés, 17 páginas) con los resultados nuevos y sus
  demostraciones: cotas superior e inferior de primer orden para los valores LS extremos de un racimo, criterio
  (un autovalor de reflexión con pendiente estrictamente intermedia no es LS, a ambos lados de p = 2),
  rectángulos con degeneraciones accidentales, cajas en toda dimensión y validación con aritmética de
  intervalos. Es la versión más actualizada de los resultados; las notas largas solo resumen la mejora en una
  actualización al final de la sección de problemas abiertos.
- `trabajo_en_curso/` — material de trabajo, no revisado por los autores salvo `redaccion/paper.tex`: nota de ideas (dominios con simetría, dominios
  genéricos); borrador `borrador_conjetura_local.tex` (conjetura local positiva: pendientes = valores críticos de G,
  racimos exponencialmente delgados, teorema condicional en dominios generales de dimensión `n` bajo (S) y la
  hipótesis (N) —no degeneración de *una* autofunción por racimo—, y **demostración de (N) en cajas de cualquier
  dimensión**, con lo cual la conjetura queda demostrada en cajas (la versión vigente y validada de esas demostraciones es la de `trabajo_en_curso/redaccion/paper.tex`); apéndice con el argumento plano sin simetría, y apéndice que prueba la cota Lipschitz uniforme (L) en
  dominios `C^{1,α}`, de modo que el teorema condicional vale ahí);
  nota `notas_p_lejos_de_2.md` (qué parte de la hipótesis «p cerca de 2» es técnica y cuál no);
  informe de la revisión bibliográfica (`informe_bibliografia.md`, con los informes individuales en
  `revision_bibliografica/`); informes de revisores automáticos sobre las demostraciones del borrador
  (`revision_demostracion/`); y el script del barrido numérico.
- `autovalores_p_laplaciano.tex` — fuente LaTeX (compila con `pdflatex`, dos pasadas).
- `autovalores_p_laplaciano.pdf` — versión compilada.
- `calculo_G.py` — script (NumPy/SciPy) que reproduce los valores numéricos del funcional G.
- `validacion_G.py` — validación rigurosa de esos valores con aritmética de bolas (Arb, vía `python-flint`);
  encierra las integrales en intervalos garantizados y certifica las desigualdades que usan los teoremas.
- `validacion_arco.py`, `validacion_arco.log` — certificación, con la misma aritmética, de que el extremo intermedio de G está separado del global en todo un arco.
- `validacion_G.log` — salida de `validacion_G.py` con las tolerancias por defecto.
- `validacion_morse.py`, `validacion_morse.log` — certificación de que G tiene exactamente cuatro puntos críticos por período, no degenerados, en los dos rectángulos y en el cuadrado.
- `requirements.txt` — versiones fijas de las bibliotecas.

- `trabajo_en_curso/idea_dominios_finos.md`: idea para explorar más adelante (sin demostrar): discreción de la parte baja del espectro para p fijo cualquiera en dominios alargados o finos, donde el problema límite es lineal.
- `trabajo_en_curso/demostracion_p4/`: demostración asistida en `p = 4` (rectángulo `a = √(8/3)`). Certificado en aritmética exacta: `λ_3(4) < μ_31`. Abierto: `λ_4(4) > μ_31`. Ver `NOTAS.md` ahí.
- `trabajo_en_curso/redaccion/paper.tex` (y `.pdf`): **versión corta del paper** (la vigente): autovalores no LS desde autovalores múltiples, en cajas y en dominios con simetría axial, y discreción del espectro debajo de Λ. La versión anterior al 23/12/2026 fue leída y validada por J. Fernández Bonder; la actual incorpora contribuciones de J. P. Pinasco (pendientes como valores críticos de G, autovalores LS no simples, no LS sin simetrías, discreción en dominios regulares) revisadas por revisores automáticos (sin errores) y pendientes de validación por los autores. No incluye el programa desde `p_0` ni `p = 4`, que quedan en la versión larga.
- `trabajo_en_curso/redaccion/spectrum-plaplacian-v2.tex` (y `.pdf`): versión alternativa de `paper.tex`, con una prueba más corta del teorema de discreción en cajas, por log-concavidad de la primera autofunción. Los enunciados no cambian. Revisada por un revisor automático (sin errores) y pendiente de validación por los autores.
- `trabajo_en_curso/redaccion/spectrum-plaplacian-v3.tex` (y `.pdf`): tercera versión del paper, 42 páginas. La discreción debajo de Λ vale en todo convexo acotado y en todo dominio C^{1,α}, con autovalores del laplaciano simples, o múltiples si G es Morse en los autoespacios; sin esa condición tiene medida cero si las multiplicidades son a lo sumo 3; se tratan aparte el disco y la bola, y se cuentan los autovalores cerca de uno doble. Revisada por dos revisores automáticos y pendiente de validación por los autores.
- `trabajo_en_curso/redaccion/note-polytopes.tex` (y `.pdf`): nota de trabajo. La hipótesis (N) vale en todo poliedro convexo con autovalores del laplaciano simples. Revisada por un revisor automático (sin errores) y pendiente de validación por los autores; está incorporada en la v3 del paper.
- `trabajo_en_curso/redaccion/note-doubling.tex` (y `.pdf`): nota de trabajo. La hipótesis (N) vale en todo dominio C^3 con autovalores del laplaciano simples, sin condiciones sobre las líneas nodales. Revisada por dos revisores automáticos (sin errores) y pendiente de validación por los autores; está incorporada en la v3 del paper.
- `trabajo_en_curso/redaccion/history_and_results.tex` (y `.pdf`): versión larga anterior, en inglés, conservada como archivo. Historia del problema, enunciados de todos los resultados con su estado (demostrado, en borrador, condicional, certificado por computadora, evidencia numérica, conjetura) y demostraciones en `redaccion/proofs/`. Las notas de estado que imprime son anteriores a la validación del paper vigente. Las marcas de estado y de citas sin verificar se apagan con dos interruptores en el preámbulo.