# Referee report: Section "Proof of (N) in the plane" of `borrador_conjetura_local.tex`

Scope: lines 665-1144 (Lemma `lem:C1`, class `eq:class`/`eq:nondeg`, Lemma `lem:flat`,
Lemma `lem:DS`, Proposition `prop:nodal`, proof of Theorem `thm:plane`, Remark `rem:n3`)
and the paragraph "The part of (N) on |u| is redundant" (lines 632-648, `eq:upart`).
Earlier statements ((N), (S), (T1)-(T3), `eq:close`, `prop:struct`, FBS Lemma 2.1 = `eq:U`)
were taken as given; only their use was checked.

Legend. **OK** = I redid the computation and it is correct. **GAP** = correct but something
is missing or mis-stated; a fix is given. **ERROR** = wrong. "(own)" = verified by my own
computation; "(read)" = only compared with the source text; "(num)" = additionally checked
numerically (scripts `checks.py`, `flat_quasiradial.py` in this directory).

**Bottom line: I found no ERROR. I found five small GAPs (G1-G5 below), all fixable in one
or two lines and none affecting the result. The proof of Theorem `thm:plane` stands, conditional
on the three imported facts (T1), (T3) and FBS Lemma 2.1.**

---

## 0. Lemma `lem:C1` (lines 681-698)

- `|U| <= M_0`, `|f(U)| = lambda |U|^{p-1} <= Lambda' M_0^2` (uses `M_0 >= 1`, `p-1 <= 2`): OK (own),
  **provided `lambda <= Lambda'`**, see G1.
- (T3) on unit discs gives a uniform `C^{1,beta}(R^2)` bound (global Hoelder seminorm from the
  local one plus `2 sup|grad U| / (3/4)^beta` for far points): OK (own).
- Negation: `eta`, `p_n -> 2`, eigenpairs with `||U_n - E_k||_{C^1} > eta`; `k` ranges over a
  finite set, so a subsequence has fixed `k`; Arzela-Ascoli on a period cell; the limit is
  identified by `eq:close` (which needs exactly the hypotheses `|lambda-lambda_k| <= g_k/2`,
  `int u e_k >= 0`; `|alpha - 1| <= C|t|` follows from `prop:struct`(b) and `alpha >= 0`): OK (own).

**G1 (GAP, trivial).** Lines 683-684 and 890-891: the hypothesis is `|lambda-lambda_k| <= g_k/2`,
not `lambda < Lambda`. (T1) and `prop:struct` are stated for `lambda <= Lambda' = Lambda+1`
(line 232). For `k = N` one can have `lambda_N + g_N/2 > Lambda + 1` (when `lambda_{N+1}` is far
above `Lambda` and `lambda_{N-1}` far below `lambda_N`). `lambda <= Lambda'` is used at lines 691,
935, 939, 1031, 1034, 1043, 1046. Fix: add `lambda < Lambda` to the hypotheses of `lem:C1` and
`prop:nodal` (this is all that the proof of the theorem uses, line 1081), or define
`Lambda' = max{Lambda, max_k (lambda_k + g_k/2)} + 1`.

## 1. Class `K_p`, `eq:nondeg`, Lemma `lem:flat` (lines 701-769)

- "Every `H_0` in `S_0` is `|H_0|` times a reflection": `H_0 = [[a,b],[b,-a]]`, `H_0^2 = (a^2+b^2) I`. OK (own).
- `eq:nondeg`: `H_0 - (g_0/2) I` is symmetric with eigenvalues `1 - g_0/2` and `-1 - g_0/2`;
  for `|g_0| <= 1` their absolute values lie in `[1/2, 3/2]`. OK for every traceless symmetric
  `H_0` with `|H_0| = 1` (own; num: 2e5 random samples, singular values in [0.500004, 1.499996]).
- `tr(H_0 - g_0/2 I) = -g_0` in dimension 2: OK (own).
- The class `K_p(eps_0, eps_1)` is well defined (the right-hand side `g` is any `L^infty` function
  with `||g - g_0|| <= eps_1`). OK.
