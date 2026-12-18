# Referee report: `borrador_conjetura_local.tex` (conditional theorem, Corollary, consistency with the literature)

File refereed: `/home/user/autovalores-p-laplaciano/trabajo_en_curso/borrador_conjetura_local.tex`.
I did not modify anything in the repository. Scripts and logs are in `/tmp/claude-0/s/479549381670/scratchpad/verif/`.

**Version warning.** The draft was edited by someone else while I was refereeing it. I read the committed version (git HEAD `004fc05`, 1372 lines) and then checked the diff to the working copy of 18:16 UTC (1405 lines, md5 `bb50c167f4f9b0758220694c05f611b2`; a copy is in `/tmp/claude-0/s/479549381670/scratchpad/verif/snapshot/borrador_1405_lines_1816utc.tex`). **All line numbers below refer to that 1405-line working copy.** Inside the parts I refereed, the only change between the two versions is the definition of Lambda' (now L237-243), which I checked; see item (a). The other changes are in (T3) and in Section 5, outside my assignment. If the file has been edited again, shift the line numbers accordingly.

## 0. Scope, method, and what was NOT checked

**Taken as given** (as instructed): hypothesis (N) (L126-135), tools (T1), (T2) (L214-221).

**Refereed line by line, recomputing every estimate by hand** (and, where marked [num], also by a numerical spot check):
Section 2 (L245-335), proof of Theorem `thm:weak` (L390-482), Subsection "What is used" (L497-553), proof of Theorem `thm:cond` (L1180-1308), Corollary `cor:refl` and the paragraph after it (L169-205).

**Not refereed** (outside the assignment): Section 3 (Theorem `thm:slopes`), Section 5 (L675-1141: Lemmas `lem:C1`, `lem:flat`, `lem:DS`, Proposition `prop:nodal`, proof of Theorem `thm:plane`, i.e. the proof of (N) in the plane), the "(N) on |u| is redundant" paragraph (L642-658), and all Remarks except where they bear on the items below. I only read Section 5 diagonally. **Every unconditional claim (Theorem `thm:plane`, Corollary `cor:refl`, the comparison with Bobkov and Horák) rests on Section 5, which this report does not certify.**

I also checked that the citations of [FBS] are what `articulo.tex` actually states (only read, not re-proved): FBS Lemma 2.1 = `lem:reflection` (odd reflection of a solution in a cell is a solution in the box, lines 403-417 of `articulo.tex`), FBS Lemma 2.2 = `lem:gradient` (uniform Lipschitz bound, p in [3/2,3]), FBS Theorem 1.2(A) (a = sqrt(8/3), non-LS eigenvalue for all p != 2 near 2), FBS Theorem 1.4 = `thm:expansion` (for m = 1: lambda_k(p) = lambda_k + (p-2)G(e_k) + o). They match the way the draft uses them.

Verdict marks: **OK** / **GAP** (fixable, fix given) / **ERROR**.

**Summary of the outcome: no ERROR found. Part A: five small GAPs (all cosmetic or one-line fixes; items 1-5 of the final list). Part B: no contradiction with anything proved in Bobkov or observed in Horák; four points to reword in the paragraph L196-205 (item 6), and one wrong heuristic explanation in the final Remark, L1312-1314 (item 7).**

---

## PART A

### (a) Section 2

**Choice of Lambda' (L237-243). OK in the current working copy; it was a GAP in the committed version.** The committed version had Lambda' = Lambda + 1. But (T1), Lemma `lem:res` and Proposition `prop:struct` are applied throughout to eigenpairs with |lambda - lambda_k| <= g_k/2, and for k = N such a lambda can be as large as (lambda_N + lambda_{N+1})/2, which exceeds Lambda + 1 when lambda_{N+1} is far above Lambda. The working copy now takes Lambda' >= lambda_{N+1} + 1. Checked: lambda <= lambda_k + g_k/2 <= (lambda_k + lambda_{k+1})/2 < lambda_{N+1} < Lambda'. Fixed.

**Lemma `lem:h`(a) (L259, proof L266-269). Statement OK; proof has a GAP (trivial).**
Own computation: h_p(xi) = -xi(e^{tL}-1), L = ln|xi|. With e^x-1-x = x^2 * int_0^1 (1-s)e^{sx} ds one gets |e^x-1-x| <= (1/2)x^2 max{1,e^x}, hence
|h_p(xi) + t xi L| <= (1/2) t^2 |xi| L^2 max{1,|xi|^t}, which is bounded on |xi| <= M_0 for every t in [-1/2,1] (for t<0 and |xi|<=1 the factor is |xi|^{1+t}L^2 with 1+t >= 1/2). Similarly |h_p(xi)| <= |t||xi||L|max{1,|xi|^t} <= C|t|.
The text instead uses |e^x-1-x| <= (1/2)x^2 e^{|x|} and justifies boundedness by "because |t| <= 1/2 on the part |xi| <= 1" (L269). That is false on the stated range p in [3/2,3]: t = p-2 goes up to 1, and the text's majorant (1/2)t^2|xi|^{1-|t|}L^2 is unbounded as xi -> 0 when t = 1 (and its sup blows up as t -> 1). [num: `check_lemmas.log`: the true quantity stays <= 2.7 for t up to 1, the text's majorant reaches 2.3e3 at t = 1 on the sample.]
Fix: use the one-sided inequality above, or restrict the lemma to |t| <= 1/2. Harmless: every later use has |t| small.

