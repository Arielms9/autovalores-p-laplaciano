# Guía de estilo para el paper largo

La guía sale de leer las introducciones, las secciones de historia y los
cierres de tres artículos de J. Fernández Bonder:

- *Estimates for eigenvalues of quasilinear elliptic systems. Part II*, con
  Pinasco (en adelante **[FBP]**);
- *Quasilinear eigenvalues*, con Pinasco y Salort (**[QE]**);
- *Ljusternik–Schnirelmann eigenvalues for the fractional m-Laplacian without
  the Δ₂ condition*, con Spedaletti (**[LS-m]**).

Los artículos no están en el repo.

## 0. Preferencias explícitas del autor (21/12/2026)

Estas preferencias tienen prioridad sobre todo lo demás de esta guía.

- **Prosa ante todo.** Pocas subsecciones: sólo donde el lector realmente
  necesita un corte. Nada de `\subsubsection*` sueltos.
- **Sin tablas**, salvo que sean estrictamente necesarias. Los números van
  dentro del texto.
- **Estilo directo y sincero.** Se dice lo que se sabe y lo que no, sin rodeos
  y sin exagerar.
- **Algo de ornamentación no molesta.** El registro de [LS-m], más nuevo y más
  elaborado, fue una elección y es aceptable en dosis moderadas. Lo que no va
  es la venta vacía.
- **Terminología: "LS eigenvalues"**, por ser más preciso. Se justifica una
  vez, en una frase: "variational" es ambiguo.

## 1. Arquitectura

- **Resumen breve**, de 3 a 5 frases, que empieza con "In this work we …".
  [QE] dice "we review and extend … As an application we obtain …". No lleva
  números, ni listas de casos, ni salvedades.
- **Introducción en prosa continua, sin subsecciones.**
  1. Primero el problema, como ecuación desplegada: "In this work we will
     study the following nonlinear eigenvalue problem: (1.1) … Here, Ω ⊂ R^N
     is …, …".
  2. Después la literatura en uno o dos párrafos cortos.
  3. Después lo que no se sabe: "It is not known, even for …, that …".
  4. Después lo que hacemos: "Hence, in this paper we …".
  5. Después el resultado principal, enunciado como teorema.
  6. Al final, la organización.
- **La historia va en una sección propia.** En [QE] se llama "A bit of
  history". Tiene relato cronológico con nombres y años, y luego una **lista
  de viñetas con los hechos conocidos**: cada viñeta es una afirmación
  seguida de "See [..]". Esa lista ya es el formato natural para "lo que se
  sabe del espectro".
- **Organización**: "The paper is organized as follows: in Section 2 we …
  Section 4 is devoted to … Finally we close the paper with …".
- **Sección de cierre "Final Remarks"** con problemas abiertos en prosa, no
  numerados: "Clearly, the main open problem in this subject is … Still,
  there are many interesting problems about … Another question is …".
- **"Preliminaries"** empieza con "In this section we recall some previous
  results which will be needed in the rest of the paper" y aclara qué es
  nuevo: "The only new result is Proposition X, which has some interest
  since …".

## 2. Frase y vocabulario

- **Primera persona del plural siempre**: "we study", "we obtain", "we
  consider first the special case".
- **Frases cortas y párrafos de dos a cinco líneas.** Casi no hay
  paréntesis largos ni cadenas de punto y coma.
- **Conectores que se repiten mucho** (son la marca de la voz):
  - "Let us remark that", "Let us note that", "Let us observe that";
  - "Observe that", "Remark that", "We want to remark that";
  - "It is worth noticing that";
  - "Hence," al empezar una frase;
  - "Also," y "Moreover," al empezar una frase;
  - "However," y "Clearly,";
  - "In order to …", "To be precise, …", "namely".
- **Literatura**:
  - "was studied in several works, let us mention among them …, and the
    references therein";
  - "We refer the interested reader to [..] among others";
  - "The interested reader can browse into [..] for a survey";
  - "See [..]" al final de una afirmación.
- **Honestidad sin ansiedad.** Los límites se dicen una vez, en voz
  llana, y no se repiten en cada enunciado:
  - "The results are slightly worse than the previous ones, and for brevity,
    we will consider only …";
  - "However, the main drawback of this approach is the fact that we ignore
    the precise values of the constants";
  - "in this work we are not interested in error terms";
  - "We omit here this extension".
- **Motivación**: "It would be desirable to obtain also lower bounds due to
  several applications to …"; "Of independent interest is …".
- **Toques personales en la historia, con moderación**: "the heavy --now
  standard-- machinery of …"; "experimented an explosive growth"; "…, to
  cite only a few of them"; "many results were rediscovered later".
- **Nada de adjetivos de venta.** No usar "significant advancement",
  "remarkable", "powerful", "crucially", "novel" ni "sharp" si no es técnico.

## 3. Enunciados

- Los teoremas tienen la forma "Let … Then, …". Para varios casos se usa
  `enumerate` con "If …, then …".
- La frase que presenta el teorema termina en dos puntos: "and the main
  result is the following theorem:".
- Inmediatamente después del teorema va un **Remark** con la información
  extra: constantes explícitas, qué no es efectivo, qué depende de qué. Ese
  es el lugar natural para lo que hoy dicen las notas de estado.
- En la introducción se enuncia la versión informal y se remite a la
  precisa: "For a precise statement, see Theorem X in Section Y".
- Los teoremas citados llevan la cita en el título: `\begin{lema}[\cite{DM},
  Theorem 3.1]`.