- Statement/negation: "for every `eps_0` there are `eps_1, delta_1`" negated with
  `eps_1 = delta_1 = 1/n` gives `p_n -> 2` and triples in `K_{p_n}(eps_0, 1/n)` with no admissible
  `H_0'`. Correctly formulated. OK (own).
- Bounds `|grad w_n| <= 3/2 + eps_0 <= 5/2`, `|w_n| <= 5/2` (from `w_n(0) = 0`), `|g_n| <= 2`: OK (own).
- Compactness by (T3) with `M = 5/2`; `C^1(closure B_{3/4})` convergence of a subsequence; limits
  `|H_0| = 1`, `H_0` in `S_0`, `g_0` in `[-1,1]`. OK.
- Passage to the limit: `| |xi|^{p-2} xi - xi | <= C|p-2|` uniformly on `|xi| <= 5/2`
  (`lem:h`(a), or directly: `|xi| | |xi|^t - 1|` is uniformly small, also near `xi = 0`), and
  `grad w_n -> grad w` uniformly, so `|grad w_n|^{p_n-2} grad w_n -> grad w` uniformly; `g_n -> g_0`
  uniformly. Hence `-Delta w = g_0` weakly in `B_{3/4}`; `w` is smooth. OK (own).
- `q = w - (1/2) Hy.y`, `Delta q = -g_0 - tr H = 0`. OK (own). `grad q(0) = 0`, `|grad q| <= eps_0`.
- Each `d_i q / eps_0` is harmonic in `B_{3/4}`, bounded by 1, zero at 0, so by the definition of
  `C_2`: rows of `D^2 q(0)` have norm `<= C_2 eps_0`, hence `|D^2 q(0)| <= sqrt2 C_2 eps_0 <= 2 C_2 eps_0`;
  `|grad q(y) - D^2 q(0) y| <= sqrt2 C_2 eps_0 |y|^2 <= 2 C_2 eps_0 rho^2 = eps_0 rho / 8` with
  `rho = 1/(16 C_2)`. `D^2 q(0)` is symmetric with trace `Delta q(0) = 0`, so `H_0^* in S_0`. OK (own).
- Final display (line 765): the last term should read `rho |g_{0,n} - g_0| / 2` (harmless, since
  `rho <= 1`). `|H_0^* - H_{0,n}| <= 2 C_2 eps_0 + o(1) <= C_1 eps_0` for `n` large. OK (own).
- `rho` and `C_1 = 2 C_2 + 1` depend only on the interior estimate for harmonic functions, not
  on `eps_0`: really absolute. `rho <= 1/16 <= 1/4`. OK.
- Non-uniqueness of the limit is irrelevant (the contradiction is reached along the subsequence).

Verdict for `lem:flat`: **OK**, complete as a compactness argument (given (T3)).

## 2. Lemma `lem:DS` (lines 776-873)

Compared with Damascelli-Sciunzi, Remark 2.1, Lemma 2.1, Theorem 2.2 (test function
`G_eps(u_{x_i}) phi / |u_{x_i}|^beta`), Corollary 2.2 and Theorem 2.3 (test function
`phi / (|Du|^{m-1} + eps)^r`): the draft follows their proof with `N = 2`, `gamma = 0`, `r = 1/2`,
and with `f'(u) u_{x_i}` replaced by `d_i g`. (read)

- Linearised equation `eq:linW`: testing with `d_i psi`, `psi in C_c^infty(B_1 \ Z)`, and using
  `d_i(|DW|^{p-2} DW) = |DW|^{p-2} DW_i + (p-2)|DW|^{p-4}(DW.DW_i) DW`; signs correct. OK (own).
- Bounds `D(xi,xi) >= min{1,p-1}|DW|^{p-2}|xi|^2 >= (1/2)...`, `|D(xi,zeta)| <= max{1,p-1}... <= 2...`: OK (own).
- **G2 (GAP, minor: justification/citation).** Lines 791-794: "`W in C^2(B_1 \ Z)` by standard
  regularity (see [DS04, Remark 2.1])". DS's remark concerns `-Delta_m u = f(u)` with `u > 0`,
  `f` locally Lipschitz; here the right-hand side is a Lipschitz function `g(y)`. The claim is
  true: on a compact subset of `B_1 \ Z` the field `A(xi) = |xi|^{p-2} xi` is smooth and uniformly
  elliptic on the range of `DW`, so `W in W^{2,2}_loc` by difference quotients, and `W_i` solves
  `div(DA(DW) DW_i) = -div(g e_i)` with `C^alpha` coefficients and `g in C^{0,1}`, hence
  `W_i in C^{1,alpha}_loc` by the Schauder theory for divergence-form equations. One sentence
  should be added. (Only `W in C^1`, `W_i in W^{1,2}_loc(B_1\Z)` is actually used, and
  "`DW_i = 0` a.e. on `{W_i = 0} \ Z`" holds in that generality by Stampacchia.)
