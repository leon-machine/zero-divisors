# fixes-TA, run 2026-12-14-shell (fix round, after referee R1)

Both entities: SOUND WITH FIXES. Every fix applied in place; nothing rebutted. Only
`python3 colony/runcheck.py store/claims/<id>/check.py` was run. check4: pending (orchestrator). tp.lint,
tp.checkone and tp.mutants were not rerun either: the notes on mutation below are by reading, not by running.

## Entity 1: synthesis.mass-shell-as-the-zero-divisor-locus-of-the-momentum-symbol-types-n-and-p-and-the-powers-of-one-line

runcheck: 5 of 5 PASS, 0 FAIL.

| R1 fix | what changed | where |
|---|---|---|
| 1 presentation at every level | "in Cl(1,3)" added to the massive part of (iii); (iii) now ends with the sentence that the type is a property of the element and its algebra, type P for k - m in Cl(1,3), type N for k + m e_- in Cl(1,4), the invariant being the stabiliser. Technical: same three sentences. Lay: the referee's sentence ("with one more dimension ... how the momentum is written"). One-liner: the referee's replacement, plus "the invariant being the stabiliser" | formal (iii), technical paragraphs 3 and last-but-one, lay paragraph 3, one-liner |
| 2 clash of L | left and right multiplication are now mu_X and mu'_X (so ker mu_{k-m}, mu_k - m mu'_{e_0}); the stored curvature line keeps L_k; the incidence lines of (vi) are \mathcal{L}_y, with "(written L_x in the stored theorem)". In the proof the auxiliary functional mu(b) became nu(b) | formal setting, (i), (ii), (iii), (v)(a), (v)(f), (vi); proof throughout |
| 3 I_5 reused | (vii) and its proof write u_5 = I_4 e_- ("not a unit, and not the I_5 of clause (iii)") | formal (vii), proof (vii) |
| 4 "identifying" | technical: "the two ideals on which I_5 acts as -I_4 and as +I_4 (related with a sign, never identified)" | technical paragraph 3 |
| 5 lay overstated | the referee's replacement: each such line is one of the vacua on a point's line of vacua | lay paragraph 4 |
| 6 dictionary is a reading | the two sentences left clause (vi) and are in the Reading, prefixed "Read as a dictionary (argued):", with what the reading uses (k as a point; the choice of u_0). (vi) is retitled "The kernel of a null momentum on the incidence line of a point" and names u_0 in the isomorphism. The technical level says "Read as a dictionary (argued)". Note: prior art "celestial sphere ... (Penrose; from memory)" | formal (vi), Reading, technical, proof Reading, note |
| 7 rungs Fact | cited in (iv) ("for null momenta this is already stored: Fact ..., first sentence") and in the proof of (iv). PINNED: rungs.fact-null-momenta-invite-one-rung@7 added to uses, removed from lineage, premise() call added to check_shell_is_the_zero_divisor_locus_of_type_n_and_type_p (the function that tests the sheared partner). The note lists as already stored, not new: the curvature line as the square of the photon line, and the no-go for null momenta; (v)(c) says the same of the curvature line | front matter, formal (iv), (v)(c), Reading, proof (iv), check.py, coverage.yaml |
| 8 postulates | the thirteen postulates are named in the note as entering through the curvature theorem's pin of the first-order theorem, used by no step | note |
| 9 duplication, K6 | the helicity-selection sentence now cites the Reading of the curvature theorem; the note points to the sibling result for the sentence on the hyperbolic plane | Reading, proof Reading, note |
| point (12) wording | "is its homogeneous form" became "is its restriction to W, where Ric = 0; the homogeneous equation alone admits one further direction (clause (ii))" | formal (i)(d) |

Not changed: check values. The only change to check.py is the added premise() call. The new pin's cone (29
entities, foundation postulates only, as computed in the attack round) adds no postulate. I did not recompute the
cone in this round; the count thirteen is R1's trace.

## Entity 2: synthesis.witt-structures-at-a-null-momentum-give-anticommuting-pairs-and-no-canonical-commutator

runcheck: 4 of 4 PASS, 0 FAIL. The id is unchanged; the title is now
"The photon line as the annihilators of one anticommuting pair of the even algebra" (81 characters).

Reduced to what is new, as FIXROUND.md sets out. Numbering kept, (i) to (vi), so that no reference breaks; the
formal level says in its setting which clauses are proved here and which are cited.
- (ii) and (iii) are the theorem, unchanged in content; (iii) is retitled "for one pair of maps" and ends "shown
  for these two maps only".
