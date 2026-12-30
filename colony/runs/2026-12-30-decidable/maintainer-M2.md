# Maintainer M2, run 2026-12-30-decidable: decisions D3 and D4 (the rung doublets' curvature couplings)

Model: Claude Fable 5.2. Gate lock 0. Scratch: work/M2/recompute.py (exact arithmetic on the stored check
modules; floats only in its last section, for sizes).

## Part 1. SURVEY (written before any edit)

### 1.1 What the decision changes, in one paragraph
Until 30 December the stored reading of the rung doublets' curvature couplings was the tree reading: all four
invariant couplings zero (decision 10 of 9 November 2026 for the one coupling; read as "all four zero" in the
record of 9 December). D4 replaces it by the conformal point, (xi_N, xi_m, xi_8, xi_9) = (1/6, 0, 0, 0), the one
point the one-loop flow of the new running result fixes. This is a reading adopted by decision and not a
derivation: the stored actions have no curvature term at all (that sentence of the tree-level result stays true),
and the running fixes the conformal point only at one loop, under its hypotheses (L), (A), (Z). It also undoes
Leon's decision of 20 December 2026 (note on the trace-anomaly count: "the tension is recorded and neither
reading is changed"): the tension is now resolved in favour of the value hypothesis (A) of the trace-anomaly
theorem uses.

### 1.2 B recomputed on the stored content (exact; work/M2/recompute.py)
- The curvature form. With the stored forms of the four-couplings check (and, independently, the forms the
  running check builds from the geometric product), F = phi . xihat . phi with xihat = xi_N Hess(N) + xi_m
  Hess(m) + xi_8 Hess(Re Q) + xi_9 Hess(Im Q); the traces of the four Hessians on the eight real components are
  8, 0, 0, 0. At the conformal point xihat is exactly (1/6) times the identity, so every one of the eight
  components has weight 1 - 6 xi = 0, not only their sum.
- The weights, rederived from the stored L^2 term -(mu/2 + s^2) per state (running result, clause (i)): real
  scalar 1 - 6 xi, Weyl field 1, gauge vector -4 at gauge parameter one (two helicity states; the quartet drops,
  stored). Same as the stored B result uses.
- B = 16 n_g + 12 (-4) + tr(1 - 6 xihat) = 16 n_g - 48 + 8 (1 - 6 xi_N).
  At n_g = 3: **B = 8 at the tree reading, B = 0 at the conformal point**, under the energy cut-off and under
  the heat-kernel cut-off at gauge parameter one alike (Landau gauge, heat-kernel cut-off: -12). B does not
  depend on xi_m, xi_8, xi_9 (traceless forms; checked on a grid). "B = 0" is confirmed, not taken on trust.
- As a function of the generation number: tree reading B = 16 n_g - 40 (zero at no integer); conformal point
  **B = 16 (n_g - 3), zero exactly at three generations.**
- Matching to Newton's constant, Lambda^2 = 12 pi M_P^2 / B: (3 pi/2) M_P^2 at B = 8; **no matching cut-off
  exists at B = 0.** What the stored induced-coupling result then gives for the weak-scale content alone
  (its clause (iii)(a), already stated for B = 0): the logarithmic remainder is positive, so 1/G_ind < 0 at
  this order; sizes with stored central values (floats): loop term -1.3e-33 M_P^2 at Lambda = M_P, the
  doublets' tree term -(4 pi/3) v^2 = -2.54e5 GeV^2 = -1.7e-33 M_P^2; both of the wrong sign for gravity.

### 1.3 Other exact numbers that carry the doublets' coupling
| Quantity | tree reading | conformal point |
|---|---|---|
| induced coefficient B, three generations, gauge parameter one | 8 | 0 |
| zero of B in the generation number | none (16 n_g - 40) | n_g = 3 (16 (n_g - 3)) |
| mixing of the normal pair with the first-order field, sigma_0^2 = lam^2 (xi_8^2 + xi_9^2) | 0 | 0 |
| mixing on the neutral unit, c_h = -lam (xi_N - xi_m); f_0 = 1 - (xi_N - xi_m) lam^2 | 0; 1 | -lam/6; 1 - lam^2/6 |
| one-loop slope 16 pi^2 dX/dt | L (-1/6, 0, 0, 0), not zero; xi_8 + I_4 xi_9 at -4 z | 0 for all four |
| Euler weight of the content under hypothesis (A); alpha pi^2 | doublets outside (A): 1008; 7/40 | 1016; 127/720 |
| decay rate of the curvature oscillation into the doublets, factor (1 - 6 xi)^2 | 1 | 0 |
| heating coefficient c/pi^3, Standard Model bath and a copy | 1519247/82944000 (c = 0.56793) | 4552621/248832000 (c = 0.56729), lower by 5120/4557741 = 0.112 percent |
| long-range coefficient of the bound-on-derivatives result (units G/(pi r^2)) | 34/5 | 296/45 |
| Kasner index 3 - sqrt(6 xi) at the isotropic point | 3 | 2 (blue; the window needs X_N in [1.356, 1.381]) |

