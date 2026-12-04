# fixes-DA (fix round, run 2026-12-03-r-theorem)

check4: pending (orchestrator). Only `flock /tmp/gate-0.lock python3 colony/runcheck.py <check.py>` was run:
E1 6/6 pass, E3 5/5 pass (one function added). No lint, mutants, check4 or validate_draft run. No other
store file, no git state touched. No rebuttals: every referee fix was applied.

## E1 = synthesis.ladder-wording-of-r-on-window-modes-of-the-continuum-i-state (SOUND WITH FIXES)
1. (iv)(b) proof gap: added the referee's line (1/2 - (1/2)[1/(1+qy) + y/(y+q)] = y(q^2-1)/(2(1+qy)(y+q)),
   positive for q > 1, so n_f < 1/2 and w_f > 0; negative mean by m(-x) = 1 - m(x)). The identity is now
   also pinned in check_direction_of_the_effective_weight on the twenty (q, y) pairs, and named in the
   Checks paragraph.
2. One-liner replaced by the referee's text verbatim. Technical: added "On one ladder alone the gluing
   relation holds at any period for one weight; what carries content is the confinement of that weight to
   the mode's window." Lay: "is thermal at exactly the same temperature" replaced by the referee's
   wording, plus the same content sentence in lay terms.
3. Stated once in the formal setting and once in the proof's conventions: the pinned theorem's
   beta = 2pi/kappa is any beta > 0.
4. Reading: the dependants sentence is now labelled "as a reading, and only as a reading", and says it
   gives nothing for results that take the weights from (Q) (there: to within (iv), or exactly only by the
   tuning of (v)(c), which uses the period).
5. (optional check weakness) not changed.
Bridge B4: the Reading now names the stored twist-integral clause (i) as a second, complementary
dictionary (spectral fibres: exact phase flow, prescribed weights, not a subalgebra; window ladders: a
subalgebra, phase flow to within time times width). Not pinned (its past cone holds (R)).
Bridge B2: nothing in the entity claimed a rate or norm convergence for the collapse case; the wrong
remark was in attack-DA.md only ("n_f is continuous in the symbol"): withdrawn here. The collapse case
reaches window modes through the weak scaling limit / the unique flow-invariant extension, weakly, with
no rate; E1's hypothesis is then met by the limit state.
Not changed: clauses (i) to (vi), the pins, the version. The referee's remark that the variance constant
is sharp was not added (no pinned instance of sharpness in the check).

## E3 = synthesis.r-on-the-eternal-hole-from-boost-stationarity-and-a-local-condition-at-the-edge (SOUND WITH FIXES)
1. Title: the referee's title is 91 characters, one over the limit (E124), so the leading article was
   dropped: "Continuum form of (R) on the eternal hole from boost stationarity and an edge condition" (87).
   The entity id is unchanged (renaming the folder would break E2's citation; maintainer's call).
   One-liner: the referee's text verbatim.
2. Clause (iv) reheaded "(What is and is not equivalent; proved.)" and rewritten: it now carries DB's
   (v)(a),(b) (conditions (E), (E_+), (R_c); the four-way equivalence on the half; strict implication on
   the whole generator, witness omega_1^x), then the referee's summary sentences verbatim. The sentence
   "the hypotheses do not restate the conclusion ... which the modes of one half do not see" is gone at
   every level (formal, technical, lay, one-liner). Proof (iv) is DB's proof of (a) (Mellin symbol,
   homogeneity on the quadrant, dyadic shells) and (b), with one change: KMS uniqueness is cited from
   synthesis.null-vacuum-on-a-horizon-generator@1 (iii), which states it and is already pinned, so no new
   pin (hawking.i-state-continuum is not added). DB's check function was added as
   check_homogeneous_kernels_on_a_quadrant_have_equal_dyadic_shells (same pinned value
   43639201/64033200; rewritten to return one GA.check; listed under checked_by).
3. The equivalence on the half is called what it is, in the formal clause and the proof: "holds
   trivially, by uniqueness on both sides: each condition singles out one state within the class".
4. Formal (iii) now repeats E1's caveat: effective weights, window ladders of the continuum with unit
   I_4, not the radial atom's ladders with unit J; the identification is "the window reading of the atom's
   ladders" (Leon's decision D2, referred to in words, not pinned). Headings of (ii), (iii) changed to
   "The continuum form of (R)" and "The window-ladder wording".
5. Extraction note, cone: now "no thermal postulate; neither (R) nor (N+); forms (E2a) to (E2c) have no
   postulate in their cone; form (E2d) inherits the four foundational premises and the imported Facts of
   Theorem (HS)", and says the imported Kay-Wald Fact is in the cone through (HS) and cited by no step.
6. The Killing flow as the carrier's boost is now the named hypothesis (E0) in the formal statement
   (argued, not pinned, with the reason; includes "maps each generator to itself, trivial on K"), and
   the sentence asserting it as fact in the setting is removed. (E2d) is worded locally (a field on a
   neighbourhood of the edge points; no such field stored); "in the store" removed from the
   beyond-one-chart paragraph so it agrees with E2 and the stored local-normality result; the
   Lasenby-Doran-Gull remark (from memory, not read) is in the extraction note as a flag.
D3 is recorded once, here: fired on the exterior half (trivially), did not fire on the whole generator.
Bridge B4: the Reading names the stored spectral-fibre dictionary as the second one, not used.
Not changed: clauses (i), (ii) and their proofs, the pins, the version, the other four checks.

## Corrections to attack-DA.md (not edited; superseded here)
- "Past cone: no postulate" for E3 was wrong for form (E2d) (foundational premises through (HS)).
- Table caution from bridge B1 accepted: the dependants take (R)'s displayed relation as a predicate (#7
  in both directions), so a restated (R) must keep that relation as its conclusion; and the hub's "same
  temperature at every mode" has content only if the weights mean something independent of the state.
- My remark to CA about norm continuity does not apply (B2).

## Decisions for Leon (changed or new in this round)
1. E3 title is one word shorter than the referee's (length limit). Confirm, or rename the id to match.
2. (E0) as a hypothesis until positive-null-energy (iii)(a) is split out premise-free; then pin it.
3. Whether a gravitational field on a neighbourhood of the bifurcation surface is to be stored; a global
   Kruskal gauge may not exist in GTG (Lasenby, Doran and Gull 1998, from memory): only the local wording
   is used.
4. Split clause (i) of the twist-integral theorem out premise-free if the spectral-fibre dictionary is
   wanted beside the window reading (B4).
