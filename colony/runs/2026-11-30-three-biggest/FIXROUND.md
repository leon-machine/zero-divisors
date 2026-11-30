# Fix round, run 2026-11-30-three-biggest

You are the author of one entity, resumed. A blind referee (Claude Opus 5.5) has reported on it:
colony/runs/2026-11-30-three-biggest/verify/referee-N.md (the two entities on N) and
verify/referee-S.md (the two entities on the spectrum). Read the whole report for your entity, and the
part on your sibling's entity where it concerns yours.

Rules:
- Apply every fix in place in your own folder `store/claims/<your-id>/` (entity.md, proof-main.tex,
  check.py), at EVERY level (formal, technical, lay, one-liner, title, extraction note). An OVERSTATED
  verdict means the entity is restated to the weaker true statement the referee gives, everywhere; no
  number or claim may stand at a higher level than the proof text supports. Rebut only with a computation,
  and say so in your fixes file.
- Labels: a clause is "proved" only if its proof is complete in the entity; otherwise "computed" or
  "argued", and a headline that rests on an argued clause is itself argued and says so in the title or
  one-liner. Status `proved` is kept only if what the formal statement asserts as proved is proved.
- Gates you may run (wrap in your flock lock as before): `python -m tp.lint <id> --store store` and
  `python -m tp.checkone <id> --store store`. Do NOT run tp.mutants (the orchestrator runs it centrally
  after the round and returns failures). Do not touch any other store file; no git; no agents.
- Write colony/runs/2026-11-30-three-biggest/findings/fixes-<your-name>.md: each referee point, what you
  changed (or your computed rebuttal), and anything left for Leon.
- Keep it short: this is a fix round, not a second attack. Do not add new clauses beyond what a fix needs.

Orchestrator's rulings and additions, per entity:

## NA: synthesis.audited-scale-relations-under-the-rescaling-that-moves-n-at-fixed-g
- All of the referee's fixes. The coverage statement must be exact: which classes of formulas were read
  one by one, which were sorted by a heuristic (with the counts), how many postulates were read in full.
  No level may say or suggest that no stored relation fixes or bounds N beyond the audited table; clause
  (v) of your own entity and the sibling entity both contain a bound.
- Say in (ii) that the independence from the rank is immediate (each of the two inputs appears in one row),
  and that the content is in the exact family of (i)/(iii).
- Add the general case to (iii) as the referee states it (one constant serves an interval of norms only if
  W' = 0 there, which forces the tree spectrum m_h = M_Z, m_pm = M_W; otherwise the H-family is a family of
  actions, not solutions of one action).
- The closed form of the vacuum value is stated once, in the sibling's entity; cite it there (text
  reference only, no uses edge to an unmerged entity) and remove the duplicate derivation.

## NB: synthesis.de-sitter-rate-and-frozen-point-norm-differ-by-the-vacuum-value-of-the-rung-potential
- The referee rules that your entity changes on the conflict: use the referee's replacement wording for
  the one-liner, (v)(b), Reading (b) and extraction decision (2) (one norm at most for kappa nonzero; every
  norm or none at kappa = 0; an interval only with m_h = M_Z and m_pm = M_W).
- Pin (F) and (Min) to the stored entities the referee names, as premises (uses edges at their versions,
  premise() calls in the checks that rely on them); keep them named.
- Carry the condition m_pm >= M_W to every level where the (121 GeV)^4 floor and the bound on N_dS appear,
  with the unconditional floor beside it.
- Extraction note: "the D-term part is positive at the stored vacuum", not "the stored potential is not zero".
- Label the identification of the record's rate with H_dS as argued.

## SA: synthesis.band-data-of-the-descent-are-free-on-the-stored-postulates-and-no-stored-later-source-supplies-them
Verdict OVERSTATED. Ruling: restate, keeping status proved only for what is proved.
- The proved content is: the two pairs of members; the projection zeta_inf = -(3/2) A0 and the slice
  formulas; the bound on later sources GIVEN (CS). The table of 74 postulates is mechanical. That each of
  the 20 bearing postulates is satisfied by all members is ARGUED, on the collar only, and the formal level
  must say so (tameness of the perturbed wall not examined; the Kasner premises met by a state and rule you
  constructed; (HD) on the perturbed field argued).
- New title in the sense the referee proposes (at most 90 characters; the folder id stays as filed, the
  maintainer may rename at merge). The title must not say "free" or "no source" without the scope.
- "Same state in both members" holds per comoving slice to the stated order only: reword clause (v) as the
  referee says (the stored results on matter second moments do not apply; they are not "unchanged").
