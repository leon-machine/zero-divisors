# Referee RW (gate lock 1): walls

Blind: findings/ and work/ not read. Read REFEREE.md, colony/BRIEF.md (referee), RUN.md (Imports, How results
are filed, Language rules, Standards), store/conventions.md ("Where the unit stands"; no Dirac unit is involved
in these three entities), the three entities and every pinned premise's formal statement, plus
store/objects/sheaf.tameness (v2).

Gates run (lock 1): `python -m tp.checkone <id> --store store` on all three: 7/7, 6/6, 5/5 pass.
Pins: every pin is at the current store version (order-of-the-central-wall@1, imported-maxwell-stress@2,
imported-equivalence-einstein@3; schwarzschild-degeneration-boundary-tame@6, wall-gram@4,
determinant-identity@3, completion-recovers-the-real-clifford-algebras@2; wall-rung-count@3, lens-space@7,
imported-stiefel@1, three-rungs@2), and every pin has a premise() call in check.py.
My files: verify/RW/rw_einstein_maxwell.py, verify/RW/rw_lens_characters.py (sympy installed under
/home/claude/scratch/RW/py), perturbed checks in verify/RW/{res,kb,rc}_p*/check.py.

---------------------------------------------------------------------------------------------------------------
## 1. synthesis.rotation-gauge-residue-at-a-charged-centre-and-its-relations-with-the-maxwell-stress

Verdict: SOUND WITH FIXES (one lay sentence).

Proof steps checked by hand.
- (ii) torsion-free Omega on the static frame; H_t = f'/(2 sqrt f) = (rN' - 2N)/(2 r^2 sqrt N) with
  rN' - 2N = -2q + 2Mr - (2Lambda/3) r^4: correct.
- (iii) series: N^{-1/2} = q^{-1/2}(1 + Mr/q + O(r^2)), s = (r^2/2 sqrt q)(1 + 2Mr/3q + ...),
  s H_t = -1/2 - (M/3q) r, s H_theta = 1/2 - (M/6q) r: recomputed by hand, correct. Corrections O(r) = O(s^{1/2})
  for M != 0, O(s) for M = 0 (N even in r): correct. B_w = n^{-1} v with n^{-1} = -gamma_1, v spacelike
  (Q(v) = -1/4): B_w^2 = -(n^{-1})^2 Q(v) = -1/4, a simple rotation bivector of magnitude 1/2. Correct.
- (iv) Ricci map of spacelike-normal power laws and the vacuum/trace-free statements: correct.
- (v) uniqueness algebra (kappa != 0 forces S1 != 1, p2 = p3 = -p0 = p, 4p^2 = 2p): correct; (b) sign
  reversals correct; the six coordinate planes are exhausted by the three dual pairs.

Independent recomputation (my own route: metric components, sympy, exact; rw_einstein_maxwell.py):
- RN-type field f = N/r^2 with F_tr = e/r^2, signature (+,-,-,-), G - Lambda g = 8 pi T: residual is
  (q - 4 pi e^2) times nonzero factors on every diagonal entry, so q = 4 pi (e^2) exactly, with energy density
  e^2/(2 r^4) > 0. Confirms clause (i) and its sign (q > 0 is positive energy).
- Power law, spacelike normal, field along the normal: all solutions of the Einstein-Maxwell equations are
  kappa = 0 (vacuum Kasner circle, p = 0) or kappa = 8 pi rho s^2 = 1/4 at p = (-1/2, 1/2, 1/2), and only
  that. Tangential alignment: only kappa = -1/4. Timelike normal (Kasner), field along an axis: only
  kappa = -1/4. Confirms (v)(a),(b) beyond the 17^3 grid.

Perturbations (copies of check.py):
- res_p1: Einstein source scaled to 2q/r^4 -> check_maxwell_stress_is_the_source FAILS.
- res_p2: H_t numerator M -> 2M in the series -> check_weighted_limit FAILS.
- res_p3: sign of kappa flipped in the grid (kappa = rn) -> check_maxwell_relations and
  check_other_alignments FAIL. The check notices all three.

Referee points.
- Exponents (-1/2, 1/2, 1/2) for every M, Lambda and q > 0: yes, proved, stated at every level.
- Uniqueness of the Maxwell-stress solution (sum p = 1/2, sum p^2 = 3/4, 8 pi rho s^2 = 1/4): proved, and its
  scope (exact power-law fields with unit lapse along the spacelike normal, Maxwell field aligned with the
  normal, E and B functions of s) is stated in formal, technical and one-liner.
- Static gauge only: said in formal, technical, one-liner and the note (null gauge explicitly not claimed).
  The lay text does not mention it; acceptable at lay level.
