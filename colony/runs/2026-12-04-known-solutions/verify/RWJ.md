# Referee RWJ (lock 1): weights, count, bosonisation, gauge

Run 2026-12-04-known-solutions. Blind: findings/ and work/ not read. Store read directly. Perturbed checks are in
verify/RWJ/{mats,area,cb,rw}/; independent recomputations (mpmath/sympy, scratch only) in /home/claude/scratch/RWJ/.

Gate runs (`flock /tmp/gate-1.lock python -m tp.checkone <id> --store store`): all four derived entities pass
(6/6, 5/5, 9/9, 8/8). Every pin checked against the stored version: all match.

| entity | verdict |
|---|---|
| synthesis.every-array-has-the-matsubara-frequencies-and-the-weight-clause-is-their-real-time-copy | OVERSTATED (framing only; clauses (i) to (iv)(a) correct) + fixes |
| synthesis.area-law-repointed-to-the-noether-charge-entropy | SOUND WITH FIXES ((ii)(a) false as extended to Lambda != 0; counterexample below) |
| synthesis.current-boson-identification-and-partial-wave-lift-on-a-horizon | SOUND WITH FIXES |
| synthesis.regge-wheeler-gauge-reached-uniquely-and-algebraically-for-l-at-least-two | SOUND WITH FIXES (one-liner overclaims (C2)) |
| synthesis.imported-spherical-harmonic-decomposition-of-the-sphere | SOUND |
| synthesis.imported-hodge-decomposition-theorem | SOUND |

---

## 1. Matsubara entity

**Steps checked.** (i) KMS gives n = (1 + e^{beta w})^{-1}; G(tau - beta) = -G(tau); prefactor (1 - e^{-I4 mu beta}) is
0 / 2 for even / odd m; the odd-m integral equals 1/(w - I4 mu) using (1 - n)(1 + e^{-beta w}) = 1. Correct.
(ii) restriction of a KMS state to the flow-invariant one-mode algebra; entropy s(x); bound
2(1 + pi) X(1 + X^2)/(1 - X^2)^2 with X < 1/23 is about 0.36 < 2/5 (true value about 0.3466 = (1/2) ln 2, consistent
with the stored half-integer result); ln 2 > 131/192. Correct. (iii) (a)<=>(b)<=>(c) and the affine
classification: correct. (iv)(a) Z(s) = kappa^{-2s}(2^{2s} - 1)zeta(2s), Z(0) = 0, Z'(0) = 2 ln2 zeta(0) = -ln 2,
D = 2: correct.

**Own recomputation.** Fourier coefficients by direct quadrature (mpmath, 30 digits) for w = 0.3, -1, 0 and
m = -3, -1, 0, 2: residual below 1e-30 against 2/(w - I mu) (odd m) and 0 (even m); m = 1, 3 symbolically (sympy).
The zeta-regularised determinant of {nu_n^2 + w^2}_{n >= 0}, continued by the binomial series in w, equals
2 cosh(pi w) at beta = 2 pi to 20 digits for w = 0.3, 0.45 (and 2 at w = 0).

**Perturbations (all caught).** sign of I4 in the target coefficient (fails check 2); Matsubara set shifted to the
integers (fails check 3); Hurwitz zeta(0, a) = 1/3 - a (fails check 5); product over (n + 3/2) in place of (n + 1/2)
(fails check 6). Weak spots: check 3 is set arithmetic on rationals and computes no KMS quantity; in check 5
`trace_one = 2 * sc(1)...` hard-codes the 2 it is compared with.

