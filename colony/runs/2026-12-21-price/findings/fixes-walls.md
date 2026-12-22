# Fixes, attacker "walls" (Claude Opus 5.5), after referee R1 (OVERSTATED)

Proposal renamed: proposals/synthesis.external-tensor-powers-of-a-dying-line-need-boundedly-many-rungs/
(the folder and the id in entity.md and check.py; proof-main.tex did not contain the id).

1. Id renamed (external tensor powers), as asked.
2. Title: "Products of wall data: rung counts subadditive on definite sides, bounded on powers".
3. One-liner: the projective clause is now "(proved given (K))", and the line ends "classical bundle theory in
   the series' vocabulary, transport-absent as mathematics."
4. Formal (5) label now reads "proved, the lower end 5 on L^5(4) given the Fact (S) and the backgrounds (G), (P)
   of the cited theorem". After (5) a sentence now says that clauses (1)-(4) are classical (Hopf, Hurwitz-Radon,
   Hopf-Stiefel; from memory), transport-absent as mathematics and transport-convenient only as rung counts.
   The proof of clause (5) carries the same conditions.
5. Threshold N >= c is replaced by N >= 2 in formal (4) and in the projective row, with the proof added:
   binom(2^c - 1, 2^(c-1)) is odd (Lucas), both exponents are below h, the height does not decrease under the
   slice, and it is capped at 2^c. The check verifies the binomial parity for c <= 5 and the heights from N = 2.
   Also: d(e) is now defined in the statement with the blades of phi_e listed, so it no longer points ahead to
   the proof.
6. Technical: "on definite sides" is added to the lens sentence and "already at N = 2" to the projective one. A
   classical note is added, plus one sentence that k/N -> 0 means the count is not a price in the sense of the
   asymptotic spectrum and nothing rests on that preprint.
7. Lay: replaced by the referee's text, verbatim.
8. check_rung_tables is now sensitive. The stored lens values e = 3 (L(4,1)) and e = 5 (L^5(4)) must equal the
   exact rank of the images of explicit quadratic maps that are odd under the quarter turn and never vanish. The
   L^5(4) map is (z, w) -> (conj(z) f2 z, w^2) on Cl(0,2) + Cl(0,1), with Q = Q(z)^2 + Q(w)^2. The projective row
   is now computed from the height at N = 2. The referee's perturbations p4 (5 -> 6) and p5 (3 -> 2) now FAIL.
   The setting of the proof also gains the classical note.

runcheck.py: 6/6 PASS.
check4: pending (orchestrator). validate_draft: pending (orchestrator).
