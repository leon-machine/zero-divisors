# Fix round, A: run 2026-12-17-daily

Both entities: SOUND WITH FIXES; every fix applied in place; nothing rebutted. One finding of the referee is
sharpened by a computation (E2 fix 1, the perturbation), recorded below. Versions stay 1, ids and titles unchanged,
no new pins. Only `colony/runcheck.py` was run.

## E1: synthesis.wave-of-the-two-free-directions-crossing-a-plane-fronted-field-at-first-order

- F1 (proof (vii), the cross entry and the clause reference). proof-main.tex: the passage on the logarithm is
  replaced by the derivation with F = -2 kappa log z in span{1, B_P} (d_++ = 48 kappa <z^-4>_0,
  d_+x = 48 kappa <B_P z^-4>_0, d_xx = -d_++), citing clause (v) of the delay-maps theorem as agreeing and not
  used. Not pinned. check.py, the last check: both entries of D^4 of the logarithm are now compared with the closed
  form computed from z^-4 with GA.py (B_P = e_1 e_2) at the three points; the cross entry at (3, -2) is pinned
  (-5760/28561, half of it -2880/28561). coverage.yaml updated.
- F2 (label on the gauge invariance of Einstein's term). entity.md: technical level, the end of formal (iv) and
  test (2) of the note now say proved for model D, computed on the samples of the check for Einstein's term.
- F3 (the identification). entity.md: formal (ii), the technical level and the Reading's "alpha' = 0" say that the
  free directions are identified by the rotor that fixes k (modulo k); the setting carries the exact
  counter-instance (the rotation that fixes e_0 + e_2/2 gives -(k.l)^2 times the rotation with entries 7/25, 24/25).
  I recomputed that instance with my own code before writing it. check.py, the first check: new helper
  `other_identification()` builds that rotation with GA.py and pins the change of pair
  [[7/25, 24/25], [-24/25, 7/25]]. proof-main.tex: one paragraph in the Reading part.
- F4 (lay). "held back" removed (no sign is established); the classification is said to hold under a stated
  hypothesis; the step to the shift says the reading as a shift of the front is argued; (NS) named in plain words.
- F5 (one-liner). Replaced by the referee's wording.
- F6. |kappa| in formal (vii), the technical level, the Reading and the proof; the store's sign of kappa stated
  once in the Reading.
- F7 (limits). Appended to formal (vii) and added to the technical level, as worded by the referee, labelled argued.
- F8 (null dust). The lemma came out in two lines as stated. entity.md: a labelled remark in the Reading ((NS) stays
  the hypothesis of the formal statement; shown to cost nothing for null dust along k; other sources not examined).
  proof-main.tex: the two-line lemma. check.py, the first check: the pairing of the symmetrised v_w k and of P_k
  with n_+', n_x' is zero at four momenta for v_w = (2, 1, -3, 5), with the control that the symmetrised v_w l
  does not pair to zero (-19).
- runcheck: 6 of 6 PASS (the first check now also carries the dust and identification instances; it ran in about
  a second).
- check4: pending (orchestrator).

## E2: synthesis.washout-of-b-minus-l-by-heavy-singlet-exchange-at-low-energy-in-a-thermal-plasma

- Fix 1 (the serious one: the per-flavour rate). Verified first by my own enumeration (work/A/dbg_fix.py and the
  new check): dL_a/dt = -(3/2) sum_b |kappa_ab|^2 (mu_a + mu_b)/T in units of T^6/pi^5, that is
  dL_a/dt = -(3 T^3/(2 pi^3 v^4)) sum_b |m_ab|^2 (L_a + L_b); on the example the middle flavour changes at
  -11271/19600 where -Gamma_a L_a would be +73881/19600 (the referee's numbers). Restated at every level:
  technical (the referee's sentence), one-liner (the referee's), formal (iv) (the per-flavour equation added, with
  "Gamma_a is the weight of L_a in the change of the total, not the damping rate of L_a"), the note (verdict and
  the comparison with the published rate), proof (iv) (a paragraph "Flavour by flavour"). The proof of (v) now says
  that only the total equation and Gamma_a <= Gamma_max are used.
  check.py: the enumeration is a helper `enumerate_flows` that tracks the change of each flavour; the check asserts
  the three per-flavour values against the formula, pins the middle one and the naive one, and asserts that they
  differ.
  A sharpening, by computation: the referee's perturbation (the potential of the other flavour in the second
  class) leaves even the per-flavour equations unchanged when |kappa_ab| is symmetric, because both flavours of a
  reaction change by one unit and the sum over ordered pairs symmetrises. So a per-flavour assertion alone would
  not have caught it. The check therefore also runs the second class with weights that are not symmetric, where
  the result -(3/4) sum_b (w_ab mu_a + w_ba mu_b) = (-39/4, -9/4, -54) fixes the potential as that of the initial
  doublet. With that, the perturbed copy (work/A/pert/check.py) FAILS the enumeration check; the other four pass.
- Fix 2 ((LE) at the reheating temperature). Reading, technical level and one-liner now say: far below the lightest
  heavy mass, a margin that neither Premise (R) nor the stored cap supplies, so it is a condition of clause (v).
- Fix 4 (the example under (D)): as worded by the referee. Fix 5 (the rung doublet's potential enters both
  classes as mu_a + mu_b + 2 mu_H): as worded. Fix 6 (the tuned-rows factor): as worded. Fix 7 (the massless spin
  sum called standard): as worded. Fix 8 (optional): "a multiple of the matrix unit at (alpha, alpha)" in formal
  (iv) and the proof.
- The note's sentence on the published rate now says that equations (130) and (131) were read again in a second
  session and match the form quoted, with the paper's v_0 = 174 GeV.
- runcheck: 5 of 5 PASS.
- check4: pending (orchestrator).

## For the campaign log
- The referee's remark that the pin of E2 could be dropped (the proof re-derives the block inversion and the check
  verifies it by congruence) is not acted on: no pin changes in the fix round.
- E1: the general proof of the gauge statement for Einstein's term (two lines from clause (iv) of the stored
  second-order theorem, which has 17 postulates in its cone) stays a next step; it remains "computed on samples".
- E2: the per-flavour system dL_a/dt = -(3T^3/(2 pi^3 v^4)) sum_b |m_ab|^2 (L_a + L_b) is a symmetric positive
  semi-definite damping matrix (|m|^2 entrywise plus the diagonal of its row sums); its eigenvalues, and with them
  a bound on sum_a |L_a| without hypothesis (D), are a next step.