## 4. Convenciones de LaTeX

- Clase `amsart`.
- Entornos `thm`, `cor`, `lema`, `prop`, `defn` y `rem`, numerados por
  sección.
- Macros cortas: `\R`, `\N`, `\Om`, `\lam`, `\ve`, `\vp`, `\diver`.
- `$p-$Laplacian` y "p-Laplace operator", con el guion dentro de la
  fórmula como en los originales.
- `\emph{}` para los términos que se definen.

## 5. Una decisión de terminología

En [QE] está escrito explícitamente: "Some authors prefer to call Σ_var the
Lyusternik-Schnirelmann eigenvalues, although in this work we will use the
more extended denomination and refer to these as the *variational
eigenvalues*." En cambio, el esqueleto y el artículo corto dicen "LS
eigenvalues", y el título lo usa. Hay que elegir una de las dos. Hoy hay un
argumento a favor de "LS": la noción de "variacional" quedó ambigua, porque
hay autovalores no LS con su propia caracterización minimax (Drábek, Bobkov).
Se puede decir eso en una frase, en tu estilo, y seguir con "LS".

## 6. Qué choca hoy en el esqueleto (diagnóstico)

1. La introducción tiene trece subsecciones y lee como un informe. Sería
   mejor una introducción corta en prosa y una sección "A bit of history"
   con la lista de viñetas.
2. El resumen tiene 25 líneas. En tu estilo son 4.
3. Las notas de estado y las marcas rojas cortan la lectura. Conviene
   apagarlas para leer (`\showstatusfalse`, `\showveriffalse`). En la versión
   final la información útil va a un Remark después de cada teorema.
4. Las frases son largas y están cargadas de salvedades entre paréntesis.
   Además faltan los conectores de la sección 2.
5. La sección del programa en p₀ y la de problemas abiertos deberían ser una
   "Final Remarks" en prosa.

## 7. Muestra: resumen y primeros párrafos reescritos

```latex
\begin{abstract}
In this work we study the Dirichlet eigenvalue problem for the $p-$Laplacian
and the question of whether every eigenvalue is a Ljusternik--Schnirelmann
eigenvalue. We review the history of the problem, from the linear theory up
to the recent negative answer of Bobkov in planar rectangles. Then we show
that, for every $p\neq 2$ close to $2$, there are explicit non-LS eigenvalues
in fixed boxes of any dimension $n\ge 2$, and that, on the contrary, below any
fixed level where the eigenvalues of the Laplacian are simple, every
eigenvalue of the $p-$Laplacian is an LS eigenvalue for $p$ close to $2$.
Finally, we discuss what can be said away from $p=2$.
\end{abstract}

\section{Introduction}

In this work we study the eigenvalue problem for the $p-$Laplace operator,
\begin{equation}\label{1.1}
\begin{cases}
-\Delta_p u := -\diver(|\nabla u|^{p-2}\nabla u) = \lam |u|^{p-2}u & \text{in }\Om\\
u=0 & \text{on }\partial\Om,
\end{cases}
\end{equation}
where $\Om\subset\R^n$ is a bounded open set and $1<p<\infty$. We denote by
$\Sigma_p(\Om)$ the set of eigenvalues of \eqref{1.1}, that is, the values of
$\lam$ for which \eqref{1.1} has a nontrivial weak solution.

When $p=2$ this is the classical problem of the vibrating membrane, and the
spectral theorem gives a complete description of $\Sigma_2(\Om)$ by means of
the Courant--Fischer minimax principle. For $p\neq2$ there is no such theorem.
However, the Ljusternik--Schnirelmann theory provides a sequence of
eigenvalues
$$
\lam_k := \inf_{C\in\mathcal{C}_k}\sup_{v\in C}
\frac{\int_\Om|\nabla v|^p\,dx}{\int_\Om|v|^p\,dx},
$$
where $\mathcal{C}_k$ is the class of compact symmetric subsets of
$W^{1,p}_0(\Om)$ of Krasnoselskii genus greater or equal than $k$, and
$\lam_k\to\infty$. See \cite{GAP87, Ana88}. We will refer to these values as
the \emph{LS eigenvalues}. Let us remark that the more common name of
\emph{variational eigenvalues} is somewhat ambiguous, since some eigenvalues
that are not LS also have a minimax characterization of their own, see
\cite{Dra12, Bob26a}.

It is a long standing open question whether the LS eigenvalues exhaust the
whole spectrum. The answer is known to be positive only in one space
dimension and for the radial problem, where the eigenfunctions can be
described through their zeros. See \cite{Wal98, FBP99}. A negative answer was
known for periodic boundary conditions, see \cite{BR01, Dra12}. Very
recently, Bobkov \cite{Bob26a} showed that for $p>2$ close to $2$, in
rectangles close to the square, one of two explicit eigenvalues is not an LS
eigenvalue. A brief account of the history of the problem is given in
Section 2.

In this paper we study the question in both directions. ...
```

**Aviso sobre la muestra.** Dos afirmaciones de la muestra son incorrectas. El caso radial no está resuelto: no se sabe si los autovalores radiales son LS. Y el caso periódico da no LS sólo con potencial o peso pequeño. El texto del paper ya está corregido. Las claves de cita `Wal98`, `FBP99` y `BR01` son
ilustrativas y hay que cambiarlas por las del `.bib` del esqueleto. La
caracterización del caso radial también hay que verificarla.