**Overclaim (point 1).** Clause (iii) proves an equivalence. It does not turn the weight clause into a definition
in any sense that removes premise content: (Q) v4 is about the s-wave array {psi_k} of the bosonisation bridge, a
fixed physical object, and already records that the clause "is adopted by decision" and "holds exactly when every
weight lies in kappa(Z + 1/2)". Renaming the self-dual array "the counted array" moves the content into the
identification of the horizon's counted modes with that array, which stays a premise. Decision (1) in the note says
the change is wording only, which is right, but the one-liner ("so it is a definition (the self-dual array) and
not a consequence"), technical ("can be written as a definition") and lay ("a choice of which set to count") read
as if the premise were dissolved.
True weaker statement (every level): "the weight clause is equivalent to: every real weight of the array is a
Matsubara frequency of its own KMS state at 2 pi/kappa (the self-dual array). It is not a consequence of the KMS
condition, which every array satisfies. It can be restated as the defining property of the counted array, but the
identification of the horizon's counted modes with that array remains premise content of (Q)."

**Fixes.**
1. One-liner: replace "so it is a definition (the self-dual array) and not a consequence" with "so it can be
   restated as the defining property of the counted array (the self-dual array), an identification that stays
   premise content, and not a consequence of the KMS condition". Same change in technical paragraph 2, the
   Reading ("Stated so, the weight clause is a definition of the counted array" -> "... can be restated as the
   defining property of the counted array; the identification of the horizon's modes with it remains the
   premise"), and lay ("a choice of which set to count" -> "a choice of which set the horizon's counted modes are,
   which the standard theory does not force").
2. (iv)(b) relabel. A clause resting on an unstored, from-memory identity cannot be "proved" in a `proved` entity
   (RUN.md: literature is prior art, never a premise, unless a stored Fact). Either import Euler's product (I
   confirmed it: DLMF 4.36.2, https://dlmf.nist.gov/4.36.E2, cosh z = prod_{n>=1}(1 + 4z^2/((2n-1)^2 pi^2)), which
   with z = pi y is exactly the product used) as a Fact and pin it, or relabel (iv)(b) "computed (brackets at
   y = 1/3, 1/2, 1); the identity for all w is Euler's product (DLMF 4.36.2), not stored".
3. Add the no-multiplicative-anomaly remark to (iv)(b) with its one-line proof: Z_w(s) = sum_{n>=0}(nu_n^2 + w^2)^{-s}
   = sum_j binom(-s, j) w^{2j} Z(s + j) for |w| < nu_0; Z has its only pole at s = 1/2, so Z(s + j) is regular at
   s = 0 for j >= 1, and d/ds at 0 gives Z_w'(0) = Z'(0) - sum_n ln(1 + w^2/nu_n^2); hence D_beta(w) as defined
   equals exp(-Z_w'(0)), the zeta-regularised determinant of the second-order operator, with no anomaly (extend in w
   by analyticity). Numerically confirmed above.
4. (iv)(a) says "for every beta" but the proof sets beta = 2 pi/kappa: write "with kappa := 2 pi/beta" in the proof.
5. Extraction note, "What was already stored": add that (iii)(a)<=>(b) and the affine classification are already in
   the text of (Q) v4 ("Taken alone the sentence holds exactly when every weight lies in kappa(Z + 1/2)") and in
   synthesis.q-splits-maximum-entropy-affine-weights (ii), (iv); what (iii) adds is (c) and the Matsubara wording.
6. The Reading's Wald paragraph duplicates clause (iii) of the area-law entity (filed alongside, which proves the
   same point under named hypotheses); cite it there or shorten. No contradiction between the two.

## 2. Area-law entity

**Steps checked.** (i) local formula: (g^{ac}g^{bd} - g^{ad}g^{bc}) eps_ab eps_cd = -4, density 1/4G; scalar
coupling gives (1/4G)(1 - 8 pi G xi phi^2); Euler term (1/4G) int 2 alpha R2 = 2 pi alpha chi/G. (ii) dS_W/dM =
8 pi G M = 2 pi/kappa; (c) S = lambda A/4G + c'. (iii) kappa_c = 1/(2 u ln 2) from the stored grouping theorem.
(iv) 2 T S_W = M + alpha/(G^2 M). All recomputed by hand; correct. Count "eleven stored results use the integration
step": confirmed (11 entities pin synthesis.quarter-from-temperature).

