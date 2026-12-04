# fixes-HA (fix round, run 2026-12-04-top-problems)

Entity: synthesis.collapse-hole-dirac-modes-near-the-horizon-are-carried-between-ingoing-sheets
Referee RH verdict: SOUND WITH FIXES (1 to 5). All five applied in place; no rebuttal. check.py unchanged.

## Referee fixes
1. Two-sheet correlators: clause (vi) now carries the paragraph "Fields on two sheets" with RH's wording (the
   inequality, the uniformity as RH states it, the limit t -> omega_0(psi(G)^* beta_{-t} psi(F)) and its KMS
   relation at 2 pi/kappa). Proof of (vi): paragraph "Two sheets" added ((v) on each sheet, dilation invariance of
   omega_0, ||D_a f||_1 = a^(1/2) ||f||_1 for the uniformity on product profiles, norm compactness for general
   profiles on compact sets of tau_2 - tau_1).
2. (H0) wording: "What it gives for (H_E)" now uses RH's sentence (the Killing flow exists only as the translation
   of the sheets inside the region of (S); agreement with the boost to within c_F(eps), uniformly in tau; exact on
   no mode). One-liner: "(H_E) for collapse holes in the scaling limit, for finitely many channels". Same phrase in
   decision (1) of the note. The last sentence of clause (vi), which read as exact, is restated the same way.
3. Rate in (vi): "product profiles f (x) chi, g (x) chi' with f, g bounded of compact support and transverse
   factors of class C^4", in the formal level and in the proof.
4. Proof, "The same law without a channel": hypothesis replaced by RH's (bounded, with bounded d_v Phi_+ and
   d_u Phi_-; sphere term a bounded function; S_a bounded; flux through small circles tends to zero).
5. "Transport-absent (the pinned results bring the four foundation postulates into the past cone; none is used in
   the argument)", in the formal level and in the note's ledger sentence.

## Bridge links
- L2 (state-free bound and the univalence time mean): recorded in the note as a lead, not tested and not used, with
  the caveat that the flux trace is only shown to be a contraction on exterior profiles. Nothing claimed.
- L9 (window modes): Reading (c) added: the dilations keep each spectral window; a window mode is covered by the
  last statement of (vi), without a rate; for a collapse hole the window reading applies in the scaling limit
  only, and at fixed distance the occupation need not be the Fermi-Dirac value. Argued, labelled as Reading.
- L11 (dropping "quasi-free" from (Had)): recorded in the note as a lead from memory, not tested.
- C1 (collision on (H_E) version 2): decision (1) of the note now says the restated scope (2) is compatible with
  removing (H1) from the forms of (H3) other than (d), the class coming from (Had) here, so (H1) stays as a
  hypothesis of form (d) only. Consistent with Leon's decisions DP and DQ; no pin changed.
- L10 (one stored collapse field for (S), (A)): already decision (3); no text change.

## Gates
runcheck (lock 0): 5 of 5 check functions pass.
check4: pending (orchestrator). lint and validate: pending (orchestrator).

## Not changed
Statement of clauses (i) to (v), constants, hypotheses (G), (S), (A), (Had), pins, status, title.
