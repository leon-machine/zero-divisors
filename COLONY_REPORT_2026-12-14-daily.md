# Report, run 2026-12-14-daily

First day of the daily campaign Leon asked for on 13 December 2026 (three ideas a day until 2 January 2027;
the campaign log is colony/runs/daily-campaign.md).
Method: three ideas and twelve kill conditions registered before computation (RUN.md, commit 515ecd7d); one
constructive and one adversarial attacker (Claude Fable 5.2); one blind referee (Claude Opus 5.5); one fix
round; gates rerun centrally.

## What was achieved, plainly
Three routes were tested and none removes a premise. Each ends in a theorem that says exactly what the route
needs.

Self-coupling does not give Einstein's equations for free: in the right variable the gravitational density is
a polynomial and the iteration closes in two steps, but the iteration is Taylor's theorem and holds for any
density that depends on background plus field through their sum. Frequencies on the record labels that the
recording premise names give the Born form at three modes if they depend on the projector alone, which is an
assumption as strong as the conclusion; at four modes they no longer fix the state. On the conformal spinors
the commutator is forced once one assumes a number-valued bracket and states positive for a star that the
whole conformal algebra respects; the positive norm that Premise (TT) needs is thereby moved to the storey,
not removed.

Four new entities, all proved, all transport-absent, all SOUND WITH FIXES with the fixes applied. No open
problem is settled, no status changes.

## The three ideas

### I1. Self-coupling in Gauge Theory Gravity (idea from outside the graph; op.einstein-from-the-field-theory)
Result: REDUCED, NOT DERIVED.
Entity: synthesis.self-coupling-in-the-frame-map-is-a-taylor-identity-of-the-polynomial-density (proved;
transport-absent; referee: SOUND WITH FIXES).
- Proved: the adjugate identity det(e) e^{-1}(A) = e^T(A I) I^{-1}; with the frame map e = h-bar^{-1} the
  density det(h-bar)^{-1} R/2 is a polynomial, quadratic in e and of degree at most two in Omega, for
  arbitrary Omega; with e = e_0 + f the parts of degree one to four satisfy d/de_0 L_n = d/df L_{n+1}, the
  first-order equation is the frame derivative of a divergence, and the iteration stops after two steps; the
  frame derivative of the density is -det(e) times the contracted Einstein map.
- The agreement with the stored second-order stress follows from that identity and tests nothing: the stored
  stress is defined as the quadratic part of the Einstein map.
- Hypotheses the iteration needs, none stored: (BG) background frame and field enter only through their sum;
  (ST1) the divergence part is kept and the source is this stress and not one differing by an identically
  conserved term; (L2) the bound on derivatives; (M) matter enters through the frame map. (BG) and the
  field-space premise (FS) are not shown to imply one another. In the variable h-bar the density is not a
  polynomial and the rule does not stop (one-line proof).
- Adversarial side (findings, not stored): the self-source of the stored model D is -2 times the first-order
  field derivative of (1/3) Tr(R[h]^3) (two-line proof, 256 exact samples), so "the equations come from a
  density" does not exclude it; the iteration does not distinguish models A, C, D. The four papers (Deser 1970
  and 2009; Padmanabhan 2004; Butcher, Hobson and Lasenby 2009) were read through ar5iv and abstract pages, not
  verbatim; none is a premise.
- Kill conditions: K1.1 not fired; K1.2 not fired and could not fire as worded; K1.3 fired; K1.4 fired.

### I2. Flag-sector frequencies (step on an open problem; op.positivity-of-values)
Result: A RELOCATION OF (P), faithful at three modes only.
Entities:
- synthesis.flag-sector-frequencies-at-three-modes-are-linear-on-the-even-subalgebra (proved; transport-absent;
  SOUND WITH FIXES). In Cl_Q(3,3) every rational ray of either block of the even subalgebra is the vacuum of a
  rational flag adapted to the split, and every rational orthogonal frame of a block is the sector set of one
  flag. So a function on flag-sector projectors, with values in a vector space over Q, that depends on the
  projector alone and adds within each flag (hypothesis (FF), not stored) is linear on the even subalgebra;
  with non-negativity it is the restriction of a state of (P).
