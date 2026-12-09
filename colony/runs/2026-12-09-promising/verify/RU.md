# Referee RU (gate lock 1): the unit audit (op.massive-dirac-unit-audit)

Blind referee. Read: REFEREE.md, colony/BRIEF.md (referee), RUN.md (Imports, How results are filed, Language rules,
Standards, cluster U), store/conventions.md ("The imaginary units", "Where the unit stands"), the derived entity and
its three pins, the nine patch folders (diffed against store/claims/<id>/), and only the table rows of
findings/attack-UA.md and attack-UB.md. Nothing else in findings/ or work/ was read.

Scratch: verify/RU/ (my scripts and perturbed check copies); a patched copy of the store at /home/claude/scratch/RU/store
(the nine patches applied) for per-entity lint, checks and mutants. No store edits, no git operations.

## 1. synthesis.two-units-on-the-range-of-a-null-projector-and-the-null-vacuum-they-share (v1, derived)

Verdict: **SOUND WITH FIXES** (one sign convention in clause (iii); no clause fails).

Gates: `tp.checkone` 5/5 pass; `tp.lint` 0 errors, 0 warnings. All three pins exist at v1 and say what is used:
massless-frequency-sign (ii) gives Gamma and L_{I_4} = -Gamma R_{I sigma_3}; canonical-part (i), (iii), (iv) give the
projector, the two units on V_Lambda and "free data for every mass"; null-vacuum-on-a-horizon-generator (ii) gives
the null vacuum as the symbol chi_{(-inf,0)}(P), read here with an abstract unit j (legitimate: that theorem uses
nothing of I_4 but j^2 = -1 commuting with d/du). Past cone: no postulate; the entity assumes no premise.

Own recomputation (verify/RU/recompute_two_units.py, exact, own code on GA.py with a Fraction linear-algebra shim;
all PASS):
- (i) Gamma^2 = 1, Gamma symmetric for <X^dag Y>_0, L_{I_4} = -Gamma R_{I sigma_3}, Gamma commutes with R_{I sigma_3}
  and with every even left multiplication; for four null directions (two of them with all three spatial components,
  (3,-2,2,1) and (5,3,4,0)) dim V_Lambda = 4, halves 2 + 2, orthogonal, each invariant under both units,
  L_{I_4} = R_{I sigma_3} on Gamma = -1 and = -R_{I sigma_3} on Gamma = +1. Matches the stated sides.
- (ii) plane waves p psi_0 = m psi_0 gamma_0 (derived by hand from psi_0 e^{-I sigma_3 p.x}): dim 4 for m = 4, 2
  (p = 7,2,4,5) and m = 0; L_{I_4} and Gamma carry mass m to -m, R_{I sigma_3} preserves, intersection with mass -m is
  0 for m > 0, (1 +- Gamma)/2 preserves only at m = 0.
- (iii) psi -> psi w, w = (1 - gamma_0)(1 + sigma_3)/2: injective (rank 8) on even and on odd elements, image the
  8-dimensional ideal Cl q, I sigma_3 w = w I_4, gamma_0 w = -w, I_4(psi w) = -((Gamma psi) w) I_4, L_{I_4} != R_{I_4}
  on the ideal, and (R_{I_4}D + m)(psi w) = 0 on plane waves.
- (iv), (v) by hand: with a_j(f) = (B(f) + I_4 B(jf))/2, {a(f), a*(g)} = (f,g) - I_4 (f, jg), so the covariance is
  C = j(1 - 2S); for S = chi_{(-inf,0)}(j d/du), j sgn(j d/du) = -H for either j, so omega_0^{j1} = omega_0^{j2};
  chi_{(-inf,0)}(-P) = 1 - chi_{(-inf,0)}(P) since P has no kernel. Correct.

Perturbations of the check (verify/RU/pert1..3/check.py, run with runcheck.py):
- pert1, w with (1 + gamma_0): check (iii) FAILS (as it should, it pins gamma_0 w = -w).
- pert2, unit replaced by -I sigma_3: check (i) and (iii) FAIL; (ii), (iv), (v) pass, correctly, since they are
  invariant under j -> -j.
