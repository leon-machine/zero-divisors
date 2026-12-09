# Fixes WB (fix round, run 2026-12-09-promising)

Entity: synthesis.rung-count-on-sides-with-few-positive-directions-is-a-stable-invariant-of-the-dying-line
Referee: verify/RW.md section 3, SOUND WITH FIXES. Every fix applied in place; no rebuttal.

1. Conditional lower bound named at every level (referee wording used verbatim).
   - one-liner: "(lower bound as stored)" -> "(lower bound as stored: on L^5(4) given the spin class, hypothesis
     (L2); on L^7(4) given the stored K-ring)".
   - technical, last sentence: added "and, with the stored lower bound (given the spin class on L^5(4)), four is
     the count".
   - lay: "so the answer is exactly four" -> "so, granting a classical input on L^5(4) that the series takes from
     the literature, the answer is exactly four".
2. Definite-side comparison: technical and one-liner now read "five, and six given the imported theorem of
   Stolz"; lay "five, and six given a theorem of 1989 taken from the literature"; formal (4) adds "in the residue
   flagged there".
3. Unpinned step: BOTH remedies taken. Proof (4) and formal (4) now give the referee's direct argument for
   s(L) = 4 on both walls (B of rank <= 2 with L + B stably trivial has w_1 = x; rank two has a section because
   H^2(Sigma; Z^x) = 0; so L + L would be stably trivial, against (L2) on L^5(4) and the K-ring on L^7(4)); the
   existence of a wall of type (1,5) is no longer used, and the sentence about "the stored argument uses only"
   is gone. Since the direct argument uses clause (3) of the two-rung result for L^5(4),
   synthesis.two-rungs-need-the-doubled-dying-line-stably-trivial@3 is pinned under derivations.uses, with
   premise() in check_wall_form_of_the_stable_criterion_and_the_ranges, which now also pins the twisted
   coboundaries (-2, 0) giving H^2(Sigma; Z^x) = 0.
4. Scope named once in formal (4): stored orientation (dying eigenvalue positive on the physical side),
   cross-section exactly L^5(4) or L^7(4), background (G+) of the three-rung result.
5. One-liner: "Assuming tameness" -> "For a tame wall".
6. Bridge B7: cross-citation of
   synthesis.order-four-structure-on-real-projective-walls-and-the-signed-count-modulo-sixteen added in formal
   clause (2), in the proof of (2) and in the extraction note (the rotor has fourth power -1 at N = 3, the
   order-eight structure recorded there; the right phase restores order four). Quoted, not a premise. The
   reverse pointer in that entity is the maintainer's.
7. Bridge B6: addressed in findings/attack-WB.md (scope pressed; null free fall does not select WA's module);
   consistent with Leon's D2 (charged centre a separate named class, tameness v2 untouched). No store change.
8. Referee's remark that the Stiefel Fact needs no widening: decision 1 of attack-WB.md is withdrawn; the note's
   phrase "the one place where the stored Fact is extended" is left as a description of the cell-by-cell use.

Title unchanged (the hypotheses are in the one-liner, as the rule allows).
runcheck: 5 of 5 functions pass (gate lock 1). Lint, checkone, mutants not rerun (orchestrator).

check4: pending (orchestrator)