- Not new / duplicates: the exponents and their sums duplicate clause (vi) of the pinned order-of-the-central-
  wall result, and (v)(b) at a timelike normal duplicates synthesis.kasner-wall-matter-maxwell-bounces-stiff-
  moves-residue (iii); both acknowledged in the note and cited "not used". What is new (the Maxwell source,
  q = 4 pi(e^2 + g^2), the residue in the Killing frame and the forcing relations) is correctly separated.
  Transport-absent: stated.
- Fix (lay, overclaim by omission): "there is only one pattern of rates that a radial electric or magnetic
  field can sustain" omits the power-law restriction. Replace with: "among geometries in which every direction
  scales as a fixed power of the distance to the centre, there is only one pattern of rates that a radial
  electric or magnetic field can sustain".
- Optional: (iv)'s "with partial_a . T(a) = 0" is not needed (trace-free alone gives R = 0); harmless.

---------------------------------------------------------------------------------------------------------------
## 2. synthesis.killing-bounded-module-at-a-static-centre-wall-type-and-completion

Verdict: SOUND WITH FIXES (the tameness clause (iii) at a charged centre, and the technical "alike").

Proof steps checked by hand.
- (i) G(dt_S/l, dt_S/l) = |f|/f = eps, G(l dr, l dr) = -eps; l = r N^{-1/2} with dl/dr = (q - Mr +
  (Lambda/3) r^4)/N^{3/2} -> q^{-1/2}; neutral l^2 = r/|N_1|, derivative 1/(2|M|). Correct.
- (ii) a d l component along l dr is a/(l^m c~), bounded iff a = l^m a'; angular forms need the factor r;
  K = A l dr + A dt_S + A mu. Correct.
- (iii) Gram diag(-eps, eps l^2, -1, -1), det -l^2; types (0,3)|(0,4) for eps = +1, (1,2)|(2,2) for eps = -1;
  physical side (1,3) in both. Correct.
- (v) 3x3 block det = -eps s - 2 mu nu beta^2, complement det -eps, so det h = s + 2 eps mu nu beta^2.
  Recomputed by hand: correct. (a) (2,4) on the whole physical side iff eps mu nu > 0; ladder pair
  k = dt_S, k* = n_0/(2nu), k.k* = 1/2, Q(k) = eps s vanishes only on E. (b) (1,5)/(3,3) on E and a shadow wall
  inside. (c) shadow wall at s = -2 eps mu nu, rank five. All correct; consistent with sheaf.wall-gram@4
  ((p+1, q+1) for mu nu > 0) and with sheaf.one-sided-completion-singularity (mu nu < 0 at Schwarzschild).
- (vi) omega^2 = -Q1 Q3 Q4 = eps; Cl(0,3) = H + H (not simple), Cl(1,2) simple. Correct.
- (iv) uniqueness: the determinant argument is right (det A(x0) = 0 forces det G_M = O(l^4)); the check for (iv)
  is only the instance of integer rescalings, which is weak but the proof is complete.

Perturbations: kb_p1 (coupling mu -> 2 mu) -> check_completion and check_realisation FAIL; kb_p2 (good/bad sign
sets of mu nu swapped, i.e. claiming mu nu < 0 completes the charged centre) -> check_completion FAILS.

Referee points.
- The principle is a definition made in the entity: said in formal ("Killing-boundedness is a definition made
  here; that it is the selection principle of the series at static centres is not claimed"), in lay (adoption
  left open) and in the note (decisions 1-3). Nothing implies its adoption.