- Step 1. `kappa_eps in [0,1]`, `G_eps' >= kappa_eps` (2 >= kappa on `[eps,2eps]`, equality
  beyond), `chi_eps >= (1-beta) kappa_eps`; `psi` is supported in the compact set
  `{|W_i| >= eps} cap supp phi` of `B_1 \ Z`, Lipschitz there: admissible. Formula for `grad psi`
  (uses `G_eps(s) sgn(s)/|s| = kappa_eps`): OK. First line of the display: OK
  (`int |d_i g||W_i|^{1-beta} phi^2 <= M_1 M^{1-beta} pi (7/8)^2 <= pi M_1 M`). Cauchy-Schwarz with
  `kappa <= 1`, `|W_i|^{2-beta} <= |DW|^{2-beta}`, `|DW|^{p-beta} <= M^3`: OK. `I_eps` is finite, so
  absorbing is legitimate; `I_eps <= C(M,M_1)/(1-beta)^2`: OK. Fatou; `|W_i|^{-beta} >= |DW|^{-beta}`;
  sum over `i`. `eq:hess`: OK (own). Sharpness check: for the one-dimensional solution
  `W = -c|y_1|^{p/(p-1)}` of `-Delta_p W = 1` the integrand of `eq:hess` is
  `|y_1|^{(p-beta)/(p-1) - 2}`, integrable iff `beta < 1`, consistent. (own)
- Step 2. `|Dh| <= (p-1)|DW|^{p-2}|D^2W| <= 2|DW|^{p-2}|D^2W|`. `p < 2`: `2(p-2) = p-2-beta` with
  `beta = 2-p in (0,1/2]`, so `(1-beta)^{-2} <= 4`. `p >= 2`: `|DW|^{2(p-2)} <= M^{p-2}|DW|^{p-2} <= M|DW|^{p-2}`,
  `beta = 0`. Truncations `(h-eps)_+` vanish near `Z`, are Lipschitz on `closure B_{3/4}`, bounded
  in `W^{1,2}(B_{3/4})`, converge uniformly: `h in W^{1,2}(B_{3/4})`, `Dh = 0` a.e. on `Z = {h=0}`. OK (own).
- Step 3. `psi = phi_1^2 (h+eps)^{-1/2}` is bounded and in `W^{1,2}_0(B_{3/4})` (composition of
  `h in W^{1,2} cap L^infty`, `h >= 0`, with a Lipschitz function); admissible because
  `|DW|^{p-1}` and `g` are bounded. The three lines of the display: OK
  (`h/(h+eps)^{1/2} <= h^{1/2}`, `h/(h+eps)^{3/2} <= (h+eps)^{-1/2}`, Cauchy-Schwarz). Exponent
  bookkeeping: `h^{-1/2}|Dh|^2 <= 4|DW|^{2(p-2)-(p-1)/2}|D^2W|^2` and
  `2(p-2) - (p-1)/2 = p - 2 - (3-p)/2`, i.e. `beta = (3-p)/2 in [0,3/4]` on `[3/2,3]`, so
  `(1-beta)^{-2} <= 16`: OK (own, num). `X_eps <= C(M,M_1,g_min)`; Fatou gives
  `int_{B_{1/2}} |DW|^{-(p-1)/2} <= C` and `|Z cap B_{1/2}| = 0`. Last line:
  `0 <= (p-1)/2 - 1/4 <= 3/4` on `[3/2,3]` and `M >= 1`: OK.
- Dependence of the constant: only `M, M_1, g_min` and the cut-offs; `p` enters only through
  `p in [3/2,3]`. Both signs of `p-2` are covered. OK.
