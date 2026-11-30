# Attack findings: Target G (one generation is a third-turn; the sixteen as a tangent space)

Run 2026-11-30-bit-to-number, author G. Written before any computation (sections "Already stored" to
"Kill conditions"); the later sections are kept current.

## Already stored (cut from the target)
- G1, the arithmetic. STORED: synthesis.one-window-parity-recurrence-of-the-light-ray-sea-needs-twenty-four-arrays
  clause (ii) has "one generation of sixteen arrays e^{4 pi J/3}, of order 3", U^m = Gamma^m iff 24 | mn, and
  (iii) 3 | n_g. The verdict entity has the per-generation modulus (3 exactly when f = 8 or 16 mod 24). Not
  stored: the split 1/24 = 3/8 - 1/3 (Chinese remainder), which is one line of arithmetic.
- The mod-8 clock is the Gauss sum of blade squares, <(1 - j)(1 + j)^p (1 - j)^q>_0, a function of the
  SIGNATURE p - q mod 8 (synthesis.blade-square-signs-f2-quadratic-form (iv),
  synthesis.signed-directions-and-the-integer-clifford-algebra (viii)). An array is a tower of hyperbolic
  planes (1,1), each of Arf invariant 0: the stored ascent leaves the clock unchanged. Grep of the store for
  an identification of arrays with signed directions (Milgram, sixteenfold, any map array -> direction):
  nothing.
- G2. The stored entity synthesis.window-energy-of-one-generation-is-exactly-the-so10-sugawara-energy proves,
  on every window: (i) Phi(C) = sum (2l+1) K_C c*c - Q(A_C)/2 for every symmetric current tensor; (ii) the
  u(n) form; (iii) K = 45/16, A_so(10) = -(3/16) Delta, lambda = 4, H = H_so(10) + H_N; (iv) u(5) alone
  fails. Its extraction note already SAYS, from memory, that the operator form is the symmetric-space
  criterion of Goddard, Nahm and Olive and names E6/(SO(10) x U(1)), "none of these is used"; and that the
  scalar value of A on Lambda^2 is argued by irreducibility, the multiple computed. So the identification is
  stored as an unproved remark. Not stored (grep: "three-graded", "Jordan pair", "Hermitian symmetric",
  "E_6", "78-dimensional", "Jacobi identity" in this context: nothing): any bracket on the sixteen and its
  dual, any equivalence between the vanishing of the remainder and a Jacobi identity, the origin of the
  denominators 2 + lambda, any test of other subalgebras beyond u(5) and the central value 52/7 of the
  Standard Model coset (synthesis.standard-model-currents-of-the-sixteen-channels-levels-and-window-sugawara-split (iv)).
- G3. Stored: the order-four pseudoscalar of the ten Majorana generators is the centre of Spin(10), -I on all
  sixteen (synthesis.order-four-elements-...); the faces are separate composites and the generation number
  is free (synthesis.slot-module-makes-the-faces-...); the recurrence is a test, not a premise, independent
  of the cone (two models). No stored element of order three acting on one generation.