**Lemma `lem:h`(b) (L260, proof L269-279). OK** [hand + num].
Checked: d/d tau (|xi|^tau xi) = k_tau(xi), so h_p = -int_0^t k_tau; |Dk_tau(z)| <= |z|^tau((1+|tau|)|ln|z||+1). Case |xi|,|xi'| <= 2d: s^{1+tau}|ln s| <= C s^{1-t_-}(1+ln(K/s)) and s -> s^{a}(1+ln(K/s)) is increasing for s < K/e (a = 1-t_- >= 1/2; derivative s^{a-1}[a(1+ln(K/s))-1]); 2d <= 4M_0 <= K/e, so the bound by C theta_t(d) holds. Otherwise one of the points has norm > 2d, every point of the segment has norm >= d, and |Dk_tau| <= C d^{-t_-}(1+ln(K/d)) there. Numerically the ratio |h(xi)-h(xi')|/(|t| theta_t(d)) stayed <= 2.3 over 1.6e6 samples with magnitudes down to 1e-30.

**Lemma `lem:res` (L282-298). OK.**
Recomputed: eigen-equation minus the p = 2 form gives exactly (eq:res), using |xi|^{p-2}xi = xi - h_p(xi), |s|^{p-2}s = s - eta_p(s). Density: for p<2, H^1_0 is contained in W^{1,p}_0; for p>2 both sides are H^1_0-continuous because the fluxes are bounded (T1). Bound by Lemma `lem:h`(a) + Cauchy-Schwarz + Poincare. | ||u||_2^2 - 1 | = |int(u^2-|u|^p)| <= C|t| since s^2|s^t-1| <= |t| s^2|ln s| max{1,s^t}.

**Proposition `prop:struct`(a) (L304, L319-321). OK, with a trivial GAP.** LHS of (eq:res) with psi = sum sgn(lambda_j-lambda)c_j e_j is sum |lambda_j-lambda|c_j^2 >= dist * ||u||_2^2; RHS <= C|t| ||grad u||_2 <= C|t|. To divide one needs ||u||_2^2 >= c > 0, not stated: it follows from Lemma `lem:res` for small |t|, and for all p in [3/2,3] from ||u||_p = 1 and ||u||_inf <= M_0 (p >= 2: 1 <= M_0^{p-2} int u^2) or Holder (p<2).

**Proposition `prop:struct`(b) (L305-311, L323-334). OK, same trivial GAP.**
Checked c_0: if lambda_j >= 2 lambda then lambda_j - lambda >= lambda_j/2; otherwise lambda_j < 2lambda* + g and |lambda_j - lambda| >= g/2 >= [g/(4lambda*+2g)] lambda_j. With the test function of L328: c_0||grad r||^2 <= C|t| ||grad r||. ||v||^2 = ||u||^2 - ||r||^2 = 1 + O(t). With psi = v: (lambda*-lambda)||v||_2^2 = rho_u(v), |rho_u(v)| <= C|t| sqrt(lambda*) ||v||_2; dividing needs ||v||_2 >= c (true for small |t|; for |t| not small the claim |lambda-lambda*| <= C|t| is trivial from |lambda-lambda*| <= g/2). Not said in L332-334.

### (b) Theorem `thm:weak`

**Preamble (L393-396). OK** (needs, implicitly, C|t| < lambda_{N+1} - Lambda so that the nearest Laplace eigenvalue has index <= N; covered by "|t| small").

**Part (i), `eq:close` (L399-405). OK.** u = alpha e_k + r, alpha >= 0, so |alpha - 1| = | ||v||_2 - 1 | <= C|t| and ||grad(u-e_k)||_2 <= |alpha-1| sqrt(lambda_k) + ||grad r||_2 <= C|t|. The sign condition alpha >= 0 is essential and is used.

