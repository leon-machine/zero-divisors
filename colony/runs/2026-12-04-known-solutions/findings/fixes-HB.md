# Fixes HB (run 2026-12-04-known-solutions), from verify/RH.md items 3 and 4, FIXROUND.md and bridges.md

## Haefner import: dropped (Leon's decision, FIXROUND)
- Deleted store/claims/synthesis.imported-haefner-hawking-effect-for-dirac-fields-in-a-collapse-to-kerr-newman/.
- Removed its pin from the derived entity and the premise() call from check.py; the comparison paragraph now cites
  Haefner 2009 by name as prior art (\cite{Haefner2009}, key kept in references.yaml), "not a premise", in formal,
  proof and note. The check function on the a = Q = 0 arithmetic stays, labelled prior art in the docstring.
- RH 5 (Haefner OVERSTATED on the surface hypotheses) is moot with the Fact gone; the formal comparison now says
  "under the source's assumptions on the motion of the surface".

## synthesis.collapse-hole-transport-bound-over-all-channels-and-a-smooth-collapse-field (RH 3, SOUND WITH FIXES)
- Pinned synthesis.gauge-covariance-of-the-generator-field-and-of-the-hadamard-scaling-limit@1 (premise() in
  check_schwarzschild_part_gauges_and_monotone_labels) and deleted (G) at every level: setting (now says (G) is the
  content of that theorem, clauses (ii), (iv), and (v) in the case of (vi)), (ii), (iii), (v)(c) and (v)(e),
  "What is not claimed (2)" (replaced by: the existence theorem gives no invariant state), one-liner, lay, technical,
  proof ((ii) static-gauge reading via its (ii), (vi); (iii) gauge hypothesis of (C-ii) via its (iv); (v)(a)
  Kerr-Schild to Painleve-Gullstrand carried by its (ii)-(iv), (vii)), and the note's decisions.
- Norm wording, referee text verbatim: (ii) "in the norm of the field algebra, which for a smeared field is the
  one-particle norm and does not depend on the state"; not claimed (1) "A bound on the map F -> Delta_tau F in the
  L^2 operator norm, uniform in the channel, other than the trivial ||Delta_tau|| <= 2"; (iii) "uniformly in tau,
  and uniformly over profiles of bounded graph norm ||T~F||^2 + ||F||^2"; one-liner adds "(a bound in the graph
  norm of T~; the double limit holds for every profile without a rate)".
- (v)(b) and its proof: "the causal future of q, the set of points reached by future causal curves of the domain
  whose past end is q" (q not a point of the domain).
- Comparison paragraph: "(a reading of the two statements side by side, not proved)" inserted; added "Whether the
  static star's vacuum is Hadamard is not known here, so the comparison is between different classes of states."
- Unit (RH 1 decision, inherited): setting and (v)(e) proof say gauge invariance is for the charge phase
  psi -> psi e^{I sigma_3 theta}; left I_4 is a unit only at m_0 = 0; note decision (5) leaves the store-wide reading
  to the maintainer.
- Lay "mathematicians have proved" kept, citing the Fact (referee's instruction).
- Bridges L2/K1/K2: the combined statement (smooth Vaidya, all channels, every Hadamard state, no (G)) is now stated
  in this one entity ((v)(e), one-liner); decision (3) proposes repointing the eternal-hole entity's (vi) here. K11
  (naming (C1) vs (SH)) left to acceptance.

## synthesis.imported-gerard-stoskopf-dirac-hadamard-states-exist-on-globally-hyperbolic-fields (RH 4)
- Spin-structure sentence replaced by the referee's text ("the one induced from flat spacetime; Theorem 7.2 holds
  for any spin structure; on the regions the store uses, R x Sigma with Sigma simply connected, it is the only one");
  note records that Sec. 2.4.1's uniqueness remark is not imported (torsor over H^1(M; Z_2), cited from memory).
- Sketch recorded: note quotes "We now sketch a proof" / "completely analogous to the case of scalar bosonic
  fields" (as reported by the review, which read Sec. 7.3; I did not reread it); technical says "prove it ... (a
  sketched proof, by analogy with the scalar case)"; locator adds Sec. 7.3.
- Unit: note says the source's unit is the right unit, right I sigma_3 on the even Hestenes field, not left I_4 for
  m_0 > 0; formal states gauge invariance for that phase.

## Checks
`flock /tmp/gate-1.lock python3 colony/runcheck.py store/claims/synthesis.collapse-hole-transport-bound-over-all-channels-and-a-smooth-collapse-field/check.py`:
6 of 6 functions pass (premises touched include the gauge-covariance entity; Haefner absent). Front matter of both
entities parses. No rebuttals.

check4: pending (orchestrator)
