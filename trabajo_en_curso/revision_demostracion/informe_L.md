# Referee report C: Appendix B, "Property (L) in domains of class C^{1,alpha}"

Draft: `trabajo_en_curso/borrador_conjetura_local.tex`, lines 1939-2105
(Proposition `prop:L`, Lemmas `lem:sup`, `lem:dist`, `lem:gradL`), with the
definition of (L) (lines 79-92) and the tools (T1)-(T3) (lines 311-349).
Lieberman's paper was read from the PDF (journal pp. 311-321 and 337-347).

## Summary

- **No ERROR found** (nothing is false as written in a way that affects a result).
- **No substantive GAP.** Four small points need one or two more lines each
  (G1-G4 below); all are fillable, and the fill is given.
- Every computation of the three lemmas was redone by hand; the barrier was
  also tested numerically (no violation, large margins).
- (T3) is what Lieberman's Theorem 1.7 says **as printed**, with constants
  independent of p in [3/2,3]. The draft's sentence about p. 320 is accurate.
- **Proposition `prop:L` stands, conditional only on (T3)** (i.e. on
  Lieberman's Theorem 1.7 with the dependence of constants as printed) and,
  for its "Consequently..." sentence, on (T2) (Parini, Lipschitz domains) and
  on the proofs of Sections 2-5, which were not refereed here.

Not checked: the proof of Lieberman's Theorem 1.7 beyond a reading of
Section 5 (it rests on his refs. [8], [15], [24]); Sections 2-5 of the draft
were read only to see what they use of the domain.

---

## Item 1. `lem:sup` (lines 1971-2001): CORRECT

Checked by hand:

- p_0 = np/(n-1+p): p_0 <= p iff p >= 1; p_0 >= 1 iff (n-1)(p-1) >= 0;
  p_0 < n iff n > 1; n - p_0 = n(n-1)/(n-1+p), hence np_0/(n-p_0) = np/(n-1)
  = kappa p. All true.
- Sobolev constant. From ||f||_{n/(n-1)} <= c_n ||grad f||_1 applied to
  f = |w|^gamma, gamma = q(n-1)/(n-q), one gets
  ||w||_{q*} <= c_n gamma ||grad w||_q for w in W^{1,q}_0 of any open set,
  1 <= q < n. For q = p_0, gamma = p_0(n-1)/(n-p_0) = p exactly. So the
  constant is c_n p <= 3 c_n. True.
- Hölder: 1/p_0 - 1/p = (p-1)/(np) in [1/(3n), 2/(3n)], so
  ||grad w||_{p_0} <= max{1,|Omega|}^{2/(3n)} ||grad w||_p and
  S = max{1, 3c_n} max{1,|Omega|}^{2/(3n)} depends on n, |Omega| only.
- Test function. psi = Phi(u) with Phi(t) = t min{|t|,T}^{beta p}, which is
  Lipschitz on R (slope <= (1+beta p) T^{beta p}) with Phi(0) = 0, so
  psi in W^{1,p}_0(Omega) in any open set, also when 0 < beta p < 1.
  grad psi = u_T^{beta p} grad u (1 + beta p 1_{|u|<T}), so
  grad u . grad psi >= u_T^{beta p} |grad u|^2. Same for w, with
  |grad w| <= (1+beta) u_T^beta |grad u|.
- The chain of inequalities in the display is right
  (|u|^{p-2} u psi = |u|^p u_T^{beta p} = |w|^p).
- lambda^{1/p} <= Lambda'^{2/3}: true because Lambda' >= 1 and 1/p <= 2/3.
- T -> infinity: for fixed T both sides are finite (|w| <= T^beta |u|);
  |w_T| increases to |u|^{1+beta}; monotone convergence gives the stated
  inequality when u is in L^{(1+beta)p}.
- Product: sum kappa^{-i} = n and sum i kappa^{-i} = n(n-1), so
  M_0 = (S Lambda'^{2/3})^n kappa^{n(n-1)} >= 1, depending on n, |Omega|,
  Lambda' only. Only |Omega| < infinity is used, so "every bounded open set"
  is right.

## Item 2. `lem:dist` (lines 2003-2084): CORRECT, with small points G1-G4

**(eq:ext).** True for a bounded C^{1,alpha} domain, with uniform r, L. The
draft gives no argument; here is one (G4). Cover the boundary by finitely many
cylinders in which Omega = {y_n > phi(y')}, phi in C^{1,alpha}, and let r be
smaller than a Lebesgue number of the cover. For x_0 = (y_0', phi(y_0')) and
y in Omega in the same cylinder,
y_n > phi(y_0') + grad phi(y_0').(y'-y_0') - C|y'-y_0'|^{1+alpha}, that is,
(y-x_0).N > -C|y-x_0|^{1+alpha} with N the inner unit normal. In the
coordinates of the draft this is x_n > -C|x|^{1+alpha}. If x_n < 0 and
C r^alpha <= 1/4, then |x_n| <= |x'|, so |x| <= sqrt2 |x'| and
x_n > -2C|x'|^{1+alpha}. (The proof of the lemma in fact only uses
x_n >= -L|x|^{1+alpha}.) Shrinking r and enlarging L is harmless.

**(eq:sprop).** All four groups of inequalities verified:
s >= -L|x|^{1+alpha} + 2L|x|^{1+alpha}; s <= |x|(1 + 2L r^alpha) <= (5/4)|x|;
|grad s - e_n| = 2L(1+alpha)|x|^alpha <= 4L r^alpha <= 1/2; the eigenvalues of
D^2 s are 2L(1+alpha)alpha|x|^{alpha-1} (radial) and 2L(1+alpha)|x|^{alpha-1}
(tangential), both in [0, 4L|x|^{alpha-1}]; and |x| >= (4/5)s gives
|x|^{alpha-1} <= (5/4)^{1-alpha} s^{alpha-1} <= 2 s^{alpha-1}.

**psi, k, sigma_0, K.** k sigma_0^alpha <= 1/4, so k(1+alpha)sigma^alpha
<= 1/2, K/2 <= psi' <= K, psi >= (3/4)K sigma >= K sigma/2,
psi'' = -K k alpha(1+alpha) sigma^{alpha-1}. sigma_0 <= 1 since k > 1.

**Formula for Delta_p v.** With D^2 v = psi'' grad s (x) grad s + psi' D^2 s and
nu = grad v/|grad v| = grad s/|grad s| (psi' > 0), the formula of line 2049
is right. Checked also against a finite-difference divergence of
|grad v|^{p-2} grad v (relative difference 1e-9).

**The inequality -Delta_p v >= F.**
|Delta s + (p-2) D^2 s nu.nu| <= (n+1) 8L s^{alpha-1} (|p-2| <= 1);
(p-1)|grad s|^2 >= 1/8; k alpha/8 = 8(n+1)L + 1, so the bracket is >= 1;
s^{alpha-1} >= 1; |grad v|^{p-2} >= (K/4)^{p-2} >= 1 if p >= 2 (K >= 4) and
>= (3K/2)^{-1/2} if p < 2; K (3K/2)^{-1/2} = sqrt(2K/3) >= sqrt(K/2) >= F
since K >= 2F^2. All true, uniformly for p in [3/2,3].

**D and its boundary.** D is open; s > 0 in D; a point of closure(D) has
s <= sigma_0 and lies in closure(Omega cap B_r), where s >= L|x|^{1+alpha},
so |x| = r is impossible (it would give s >= 2 sigma_0). Hence closure(D) is
inside B_r and the stated inclusion for the boundary of D holds. See G3 for
the wording.

**Regularity of v.** s is C^1 in R^n and smooth off the origin; psi is C^1 on
[0, infinity) and smooth on (0, infinity); s >= 0 on closure(D) and s > 0,
x != 0 in D. So v in C^1(closure D) cap C^2(D), K/4 <= |grad v| <= 3K/2.

**Pointwise to weak (G2).** Right. For zeta in C_c^infty(D), zeta >= 0, the
field |grad v|^{p-2} grad v is C^1 near supp zeta (grad v != 0), so
integration by parts gives the inequality; Delta_p v is bounded on supp zeta.
For zeta >= 0 in W^{1,p}_0(D), approximate by nonnegative C_c^infty(D)
functions; both sides pass to the limit because |grad v|^{p-1} <= (3K/2)^{p-1}
is bounded and D is bounded. The unboundedness of Delta_p v near the origin
never enters, because the limit is taken in the inequality with the constant
F, not in an identity with Delta_p v. The draft says only "Since grad v != 0,
this pointwise inequality gives..."; one sentence would do.

**zeta = (u-v)_+ in W^{1,p}_0(D).**
- v >= 0 in D, so 0 <= zeta <= u_+. True.
- psi(sigma_0) >= K sigma_0/2 >= 4M_0; in fact psi(sigma) > M_0 for
  sigma > sigma_0/4, so sigma_1 = sigma_0/4 works. True.
- Zero extension in W^{1,p}(Omega): E = {x in Omega cap B_r : s <= sigma_1} is
  relatively closed in Omega (a limit point in Omega with |x| = r would have
  s >= 2 sigma_0), so Omega = D cup (Omega \ E) is a cover by two open sets,
  the extension is (u-v)_+ on the first, 0 on the second, and they agree on
  the overlap. True.
- "0 <= zeta <= u_+ in W^{1,p}_0(Omega) implies zeta in W^{1,p}_0(Omega)":
  true in any open set (min{zeta, g_k^+} with g_k in C_c^infty, g_k -> u_+).
- Cut-off (G1). As written ("multiplying its approximations in
  C_c^infty(Omega) by a cut-off function of s") the product need not be
  supported in D: s can be < sigma_0 at points of Omega outside B_r. Fill:
  take chi(s) with chi = 1 on s <= sigma_1 and chi = 0 on s >= sigma_2,
  sigma_1 < sigma_2 < sigma_0, and use chi(s) phi_k in B_r, zero outside B_r.
  In Omega cap B_r, s <= sigma_2 forces L|x|^{1+alpha} < sigma_0 <=
  L r^{1+alpha}/2, i.e. |x| < 2^{-1/(1+alpha)} r, so the function vanishes
  near the sphere |x| = r, is C^1 (the origin is not in supp phi_k), has
  compact support in D, and converges to zeta in W^{1,p}(D).

**Comparison.** Testing the equation of u with the zero extension of zeta and
subtracting: right-hand side <= 0 because lambda|u|^{p-1} <= Lambda' M_0^{p-1}
<= Lambda' M_0^2 = F (M_0 >= 1, p <= 3). Strict monotonicity gives
grad zeta = 0 a.e.; zeta in W^{1,p}_0(D) with D bounded gives zeta = 0. Then
|u| <= v <= K s in D (u is continuous). True.

**Final step.** For a C^1 domain, if x_0 is a nearest boundary point to x then
x - x_0 = d(x) e_n with e_n the inner unit normal at x_0: in a chart, the
function y' -> |(y', phi(y')) - x|^2 has a minimum at y_0', which gives
x - x_0 parallel to (-grad phi(y_0'), 1); the sign is the inner one because
the open segment from x_0 to x lies in Omega. So "x = d(x) e_n" is right.
|x| = d < sigma_0/2 <= L r^{1+alpha}/4 <= r/32 < r; s(x) <= (5/4)d < sigma_0;
x in Omega. So x in D and |u(x)| <= K s(x) <= (5/4)K d. If d >= sigma_0/2,
M_0 <= K sigma_0/8 <= K d/4. C_b = 2K is right (not sharp).

**Numerical test of the barrier** (scripts `barrier_test.py`,
`barrier_test2.py`).
- 2400 configurations: n in {2,3,4,7}, alpha in {0.05,0.3,0.5,0.9,1},
  L in {1,3,50}, p in {1.5,1.75,2,2.5,3}, four (F, M_0), r maximal and 0.3
  times maximal; 20000 points each, log-uniform in |x| over 17 decades, half
  of them biased towards the lower boundary x_n = -L|x'|^{1+alpha}. All of
  (eq:sprop), the bounds on psi', grad v, v, psi(sigma_0) >= 4M_0, and
  -Delta_p v >= max{F, sqrt(K/2)} held at every point.
- Stress test with K at its smallest admissible values (K = 4, 50, 1e6,
  ignoring 8M_0/sigma_0), n in {2,3,5,10}, 200000 points each: the smallest
  value of (-Delta_p v)/sqrt(K/2) was 274; the smallest value of
  (-Delta_p v)/(|grad v|^{p-2} K s^{alpha-1}) was 107 (the proof needs 1).
  So the inequality holds with a margin of two orders of magnitude.

## Item 3. `lem:gradL` (lines 2086-2099): CORRECT

- rho = (1/2)min{d(x),1}, B_rho(x) inside Omega. If d(x) <= 1, d(z) <=
  d(x) + rho = 3 rho on B_rho(x), so |w| <= 3C_b; otherwise |w| <= 2M_0.
- grad w(y) = grad u(x + rho y), so -Delta_p w = rho lambda |u|^{p-2}u(x+rho y),
  bounded by Lambda' M_0^2/2. w is in W^{1,p}(B_1).
- (T3) with M' gives |grad u(x)| = |grad w(0)| <= C_{M'}, independent of p
  and of x. M depends on n, |Omega|, alpha, L, r, Lambda' only.
- The right-hand side here is continuous in y (u is continuous), so the
  question of measurable right-hand sides does not even arise in this lemma.

## Item 4. (T3) versus Lieberman's Theorem 1.7 as printed: CONFIRMED

Structure conditions for A(xi) = |xi|^{p-2} xi, g(t) = t^{p-1}/2,
p in [3/2,3]:

- (1.1)': t g'(t)/g(t) = p-1 in [1/2, 2]. So delta = 1/2, g_0 = 2. (g is C^1
  on t > 0; Lieberman's own example on pp. 313-314 has g(t) = t^alpha near 0
  with any alpha > 0, so p < 2 is within his setting.)
- (1.10a): a^{ij} = |xi|^{p-2}(I + (p-2) xi(x)xi/|xi|^2), smallest eigenvalue
  min{1,p-1}|xi|^{p-2} >= (1/2)|xi|^{p-2} = g(|xi|)/|xi|. True.
- (1.10b): largest eigenvalue max{1,p-1}|xi|^{p-2} <= 4 g/|xi|; Frobenius
  norm sqrt(n-1+(p-1)^2)|xi|^{p-2} <= sqrt(n+3)|xi|^{p-2} <= 2 sqrt(n)
  |xi|^{p-2} = 4 sqrt(n) g/|xi|. So Lambda = 4 sqrt(n) works under any
  reading of |a^{ij}|. (Checked numerically too, `checks_misc.py`.)
- (1.10c): A does not depend on (x,z); holds trivially with alpha = 1.
- (1.10d): |B| <= M <= M(1 + g(|xi|)|xi|), so Lambda_1 = M.
- g(1) = 1/2.

None of these depends on p.

Theorem 1.7 as printed (p. 320): "Suppose conditions (1.10) are satisfied for
some positive constants alpha <= 1, Lambda, Lambda_1 whenever x and y are in
Omega, z and w are in [-M_0, M_0] ... Then any W^{1,G}(Omega) solution u of
Qu = 0 in Omega with |u| <= M_0 in Omega is in C^{1,beta}(Omega) for some
positive beta depending on alpha, Lambda, delta, g_0, n, and
|u|_{1+beta;Omega'} <= C(alpha, Lambda, delta, g_0, n, Lambda_1, g(1),
dist(Omega', boundary Omega), M_0) for open Omega' compactly inside Omega."
So yes: the exponent depends only on alpha, Lambda, delta, g_0, n and the
constant on those and Lambda_1, g(1), the distance, M_0. In the proof
(p. 347) beta = min{sigma/2, alpha/4}, and the remark after it gives
C = C' dist^{-1-beta}. With G(t) = t^p/(2p), W^{1,G}(B_1) is W^{1,p}(B_1).
This is exactly (T3) with Omega = B_1, Omega' = B_{3/4}.

Bounded measurable right-hand side: legitimate. (i) The hypotheses put a
regularity condition only on A, (1.10c); on B only the bound (1.10d). (ii) In
the proof (pp. 343-346) B enters only through (1.10d), in the estimate of
I = int (A(Du) - A(Dv)).(Du - Dv) after freezing. (iii) On p. 347 Lieberman
relaxes (1.10d) to |B| <= Lambda_1 g(|p|)|p| + phi[1 + ...] with phi in L^q,
q > n, which is weaker than bounded.

Sentence of the draft about p. 320 (lines 1958-1963): accurate. The text on
p. 320 is: "Again boundary Hölder gradient estimates for Dirichlet and
conormal boundary conditions are proved similarly and we omit their
statements and proofs except to point out that Theorems 1 and 2 of [15]
remain valid with our conditions (1.10a-d) replacing (0.3a-d) of that work."
Ref. [15] is the 1988 Nonlinear Anal. paper. No statement of a boundary
theorem and no list of what its constants depend on appears in the 1991
paper. (The quotation in the draft is cut before "replacing (0.3a-d) of that
work"; the meaning is unchanged.)

Caveat: only the statement of Theorem 1.7 and Section 5 were read. That the
constants depend on g only through delta, g_0, g(1) is what the statement
says; the proof imports lemmas from refs. [8], [15], [24], which I did not
check.

## Item 5. (L) versus `lem:gradL`, and what else the theorems need: OK

- (L) (lines 81-84): for every Lambda' > 0 there is M with
  ||grad u||_infty <= M for all normalized eigenpairs with p in [3/2,3],
  lambda <= Lambda'. `lem:gradL` proves exactly this for Lambda' >= 1, which
  covers every Lambda' by monotonicity. Same normalization (||u||_p = 1).
- For p = 2 it gives that the e_j are Lipschitz, as used in (T1).
- The standing assumption "bounded Lipschitz domain" holds for C^{1,alpha}
  domains.
- (T2): Parini's paper (Bull. Aust. Math. Soc. 83, read from the copy in
  `biblio1`) assumes "a bounded domain with Lipschitz boundary" and uses the
  Krasnoselskii genus on the L^p sphere; by homogeneity this is the same
  sequence as in FBS (eq. (LS) of `articulo.tex`). So (T2) applies.
- I read Sections 2-5 (lines 350-976) to see what they use of the domain:
  spectral theory in H^1_0, Poincaré, the compact embedding of W^{1,s}_0,
  interior analyticity of e_k, and (T1), (T2). No H^2 or boundary regularity
  is used (relevant because H^2 regularity can fail in C^{1,alpha} domains).
  This agrees with the remark at line 969. So nothing else is needed for
  Theorems `thm:slopes`, `thm:weak`, `thm:cond`; the last one still has (N)
  as a hypothesis, which is not addressed by the appendix. I did not referee
  those proofs.

---

## ERRORS

None.

## GAPS (all minor and fillable; fills given above)

- **G1**, lines 2068-2070. The cut-off "function of s" must also be cut at
  B_r (s can be small in Omega outside B_r). Fill: chi(s) phi_k inside B_r and
  0 outside; in Omega cap B_r, s <= sigma_2 < sigma_0 implies
  |x| < 2^{-1/(1+alpha)} r.
- **G2**, lines 2058-2061. Pointwise to weak: say that it is proved for
  nonnegative C_c^infty(D) functions by integration by parts and extended by
  density, using that |grad v|^{p-1} is bounded.
- **G3**, lines 2014 and 2040. (eq:ext) gives the inequalities on
  closure(Omega cap B_r), which may be smaller than closure(Omega) cap
  closure(B_r) on the sphere |x| = r. Only closure(Omega cap B_r) is needed
  (closure(D) is inside it). Replace the set, or assume (eq:ext) in B_{2r}.
- **G4**, lines 1943-1949. (eq:ext) with uniform r, L and e_n the inner
  normal is asserted; it is standard, and a five-line proof is given under
  Item 2.

## MINOR

- Line 2080: "so that |x| < r" uses sigma_0/2 <= L r^{1+alpha}/4 <= r/32; not
  said.
- Lines 2076-2077: "|u| <= v in D" pointwise uses the continuity of u.
- (T3), line 339: the constant called "L = 4 sqrt n" is Lieberman's Lambda
  (FBS renamed it); in the appendix L is the constant of (eq:ext).
- (T3), lines 329-332: "weak solution" should say w in W^{1,p}(B_1)
  (Lieberman's W^{1,G}(Omega)).
- M_0 is the bound of lem:sup in the appendix, the bound of (T1) in Section 2,
  and Lieberman's bound for |u|; three different constants with one name.
- Lines 2103-2105 ("only the one-sided condition was used"): true for (L);
  the "Consequently" part of the proposition also uses that the domain is
  Lipschitz (for (T2) and (T1)).

## Final verdict

Proposition `prop:L` stands. Property (L) for bounded C^{1,alpha} domains is
proved by Lemmas `lem:sup`, `lem:dist`, `lem:gradL`, conditional only on
(T3), which is Lieberman's Theorem 1.7 as printed with p-independent
structure constants. The consequence for Theorems `thm:slopes`, `thm:weak`,
`thm:cond` needs in addition only (T2) (Parini, valid for Lipschitz domains)
and the proofs of Sections 2-5.

## Files

- `revision_demostracion/scripts/L/barrier_test.py`
- `revision_demostracion/scripts/L/barrier_test2.py`
- `revision_demostracion/scripts/L/checks_misc.py`