**Part (i), expansion (L406-428). OK, two trivial GAPs.**
- R_2(u) - lambda_k = (||grad r||^2 - lambda_k||r||^2)/||u||^2 = O(t^2): recomputed, OK.
- d/ds R_s(u) = [int|grad u|^s ln|grad u| - R_s(u) int|u|^s ln|u|]/int|u|^s, equal to G(u) at s = 2: OK [num: `check_G.log` item 6, central difference 51.414396 vs G = 51.414395]. Second derivative bounded: needs int|u|^s >= c for s between 2 and p. GAP (L412): "by Holder's inequality and ||u||_p = 1" only gives this when s >= p (case p<2); for p>2 and s in [2,p) one needs the L^infty bound: 1 = int|u|^p <= M_0^{p-s} int|u|^s. One-line fix.
- f(rho) = (1/2) rho ln rho, f(|grad u|^2) = |grad u|^2 ln|grad u|: OK. The Jensen chain (L420) is right, but uses silently | |grad u|^2 - |grad e_k|^2 | <= 2M_0|grad(u-e_k)| (needs ||grad e_k||_inf <= M_0, true by T1 at p = 2 or by enlarging M_0), omega(cd) <= C_c omega(d), and that the arguments stay in (0,K] where omega is concave increasing (omega' = ln(K/d) >= 0, omega'' = -1/d): all true since 4M_0^2 <= K. Result |G(u)-G(e_k)| <= C|t|(1+|ln|t||): OK.
- Conclusion lambda = lambda_k + tG(e_k) + O(t^2(1+|ln|t||)) and the same for lambda_k(p) by (T2): OK.

**Part (ii), (eq:diff) (L438-441). OK** (recomputed the subtraction; the term (lambda-lambda') int |u'|^{p-2}u' psi comes from u' - eta_p(u') = |u'|^{p-2}u').

**Part (ii), concavity claim and (eq:theta) (L442-448). OK** [hand + num].
With phi(s) = theta_t(sqrt s)^2 = s^a L^2, a = 1 - t_- in [1/2,1], L = 1 + ln K - (1/2)ln s:
phi' = s^{a-1}L(aL-1) > 0 iff L > 1/a (true if L >= 3), phi'' = s^{a-2}[a(a-1)L^2 - (2a-1)L + 1/2] < 0 for L >= 3 (worst cases a = 1/2: -L^2/4 + 1/2; a = 1: -L + 1/2). L >= 3 iff s <= K^2 e^{-4} = 16(1+M_0)^4 >= 4M_0^2 >= |grad v|^2, v^2. Then Jensen + Poincare + theta_t(cD) <= C theta_t(D). `check_lemmas.log` confirms the signs on a grid.

**Step 1 (L450-460). OK.** LHS >= c_0||grad w||^2; psi orthogonal to e_k, and |u'|^{p-2}u' - alpha' e_k = r' - eta_p(u') has L^2 norm <= C|t|.
**Step 2 (L461-467). OK.** LHS = (lambda_k - lambda) beta; int |u'|^{p-2}u' e_k = alpha' - int eta_p(u')e_k >= 1/2.
**Step 3 (L468-472). OK.** zeta'(s) = s(p|s|^t - 2), |zeta'| <= C|t| on [-M_0,M_0] (checked: |s| |(2+t)|s|^t - 2| <= |t||s|^{1+t} + 2|s| | |s|^t - 1|); int u^2 - int u'^2 = beta(alpha+alpha') + int w(r+r'), alpha + alpha' >= 1. So |beta| <= C|t|D.
**Step 4 (L473-482). OK.** D <= C|t|D + C|t|(|lambda-lambda'| + theta_t(D)), |lambda-lambda'| <= C|t|(C|t|D + theta_t(D)), absorb. With D = e^{-y}: e^{-|t|y} <= C|t|(1+ln K+y), so either y > 1/|t| or y >= 1/(eC|t|) - 1 - ln K. Then |lambda-lambda'| <= C|t| D^{1/2}(1+ln K+y) <= e^{-c'/|t|}. The case D = 0 is trivial.

### (c) Section `sec:N`, "What is used"

**Definitions of m, c, A and (eq:A) (L498-513). OK** [hand + num].
D phi(xi) = |xi|^{p-2}(I + (p-2) xi(x)xi/|xi|^2), eigenvalues |xi|^{p-2} (on the orthogonal of xi) and (p-1)|xi|^{p-2}: OK; integrating in s gives the two-sided bound with min{1,p-1}, max{1,p-1}. The identity phi(grad u) - phi(grad u') = A grad(u-u') for p<2: s -> phi(xi_s) is absolutely continuous also when the segment passes through 0 (then phi(xi_s) = |s-s_0|^{p-2}(s-s_0) l^{p-2}(xi-xi'), exponent p-1 > 0) and |xi_s|^{p-2} <= (|s-s_0| l)^{p-2} is integrable since p-2 > -1; the only exception is xi = xi' = 0 (m = +infinity), where the left side is 0. So "wherever m < infinity" is exactly right. Same for c in one variable. Numerically (4000 random pairs, including segments through / almost through the origin, both signs of p-2): identity holds to quadrature accuracy (1e-4 relative in the worst singular case), eigenvalue bounds hold.

**Lemma `lem:NNq`, p>2 (L535-540). OK** [hand + num]. m <= M_0^tau, c <= (1+tau)M_0^tau <= 2M_0^tau. If |xi| = a: |xi_s| >= (2s-1)a >= a/2 on [3/4,1], so m >= (1/4)(a/2)^tau >= a^tau/8 (2^{-tau} >= 2^{-1/2}); symmetric if |xi'| = a. Hence m^{-1} <= 8|grad u|^{-tau}, and Holder with tau q <= gamma. Sample minimum of m/a^tau: 0.61 >= 1/8.

**Lemma `lem:NNq`, p<2 (L542-552). OK** [hand + num]. m >= M_0^{-tau}. If l <= a/2: |xi_s| >= a/2, m <= 2^tau a^{-tau}. If l > a/2: xi_{s_0} is orthogonal to xi-xi', so |xi_s|^2 = |xi_{s_0}|^2 + (s-s_0)^2 l^2 >= (s-s_0)^2 (a/2)^2, and int_0^1|s-s_0|^{-tau} ds <= 2^tau/(1-tau) (maximum at s_0 = 1/2), so m <= 4^tau a^{-tau}/(1-tau) <= 4a^{-tau}. c <= 4(p-1)|u|^{-tau} <= 4|u|^{-tau}. Sample maximum of m a^tau: 2.37 <= 4. delta_q = min{delta_0, gamma/q, 1/2} is what the proof needs.

### (d) Proof of Theorem `thm:cond`

**Reduction to (U) (L1188-1208). OK** (one cosmetic point: "lambda_N(p) < Lambda" in L1200 does not follow from |lambda_N(p) - lambda_N| < g_N/2 alone, since lambda_N + g_N/2 may exceed Lambda; it follows from (T2) for |t| small). (i): every eigenvalue below Lambda is within g_k/2 of one lambda_k (Prop. `prop:struct`(a)), choose signs, apply (U). (ii): |int u e_k| >= 1 - C|t| > 0, apply (U) to +-u. (iii) is Theorem `thm:weak`(i). All correct.

**Set-up (L1211-1221). OK.** v_n != 0 covers both "different eigenvalues" and "same eigenvalue, different eigenfunctions". For n large both eigenvalues are < Lambda, so (N') applies to the pair.

**Step 1 (L1223-1244). OK.** m_n -> 1 where grad e_k != 0 and c_n -> 1 where e_k != 0 (uniform convergence by T1 + Arzela-Ascoli; a.e. convergence of gradients along a subsequence; the zero sets of e_k and grad e_k are null because they are zero sets of nontrivial analytic functions). Vitali with the L^{2q} bounds gives L^q convergence. A_n - I = (m_n - 1)I + t_n * int |xi_s|^{t_n} xihat(x)xihat ds, so |A_n - I| <= |m_n - 1| + |t_n| m_n: OK. (eq:unif): |u'|^{p-2}u' = u' - eta_p(u') and b_n = p_n int_0^1 (u_{n,s} - eta_p(u_{n,s})) ds -> 2e_k uniformly: OK.
Observation (not a gap): the convergence m_n^{-1} -> 1 in (eq:coef) is never used; Step 3 uses only the bound on ||m_n^{-1}||_q.

**Step 2, legitimacy of (eq:lin) for p<2 (L1246-1253). OK.** This was a specific question. The quantities that are integrated are A_n grad v_n = phi(grad u_n) - phi(grad u_n') and c_n v_n = |u_n|^{p-2}u_n - |u_n'|^{p-2}u_n', which are bounded functions for p in [3/2,3] (T1), whatever the size of A_n and c_n; (eq:lin) is literally the difference of the two eigenvalue equations. The identification with "A_n times grad v_n" fails only on {grad u_n = grad u_n' = 0} (resp. {u_n = u_n' = 0}), where the bounded function is 0 and which is a null set by (N'). The test functions (Lipschitz, zero on the boundary) are in W^{1,p}_0 for every p, so the parenthesis in L1252-1253 is not even needed. The unboundedness of A_n matters only later, where A_n is split as I + (A_n - I) (Step 4), and there it is handled by Holder with ||A_n - I||_{s'}.

**Normalisation E_n (L1254-1262). OK.** A_n grad v_n . grad v_n = (phi(grad u_n) - phi(grad u_n')).grad v_n is >= 0 (monotonicity; also from (eq:A)) and bounded; v_n is continuous and not identically 0, so int v_n^2 > 0. Hence 0 < E_n < infinity, for both signs of p-2.

**Step 3 (L1264-1273). OK.** By (eq:A), min{1,p-1} >= 1/2, so int m_n|grad z_n|^2 <= 2. Holder with exponents 2/s and 2/(2-s): correct, needs ||m_n^{-1}||_{s/(2-s)}. z_n is in W^{1,s}_0 (Lipschitz, zero on the boundary). Rellich: compact in L^r for r < s*; s* > 2 iff s > 2n/(n+2). For n = 2 the condition is s in (1,2).

*Which exponents of (N') are actually used* (own bookkeeping):
- Step 3: m^{-1} bounded in L^{q1}, q1 = s/(2-s);
- Step 4: m_n -> 1 in L^{s'} (so m bounded in L^{q2} for some q2 > s' = s/(s-1)), and c_n -> 1 in L^2 (or in L^{r'} for some r < s*);
- Step 6: c bounded in L^{q4}, q4 = r/(r-2) for some r in (2,s*), i.e. q4 > ns/((n+2)s-2n).
For p>2, m and c are bounded, so only q1 matters; for p<2, m^{-1} is bounded, so only q2, q4 matter.
  - **n = 2, proof as written (one s for both signs):** q1 = s/(2-s), q2 > s/(s-1), q4 > s'/2. The best single choice is s = 3/2: m^{-1} in L^3, m in L^{3+}, c in L^{3/2+}. Finitely many exponents, all provided by (N').
  - **n = 2, optimised by sign:** p>2: s -> 1+, only m^{-1} in L^q for some q > 1. p<2: one can take s = 2 (m^{-1} <= M_0^tau gives an H^1_0 bound for z_n), then m in L^q for some q > 2 and c in L^q for some q > 1.
  - **general n:** p>2: m^{-1} in L^q, q > n/2. p<2 (s = 2): m in L^q, q > 2; c in L^q, q > n/2.
  So the claim of Remark `rem:kappa` (L556-559, "any q > max{2,n/2} is enough") is **correct, but not for the proof as written**: it requires treating p<2 with s = 2 (or an s depending on the sign). GAP, fixable by one sentence in Step 3 ("if p_n < 2 we may take s = 2, since m_n^{-1} <= M_0^{1/2}"); as written, with a single s < 2, n = 2 needs q > 3. (For sequences with mixed signs pass to a subsequence of constant sign.) I also checked the layer-cake claim L564-566: OK.

**Step 4 (L1275-1292). OK.**
- (A_n - I) term: <= ||grad e_j||_inf ||A_n - I||_{s'} ||grad z_n||_s -> 0. OK.
- c_n z_n -> z in L^1: (c_n - 1)z_n -> 0 by Cauchy-Schwarz (z_n bounded in L^2 by (eq:norm), c_n -> 1 in L^2) and z_n -> z in L^2. The text says only "by (eq:coef)"; fine.
- int grad z_n . grad e_j -> int grad z . grad e_j by weak convergence in W^{1,s}_0 (grad e_j is bounded); int grad z . grad e_j = lambda_j int z e_j for z in W^{1,s}_0 by density of C_c^infty (e_j is smooth up to the boundary). OK.
- Boundedness of mu_n: for j = k the coefficient of mu_n tends to int e_k^2 = 1 and the other three terms are bounded. OK.
- Limit: lambda_j int z e_j = lambda_k int z e_j + mu delta_{jk}. j = k gives mu = 0; j != k gives int z e_j = 0 because lambda_j != lambda_k (simplicity of lambda_k). z in L^2, so z = beta e_k. OK.

**Step 5 (L1294-1297). OK.** |a|^p - |a'|^p = p int_0^1 |a_s|^{p-2}a_s ds (a-a') (derivative of s -> |a_s|^p); so int b_n v_n = int(|u_n|^p - |u_n'|^p) = 0. b_n -> 2e_k uniformly and z_n -> z in L^1 give 0 = 2 int e_k z = 2 beta. This is exactly the constraint that kills the kernel direction e_k of -Delta - lambda_k; the argument is right.

**Step 6 (L1299-1308). OK.** psi = v_n is admissible. mu_n int |u_n'|^{p-2}u_n' z_n -> 0 (mu_n bounded, z_n -> 0 in L^2, the weight bounded). int c_n z_n^2 <= ||c_n||_q ||z_n||_r^2 with 1/q + 2/r = 1, r in (2,s*): -> 0. So int A_n grad z_n . grad z_n -> 0 and int z_n^2 -> 0, against (eq:norm). Both signs of p-2: for p>2 c_n is bounded and the only delicate object is m_n^{-1} (degeneracy), used in Step 3; for p<2 m_n^{-1} is bounded and the delicate objects are m_n (Step 4) and c_n (Steps 4, 6). Each is covered.

**Conclusion for (d): the proof of Theorem `thm:cond` from (S) + (N') is correct as far as I can see.** It is a clean Fredholm-alternative argument for the limit problem -Delta z = lambda_k z + mu e_k with the orthogonality int e_k z = 0; I found no hidden use of anything beyond (N'), (T1), (T2), `prop:struct` and simplicity of lambda_k.

### (e) Corollary `cor:refl` (L169-194)

**OK** (given Theorems `thm:cond`, `thm:plane`). Checked: lambda_1(2;Q') = pi^2(i_1^2/a_1^2 + i_2^2/a_2^2) = lambda_k; Phi is an eigenfunction of Q with eigenvalue lambda_1(p;Q') (FBS Lemma 2.1, read in `articulo.tex`); lambda_1(p;Q') -> lambda_k (T2 in the box Q', or classical continuity of lambda_1 in p); so for |p-2| < delta' it is an eigenvalue of Q below Lambda, hence equals some lambda_j(p;Q), j <= N, by `thm:cond`(i), and j = k because lambda_j(p;Q) -> lambda_j (T2) and the lambda_j are distinct. Simplicity (`thm:cond`(ii)) gives the eigenfunctions; nodal domains of Phi are the i_1 i_2 open cells because the first eigenfunction of Q' is positive. The statement holds for both signs of p-2.

---

## PART B. Consistency with the literature

### B1. Bobkov, arXiv:2604.01138v2 (text file `Bob26a.txt`; line numbers of that file)

Every statement about non-square rectangles, with its quantifiers (R_a = (0,a)x(0,1); I write L| for the eigenvalue of the eigenfunction odd across the vertical midline, = lambda_1(p;R_{a/2}), and L- for the horizontal one):

| Statement | Quantifiers (verbatim) | Compatible with the draft? |
|---|---|---|
| Thm 1.1 (l.154-156) | "For any p > 2 sufficiently close to 2, there exists a* > 1 such that for any a in (1,a*) at least one of [L|](p;R_a) and [L-](p;R_a) is a non-LS eigenvalue" | Yes: p is fixed first, then a in a p-dependent neighbourhood of 1. |
| (1.5) (l.163-166) | "in the claimed range of p and a": lambda_2 < L| < L- < lambda_4 | Same range as Thm 1.1. |
| Lemma 2.8 (l.434-436) | "For any p > 2 sufficiently close to 2, there exists sigma(p) > 0 such that for any a in [1-sigma(p),1+sigma(p)] we have lambda_2(p;R_a) < [L|](p;R_a)" | Yes, same order of quantifiers. |
| Lemmas 2.9, 2.10 (l.441-448) | a in (1,sqrt(8/3)), p = 2 / p -> 2: L|(2) = lambda_2 < lambda_3 = L-(2) < lambda_4, simple; L| -> lambda_2, L- -> lambda_3 | Yes (agrees with (T2) and the Corollary). |
| text after 2.10 (l.450-453) | "for any a > 1 there exists gamma(a) > 0 such that L| < L- for any p in [2-gamma(a),2+gamma(a)]" | Yes. |
| Lemma 2.11 (l.454-456) | "There exists gamma > 0 such that for any a in (1,1+gamma] and p in [2-gamma,2+gamma]": L| < L- | Yes: uniform, but it only says lambda_2(p) < lambda_3(p) in the draft's regime. |
| Lemma 2.13 (l.483-487) | exists delta, for all a in [1-delta,1+delta], p in [2-delta,2+delta]: no eigenvalue in [5pi^2+A, 8pi^2-A], lambda_3(p;R_a) < 5pi^2+A <= 8pi^2-A < lambda_4(p;R_a) | Yes (same content as `prop:struct`(a)). |
| Prop. 3.1 (l.539-541) | non-LS property of L| or L- is open in (p,a) | Yes. |
| Remark 3.6 (l.588-596) | Conjecture (attributed to Horak): "For any a > 1, there exists p*(a) > 2 such that lambda_2(p;R_a) = [L|](p;R_a) for any p in [2,p*(a)], lambda_2 < [L|] for any p > p*(a). If this is true, then p*(a) -> 2 as a -> 1 by Lemma 2.8." | The Corollary proves the first line for p in [2,2+delta'(a)), i.e. p*(a) >= 2+delta'(a) > 2. |
| Section 4 (l.599-683) | Only the square R_1 (Kawohl's conjecture (4.1)-(4.2); Thm 4.1: lambda_3(p;R_1) < L|(p;R_1) for p > p-hat) | No interaction: at the square 5pi^2 is double, (S) fails. |

**Is there a contradiction? No.** Take a in (1,sqrt(8/3)) and Lambda in (lambda_3,lambda_4). The draft gives delta(a) > 0 such that for |p-2| < delta(a) the spectrum below Lambda is {lambda_1(p),lambda_2(p),lambda_3(p)}, with lambda_2(p) = L| and lambda_3(p) = L-, both LS. Bobkov gives, for each p_0 > 2 close to 2, a*(p_0) > 1 such that for a in (1,a*(p_0)) not both are LS, and (Lemma 2.8) lambda_2(p_0;R_a) < L|(p_0;R_a) for |a-1| <= sigma(p_0). The two regions {|p-2| < delta(a)} and {1 < a < a*(p)} (resp. {|a-1| <= sigma(p)}) are simply disjoint, which forces

  delta(a) <= inf{p-2 : p>2, a < a*(p)},   delta'(a) <= inf{p-2 : p>2, |a-1| <= sigma(p)},

hence delta(a), delta'(a) -> 0 as a -> 1+ (equivalently a*(p), 1+sigma(p) -> 1 as p -> 2+). Neither paper claims uniformity in the other parameter: Bobkov's constants depend on p, and the draft's delta comes from a compactness argument with (S) for a fixed rectangle. Bobkov's only uniform statements near (2,1) (Lemmas 2.11, 2.13) are inequalities that the draft's conclusions satisfy.

**A sentence of Bobkov that a reader will see as contradicting the draft, and that the draft does not address (GAP in the exposition, L196-205).** Abstract (l.18-20): "The arguments pursue the observation that a simple eigenvalue of the Laplacian can be a common point for several branches of eigenvalues of the p-Laplacian as p varies." Introduction (l.166-169): "The first inequality in (1.5) and the convergence of the corresponding mappings to lambda_2(2;R_a) as p -> 2 further imply that a simple eigenvalue of the Laplacian in R_a, a > 1, can be a common point for several branches of eigenvalues of the p-Laplacian in R_a as p varies."
What is *proved* there: the two continuous functions p -> lambda_2(p;R_a) and p -> L|(p;R_a) coincide at p = 2 and differ at one p_0 > 2 (for a < a*(p_0)). This is compatible with Theorem `thm:cond`: by the Corollary the two functions coincide on the whole interval |p-2| < delta'(a), and separate only at some p >= 2+delta'(a) (a secondary bifurcation of the reflected branch, as in Remark 3.6 and in Horak's observations). What Theorem `thm:cond`(i)-(ii) does exclude is the stronger reading "several distinct eigenvalues arbitrarily close to p = 2 near a simple eigenvalue": Bobkov does not prove that. The draft should say this explicitly; as it stands the paragraph only discusses Lemma 2.8.

By-product worth stating in the draft: for a > 1 close to 1, the Corollary together with Bobkov's Lemma 2.8 gives rigorously that the coincidence set {p > 2 : lambda_2(p;R_a) = L|(p;R_a)} contains (2,2+delta'(a)) and misses some p_0, i.e. the symmetry breaking of Horak's conjecture does occur at some p in [2+delta'(a), p_0).

### B2. Horak, EJDE 2011 No. 132, Section 4.3 (text file `Hor11.txt`)

Passages: l.863-866: "for p <= 3.6 the eigenfunction u2 preserves an odd symmetry about x1 = 1 and an even symmetry about x2 = 0.875 [...] For p >= 3.7 this symmetry is lost and u2 maintains an odd symmetry with respect to (1,0.875), the center" (rectangle (0,2)x(0,1.75)). l.915-921: "Our conjecture is that for a rectangle R = (0,a)x(0,b) with 0 < b < a there exists p0 > 2 such that u2 has two nodal domains which for p < p0 are rectangles with sides a/2 and b. For p > p0 the nodal domains are not rectangular and u2 has only an odd symmetry with respect to the center of R. According to our numerical observations, p0 gets larger the larger the ratio a/b: [...] For R = (0,2)x(0,1.9) the loss of symmetry S1 of u2 is observable approximately between p = 2.44 and p = 2.48 and for R = (0,2)x(0,1.6) between p = 5.6 and p = 6.0". Summary l.1347-1350: "For rectangles which are not a square and for small p the second eigenfunction is odd about its nodal line which is straight and connects the midpoints of the longer sides. After p crosses some value p0 > 2 there are two second eigenfunctions which are mirror images of each other."

**No contradiction.** For a non-square rectangle and k = 2 the Corollary applies (take Lambda in (lambda_2,lambda_3); lambda_1 < lambda_2 < lambda_3 with lambda_2 the mode (2,1) when a > b), and says: for |p-2| < delta' the second eigenfunction is unique up to sign and is the reflected first eigenfunction of (0,a/2)x(0,b). All three of Horak's thresholds are > 2 (2.44-2.48, 3.6-3.7, 5.6-6.0), his tables give lambda_2 = lambda_S1 below them, and the loss of uniqueness ("two second eigenfunctions which are mirror images") occurs only beyond p0. His observation that p0 decreases to 2 as a/b -> 1 matches delta' -> 0.

### B3. Accuracy of the paragraph L196-205 of the draft

1. "this is the local part (near p = 2) of a conjecture of Horak [Section 4.3], who observed numerically that the nodal domains of the second eigenfunction are the two half-rectangles for p below a threshold p_0 > 2 depending on the rectangle, and are not for p > p_0". **Accurate** (quotes above). Precision: the numerical observation is for three rectangles and p in [1.1,10]; the general statement is the conjecture. Horak's conjecture is for all p < p0 (including all p < 2); "local part" is the right qualifier. The parenthesis "(We quote [Hor11] from the report of the literature review...)" (L204-205) can now be replaced by a direct citation.
2. "compare [Bob26a], where it is proved that for rectangles close to the square the second eigenfunction is not the reflected one when p > 2 is fixed". **Essentially accurate, three imprecisions (GAP, wording):**
   (a) it holds for p > 2 fixed *and sufficiently close to 2*, and "close to the square" means |a-1| <= sigma(p), depending on p (Lemma 2.8); to exclude also the other reflected eigenfunction one needs Lemma 2.11 (L| < L-);
   (b) "it is proved" overstates: Lemma 2.8 rests on Lemma 2.7, whose strict inequality is obtained from a non-validated quadrature: "We use the SciPy numerical integration routine dblquad to find that [...] 88.0203 and [...] 85.9285. (Although we do not provide validated upper and lower bounds for the obtained values, by the nature of integrands we consider them reliable.)" (l.421-426). I reproduced both numbers independently (Gauss-Legendre, three refinements): 88.02037 and 85.92856 (`check_G.log`, item 5); the difference 2.09 is far above any plausible quadrature error, but it is not an interval-arithmetic proof;
   (c) the sentence of Bobkov on "several branches through a simple eigenvalue" (B1) is not discussed.
3. "There is no contradiction: the delta of Theorem `thm:cond` tends to 0 when the gap lambda_3 - lambda_2 does." **True as a consequence, but not something the draft proves**: the draft's delta is non-quantitative (compactness); that it must tend to 0 as a -> 1 is forced by Bobkov's Lemma 2.8 (argument in B1). Suggested wording: "there is no contradiction: in [Bob26a] p is fixed and the rectangle tends to the square, here the rectangle is fixed and p tends to 2; in fact Lemma 2.8 of [Bob26a] shows that delta'(a) -> 0 as a -> 1".
4. Bibliography entry "to appear in Algebra i Analiz" (L1342): not verifiable from the text file (it does not say so).

**Related inaccuracy outside the assigned items (final Remark, L1312-1314), reported because it bears on point 3.** "Heuristically one expects delta(Lambda) ~ min (lambda_{k+1}-lambda_k)/Lambda, the value of |p-2| at which the lines lambda_k + (p-2)G(e_k) start to cross." The scaling with the gap is plausible, but the explanation is wrong: for R_a with a -> 1 the first-order lines of the modes (2,1) and (1,2) cross at t = -(lambda_3-lambda_2)/(G(e_3)-G(e_2)), which I computed to be -0.412, -0.400, -0.396, -0.393, -0.393 for a = 1.3, 1.1, 1.05, 1.01, 1.001 (`check_line_crossing.log`): it does not tend to 0 (G(e_3)-G(e_2) vanishes at the same rate as the gap), and the crossing is on the side p < 2, whereas Bobkov's Lemma 2.8 forces delta'(a) -> 0 on the side p > 2. The relevant mechanism is the loss of stability of the reflected branch (second variation), not a crossing of first-order lines; see B5.

### B4. First-order sanity check of the Corollary (G under normalisation and reflection)

- **Homogeneity (own computation).** For c != 0: int|c grad u|^2 ln|c grad u| = c^2 int|grad u|^2 ln|grad u| + c^2 ln|c| int|grad u|^2, and R_2(cu) int (cu)^2 ln|cu| = c^2 R_2(u) int u^2 ln|u| + c^2 ln|c| R_2(u) int u^2. Since R_2(u) int u^2 = int|grad u|^2 by definition, the ln|c| terms cancel for every u, and after dividing by c^2 int u^2: **G(cu) = G(u)**. So G is homogeneous of degree 0 and the normalisation ("each normalised in L^2 of its own domain") is irrelevant. The correct normalisation-invariant statement is: G_Q(Phi) = G_{Q'}(phi) whenever Phi is the odd reflection to Q of a function phi on the cell Q' (any multiples).
- **Reflection.** |Phi| and |grad Phi| are invariant under the reflections, so each of the three integrals over Q is i_1 i_2 times the same integral over Q'; the factor cancels in the quotient and R_2 is unchanged. Hence G_Q(e_k) = G_{Q'}(e_k restricted to Q') = G_{Q'}(first eigenfunction of Q').
- **Slope computed in Q' vs in Q.** d/dp lambda_1(p;Q') at p = 2 equals int_{Q'}|grad phi|^2 ln|grad phi| - lambda_1 int_{Q'} phi^2 ln|phi| with ||phi||_{L^2(Q')} = 1 (Barbatis-Lamberti; Bobkov Lemma 2.4, formula (2.8) at p = 2) = G_{Q'}(phi) = G_Q(e_k), which is the slope of lambda_k(p;Q) given by the draft's expansion. **Consistent, exactly.** Bobkov does the same conversion himself (l.405-412: the derivative of lambda_1(p;R_{1/2}) written as (1/2) x integrals over R_1).
- The only way to get a mismatch is to use the non-quotient formula (2.8) with the wrong normalisation: the numerator N(u) = int|grad u|^2 ln|grad u| - lambda int u^2 ln|u| is 2-homogeneous on eigenfunctions, N_{Q'}(e_k|Q') = N_Q(e_k)/(i_1 i_2) when ||e_k||_{L^2(Q)} = 1, and renormalising in L^2(Q') multiplies by i_1 i_2. No inconsistency.
- **Numerical confirmation** (`check_G.py`, `check_G.log`): G_Q(e_k) = G_Q(7.3 e_k) = G_{Q'}(e_1') to 1e-13 for the modes (2,1), (1,2), (3,2) of (0,1.3)x(0,1) and (3,1) of (0,sqrt(8/3))x(0,1); the scaling law G_{tQ}(u(./t)) = t^{-2}(G_Q(u) - R_2(u) ln t) to 1e-10; a non-tautological test in 1D: lambda_1(p;(0,1)) = (p-1) pi_p^p with pi_p = 2pi/(p sin(pi/p)) has derivative pi^2 ln pi = 11.298031 at p = 2 (by hand: d ln lambda/dp = 1 + ln pi + 2(-1/2) = ln pi), and G(sin(pi x)) = 11.298031 by quadrature; and Bobkov's two values are reproduced.

### B5. Heuristic cross-check with Horak's thresholds (not rigorous, not needed for the proofs)

Two-mode Galerkin model on (0,2)x(0,b): F_p(theta) = R_p(cos(theta) e_(2,1) + sin(theta) e_(1,2)). By the symmetry x_1 -> 2-x_1, F_p is even, so theta = 0 (the reflected mode) is critical for every p; F_2''(0) = 2(lambda_3-lambda_2) > 0. First zero p* of p -> F_p''(0) (`check_horak_heuristic.py`):

| b | gap lambda_3-lambda_2 | p* (two-mode model) | Horak's observed p0 |
|---|---|---|---|
| 1.99 | 0.0746 | 2.038 | - |
| 1.97 | 0.2272 | 2.118 | - |
| 1.95 | 0.3845 | 2.206 | - |
| 1.90 | 0.7997 | 2.459 | 2.44 - 2.48 |
| 1.75 | 2.2660 | 3.637 | 3.6 - 3.7 |
| 1.60 | 4.1637 | 5.743 | 5.6 - 6.0 |

For p < 2 (p = 1.3 ... 2) F_p''(0) stays positive for b = 1.99, 1.9, 1.75 (`check_horak_pless2.log`). The agreement with Horak is closer than such a crude model deserves and should not be over-interpreted, but the picture is exactly the one required for compatibility: for every non-square rectangle the reflected second eigenfunction is stable on an interval around p = 2, the interval shrinks linearly with the gap (p* - 2 is about 0.51 x gap near the square in this normalisation), and the instability is on the side p > 2. This supports "delta' -> 0 like the gap" and contradicts the "crossing of first-order lines" explanation of L1312-1314.

---

## Overall verdict

**Part A.** I found no error. Every displayed estimate in Section 2, in the proof of Theorem `thm:weak`, in Lemma `lem:NNq` and in the proof of Theorem `thm:cond` was recomputed and holds, for both signs of p-2; the specific worries (legitimacy of (eq:lin) for p<2, 0 < E_n < infinity, compactness exponents, boundedness of mu_n, the limit identity, beta = 0, Step 6) are all fine. Assuming (S), (N), (T1), (T2), Theorem `thm:cond` is proved, and the Corollary follows from Theorems `thm:cond` and `thm:plane`.

**Part B.** Nothing proved in Bobkov (v2) and nothing observed by Horak contradicts the claims; the quantifier orders are opposite (Bobkov: p fixed, a -> 1; draft: a fixed, p -> 2) and the first-order slopes agree exactly (G is 0-homogeneous and reflection-invariant). The paragraph L196-205 needs rewording in four places (item 6 below).

**List of GAPs (no ERRORs):**
1. L268-269, Lemma `lem:h`(a): the justification "because |t| <= 1/2 on the part |xi| <= 1" is false on p in [3/2,3] (t up to 1) and the majorant used is unbounded as t -> 1. Fix: |e^x-1-x| <= (1/2)x^2 max{1,e^x}, or restrict to |t| <= 1/2. Statement true.
2. L321 and L332-334, Proposition `prop:struct`: lower bounds ||u||_2 >= c, ||v||_2 >= c are used but not stated. Trivial.
3. L412: "by Holder's inequality" does not give the lower bound of int|u|^s when p > 2 (s < p); use ||u||_inf <= M_0. Trivial.
4. L416-420: unstated constants in the Jensen step (||grad e_k||_inf <= M_0, omega(cd) <= C omega(d)). Trivial. Also L1200: "lambda_N(p) < Lambda" needs (T2), not only the g_N/2 bound. Trivial.
5. L556-559 (Remark `rem:kappa`) vs L1264-1270 (Step 3): "any q > max{2,n/2}" is correct only if Step 3 is run with s = 2 when p < 2 (and s near 2n/(n+2) when p > 2); with the single s < 2 of the text one needs e.g. q > 3 for n = 2. One sentence to add.
6. L196-205 (literature paragraph): (a) "it is proved" in [Bob26a] depends on a non-validated quadrature (reproduced here: 88.0204 vs 85.9286); (b) "when p > 2 is fixed" should read "p > 2 fixed, sufficiently close to 2, and |a-1| <= sigma(p)"; (c) Bobkov's sentence "a simple eigenvalue of the Laplacian can be a common point for several branches" must be addressed explicitly (compatible, but only because the branches coincide on |p-2| < delta'(a)); (d) "delta tends to 0 when the gap does" is forced by Bobkov's Lemma 2.8, not proved in the draft.
7. (Outside the assigned items) L1312-1314: the heuristic "the value of |p-2| at which the lines lambda_k + (p-2)G(e_k) start to cross" is wrong as an explanation: near the square the first-order lines cross at t about -0.39, independently of the gap and on the side p < 2.

**Weakest point.** Within what I refereed there is no weak step: the conditional argument is robust and uses (N') only for finitely many moderate exponents. The weakest point of the *overall* claim is therefore not in the refereed part: everything unconditional (Theorem `thm:plane`, the Corollary, the comparison with Bobkov and Horak) depends on the proof of (N) in the plane (Section 5, L675-1141: the uniform-in-p C^{1,beta} estimate (T3), the improvement-of-flatness iteration and the local Damascelli-Sciunzi lemma), which was **not** refereed here and is by far the most delicate part of the draft, and on the uniformity in p of (T1)-(T2) taken from [FBS]. Within the refereed part, the weakest item is expository: the literature paragraph (GAP 6), in particular the unaddressed tension with Bobkov's "several branches" sentence.

## Files

- `/tmp/claude-0/s/479549381670/scratchpad/verif/check_G.py`, `/tmp/claude-0/s/479549381670/scratchpad/verif/check_G.log`: homogeneity, reflection, scaling of G; 1D exact test; Bobkov's two numbers.
- `/tmp/claude-0/s/479549381670/scratchpad/verif/check_lemmas.py`, `/tmp/claude-0/s/479549381670/scratchpad/verif/check_lemmas.log`: spot checks of Lemma `lem:h`, the concavity used in (eq:theta), (eq:A), Lemma `lem:NNq`.
- `/tmp/claude-0/s/479549381670/scratchpad/verif/check_horak_heuristic.py`, `/tmp/claude-0/s/479549381670/scratchpad/verif/check_horak_heuristic.log`, `/tmp/claude-0/s/479549381670/scratchpad/verif/check_horak_pless2.log`: two-mode model vs Horak's thresholds.
- `/tmp/claude-0/s/479549381670/scratchpad/verif/check_line_crossing.log`: where the first-order lines cross near the square.
- `/tmp/claude-0/s/479549381670/scratchpad/verif/snapshot/borrador_1405_lines_1816utc.tex`: the version of the draft to which the line numbers refer.