- (i) one sentence: the partner, k k* + k* k = 1, k k* = Lambda(k), cited to the stored pseudo-inverse proposition
  and to clause (iii) of entity 1 (entity 1 is in lineage, not pinned: no proof step needs more than the two
  one-line identities the proof of (ii) uses, which it states).
- (iv) cited, with its scope: an identity of elements; real values in every Cl(p,q) by the stored trace argument;
  span{1, I_4} values on even elements of Cl(1,3) only; the qualifier [e_0, e_1 e_2 e_3] = 2 I_4 for odd elements,
  with the referee's sentence. The proof keeps only the two lines of the scope.
- (v) cited: the normalisation n_0 . n_inf = +1 is stated, Y(k) = n_inf/2 - k, and that the first paper's
  normalisation writes the same ideal point [k + n_inf/2] (totality (3); the rungs Fact for null momenta);
  "carried along by the rotors because they commute with e_+-; no covariance under translations is claimed".
- (vi) one sentence citing the stored quasi-spin theorem (ii) to (iv), including its canonical case: helicity-zero
  pair modes with a normal channel matrix are canonical on edge-clean vectors.
- Reading: the referee's enumerated first sentence; "as an identity of elements"; the referee's sentence on
  helicity zero, one and "nothing here bears on helicity zero".
- Technical: "generated by the bivectors with the Clifford relation for (.|.)" and the quotient remark.
- Lay: the referee's two sentences (standard algebra; "no pair satisfies the second kind's rule exactly ...").
- Note: rewritten for the reduced content; the fifteen postulates named, thirteen through the curvature theorem's
  pin of the first-order theorem and two through the quasi-spin theorem's pin of the light-ray good-part result.
- One-liner and title match the reduced content.

Pins: removed synthesis.fluctuation-forms-of-the-tower-and-density-wave-bosons-of-the-null-vacuum@1 (its clause
was cut) with its premise() call. Kept, each cited with \claimref in the proof: pseudo-inverse identities,
two-presentations, second-quantisation, Maxwell modes, the curvature theorem (a \claimref was missing from the
proof text and is added), no-CCR in the tower, totality, the quasi-spin theorem. The quasi-spin theorem is
touched by no check; coverage.yaml excuses it under untouched_premises with the reason (cited for clause (vi) and
the Reading). If the orchestrator prefers no citation-only pin, the alternative is to move it to lineage; the
cone then holds thirteen postulates, not fifteen, and the note's count must follow.

Checks: removed check_scalar_part_of_a_product_is_symmetric_in_every_algebra_used (the stored trace argument),
check_completion_supplies_anticommuting_pairs_only and check_pair_mode_over_blocks_of_tower_planes_is_a_quasi_spin
(stored results), and from the first check the Gram table of the four momenta (clause (i), cited). Kept or new:
- check_even_algebra_is_one_pair_with_the_photon_line_as_its_annihilators (clause (ii); same assertions as before
  for (ii), plus k f = 0, the count 12 of nonzero anticommutators of blades, and rank 8 of 1, f, g, B over
  span{1, I_4});
- check_helicity_two_maps_have_no_scalar_bracket (clause (iii); unchanged);
- check_scope_of_the_statement_that_no_commutator_is_a_number (the stated scope of (iv): all 64 pairs of even
  blades, counts (8, 8, 8), and [e_0, e_1 e_2 e_3] = 2 I_4);
- check_normalisation_of_the_reciprocal_of_a_null_momentum (the stated normalisation of (v): n_0 . n_inf = 1,
  Y = n_inf/2 - k = -(k + n'_inf/2) with n_0 . n'_inf = -1, anticommutator values [1, 1, 1, 1]).
Mutation, by reading only: every integer literal inside the two new functions is an asserted value or an index
whose change breaks an equality, except the default F(0) of one .get in the normalisation check and the F(1) of a
blade coefficient in the first check (a sample input); the gate may list those as survivors.

## Proposed maintainer edits arising from the fixes (not applied)
- R1's decision for Leon: why synthesis.first-order-gravitational-field-has-two-free-directions-at-null-momentum-and-four-constraints
  carries dark-matter and horizon premises in its cone; both entities name them as unused.
- Entity 1's note names the sibling result on the reciprocal on points for the sentence of clause (E); if that
  entity's id changes, the note's id must follow.
