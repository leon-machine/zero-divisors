# Daily campaign, 13 December 2026 to 2 January 2027

Leon, 13 December 2026: "For the next three weeks set up a daily task to tackle outstanding problems and new
ideas in the physics graph. Tackle 3 ideas at a time. Look for promising routes, cross-pollinations, and
consider ideas from outside the graph. Work towards resolving the biggest, most impactful ideas long term. The
usual validation should occur and pull requests created."

This file is the campaign's memory. Each day's run reads it first and updates it last. Runs are
colony/runs/YYYY-MM-DD-daily, one pull request per day, titled "Daily run YYYY-MM-DD: ...".

## Long-term threads, ranked by impact (ranking of 14 December; revise when the picture changes)

1. Einstein's equations from the field theory (op.einstein-from-the-field-theory, op.derive-loc-and-r-loc)
   and the gravitational field at null momentum (op.gravitational-field-at-null-momentum, Premise (TT)).
   Why first: it is the series' central claim, that the gravitational and quantum sides are two charts of one
   algebra. Every tested route still needs the whole-stress clause (C'), the bound on derivatives (Q'), and a
   bosonic step for the two free directions ((TT), reduced on 13 December to hypothesis (AF)).
2. Positivity of values and the Born rule (op.positivity-of-values, op.outcome-selector-premises).
   Why second: the measurement account rests on Premise (P), which is assumed. The open fork is which
   projectors can label a record.
3. The interacting Standard Model as quantum fields (op.qft-non-abelian-gauge-fields,
   op.qft-loops-and-renormalisation, op.qft-bosons-and-the-rung-field). Why third: the dynamics exists at one
   loop under named hypotheses; the interacting charge, two loops and the Higgs sector's one-loop closure are
   open, and each has sharp exact tests.
4. The number N (op.the-number-n). Free on the audited scope; two numbers where the premise has one.
5. The state of the descent and the primordial spectrum (op.descent-state-and-spectrum,
   op.deposit-state-is-hadamard). No mechanism stored; several negative results; the negative settlement by
   two models is the reachable target.
6. The matter asymmetry (op.matter-asymmetry-origin). Conditional inheritance of B - L is stored; washout and
   completeness are open.
7. The 207 (op.non-gaussian-completion). Needs a selection rule for a non-Gaussian frozen vacuum; no
   reachable daily step found yet.

## Day 1, 14 December 2026 (run 2026-12-14-daily)

Ideas taken.
- I1 (thread 1, idea from outside the graph): Deser's self-coupling iteration carried out in Gauge Theory
  Gravity.
- I2 (thread 2, step on an open problem): the flag-sector form of the record hypothesis at three modes and at
  four.
- I3 (thread 1, cross-pollination): whether the commutator on the conformal spinors is forced by covariance
  and positivity.

Achieved (four new entities, all proved, all transport-absent, all SOUND WITH FIXES by the blind referee,
fixes applied).
- I1: synthesis.self-coupling-in-the-frame-map-is-a-taylor-identity-of-the-polynomial-density. In the frame
  map e = h-bar^{-1} the gravitational density is a polynomial (degree two in e, at most two in Omega); the
  parts of degree one to four obey d/de_0 L_n = d/df L_{n+1}; the iteration stops after two steps; the frame
  derivative of the density is -det(e) times the contracted Einstein map.
- I2: synthesis.flag-sector-frequencies-at-three-modes-are-linear-on-the-even-subalgebra and
  synthesis.flag-sector-weights-at-four-modes-linear-and-blind-to-one-form-per-block. At three modes every
  rational ray and frame of a block comes from a flag, so additive flag-sector frequencies are linear. At four
  modes flag sectors span 70 of 72 dimensions and miss e1e2e3e4 and f1f2f3f4.
- I3: synthesis.number-bracket-on-the-conformal-spinors-reduced-to-a-positive-star-form. Invariant real forms
  on the conformal spinors are the symmetric part S (signature (4,4)) and the antisymmetric part A of the
  reversion form; a covariant number bracket is the Clifford algebra of S or the commutator algebra of A; a
  positive star form with the whole conformal algebra acting unitarily excludes the first; for the second the
  conformal energy is a sum of squares, |E| >= 1, with the sign of the bracket's constant.

