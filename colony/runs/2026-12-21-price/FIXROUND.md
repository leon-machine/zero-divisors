# Fix round, run 2026-12-21-price

Role: fixer (colony/BRIEF.md). One entity: proposals/synthesis.tensor-powers-of-a-dying-line-need-boundedly-many-rungs/.
The referee's verdict is OVERSTATED: the formal mathematics stands; id, title, one-liner, technical and lay
claim more than the proof gives, and no level says the result is classical. Read
colony/runs/2026-12-21-price/verify/R1.md in full and apply every fix in it, in place, at every level:

1. Rename the entity: id synthesis.external-tensor-powers-of-a-dying-line-need-boundedly-many-rungs (rename the
   proposal folder to match, and the id in entity.md and anywhere it appears in proof-main.tex and check.py).
2. Title: "Products of wall data: rung counts subadditive on definite sides, bounded on powers".
3. One-liner: the clause on the projective family reads "(proved given (K))", and the one-liner ends with
   "classical bundle theory in the series' vocabulary, transport-absent as mathematics."
4. Formal clause (5) label: "(Lens walls; proved, the lower end 5 on L^5(4) given the Fact (S) and the
   backgrounds (G), (P) of the cited theorem.)"; after (5) add the sentence that the result is classical (Hopf,
   Hurwitz-Radon, Hopf-Stiefel; cited from memory): transport-absent as mathematics, transport-convenient only as
   rung counts.
5. Formal clause (4): N >= c may become N >= 2 only if you prove it in the proof text (the referee notes the
   binomial coefficient binom(2^c - 1, 2^(c-1)) is odd); otherwise leave N >= c.
6. Technical: "on definite sides" in the lens sentence; the classical note; one line saying that k/N tends to 0
   means the rung count is not a price in the sense the question asked about.
7. Lay: use the referee's replacement text in R1.md (definite-side qualifier; the combined wall is conditional on
   wall data existing; (K); n <= 8; as a price it carries nothing; classical and transport-absent).
8. Check: check_rung_tables is vacuous on the lens values (two of the referee's perturbations survived). Either
   make it sensitive (derive the lens brackets from the pinned stored values inside the check, with premise()
   calls, so that changing 5 to 6 or 3 to 2 fails), or relabel it in its docstring and in checked_by as bound
   arithmetic only and remove the lens values from what it claims to test. Prefer making it sensitive.

Rules: run ONLY `python3 colony/runcheck.py proposals/<id>/check.py`. Never check4.py or validate_draft: the
orchestrator reruns both centrally. No git state changes, no spawning. House style as in the brief.
Write colony/runs/2026-12-21-price/findings/fixes-walls.md with what changed per item and "check4: pending
(orchestrator)". Reply in at most 12 lines.
