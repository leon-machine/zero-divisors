# fixes-EB: fix round, entity synthesis.one-loop-closure-of-the-rung-field-d-term-action-and-the-two-family-couplings

Referee verdict (verify/RE.md, E1): fixes E1-1 to E1-7. All applied in place; id kept; no check logic changed.

- E1-1: (L) and the Krein premise named in technical (referee wording verbatim) and lay (verbatim).
- E1-2 (overstated): "the two tree relations hold at one scale at most" removed at every level. Technical now has
  the referee's sentence verbatim; the proof's reading (1) states what is shown for R, and for b = g'^2/8 gives
  d(b - g'^2/8)/dln mu = (g^2 g'^2/4 - b_Y g'^4/8)/16 pi^2, vanishing at g^2 = b_Y g'^2/2, not shown nonzero.
  One-liner: "the relation behind m_h = M_Z is not preserved". Proof (ii) adds that R is not shown never to
  return to zero.
- E1-3: hypersurface sentence added to formal (ii) verbatim; technical and one-liner scope "not closed" to the
  scalar and gauge loops, and to off the hypersurface with the family coupling; same in the proof.
- E1-4: formal (i) replaced by the referee's sentence verbatim; the rephasing is derived in the proof
  (z -> uv z, Q -> uv Q, z conj(Q) invariant; condition e^{I4(b - c)} = v/u, recomputed and agreeing with the referee).
- E1-5: basis remark added to (iv)(c) and to the proof.
- E1-6: title now "One-loop renormalisation of the rung field's D-term action and the two family couplings"
  (87 characters); check.py docstring first line likewise.
- E1-7: cone sentence added to the extraction note (verbatim).
- D3 (Leon): the note and technical record W'' / k10 as forced counterterms; the matching-scale reading stays
  argued, no premise; decision (3) of the note removed.

Bridge links (findings/bridges.md):
- L1: confirmed by hand and added to the proof's reading (2) and the technical level: for k1 = k2, k4..k7 = 0 and a
  pure level term, m_H^2, m_A^2 = 2 lambda^2 (R +- r) at alpha = 0 (from 2 d_A V = 4 a N at the stationary point);
  so R is the normal pair's mean mass in units of 4N*, the pair has a running mass at one loop, and reading (2) on
  the pure D-term puts it near 60 GeV, so reading (2) needs W' != 0. GA's and GB's entities cited by mention
  (claimref, no pin); GB's counter-model called tree level.
- L2: the lead e/lambda = 12 S |z| / |12 S^2 + 48 |z|^2 - R'_0| CONFIRMED at leading logarithm (slope 24 S lambda^3 |z|
  against the mass coefficient 2 lambda^2 (R' - 24|z|^2) of the member along z, the one kappa' = -24 z^2 lowers);
  added to reading (3) as argued. The remark that the phase of alpha is not available as a symmetry for the
  curvature couplings when y ytilde != 0 is added, labelled not computed.
- EA's correction accepted: "t_a t_b v has no alpha component" holds at alpha = 0 only; findings/attack-EB.md
  corrected. It was never in the entity.

Not changed: the formal clauses (ii) to (iv) apart from the added sentences; all four check functions.
runcheck (lock 1): 4 of 4 functions pass after the edits.

check4: pending (orchestrator)