- Explicit examples (radial and one-dimensional solutions with `g = 1`) are consistent with the
  statement (num).

Verdict for `lem:DS`: **OK** modulo G2.

## 3. Proposition `prop:nodal` (lines 876-1061)

- Lattice `N` and `eq:Enear`: zeros of `E` with `grad E = 0` are exactly the points where both sine
  factors vanish; `|c^*| = (2/sqrt(a_1a_2)) (i_1 pi/a_1)(i_2 pi/a_2) = 2 pi^2 i_1 i_2/(a_1a_2)^{3/2}`. OK (own).
- Step 0: `delta = ln(8/7)/ln(1/rho) <= ln(8/7)/ln 16 = 0.0482 < 1/10`; `rho^delta = 7/8`. OK (own, num).
  `eps_1 <= 1/8` may be assumed (the class decreases with `eps_1`). OK.
- Step 1 (degree): on `|z| = s = 4 eta/c_*`, `|grad E| >= c_* s - C_E s^3 >= c_* s/2 = 2 eta > eta >= |grad U - grad E|`;
  also `|grad E - c^*(z_2,z_1)| <= c_* s/2 < c_* s`, so the degree is that of `z -> c^*(z_2,z_1)`,
  `sign det = -1`. A zero `x_c` of `grad U` exists in `B_s(x^*)`; `|b| <= C_E s^2 + eta <= C eta`. OK (own).
  `x_c` need not be unique; the proof does not need it.
- Step 2, `eq:scal`: `grad u_{r,a}(y) = grad U(x_c+ry)/(ra)`, hence
  `Delta_p u_{r,a}(y) = (ra)^{-(p-1)} r (Delta_p U)(x_c+ry) = r^{-t} a^{1-p} (Delta_p U)`. OK.
  `u_{rho r, tau a}(y) = u_{r,a}(rho y)/(rho^2 tau)`; `gamma_{rho r,tau a} = rho^{-t} tau^{1-p} gamma_{r,a} = (rho tau)^{-t} tau^{-1} gamma_{r,a}`. OK
  (own; num on an explicit radial solution for p = 1.8 and 2.3).
- Claim A, `p >= 2`: `|f(U)-f(b)| <= lambda (p-1) M_0^{p-2} |U-b| <= 4 Lambda' M_0 a r^2`;
  `|g-gamma| <= 4 Lambda' M_0 r^{2-t} a^{-t} <= C r^{2-t-delta t}` using `a >= c_* r^delta`;
  `2 - t - delta t >= 1.72` for `t <= 1/4`. OK (own).
  Claim A, `p < 2`: the inequality `||s|^{p-2}s - |s'|^{p-2}s'| <= 2|s-s'|^{p-1}` holds (sharp constant
  `2^{2-p}`; num: max ratio 1.4141 on 4e5 samples); `|g-gamma| <= 4 Lambda' r^{|t| + 2(p-1)} = 4 Lambda' r^p`,
  independent of `a`. No Lipschitz property of `f` at 0 is used. OK (own).
  `C_3` does not depend on `r_0` (only `r <= r_0 <= 1`). OK.
- Claim B: `|grad U(x_c+r_0 y) - c^* r_0 (y_2,y_1)| <= eta + C_E (2 r_0)^3 + c_* s = 5 eta + 8 C_E r_0^3`. OK.
  `|gamma_{r_0,c_*}| <= C(r_0) eta^{p-1} <= C(r_0) eta^{1/2}`. OK. Membership in `K_p(eps_0,eps_1)` for
  `eta` small depending on `r_0`; Claim A applies with `a = c_*` (since `r_0 <= 1`). OK (own).
