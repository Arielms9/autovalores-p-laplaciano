# Triángulos isósceles: exploración numérica (22/12/2026)

Triángulo (-1,0), (1,0), (0,h). Se buscan los h en que un autovalor par del
laplaciano cruza a uno impar y se compara G(e), G(o) con min y max de G en
span{e,o}. **Todo es punto flotante, sin cotas de error.** (L) vale por ser
convexo, así que donde G(e) o G(o) es estrictamente intermedio, el teorema de
simetría axial daría un autovalor no LS para p ≠ 2 cercano a 2.

- `triangulos.py` → `triangulos.log`: barrido h en [0.15, 8], 9 primeros
  autovalores de cada paridad.
- `convergencia.py` → `convergencia.log`: seis casos con tres resoluciones.
- Control: equilátero, autovalores exactos con error relativo 1e-12.

Caso más limpio: h ≈ 4.000942 (ápice 28.07°), λ_3 = λ_4 ≈ 1.932 π²,
G(e) − min ≈ 0.357, max − G(e) ≈ 0.448, estable en las tres resoluciones.
En el equilátero (degeneración forzada por simetría) e y o son los extremos
de G y el criterio no decide, como en el cuadrado.