### 1.4 Entities that state or use the tree reading or B = 8
Classes: H = holds the reading; C = casualty (a stored conclusion or figure that no longer follows at the stored
reading); R = relabel only (mathematics stands, a sentence calls the tree value "the stored reading");
P = parametric (both values already in the statement; only which one is the content's changes); U = unaffected.

1. synthesis.curvature-couplings-of-the-linear-rung-field-and-the-normal-pair-mixed-with-the-first-order-field@1
   (H). Says: four couplings, "the store fixes none of the four"; "nothing stored fixes xi_8, xi_9"; the
   counter-model of op.einstein-from-the-field-theory needs xi_8 or xi_9 nonzero on the pure D-term. Under the
   conformal point: sigma_0^2 = 0, beta_0 = 0, so the counter-model is absent at the stored reading (computed at
   three D-term samples: the mixing vector is -(lam/6) on the neutral unit only, an eigenvector of the mass
   matrix at M_Z^2, so it lies in the range of the mass matrix, which is the clause as restated on 9 December).
   Stability: the conformal point is fixed by the one-loop flow, so xi_8, xi_9 are not generated there (X = 0
   gives dX/dt = 0; the tree reading gave slope -4 z). Limits: by decision, not derived; one loop; (L), (A), (Z);
   in components with unit kinetic form, while with both family couplings the stored vacuum moves at one loop
   and which directions then mix is not decided (the gradient of F at the conformal point is (1/3) of the
   field value itself, so the mixing direction is the radial one at whatever the vacuum is; that it is massive
   there is not computed). The logical statement of the result (the pinned first-order results and Premise
   (TT) do not imply the clause) is untouched: a reading is not a premise. ACTION: version 2, D4 applied here.
2. synthesis.one-loop-running-...-about-the-conformal-point@1 (new; R). Formal level calls (-1/6, 0, 0, 0)
   "the stored tree reading". ACTION: wording outside the formal level only (dated paragraph at the technical
   level, lay sentence, note), version kept.
3. synthesis.attachment-modules-give-sakharov-weights-cancelling-at-three-separate-generations@4 (C). Its Scope
   paragraph (decision of 9 November) says the cancellation "is not a statement about the series' content",
   whose doublets "carry xi = 0 at tree level ... the stored reading", so "B = 8 ... and it does not vanish".
   At the adopted reading B = 0 on the content: the scope sentence is false as a description of the store.
   Clauses (i) to (v), proof and checks do not involve it. ACTION: Scope restated, version 5.
4. synthesis.no-single-curvature-coupling-serves-the-sakharov-zero-and-the-kasner-tilt@1 (C in its Reading).
   Clauses (i) to (iv) are arithmetic and stand (B = 8(1 - 6 xi): 0 at 1/6, 8 at 0; the conformal value gives
   index 2). The Reading says the tree value "is the stored reading", that the zero at three generations is
   "not of the content, on which B = 8", and that the one-field reading "contradicts the stored tree-level
   value 0". At the adopted reading: the content has the zero, not the matching (which needs xi < 1/6) and not
   the tilt (index 2 against the window near -0.035). The no-go itself (no one coupling gives zero and tilt, or
   matching and tilt) is unchanged. ACTION: Reading restated, version 2.
5. synthesis.capacity-and-sakharov-readings-leave-the-generation-number-free@2 (C in one sentence of (iv) and
   in its technical and lay summaries). Says: "At alpha = 1 and the stored tree-level reading xi_R = 0 of the
   rung doublets, B = 16 n_g - 40: 8 at n_g = 3, and zero at no integer"; lay: "on the collection's own
   tree-level value of that coupling there is no cancellation at any number of families". At the adopted
   reading B = 16 (n_g - 3): the cancellation falls at exactly three on the content. The result's conclusion
   (the two leads do not fix the generation number) then rests on one leg only, its argued Reading that no
   cited stored result asks the coefficient to vanish. The table of eleven variants is unchanged (it already
   lists "conformal coupling in the Feynman gauge: {3}" and "minimal coupling: none"). ACTION: sentence and
   summaries restated, version 3. FOR LEON: the Sakharov zero at three generations is now a property of the
   stored content; it still fixes nothing unless a premise asks B = 0.
6. synthesis.krein-quartet-drops-...@3 (P). Clause (iv): B = 8(1 - 6 xi_R), "zero at xi_R = 1/6 ..., 8 at xi_R
   = 0, alpha = 1"; Reading: "the stored cancellation holds if the doublets are conformally coupled". Nothing
   false; the content's case is now the first. No change; listed for the report.
7. synthesis.series-content-induces-a-newton-coupling-only-through-an-unfixed-cut-off@2 (P, with one casualty
   of use). Clause (iv): "If B > 0 ... (for B = 8, Lambda^2 = (3 pi/2) M_P^2)" is conditional and stands; at the
   adopted reading the content's case is clause (iii)(a) (B = 0: 1/G_ind < 0 at this order, below 1e-31 M_P^2).
   The matching example is no longer the content's. No change here; its two users are items 15 and 16.
8. synthesis.heating-coefficients-across-curvature-couplings-and-on-the-chains-bath@1 (C, small). Says "At the
   stored reading of the doublets' coupling, xi = 0 on both sides, this is the stored 0.5679" and gives the
   conformal value as the alternative (lower by 5120/4557741, 0.11 percent; floors by 0.03 percent; margins
   2.2 and 1.5 unchanged). The two cases swap. ACTION: restated, version 2.
9. dark-matter.coefficients-floors-they-give-what-gravity@7 and
   dark-matter.seeding-gravity-floor-dark-towers-temperature@6 (C, small; core region). They state their
   coefficients "from a bath of the Standard Model's content with zero curvature couplings": c between 0.5679
   and 0.5680, floor between 6.6 and 6.7e-4; mean energies 7.873 T, 7.890 T, 7.889 T. True as stated (the
   coupling is named). At the adopted reading c = 0.56729 (between 0.5672 and 0.5673), the floors move by the
   factor 0.99972 (6.6 to 6.7e-4 and the stored 1.23e-3 unchanged at their stated precision), and the scalar's
   mean energy moves inside the stated bracket [7.66, 7.89]. Smallest change: a dated note naming the adopted
   reading and the 0.11 percent. NOT edited (core region, the statement names its coupling); reported.
   synthesis.gravitational-pair-production-from-the-operator-source-at-first-order@2 (R): "with xi = 0",
   "the datum of the stored reading xi = 0". Dated note only.
10. synthesis.end-of-the-curvature-squared-stage-for-the-stored-content-and-premise-r@1 (status conjectured; C,
    the largest). Headline: "through its eight scalar components at the stored coupling xi = 0" the radiation
    field begins at T_r = 7.0e9 GeV, 9.4 to 9.9 times the cap 7.3e8 GeV of Premise (R), N_0 = 53.9, n_s = 0.963;
    clause (v): "the stage with the stored content at its stored coupling, the premise and the cap cannot all
    be kept". At the adopted reading the stored coupling is the case of its clause (vi): (DR1) gives nothing,
    the decay goes through (DR2) with a bracket that is not derived, 52.4 < N_0 < 53.2, **T_r between 2.0 and
    4.5e8 GeV, 0.27 to 0.62 of the cap**, n_s between 0.9618 and 0.9625. So the contradiction with Premise (R)
    read as a bound on T_r is gone; what its Reading says of (vi) stays (the plasma passes through about 4e11
    GeV before H = Gamma if it thermalises at once, argued, so the premise's purpose is still exposed). Of the
    "four things" its Reading lists as what can give, D4 gives up the third. ACTION: restated, version 2.
11. synthesis.curvature-squared-stage-of-the-anomaly-corrected-equation-at-negative-free-coefficient@1 (R with
    a consequence). Reading: under (A) and (E) alone the stage is not followed by the radiation field; "The
    cited theorem already notes that the doublets at their stored tree-level curvature coupling fall outside
    (A)". At the adopted reading the doublets are inside (A) at tree level, so the only stored departures from
    (A) are interactions and masses: the exit to a radiation field now rests on (DR2) and (DR3) alone (argued in
    that result, not proved). Dated note; formal level not changed.
12. synthesis.trace-anomaly-leaves-no-exact-radiation-field-at-a-tame-wall@1 (R; helped, not harmed). Its
    numbers already take the doublets conformal (1016, alpha = 127/(720 pi^2)); the caveat "At the stored
    tree-level coupling xi = 0 the doublets fall outside (A) ... 1008, alpha = 7/(40 pi^2)" no longer applies.
    Dated note. note.synthesis.trace-anomaly-count-is-one-towers-and-the-doublets-coupling@1: its remark (2)
    records the tension "by Leon's decision of 20 December 2026 ... neither reading is changed"; D4 resolves
    it. Dated note there. synthesis.weight-zero-scalars-against-the-anomaly-weights-...@1 (U): uses 1016 and
    1008 both, says the weight does not depend on the coupling where the scalar curvature vanishes.
13. synthesis.de-sitter-rate-and-frozen-point-norm-differ-by-the-vacuum-value-of-the-rung-potential@2 (C in
    its hypothesis). Hypothesis (Min), no term in the field strength, is introduced as "the stored tree-level
    reading" and the two hypotheses as "each the content of stored statements". (Min) is no longer the stored
    reading; with xi_N = 1/6 the functional has the term -(1/2) F R with F = v^2/6 at the vacuum, which rescales
    the gravitational coefficient by f_0 = 1 - v^2/(6 Mbar_P^2), a relative 1.7e-33 (float), and shifts the
    vacuum by a relative order H^2/m_h^2 (argued, not computed). Clauses (i) and (vi) are "proved given (F),
    (Min)" and stay so; their exact forms ("zero exactly when V* = 0") are statements under (Min), no longer at
    the stored reading. No stated number moves. ACTION: restated (what (Min) is), version 3.
14. synthesis.plateau-stage-of-copied-scalars-...@1 (R): "the stored reading of the doublets' coupling is xi = 0
    at tree level ... the store fixes none of them". Its point (a large coupling is put in from outside) holds
    at 1/6 as at 0. Dated note.
15. synthesis.bound-on-derivatives-as-a-low-energy-statement-first-order-family-and-its-logarithms@1 (C of
    use). Clause (b) of its Reading takes "the cut-off of the stored induced-gravity result, Lambda^2 = (3 pi/2)
    M_P^2", the B = 8 matching, for its bounds |c_W| <~ 2.2, |c_R| <~ 0.1 (1 - 6 xi_R)^2. At the adopted reading
    no cut-off is fixed by matching (its own next sentence covers this: "where B <= 0 no coefficient 1/G is
    induced and G enters through (N) alone"); the logarithm (about 282) moves little for any cut-off of order
    M_P; the R^2 logarithm vanishes at 1/6, so c_R keeps only its free constant; the long-range coefficient is
    296/(45 pi) = 2.09, not 34/(5 pi) = 2.16 (both are in its statement). Not owned beyond the value used;
    NOT edited; reported with the smallest change (a dated note: the cut-off of (b) is an assumed scale of order
    M_P, no longer the content's matching value).
16. synthesis.d-term-level-free-at-fixed-n@1 (C of use, one clause). Clause (iii) lists among the stored
    relations that hold in both of its models "the induced Newton coupling ... matches G in each through its
    own cut-off" (its proof: "for B > 0"). At the adopted reading B = 0 on the content and no cut-off matches;
    the relation asserts nothing. Its conclusion (no stored relation fixes xi G) is not weakened. NOT edited
    (not an entity that states the doublets' coupling); reported, smallest change: restate that item of (iii)
    as conditional on B > 0 and note that at the stored reading it is empty.
17. synthesis.tree-level-curvature-couplings-stay-blue-at-the-isotropic-kasner-point@5 (U for its conclusion).
    "The stored actions give xi = 0 at tree level" is a statement about the actions and stays true. Its
    conclusion covers 1/6 (the dictionary's first reading at the conformal weight; index 2). The window
    [1.522584375, 1.548079215] is a fit to data and does not move. Dated note that the stored reading is no
    longer the tree value. synthesis.kasner-approach-coupled-modes-...@4,
    synthesis.red-tilt-criterion-...@1, synthesis.kasner-hidden-scale-coupled-scalars-stay-blue (U): no
    doublet coupling is used; the blue verdicts hold at 1/6 (4 nu^2 = (lam - 1)^2 + 1 <= 5 < 9).
18. synthesis.one-loop-closure-of-the-rung-field-d-term-action-and-the-two-family-couplings@1,
    synthesis.fields-that-can-mix-with-the-first-order-gravitational-field-and-the-null-pole@1,
    synthesis.first-order-field-with-one-scalar-mixing-in-two-frames@1,
    synthesis.mirror-stress-sources-the-shared-connection-...@1,
    synthesis.decay-through-the-shared-metric-heats-a-mirror-copy-equally-...@1,
    synthesis.light-ray-recurrence-test-verdict-on-generations-is-set-by-the-scalar-content@1,
    synthesis.seeding-remainder-excludes-perturbative-pati-salam@3 (U): parametric in the coupling or
    independent of it; none calls a value the stored reading.

### 1.5 Open-problem records that state or use the tree reading or B = 8
- op.curvature-coupling-across-subjects: source, statement ("the tree-level value xi_R = 0, the stored
  reading"), known (10 November: "on the content B = 8"; 18 November: "the two stored readings, 0 and 1/6";
  9 December: "to be read as all four zero"; 30 December: "The status is not changed"), attack items 2 and 3,
  success. Text in records-M2.md (D3: settled).
- op.einstein-from-the-field-theory: known ("The doublets' curvature coupling xi_R is an open datum"; the 30
  December paragraph), two attack items. Text in records-M2.md.
- op.qft-structural-inputs (the generation number): "The induced-gravity lead ... the zero still moving with
  the scalars' curvature coupling"; "The capacity and induced-gravity leads are closed negatively". At the
  adopted reading the zero sits at three on the content. Not mine to write in full; a sentence is offered in
  records-M2.md, section "Other records that lag".
- op.descent-state-and-spectrum: prices (2) and (4) of the curvature-squared stage ("the doublets at their
  stored tree-level coupling xi_R = 0 ... 9.4 to 9.9 times the cap"). Sentence offered in the same section.

### 1.6 Earlier decisions of Leon's that D4 replaces
- Decision 10 of 9 November 2026 (the tree-level value 0 is the stored reading; the zero at three generations
  is a property of the attachment modules only; B = 8 on the content).
- The reading of 9 December 2026 ("to be read as all four zero").
- Decision of 20 December 2026 (the tension between hypothesis (A) and the tree reading recorded, neither
  reading changed).
None of the three is contradicted silently: each entity that records one is listed above.

## Part 2. WHAT WAS DONE (after the survey)

### 2.1 Entities changed in substance (version raised; amendments entry, two credit entries and a dated maintainer note each)
| Entity | Version | What changed |
|---|---|---|
| synthesis.curvature-couplings-of-the-linear-rung-field-and-the-normal-pair-mixed-with-the-first-order-field | 1 -> 2 | D4 applied here. New clause (vii) (the conformal point: trace statement, mixing -lam/6 on the neutral unit only, in the range of the mass matrix, f_0 = 1 - lam^2/6, beta_0 = 0), proved, with a proof paragraph and a seventh check function; a paragraph stating the adopted reading and what kind of statement it is; a paragraph on what it does to the model; one sentence of the Reading reworded. Clauses (i) to (vi) untouched. |
| synthesis.attachment-modules-give-sakharov-weights-cancelling-at-three-separate-generations | 4 -> 5 | Scope paragraph restated: the cancellation holds on the content at the adopted reading (B = 0, was 8). |
| synthesis.no-single-curvature-coupling-serves-the-sakharov-zero-and-the-kasner-tilt | 1 -> 2 | Reading restated: the content has the zero, not the matching, not the tilt; the coupling beyond tree level is derived at one loop. |
| synthesis.capacity-and-sakharov-readings-leave-the-generation-number-free | 2 -> 3 | Clause (iv): B = 16 (n_g - 3) at the adopted reading, zero exactly at three; the Reading says the verdict now rests on one ground; one check line added. |
| synthesis.heating-coefficients-across-curvature-couplings-and-on-the-chains-bath | 1 -> 2 | Which of its two computed values is at the stored reading (0.5673, not the stored 0.5679). |
| synthesis.end-of-the-curvature-squared-stage-for-the-stored-content-and-premise-r | 1 -> 2 (status conjectured, unchanged) | Dated formal note: the case at the stored reading is clause (vi); the clash with Premise (R) is a statement about the tree-level value. |
| synthesis.de-sitter-rate-and-frozen-point-norm-differ-by-the-vacuum-value-of-the-rung-potential | 2 -> 3 | Hypothesis (Min) is no longer the stored reading; dated formal note on what stands and what is not computed. |

### 2.2 Wording only (version kept; dated paragraph at the technical level and a maintainer note; formal level, proofs, checks untouched)
synthesis.one-loop-running-of-the-four-curvature-couplings-...-about-the-conformal-point (also a lay paragraph
and a closing sentence of the one-liner); synthesis.curvature-squared-stage-of-the-anomaly-corrected-equation-
at-negative-free-coefficient; synthesis.trace-anomaly-leaves-no-exact-radiation-field-at-a-tame-wall;
note.synthesis.trace-anomaly-count-is-one-towers-and-the-doublets-coupling;
synthesis.plateau-stage-of-copied-scalars-...; synthesis.gravitational-pair-production-from-the-operator-source-
at-first-order; synthesis.tree-level-curvature-couplings-stay-blue-at-the-isotropic-kasner-point;
synthesis.krein-quartet-drops-...; synthesis.series-content-induces-a-newton-coupling-only-through-an-unfixed-
cut-off; synthesis.bound-on-derivatives-as-a-low-energy-statement-...; synthesis.d-term-level-free-at-fixed-n;
dark-matter.coefficients-floors-they-give-what-gravity; dark-matter.seeding-gravity-floor-dark-towers-temperature.
In these thirteen the formal level still contains a phrase such as "the stored tree-level coupling" or uses the
B = 8 matching; the dated paragraph says how to read it. Raising their versions to reword the formal level is
left as a decision (not forced: no clause of theirs is false as mathematics).

### 2.3 Casualties, for Leon (what each says, why it no longer follows, what was done)
1. B = 8 on the content (attachment-modules@4 Scope; no-single@1 Reading; record of 10 November). Now B = 0.
   Restated in both entities; record text in records-M2.md.
2. "The zero of B misses every integer at the stored coupling" (capacity@2 (iv), its lay level, the record of
   op.qft-structural-inputs). Now B = 16 (n_g - 3): the Sakharov zero sits at exactly three generations on the
   stored content. The lead stays closed only because no stored premise asks B = 0 (argued). Restated in the
   entity; a sentence for the record is offered. This reverses the sense of decision 10 of 9 November.
3. The matching of the induced coupling to Newton's constant at Lambda^2 = (3 pi/2) M_P^2 (series-content (iv),
   example for B = 8). Not available at B = 0; the content's case is (iii)(a): 1/G_ind negative at that order,
   about -1.3e-33 M_P^2 from the loop at Lambda = M_P and -1.7e-33 M_P^2 from the doublets' tree term (floats).
   Two users lose that ground: bound-on-derivatives (the cut-off of its clause (b); its bounds |c_W| <~ 2.2,
   |c_R| <~ 0.1 then hold for an assumed Planck-order cut-off; its long-range coefficient is 296/(45 pi) = 2.09,
   not 34/(5 pi) = 2.16) and d-term-level-free-at-fixed-n (one item of clause (iii), "matches G in each through
   its own cut-off", is empty at B = 0; its conclusion does not use it). Dated notes only; NOT restated.
4. "The stage with the stored content at its stored coupling, Premise (R) and the cap cannot all be kept"
   (end-of-stage@1 (v); T_r = 7.0e9 GeV, 9.4 to 9.9 times the cap; N_0 = 53.9; n_s = 0.963). At the adopted
   reading: T_r between 2.0 and 4.5e8 GeV (0.27 to 0.62 of the cap), 52.4 < N_0 < 53.2, n_s between 0.9618 and
   0.9625, on a rate bracket that is not derived. The clash is gone; the exposure of the premise's purpose
   (plasma near 4e11 GeV before H = Gamma, argued) stays. Restated by a dated formal note. The record of
   op.descent-state-and-spectrum (prices (2), (4)) lags; a sentence is offered.
5. Hypothesis (Min) of the de Sitter rate result as "the stored reading". Kept as a named hypothesis; the
   adopted reading rescales the gravitational coefficient by about 1.7e-33 and shifts the vacuum by order
   H^2/m_h^2 (argued, not computed). No number moves. Restated.
6. The stored heating coefficient 0.5679 (and the floors) as the value at the stored reading. At the adopted
   reading 0.5673, lower by 5120/4557741 = 0.112 percent; floors lower by 0.028 percent (6.6 to 6.7e-4 and
   1.23e-3 unchanged at stated precision). Heating result restated; the two dark-matter entities and the
   pair-production result carry dated notes only.
7. Leon's decision of 20 December 2026 (tension between hypothesis (A) and the tree reading recorded, neither
   changed): ended by D4 in favour of (A)'s value. The trace-anomaly numbers (1016, alpha = 127/(720 pi^2)) are
   now those at the stored reading; noted on the theorem and on the note entity.
Not casualties: every tilt result. The doublets stay blue at 1/6 (index 2, against 3 at the tree value); the
window [1.5225, 1.5481] is a fit to data and does not move; at the adopted reading the window is not reached at
any scale at one loop (X = 0 is fixed), with no numerical integration and on every branch of the quartics.

### 2.4 The counter-model of op.einstein-from-the-field-theory
Removed at the stored reading: sigma_0^2 = 0, beta_0 = 0 (proved, clause (vii), three D-term samples in the
check). Stable under the flow at one loop: X = 0 gives dX/dt = 0, so xi_8, xi_9 are not generated (from the tree
reading they are, slope -4 z). Limits stated in the entity and the record: removed by a decision, not by a premise
or a derivation, so the independence statement stands; one loop, under (L), (A), (Z); with both family couplings
the vacuum moves at one loop and the mixing direction is then the radial one, whose mass there is not computed.

### 2.5 Checks
- runcheck: four-couplings 7 of 7 pass (one new function); capacity 4 of 4 pass (one new line).
- tp.lint on each of the twenty entities touched: 0 errors, 0 warnings.
- tp.mutants on the two changed check functions: ok (survivors are sample inputs).
- `flock /tmp/gate-0.lock python3 -m tp check --store store --layers 1,2,3 --keep-going --author leon`
  (work/M2/check-l123.log): 12 errors, all E206 on entities of the other two maintainers, edited while this
  check ran (dark-matter.premise-mirror-deposit-thermal-in-conserved-charges, hawking.joint-j3-s-wave-reduction,
  hawking.premise-i-interface-identification, neutrino.rank-one-seesaw-ordering-sum-double,
  one-relation.imported-indifference-instrument, scrambling.indifference-structural-premise-series,
  synthesis.horizon-channels-of-scalar-dirac-and-maxwell-fields-are-two-dimensional,
  synthesis.imported-euler-class-of-oriented-vector-bundles,
  synthesis.lightest-neutrino-mass-on-the-real-texture-with-no-120,
  synthesis.mirror-conversion-stationarity-deposit-sensitivity-and-the-charge-term,
  synthesis.no-120-excludes-hierarchical-second-stage, pred.no-neutrinoless-double-beta). None on an entity of
  this pass; 0 warnings. Layers 1 to 3 report no pin-version finding; the pins below still lag.

### 2.6 Dependants to repin (pin only; no content change needed beyond what this pass made)
- four-couplings 1 -> 2: synthesis.one-loop-running-...-about-the-conformal-point (uses clause (i), unchanged).
- attachment-modules 4 -> 5: synthesis.series-content-induces-..., synthesis.light-ray-recurrence-test-verdict-
  on-generations-..., synthesis.trace-anomaly-leaves-no-exact-radiation-field-..., synthesis.krein-quartet-
  drops-..., synthesis.weight-zero-scalars-against-the-anomaly-weights-..., synthesis.capacity-and-sakharov-...,
  synthesis.one-loop-running-..., synthesis.no-single-curvature-coupling-... (all use clauses (i) to (iv),
  unchanged).
- no-single 1 -> 2: synthesis.heating-coefficients-... (content already brought up to date here).
- capacity 2 -> 3: synthesis.no-single-curvature-coupling-... (uses the arithmetic of (iv), unchanged).
- heating 1 -> 2, end-of-stage 1 -> 2, de-sitter-rate 2 -> 3: no pinning dependants.

### 2.7 For Leon
1. The Sakharov zero at three generations is now a property of the stored content (B = 16 (n_g - 3)). Nothing
   stored asks B = 0, so it fixes nothing; whether to register it as a test or leave it as a recorded
   coincidence is his call.
2. Induced gravity from the weak-scale content now has no quadratic term and a negative 1/G at logarithmic
   order: the route gives no G at all on the stored content, and the B = 8 matching used as a scale in two
   results (item 3 above) has no ground. Restate those two results (version + 1 each), or leave the dated notes?
3. The thirteen wording-only entities keep a stale phrase in their formal level; reword there with a version
   bump, or leave the dated notes?
4. The adopted reading is fixed at one loop only and by decision; two things would test it and are not done: the
   two-loop flow at the conformal point, and the mass of the radial direction at the vacuum moved by both
   family couplings.
5. The curvature-squared stage now meets the inequality of Premise (R) only through a literature rate with a
   bracket that is not derived (0.0070 <= s <= 0.029); a derivation of s from stored couplings would be the
   next computation there.

## Part 3. FIX ROUND (after verify/RM2.md, fixes F1 to F16)

All sixteen applied. Where the referee gave wording it is used as given.

| Fix | Entity | What was done |
|---|---|---|
| F1 | four-couplings v2 (formal, technical) | "from the tree reading both are" is now "the combination xi_8 + I_4 xi_9 is, when both family couplings are present"; the technical sentence on "the two dangerous couplings" follows. |
| F2 | four-couplings v2 (check, proof) | The sample lambda = 3 (f_0 = -1/2, outside (V)) is replaced: the new check function has its own samples, lambda = 2, 3/2, 1, with f_0 = 1/3, 5/8, 5/6, and asserts lambda^2 < 6; the proof says so. The six earlier functions and their samples are untouched. |
| F3 | capacity v3 (proof) | The line for B = 16 n_g - 48 at the adopted reading added; "stored tree-level value" and "open datum" dated. |
| F4 | heating v2 (proof) | The sentence on "the stored readings" replaced. |
| F5 | end-of-stage v2 (formal note) | The clause "which the tree-level value imposed at any one scale does not" deleted. |
| F6 | end-of-stage v2 (one-liner) | "on a rate bracket that is not derived" added. |
| F7 | end-of-stage v2 (clause (v), note, proof) | delta between 0.0171 and 0.0176 is "at the fixed N_0 of (iii); about 0.0169 when N_0 is solved again (floating point)". The proof's "changes this in the fourth digit" replaced (N_0 falls by about 0.75, T_r rises as N_0^(-3/2)); its "that coupling is the stored reading" dated. My own check of the figure, by the scaling of the matching equation: delta = 0.01731 at fixed N_0, N_0 shift -0.756, delta = 0.01694 solved again. |
| F8 | de-sitter-rate v3 (proof) | "by (Min), the stored tree-level reading" is "by (Min), the form of the stored actions". |
| F9 | synthesis.d-term-level-free-at-fixed-n | **Version 1 -> 2** (restatement; amendments and two credit entries). Clause (iii): "where the induced coefficient B is positive, the induced Newton coupling ... matches G in each through its own cut-off (at the stored reading of 30 December 2026 the weak-scale content has B = 0 and that result asserts no relation)"; the same condition in the proof. Conclusion and checks unchanged; status proved. |
| F10 | synthesis.bound-on-derivatives-as-a-low-energy-statement-... | **Version 1 -> 2** (restatement). Judged not parametric enough to leave: clause (b) of the Reading takes the content's matching cut-off, the value for B = 8, as its scale. (b) now gives its figures at both readings: at 0, |c_R| <~ 0.1 and the mass bound of a third of the reduced Planck mass, cut-off (3 pi/2) M_P^2; at 1/6, s_R = 0, (Nat) allows no c_R^0, the bound is 0, models of type C are excluded under (L) and (Nat) at every finite mass, |c_W| <~ 2.2 unchanged, B = 0 so the cut-off is assumed and the formula 5 B Lambda^2/(148 L) does not apply. The dated technical paragraph corrected likewise ("keeps only its free constant" was wrong). |
| F11 | dark-matter.seeding-gravity-floor-dark-towers-temperature v6 (note) | "No stated figure changes" replaced: a produced scalar's mean energy is 7.890 T in place of 7.873 T, a copy's 7.890 T in place of 7.889 T; floor unchanged (prefactor still between 1.225 and 1.226e-3). Recomputed here: 7.87298 and 7.88932 at zero couplings, 7.88958 for both at the conformal point. |
| F12 | dark-matter.coefficients-floors-they-give-what-gravity v7 (note) | Added: the stated c = 0.568 reads 0.567 and the quoted 7.889 T reads 7.890 T; floor 6.6e-4 unchanged (6.6207e-4 becomes 6.6189e-4). |
| F13 | record | records-M2b.md, item 1. |
| F14 | synthesis.decay-through-the-shared-metric-... v1 | Dated technical paragraph and maintainer note: at the stored reading 52.4 < N_0 < 53.2 (clause (vi) of the cited result, bracket not derived); comparison with 26 and 5 e-folds unchanged. Version kept. |
| F15 | record op.qft-bosons-and-the-rung-field | records-M2b.md, item 3 (source, known, one attack item). |
| F16 | synthesis.first-order-field-with-one-scalar-mixing-in-two-frames v1 (technical) | "was an open datum until 30 December 2026"; maintainer note. Version kept. |

Also in records-M2b.md: the Einstein record's attack sentence "From the tree reading they run with slope" corrected
as in F1, and two sentences for the settled paragraph (the mean energies; the two results restated for the
matching).

### Versions raised in the fix round, and pins
- synthesis.d-term-level-free-at-fixed-n 1 -> 2. Its two dependants were moved to @2 by hand, as the fix-round
  instruction allows for versions raised now: synthesis.de-sitter-rate-and-frozen-point-norm-... and
  synthesis.number-n-free-at-fixed-d-term-level-on-the-stored-relations. Neither uses the restated item (no
  mention of the induced coupling in either statement or proof), so pin only.
- synthesis.bound-on-derivatives-... 1 -> 2. No entity pins it.
No other pin touched.

### Not raised, and why (for Leon to overrule)
- The two dark-matter entities: their formal levels give the figures "for a bath of the Standard Model's
  content with zero curvature couplings", so the figures are true as stated and are not asserted at the stored
  reading. At the stored reading they read 0.567 (not 0.568), 7.890 T (not 7.873 T, 7.889 T); floors unchanged
  at stated precision. If the mirror's stored c is to be the value at the stored reading, both need version + 1
  and their ten pinning dependants a repin.
- decay-through-the-shared-metric: its formal Reading quotes 53.8 to 53.95 correctly from clause (iii) of the
  cited result; that clause is no longer the case at the stored reading. Dated note only, as the referee asked.

### Correction to Part 2
Section 2.2 said that in the thirteen note-only entities no clause is false as mathematics. That was wrong for
d-term-level-free (one item of clause (iii), now restated) and too weak for bound-on-derivatives (now restated).
It holds for the other eleven. Section 2.3, casualty 3, and section 2.7, question 2, are answered by these two
restatements. In 2.4 and in records-M2.md "from the tree reading they are [generated], slope -4 z" should read
"the combination xi_8 + I_4 xi_9 is, with both family couplings present".

### Checks after the fix round
- runcheck and tp.lint on the twelve entities touched in this round: every check function passes; 0 errors, 0
  warnings.
- `flock /tmp/gate-0.lock python3 -m tp check --store store --layers 1,2,3 --keep-going --author leon`
  (work/M2/check-l123-fix.log): 3 errors, 0 warnings. The three are the expected E206 on entities new in this
  pull request and not of this pass (synthesis.imported-euler-class-of-oriented-vector-bundles,
  synthesis.outcome-selector-as-data-beside-the-state-two-models-and-the-state-of-later-rungs,
  synthesis.outcome-selector-on-two-spacelike-records-order-dependence-and-the-datum-it-needs). Nothing else.