- Step 3 (induction). `|H_0' - H_0^{(j)}| <= C_1 eps_0 <= 1/8`, so `tau in [7/8, 9/8]`. Rescaling the
  conclusion of `lem:flat`: `sup_{B_1}|grad u_{j+1} - (H_0'/tau - gamma_j/(2 tau)) y| <= eps_0/(4 tau) <= 2 eps_0/7`. OK.
  Mismatch `|gamma_{j+1} - gamma_j/tau| = tau^{-1}|gamma_j| |(rho tau)^{-t} - 1| <= C_rho |t|`: handled;
  total flatness `<= 2 eps_0/7 + C_rho|t|/2 <= 11 eps_0/14 < eps_0`. OK (own).
  Order of deductions is non-circular: third condition of `eq:class` (no smallness of
  `gamma_{j+1}` needed) -> if `|gamma_{j+1}| <= 1`, then `|grad u_{j+1}| <= 3/2 + eps_0 <= 2` -> Claim A
  -> second condition. The right-hand side condition is re-proved at each scale by Claim A and
  not by rescaling (rescaling alone would lose a factor up to 8/7 per step): correct. OK.
  `eq:aj`: `(7/8)^j = (r_j/r_0)^delta`, `(9/8)^j <= (8/7)^j = (r_j/r_0)^{-delta}`; since `r_0 <= 1`
  this implies the hypothesis `c_* r_j^delta <= a_j <= c_* r_j^{-delta}` of Claim A. OK (own).
  The matrices `H_0^{(j)}` may rotate without control and `a_j` may drift geometrically; nothing in
  the argument needs them to converge. OK.
- Step 4: `|grad u_j(y)| >= |y|/2 - eps_0 >= rho/4` on `rho <= |y| <= 1`;
  `|grad U| >= (rho/4) r_j a_j >= (rho c_*/4) r_j^{1+delta} >= c|x-x_c|^{1+delta}`;
  `int sigma^{1-(1+delta)/4} d sigma < infty`. OK (own).
- Step 5: `|gamma_J| = tau (rho tau)^t |gamma_{J+1}| > (7/8)(rho tau)^t >= 3/4` for `|t|` small
  depending on `rho` (for `t < 0`, `(rho tau)^t >= 1`; for `t > 0` need `(7 rho/8)^t >= 6/7`). OK (own).
  `p > 2`: `|b| >= a (3 r^t/(4 Lambda'))^{1/(p-1)} >= (3/(4 Lambda')) a r^{1/2}` (uses `Lambda' >= 1`,
  `1/(p-1) <= 1`, `t/(p-1) <= 1/2`), and `4 r^{3/2} <= 3/(4 Lambda')` by `eq:r0`. OK.
  `p < 2`: `r^{|t|} <= 1` gives `(|b|/a)^{p-1} >= 3/(4 Lambda')`, `1/(p-1) <= 4/3 <= 2`, and
  `4 r^2 <= (3/(4 Lambda'))^2` by `eq:r0`. OK. Hence `eq:bhalf`. OK (own).
  `g = sgn(b) g_{r,a} >= |gamma_J| - eps_1 >= 5/8`. OK.
  `|grad g| <= 2 r^{2-t} a^{2-p} |f'(U)|`: OK. `p >= 2`: `<= C r^{3/2}`. `p < 2`: `|U| >= |b|/2` by
  `eq:bhalf`, so `g` is `C^1` with `|grad g| <= 2 Lambda' r^{2+|t|} (2a/|b|)^{|t|} <= C`
  (as `a/|b| <= (4 Lambda'/3)^2`). OK (own). This is exactly where the non-Lipschitz character of
  `f` at 0 for `p < 2` is neutralised.
  `lem:DS` with `M = 2`, `g_min = 5/8`: hypotheses satisfied. Change of variables:
  `dx = r^2 dy`, `|grad U| = ra |grad W|`: factor `r^2 (ra)^{-1/4} = r^{7/4} a^{-1/4} <= C r^{7/4 - delta/4}`. OK.
  `B_{r_{J+1}} subset B_{r/2}` since `rho <= 1/2`: the annuli of Step 4 and the disc of Step 5 cover `B_{r_0}(x_c)`. OK.
- Order of the constants: `rho, C_1` (absolute) -> `eps_0, delta` -> `eps_1, delta_1` (`lem:flat`)
  -> `C_3` (Claim A; depends on `Q, Lambda`, not on `r_0`) -> `r_0` (Claim B, `eq:r0`) -> `eta`
  (Step 1, Claim B, `s <= r_0/2`) -> `delta_2 = min{delta_eta, delta_1, 1/4, eps_0/C_rho, ...}`.
  Non-circular. OK.

Verdict for `prop:nodal`: **OK** modulo G1.

