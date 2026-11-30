# Referee brief, run 2026-11-30-three-biggest

LAB = /home/claude/leon-machine/zero-divisors (branch run/2026-11-30-three-biggest). Read colony/BRIEF.md
(role: referee) and the sections "How results are filed", "Language rules" and "Standards" of this run's
RUN.md. You are blind: do NOT read colony/runs/2026-11-30-three-biggest/findings/attack-*.md or work/.
You may read the store (python3 colony/labcli.py <tool> '<json>'; conventions first), the entities under
review (entity.md, proof-main.tex, check.py) and anything they cite.

For each assigned entity:
1. Check every proof step; check that each pinned premise says what the proof needs at the pinned version.
2. Run the check (`flock /tmp/gate-<n>.lock python -m tp.checkone <id> --store store`) and break it with at
   least two targeted perturbations of your own (copy check.py to your scratch folder to perturb it; never
   edit the entity).
3. Recompute at least one key number or identity by a route of your own, in exact arithmetic, on fresh
   data, in scratch scripts under colony/runs/2026-11-30-three-biggest/verify/<your-name>/.
4. Hunt hidden hypotheses; overclaiming in title, one-liner and lay level; statements whose label
   (proved / computed / argued) is stronger than the text supports; misquoted literature; circularity;
   textbook results presented as new; audits claimed wider than they were carried out.
5. Say where the entities assigned to you duplicate or contradict each other or a stored result.
6. Verdict per entity: SOUND, SOUND WITH FIXES (give the exact fixes), OVERSTATED (give the true weaker
   statement, at every level), WRONG (counterexample), UNCLEAR (what decides it).
Write colony/runs/2026-11-30-three-biggest/verify/<your-name>.md. Do not edit store files, do not run git
commands that change state, do not spawn agents, do not run the full-store check.
The maintainer dislikes inflated claims and wants the weakest true statement where a stronger one is not
earned. Negative results and independence models are welcome; what matters is that their scope is exact.

## Points to settle

### Referee N (the number N), two entities
- synthesis.audited-scale-relations-under-the-rescaling-that-moves-n-at-fixed-g
- synthesis.de-sitter-rate-and-frozen-point-norm-differ-by-the-vacuum-value-of-the-rung-potential
1. First entity: is the family of fields a model of what it says it is (stored D-term theorems plus its
   hypothesis (V0))? Is the exponent-matrix rank right, and does "no monomial relation among N, xi G and the
   Majorana input follows from the table" follow from it? Is the table's claimed coverage of the store
   stated at the strength the audit earned (which statements were read, which only matched)? Does any level
   say or suggest "nothing stored fixes N" beyond the audited table?
2. Second entity: is the stored rung potential really nonzero at its stored vacuum (read the stored D-term
   action and tree-mass results at their pinned versions)? Are (F) and (Min) what the store's frame
   equation and matter coupling say, or additions? Recompute the vacuum value and the bound on the de
   Sitter number from the stored record. Is "Premise (N)'s identification of the record's number with the
   frozen point's norm fails unless a constant is tuned" the right strength, given what
   synthesis.number-n-registered-free-input and programme.n-parameter-of-the-laws actually say (for example
   "the smallness of Lambda is outside the series")? Is this the textbook tree-level cosmological-constant
   problem restated, and does the entity say so plainly?
3. The two entities are said to conflict on one clause: whether, at fixed constants of the rung potential,
   the de Sitter rate and the frozen-point norm "agree at one norm at most". Check the case of a constant
   added invariant (kappa = 0), where they would agree at every norm or at none. Decide which entity must
   change and give the exact wording.
4. Do the two entities together support moving op.the-number-n from open to partial? Say what, exactly,
   would still be open.