## Routes for G2
1. (the lead's own) Build the bracket on V* + f + V, f = so(10) + number generator, V the sixteen channels,
   [s, t*] = sum_i kappa_i sum_A (t* M^A s) M_A, and test Jacobi exactly. Delivers (a). Needs only the stored
   45 bilinears. Fails if no kappa closes it.
2. (from the stored lemma, another subject's technique: Killing-form invariance from Lie theory) General
   statement for ANY channel number n and ANY family f of commuting trace-orthogonal ideals: the only
   Jacobi identity not automatic is (V, V, V*), and it reads A_C = 0 for C = sum kappa_i C_i, which by the
   stored lemma (i) is the vanishing of the quartic remainder of Phi(C) on every window. Then invariance of
   the Killing form of the big algebra should FORCE kappa_i (2 + lambda_i) to be one constant and K_C to be
   half of it: the Sugawara denominators would be the Killing form of the big algebra in units of the
   channel trace. Delivers (b) as an equivalence with both directions, and explains K = 45/16. Fails if the
   Killing-form step needs irreducibility that the stored objects lack, or if the converse needs more than
   linear independence of normal-ordered monomials.
3. (own) In the algebra of the ten Majorana generators: sum_{p<q} gamma_p gamma_q (x) gamma_p gamma_q on the
   antisymmetric square of the half-spinor ideal is the scalar 3 (a Fierz identity), value
   45 - 2k(10 - k) at k = 3 by Casimirs. Delivers the reason for the stored -3 and the geometric-algebra
   form of the bracket (bivector and scalar parts of psi phi^dagger). Needs irreducibility of Lambda^2 16,
   which is literature; so the identity itself is computed, the reason argued.
4. (c) as linear algebra: for each stored subalgebra with ALL invariant quadratic tensors of its family
   (Casimir tensors of the simple ideals and every symmetric tensor on its centraliser torus), solve
   sum kappa A = 0 exactly. Delivers "which stored algebras pass". Expected: gl(16) passes (stored (ii)),
   so "so(10) + u(1) is singled out" can only be true among proper subalgebras acting irreducibly, and a
   general statement needs Cartan's classification of Hermitian symmetric spaces (an import, not stored).
Choice: 2 as the theorem (it is the precise relation asked for in (b) and it is general), 1 and 3 as its
instance on the stored sixteen with exact checks, 4 as computed clauses. Reason: 1 alone is "both are
true"; 2 is an implication in both directions and says what the exactness is equivalent to.

## Routes for G3 (expected to die)
a. Centre of the 78-dimensional algebra's group: test whether the grading element z (= the identity on the
   sixteen, the number generator) exponentiates to an element acting on a window as a scalar third-turn.
b. Cyclic turn of the families' S_3: look for a stored action on one generation.
c. The turn cycling the unit bivectors of Cl(3,0): as a rotation about a generator it acts on arrays by the
   stored helicity phase; test whether that is the scalar e^{4 pi J/3} on one generation's sea.

## Kill conditions (registered before computing)
- KG1 (RUN). The bracket does not close on the stored channels for any coefficients, or the stored identity
  is not the symmetric-space statement: G2 is a negative result.
- KG2 (RUN). The relation in (b) is only that both are true: no entity, or an observation.
- KG3 (RUN). No stored structure realises a third-turn on one generation's sea: G3 closed in the findings;
  the title must not mention three generations.
- KG4 (RUN). G1 stored or trivial: findings only.
- KG5 (mine). The general theorem needs a hypothesis the stored sixteen do not satisfy (K_C not scalar, an
  ideal acting trivially, the trace form degenerate): state only what survives.
- KG6 (mine). The computed root system of the 78-dimensional algebra is not that of E6 (same dimension and
  rank occur for so(13) and sp(12)): say which it is, do not name E6.
- KG7 (mine). Pati-Salam or the Standard Model algebra, with every invariant quadratic tensor of its
  centraliser torus allowed, admits a solution of sum kappa A = 0 that is nonzero on a multiplet of
  dimension at least two: then clause (c) is false as stated and is dropped or restated.
- KG8 (mine). The equivalence is, in substance, exactly the published theorem with nothing added by the
  window form: file at most a short entity that says so in its statement, or nothing.

## Progress log
- G2 exact computation (work/G/explore1.py, explore2.py, explore3.py). The bracket on V* + (so(10) + number
  generator) + V closes: Jacobi holds on all 1920 triples (channel, channel, dual channel) with coefficients
  (1/6, 1/32) and fails on 240 with (1/6, 1/48); random full Jacobi triples of the 78-dimensional algebra
  vanish. KG1 does not fire. Killing form: 6 tr_16 on so(10), 32 on the number generator, B(e_x, e_x^*) = 1.
  72 roots of one length, 6 simple roots, Cartan matrix with a trivalent node and arms 1, 2, 2, determinant
  3: the E6 diagram. KG6 does not fire.
- Small cases of the general statement: gl(2), gl(3), so(3) + 1 on three channels, sl(2) + sl(2) + 1 on
  2 x 2, sl(2) + sl(3) + 1 on 2 x 3 all pass and the solution is always the Sugawara vector 1/(2 + lambda_i);
  sl(2) + 1 on the cubic forms (dimension 4) has no solution and there K is 7/16, not 1/2. KG5, KG2 do not
  fire: the relation is an equivalence proved in both directions, not a coincidence of two true statements.
- Stored subalgebras with every symmetric tensor on their multiplet projectors: so(10): one line (16/3 : 1
  against P x P, i.e. 1/6 : 1/32); gl(16): one line; su(5): only the singlet's tensor; Pati-Salam (either
  form) and left-right: no solution; Standard Model su(3) + su(2) with six projectors (23 unknowns): only
  the two singlets' own tensors. KG7 does not fire. But "singled out" is false without a qualifier: the sum
  of the gl of the six gauge multiplets passes (checked).
