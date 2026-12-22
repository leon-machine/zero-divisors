# Maintainer pass M1, run 2026-12-21-price (22 December 2026, Claude Opus 5.5)

## Changes
| Item | Entity or file | Version | Change |
|---|---|---|---|
| 1 (D2) | store/claims/synthesis.imported-mod-two-kunneth-formula | new, 1 | Imported Fact: mod-2 cohomology ring of a finite product of finite cell complexes is the tensor product of the factors' rings, by cup product of pull-backs. Source Hatcher 2002 (key already in references.yaml), flagged at formal, technical, lay and one-liner as cited from memory, primary text not read; no theorem number given. outside_ga imported. |
| 2 (D1) | proposals/synthesis.external-tensor-powers-of-a-dying-line-need-boundedly-many-rungs | stays 1 | Hypothesis (K) replaced by the Fact: derivations.uses gains it at @1; formal (4), technical, lay, one-liner, extraction note and three places in the proof reworded; claimref in formal and proof. premise() added in check_height_of_a_sum_of_classes and in check_rung_tables (its projective row uses the same height). |
| 3 (D4) | store/notes/note.one-relation.two-presentations-differ-over-the-integers | 1 -> 2 | One sentence at the end of formal; credit, amendments (restatement), maintainer_pass_2026_12_22. |
| 4 | store/open_problems.yaml: op.wall-class-invariant, op.positivity-of-values | n/a | One paragraph each, 22 December 2026, at the end of `known`; statuses unchanged (reformulated, open). |
| 5 (D3) | none | | Nothing to do. |

## Item 3: the proof, checked (work/maintainer/car_order.py, exact, all PASS, under one second)
- 2^k times every ordered monomial has integer blade coefficients, k = 1, 2, 3; random primitive idempotents have
  scalar part 2^-k and valuation exactly -k; at k = 1 all 42 nontrivial idempotents in a box have valuation -1.
- The two-step proof as cited has a gap. Clause (vi) of the codes result says that r = 1 implies primitive, not the
  converse. Clause (v) supplies it (over Q the algebra is Mat_{2^k}(Q), so primitive means rank one). The sentence
  cites (v) and (vi). Primitivity is needed: a rank-two idempotent at k = 2 has valuation -1.
- "Depends on the Witt basis over Z[1/2]" is true for vacuum projectors only from k = 2 on (t = 1/2, 1/4, 3/8 give
  -3, -4, -5 at k = 2). At k = 1 Witt bases differ by rescaling and exchange, and the valuation stays -1. The
  sentence says k >= 2.
- No cycle: a note cannot be used by anything, and the claimref adds no logical edge. comments_on is unchanged.

## Gates
- runcheck: 6/6 PASS. check4: 0 errors, 0 other findings, pass.
- Layers 1,2,3 on the store as it stands (work/maintainer/l123.log): 1 error, 0 warnings. The error is E216 on
  op.wall-class-invariant: its claimref names the proposal, which is not in store/ yet.
- Layers 1,2,3 on a temporary copy of the store with the proposal added (work/maintainer/l123-with-proposal.log;
  copy deleted): 0 errors, 0 warnings.

## For the orchestrator
- Run tp accept on the proposal; that clears E216. Then lock and build as usual (new: the Fact and the proposal;
  changed: the note at version 2).
- Repin: none found. Nothing pins the note, and the layer check reported no stale pin.
- Not done: the accepted entity and the Fact are not added to the `entities` list of op.wall-class-invariant (the
  brief asked for a paragraph only).

## For Leon, optional
- The Fact says in passing that compact smooth manifolds are finite cell complexes. Walls are compact manifolds, so
  clause (4) needs this; it is also from memory. The proposal's old hypothesis (K) did not mention it.
