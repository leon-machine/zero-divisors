# Referee brief, run 2026-12-14-daily

LAB = /home/claude/zero-divisors (branch run/2026-12-14-daily). Read colony/BRIEF.md (role: referee) and the
sections "Request", "The three ideas, and why these", "Kill conditions", "Not in scope", "How results are filed
in this run", "Language rules" and "Standards" of this run's RUN.md, and the graph's conventions
(`python3 colony/labcli.py conventions '{}'`; sections "The model", "Notation", "The language: geometric
algebra", "The imaginary units"). You are blind: do NOT read colony/runs/2026-12-14-daily/findings/ or work/.
Read the store directly (store/claims/<id>/: entity.md, proof-main.tex, check.py, coverage.yaml): the entities
under review and what they cite, at the pinned versions.

For each entity: check every proof step and every pin at its version (does the cited premise say what is used
of it?); past cone with the cone tool at `limit` 5000, read by id and not by status (restated Facts carry the
status proved; a default-limit cone truncates and is not a check): no postulate unless named as a hypothesis in
the statement, and say whether Premise (TT) (synthesis.premise-canonical-pair-on-the-two-null-directions),
Premise (P) (synthesis.premise-positivity-of-values) or the imported palatial Fact
(field-theory.imported-statistics-no-go-palatial-algebra) is in the cone and through which edge; run the check
(`flock /tmp/gate-0.lock python -m tp.checkone <id> --store store`) and break it with at least two targeted
perturbations of your own (copy check.py to colony/runs/2026-12-14-daily/verify/R1/ and run it there with
`python3 colony/runcheck.py <path>/check.py`); recompute one key number or identity per entity by your own
route in exact arithmetic (lib/GA.py, Fractions; scripts in verify/R1/); hunt hidden hypotheses, overclaiming
at any level (title, one-liner, lay, technical, formal), labels stronger than the text (proved where only
computed or argued), standard results presented as new, literature used as a premise without being a stored
Fact, tensor-index, matrix or bare-imaginary-unit arguments where the algebra should do the work, and any
sentence that says or implies that a premise is DERIVED where the text only reduces or relocates it.

Verdict per entity: SOUND, SOUND WITH FIXES (exact fixes, verbatim wording where you can), OVERSTATED (the true
weaker statement at every level), WRONG (counterexample), UNCLEAR (what decides it). Say where entities
duplicate or contradict each other or a stored result. Write colony/runs/2026-12-14-daily/verify/R1.md. No
store edits, no git state changes, no spawning, no full-store check, no killing processes (a full store check
by the orchestrator may be running: leave it alone, and keep your computations short or niced). Reply in at
most 25 lines: verdict per entity with its fixes, and for each idea one sentence on whether the run's verdict
("reduced, not derived", or "relocation of (P)") is the right one.

## Entities
1. synthesis.number-bracket-on-the-conformal-spinors-reduced-to-a-positive-star-form (idea I3)
2. synthesis.self-coupling-in-the-frame-map-is-a-taylor-identity-of-the-polynomial-density (idea I1)
3. synthesis.flag-sector-frequencies-at-three-modes-are-linear-on-the-even-subalgebra (idea I2, three modes)
4. synthesis.flag-sector-weights-at-four-modes-linear-and-blind-to-one-form-per-block (idea I2, four modes)

## Points to settle
Entity 1 (the bracket on the conformal spinors).
(1) Clause (i): the invariant real bilinear forms on CS under the fifteen bivectors are spanned by S and A, and
the commutant is span{1, right I_6}. Is it proved, or computed by a rank at one frame? Recompute the dimension
of the space of invariant forms by your own exact rank. Is the signature (4,4) of S right, and is "Z acts as
+I_6 where S is positive" a statement that makes sense (S positive on a subspace, not on vectors)?
(2) Clause (ii): from (NB1) to (NB3), is "the bracket is a multiple of S or of I_7 A" really forced? Check the
step that the star fixes the generators up to one sign, and whether a bracket with values in span{1, I_7}
mixing S and A (for instance a S + I_7 c A with one sign eta) is excluded by the argument or by a hypothesis.
Is (NB) worded so that it is not the conclusion in disguise, and does the entity say plainly that (NB1) is
"order one" among relations that exist at every order (trilinear relations of Green's kind), if it says so?
(3) Clause (iii): (a) the positivity argument (a S(psi, psi) takes both signs): which hypothesis does it use,
exactly ((NB2) and the star commuting with the derivations)? (b) the boost with eigenvalue 2 on a product of
generators over a null space: verify the eigenvalue and that a skew operator for a positive form cannot have
it. (c) the minimal polynomial t(t^2 + 1/4)(t^2 + 1) and the multiplicities 6, 4, 4, 1, 1: recompute. Is the
statement that positive star modules DO exist for the split-type star (the exchange of creators and
annihilators) stated at every level where the entity says "positivity excludes the anticommutator"? The title
and one-liner must not say more than: excluded for a star commuting with the whole conformal algebra.
(4) Clause (iv): E = (1/4c) sum z(f_i)^2 and the bound |E| >= 1; the sixteen polarisations with exactly one
positive; E = sgn(c)(|s| + 1 + n). Recompute the bound's constant and one energy by your own route. Is the
match with field-theory.twistor-attachment@6 (energies |s| + 1 + n, multiplicities (n+1)(n+2|s|+1)) proved,
computed to a stated degree, or asserted?
(5) The verdict clause and hypothesis (SQ): does the entity keep "reduced, not derived" at every level? Is
the comparison with (AF) of synthesis.premise-tt-reduced-to-free-field-states-of-positive-norm-on-the-free-
first-order-curvature@1 correct clause by clause, and is it clear that (ST) is a positivity assumption of the
same kind as the positive norm it is set against, so that what is gained is where the assumption sits (one
assumption on the storey for every attached field) and not its removal? Is anything said about fermions that
the stored attachment contradicts? Is the ledger label (transport-convenient) justified?
(6) The units: I_7 for numbers, right I_6 on CS, "not identified". Is every use consistent with the
conventions (U3, and "I_6 against I_7 on CS")?

Entity 2 (self-coupling in the frame map).
(7) Clause (i), the adjugate identity det(e) e^{-1}(A) = e^T(A I) I^{-1}: is the proof complete for every
grade in the store's conventions (which of e, e^T is the adjoint; signs of I^{-1})? Check one exact instance of
your own with a non-symmetric e.
(8) Clauses (ii), (iii): is L = B(e, e; R) an identity for arbitrary Omega (torsion not assumed)? Is "L_1 is a
divergence" right, and the rule d/de_0 L_n = d/df L_{n+1}? Is the converse (the rule holds iff the density
depends on e_0 + f only) proved?
(9) Clause (iv): the frame derivative equals -det(e) times the contracted Einstein map for arbitrary Omega.
Recompute at one exact sample of your own. Sign and factor against the stored Einstein map.
(10) Clause (v): the relation to the stored second-order stress is labelled "proved from (iv) and the stored
definition" and was not recomputed with jets. Read synthesis.second-order-stress-of-the-first-order-
gravitational-field@1 and decide whether the step is a proof (the parametrisation r = 1, H_1 = -f_1, the role
of Omega_2, "identically conserved"), and whether the label should be proved or argued. The registered kill
condition K1.2 asked whether the stored stress as self-source reproduces the second-order Einstein map; the
stored stress is defined as the quadratic part of the Einstein map, so say whether the entity is candid that
the test could not fail as worded.
(11) Clauses (vi), (vii): the instance mu (tr e_0 - 4) B(e_0, e_0; R_q): verify. Are the four hypotheses
(BG), (ST1), (L2), (M) named at the title or one-liner level, and compared correctly with the field-space
premise (synthesis.field-space-premise-parallel-frozen-point@2) and the conditions (Q'), (C') of the record of
op.einstein-from-the-field-theory? Is the description of the literature (Deser; Padmanabhan; Butcher, Hobson
and Lasenby) flagged as read through abstract pages and not verbatim, and is anything attributed to those
papers that you can show to be wrong? Transport-absent: stated?

Entity 3 (three modes).
(12) Clauses (i) to (iii): every rational ray of a block of size four is the vacuum of a rational maximal
isotropic subspace adapted to the split; every rational orthogonal frame of a block is the frame of one flag.
Proofs complete over Q (no square roots: orthogonal, not orthonormal, bases)? Check one ray and one frame of
your own choosing that are not in the check.
(13) Clause (iv) and (v): what exactly must carry weights for the stored corollary
(synthesis.additive-weights-on-the-even-projectors-are-linear-from-three-modes-on@1) and the size-four theorem
it cites to apply: atoms only, or also coarse sectors (sums of sectors of one flag), with the same weight in
every flag that contains them? Is hypothesis (FF) worded to include exactly that, and is it clear that
context-independence across flags is of the strength of the conclusion? Does the wording of
one-relation.recorded-sectors-superselected-premise@1 grant weights, or every rational flag? The entity must
not say that the recording premise supplies (FF).
(14) Verdict: "a relocation of (P), linearity given (FF)". Is it kept at every level, with no sentence that
reads as a derivation of (P) or of the Born rule?

Entity 4 (four modes).
(15) Clause (i), (ii): "balanced" sector projectors; the span 20 of 20 at three modes and 70 of 72 at four,
missing e1e2e3e4 and f1f2f3f4. Is the upper bound proved (the grade argument) and the lower bound an exact rank
on finitely many flags? Recompute the rank at four modes with flags of your own, or as many as time allows.
(16) Clause (iii): <(1 + c f1f2f3f4) x>_0 has the trace's flag-sector weights for every c; a state for
|c| <= 1; not positive for |c| > 1. Verify with one exact element of your own on which it is negative.
(17) Clause (iv) is proved GIVEN (H3), the three-mode statement, which is entity 3 and is not pinned. Is that
dependence stated in the title or one-liner? If entity 3 is sound, should (H3) be replaced by a pin (say so;
the orchestrator decides in the fix round)? Is the gluing argument (flags sharing one mode, then across modes;
the incidence lemma (v) over Q) complete?
(18) The sign statement (restriction of a state) is labelled argued and cites Finsler's lemma from memory. Is
the label right, and is the lemma used as a premise anywhere a "proved" label depends on it?
(19) Do entities 3 and 4 fit together without overlap or contradiction (what must carry weights; the parity
sector's own weight)?