## 4. Proof of Theorem `thm:plane` (lines 1063-1108) and `eq:upart` (lines 632-648)

- `V_1`: on the compact set `P \ union B_{r_0/2}(x^*)` the zeros of `E` are regular, so `c_0, c_2`
  exist by compactness (after `r_0` has been fixed). OK. `V_2`, `d`, finite cover. OK.
- **G3 (GAP, cosmetic).** Line 1095-1098: `V_1` removes the discs around *all* `x^* in N`, but the
  third bullet only treats `x^* in N cap P`. A point of `P` lying in `B_{r_0/2}(x^*)` with
  `x^*` outside `P` would be uncovered unless `r_0/2 <= min_i a_i/i_i`. Fix: apply
  `prop:nodal` to the finitely many `x^*` with `B_{r_0/2}(x^*) cap P` nonempty (the proposition
  holds for every `x^* in N`), or just cover `closure Q` instead of `P`.
- Reduction to one `k` with `|lambda - lambda_k| <= C|t| <= g_k/2`, `lambda >= lambda_1/2`,
  sign normalisation ((N) is invariant under `u -> -u`): OK.
- On `V_1`: `|grad U| >= 2c_2 - eta >= c_2`. OK.
- On `B_{2d}(z_l)`: `|U| >= c_0`, constant sign. `W(y) = sgn U(z_l + 2dy)`:
  `-Delta_p W = (2d)^p |f(U)|` (own), `g >= (2d)^p lambda c_0^{p-1} >= (2d)^3 (lambda_1/2) c_0^2`
  (uses `2d <= 1`, `c_0 <= 1`), `|grad W| <= 2d M <= M_0`, `|grad g| = (2d)^{p+1}|f'(U)||grad U| <= 2 Lambda' max{M_0, c_0^{-1}} M_0`
  (for `p < 2`: `|U|^{p-2} <= c_0^{-1}`; for `p >= 2`: `<= M_0`). `g` is `C^1` because `U` does not vanish.
  Change of variables factor `(2d)^{2+1/4}`. OK (own).
- Hoelder step. `eq:upart`: the test function `u (u^2+eps^2)^{-beta/2}` is Lipschitz and vanishes
  on the boundary; `grad psi` as stated; `(1-beta) int |Du|^p (u^2+eps^2)^{-beta/2} <= lambda int |u|^{p-beta}`;
  monotone convergence. OK for both signs of `p-2` (own). With `theta = 1/(4p+1)`,
  `beta = (4p+1)/20 in [7/20, 13/20]`: `p theta/(1-theta) = 1/4`, `beta theta = 1/20`. OK (own, num).
  The identity `|u|^{-beta theta} = (|Du|^p |u|^{-beta})^theta |Du|^{-p theta}` is used a.e., which is
  legitimate because `Du != 0` a.e. (just proved). `|Du|^{-1/20} <= 1 + |Du|^{-1/4}`. OK.
- **G4 (GAP, cosmetic).** (N) is stated for `|p-2| < delta_0`, which includes `p = 2`; the proof
  takes `0 < |p-2|`. For `p = 2` the normalised eigenfunctions with `lambda < Lambda` are
  `+-e_k` and the bound is the elementary one of line 578-583. One sentence.
- Does (N) follow as stated (all normalised eigenpairs with `lambda < Lambda`, both signs of
  `p-2`, the `|u|` part for `p < 2`)? Yes.

Verdict: **OK** modulo G3, G4.

## 5. Properties failing for `p < 2` or `p > 2`

Checked every use of `f`:
- line 691 (`lem:C1`): only `|f(U)|` bounded. OK.
- Claim A: Hoelder inequality for `p < 2`, mean value for `p >= 2`. OK.
- Step 5 and the second bullet of the theorem: `f` is differentiated only where `|U| >= |b|/2 > 0`,
  respectively `|U| >= c_0`. OK.
- `lem:flat`: `g` only bounded. OK.
- `lem:DS`: degenerate (`p > 2`) and singular (`p < 2`) weights are handled by test functions
  supported away from `Z` and by the choice of `beta` in Step 2; the ellipticity constants
  `min{1,p-1} >= 1/2`, `max{1,p-1} <= 2` are uniform. OK.