- Midpoint reading of attack-R.md, attack-C.md and the integral-twists findings: no overlap with G2. C's
  hand analysis of C4 agrees with my reading of G1 (the whole 24 is the zero-point value; no stored map from
  arrays to directions).

## What was established (labelled)
Entity filed: synthesis.exact-window-sugawara-splits-as-lie-brackets-and-the-algebra-of-the-sixteen-channels
(store/claims/, version 1, status proved, subject quantum-fields, problem op.qft-non-abelian-gauge-fields).
Pins: the so(10) window theorem@1, tower limit@3, Witt basis@1, spin10 clause@2, light-ray arrays@3, CPT
closure@1, Standard Model currents@1, Pati-Salam automorphisms@7.
- (i) PROVED. For a symmetric invariant tensor C in f (x) f: V* + f + V with [s, t*] = D_C(s, t*) is a Lie
  algebra iff A_C = 0 iff Phi(C) is a one-body operator on one window iff on every window. The two Jacobi
  identities that are not automatic are each exactly A_C = 0. Uses the stored lemma and linear independence
  of normal-ordered monomials (one matrix element, -4 A).
- (ii) PROVED. With trace-orthogonal ideals including the number generator: Killing form of the big algebra
  is (2 + lambda_i) tr on f_i and 2 t* K s between channels and dual channels; invariance forces
  kappa_i (2 + lambda_i) = 2 kappa_N and K = kappa_N. So an exact split exists iff the bracket with the
  Sugawara coefficients is a Lie bracket; the one-body coefficient 1/2 and "central values add up to n" are
  consequences; the number current cannot be left out. This answers G2(b) with an equivalence in both
  directions (KG2 does not fire).
- (iii) PROVED from the stored tensor values, RECOMPUTED in Cl(5,5): for the sixteen the bracket is
  <psi phi>_0 + (1/3) <psi phi>_2; its Jacobi identity is the stored A_so(10) = -3 A_N; the algebra has
  dimension 78; the stored 6 and 32 are its Killing form, 45/16 * 1/6 + 1/32 = 1/2 is forced. The u(1) is the
  fermion number of the channels, charge 1 on all sixteen (answer to G2(a)); it is not hypercharge, B - L or X.
- (iv) COMPUTED. 72 roots of one length, six simple roots, the E6 diagram, determinant 3.
- (v) COMPUTED. Solution spaces for the stored chain (G2(c)): so(10) a line; Pati-Salam and left-right none;
  su(5) and the gauge algebra only the singlets' own tensors. so(10) + number is singled out among the five
  algebras of the chain, NOT among all algebras containing the gauge algebra (gl(16); the sum of the gl of
  the six multiplets).
- Reading, ARGUED: the stored identity is the finite-window form of the theorem of Goddard, Nahm and Olive
  in its complex (Hermitian) case. The 78-dimensional algebra records a cancellation; it does not act on
  the window (channel modes anticommute, [V, V] = 0).
KG8 (is this exactly the published theorem?): in substance yes. The statement and the extraction note say
so. What the store gains is the finite form and the explanation of four stored numbers. Leon may judge this
too classical to keep; it is filed because the stored entity carried the identification as a remark from
memory and its K = 1/2 as a verified coincidence.

## G1 (closed in the findings; KG4 fires)
- "One generation is a two-thirds turn; three return the grading": STORED (clause (ii) of the recurrence
  theorem).