**Perturbations (all caught).** EH coefficient 1/32 -> 1/16 (fails check 1); Euler factor 2 -> 3 (fails check 2);
letting S_W depend on the arrays per unit u (fails check 4). Weakness: check 4's `grav_data` takes no model input,
so "the gravitational data coincide" is true by construction; the check pins the residues, not the blindness.

**Counterexample to (ii)(a) as extended (point 2 / hidden hypothesis).** (ii)(a) is stated "for every such L"
along "a family of fields with cuts of one topology", and the extraction note applies it to the Clausius tests on
Schwarzschild-de Sitter and Schwarzschild-anti-de Sitter (synthesis.sds-clausius-fixes-area-constant,
synthesis.hawking-page-test-on-schwarzschild-anti-de-sitter). The class allows f, a polynomial of degree >= 2 in the
Ricci map, and the proof's argument that f contributes nothing uses Ricci = 0. On an Einstein field Ricci = Lambda
id != 0. Take L = (R - 2 Lambda)/16 pi G + c R^2. SdS solves it (constant-R trace equation gives R = 4 Lambda), and
the local formula gives S_W = 4 pi F'(R) A = A/4G + 32 pi c Lambda A. So dS_W = (1 + 128 pi G c Lambda) dA/4G, not
dA/4G: the transfer fails for every c != 0.
Fix: in (ii)(a) write "for every L in the class with Lambda = 0, and, on families with Lambda != 0, for every L in
the class with f = 0 (on an Einstein field with Lambda != 0 a monomial of f adds a constant multiple of the area;
f = cR^2 gives (1 + 128 pi G c Lambda) A/4G)". The series' MacDowell-Mansouri action has f = 0, so the SdS/SAdS
dependants still transfer; say so in the note.

**Point 2, spinors.** The Fact's scope is a Lagrangian "built from the metric, the Riemann tensor ... (and matter
fields)", following Iyer-Wald, whose derivation is for tensor fields. For spinors the Noether charge has an extra
term from the spin-connection part of the Lie derivative. The proof covers this only in a remark labelled argued,
but clause (i) puts "minimally coupled spinor" inside the class it calls "proved given (W)".
Fix: "(i) proved given (W) for tensor matter fields; for spinor matter argued (remark in the proof)". Or drop
spinors from the class in the formal statement and keep them in the Reading.

**Point 2, value uses need alpha = 0.** This is stated correctly in (ii)(b), (iii), (iv) and the one-liner. One
wording fix: technical paragraph 2 says "the series' own action, with its Euler term, does not have alpha = 0". The
MacDowell-Mansouri coefficient is -3/(4 Lambda), undefined on the Lambda = 0 family where (ii)(b) is posed. Write
"the series' own action has alpha = -3/(4 Lambda) != 0 at Lambda != 0 and is not defined at Lambda = 0".

## 3. Current-boson entity

**Point 3, Schwinger coefficient.** Recomputed independently: with P = I4 d/du, the filled states e^{I4 k u}, k > 0
(the P < 0 states), and <k|M_f|k'> = f~(k' - k). Then Tr(P_- M_f P_+ M_g) = int_0^inf q f~(-q) g~(q) dq (the fibre
k - k' = q has length q), so the cocycle is int_R q f~(-q) g~(q) dq. Using q g~ = I4 (g')~ and Parseval, this is
(I4/2 pi) int f g'. It matches clause (i), the check's band convention (e_k = e^{-I4 k u}/sqrt(2 pi), sea k < 0) and
the position kernel -(1/4 pi^2)(u - v - I4 0)^{-2} of (ii). The scalar-channel normalisation pi^{-1/2} d_V u (2D
field with L = (1/2)(d u)^2, two-point -(1/4 pi)(...)^{-2}) and the Sugawara T = pi j^2 also check.

**Perturbations (all caught).** sign of I4 n in g' (fails checks 1, 2); left-mover bracket factor 1/4 -> 1/2 (fails
check 5); sea k > 0 in place of k < 0 (fails check 1).

