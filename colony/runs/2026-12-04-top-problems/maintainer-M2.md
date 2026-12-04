# Maintainer pass M2: the state premises and the Krein form (run 2026-12-04-top-problems; decisions DK, DP, DQ)

Done in the cloud workspace only, under lock 1. No git state change, no repin, lock or build, no spawning.
Not touched: M1's entities (sheaf.tameness and its 22 dependants), the eleven run entities, (R)
(singularity.r-regularity-fixed-locus), store/.tp-lock.json. Scripts: work/M2/.

## Summary
- (KF) 3 -> 4: narrowed to (K3) and the existence of the interacting charge with covariant propagators in
  loops; the free clauses are cited as proved. Three stored results no longer assume it.
- (H_E) 1 -> 2: the class clause (H1) is a hypothesis only inside forms (b) and (d) of (H3); scope (2)
  for collapse holes cites the field-level theorem, in the scaling limit.
- (P) 2 -> 3: status proved, one derivation from the univalence theorem for the generator modes, assuming
  (H_E)@2 and the window reading@1; proof file and check.py added.
- New postulate synthesis.premise-univalence-outside-the-edge-premise (version 1): (P) for the
  cosmological horizon, for states at one time and for a mode algebra taken alone.
- (Q) 3 -> 4: state clause marked derived, premise content the weight clause; the offset sentence corrected.
- store/open_problems.yaml: dated paragraphs on seven records, M1's three proposed changes applied
  (one new record, op.charged-centre).
