# Referee B report: `borrador_conjetura_local.tex`, fourth version (general domains, weaker (N))

File refereed: `borrador_conjetura_local.tex` (working copy, 1986 lines; all line numbers refer to it). Nothing in the repository was modified. Scripts and logs are in `scripts/general/`:

- `check_G_reflection.py` / `.log`: G_Q(e_k) versus G_{Q'}(first eigenfunction) in dimension 2 and 3, the values of G in case A of [FBS], the 1D consistency.
- `check_NNq.py` / `.log`: random test of the pointwise bounds of Lemma `lem:NNq`, exponents of Lemma `lem:upart`, concavity of s -> theta_t(sqrt s)^2.
- `check_two_mode.py` / `.log`: heuristic two-mode Galerkin picture near the square (not a proof).

Scope: (a) Sections 2, 3, 4, 5, 6 in a general domain; (b) Lemmas `lem:upart`, `lem:NNq`, proof of Theorem `thm:cond`; (c) statements of Section 1; (d) global plausibility. Section 7 (proof of Theorem `thm:box`) was not refereed: the bound int_Q |grad Phi|^{-1/4} <= C is taken as given. Bibliographic claims about [Hor11], [Bob26a] were not re-read (they were checked in the earlier report `informe_condicional.md`, Part B); I only checked their logical consistency with the draft and with `articulo.tex`.

## Summary

- **One ERROR, at the level of the statements, not of the proofs**: Conjecture `conj` as literally stated (l.94-99) is false, and "we shall assume, without loss of generality, (S)" (l.105-109) is not without loss of generality. The counterexample is the companion article itself. Consequently the last sentence of Theorem `thm:box` ("Conjecture 1.1 is true for boxes") is false as written. One-word fix. Details in (c), E1.
- **No error found in the proofs** of Sections 2, 3, 4, of Lemmas `lem:upart` and `lem:NNq`, or of Theorem `thm:cond`. Every estimate was redone by hand. I found no silent use of the box.
- **No contradiction with known results** was found, other than E1.
- **Overall verdict: Theorem `thm:cond` stands as stated**, conditional on (L), (T2) and (N).

---

## (a) General domains: Sections 2, 3, 4, 5, 6

**Verdict: correct. No silent use of the box. Only minor points.**

What I checked, place by place.

**(T1), l.298-306.** The three consequences drawn from (L) are right in a bounded Lipschitz domain: a function of W^{1,p}_0 with bounded gradient is Lipschitz on the closure (a bounded Lipschitz domain is quasiconvex, so the Lipschitz constant is C_Omega M rather than M, which changes nothing); a continuous function of W^{1,p}_0 has zero trace, hence vanishes on the boundary; a Lipschitz function vanishing on the boundary is in W^{1,q}_0 for every q (this direction needs no boundary regularity); and |u(x)| <= M dist(x, boundary). (L) is stated for p in [3/2,3] including p = 2 and for every Lambda', so every e_j, and every element of a multiple eigenspace, is Lipschitz.

**Lemma `lem:res`, l.373-392.** For p < 2, H^1_0 is contained in W^{1,p}_0, so the equation can be tested directly. For p > 2, W^{1,p}_0 is dense in H^1_0 and both sides are H^1-continuous because the fluxes |grad u|^{p-2} grad u and |u|^{p-2}u are bounded. Correct in both cases.

**Proposition `prop:struct`, l.395-429.** Uses only that (e_j/sqrt(lambda_j)) is an orthonormal basis of H^1_0 and that u is in H^1_0. True in any bounded open set. I recomputed c_0 and the three bounds.

**Section 3 (Theorem `thm:slopes`), l.435-465.** "N is of class C^1 on V" (l.439) is true with merely Lipschitz eigenfunctions, because xi -> |xi|^2 ln|xi| and s -> s^2 ln|s| are C^1 with locally bounded derivatives xi(2 ln|xi| + 1) and s(2 ln|s| + 1), and V embeds linearly in W^{1,infty}. The "+1" terms cancel by the eigenvalue equation, which gives (eq:dN). No information on the sets {v = 0}, {grad v = 0} is needed. Homogeneity of degree 2 and the Lagrange multiplier computation are right. The passage to the limit uses only (T1), Lemma `lem:h`(a) and dominated convergence.

**Section 4 (Theorem `thm:weak`), l.487-579.** Domain-independent given (T1) and (T2). I redid: (eq:close); R_2(u) - lambda_k = O(t^2); the formula for d/ds R_s(u) and the bound on its derivative; the log-Lipschitz/Jensen chain (omega is concave increasing on (0,K] and the arguments stay below 4M_0^2 <= K); the identity (eq:diff); Steps 1 to 4. The concavity of s -> theta_t(sqrt s)^2 on (0,K^2 e^{-4}] was checked by hand (second derivative is s^{-tau-1}[-tau(1-tau)L^2 - (1-2tau)L + 1/2] with L >= 3) and numerically.

**Section 6, null sets (l.857-859).** {e_k = 0} and {grad e_k = 0} are null because e_k and |grad e_k|^2 are real analytic and not identically zero in the connected open set Omega. This is interior analyticity, valid in any domain.

**Section 6, test functions (l.878-884, l.906-907, l.932).** The linearized equation is tested with Lipschitz functions vanishing on the boundary (in particular e_j and v_n), which are in W^{1,p}_0 for every p. Correct for p < 2 and p > 2.

**Section 6, compactness (l.895-904).** z_n is in W^{1,s}_0; Rellich in W^{1,s}_0 needs only boundedness of Omega. The density argument of l.916-919 (from C_c^infty to W^{1,s}_0) needs only that e_j and grad e_j are bounded.

**(T2), l.307-310.** I read the extraction of Parini's paper as a document. Its setting is exactly the one needed: bounded domain with Lipschitz boundary (Proposition 3.1 and Theorem 3.2), Krasnoselskii genus, compact symmetric subsets of the L^p-unit sphere of W^{1,p}_0. By homogeneity this is the definition of [FBS] (compact symmetric subsets of W^{1,p}_0 minus 0, Rayleigh quotient). The citation is therefore accurate. See M3 for two caveats.

### MINOR points for (a)

- **M1 (l.327-332 versus Theorem `thm:slopes`).** "Lambda' is fixed with Lambda' >= Lambda + 1" does not cover Theorem `thm:slopes`, where there is no Lambda. One should say Lambda' >= lambda^* + 1 there. Trivial.
- **M2 ((L), l.80-92).** At p = 2, (L) forces all Dirichlet eigenfunctions of the Laplacian to be Lipschitz up to the boundary. This excludes Lipschitz domains with re-entrant corners (in a non-convex polygon e_1 behaves like r^{pi/omega} with omega > pi). So the class is strictly smaller than "bounded Lipschitz domains", and the text could say so. Besides C^{1,alpha} domains, convex domains are natural candidates (global Lipschitz bounds of Cianchi and Maz'ya for convex domains; the uniformity in p would have to be checked, as for [Lie88]).
- **M3 ((T2)).** (i) Parini's theorem is a reduction to [Champion-De Pascale, Theorem 3.3], which I could not read; this is taken on trust. (ii) In Parini's limsup inequality for q -> p+, the step "liminf ||grad u_k||_infty = c > 0 implies the claim" tacitly needs ||grad u_k||_infty^{(p-q_k)/p} -> 1, that is, a recovery sequence whose sup norms do not grow too fast compared with q_k - p. This is fixed by reindexing the approximating sequence and is standard. [DM15] is an independent source, so (T2) is not in doubt. (iii) Worth stating in the draft: Theorem `thm:box` does not depend on Parini at all. In a box, (T2) for the simple eigenvalues lambda_k, k <= N, is [FBS, Theorem 1.4], and (R3) only needs the continuity of a first eigenvalue ([FBS, Corollary `lem:deriv`]).
- **M4 (l.439).** "N is of class C^1 on V" deserves the one-line justification given above, now that the e_j are only Lipschitz.

---

## (b) The weaker hypothesis (N)

**Verdict: correct. Lemma `lem:upart`, Lemma `lem:NNq` and the proof of Theorem `thm:cond` are valid with (N) for one eigenpair per cluster.**

### Lemma `lem:upart` (l.626-654): correct

- Test function psi = u(u^2+eps^2)^{-beta/2}: Lipschitz, zero on the boundary, admissible. Its gradient is grad u (u^2+eps^2)^{-beta/2}(1 - beta u^2/(u^2+eps^2)), and the last factor is at least 1 - beta.
- Testing gives (1-beta) int |grad u|^p (u^2+eps^2)^{-beta/2} <= lambda int |u|^p (u^2+eps^2)^{-beta/2} <= lambda int |u|^{p-beta} <= C. The lower bound is monotone in eps on {u != 0}, and the integrand vanishes almost everywhere on {u = 0} because grad u = 0 there. Monotone convergence gives the displayed inequality. (Check: for p = 2, n = 1, u = sin x it is an equality.)
- grad u != 0 almost everywhere (from the integrability assumption), hence u != 0 almost everywhere.
- Hölder with exponents 1/theta and 1/(1-theta) is right. With theta = gamma/(p+gamma): p theta/(1-theta) = gamma, and beta theta = gamma/(2p+2gamma) >= gamma/8 because p + gamma <= 4. Finally |u|^{-gamma/8} <= 1 + |u|^{-beta theta}.
- The constant depends only on Omega, Lambda', C_N, and is uniform in gamma in (0,1] (needed in Remark `rem:kappa`).

### Lemma `lem:NNq` (l.656-692): correct

With a = max{|xi|,|xi'|} and tau = |t| <= 1/2:

- p > 2: if |xi| = a then |xi_s| >= (2s-1)a >= a/2 on [3/4,1]; symmetric on [0,1/4] if |xi'| = a. So m >= (1/4)(a/2)^tau >= a^tau/8, and 1/m <= 8 a^{-tau} <= 8 |grad u^*|^{-tau}. Also m <= M_0^tau, c <= 2 M_0^tau.
- p < 2: m >= M_0^{-tau}. If l = |xi - xi'| <= a/2, every point of the segment has norm >= a/2 and m <= 2^tau a^{-tau}. If l > a/2, |xi_s| >= |s-s_0| l, the integral of |s-s_0|^{-tau} over [0,1] is at most 2^tau/(1-tau), so m <= 4^tau a^{-tau}/(1-tau) <= 4 a^{-tau}. The same in one variable gives c <= 4 max{|u|,|u^*|}^{-tau} <= 4 |u^*|^{-tau}.
- Numerically (20000 random pairs over 8 decades, including nearly opposite and nearly equal vectors): sup of a^tau/m is 1.7 (claimed 8), sup of m a^tau is 2.4 (claimed 4), sup of c a^tau is 1.2 (claimed 4).
- The L^q bounds need tau q <= gamma (for m^{-1}, p > 2, and for m, p < 2) and tau q <= gamma/8 (for c, p < 2), which is the stated delta_q.
- The identity phi(grad u) - phi(grad u') = A grad(u-u') for p < 2 when the segment passes through the origin is right: phi is continuous and its derivative along the segment is integrable.

### Proof of Theorem `thm:cond` (l.804-941): correct

- **Reduction to (U).** Correct. (lambda_N(p) < Lambda comes from (T2), as the text says.) The eigenvalue of u^* is in the cluster, hence equals lambda_k(p).
- **Choice u_n' = +-u^*.** Correct. Changing u^* into -u^* amounts to changing u into -u in the pair, and (N') is stated for every eigenfunction u; alternatively the pointwise bounds of Lemma `lem:NNq` are even. If u_n = u_n' then lambda_n = lambda_n' (lambda = R_p(u)), so "different eigenpair" does give v_n != 0.
- **Step 1.** m_n -> 1 and c_n -> 1 almost everywhere need only the almost everywhere convergence of grad u_n, grad u_n' to grad e_k != 0 and the uniform convergence of u_n, u_n' to e_k. Both come from (eq:close) and (T1) and hold for every eigenfunction of the cluster with nonnegative component; no nondegeneracy of u_n is used. The uniform integrability for Vitali is exactly what (N') gives for the pair (u_n, u_n'), with u_n arbitrary. |A_n - I| <= |m_n - 1| + |t_n| m_n is right.
- **Step 2.** Correct. 0 < E_n < infinity.
- **Step 3.** A_n >= min{1,p-1} m_n I >= m_n I/2, so int m_n |grad z_n|^2 <= 2. Hölder with exponents 2/s and 2/(2-s) is right, and needs m_n^{-1} bounded in L^{s/(2-s)}: this is (N') for the pair. s^* > 2 iff s > 2n/(n+2).
- **Step 4.** With merely Lipschitz e_j: psi = e_j is admissible; the error term is bounded by ||grad e_j||_infty ||A_n - I||_{s'} ||grad z_n||_s; c_n z_n -> z in L^1; (mu_n) is bounded from j = k; the limit identity (lambda_j - lambda_k) int z e_j = mu delta_{jk} follows. Since lambda_k is simple, z = beta e_k and mu = 0.
- **Step 5.** int b_n v_n = int(|u_n|^p - |u_n'|^p) = 0, b_n -> 2e_k uniformly, so beta = 0.
- **Step 6.** Correct; Hölder with 1/q + 2/r = 1.

So every step is valid when only u_n' satisfies the nondegeneracy bound.

### GAP (trivial) for (b)

- **G1 (quantifiers in (N'), l.615-624, versus l.837-851 and l.864).** As (N') is written, the eigenpair (lambda^*, u^*) may depend on q. The proof of (U) fixes one u_n' and then uses the bounds for several exponents ("applied with 2q in place of q ... for every q < infinity"). This is harmless, for either of two reasons, and the text should use one of them: (1) Lemma `lem:NNq` gives the same u^* for all q; (2) only finitely many exponents are used (s/(2-s), s', 2, r/(r-2) and their doubles), and on a bounded domain the bound for the largest one implies the others. Fix: put "there is (lambda^*, u^*)" before "for every q" in (N'), or replace "for every q < infinity" in (eq:coef) by "for the finitely many q used below".

### MINOR for (b)

- **M5.** The convergence m_n^{-1} -> 1 in (eq:coef) is never used; Step 3 uses only the bound.
- **M6 (Remark `rem:kappa`).** I checked the count: for p > 2 one needs m^{-1} in L^q for some q > n/2 (m and c are bounded); for p < 2 with s = 2 one needs m in L^q, q > 2, and c in L^q, q > n/2. So "q > max{2, n/2}" is right. For p < 2 the reduced hypothesis needs kappa >= 8q because of the factor 8 lost in Lemma `lem:upart`; "kappa large enough" covers it.

---

## (c) Statements of Section 1

**Verdict: Theorems `thm:slopes`, `thm:weak`, `thm:cond`, `thm:box` (first part) and Corollary `cor:refl` are consistent with what is proved. Conjecture `conj`, the "without loss of generality", and the sentence "Conjecture 1.1 is true for boxes" are wrong as written.**

### ERROR

- **E1 (Conjecture `conj`, l.94-99; "without loss of generality", l.105-109; Theorem `thm:box`, l.214-216; Theorem `thm:cond`(i), l.167-169; abstract l.41-43 and l.52-55).**
  The conjecture assumes that the eigenvalues of the Laplacian *smaller than* Lambda are simple, and concludes that every eigenvalue lambda < Lambda of the p-Laplacian is LS for |p-2| < delta. This allows Lambda to be a multiple eigenvalue of the Laplacian, and then the statement is false in a box.
  Counterexample: Q = (0, sqrt(8/3)) x (0,1) and Lambda = 35 pi^2/8. The eigenvalues of the Laplacian below Lambda are 11 pi^2/8 and 20 pi^2/8, both simple. By [FBS, Theorem 1.2(A)] the reflection eigenvalue mu(p) = lambda_1(p; (0,a/3) x (0,1)) is not LS for every p != 2 close to 2. By [FBS, Corollary `lem:deriv`] it is differentiable at p = 2 with derivative G(v_2), and G(v_2) lies in [73.561, 73.563] by [FBS, Proposition `prop:validation`] (I recomputed 73.56215). Hence mu(p) < Lambda for every p < 2 close to 2: a non-LS eigenvalue below Lambda. The same happens in case B (G(v_2) about 353.48 > 0).
  So (S) is a genuine restriction when Lambda is a multiple eigenvalue. It is without loss of generality only when Lambda is not an eigenvalue or is a simple one (then one raises Lambda slightly).
  Consequences: "Conjecture 1.1 is true for boxes, in every dimension" (l.216) contradicts [FBS, Theorem 1.2] for this Lambda; "and Conjecture 1.1 holds" in Theorem `thm:cond`(i) is true only for the Lambda of (S); the abstract's "below a level Lambda under which the eigenvalues of the Laplacian are simple" has the same defect.
  Fix: in the conjecture replace "smaller than Lambda" by "smaller than or equal to Lambda" (or add "Lambda is not an eigenvalue"). With that change the reduction to (S) is correct and all the statements become consistent. The proofs are not affected.

### MINOR

- **M7 (proof of Corollary `cor:refl`, l.234-238).** "The only eigenvalue of Q within g_k/2 of lambda_k is lambda_k(p;Q)" does not follow from Theorem `thm:cond`(i) and Theorem `thm:weak`(i) alone when Lambda - lambda_N < g_N/2, since those statements concern eigenvalues below Lambda. Either quote (U), or argue as in the previous version: lambda_1(p;Q'_k) -> lambda_k < Lambda, so for |p-2| small it is an eigenvalue below Lambda within C|p-2| of lambda_k, hence it is lambda_k(p;Q). Alternatively Theorem `thm:cond`(ii) already says that the eigenfunction of lambda_k(p) is the one of (N), which is Phi_{k,p}.
- **M8 (remark on lambda_2, l.241-246).** Correct. If the largest side a_1 is attained once, the second eigenvalue is the mode (2,1,...,1): raising the index l to 2 costs 3 pi^2/a_l^2, which is smallest only for l = 1, and every other mode is larger. So (S) holds with N = 2 and Lambda between lambda_2 and lambda_3, and the Corollary gives simplicity, isolation and the oddness with respect to x_1 = a_1/2.
- **M9 (Remark `rem:known`, l.785-786).** "For N = 1, part (i) holds for every p and every domain: lambda_1(p) is simple and isolated" is imprecise. Part (i) for N = 1 says that lambda_1(p) is the only eigenvalue below a fixed Lambda in (lambda_1, lambda_2). This needs, besides isolation, that there is no eigenvalue in (lambda_1(p), lambda_2(p)) [AT96] and that lambda_2(p) > Lambda, which holds for p close to 2 by (T2), not for every p.
- **M10 (l.186-188 and l.727-731).** "(N) holds for p = 2 in a box (for any gamma < 1)" is true and understated: the binding exponent is gamma < n/(n-1) (corners where all n sine factors vanish), so gamma = 1 is allowed. The count gamma < j/(j-1) near a point where j factors vanish is right.
- **M11 (comparison with the literature, l.248-267).** Logically consistent. For a non-square rectangle lambda_2 is simple, so the Corollary applies. Bobkov's theorem as quoted in `articulo.tex` (for p > 2 close to 2 there is a^*(p) with lambda_2 < lambda_vert for 1 < a < a^*(p)) gives delta(a) <= eps for every a in (1, a^*(2+eps)), so "delta -> 0 as the rectangle tends to the square" is a correct deduction. The accuracy of the quotations of [Hor11] and [Bob26a] was checked in `informe_condicional.md`, Part B, not here.

---

## (d) Global plausibility

**Verdict: no contradiction found with [FBS], the one-dimensional case, the square, Bobkov's theorem, Anane-Tsouli, or nodal domain counts. The only conflict is E1 (the conjecture with Lambda a multiple eigenvalue).**

- **First-order slopes.** G is homogeneous of degree 0 and additive over the cells, and e_k restricted to each cell is, up to sign, the first eigenfunction of that cell. Hence G_Q(e_k) = G_{Q'_k}(first eigenfunction) exactly. So the slope of lambda_k(p;Q) from Theorem `thm:cond`(iii) and [FBS, Corollary `cor:simple`] agrees with the slope of lambda_1(p;Q'_k) from [FBS, Corollary `lem:deriv`]. Numerical check with quadrature panels deliberately not aligned with the nodal grid: agreement to 1e-4 in dimension 2 (five modes, values 51 to 156) and to 1e-2 in dimension 3 (three modes, values 78 to 334, coarse grid).
- **Dimension 1.** lambda_k(p) = (p-1)(k pi_p)^p is exactly the first eigenvalue of (0,1/k), and its derivative at p = 2 equals G(sin k pi x): 11.29803 vs 11.29803, 72.55648 vs 72.55646, 199.26810 vs 199.26806.
- **Scaling.** lambda_1(p; Q'/s) = s^p lambda_1(p;Q') gives derivative s^2 G + s^2 lambda ln s at p = 2, which is the transformation law of G in [FBS, Remark `rem:scaling`]. Consistent.
- **Ordering.** For p close to 2 the numbers lambda_1(p;Q'_k), k <= N, are ordered as at p = 2 by continuity, so "lambda_k(p;Q) = lambda_1(p;Q'_k)" is compatible with the monotonicity of the LS sequence. For k = 2 it is compatible with Anane-Tsouli (no eigenvalue between lambda_1(p) and lambda_2(p)) and with the fact that second eigenfunctions have two nodal domains.
- **Nodal domains.** An eigenfunction with m nodal domains has eigenvalue at least lambda_m(p). Here m = i_1...i_n <= k by Courant's theorem at p = 2. Consistent.
- **[FBS], multiple eigenvalues.** The non-LS eigenvalues of [FBS, Theorems 1.2 and 1.3] sit at double eigenvalues, where (S) fails for any Lambda above them. [FBS, Remark `rem:stability`] produces non-LS eigenvalues in rectangles with only simple Laplacian eigenvalues, but "for a range of p which does not reach 2". This is exactly compatible with Theorem `thm:box`, and forces delta(a) -> 0 as a -> sqrt(8/3).
- **The square and Bobkov.** In the square (S) holds only with N = 1. For rectangles close to the square the quantifiers are in the opposite order, as the draft says. A two-mode Galerkin computation (heuristic only) shows the expected mechanism: for a = 1.02 (gap 1.15) the function theta -> R_p(cos theta e_(2,1) + sin theta e_(1,2)) has exactly two critical points up to sign for p in {1.95, 2.02, 2.05, 2.1} and four for p >= 2.2 and for p <= 1.8; for a = 1.05 (gap 2.75) two for p in {1.8, 1.95, 2.02, 2.05, 2.1, 2.2, 2.4} and four at p = 2.8 and p = 1.6. So the third branch is born by a bifurcation from the reflection branch at |p-2| comparable to the gap, and there is one eigenfunction per mode for |p-2| much smaller than the gap.
- **Symmetry.** Uniqueness up to sign forces each eigenfunction below Lambda to be even or odd under the reflections of Q. Phi_{k,p} is, because the first eigenfunction of Q'_k is symmetric with respect to its centre (simplicity of lambda_1). Consistent.
- **Radial problems.** In a ball lambda_2 is multiple, so (S) holds only with N = 1. Nothing to compare.

---

## Lists

### ERRORS (false as written)

- **E1.** Conjecture `conj` (l.94-99) is false when Lambda is a multiple eigenvalue of the Laplacian; "without loss of generality" (l.105) is wrong in that case; "Conjecture 1.1 is true for boxes" (l.216) contradicts [FBS, Theorem 1.2(A)] with Lambda = 35 pi^2/8, p < 2. Fix: "smaller than or equal to Lambda" in the conjecture (and the same precision in the abstract). No proof is affected.

### GAPS

- **G1.** (N'), l.615-624: u^* must not depend on q (or only finitely many q are used). Trivially fillable, as explained in (b).

### MINOR

- **M1.** l.327-332: Lambda' for Theorem `thm:slopes`.
- **M2.** l.80-92: (L) at p = 2 excludes Lipschitz domains with re-entrant corners; convex domains are candidates.
- **M3.** l.307-310: (T2) rests on Champion-De Pascale through Parini (not verified here; small fixable imprecision in Parini's recovery sequence; [DM15] independent). Theorem `thm:box` does not need Parini.
- **M4.** l.439: justify that N is C^1 with Lipschitz eigenfunctions.
- **M5.** (eq:coef): m_n^{-1} -> 1 is not used.
- **M6.** Remark `rem:kappa`: exponent count confirmed.
- **M7.** l.234-238: proof of Corollary `cor:refl`, "within g_k/2" versus "below Lambda".
- **M8.** l.241-246: remark on lambda_2 confirmed.
- **M9.** l.785-786: the case N = 1 needs [AT96] and (T2), and holds for p close to 2, not for every p.
- **M10.** l.186-188, l.727-731: (N) at p = 2 in a box holds for gamma < n/(n-1).
- **M11.** l.248-267: comparison with the literature is logically consistent.

## Overall verdict on Theorem `thm:cond`

Theorem `thm:cond` stands as stated, conditional on (L), (T2) and (N). The weakening of (N) to one eigenpair per cluster, with a bound on the gradient only, is correctly handled: the pointwise bounds of Lemma `lem:NNq` are right for an arbitrary second eigenfunction, the bound on |u^*| does follow from the bound on |grad u^*|, and Steps 1 to 6 use the nondegeneracy only through the L^q bounds for the pair (u_n, u^*). The passage from the box to a Lipschitz domain with (L) uses nothing beyond (T1), (T2), interior analyticity of e_k and standard facts on W^{1,q}_0. The only thing to correct is the formulation of Conjecture `conj` and the sentences that refer to it (E1): with Lambda a multiple eigenvalue the conjecture is false by [FBS] itself, so "Conjecture 1.1 holds" must be read, and written, with (S), or with "smaller than or equal to Lambda".

Not certified by this report: Section 7 (the bound for Phi_{k,p}), (T3), the appendix, and the content of [Champion-De Pascale], [Hor11], [Bob26a].
