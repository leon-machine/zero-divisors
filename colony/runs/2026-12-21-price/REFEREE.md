# Referee brief, run 2026-12-21-price

LAB = /home/claude/zero-divisors (branch run/2026-12-21-price). Read colony/BRIEF.md (role: referee)
and the sections "Request", "The outside source", "Pre-test" and "Run-specific rules" of this run's RUN.md.
You are blind: do NOT read colony/runs/2026-12-21-price/findings/ or work/. Read the proposal folder and the
store directly (python3 colony/labcli.py get_claim / get_proof / cone / search_claims / find_text; store/claims/<id>/).

One entity is under review:
E1. proposals/synthesis.tensor-powers-of-a-dying-line-need-boundedly-many-rungs/ (entity.md, proof-main.tex, check.py)

The orchestrator's gate logs are in colony/runs/2026-12-21-price/gates/ (check4: 0 errors, pass; validate_draft:
ok, with warning E610 on a missing ORCID iD, which is the maintainer's to settle). Read them; do not rerun check4.

Do, for E1: check every proof step and every pin at its pinned version (read each cited entity's statement at
that version and say whether it gives what the proof takes from it); list the postulates and imported Facts in
the past cone (cone tool with limit 5000) and say whether each is named where the result needs it; copy check.py
to colony/runs/2026-12-21-price/verify/R1/ and run it there with `python3 colony/runcheck.py <path>/check.py`,
then break it with at least two targeted perturbations of your own; recompute one key table your own way in
exact arithmetic (lib/GA.py, Fractions). Hunt hidden hypotheses, overclaiming at any level (id, title,
one-liner, lay, technical, formal), labels stronger than the text, standard results presented as new, and
literature used as a premise without being a stored Fact or a named hypothesis with its flag.

## Points to settle
(1) The object. The store has no product of tame walls. Does the entity define "product of wall data" fully
    (base, dying line as an external tensor product, the side), and does every level say that the result is
    conditional on a tame wall carrying such data and does not claim one exists? Is anything in the statement
    false if the product of two degenerations has corank two where the walls cross?
(2) The paravector construction. "In Cl(0, e-1), multiplying paravectors on a left ideal places the N-th tensor
    power of the dying line in a trivial bundle of rank d(e), for every N", with d = 2, 4, 4, 8, 8, 8, 8, 16, 32
    for e = 2..10. Check the argument (norm multiplicativity of a product of paravectors on the ideal, why the
    map is never zero, why the same ideal serves every N) and the table of ideal dimensions by your own count.
    Is the bound on the stored rung count k, or on e, s or ht, and is the step from one to the other justified
    on every side or only on definite sides?
(3) Two factors. max(e1, e2) <= e(L1 tensor L2) <= min(e1 + e2 - 1, d) and, on definite sides,
    max(k1, k2) <= k <= k1 + k2 - 1. Is the lower bound proved (restriction to a factor) and is "never increase
    under pull-back along a map of bases" proved for each of e, s, ht and stated only for those?
(4) Powers. "k(Sigma^N) <= d(e(L)) on every side, so k/N tends to 0"; "on definite sides k(Sigma^N) is
    nondecreasing and settles at a stable value". Which of these are proved and which are argued? Is the stable
    value computed anywhere, or only bracketed?
(5) The projective family. "Given the mod-2 Kunneth formula, for powers of RP^n with n <= 8 the count settles at
    2^ceil(log2(n+1)) on every side." The Kunneth formula is cited from memory: is it a named hypothesis with
    its flag at every level where the clause appears, and is "every side" justified? Recompute two rows.
(6) The lens family. "3 <= k <= 4 on powers of L(4,1) and 5 <= k <= 8 on powers of L^5(4) on definite sides."
    Check both ends against the pinned stored entities.
(7) Novelty and ledger. The entity should say that this is classical bundle theory in the series' vocabulary
    (transport-absent as mathematics, transport-convenient as a rung count) and should not suggest that the
    outside preprint supports it or that the rung count is a "price" in that preprint's sense: a normalised
    count that is identically zero is the opposite of a useful price. Is that said, at the lay level too?
(8) Id against title. The id says "tensor powers of a dying line need boundedly many rungs"; the title says
    "Products of walls: rung counts are subadditive and bounded on tensor powers". Is "subadditive" true as
    stated (on which sides), and do id, title and one-liner claim the same thing?

Verdict: SOUND, SOUND WITH FIXES (exact fixes, verbatim wording where you can), OVERSTATED (the true weaker
statement at every level), WRONG (counterexample), UNCLEAR (what decides it). Write
colony/runs/2026-12-21-price/verify/R1.md. No store edits, no edits to the proposal, no git state changes, no
spawning, no full-store check, no killing processes. Reply in at most 20 lines: the verdict with its fixes.