### Referee S (the primordial spectrum), two entities
- synthesis.band-data-of-the-descent-are-free-on-the-stored-postulates-and-no-stored-later-source-supplies-them
- synthesis.weight-zero-scalars-against-the-anomaly-weights-count-order-and-no-stored-source
1. First entity: are the two members of each pair really models of every stored postulate that bears on
   the deposited state, clause by clause (the Hadamard-deposit premise at first order on the perturbed
   field in particular)? Verify independently that the list of postulates it tabulates equals the store's
   postulates at the listed versions. Is the identification of the slice's expansion datum with the
   deposit's growing amplitude proved, and is it new or already stored? Is the second half ("no stored
   later source supplies them") claimed only on the scope shown (which sources, which hypothesis (CS))?
   Does the title claim more than the body? One member is the measured record put in by hand: does every
   level say that this is an independence model and not a mechanism?
2. Second entity: recompute the counts (which whole numbers of weight-zero scalars cancel which weights for
   which content) from the stored weights; check the operator identity and the statement about the four
   Lorentz-invariant weight-zero elements of Cl(2,4) by your own computation; check the amplitude clause's
   hypotheses and whether a number that rests on two hypotheses held by no stored result belongs in a
   stored result at all, and at what level. Check what was actually read of the cited literature (Boyle and
   Turok; McFadden and Skenderis) against what the entity attributes to it; fetch the abstracts if needed.
3. Do the two entities agree with each other on scope (the first says what is not covered; the second
   bounds some of that)? Do they together support any change to the status of
   op.descent-state-and-spectrum? Say what, exactly, is still open.

### Referee E (Einstein's equations from the field theory)
Assigned when the second entity is filed; points are added below at that time.

Points for Referee E, two entities (the second is assigned in a second message when its author has
finished gating it; do not open its folder before then):
- synthesis.source-of-the-gravitational-field-what-the-helicity-two-mode-fixes-and-four-models
- synthesis.closure-of-the-first-order-gravitational-constraints-with-matter-at-second-order
1. First entity: is the covariance statement (a coupling of the helicity-two mode is covariant exactly when
   the source maps the null momentum to a multiple of itself) proved as stated, and does the soft-momentum
   "one coupling or none" follow from the named pole hypothesis (P) alone? Hypothesis (U) (one generator
   for the pair and for matter) carries the one positive statement: is it stated at full strength
   everywhere the positive statement appears, and is it stronger than Premise (TT) as stored? Does the
   entity say plainly that covariance with (TT) alone allows no coupling at all?
2. The four independence models: for each, verify by your own exact computation that it satisfies the
   stored conditions it claims to satisfy and violates the one it claims to violate. Model D (a conserved
   self-source quadratic in the curvature, said not to be a local reparametrisation by a rank computation,
   12 against 13 over 21 fields): is the list of fields complete enough for the claim made, and is the
   claim labelled at the strength earned? Are the extensions "to all orders" labelled argued?
3. Is "the shortest list remains the stored definition with its torsion equation, (C), (Q) and (N)" a
   theorem of the entity, or a summary of models? Say exactly what is shown: independence of which
   hypothesis from which others, on which scope.
4. Literature: Weinberg 1964/1965, Deser 1970, Hojman-Kuchar-Teitelboim 1976, Wald 1986 and the others
   cited: is anything attributed that the author says was not read? Is prior art credited where the
   entity re-derives it?
5. Second entity (when assigned): does closure of the brackets of the total constraints through second
   order really force the stated normal form, within the stated ansatz, and is the count of the solution
   space (unknowns, equations, rank, trivial freedoms) right by your own computation on a smaller or
   different basis? Which hypotheses carry it (the canonical form, locality and derivative order, the
   constraint in every frame), and does any of them already contain the conclusion (the whole stress as
   source; affine in the curvature)? Is the result new relative to the stored second-order stress result,
   or the same content in canonical form? Is "Einstein's equations as closure conditions" claimed only
   through second order and only for the matter actually treated?
6. Do the two entities agree with each other? The first says what cannot be derived; the second derives
   something: state precisely how both can be true (which hypothesis of the second supplies what the first
   shows independent), or where they conflict.
7. Do the two together support any change to the record of op.einstein-from-the-field-theory? Say what is
   derived, what is assumed and what is still open.