- 1/24 = 3/8 - 1/3: arithmetic. Per array e^{2 pi J/24} = e^{2 pi J 3/8} e^{-2 pi J/3}; for n arrays the
  eighth-root part is e^{2 pi J 3n/8}, trivial iff 8 | n, so trivial at n = 16 and the two-thirds turn of
  one generation is entirely the cube-root part. Nothing to file.
- Is the eighth-root part the stored mod-8 clock? ONLY THE SAME MODULUS. The clock is a function of the
  signature p - q of a Clifford algebra (Gauss sum of blade squares, phase e^{2 pi j (p - q)/8}); an array
  is a tower of hyperbolic planes with p - q = 0 at every window size, where the clock stands at 0 and the
  stored (1,1) ascent does not move it. The phase of the recurrence is the zeta-regularised zero-point
  constant of the window reading, not a property of the window algebra (on a finite window the sea has
  H = 0, stored). No stored map sends an array to a direction. An identification "one array = three
  positive directions modulo 8" would reproduce the number and is not stored or motivated. Author C reaches
  the same verdict from the theta side (C4: the whole 24 is the zero-point value).
- Observation only (not filed): by the stored central values the zero-point phase of one generation splits
  as 16/24 = 15/24 + 1/24, an eighth root (5/8) for the so(10) part and a twenty-fourth root for the number
  current. This uses central values that are stored only as "would be the central charge", and the stored
  constant is per array, not per Sugawara part. Numerology risk; left here.

## G3 (closed; KG3 fires for all three candidates; the title does not mention generations)
a. Centre of the 78-dimensional algebra's group. COMPUTED (work/G/explore4.py): the number generator z is
   integral on all 72 roots and is not an integer combination of coroots (coordinates 0, 0, 1/3, -1/3, -2/3,
   2/3), so e^{2 pi J z} represents the generator of the group of order three (coweights modulo coroots; that
   this is the centre of the simply connected group is classical, from memory). Where it dies: z is the
   fermion number of the channels. e^{2 pi J z} is the identity on the 78 (charges 0, +1, -1), in particular
   on the sixteen, and on every window it is e^{2 pi J N} = 1 because the stored number operator has integer
   spectrum (with the charge counted from the sea as well). It would be a cube root of unity only on a
   module with z in 1/3 + Z (the 27), and no stored object carries one. The stored two-thirds turn is a
   scalar from the zero-point ENERGY of the window reading; no window current generates it. Same number
   (det of the Cartan matrix = 3 = order of e^{4 pi J/3}), no map.
b. The families' S_3. The stored results make the faces three separate composites and leave the number
   free; the cyclic turn permutes three seas. No stored action on one generation's sea. Dies at the
   statement of synthesis.slot-module-makes-the-faces-separate-composites-... clause (2).
c. The turn cycling the unit bivectors of Cl(3,0). As a rotation about a generator it acts on each array by
   one phase per fermion (stored, clause (iv) of the light-ray chirality result), hence on a window as
   z^N: the identity on the neutral sea and an operator, never the scalar e^{4 pi J/3}; and it is one of a
   continuous family of rotations, the third-turn being distinguished only by integrality (the other run's
   crystallographic clause). No stored map from the 24 units of the Hurwitz order to arrays. Observation,
   not filed, flagged as numerology: the weights of the sixteen under the so(8) of four of the five modes
   are the sixteen sign patterns (+-1/2)^4, which with the eight +-e_i are the 24 units; and 16 + 8 = 24
   arrays would pass the stored recurrence with one generation (n_x = 8). Two appearances of 24; no map
   between the units and arrays is proved or stored.

## Unexpected links
- To the integral-twists run: e^{2 pi J z/3}, the exponential of the number generator at one third (an inner
  automorphism of order three of the 78-dimensional algebra, fixing the currents), acts on a window as
  e^{2 pi J N/3}. That is the form of the one-window flow of arrays at twist 1/3 (weights k + 1/3), the
  passing twist whose entropy that run computes, whereas the stored sea has twist 1/2 and flow the grading.
  Same operator shape, no stored map that changes the twist. Not tested further.
- To the ring ladder (target R): the bracket of the sixteen has structure constants in Z[1/2, 1/3] in the
  basis used (the 1/3 of clause (iii), the 1/2 of the null vectors); the Jacobi identity is an identity over
  the rationals and needs the prime 3 inverted in this normalisation. Whether a rescaled basis is integral
  (a Chevalley basis exists classically) was not examined.
