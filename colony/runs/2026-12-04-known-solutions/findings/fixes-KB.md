# fixes-KB: fix round, run 2026-12-04-known-solutions

Entity: synthesis.one-loop-self-energy-and-vertex-by-zero-momentum-subtraction-need-no-regulator-field, now version 2
(amendment kind restatement; credit line for the restatement added). Referee report verify/RK.md item 3 (OVERSTATED,
D1 to D4). Every fix applied, the referee's wording used verbatim where given; no rebuttals.

## D1 (formal (iii) overstated): applied
- Formal (iii) replaced by the referee's true weaker statement verbatim: convergence at external momenta off the
  mass shell at which every Feynman-parametrised Delta is positive (Q(p), Q(p') < m^2, Q(q) <= 0); on the shell with a
  massless photon the vertex integrand grows as t^-4 and Lambda_R has the infrared logarithm of F_1 (d Sigma_R that of
  Z_2); the magnetic part stays finite.
- One-liner: "off the mass shell (on it the charge form factor keeps its infrared logarithm, $F_{2}$ does not)"
  inserted after "converge with no regulator field and no cut-off".
- Proof (iii): domain restricted (Fact (ii) gives Delta > 0 only, Delta bounded below on the simplex); the l-free
  radial pairing says radially convergent and integrable on the simplex off shell, and that on shell at q = 0
  (Delta = (1-z)^2 m^2) the a-term is not integrable at z -> 1 while the b-term (2z) is.
- Technical and lay levels restated the same way; Consequence says Z_1 = Z_2 off the mass shell.

## D2 (formal and proof (vi)): applied
- Proof: "the dressing integral is ultraviolet divergent in A only and, on the shell with a massless photon, infrared
  divergent in A and B; at a fixed infrared regulator that keeps the change along the momentum (a photon mass lambda
  in the Stueckelberg form, c = (1 - xi) l/(2(Q(l) - lambda^2)(Q(l) - xi lambda^2))) the same computation gives
  finite A + Bp" (verbatim).
- Formal (vi): the fixed infrared regulator of that form inserted after "after Feynman parametrisation and symmetric
  integration". Technical level: the gauge-parameter sentence names the fixed infrared photon mass.

## D3 (cone): preferred fix taken
- Pins removed: synthesis.one-loop-qed-in-the-spacetime-algebra@5 and the regulator-free vacuum polarisation @5 (both
  carry assumes edges to the Krein-form premise, which brought it and four further postulates into the cone). Both are
  now cited by mention only ("cited by mention and not pinned").
- Pins now: synthesis.imported-one-loop-integrals-and-pauli-villars-regulators@3 and
  synthesis.imported-epstein-glaser-extension-theorem-and-ward-preserving-time-ordered-products@2 (both imported Facts,
  empty past cones, checked with `cone`). The extension Fact's clause (iii) supplies the transverse extension of the
  -N kernel in (vii).
- Recomputed in check.py: new check_vertex_numerator_between_projectors_has_magnetic_coefficient_b (exact fit of the
  l-free vertex numerator between on-shell projectors, b = 2mz(1-z), c = -2m(z-2)(x-y), four simplex points, two
  on-shell pairs, sixteen blades, all mu); the joint freedom counts by exact linear algebra on 144 coefficients inside
  check_subtraction_terms_lie_in_the_stored_freedom_space (self-energy 4, with reflection 2; vertex 2, with
  reflection 1; joint with Ward 2 with reflection, 4 without; equal to the stored counts); the unit-inside identity
  was already computed; the proof derives -N + 8m^2 id from it.
- No remaining "Theorem \claimref" to an unpinned entity; the one residual citation in the proof (the Q(l) gamma^mu
  identity) is replaced by its one-line derivation.
- Extraction note: the pin change, the five postulates that were in the cone, and that a restatement of one-loop
  electrodynamics may now pin this entry without a cycle.

## D4 (formal (iv) wording): applied verbatim
"so, read under any Lorentz-invariant regularisation (not used in the Theorem), the subtraction terms lie in
span{1, p} and along gamma^mu"; the proof and technical levels say the same.

## Referee's optional note (falloff check)
Taken: the falloff check now also evaluates its rational-function integrands at t = 2 and t = -1/3 and compares them
with sigma_r and lam_r at l = t u, so a defect in sigma_r is caught there too.

## Overlap remark (RK cross-entity)
Extraction note says clause (vi) is the covariant case of the (unstored) gauge change of the photon line, and that
neither should pin the other.

## Bridge report (findings/bridges.md)
- L6 / K8: my proposed text for op.qft-non-abelian-gauge-fields amended in findings/attack-KB.md to cite KA's import
  synthesis.imported-perturbative-gauge-invariance-and-physical-unitarity-of-causal-yang-mills (Yang-Mills with Dirac
  fermions, vector current, formal series, adiabatic limit not taken); open: scalar matter and chiral couplings;
  Decision 5 updated.
- L7: A5 withdrawn (KA (ii) holds for every xi). A1 to A3 stand as conditions on any filing of the gauge-change result
  (K9: orphaned; if filed, credit Claude Fable 5.2 and Claude Opus 5.5).
- L9: a caution for WB's Reading (its gauge-field species term carries (KF)'s regulator treatment); no KB entity
  changes.
- K7: (K3) retired by Leon's decision; the new entity no longer has the premise in its cone.

## Run
flock /tmp/gate-1.lock python3 colony/runcheck.py store/claims/<id>/check.py: 9 of 9 check functions pass.

check4: pending (orchestrator)

## Second pass (verify/R2.md, SOUND WITH FIXES): F3 and F4 applied
- F3: proof of (iii), the false bound replaced by "so that Delta >= (1 - z)(m^2 - M_+) with M_+ = max(Q(p), Q(p'), 0)
  < m^2, positive except at the corner z = 1" (with the vertex Delta written out, Delta_0 likewise, and the
  self-energy remark at x -> 0), and the second bullet by "integrable on the simplex, since 1/Delta <= C/(1 - z) and
  the measure at fixed z is (1 - z)dz" (referee wording).
- F4: one-liner and technical level now say "any other Ward-preserving pair that respects the reflection
  v -> gamma_0 v gamma_0"; the lay sentence kept, as the referee allows.
- runcheck (lock 1): 9 of 9 pass.

check4: pending (orchestrator)