- `eq:upart`: valid for every `p in [3/2,3]`.
I found no silent use of a property that fails on one side of `p = 2`.

## 6. Tool (T3) versus Lieberman 1991, Theorem 1.7

What the theorem says (read from the PDF, pp. 313, 315, 317, 320; I did not check its proof):
`g` is a `C^1` function with `delta <= t g'(t)/g(t) <= g_0` (`(1.1)'`, `delta > 0`); the operator is
`Qu = div A(x,u,Du) + B(x,u,Du)` with, for `a^{ij} = dA^i/dp_j`,
(1.10a) `a^{ij} xi_i xi_j >= (g(|p|)/|p|) |xi|^2`, (1.10b) `|a^{ij}| <= Lambda g(|p|)/|p|`,
(1.10c) `|A(x,z,p) - A(y,w,p)| <= Lambda_1 (1+g(|p|)) (|x-y|^alpha + |z-w|^alpha)`,
(1.10d) `|B| <= Lambda_1 (1 + g(|p|)|p|)`. Conclusion: every `W^{1,G}` solution with `|u| <= M_0`
is `C^{1,beta}`, `beta = beta(alpha, Lambda, delta, g_0, n)`, and
`|u|_{1+beta; Omega'} <= C(alpha, Lambda, delta, g_0, n, Lambda_1, g(1), dist(Omega', bdry Omega), M_0)`.

Application to `-Delta_p w = g(x)`, `p in [3/2,3]` (own): take the same normalisation for all `p`,
`g_L(t) = (1/2) t^{p-1}`. Then `t g_L'/g_L = p-1 in [1/2, 2]` (`delta = 1/2`, `g_0 = 2`);
`a^{ij}` has eigenvalues `|P|^{p-2}` and `(p-1)|P|^{p-2}`, so (1.10a) holds and (1.10b) holds with
`Lambda = 4`; (1.10c) is void; (1.10d) holds with `Lambda_1 = M`; `g_L(1) = 1/2`; `M_0 = M`;
`dist = 1/4`. Every parameter in the list is independent of `p`, so `beta` and `C_M` are uniform on
`[3/2,3]`, and `beta` does not depend on `M`, as (T3) asserts. A merely bounded measurable
right-hand side is allowed by (1.10d).

Verdict: **(T3) is a fair reading; the uniformity in `p` is justified by the statement of the
theorem.**

**G5 (GAP, expository).** Lines 226-229 justify the uniformity by "as recalled there [in FBS]".
It would be safer to write the three lines above (the common structure function
`(1/2)t^{p-1}`, `delta = 1/2`, `g_0 = 2`, `Lambda = 4`, `g(1) = 1/2`), because with the natural
choice `g_L(t) = min{1,p-1} t^{p-1}` the parameter `g_L(1)` varies with `p` and one would need to
know how the constant depends on it.

## 7. Attempts at a counterexample / overlooked scenarios

- **Several critical points near `x^*`.** Step 4 shows that all of them lie in `B_{r_{J+1}}(x_c)`;
  inside `B_{r_J/2}(x_c)` `lem:DS` does not care how many there are or whether they form a curve.
  No problem.
- **`x_c` far from `x^*` at small scales.** All scales are centred at `x_c`; `x^*` enters only at
  scale `r_0` through Claim B, where `|x_c - x^*| < s = 4 eta/c_* << eps_0 r_0`. No problem.
- **`b = 0`** (both signs of `p-2`): `gamma_j = 0` for all `j`, `J = infty`, Step 4 alone. For
  `p < 2` Claim A bounds `g_{r,a}` itself by `4 Lambda' r^p`. No problem.
- **`gamma` changing sign.** `gamma_j` has the sign of `b` for all `j`. Cannot happen.
- **`J = 0`.** Step 5 with `r = r_0`, `a = c_*` is formally covered (and in fact excluded for small
  `eta` by Claim B, `|gamma_0| <= C(r_0) eta^{1/2}`). No problem.
- **`J = infty` with `b != 0`** (if `a_j` grows, `gamma_j` could in principle stay below 1): the
  conclusion of Step 4 is then still valid; no claim that `J < infty` when `b != 0` is made or needed.