- Validation: `tp.lint` on every entity changed or created: 0 errors (one L409 timing warning on the
  self-adjoint-charge result's unchanged check, 3.6 s). runcheck and check4 on the five check.py written or
  changed: all pass, 0 errors. `tp check --layers 1,2,3 --keep-going --author leon`: 0 errors, 5 warnings,
  all W215 on run entities, none on an entity of this pass.

## Entities changed or created (old -> new version)
Premises:
- synthesis.krein-form-premise-indefinite-inner-product-for-gauge-fields 3 -> 4 (restatement; title changed)
- synthesis.premise-boundary-state-regular-at-the-edge 1 -> 2 (restatement)
- singularity.p-univalence 2 -> 3 (postulate -> proved; title changed; new
  proof-stationary-and-late-time-states.tex and check.py, 3 functions)
- synthesis.premise-univalence-outside-the-edge-premise: new, version 1, postulate
- singularity.q-joint-quasi-freeness-s-wave 3 -> 4 (restatement; title changed)

Repointed from (KF) (assumes @3 removed, uses of the free-Krein result @1 added):
- synthesis.self-adjoint-brst-charge-needs-a-krein-form-and-the-tower-supplies-the-ghosts 4 -> 5
  ("nonzero" added to the null momentum; Reading, lay, one-liner, proof; coverage.yaml)
- synthesis.quartet-homotopy-makes-gluon-and-massive-vector-physical-states-positive-at-every-number-of-quanta
  4 -> 5 ("nonzero" added; Reading, technical, lay, one-liner, proof; coverage.yaml)
- synthesis.interacting-fields-of-causal-perturbation-theory-keep-the-spin-statistics-connection-at-even-ghost-number
  4 -> 5 (formal sentence, proof, one premise() call in check.py)

Direct dependants of (P), assumes @2 -> uses @3 (edge only):
- hawking.imported-modular-descent-premises-geometric-normalisation 9 -> 10
- one-relation.imported-single-mode-thermality-modular-period 7 -> 8
- singularity.chains-state-class-stability 8 -> 9
- singularity.rate-discharge-hypothesis-iii 7 -> 8
- state-selection.rate-discharge-hypothesis-iii 11 -> 12
- synthesis.boundary-mode-thermal-entropy 3 -> 4
- synthesis.quarter-from-temperature 2 -> 3
- synthesis.residue-from-mode-entropy 5 -> 6: uses (P)@3 AND assumes the scoped premise@1 (its clause
  (iv) is on the cosmological horizon; formal, proof, one premise() call added)

Direct dependants of (P), assumes moved to the scoped premise@1:
- synthesis.de-sitter-temperature-frozen-point-norm 7 -> 8 (formal, proof, premise() call)
- synthesis.de-sitter-temperature-mirror-and-status 3 -> 4 (formal, proof, coverage.yaml)
- descent-lift.imported-descent-modes-univalence-supplied-class 8 -> 9 (proof, coverage.yaml)

Neither (see "Departures"):
- singularity.ascended-marginals-are-diagonal 5 -> 6: assumes edge to (P) removed, not replaced
- singularity.number-diagonal-dynamics-models-scrambling-derived 4 -> 5: assumes edge to the scoped
  premise@1 added (not a direct dependant of (P))

Pins between entities of this pass were moved to the new versions by hand (14 pins). Each changed entity
has the extraction note and the credit entry; the four restated premises and the three repointed results
also carry an `amendments` entry, as (R) version 5 does.

## holds_given of each changed premise after the change (postulates in the past cone, my traversal)
- (KF)@4: postulate; holds given itself. Future cone 78 (was 82).
- (H_E)@2: postulate; itself. Future cone 177.
- (Q)@4: postulate; itself. Future cone 143. Its state clause is a theorem given (H_E) and the window
  reading, which a postulate cannot record as edges.
- (P)@3: proved; holds given (H_E) and the window reading, nothing else. Future cone 145, all of it inside
  (H_E)'s cone.
- Scoped premise@1: postulate; itself. Future cone 130 (104 of them already in the cone of (R_Lambda)).
- The three ex-(KF) results: the self-adjoint-charge result holds given no postulate; the quartet result
  none from this cluster (it keeps five unrelated ones through the rung-field pin); the interacting
  spin-statistics result STILL has (KF) in its past cone, through its pin of the one-loop electrodynamics
  result. Its own edge is gone; the cone is not clean. Said in its note and in (KF).
- Every entity that had (P) in its past cone has (P)@3 or the scoped premise now (189 in the union; none
  lost).

## Departures from the brief, for confirmation
1. (H1) in (H_E)@2 is a hypothesis of forms (b) AND (d), not (d) only. The null-vacuum result says in its
   clause (v) that neither is covered. Wording it "(d) only" would have claimed more than is proved.
2. singularity.ascended-marginals-are-diagonal fits neither rule. Its statement is "let omega be even,
   then ..."; it is applied to a hole's stationary state, to the cosmological horizon and to states at one
   time. An edge to (P)@3 would put (H_E) and the window reading into the cone of the de Sitter results; an
   edge to the scoped premise would put that premise into the cone of every hole result (through
   rate-discharge). So the edge is removed and evenness is the stated hypothesis. Two of its three callers
   had their own (P) edge; the third, singularity.number-diagonal-dynamics-models-scrambling-derived, did
   not, and would have lost (P) silently with 12 results behind it, so it got an assumes edge to the scoped
   premise, clause (b). That entity is outside the ownership list. Either choice is reversible in one line.
3. The scoped premise covers three kinds of system, not two: the cosmological horizon (mirror included),
   states at one time, and a mode algebra taken alone. The middle one was needed for point 2.
4. synthesis.residue-from-mode-entropy is in (H_E)'s cone and was listed among the eight that cost nothing;
   its clause (iv) uses (P) on the cosmological horizon, so it carries both edges. Through it the scoped
   premise reaches 86 results that also rest on (P)@3. That is not new weight: (R_Lambda) already reached
   them the same way.
5. Titles of (KF), (P) and (Q) were changed to name the new content.
6. The massive-vector clause of the quartet result is not covered by the free-Krein theorem (null momenta
   only). The edge was repointed as decided; the Reading says the massive form is that clause's own setting.

## Open-problem records (store/open_problems.yaml)
Dated paragraphs appended to `known`: op.r-premises-external (collapse limit, class clause, univalence;
the attack item of 4 December replaced by what remains; 5 entities added), op.residue-killing-weights,
op.helicity-per-boundary-mode (short), op.hypothesis-s (plus one attack line), op.qft-non-abelian-gauge-fields
(attack item 1 extended, two new attack items, 3 entities), op.qft-loops-and-renormalisation (the Krein
attack item updated), op.curvature-coupling-across-subjects (alpha = 1 a convention; no number changes).
M1's proposals applied: op.kerr-ring (qualifying sentence, `known` paragraph, entity),
op.eigenbundle-class-of-degenerations (two qualifying sentences), new record op.charged-centre. The file
parses, 42 records, ids unique; layer 1 to 3 report nothing on it.
Decision, not done: no records for the pr.* labels (bridges C9). The univalence paragraph proposed for a
pr.p-univalence record went into op.r-premises-external instead.

## Not done, and why
- (R) (singularity.r-regularity-fixed-locus@5) still pins (H_E)@1 and was not edited (not in the ownership
  list). Its proof takes (H1) from the premise. Under (H_E)@2 that is supplied by hypothesis in forms (b),
  (d) and by the null-vacuum theorem in forms (a), (c) and normality, so at the repin (R) should gain a
  uses edge to synthesis.stationary-states-regular-at-the-edge-are-the-null-vacuum-among-all-states and one
  sentence in Step 1. A bare repin leaves that dependence unrecorded.
- (Q)@4, three dependants outside (H_E)'s cone use the state clause: dark-energy.imported-s-wave-current-algebra,
  hawking.imported-s-wave-bosonic-sector, singularity.bosonisation-bridge-s-wave-sector. At the repin they
  should carry (H_E) and the window reading or say they take the state clause as assumed. Not edited. The
  cleaner form (weight clause as its own postulate, (Q) proved) was not done; it is a further decision.
- Stale pins left for the repin (none is an error in layers 1 to 3): 82 pins from 60 entities outside
  this pass. Onto (KF)@4 from the 10 loop results; onto (Q)@4 from its 9 dependants; onto (H_E)@2 from (R);
  the other 62 onto the bumped results (residue-from-mode-entropy 18, boundary-mode-thermal-entropy 15,
  quarter-from-temperature 10, number-diagonal-dynamics 4, the rest 1 to 3 each). (KF) and (Q) were
  restated, so their dependants need a reading, not only a pin move; the loop results keep their clause
  labels, and the (Q) dependants are covered by the item above.
- Dependants of (P) still say "Premise" of (P) in their text; the brief limits them to the edge.
- KB's request that "odd" leave hypothesis (G) of the free-Krein result: a change to a run entity, not made.
- Hypotheses (G), (S), (A) of the collapse theorem and (C), (E), (G) of the free-Krein theorem are not
  stored as entities; they are named in (H_E)@2 and (KF)@4 as hypotheses or conventions.
- Mutation tests beyond check4, layers 4 to 6 store-wide and the site build were not run.
- The five W215 warnings are on run entities (proofs not citing a pinned premise); for the orchestrator.