- Indifference: say it is tested on the ensemble; list the realisation-level reading (which would force
  zeta to zero) in clause (vi) as a reading not adopted by any stored text, with that consequence.
- Clause (iii): fix the shell and the energy-share bound so they agree (the referee's 2.4e-98 at 8 k_*).
- The check: make the table check consult the store if the check framework allows it (read the status and
  version of each listed id from store/claims/*/entity.md front matter and compare); if the framework
  forbids file reads in a check, say plainly in the entity that equality with the store is verified by a
  scratch script and not by the check.
- Lay and one-liner: say that one member has the measured values put in by hand (an independence model,
  not a mechanism), and state (CS) and the second-order gap wherever the later-source statement appears.
- Novelty: say that the identification of the slice datum with the field of local delays is the stored
  slice and modulation results plus the standard separate-universe statement; only the explicit variant is new.
- "Not covered" list: add a state of the conformal factor (the sibling's hypothesis (Q)) and added content.

## SB: synthesis.weight-zero-scalars-against-the-anomaly-weights-count-order-and-no-stored-source
- All eight referee fixes. In particular: (1) the stored Fact (c) already records that the source's
  solution has no elementary scalar; only the arithmetic with the eight doublet components is new, say so;
  (3) correct the false sentence about fourth-order scalar equations in the store; (4) "the conformal
  factor", not "the one weight-zero variable"; (5) the amplitude 45/w moves to the Reading as computed
  under (A), (E), (S), (Q), leaves the one-liner, and the lay text is qualified; (6) retitle or label "no
  stored source" as argued; (7) label the clause that cites the Thomas operator from memory; (8) the
  comparison with McFadden and Skenderis is of size only.
- (2) The source's other candidate for the thirty-six: the components of the spin-connection field
  strength. In Gauge Theory Gravity that is the curvature operator, a linear map from bivectors to
  bivectors, six by six. Treat it as a candidate with the same test as the others: does it have weight
  zero and the fourth-order equation in the store's terms, and are its thirty-six components independent
  fields (the stored two-condition Einstein result proves the cyclic identity cuts the operators to a
  space of dimension twenty)? A short computed or argued verdict in the entity; do not open a new attack.
- Check the wording you attribute to Turok and Boyle (arXiv:2302.00344) about their two assumptions
  against the paper's body, or reword to what its abstract says.

## EB: synthesis.source-of-the-gravitational-field-what-the-helicity-two-mode-fixes-and-four-models
Referee report: verify/referee-E.md, section on your entity (SOUND WITH FIXES, eight fixes).
- All eight fixes. In particular: (1) the stored two-condition result's (Q) already contains "T the stress
  map of the matter" and its (C) is conservation only: define your own split, (Q') affine in the curvature
  and (C') the whole conserved stress as source, and state every independence claim in those terms, saying
  how they relate to the stored (Q) and (C); (2) model A: (N) holds only after the constant is reset, the
  coupling on the cone then differs observably, "nothing else named" is false (the stored action-with-(R)
  route gives the whole stress with a single field, so the model violates one-field-plus-(R) or locality of
  the source), and for beta > 0 the scalar has negative energy; (3) model B is excluded by that same stored
  route at first order, not only by (U); the step "one generator, so B falls in c h" is argued; (4) model C
  violates (N) as well as (L) (the referee's Yukawa term; recompute it and pin it in the check); (5) (U)
  states the mode expansion over span{1, I_4} on the two-dimensional space; (6) clause (ii) restricted to
  representatives with h(k) = 0; (7) lay level: nothing conditional is called proved, and "passes every
  test the argument can apply" goes; (8) literature as the referee says: credit what the 1965 abstract
  claims; drop or soften the specific use of Deser 1970; cite the classification of cubic spin-two
  deformations for model D (read the abstracts before citing; otherwise flag as from memory).
- The referee checked model D against 201 machine-generated fields in place of your list of 21 (rank 12
  against 13 again): say in the entity that the list of 21 is a hand list and record the wider machine
  check as the referee's, in the extraction note, without changing your check unless it is short to do.
- Your sibling's entity (synthesis.closure-of-the-first-order-gravitational-constraints-with-matter-at-second-order)
  is now filed: its two-species computation excludes your model B under its closure hypothesis, and it
  concedes your points on its hypotheses in its own text. Make sure your Reading does not contradict it:
  say which hypothesis of the closure result supplies what your models show independent (text reference
  only, no uses edge to an unmerged entity).
Your gate lock is /tmp/gate-1.lock.

## EA: synthesis.closure-of-the-first-order-gravitational-constraints-with-matter-at-second-order
Referee report: verify/referee-E.md, the section on your entity (SOUND WITH FIXES, eight fixes) and the
closing section on points 6 and 7. The referee reproduced the count on an engine of its own (rank 35 in 44,
nine-dimensional solution space, unique normal form) and on a wider basis (54 unknowns, rank 44, no new
solution).
- All eight fixes, with the referee's exact wording where given. In particular: (1) Reading and lay level:
  closure without matter does not select the normal form (the referee found that with no matter the
  kinetic and potential terms close independently, C0 = R + lambda K + mu U for any lambda and mu; the one
  constant comes only from matter that carries momentum and stress): state this as a clause or in the
  Reading, credited as found in review, and pin it in the check if it is short; (2) the check must DERIVE
  alpha beta = -g from the matter's energy-energy bracket, not assert it (the referee's surviving mutant:
  flipping the sign of {E, E} = P went unnoticed); (3) state that the ansatz has no couplings of pi to
  matter and no derivative couplings to matter (the referee checked the first kind and parity-odd terms on
  its wider basis: record that as the reviewer's check in the extraction note); (4) clause (vii): the matter
  side of the momentum components is argued, not shown; (5) clause (vi) and lay: c = -1 is matter of
  negative energy density entering with weight one; "the same strength, or not at all"; (6) lay level: the
  brackets are classical; (7) clause (ix) is a normalisation identity, not independent evidence for the
  constant; (8) Teitelboim 1973 and Hojman, Kuchar and Teitelboim 1976 carry the mechanism and were not
  read: say so where they are cited, as prior art for the mechanism.
- Make the Reading agree with the referee's point 6 on how your entity and the sibling's fit together:
  (CON) supplies the first-order source clause the sibling shows independent; closure with (CAN) plays the
  role of the sibling's one-generator hypothesis and derives the response; (LOC2) excludes the sibling's
  models C and D; neither the source clause nor the derivative bound is derived. Text reference by title
  only, no uses edge to an unmerged entity.
Your gate lock is /tmp/gate-0.lock.

## Store-level gates (all six authors), 30 November, after the second pass
The store-wide check at layers 1, 2, 3, 5 (which the entity-level lint does not run) reports on the new
entities; main's baseline has none of these and the pull request must not add any:
- W215 on all six: "proof main never cites premise(s) ...". Every premise pinned under `derivations[].uses`
  must be named with \claimref{id} in proof-main.tex at the place where it is used. If a pinned premise is
  not used by the proof, remove it from `uses` (and its premise() call from the check, if the check does not
  rely on it) and, if it is only context, cite it in the text of the entity without an edge.
- E307 on the audited-relations entity (NA): it "rests on both dark-matter.hyp-u-equal-rank-one-eigenvalues
  and standard-model.premise-ew-equal-weight, which contradict each other". An audit that lists a relation
  does not rest on it: keep as `uses` only the stored results the proofs of your clauses rely on (the D-term
  theorems and whatever the exact family needs); results whose formulas are merely audited are cited in the
  text and the table, with no edge. Find which of your `uses` brings each of the two hypotheses into the
  past cone (python3 colony/labcli.py cone '{"id": "<premise>", "direction": "past"}') and drop the edges
  that are not logical premises until the error is gone.
- W222 on the audited-relations entity (NA): "written outside geometric algebra (Dirac matrices)"; and on
  the source entity (EB): "written outside geometric algebra (a bare imaginary unit)". Translate the wording
  (the store's conventions say how: I_4 or the plane's bivector for a unit; vectors of the spacetime algebra
  for Dirac matrices), or, if the words only name what a stored formula or a source says, reword so the
  check does not read them as use; declare `outside_ga` only if neither is possible.
How to see the store-level result for your entity (about two minutes; serialised by the lock, so expect to
wait your turn; run it only when you believe you are done, at most twice):
    flock /tmp/gate-0.lock python -m tp check --store store --layers 1,2,3,5 --keep-going --author leon > /tmp/store-<your-name>.log 2>&1; grep -n -A2 "<a distinctive part of your id>" /tmp/store-<your-name>.log | head -40
Then rerun lint and checkone on your entity. Two folder ids were renamed centrally after the second pass
(the band-data entity is now synthesis.band-data-of-the-descent-two-models-against-the-postulates-and-later-sources-on-a-scope,
the weight-zero entity synthesis.weight-zero-scalars-against-the-anomaly-weights-the-count-and-the-order-of-the-equation);
the second-pass referees' small fixes were applied centrally to all six entities, so re-read your files
before editing and do not revert those changes. Change nothing else. Reply in under 120 words: what you
changed and the store-level result for your entity.