What failed, and why.
- I1 saves no premise. The iteration is Taylor's theorem for any function of background plus field, so it
  needs the hypothesis that they enter through their sum (BG), a choice of stress among those differing by
  identically conserved terms, the bound on derivatives, and matter through the frame map. The registered test
  K1.2 could not fail as worded (the stored stress is defined as the quadratic part of the Einstein map). The
  iteration does not exclude the stored models A, C, D; model D's self-source is the field derivative of a
  cubic curvature density (found, not stored).
- I2 does not derive (P). Dependence of a frequency on the projector alone, across flags, is of the strength
  of the conclusion, and the recording premise grants neither weights nor every rational flag. At four modes
  flag-sector weights do not fix the state: a state and a non-positive functional share all of them.
- I3 does not derive the palatial relation. "A number-valued bracket of one sign" (NB) and "states positive
  for a star commuting with the conformal algebra" (ST) are hypotheses. With the adjoint of a split the
  anticommutator has positive modules; trilinear relations of every order have positive covariant modules.
  (ST) moves the positive norm of (AF) to the storey; it does not remove it. It reaches (AF) only with (SQ),
  the identification of the free part of the gravitational field with the Fock space over the helicity-two
  modules, which is not built.

Kill conditions: K1.1 not fired; K1.2 not fired (could not as worded); K1.3 fired (reduced); K1.4 fired.
K2.1, K2.2 not fired (K2.2 sharpened: coarse sectors need context-independent weights too); K2.3 applied
(relocation); K2.4 second prong fired, first prong not. K3.1 not fired under (NB2), (NB3), (ST), fired outside
them; K3.2 fired; K3.3 reduced, (TT) in no cone; K3.4 not fired.

## Next steps per thread

Thread 1, the storey and (TT).
- (SQ): construct or refute an equivariant isomorphism between the polynomial solutions of the free
  first-order curvature (stored counts (n+1)(n+5), degree at most 5) and the helicity +2 and -2 modules of the
  positive polarisation. This is the one constructive step between the storey and (AF).
- The scope statement on trilinear relations (Green's ansatz of order p on the conformal spinors: positive,
  covariant, energy at least p, bracket not a number for p >= 2). Proved for one degree of freedom in
  colony/runs/2026-12-14-daily/work/B/i3_green.py; write the check on the conformal spinors and file it.
  Then ask whether "order one" can be replaced by masslessness of the one-particle modules.
- Modules with a second factor: compute the anticommutator lift tensored with a module of positive energy
  for the conformal spinors exactly (argued only so far).
Thread 1, Einstein.
- The self-coupling iteration is exhausted. Move to the hypotheses it leaves: test whether (BG) follows from
  displacement and rotation gauge covariance of the stored definition; prove or refute that an identically
  conserved symmetric map, quadratic in the first-order field with two derivatives in all, is the first-order
  Einstein map of a quadratic field (then the self-source is unique within the derivative bound up to a
  redefinition).
- Model D as a cubic curvature density: the published causality argument on cubic terms (Camanho, Edelstein,
  Maldacena, Zhiboedov 2014; to be read first) becomes a statement about a named density. An outside idea for
  the bound on derivatives.
- The unrun test of day 1: the density with the pseudoscalar part of the curvature contraction (same vacuum
  equations? a contact term with spin?).
Thread 2, the Born rule.
- Five modes: the part flag sectors do not see (dimension at least 20), and whether linearity survives.
- Context-independence across flags is the real residue: look for it in the superselection premises.
- Whether any stored structure makes f1f2f3f4 a record label (it converts the adjoint of the split into the
  reversion; the same pair of forms as in I3).
- The sign over Q at four modes (a lemma on two quadratic forms; import or prove).

## Backlog of candidate ideas (one line of reason each)

- Thread 3: two-loop vacuum polarisation by extension of distributions, sharp test beta_1 = 4 (record item;
  exact arithmetic; scheme independent).
- Thread 3: the one-loop mass of the normal pair with finite parts (decides the restated gravitational-variable
  clause beyond the leading logarithm; shared by threads 1 and 3).
- Thread 3: the current algebra of the gauge factors along a generator beyond the band (Sugawara parts are
  stored; the interacting charge is the open item).
- Thread 5, outside idea: the spectrum as a response (holographic cosmology, McFadden and Skenderis; Afshordi
  and others 2017). A quick flag to check first: the stored stress two-point count 296 against what the
  published fits need. Ends at once if the count is far too small.