**Point 3, KMS.** The proof's closing line and the parenthesis in (ii) mark the weak-closure step as argued, but the
clause header reads "proved". Fix: header "(ii) (The state of the current; proved, except the KMS sentence, whose
weak-closure step is argued.)".

**Point 3, neutral sector.** Correctly restricted in (vi): the map is between cyclic subspaces generated from the
vacua, so the charged sectors and the charge lattice (the compact zero mode a full bosonisation needs) are outside
it. Suggest adding "(the charged sectors, which a full bosonisation reaches with the compact zero mode, are not in
its domain)" after "neutral sector".

**Point 3, (M) and (SH).** Both are named in (vii), (viii), the one-liner, the technical text and the proof. The lay
text claims light matches "exactly, piece by piece" with no condition. Fix: add "for light, given an assumed form of
its energy flux on the horizon; for matter particles, given that the spinor patterns on the sphere are complete".

**Other fixes.**
1. (iii) sign: normal-ordered against P'_- = P_- + D, the current changes by MINUS Tr(D M_f (x) |eta><eta|) (the
   constant subtracted changes by +Tr(DA), as the proof says). Formal: "it changes by the number -Tr(...)".
2. (v) scope of V. sigma_H and the null vacuum use V over all of R, with translations in V. The exterior's future
   horizon is only V > 0, so V < 0 lies beyond the bifurcation sphere, in the Kruskal extension the proof's labelled
   reading uses. Say which: "datum on the whole generator of the extended horizon, V in R (bifurcation sphere at
   V = 0)", or restrict to V > 0 with half-line algebras and no V-translations in (vi).
3. Hodge, L^2 step: (vii) passes from Warner's smooth decomposition to L^2 by density of smooth tangent fields.
   That step is correct and is in the proof; one phrase in the formal statement ("the smooth fields are dense") would
   make it visible.
4. Extraction note: synthesis.imported-ikeda-taniguchi-spectra-of-the-hodge-laplacian-on-spheres already states, for
   S^n with n >= 2, that the one-form eigenspaces split into exact and coexact parts. Mention it, since the import
   rule asks for a store search first. It is not a duplicate: it gives spectra, not the decomposition theorem.

## 4. Regge-Wheeler entity