- synthesis.flag-sector-weights-at-four-modes-linear-and-blind-to-one-form-per-block (proved; transport-absent;
  SOUND WITH FIXES). In Cl_Q(4,4) the flag-sector projectors span 70 of the 72 dimensions of the self-adjoint
  even elements and miss e1e2e3e4 and f1f2f3f4; the functionals <(1 + c f1f2f3f4) x>_0 have the trace's
  flag-sector weights for every c, are states for |c| <= 1 and are not positive for |c| > 1. Every additive
  flag-sector weight is the restriction of a linear functional, unique up to those two elements (proved from
  the three-mode entity, which it pins). That a non-negative one is the restriction of a state is argued only.
- What is not gained: dependence on the projector alone, across flags, is of the strength of the conclusion;
  the recording premise grants neither weights nor every rational flag.
- Kill conditions: K2.1 and K2.2 not fired (K2.2 sharpened: coarse sectors must carry context-independent
  weights too); K2.3 applied; K2.4 second prong fired (the state is not fixed), first prong not fired.

### I3. The bracket on the conformal spinors (cross-pollination; op.gravitational-field-at-null-momentum)
Result: REDUCED, NOT DERIVED.
Entity: synthesis.number-bracket-on-the-conformal-spinors-reduced-to-a-positive-star-form (proved as a
conditional theorem; transport-absent; SOUND WITH FIXES).
- Proved: on the conformal spinors Cl^+(2,4)P the real bilinear forms invariant under the conformal algebra
  are spanned by the symmetric part S (signature (4,4)) and the antisymmetric part A of the reversion form;
  the commutant is span{1, right I_6}.
- Proved under (NB), a star algebra generated by the conformal spinors with a covariant number-valued bracket
  of one sign: the algebra is the Clifford algebra of aS or the commutator algebra of I_7 cA, the palatial
  relation in real form.
- Proved under (ST), states positive for a star commuting with the whole conformal algebra: the
  anticommutator is excluded (S is indefinite; a lifted boost has eigenvalue 2; energies 0, +-1/2, +-1). For
  the commutator the conformal energy is (1/4c) times a sum of eight squares: |E| >= 1 in every such module,
  with the sign of c; in the positive polarisation E = |s| + 1 + n for c > 0, the energies of the stored
  attachment (comparison computed).
- What the hypotheses leave out: with the adjoint of a split (commuting with the compact part only) the
  anticommutator has positive modules; trilinear relations of order p have positive covariant modules with
  energy at least p (findings, proved for one degree of freedom, not stored); modules with a second factor are
  argued only.
- For (AF) of the last run: (ST) is a positivity assumption of the same kind, placed on the storey where it
  would serve every attached field. It reaches (AF) only with (SQ), the identification of the free part of
  the gravitational field with a Fock space over the helicity-two modules, which is not constructed. (TT) is
  in no past cone; the five comparison-only pins were moved to lineage in the fix round, so the cone holds the
  four foundation postulates and no other, and neither (P) nor the imported palatial Fact.
- Kill conditions: K3.1 not fired under the hypotheses, fired outside them; K3.2 fired ((NB1) is a
  hypothesis); K3.3 reduced; K3.4 not fired.

## Referee (blind, Claude Opus 5.5): verify/R1.md
All four SOUND WITH FIXES; the run's three verdicts confirmed as the right ones. Recomputed by an own route:
dimension 2 of invariant forms and of the commutant, signature (4,4), the boost eigenvalue, the minimal
polynomial t(t^2 + 1/4)(t^2 + 1) with multiplicities 6, 4, 4, 1, 1, the bound |E| >= 1; the adjugate identity
on all sixteen blades for a non-symmetric map and the sign and factor of the frame derivative; three rays and
a frame at three modes; rank 70 from twelve flags and a negative value at four modes. Twelve perturbations,
eleven caught; the twelfth removed a step that is redundant on that input.
Fixes applied in the fix round (findings/fixes-A.md, fixes-B.md): "bounded below" corrected to "non-negative"
for the anticommutator's energy; comparison-only pins moved to lineage (E1, E2), so stated and derived ledger
agree; the stored stress is at r = 0; the test of the stored stress said to be automatic at every level; (BG)
and (FS) not ordered; a proof that the rule does not stop in h-bar; (FF) with values in a vector space; (H3)
of the four-mode entity replaced by a pin to the three-mode entity. Orchestrator: the definition object moved
out of `uses` on the self-coupling entity (W209); the four-mode entity's ledger sentence set to
transport-absent to agree with the build.