- Thread 5: negative settlement by two deposits that satisfy every stored premise and differ in band data
  (record item of 24 November; partly done on 30 November).
- Thread 4: re-read hawking.helicity-lift-joints-itemised against version 5 of (J3) (a dependency the record
  flags; routine but blocks the mode-space side of the six claims on N).
- Thread 4, cross-pollination: on the Clausius route a vacuum value of the rung potential shifts the source
  by a multiple of the identity and is absorbed in the integration constant; make the argued remark of
  30 November a reviewed result with the phase-transition caveat (only differences of vacuum values gravitate).
  Partly stored already (synthesis.einstein-route-makes-n-initial-data); small.
- Thread 6: washout of B - L through the Majorana element with and without Premise (R) (record item (b)).
- Thread 1: the modular flow of the matter field theory as the source of (N+) and (Loc) (record item; no
  daily step identified yet).
- Thread 1, cross-pollination noted on day 1: I1 and I3 have one shape. In both, the nonlinear or quantum
  structure follows only after a statement that two things enter through one object (background plus field;
  one bracket on the conformal spinors). Ask whether the field-space premise (FS) can be stated so that it
  covers both.
- Thread 7: no step identified; revisit after op.pair-sector-current.

## Decisions waiting for Leon

From day 1 (pull request "Daily run 2026-12-14"; answer in a comment there):
1. Storey premise. Adopt "the algebra generated by the conformal spinors is a star algebra with a number
   bracket of one sign, with states positive for a star that commutes with the conformal algebra"? It would
   make the imported palatial relation a consequence and carry the positive norm of every attached field.
   Recommendation: not yet; decide (SQ) first, since without it the premise does not reach (TT).
2. Record "order one" ((NB1), a number-valued bracket) as a named hypothesis in the note of
   field-theory.twistor-attachment. Recommendation: yes.
3. Conventions: one sentence, the sign of the bracket's constant c is the relative sign of I_7 and right
   multiplication by I_6 and is the sign of the conformal energy; the stored attachment has c > 0.
   Recommendation: yes.
4. Einstein record: mark the attack item of 24 November (self-coupling) as closed with outcome "reduced", and
   name (BG) beside (Q') and (C'). Recommendation: yes; (BG) named separately, since it and (FS) are not shown
   to imply one another.
5. Add to the stored four-models result the sentence that model D's self-source is -2 times the field
   derivative of (1/3) Tr(R[h]^3), with the 256-sample check (a new sentence in a clause; version raised).
   Recommendation: yes.
6. Born record: word the record hypothesis as (FF) (frequencies on flag sectors, a function of the projector
   alone, additive within each flag); do not extend the recording premise to say every rational flag is the
   flag of a measurement; keep the flag-sector form as a statement of what records can see, not as a
   replacement for (P). Recommendation: as stated.
7. Import the lemma on two quadratic forms (Finsler 1937, non-strict form), after reading the source, so that
   "a non-negative flag-sector weight of four modes is the restriction of a state" becomes a clause.
   Recommendation: import after reading; until then it stays argued.
8. A stored companion on trilinear relations (order p) once its check on the conformal spinors is written.
   Recommendation: yes; planned for a coming day unless you say no.
9. Pointers in four stored entities (wording only): field-theory.twistor-attachment,
   synthesis.attachment-conformal-energy-is-generated-by-z, synthesis.second-order-stress-of-the-first-order-
   gravitational-field, synthesis.additive-weights-on-the-even-projectors-are-linear-from-three-modes-on.
   Recommendation: yes.
10. Tooling note for the brief: a circularity check with the cone tool is made by id at limit 5000; restated
    Facts carry the status proved. Recommendation: add to colony/BRIEF.md.

Still open from run 2026-12-13-tt-top-down (pull request #83, merged without comments): its decisions 1 to 6
((TT)'s wording; one postulate covering the photon and this mode; an energy hypothesis; two imports; relabel
clause (vi) as proved; restate the statistics theorem for every degree). Day 1's decision 1 is a candidate
for its decision 2.

## Notes for later runs

- The layer-4 cache in the repository is keyed to another Python version than the workspace's (3.13), so a
  full `tp check` reruns every check: about two hours and a half on two CPUs. Start it first, before the
  attack round, and let it finish; the final check is then incremental.
- WebFetch refuses constructed arxiv.org/abs URLs; ar5iv links returned by WebSearch work.
- The cone tool truncates at its default limit and must be read by id, not by status.