- pert3, one "null" vector made non-null (9,2,4,8): checks (i) and (ii) FAIL.

Fix (clause (iii), sign of the mass in the bispinor form). With w = (1 - gamma_0)q the bispinor equation is
(R_{I_4}D + m_0)(psi w) = 0, i.e. (p + m)chi_0 = 0 for e^{-I_4 p.x}. The store's massive Dirac line is
S(k) = (k - m)^{-1} = (k + m)/(Q(k) - m^2) (synthesis.one-loop-qed-in-the-spacetime-algebra) and the stored bulk
kernel omega(psi psi^dag) = int (p + m_0)e_0 e^{-p.(x-x')I_4} (bulk-hadamard (ii)) is the field with
(R_{I_4}D - m_0)chi = 0. So with the entity's w, Hestenes' field of mass m_0 is the stored bispinor field of mass
-m_0; with w' = (1 + gamma_0)q (verify/RU/w2.py: I sigma_3 w' = w' I_4, gamma_0 w' = w', (p - m)w' = 0 at rest) it is
mass +m_0. The unit identification R_{I sigma_3} <-> R_{I_4}, which is all the audit uses, holds for both. The check's
comment "(p + m)(psi w) = 0 on the ideal, the sign of m as stored" is therefore wrong. Exact fix, every level that
writes w: replace "w = (1 - \gamma_{0})q" by "w = (1 + \gamma_{0})q", "(\psi\gamma_{0})w = -\psi w" by
"(\psi\gamma_{0})w = \psi w", "(R_{I_{4}}D + m_{0})(\psi w) = 0" by "(R_{I_{4}}D - m_{0})(\psi w) = 0, the sign of
the stored Dirac line S(k) = (k - m)^{-1}"; in the proof "(1 - \gamma_{0})" -> "(1 + \gamma_{0})" and the sign of the
mass line; in check.py swap w and w2 and test (p - m)(psi w) = 0. Alternative if the authors prefer to keep w: say in
(iii) "with this w the bispinor field has the opposite mass sign to the stored Dirac line; (1 + gamma_0)q gives the
stored sign; the unit is R_{I_4} for both". The last sentence of (iii) (I_4(psi w) = -((Gamma psi)w)I_4) holds for
w' as well.

Overclaiming: none found. Title is a name (79 chars); "no novelty is claimed", transport-absent, Hestenes and Araki
flagged as prior art from memory; "Consequence" correctly labelled argued. Labels match the text.

## 2. The nine patches

Applied to a scratch store copy; `tp.lint` per id: 0 errors, 0 warnings for all nine (checks pass), but three carry
an unexplained untouched premise that tp check reports as W405.

| patch | verdict | finding |
|---|---|---|
| bulk-hadamard-states-restrict... v5->6 (UA) | SOUND WITH FIXES | Restatement right (R_{I sigma_3} on V_Lambda, K; gauge invariance for psi e^{I sigma_3 theta}); conclusion (mass-independent density 1/2 Lambda) survives. Fixes: (a) new pin two-units@1 has no premise() call: W405 ("1 unexplained" in lint). Add `premise("synthesis.two-units-on-the-range-of-a-null-projector-and-the-null-vacuum-they-share")` in the check that compresses the kernel, or excuse it in coverage.yaml untouched_premises with the reason "used in the text for the reading of the unit". (b) The proof quotes the map psi(1 - e_0)(1 + e_3e_0)/2; with the stored kernel (p + m_0)e_0 that is the mass -m_0 reading (section 1); write (1 + e_0) once the two-units entity is fixed. |
| dirac-causal-propagator... v5->6 (UA) | SOUND WITH FIXES | Restatement right; conclusion survives. Fix: same W405 for two-units@1. |
| hadamard-scaling-limit-premise v8->9 (UA) | SOUND WITH FIXES | Restatement right; (a), (b) and the local (N+) name only the limit state. Fix: same W405. |
| imported-dimock... v3->4 (UA) | SOUND WITH FIXES | GA restatement of the source's i as -R_{I sigma_3} on even values / -R_{I_4} on bispinors does not strengthen the Fact; source_formal kept. Fixes: in the note, `store''''s` renders as `store''s` (use `store''s`); delete the boilerplate "because every map used is a left multiplication or acts on the affine parameter, and the null vacuum ... same state" and "check.py is unchanged" (an imported Fact about Cauchy data has neither). |
| imported-haefner-nicolas... v2->3 (UB) | SOUND WITH FIXES | Wording of the outside_ga sentence only; clauses are real norms. Fixes: evidence points at a scratch script in the run's work folder, which will not exist in the store and names a run in store text: cite `synthesis.two-units-...::check.py::check_left_i4_reverses_the_mass_and_right_i_sigma3_keeps_it`; "fields unit" -> "field's unit" (write `field''s`); `by: run-2026-12-09-promising` -> `by: run 2026-12-09-promising` as in the UA patches. |
| imported-physical-colour-angle... v1->2 (UB) | SOUND (two cosmetic fixes) | Checked: by L_{I_4} = -Gamma R_{I sigma_3}, opposite R_{I sigma_3} phases on the Gamma halves equal one left (= right) I_4 phase on the whole even field, and opposite left-I_4 phases equal one R_{I sigma_3} phase, the charge rotation. So "the rotation is the single map psi -> psi e^{I_4 alpha/2}, up to the sign convention of alpha" is right, and the imported statement is unchanged. Same evidence-path and `by:` fixes as Haefner-Nicolas. |
| massive-dirac-instantaneous-vacuum... v5->6 (UB) | SOUND WITH FIXES (trivial) | See section 3. New check passes; perturbing the unit to g1g2 makes it FAIL; mutants: 2 of 8 sampled survive (sample values), "ok". |
| premise-boundary-state-regular-at-the-edge v3->4 (UB, draft for Leon) | SOUND WITH FIXES | What the premise asserts is unchanged. Fix: the sentence "so the two readings define the same gauge-invariant class only at m_0 = 0 or for states that do not correlate the two halves" is wrong at m_0 = 0: by two-units (v) the classes of R_{I sigma_3}- and L_{I_4}-gauge-invariant states differ at every mass (the criterion is algebraic, [S, Gamma] = 0). Replace with: "so a state is gauge-invariant for both readings exactly when its symbol commutes with the chirality Gamma, that is, does not correlate the two halves (synthesis.two-units-on-the-range-of-a-null-projector-and-the-null-vacuum-they-share (v)); at m_0 = 0 either unit may be chosen as the carrier's, for m_0 > 0 only the right unit". It is a premise: restatement is Leon's decision, as the patch says. |
| r-on-the-eternal-hole... v1->2 (UB) | SOUND WITH FIXES | Clauses (i) to (iv) use only a unit of square -1 commuting with translations and boost: conclusion survives. New check passes; perturbing psi_0 to spin along the generator makes it FAIL; mutants ok. Fixes: (a) the same "only at m_0 = 0" sentence in the formal parenthesis: same replacement as above. (b) Proof, "it is invariant under the phases of left I_4 only if it does not correlate the two halves, which the mass does (the class of a solution at rest ... checked)": overclaims. One solution whose class meets both halves shows that the one-particle space is not split by Gamma, not that a charge-invariant state correlates the halves; the flat massive vacuum restricts to W_0 x id_K on a null plane (bulk-hadamard (ii)), a symbol commuting with Gamma. Replace "which the mass does" by "which the mass permits (the class of a solution at rest ... has both parts ...; checked), though the flat vacuum's restriction does not correlate them". |

Versions, credit and amendments: every patch raises the version by one, keeps the credit list and appends a
`{name: Claude Fable 5.2, role, version, source: run 2026-12-09-promising}` entry and an amendments entry of kind
restatement with defect and evidence; every stored file is kept (the only file missing from three patch folders is
`__pycache__`). Pins: only the three UA patches add a pin (two-units@1), none with a premise() call (W405, above);
the two UB patches that add checks add no pins and need none.

Coordination (note only): the patches raise versions that RH's entities pin (r-on-the-eternal-hole@1,
hadamard-scaling-limit-premise@8, bulk-hadamard...@5, imported-dimock@3), and about 36 pins elsewhere in the store
point at the old versions of the nine patched ids; the maintainer re-pins when applying.

## 3. The instantaneous-vacuum patch (point 3)

- The old text ("I_4 read in the even subalgebra", "the restriction of I_4 to the even subalgebra") was wrong for
  M != 0: left I_4 anticommutes with the mass part gamma_0 phi gamma_0 of the mode operator. Confirmed.
- Own derivation (verify/RU/pauli_triple.py, exact; PASS): for chi = phi(eta)e^{-I sigma_3 k.x} (Euclidean k.x) the
  even equation gives phi' = gamma_0(M phi gamma_0 + kappa phi)(I sigma_3)^{-1}, verified by direct differentiation on
  all eight even blades at two samples. H = M H_3 + H_1, H_3 phi = gamma_0 phi gamma_0, H_1 phi = gamma_0 kappa phi:
  H_3^2 = 1, H_1^2 = k^2, anticommuting, H_2 = H_3H_1R_{I sigma_3}^{-1} completes the triple, and with orientation
  H_1H_2H_3 = k^2 R_{I sigma_3}: the pseudoscalar of the Pauli triple is exactly the right unit. Left I_4 commutes with
  H_1 and anticommutes with H_3.
- Trivial fix: with the plane wave as written, B_k phi = +gamma_0 kappa phi (I sigma_3)^{-1}, not minus (the patch's
  sign belongs to e^{+I sigma_3 k.x}); immaterial (k -> -k) since only k = |k| enters H. Write "B_{k}\phi =
  \gamma_{0}\kappa\phi(I\sigma_{3})^{-1}" and drop the minus in "B_{k}(\phi)I\sigma_{3} = -\gamma_{0}\kappa\phi", or
  change the plane wave to e^{+I\sigma_{3}\vec k\cdot\vec x}; the check's Bk then flips sign and still passes.
- Numbers stand: the first adiabatic correction delta = (0, kM'/(2E^3), 0) solves hhat' = 2h x delta (checked exactly
  at k = 7, M = 2, M' = 3), so the gap is M_1/(2k^2) sigma_2, 1 - s_ad.hhat = M_1^2/(8k^4), |beta|^2 = M_1^2/(16k^4),
  and |beta| = |Delta M^{(n)}|/(2k)^{n+1} at n = 1 agrees. They use only a central unit of square -1, so the change
  of unit cannot move them.

## 4. Classification tables (points 4 and 5)

244 table rows, not the 243 of the brief (UA 122: 4 a, 112 b, 6 c; UB 122: 5 a, 116 b, 1 c; the nine (a) are the nine patches).
Spot-checked 19 rows marked (b) against the stored text (entity.md and proof-main.tex, every I_4 occurrence or the
first several):
- Masses and mixing, all correct (b, I_4 only on numbers of family/mass matrices, Takagi and column phases, test
  values): series-family-structures-give-no-lopsided-second-stage, theta23-at-s3-s2-direction,
  residual-s2-decouples-first-family-from-ckm-and-pmns, complex-neutrino-stages-keep-the-solar-sum-rule,
  circulant-charged-leptons-excluded-with-real-neutrino-sectors, phase-of-the-quark-mass-determinant-on-the-covariant-completion;
  pair-singlet-mass-form-is-floor-plus-face-density (face/slot module on the tower floors).
- Matter flag: flag-conjugate-antilinear-on-one-chirality... correct (family-matrix scalars and the imported Jarlskog
  identity; mode algebra in the Clifford algebra of the ten).
- Descent spectrum: kasner-approach-gives-horizon-exit-and-index-three and kasner-approach-coupled-modes... correct
  (scalar mode functions, Hankel Wronskians); weight-zero-scalars... correct (I_4 as the geometric pseudoscalar and
  duality on bivectors).
- Others correct: collapse-hole-transport-bound (already defines gauge invariance by psi e^{I sigma_3 theta}),
  restricted-dirac-hadamard-parametrix (right unit R_{I_4} on non-even bispinor kernel values and regulator numbers),
  imported-dirac-hadamard-form-propagates (source unit read as I_5, i.e. +-R_{I_4}), field-theory.mass (the common
  I_4 phase is axial and broken by mass, as the decision says), electron-positron-to-muon-pairs (Feynman-rule units
  outside the product), deposit-over-the-conformal-vacuum (massless field).
- **Mis-sorted: synthesis.h-e-on-the-eternal-hole-from-the-hadamard-condition-in-a-kruskal-gauge (UA, b) should be
  (a).** Clause (iv) says the flux-trace restriction omega_N of a state of the field is a state of the carrier
  CAR(L^2(R, dV) x K) of obj.hawking.continuum-mode-space (unit I_4) "gauge-invariant and quasi-free when omega is",
  and (Had-K) admits the massive field. That is exactly the clause UB restated in r-on-the-eternal-hole (a, patched);
  read with the carrier's L_{I_4} it is false for states whose symbol does not commute with Gamma (two-units (v)).
  UA's own row says "add the gauge-invariance sentence when next touched", which is a change, not (b). Conclusion
  (H_E), the null vacuum and KMS at 8 pi M survives, by two-units (iv) and the r-on-the-eternal-hole patch. Restate
  with the same carrier-unit parenthesis as that patch (it is in the RH cluster's past cone, so coordinate).
- Reason text wrong, sort right: one-loop-vacuum-polarisation-extends-without-a-regulator... (UB, b) carries the
  template reason "unit of the generator carrier and kernel W_0 ..."; the true reason is "right unit as a coefficient
  on loop numerators; I_4 and qI_4 are left multiplications (pseudoscalar differences), the Fourier rule d -> I_4 q
  on components".
- The six UA (c) rows (field-strength-cancels..., dirac-states-restrict..., hadamard-dirac-states-scale...,
  hadamard-deposit-premise, collapse-hole-dirac-modes..., hadamard-state-gives-the-late-time-hawking-state...)
  and UB's spin-product (c): their defect, "gauge-invariant" undefined for m_0 > 0, is one of RUN.md's (a) criteria
  ("I_4 ... in the definition of gauge invariance"). The conclusions survive (they name only limit states or the
  null vacuum), but they should be drafted as one-sentence (a) patches like hadamard-scaling-limit-premise v9 rather
  than left as (c) with a note.
- Point 5: no stored conclusion found that fails with the right unit; kill condition U1 not fired in anything I
  checked. The one genuine statement-level defect is the carrier gauge-invariance clause (h-e (iv); fixed in
  r-on-the-eternal-hole by its patch), and it does not change a number or verdict.

## Verdicts
- synthesis.two-units-on-the-range-of-a-null-projector-and-the-null-vacuum-they-share: SOUND WITH FIXES (bispinor
  map sign in (iii): use (1 + gamma_0)q, or state the mass sign; check comment).
- Patches: bulk-hadamard, dirac-causal-propagator, hadamard-scaling-limit-premise: SOUND WITH FIXES (W405 pin without
  premise(); bulk-hadamard also the map sign). imported-dimock: SOUND WITH FIXES (quote typo, inapplicable
  boilerplate). imported-haefner-nicolas: SOUND WITH FIXES (evidence path, apostrophes). imported-physical-colour-angle:
  SOUND (cosmetic evidence/`by:` fixes). instantaneous-vacuum: SOUND WITH FIXES (B_k sign, immaterial; triple, 1/16 and
  jump law confirmed). premise-boundary (draft for Leon): SOUND WITH FIXES ("only at m_0 = 0" wrong). r-on-the-eternal-hole:
  SOUND WITH FIXES (same sentence; "which the mass does" overclaims).
- Tables: 18 of 19 spot-checked (b) rows right; h-e-on-the-eternal-hole should be (a); one wrong reason text;
  the seven (c) rows (six UA, one UB) are (a) by RUN.md's criterion.
