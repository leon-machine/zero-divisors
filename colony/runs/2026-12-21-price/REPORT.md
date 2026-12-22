# Report, run 2026-12-21-price

Request (Leon, 21 December 2026): after a comparison of the series with OpenAI's preprints on the asymptotic
spectrum of tensors and arithmetic tensor geometry, test four ideas for carrying their method over to the
transport principle, with Claude Opus 5.5 agents. Method: one constructive attacker per idea, one adversarial
attacker across all four, one blind referee, one fix round, central gates. Orchestrator: Claude Fable 5.2.
Kill conditions were registered in RUN.md before any computation. Nothing from the outside preprints is used
as evidence.

## Outcome in one line
Three ideas are dead or already stored; one gave a small exact result that is classical bundle theory in the
series' vocabulary and shows the rung count is not a price. No result of this run is a consequence of the
transport principle.

## Per target
T1, rungs as a price (op.wall-class-invariant). One proposal, restated after an OVERSTATED verdict:
  synthesis.external-tensor-powers-of-a-dying-line-need-boundedly-many-rungs. The store has no product of tame
  walls (the product of two degenerations has corank two where the walls cross); the result is stated for
  "product of wall data" and is conditional on a tame wall carrying such data. Proved: on definite sides the
  rung count lies between the larger factor's and the sum minus one; on N-fold powers it is at most d(e), the
  dimension of a left ideal of Cl(0, e-1), for every N, so k/N tends to 0; e, s and ht never increase under
  pull-back. Given the mod-2 Kunneth formula (K), quoted from memory: on powers of RP^n, n <= 8, the count is
  the next power of two at least n+1, from N >= 2. Lens walls: 3 to 4 on powers of L(4,1), 5 to 8 on powers of
  L^5(4), on definite sides, the 5 given Fact (S) and backgrounds (G), (P). K1 did not fire; K2 did not fire
  as worded, but the normalised count is identically zero, which is the stronger form of its intent.
  Ledger: transport-absent as mathematics, transport-convenient as rung counts. Gates after the fix round:
  check4 0 errors, validate_draft ok (warning E610, ORCID iD on Leon's credit entry).
T2, states as prices (op.positivity-of-values; premise (Q)). Dead. Additivity plus multiplicativity across the
  stored rung copies leaves exactly the product states over Q + Q I_4 (proved for every k; computed k = 2, 3).
  No weight is fixed; the pure pair state is excluded; the rule supplies no sign for (P); it depends on the
  split (a rotation of two modes with unequal weights breaks it). Read strictly, the outside axioms leave only
  the scalar part, the tracial state the store already excludes. K3 and K4 fired. 28 exact checks. Nothing filed.
T3, position as filling fraction. Dead. p_{b+1}/p_b = z (Q-b)/(b+1): the outside dimension ratio and the stored
  Boltzmann factor are two factors of one number, and meet only through log_Q; at Q = 1 the ratio carries
  nothing. The orchestrator's brief misread the outside lemma (the split position is given, not fixed by the
  ratio). K5 fired. 14 exact checks. Nothing filed.
T4, rungs as denominator bits. Already stored (K6): clauses (i), (vi), (vii) of
  synthesis.totally-singular-codes-of-blades-atoms-corners-and-the-clock-over-the-dyadic-ring with the exchange
  entity. Over Z[1/2] the valuation depends on the Witt basis (K7 fires there); in the integer CAR order every
  primitive idempotent has valuation exactly -k (argued, a two-step corollary, not filed). No second size with
  a product rule under the boost (the adversary's and the attacker's computations agree). 36 exact checks.
B, the no-go restatement. A rewording only: "sector support cannot grow" is equivalent to the stored statement
  that each generator commutes with every N_x; the flows form a group, so a monotone collapses to a conserved
  quantity. The stronger form "entanglement between points cannot increase" is false for the class the no-go
  permits (a cross-point sign takes the Schmidt rank from 1 to 2), in line with the store's two readings of the
  gravity coupling. Nothing filed.

## Referee
R1 (blind, Claude Opus 5.5): OVERSTATED on the first version of T1's proposal (id, title, one-liner and lay
claimed more than the proof; no level said the result is classical; one check vacuous on the lens values).
All eight fixes applied; the two perturbations that survived now fail. One apparent disagreement between the
states attacker and the adversary was a misreading of a registered kill condition; their computations agree.

## Decisions (Leon, 22 December 2026, one question round)
D1. The restated T1 proposal: accepted, as a pull request.
D2. The mod-2 Kunneth formula: imported as a Fact (synthesis.imported-mod-two-kunneth-formula, Hatcher 2002, cited
    from memory, primary text not read, no theorem number given); the named hypothesis (K) is replaced by the
    pinned Fact at every level of the result.
D3. "Product of wall data" stays defined inside the result; no stored object.
D4. One sentence added to note.one-relation.two-presentations-differ-over-the-integers (version 1 -> 2): in the
    integer CAR order every primitive idempotent of k rungs has 2-adic valuation exactly -k; over Z[1/2] the
    valuation is only at most -k and, from two rungs on, depends on the Witt basis. The maintainer re-verified the
    proof exactly for k = 1, 2, 3 and corrected the brief on two points (clause (v) of the codes entity is needed
    beside clause (vi); the dependence on the Witt basis starts at k = 2).

## Maintainer pass (one agent, Claude Opus 5.5; maintainer-M1.md)
New: synthesis.imported-mod-two-kunneth-formula v1. Accepted: synthesis.external-tensor-powers-of-a-dying-line-
need-boundedly-many-rungs v1. Changed: the note above, v1 -> v2. Records: one paragraph dated 22 December 2026 in
op.wall-class-invariant and in op.positivity-of-values; statuses unchanged. No pin needed a repin.

## Close-out checks (all in the workspace)
Store-wide layers 1 to 3 before the pass: 0 errors, 0 warnings; after: 0 errors, 0 warnings. The accepted entity's
own evidence: 6 checks pass (check4 0 errors; the referee's two surviving perturbations now fail). Build with
TP_MUTANTS=changed on Python 3.11, the workflow's settings: 2581 entities, 9431 edges, 0 errors. Layout, site and
lock rebuilt. Unit tests: 468, OK (1 skipped). `tp accept` was not left to finish: with a toolchain that no longer
matches the recorded layer-4 cache it reruns every entity's evidence with mutation tests; the proposal folder was
copied into the store as `tp accept` does and the checks above were run instead. The recorded layer-4 cache in
store/.tp-layer4.json is stale against the current toolchain (no entity replays); it is left as it was and not
refreshed in this pull request.
