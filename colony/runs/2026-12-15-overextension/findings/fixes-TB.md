# fixes-TB: fix round, run 2026-12-15-overextension

Entity: synthesis.dewitt-form-on-integer-logarithmic-scales-modulo-2-is-the-blade-form (version 1, not yet
accepted; id and title unchanged). Files touched, all inside its own folder: entity.md, proof-main.tex,
check.py, coverage.yaml. No other store file touched, no git state change.
Entity 1 is cited everywhere under its new id,
synthesis.kasner-bounces-and-axis-relabellings-integer-fractional-linear-maps-and-a-line-model.

## Fixes applied (source: verify/R1.md sections 7, 8, 9, 11, 12 and FIXROUND.md)

1. Pin of entity 1 (R1 section 8; FIXROUND "TB: entity 2").
   - entity.md: `derivations[main].uses` gains `<new id>@1`; `lineage.motivated_by` gains the new id.
   - formal (iii): the duplicated statement "s_a is the identity on Lambda/2Lambda" is cut to a citation:
     "The bounce s_a is the identity on Lambda/2Lambda (Theorem \claimref{new id}, clause (iii)(b)); its
     class is the radical, S(a) = {1,2,3}, and its blade is the pseudoscalar, which is central". The sentence
     on the image of the group (six permutations) cites the same clause.
   - proof (iii): both steps cite \claimref{new id} (iii)(b); proof (iv)(e) cites its clause (i).
   - check.py: `premise("<new id>")` in
     check_stored_law_is_the_identity_modulo_two_and_the_axes_fix_the_map (the one function that relies on
     the fact; it still recomputes it in this entity's coordinates, pinned to the identity matrix).
   - technical and extraction note say the fact is stated in the result filed alongside and is not new here.
2. "Group of signed directions" is true and empty (R1 section 7).
   - formal (iii): the referee's sentence added verbatim: "Any three vectors whose classes span
     Lambda/2Lambda give the same group, and the group does not fix the signature (the generators of
     Cl(1,2) give an isomorphic one), so this is no statement about the walls."
   - formal (v): the same qualifier for d vectors and Cl(1, d-1).
   - proof (iii): proof for any spanning set in any d >= 2 (products give every blade up to sign; the polar
     form is not zero, so two spanning blades anticommute and give -1); signature by the stored clause (viii).
     proof (v): d and 2 - d lie in one of the classes {0,2}, {4,6}, {1}, {5}, {3,7} modulo 8 for every d.
   - check.py, new pinned values: all 168 ordered spanning triples of classes for d = 3 generate a group of
     order 16 (`spanning_triples_group_orders() == (168, [16])`); the Gauss sums of the blade forms of
     Cl(1, d-1), d = 3..10, are 0, -4, -8, -8, 0, 16, 32, 32, those of Cl(d,0).
   - technical: "as do the blades of any three vectors that span the lattice modulo 2".
3. The lattice (FIXROUND "Both entities"; R1 section 12). No level says a lattice is chosen any more.
   - formal (iv)(e): "The reflections do not determine the lattice." -> "So the reflections alone do not single
     out Lambda. The three Taub lines do, up to scale (Theorem \claimref{new id}, clause (i)): the integers
     come from the axes, and the lattices of (d) and the vector a/2 are other things read on Lambda, on which
     the agreement of (i) is lost."
   - technical: "And the lattice is a choice: ..." -> "The lattice itself is not chosen: the three Taub lines
     fix it up to scale, so the integers come from the axes. But the agreement belongs to that lattice and not
     to what else can be read on it: ...".
   - lay: "it changes if the whole-number grid is chosen differently" -> "it belongs to the whole-number grid
     of the three axes: on the smaller grids spanned by the bounce vectors alone, or by perpendicular unit
     steps, it is lost."
   - one-liner: "depends on the lattice" -> "is lost on the sublattices of the curvature vectors and of an
     orthonormal frame".
   - extraction note: same correction, with the sentence that the integers come from the axes.
4. The scale (FIXROUND "Both entities"). Searched all four files for "exactly in the normalisation",
   "scale ... chosen": no occurrence. The entity only states its convention Q = G/2 = -C as notation (the same
   as entity 1) and makes no claim that a dictionary needs it. Nothing to change.
5. Prior art (R1 section 7): cut "chapter 5" and "Damour and Hillmann 2009 for the rank 3 algebra"; "is the
   generalized spin representation of the maximal compact subalgebra of a Kac-Moody algebra and its extended
   Weyl group" -> "is of the kind studied as generalized spin representations of the maximal compact
   subalgebras of Kac-Moody algebras"; Hainke, Koehl and Levy marked "of which the introduction was read in
   the maintainer's session"; technical level reworded to match.
6. "Root" (R1 section 7): formal now reads "is called a root here (the word is used for both signs)"; the note
   says the usage is wider than the literature's.
7. Past cone (R1 section 9): the referee's sentence added at the end of the extraction note.
8. Method wording (R1 section 11): "The question tested, put before computing:" -> "Tested:".
9. Names and "velocities" (R1 section 8): the referee offers a retitle OR "(velocities)" in the formal
   setting. Applied the second: the setting now reads "Lambda = Z^d, the integer points of the space R^d of
   velocities of the logarithmic scales", says that for d = 3 it is the setting of entity 1 and gives the
   dictionary (t_l, L, s_1 there are eps_l, Lambda, s_a here; the note adds that m here is e there);
   technical and one-liner say "integer velocities". Title and id left as they are, so that no link changes;
   if the maintainer prefers the retitle, the referee's text is "The DeWitt form on integer velocities of
   logarithmic scales modulo 2 and the blade form" (85 characters).
10. coverage.yaml: clauses of the two changed functions updated (the 168 triples; the pinned clause of
    entity 1; the Gauss sums of Cl(1, d-1)).

## Rebuttals
None. One remark on fix 2, with its computation: the referee's "any three vectors whose classes span give the
same group" is confirmed exhaustively (168 ordered spanning triples, every group of order 16) and is proved
for every d in the proof; "does not fix the signature" is proved for every d through d and 2 - d modulo 8 and
pinned by the eight Gauss sums.

## Check
python3 colony/runcheck.py store/claims/synthesis.dewitt-form-on-integer-logarithmic-scales-modulo-2-is-the-blade-form/check.py
-> 5 of 5 PASS (0.5 s). Premises touched: the blade form, the signed directions, the wall-matter result, and
entity 1 under its new id (in the function for clause (iii)).
check4: pending (orchestrator). Not run here: tp.lint, tp.checkone, tp.mutants, check4, validate_draft.
Note for the central gates: the new literals are expected values (168, 16, the eight Gauss sums); the loop
bounds stay at module level.
