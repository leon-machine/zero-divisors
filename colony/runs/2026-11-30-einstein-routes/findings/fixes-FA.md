# Fixes FA: synthesis.quadratic-invariants-of-the-frozen-point-field-strength-with-the-frame-metric
Referee R2, verdict SOUND WITH FIXES. All nine fixes applied, none rebutted. `review: draft` kept.

1. Prior art (done). Extraction note and formal Reading now name Baekler, Hehl and Nester, arXiv:1009.5112,
   for the count 6 + 4 and 3 + 2, and state that the quadratic part of M_w on torsion-free fields is minus a
   quarter of the Euler density (MacDowell and Mansouri's own observation, from memory), so its symbol
   vanishes for the standard reason. Novelty sentence reworded as asked. I fetched the arXiv abstract: it
   gives no counts (only "nearly the same number" of parity-violating terms), so the counts are marked as
   from the body, not read here. No reference key exists; none appended (decision below).
2. Scope (done). Formal Reading: "none of the four stored constructions examined here"; technical: the four
   named, labelled (argued).
3. Technical slip (done). Replaced by the referee's sentence: the Weyl square's symbol,
   2 tr(Ric0^2) - S^2/6, acts on the transverse trace-free modes only, S^2 on the trace only. Added to the
   symbol check: 12 Ric0(id) == S2(id) at the pinned momentum (2*12 - 144/6 = 0), and a line in proof (iii).
4. Every Lambda (done). Proof: new paragraph "Independence of Lambda" before (i), the referee's argument.
5. Lay (done).
6. Stelle1978 (done). Cited by key in the Reading; the stale decision removed.
7. Lineage (done). The Chern-Simons and BF entities added to lineage.motivated_by.
8. Optional (done). The mode statement now also cites the low-energy entity's clauses (iii), (iv) by claimref
   (not pinned).
9. Notation (done). The scalar written S[R] in the display of (ii).

Cross-entity point (done). The identification of the scalar square's first-order term with model C's term
belongs to synthesis.bound-on-derivatives-as-a-low-energy-statement-first-order-family-and-its-logarithms.
Clause (iv) here keeps only the first-order scalar formula and one sentence citing that entity's clause (iv);
the proof paragraph is cut to the scalar formula; the check function is renamed
check_first_order_scalar_is_the_trace_against_q_id_minus_k_k (checked_by updated). The sibling is cited by
claimref only, not pinned.

Gates run (lock 0): runcheck 9 of 9 pass; tp.lint 0 errors, 0 warnings.
check4: pending (orchestrator). Mutants not rerun (one function renamed, one pin added).

Decision for Leon (from the referee): add a reference entry for Baekler-Hehl-Nester to store/references.yaml
and cite it by key; body to be read first, since the abstract does not state the counts.

## Second pass (R3, ACCEPT WITH SMALL FIXES)
One edit, done: extraction note, the process phrase "as reported in review" replaced by the referee's wording
("the counts are from the body, which was not read in full"). Nothing else was listed. The remark that the new
pin 12 Ric0(id) == S2(id) is redundant is noted; the pin is left in (harmless).
Gate (lock 0): tp.lint 0 errors, 0 warnings. check4: pending (orchestrator).

## Store-level W215
Done: proof-main.tex now cites the three pinned premises by claimref where used (Preliminaries; (ii); (iii)). Text only. tp.lint 0 errors, 0 warnings.
