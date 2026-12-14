# fixes-EA: referee report verify/RE.md, section E2

Entity: synthesis.broken-phase-one-loop-slavnov-taylor-identity-of-the-two-doublets-in-the-thooft-feynman-gauge.
Verdict acted on: every finding applied; nothing rebutted.

- E2-1 (the second zero mode). Formal (ii) now reads "the valley direction (v_2, v_1) and its partner
  (J v_2, -J v_1) (the J-partner in the variables alpha, beta)", the referee's wording. The proof says the same and
  that the plain J-partner overlaps the neutral Goldstone direction when v_1 v_2 != 0. Check 1 adds
  alt = flat_j[:4] + [-x for x in flat_j[4:]] and requires M_s^2 alt = 0, M_s^2 flat = 0 and M_s^2 flat_j != 0.
  No other clause used the wrong vector (the tadpole and theta theta v values are on the valley direction itself).
- E2-2 (projectors). projectors() now asserts P_m P_m = P_m for each listed value, so a wrong spectrum raises;
  check 4 also asserts the multiplicities (1, 2, 1) and (2, 4, 2) at the pure D-term family point.
- E2-3 (citations). (v) reading cites EB's entity (its clauses (i) and (iv)(a)) by mention, no pin. "Not claimed"
  names the stored BMHV counterterm result: (Sh) for the Dirac part is an assumption the stored dimensional
  continuation does not meet without those counterterms; and adds that a renormalised form at the pure D-term
  point needs a counterterm outside the D-term form (EB's result; Leon's D3).
- E2-4 (cone). Extraction note gains the sentence on the postulates of the past cone, verbatim.
- Bridge L1: already folded into clause (v); the cross-citation of EB's entity completes it.

runcheck: 7 of 7 functions pass.
check4: pending (orchestrator)
