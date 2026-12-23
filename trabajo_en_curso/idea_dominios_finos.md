# Idea: discreción para todo p en dominios alargados o finos

Fecha: 23/12/2026. **Estado: idea para explorar más adelante.** Hay una cuenta formal y un chequeo
numérico parcial. No hay nada demostrado, y no se buscaron antecedentes.

## Objetivo

Resultados de espectro discreto para **p fijo cualquiera**, no asintóticos en p → 2. La pequeñez se
pone en la geometría (cilindros largos, placas finas) y no en p − 2.

## La cuenta formal

Sea Ω_L = ω × (0,L), con ω ⊂ R^m acotado, φ > 0 la primera autofunción de ω y λ_ω su autovalor.
Para λ cerca de λ_ω se espera u(y,x) ≈ φ(y) a(x), con a variando lentamente. Como
|∇u|² = a²|∇φ|² + φ² a'²,

    |∇u|^p ≈ |a|^p |∇φ|^p + (p/2) |∇φ|^{p−2} φ² |a|^{p−2} a'² .

Con b = |a|^{p/2−1} a se tiene |a|^{p−2} a'² = (4/p²) b'² y |a|^p = b². Entonces el problema límite
es **lineal**, para todo p por encima del umbral de abajo:

    R(u) − λ_ω ≈ c_p ∫ b'² / ∫ b² ,     c_p = (2/p) ∫_ω |∇φ|^{p−2} φ² / ∫_ω φ^p ,

    λ ≈ λ_ω + c_p k² π² / L² ,   k = 1, 2, 3, …

Son valores simples y separados. Para p = 2, c_p = 1 y la fórmula es exacta.

**Extremos y ceros de a.** Ahí a'/a no es chico, pero sólo en una zona de largo O(1). Su aporte
relativo a la corrección debería ser O(1/L).

**Umbral en p.** La integral de c_p puede divergir donde ∇φ = 0. Cerca de un máximo aislado y no
degenerado |∇φ| ~ |t|^{1/(p−1)}, y converge si y sólo si p > (m+2)/(m+1). Si ω es un intervalo
(m = 1), eso es **p > 3/2**.

**Debajo del umbral, m = 1, 1 < p < 3/2.** Domina la zona |t| ~ (|a'|/a)^{p−1} alrededor del máximo, y
el término siguiente es proporcional a |a|^{1−p} |a'|^q, con **q = 2p − 1** ∈ (1,2). Con
b = |a|^{p/q−1} a queda, salvo constantes, ∫|b'|^q / ∫|b|^q: un q-laplaciano en dimensión 1, que
también tiene espectro simple y conocido. La corrección pasa a ser de orden L^{−q}. En p = 3/2 se
espera un logaritmo.

**Placas finas.** En D × (0,ε), con p > 3/2, la misma cuenta da
λ ≈ λ_{(0,ε)} + c_p μ_k(D), donde μ_k(D) son los autovalores del **laplaciano lineal** en D (c_p no
depende de ε). Para D genérico son simples. Cuando μ_k(D) es múltiple, el orden siguiente debería
decidir si aparecen autovalores no LS.

## Chequeo numérico

Primer autovalor de (0,L) × (0,1): (λ_1 − λ_ω) L²/π² contra c_p. Elementos finitos Q1 en un cuarto del
dominio, Newton con continuación en p desde 2, sin certificar.

| p | L = 4 | L = 8 | L = 16 | L = 32 | c_p |
|---|---|---|---|---|---|
| 6 | 14,148 | 11,576 | 10,541 | 10,075 | 9,621 |
| 4 | 3,481 | 2,922 | 2,684 | 2,574 | 2,467 |
| 3 | 1,780 | 1,547 | 1,438 | 1,386 | 1,333 |
| 1,75 | 0,895 | 0,981 | 1,055 | 1,114 | 1,286 |
| 1,6 | 0,845 | 1,000 | 1,153 | 1,298 | 2,368 |

- p = 3, 4, 6: la diferencia se reduce a la mitad al duplicar L, como se espera.
- p = 1,75: se acerca, pero lento. p = 1,6: **no concluyente**. Es esperable cerca del umbral 3/2.
- p < 3/2: sin verificar. Una primera cuenta con otro programa, que no convergía bien, no cuenta.
- No se calcularon autovalores superiores. En el rectángulo, por reflexión impar, λ_1((0,L/k) × (0,1))
  es un autovalor de (0,L) × (0,1), y eso es consistente con el término k².

Programa: `exploracion_dominios_finos/primer_autovalor_rectangulo.py`. Uso: `python3 … + 32` (p = 3, 4, 6)
o `python3 … - 32` (p = 1,75 y 1,6); el segundo argumento es L.

## Qué se podría probar

1. **Localización (parece accesible).** Dados p y N, para L grande todo autovalor por debajo de
   λ_ω + C_N/L² está cerca de alguno de los N valores de la fórmula, y λ_k está cerca del k-ésimo.
   Ingredientes: compacidad de b en la variable x/L y paso al límite en la ecuación, no sólo en la energía.
2. **Discreción (el paso difícil).** Cerca de cada valor hay un solo autovalor. Con el paso 1 daría: *para
   cada p ≠ 2 y cada N, si L es grande, el comienzo del espectro es finito y todo LS*. Falta una no
   degeneración uniforme donde ∇u = 0 y cerca de las líneas nodales. Primer caso no trivial: k = 2 en el
   rectángulo.

**Lo que no da.** Ni la discreción de todo el espectro ni la de un dominio cualquiera. El tramo
controlado tiene largo C_N/L² por encima de λ_ω, y L depende de p y de N.

## Para retomar

1. Buscar antecedentes: p-laplaciano en dominios finos y cilindros largos, reducción de dimensión,
   asintótica de autovalores superiores. El paso 1 podría estar hecho.
2. Escribir la prueba del paso 1 en el rectángulo, para p > 3/2.
3. Intentar el paso 2 con k = 2.
4. Verificar numéricamente p < 3/2 y las placas finas.