**Point 4, recomputation.** All seven even changes, recomputed by hand from the Lie derivative of the diagonal metric
(f, -1/f, -r^2, -r^2 sin^2): dH0 = -(f'/f)b - 2 a_t, dH1 = -f a_r + b_t/f, dH2 = -(f'/f)b + 2 b_r, dj0 = f a - r^2 c_t,
dj1 = -b/f - r^2 c_r, dK = 2b/r, dG = 2c; the phi-phi component is consistent with the same dK, dG. The odd changes
and the four closed forms also check, as do K^RW = K + (2f/r)(j1 + r^2 G_r/2) and the representative's wedge
(1/2) H1 P gamma0 gamma1 (from g^t = gamma0/sqrt f). Correct. (K has no L G term because G multiplies the full
Hessian, Regge-Wheeler's convention; consistent with Martel-Poisson after the trace shift.)

**Perturbations (all caught).** dK coefficient 2 -> 3 (fails check 3); c = -G/3 (fails check 5); sign of b/f in dj1
(fails check 3).

**Point 4, sharpness at L = 0, 2.** Clause (7)'s proof is right but the sharpness wording is loose. At L = 0 and L = 2
the second-kind solutions (Q0 = ln cot(theta/2) type, Q1) have P'' - cot P' != 0, so the trace-free harmonic vanishes
only for P constant (L = 0) and P proportional to cos theta (L = 2). The hypothesis "L not in {0, 2}" of (4), (5) is
sufficient, not necessary; the exact condition is "P'' - cot P' is not identically zero" (P' != 0 then follows).
Fix: in (4), (5) write "Let P'' - cot(theta)P' be not identically zero (by (7): every L other than 0, 2, and every
nonconstant P at L = 0 or non-multiple of cos theta at L = 2)". In the note, change "the trace-free angular harmonic
vanishes identically on a nonzero solution ... exactly at L = 0 and L = 2" to "... exactly for P constant (L = 0) and
P proportional to cos theta (L = 2), the regular harmonics l = 0, 1".

**Overclaim.** One-liner: "so (C2) is proved and J3's spin-2 channel reduction rests on (C1) alone". What is proved is
(C2) channel by channel, and so, given (C1), for every finite sum of channels. For an infinite sum the summed
displacement must converge, which the note itself lists as not settled.
Weaker statement (one-liner and technical): "so, given (C1), (C2) holds channel by channel and for every finite sum
of channels; for the full field it holds given also the convergence of the summed displacement". The Consequence
paragraph should say the same.

**Hidden hypothesis (remark, no fix needed beyond scope).** a = -(j0 + r^2 G_t/2)/f is singular at f = 0. A field
regular on the horizon is in general carried to Regge-Wheeler gauge by a displacement that blows up there. The
statement is scoped to r > 2M, which is correct, but the Consequence's use for the horizon channels of J3 should
say "on r > 2M; the gauge change is not uniform up to the horizon, while the gauge-invariant closed forms of (6) are
what the near-horizon limit can use".

## 5. Import: spherical-harmonic decomposition (Axler, Bourdon, Ramey)

Opened https://sites.math.washington.edu/~morrow/336_12/HFT.pdf (WebFetch, Ch. 5). Confirmed: H_m(S) is defined as
the restrictions of H_m(R^n); Prop. 5.8 gives dim H_m(R^n) = C(n+m-1, n-1) - C(n+m-3, n-1) for m >= 2 (1 and n for
m = 0, 1); Prop. 5.9 gives the orthogonality as stated, with the corollary that H_k(S) is orthogonal to H_m(S);
Thm. 5.12 gives L^2(S) as the direct sum of the H_m(S), proved by closedness, orthogonality and density of the span
(so a Hilbert direct sum). Functions are complex-valued and sigma is normalised (as the note says). n = 3 gives
2l + 1. The real restatement does not strengthen the source.
Verdict SOUND. Optional: add that restriction to S is injective on homogeneous polynomials, so dim H_l(S) =
dim H_l(R^3). This is a one-line step the restatement uses silently.

## 6. Import: Hodge decomposition (Warner)

Opened https://mathweb.ucsd.edu/~lni/math251B/warner1983.pdf (WebFetch, Ch. 6). Confirmed: the standing hypothesis
(p. 220) is "M will be a compact oriented Riemannian manifold of dimension n unless otherwise indicated". 6.8 (p. 223)
states that H^p is finite-dimensional with E^p = Delta(E^p) (+) H^p = d delta(E^p) (+) delta d(E^p) (+) H^p =
d(E^{p-1}) (+) delta(E^{p+1}) (+) H^p, and that Delta w = alpha is solvable iff alpha is orthogonal to H^p. 6.11
(p. 225): each de Rham class has a unique harmonic representative. The OCR of the display is garbled; the reading
matches the stored source_formal. The publisher page was not opened by me; the chapter title and numbering are
consistent with the PDF.
Verdict SOUND. The GA dictionary sentence is flagged as not part of the source, which is right. See 3.4 for the
partial overlap with the stored Ikeda-Taniguchi Fact.

## Duplication and contradiction across the four

- The Matsubara Reading (Wald paragraph) and area-law clause (iii) make the same point; area-law (iii) is the proved
  form. No contradiction.
- Current-boson (i) is the stored Mattis-Lieb/Schwinger Fact plus the stored band central term, carried to the
  continuum generator with I4. Novelty is correctly disclaimed.
- Regge-Wheeler and current-boson both touch J3. They are disjoint: the spin-2 channel reduction versus the
  current-boson identification and the lift. Neither claims the other's part.

## Decisions for Leon arising here

1. Whether to import Euler's product for cosh (DLMF 4.36.2, verified above) so that Matsubara (iv)(b) is proved.
2. Whether (C2) of the linearised-field entity is marked "proved given (C1), channel by channel", with the
   convergence of the summed displacement left open, rather than "proved".
