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
- una comparación de los dos métodos (qué es nuevo respecto de Bobkov);
- apéndices con las pruebas de los resultados auxiliares (incluido el lema de deformación).

Archivos:

- `articulo.tex`, `articulo.pdf` — artículo corto (en inglés, 13 páginas) con los resultados nuevos y sus
  demostraciones: cota superior de primer orden para el valor LS, criterio, rectángulos con degeneraciones
  accidentales, cajas en toda dimensión y validación con aritmética de intervalos.
- `autovalores_p_laplaciano.tex` — fuente LaTeX (compila con `pdflatex`, dos pasadas).
- `autovalores_p_laplaciano.pdf` — versión compilada.
- `calculo_G.py` — script (NumPy/SciPy) que reproduce los valores numéricos del funcional G.
- `validacion_G.py` — validación rigurosa de esos valores con aritmética de bolas (Arb, vía `python-flint`);
  encierra las integrales en intervalos garantizados y certifica las desigualdades que usan los teoremas.
- `validacion_G.log` — salida de `validacion_G.py` con las tolerancias por defecto.