- To codes and lattices (target C): the 72 roots computed here are a root lattice of determinant 3; the
  weights of the sixteen are the half-integer vectors (+-1/2)^5 with an even number of minus signs, the
  even-weight code of length five shifted by one half. This is the classical construction of the lattice
  from so(10) x u(1) and has no stored partner beyond the blade-square form; C's codes are totally singular
  codes of blades, a different object.
- The stored central value 52/7 of the Standard Model coset is, by clause (ii), exactly the failure of the
  trace condition "central values add up to the number of channels", which is necessary for an exact split.

## Proposed text for the open-problem record
op.qft-non-abelian-gauge-fields (problem not moved; one clarification of a stored item): "(30 November.)
The exact window identity for one generation is characterised: for invariant current tensors the window
remainder vanishes exactly when the bracket on dual channels, currents and channels in which a channel and a
dual channel give the current D_C is a Lie bracket; the Sugawara denominators are then that algebra's Killing
form in units of the channel trace and the number current is always needed
(\claimref{synthesis.exact-window-sugawara-splits-as-lie-brackets-and-the-algebra-of-the-sixteen-channels}).
For the sixteen channels the algebra has dimension 78 and the E6 diagram (computed). Of the algebras of the
chain only so(10) with the number generator has an exact split; the gauge algebra and Pati-Salam do not, with
any abelian currents added. This is the finite form of a classical theorem (Goddard, Nahm and Olive) and says
nothing about the four-dimensional gauge field."
op.qft-structural-inputs (not moved): "(30 November.) Three further leads on the number three were tested
and closed as coincidences of number: the order-three centre attached to the 78-dimensional algebra of one
generation's channels (its generator is the exponential of the fermion number, the identity on every window),
the cyclic turn of the faces (no action on one generation), and the third-turn of the unit bivectors of
Cl(3,0) (acts through the number operator, not as the scalar of the recurrence test). The recurrence stays
a test, not a premise."
op.hypothesis-s (not moved): no text proposed. The exact split does not distinguish the two halvings (the
swap of the neutral singlets carries it across, as the stored theorem already notes); it does need the
neutral singlet, as so(10) does.
op.order-four-anomaly-and-sixteen (not moved): no text proposed. In the 78-dimensional algebra the
pseudoscalar omega acts as the quarter-turn e^{-(pi/2) J z} of the number generator (it is -I on the
sixteen); this is a restatement of the stored clause and decides nothing about gauging.

## Decisions for Leon
1. Keep or drop the entity: it is a classical theorem (Goddard, Nahm and Olive, 1985) in the store's exact
   window form. Its claim to a place is that it turns a remark from memory in a stored entity into a proved
   equivalence and explains the stored 6, 32, 45/16, -3 and the role of H_N.
2. Import (as Facts) the theorem of Goddard, Nahm and Olive and Cartan's list of Hermitian symmetric spaces?
   With the list, "so(10) with the number generator is the only proper subalgebra acting irreducibly on the
   sixteen and containing the gauge algebra with an exact split" could be stated (the other candidates of
   tangent dimension sixteen are gl(16), s(gl(2) + gl(8)), s(gl(4) + gl(4)), so(16) + 1; from memory). I did
   not read the original paper, only its statement as quoted by Park and Shin (arXiv:hep-th/9703096) and the
   index data.
3. Should the extraction note of the stored so(10) theorem point to this entity in place of its remark from
   memory? (Maintainer edit; I did not touch it.)
4. The 78-dimensional algebra is written over the rationals in Cl(5,5) (a split form). No stored result
   selects a real form, and it is not a symmetry of the window. Is any reading of it wanted? I propose none.
5. A reference entry for the 1985 paper in store/references.yaml was not appended (the paper was not read).
6. G1 and G3 are closed in the findings with nothing filed. The observation that 16 + 8 arrays would pass
   the stored recurrence with one generation, and that the sixteen weights with eight signed directions are
   the 24 Hurwitz units, is recorded as numerology with no map; say if it should be attacked or dropped.