## Maintainer work done (routine)
- Accepted the four entities (policy: SOUND WITH FIXES, fixes applied, final gate clean).
- store/open_problems.yaml: one dated paragraph in `known` of op.einstein-from-the-field-theory,
  op.positivity-of-values and op.gravitational-field-at-null-momentum, recording the results with the
  referee's corrections. No statement, status, attack or success text changed.
- Nothing else in the store changed: no existing entity, premise or convention.

## Decisions for Leon (none applied)
1. Storey premise ((NB) and (ST) as a premise, making the palatial relation a consequence). Recommendation:
   not yet; decide (SQ) first.
2. Record (NB1), "order one", as a named hypothesis in the note of field-theory.twistor-attachment.
   Recommendation: yes.
3. Conventions sentence: the sign of the bracket's constant is the relative sign of I_7 and right I_6 and is
   the sign of the conformal energy. Recommendation: yes.
4. Mark the self-coupling attack item of 24 November closed with outcome "reduced"; name (BG) beside (Q') and
   (C'). Recommendation: yes.
5. Add the model D sentence (a cubic curvature density) to the stored four-models result, version raised.
   Recommendation: yes.
6. Word the record hypothesis as (FF); do not extend the recording premise; keep the flag-sector form as what
   records can see, not as a replacement for (P). Recommendation: as stated.
7. Import the lemma on two quadratic forms (Finsler 1937) after reading the source. Recommendation: yes, after
   reading.
8. A stored companion on trilinear relations of order p, once its check on the conformal spinors exists.
   Recommendation: yes.
9. Wording-only pointers in four stored entities (listed in findings/attack-A.md and attack-B.md, "What the
   maintainer would change, exactly"). Recommendation: yes.
10. Brief: cone checks are made by id at limit 5000. Recommendation: add to colony/BRIEF.md.
The six decisions of run 2026-12-13-tt-top-down are still open.

## Next steps per thread
- Storey and (TT): build or refute (SQ); file the trilinear scope statement; compute a second-factor module.
- Einstein: test whether (BG) follows from gauge covariance of the stored definition; uniqueness of the
  self-source within the derivative bound; model D against the published causality argument on cubic terms.
- Born rule: five modes; context-independence across flags in the superselection premises; whether f1f2f3f4
  can be a record label.

## Gates
All four entities: tp.lint 0 errors (one timing note, L409, on one check of the bracket entity under load);
tp.checkone 7/7, 5/5, 3/3, 7/7; tp.mutants no function flagged weak; check4 0 errors, 0 other findings
(gates/final-E1.log to final-E4.log). Past cones at limit 5000, read by id: the four foundation postulates and
no other; (TT), (P) and the imported palatial Fact in none; the self-coupling entity rests on the definition
of the gauge fields alone.
Whole store, all six layers, in this workspace: baseline on main 0 errors, 15 warnings (baseline.log; a
from-scratch layer 4, 2554 entities, about two and a half hours on two CPUs because the repository's layer-4
cache is keyed to another Python version); final check with the four entities and the record paragraphs 0
errors, the same 15 warnings, none on a new entity (final-check.log: layer 4 ran 4 entities, replayed 2554).
No existing entity changed, so nothing to repin (I305: 0 dependants). Build: 2558 entities, 9238 edges, 0
errors; layout, site and lock rerun; unit tests 468, OK (unittests.log).
About 1.4M subagent tokens (attackers 0.45M and 0.48M, referee 0.32M, fix round the rest).

## Literature (prior art only, never a premise)
Read in session through ar5iv or abstract pages, not verbatim: Deser, Gen. Rel. Grav. 1 (1970) 9
(arXiv:gr-qc/0411023); Deser, arXiv:0910.2975; Padmanabhan, arXiv:gr-qc/0409089; Butcher, Hobson and Lasenby,
arXiv:0906.0926. From memory: Lasenby, Doran and Gull 1998 (the density); Green 1953 (trilinear relations);
Finsler 1937 (two quadratic forms); the decomposition of products of a finite module with modules of positive
energy.
