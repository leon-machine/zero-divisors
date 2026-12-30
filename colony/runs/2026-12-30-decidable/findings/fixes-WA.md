# Fixes WA (fix round, run 2026-12-30-decidable)

Entity: synthesis.position-vector-eigenbundle-class-by-codimension-clock-and-pseudoscalar-trace.
Referee RW, section 3: SOUND WITH FIXES (labels only). No mathematical error found; no rebuttal.

## Referee points

1. Ledger. APPLIED with the referee's wording. Technical level now reads "Ledger: transport-absent in its
   proof and its mathematics, which are classical (...) and use no step of the transport; nothing here is
   new mathematics, what is new is a proof inside the store with no import. Transport-convenient only in
   its use: the family is the position vector at its zero divisor ...". The extraction note's ledger line
   is changed the same way. (The prior-art parenthesis now says which source was read and which is from
   memory: Bott 1959 from memory; Atiyah, Bott and Shapiro, Theorem (11.5), read on a copy.)
2. Lay. APPLIED: after "This result settles it for all dimensions but one family." added "The answer is
   classical; what is new here is a proof inside the collection."
3. "governs" in the Reading. APPLIED: the Reading now opens "In the cases decided, the stored clock of
   period eight governs the class through two adjacent positions".

Referee's perturbations (g E replaced by E g; sign of the top power for m = 3 mod 4) both failed as they
should, so no check was changed. check.py is byte-for-byte what the attack round filed.

## FIXROUND rule on unstored standard theorems

Clause (8) already named Stokes' theorem on the sphere in the statement (the referee confirms). Since
clauses (9b) to (9d) rest on (8b), two further places now say so: clause (9b) ("for m >= 5 through (8b),
so given Stokes' theorem on the sphere as there") and the one-liner ("Stokes' theorem on a sphere is used
as standard calculus, not stored"). Status stays `proved`; whether a result that uses Stokes' theorem as
standard calculus may carry that status is decision 1 below, unchanged.

## Bridge note (cluster W)

APPLIED, one sentence at the end of the Reading, with a \claimref and no pin: the eigenbundle of clause
(10) for m = 3 on the least module is the bundle that
synthesis.rung-count-depends-on-the-negative-eigenbundle-of-the-wall-form takes as the negative
eigenbundle of the form induced on one of its two walls over L(4,1) x S^2; the bundles of clause (9) over
the four-sphere give candidate walls over L(4,1) x S^4, not decided; "That result is not a premise here."
The second bridge note (pseudoscalar repair at residues 0 and 4 against the stored premise (SI)) asks for
an attack item, not for text in the entity: nothing changed in the entity; it stays in my findings as
unexpected link 2 and decision 5.

## Gates

- python3 colony/runcheck.py store/claims/<id>/check.py: 8 of 8 PASS.
- python -m tp.lint <id> --store store: 0 errors, 0 warnings.
- check4: pending (orchestrator). Mutation test: pending (orchestrator); check.py unchanged since the
  attack round's clean run.

## Changes to "Decisions for Leon" (attack-WA.md)

- Decision 4 (ledger label) is settled by the referee: transport-absent in proof and mathematics,
  transport-convenient in use. Withdrawn as a decision.
- Decisions 1 (Stokes' theorem as standard calculus in a proved entity), 2 (cut clause (8) out or not),
  3 (import of Atiyah, Bott and Shapiro, Theorem (11.5), for the residues 2, 3 mod 8 from m = 10; not
  created) and 5 (attack item on the residues 0 and 4 link) stand as written.
- The referee's reading of the open problem agrees with the proposed record text: first success clause
  met except the nonvanishing for m = 2, 3 mod 8, m >= 10; clock derived in the cases decided.

Nothing could not be fixed.

Second pass (consistency): the Reading and the technical ledger now say the same thing as the extraction note: Bott's theorem cited from memory; Atiyah, Bott and Shapiro, Theorem (11.5) and Table 2 read on a copy of the paper this session (URL in attack-WA.md), journal data from memory; not imported, not used. tp.lint: 0 errors, 0 warnings. check.py unchanged.

Final gate (W222): the summation index i in the proof of clause (8), in the sign (-1)^{i(n-i)}, was read by tp/galang.py as a bare imaginary unit; renamed to r in that sentence (no other flagged context; no outside_ga declared). Store check layers 1 to 3: no W or E line for the entity; runcheck 8 of 8 PASS; tp.lint 0 errors, 0 warnings.