- Against sheaf.tameness v2 as stored: the Convention requires the counting function s to be "a smooth function
  with Sigma = {s = 0} and ds != 0 on Sigma". The stored blown-up centre E has defining function r (order-of-the-
  central-wall@1, setting), and the entity's own clause (i) shows that at a charged centre l, hence the ring A,
  is smooth in r with dl/dr != 0. So s = l^2 has ds = 0 on E in the smooth structure of A and of the stored E.
  At a neutral centre, s = l^2 is a smooth function of r with nonzero derivative: a genuine defining function
  of the stored E. The two centres are therefore NOT treated alike relative to the stored smooth structure:
  they are alike only in the variable l (ring smooth in l, Gram polynomial in l^2), which is the pattern of the
  stored Schwarzschild reading (ring smooth in u = sqrt r, Gram in r = u^2) and of clause (iv') of the pinned
  premise. At a charged centre s is a defining function only after the collar near E is given the coarser
  smooth structure generated by (l^2, t_S, omega), in which r and l themselves are not smooth (r ~ sqrt(q s)),
  and the frame (l dr, dt_S, mu_1, mu_2) is then an abstract frame (for M != 0, l dr and mu_i are not
  s-smooth covectors), read under the Definition's "vector bundle with a symmetric form" clause.
  The entity does not claim this re-smoothing; its clause (iii) instead says "boundary-tame (Definition
  sheaf.tameness, with its counting convention)" at a charged centre, and the technical text says "one normal
  form, first order in l^2, boundary-tame and tame on the double" for both centres. Together with decision (2)
  of its own note ("brings the charged centre inside the definition"), this shows the charged centre is not a
  tame wall in the stored sense today: it is one under decision (2) (or a re-smoothing of E), not as v2 stands.
  The scope note of v2 (charged centre "outside", counted in r; first order counted in x, "not the wall of the
  neutral results") is not contradicted in substance, but the formal clause (iii) reads as if it were settled.
- Fixes (verbatim where possible):
  (iii) formal, after "counted in $s$,": replace "the degeneration at $E$ is boundary-tame (Definition
  \claimref{sheaf.tameness}, with its counting convention)" by "the determinant criterion of Definition
  \claimref{sheaf.tameness} holds: at a neutral centre $s$ is a defining function of $E$ and the degeneration is
  boundary-tame in the sense of that Definition; at a charged centre $ds = 0$ on $E$ in the smooth structure of
  $\mathcal{A}$ (and of the background radius), and the degeneration is boundary-tame only when the collar is
  given the smooth structure generated by $s$, $t_{\mathrm S}$ and the sphere, in which $r$ and $\ell$ are not
  smooth (the reading of clause (iv') of the Theorem cited above)". Same sentence for the "tame corank-one
  continuation" on s < 0.
  Technical: "one normal form, first order in $\ell^{2}$, boundary-tame and tame on the double" -> "one normal
  form, first order in $\ell^{2}$; boundary-tame and tame on the double at a neutral centre, and at a charged
  centre once the collar is smoothed in $\ell^{2}$, which the stored Definition does not do".
  Lay, second paragraph: "In both cases the wall has the same simple description" -> add "although at the
  charged centre this needs a different way of measuring distance to the wall than the one the series uses
  now".
- Duplication: clause (iii) at a charged centre restates clause (iv') of the pinned premise (same frame
  r dr/sqrt N = l dr, same Gram diag(-1, x, -1, -1)); acknowledged in the note. Clause (v) at eps = +1 is the
  (1,3) case of sheaf.one-sided-completion, re-proved directly; acknowledged. New: the module characterisation
  (ii), uniqueness (iv), the explicit completion with the sign rule, and (vi). No contradiction with entity 1:
  its static frame is the dual of this Killing-adapted coframe; both put the transverse variable spacelike and
  the Killing field timelike at a charged centre.
- Ledger "transport-essential in that sense only" for (v): acceptable.

---------------------------------------------------------------------------------------------------------------
## 3. synthesis.rung-count-on-sides-with-few-positive-directions-is-a-stable-invariant-of-the-dying-line

Verdict: SOUND WITH FIXES (conditional lower bound not named at every level; one unpinned step).

Proof steps checked.
- (S1): E of rank r >= d + 1 with E + R^j trivial is trivial, via a map into V_j(R^{r+j}), (r-1)-connected.
  Correct, a direct use of Fact (i).
- (S2), the extension asked about: the bundle of injective maps P_0 -> E has fibre Inj(R^r, R^m), homotopy
  equivalent to V_r(R^m); two sections (iota_0 and iota_1 phi) are homotopic by the standard skeleton-by-skeleton
  obstruction argument, which needs pi_i V_r(R^m) = 0 for i <= d, i.e. d <= m - r - 1. This is valid as written
  and uses only clause (i) of the Fact (connectivity). It is not an extension of the Fact's content but a
  consequence of it by elementary obstruction theory; the Fact does not need widening. (Clause (ii) of the Fact
  is the special case of a trivial ambient bundle; here the ambient T_k|Sigma is not trivial, so the written
  argument is needed, and it is present.) Range: m - r - 1 = q + k - 1 >= d iff k >= p. Correct.
- (1) sufficiency: h_0 = Gbar|V_1 + h_W, signature (p+k, q+k), restricts to G on T*M|Sigma, P(h_0) ~ P(Gbar) + L
  + R^k ~ P(h_1); join by (F); the stored definition of a k-rung completion asks h|T*M = G only along Sigma, so
  the interpolating family is admissible. Correct. Necessity: stored clause (1). Bounds and "k = s when p <= s and
  d < 2s": correct.
- (2) J(v) rho(X) = R v R~ R X W = rho(vX); rho_c^4 = 1; parity preserved. Correct.
- (3) cancellation: adding 2 C_1 (N = 3) and 4 C_1 (N = 4) gives R^18 = R^14 + 4L and R^44 = R^40 + 4L; F(v) =
  sum w_r e_{2r-1} w_r is odd under J (a quarter turn of the mirror line turns the reflection by a half turn)
  with Q(F) = sum |w_r|^4 > 0. Correct.
- (4) k = 4 for p <= 4 on L^5(4), L^7(4); L^7(4), p = 5: k <= 5. Correct given the stored lower bound.

Independent recomputation (own Clifford product on bitmask blades, not GA.py; explicit bases of S^+- by row
reduction; matrix of rho_c; real Z/4 decomposition read from the exactly factored characteristic polynomial,
not from traces; rw_lens_characters.py):
  N = 3, c = 0: S+ = 6.1 + 2.eps, S- = 4.eta;  N = 3, c = 2: S+ = 2.1 + 6.eps, S- = 4.eta;
  N = 4, c = 0: S+ = 8.eta, S- = 12.1 + 4.eps;  N = 4, c = 1: S+ = 8.1 + 8.eps, S- = 8.eta;
  rho_c^4 = 1 as matrices; intertwining J(v) rho(X) = rho(vX) verified for a sample vector.
  Hence R^6 + 2L = [4 eta] = R^2 + 6L over L^5(4), as stated. Table of clause (2) confirmed in full.

Perturbations: rc_p1 (one factor dropped from the idempotent f) -> three checks FAIL; rc_p2 (phase (1 - B_1)
-> (1 + B_1) at odd N) -> intertwiner and character checks FAIL. Note:
check_four_copies_of_the_dying_line_cancel... is partly arithmetic on hard-coded numbers ((4,0) != (2,2) etc.),
but the numbers are pinned by the character check, so the evidence chain holds.

Referee points.
- L^5(4) lower bound conditional on the spin class (L2): named in formal clause (4) and in the note; NOT named
  in the one-liner ("lower bound as stored"), the technical text, the lay text ("so the answer is exactly
  four") or the title. RUN.md language rule: a conditional result names its hypotheses in its title or
  one-liner. Fix, one-liner: "(lower bound as stored)" -> "(lower bound as stored: on $L^{5}(4)$ given the spin
  class, hypothesis (L2); on $L^{7}(4)$ given the stored K-ring)". Technical, last sentence: "So four rungs
  complete these walls ..." add "and, with the stored lower bound (given the spin class on $L^{5}(4)$), four is
  the count". Lay: "so the answer is exactly four" -> "so, granting a classical input on L^5(4) that the series
  takes from the literature, the answer is exactly four".
- Same at the definite-side comparison: technical "the definite sides need five and six" and lay "five or six"
  omit that 6 on L^7(4) is given the imported theorem of Stolz and is the flagged residue. Fix: "five, and six
  given the imported theorem of Stolz".
- Unpinned step: proof (4) derives s(L) = 4 on L^5(4) from the existence of a wall of type (1,5)
  (synthesis.two-rungs-need-the-doubled-dying-line-stably-trivial (3), "quoted, not a premise"), but that
  existence is used. Either pin synthesis.two-rungs-need-the-doubled-dying-line-stably-trivial@3 with a
  premise() call, or (better) replace with the direct argument, which needs no wall: a bundle B of rank <= 2
  with L + B stably trivial has w_1(B) = x; for rank 2, H^2(Sigma; Z^x) = 0 (three-rungs (2)) gives a nowhere-
  zero section, so B = R + L and L + L is stably trivial, against (L2) on L^5(4) and against the K-ring on
  L^7(4); rank <= 1 gives the same or x = 0. This also covers L^7(4) without the appeal to "the stored argument
  uses only ...", which is an argument about another entity's proof and should be labelled argued if kept.
- "k = 4 on every side with p <= 4" is correctly scoped: tame walls with cross-section exactly L^5(4) or L^7(4)
  (quarter turn in every plane), dying line the sign line, physical type (p, d+1-p) with 1 <= p <= 4, in the
  stored orientation (dying eigenvalue positive on the physical side), on the stored background (G+) of the
  three-rungs result (worth naming once in the formal). The undecided sides are listed correctly: (5,1) on
  L^5(4) (4..5), p = 5 on L^7(4) (4..5), p = 6, 7 on L^7(4) (4..6).
- Prior art: the stable triviality of 4L on these lens spaces is flagged as probably classical (KO of lens
  spaces), from memory; the stable-range criterion is standard obstruction theory and is presented as the
  series' derivation, not as new mathematics. Acceptable. Ledger transport-convenient: stated.
- One-liner "Assuming tameness": tameness is a definition since v2; "for a tame wall" is the accurate wording.

---------------------------------------------------------------------------------------------------------------
## Cross-entity
No contradictions. Entities 1 and 2 share the static spherical field and agree on the signature data (Killing
field timelike, transverse direction spacelike at a charged centre). Entity 2's (iii) duplicates the pinned
clause (iv') of the order-of-the-central-wall result; entity 1's exponents duplicate clause (vi) there; both
acknowledged. Entity 3 is independent of 1 and 2 (it assumes tameness and would apply to the charged centre
only once that centre is admitted as a tame wall, which is entity 2's decision (2)).
