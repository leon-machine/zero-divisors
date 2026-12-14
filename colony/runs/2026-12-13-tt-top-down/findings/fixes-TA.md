# fixes-TA: fix round on entities 1 and 2 (referee R1: SOUND WITH FIXES for both)

Every fix of verify/R1.md and FIXROUND.md was applied in place. No rebuttal. Only colony/runcheck.py was run.

## Entity 1: synthesis.free-first-order-gravitational-curvature-is-the-helicity-two-field-with-one-line-per-null-momentum

1. Constant-coefficient operator (referee point (1)). Formal, after the display defining R[h]: the referee's
   sentence added (the first-order curvature of the stored gauge field is a homogeneous second-order operator
   in h with constant coefficients by linearisation about hbar = id, Omega = 0; used here and not re-derived).
   Same sentence in proof (i) and a line "Used and not re-derived" in the technical level.
2. Scope of "nothing else" (point (3)). Formal (vi) is now headed "Plane waves of nonzero momentum: nothing
   else" and states the result for one plane wave, then for superpositions (tempered solutions whose Fourier
   transform vanishes near k = 0, momentum by momentum, with x-dependent displacements), and says the polynomial
   solutions of (vii) are the solutions supported at k = 0 and are not covered. Reading and technical: the
   referee's replacement sentence. One-liner: "with nothing off the cone" -> "and a plane wave of non-null
   momentum is a displacement". Lay: "plane wave", "any other nonzero momentum". Proof (vi): opening sentence
   naming the class.
3. The sign sigma (point (2)). Proof (v): "computed at the sampled momenta" replaced by the general proof
   (sigma = -1 at k = omega(e_0 + e_3), m = e_1, e_2; sigma depends only on k ^ m_1, k ^ m_2, so it is unchanged
   by m_j -> m_j + c_j k, by rescaling k and by rotors; rotors commuting with e_0 reach every right-handed
   frame). Formal (v) now says m_1, m_2 orthogonal to e_0 for the handedness statement and that sigma is
   unchanged under m_j -> m_j + c_j k. Check: new assertion that sigma equals minus the determinant of
   (m_1, m_2, spatial momentum over frequency) at the four null momenta (helper `handedness`); coverage.yaml
   line added.
4. Penrose Fact. The call premise("hawking.imported-penrose-transform") is dropped from the count check and
   the pin hawking.imported-penrose-transform@3 is dropped from `uses`: no clause uses the Fact. It is still
   named, by reference only, in the Reading (argued); the proof's Reading paragraph and the extraction note say
   it is named for the Reading only.
5. Title nit: "as the helicity-two field" -> "as a helicity-two field" (64 characters). The id is unchanged.

runcheck: 6 of 6 PASS.

## Entity 2: synthesis.premise-tt-reduced-to-free-field-states-of-positive-norm-on-the-free-first-order-curvature

1. Lay overclaim (d): "The answer is: everything except the first step. Suppose only ..." replaced by the
   referee's two sentences; "leaves less to choice but is no weaker" -> "leaves less to choice but asks for
   more".
2. Formal (vii) (b): the referee's sentence, "(AF) is strictly stronger than (TT) as stored: ...". Same
   statement in the technical level, the one-liner and the extraction note.
3. "Commutator with constant 1" (a): replaced in (vii) by "the commutator and not the anticommutator ((AF1)
   admits only these two, with values normalised to +-1)"; the one-liner now says "the commutator and not the
   anticommutator".
4. Technical (c): "once locality, covariance and a cyclic vacuum are required of the free part, (TT) contains
   no choice beyond ...".
5. Clause (iv), translation invariance (point (6)): "Across momenta, among forms diagonal in the momentum (as
   invariance under translations requires)"; proof (iv) opens with the same statement.
6. Wave-stress formula (point (5)): "in the exponential parametrisation (in the others it differs by a second
   derivative in the phase)" added in formal (viii) and proof (viii).
7. Pin of the other entity (point (10)): `uses` now holds
   synthesis.free-fields-at-every-helicity-locality-the-sign-of-the-form-and-the-soft-source@1 (read in the
   store: it pins neither of my entities, so no cycle). Clause (ii) is restated as the case of degree four of
   its clause (ii), with weights w_1 = e_a |N|^2, w_2 = e_b |N'|^2, applied to the scalar part and the part
   along I_4 of the sum; the nonvanishing on the spacelike set is now cited from its clause (i) (P4 does not
   vanish identically on the cone) and -59/16807 is kept as an instance; the list (a) to (c) that duplicated
   its (ii)(a) to (d) is cut to one sentence that cites them. The proof's rational-function argument and the
   word-for-word appeal to the stored proof are removed. Clause (iii) points to its clause (iv) for the
   indefinite form. Clause (viii) and its proof cite its clause (iv) for the exchange sign in place of
   "standard perturbation theory, cited from memory". Kept as this entity's own: clause (i), the degree-four
   sum as the product of two photon sums. Check: premise() call for the pinned entity added to the locality
   check, the one function that relies on it; module docstring and coverage.yaml say the values are instances.
8. Seventeen postulates (Common section): formal (vii) appends the referee's sentence with the breakdown (four
   foundation postulates through the tower limit, the Krein-form premise through the pair-production rate,
   twelve through the burst ratio; none used here; (TT) not among them); proof (vii) and the extraction note
   say the same.

runcheck: 5 of 5 PASS; the locality check touches the newly pinned entity.

## Not changed
No stored entity outside the two folders, no open-problem or conventions text, no assumes edge, no status.

check4: pending (orchestrator)