- **Hessian rotating / amplitude drifting.** Only `|H_0^{(j)}| = 1`, tracelessness and the two-sided
  bound `eq:aj` are used. The drift is real: for the exact quasi-radial `p`-harmonic functions
  `r^k f(theta)` vanishing on two perpendicular lines I computed `k(p)` by shooting (num):
  `k - 2 ~ -0.5 (p-2)` (`k = 2.0548` at `p = 1.9`, `k = 1.9540` at `p = 2.1`), so `a(r) ~ r^{k-2}`
  does not converge, and the flatness of these profiles on `B_1` does not improve from scale to
  scale (it is a fixed number `~ 0.2|p-2|`). The scheme (flatness kept at `eps_0`, not improved;
  `tau = rho^{k-2}` must lie in `[7/8, 9/8]`) is exactly compatible with this, and it also shows
  why `delta_2` must be small: with `rho = 1/16`, `tau` leaves `[7/8,9/8]` already for
  `|p-2| ~ 0.1`. Consistent, not a counterexample.
- **Non-uniqueness in the compactness argument.** Irrelevant (see item 1).
- **`k = 1`.** `N` is the lattice of the corners; `E > 0` in `Q`; the interior maximum is in `V_2`
  (handled by `lem:DS`), the sides away from the corners are in `V_1`, the corners are handled in
  the reflected picture, where `E ~ c^* z_1 z_2`. The corner is itself a critical point of `U` with
  `b = 0`. No problem.
- **Reflection at corners / feet.** `prop:nodal` works with the extension `U` in the whole plane, so
  boundary points of `Q` are interior points; this relies on FBS Lemma 2.1 (taken as given; the
  folding argument with antisymmetrised test functions confirms it also across corners).
- **Remark `rem:n3`.** (i) OK (`Delta e_k = -lambda_k e_k = 0` on the nodal set gives zero trace).
  (ii) OK: at a corner both partial derivatives vanish; at a foot, `d_nu U` along the side is
  within `eta` of `d_nu E`, which changes sign linearly, so it vanishes within distance
  `~ eta/c_* < s` of the foot, and `d_tau U = 0` on the side. (iii) is a programme, not a claim;
  the description of the nodal critical set for `n >= 3` (at least two sine factors vanish;
  Hessian of rank 2 when exactly two vanish, zero when three or more) is correct.

## Overall verdict

- **Lemma `lem:C1`**: OK (G1).
- **Lemma `lem:flat`**: OK.
- **Lemma `lem:DS`**: OK (G2).
- **Proposition `prop:nodal`**: OK (G1).
- **Proof of Theorem `thm:plane`** and **`eq:upart`**: OK (G3, G4).
- **(T3)**: fair reading of Lieberman's Theorem 1.7; uniformity in `p` justified (G5).
- **Remark `rem:n3`**: OK.

The proof of Theorem `thm:plane` **stands**. I could not break any step, and the scheme is
consistent with the exact self-similar solutions, which are the natural candidates for a
counterexample.

Weakest points, in decreasing order:
1. The whole section rests on the imported facts (T1) (global gradient bound, uniform in `p`),
   (T3) (uniform interior `C^{1,beta}`) and FBS Lemma 2.1 (the reflected function solves the
   equation in the plane, also across corners). (T3) I checked against the statement of
   Lieberman's theorem only, not its proof; (T1) and FBS Lemma 2.1 were not in my remit. Any
   weakness in the uniformity in `p` of (T1)/(T3) would propagate to `lem:C1` and `lem:flat`.
2. `lem:DS`: the `C^2` regularity off the critical set for a right-hand side `g(y)` is quoted from
   a remark stated for `f(u)`, `u > 0` (G2). True, but it is the one regularity claim in the section
   that is not proved or precisely cited.
3. The argument is by compactness: `delta_0` is not effective (acknowledged in `rem:n3`(iv)).

What was verified by my own computation: everything in items 0-5 and 7 (every inequality,
exponent, scaling identity, the order of the constants, admissibility of test functions).
What was only read: the statement of Lieberman's Theorem 1.7 and its structure conditions; the
proofs of Damascelli-Sciunzi (used for comparison of the method only).
