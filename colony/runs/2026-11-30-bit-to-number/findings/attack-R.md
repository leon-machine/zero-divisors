# Attack findings: target R (the ring ladder Z, Z[1/2], Q, R), run 2026-11-30-bit-to-number

Written before any computation (the reasoning below is by hand; nothing has been run yet).
Bears on op.positivity-of-values. Role: attacker, adversarial towards the leads.

## 1. The stored setting, fixed exactly (direct lookup)
- Algebra of two modes: Cl_Q(2,2), generators e_1, f_1, e_2, f_2 (squares +1, -1), p_j = f_j e_j, adjoint
  dagger = linear extension of the blade inverse (fixes e_j, negates f_j).
- Module and form: there is no separate module in the stored results. The ladder pairs v_j = (e_j + f_j)/2,
  w_j = (e_j - f_j)/2 = v_j^dagger give P_0 = w_1 v_1 w_2 v_2 and s_0 = P_0, s_1 = v_1 P_0, s_2 = v_2 P_0,
  s_3 = v_1 v_2 P_0 with s_i^dagger s_j = delta_ij P_0, sum s_i s_i^dagger = 1. The stored isomorphism
  m : Cl_Q(2,2) -> Mat_4(Q), s_i^dagger x s_j = m(x)_ij P_0, has m(x^dagger) = m(x)^T
  (synthesis.additive-weights-on-the-rational-projectors-of-two-modes-are-linear, clause (i)). So the form
  that makes projectors self-adjoint is the standard dot product on Q^4 in the basis s_i (KR1 can be tested).
- "Projector": self-adjoint idempotent. "Atom": projector whose corner has only its own multiples
  self-adjoint; on two modes exactly the Pi_r = y_r y_r^dagger/(r.r), y_r = sum r_i s_i, matrix r r^T/(r.r).
- "Pure state" (stored CHSH-over-Q result): omega_rho(x) = 4<rho x>_0 for an atom rho. "State" in the sense
  of (P): a k-linear functional with omega(1) = 1, omega(x x^dagger) >= 0, omega(x^dagger) = omega(x); (P) is
  stated for Q or an ordered FIELD. Z[1/2] is not a field, so "a state over Z[1/2]" is not a stored notion and
  has to be defined in anything I file (a state of (P) over Q with values in Z[1/2] on the blades).
- Stored settings: A_1 = e_1, A_2 = p_1, B_1 = e_2 p_1, B_2 = p_2 (one mode against the Klein-twisted other
  mode), C = e_2 f_1 + e_1 p_2 + e_2 - p_1 p_2, K = e_1 f_2, C^2 = 4(1 + K).

## 2. What the store already holds (to be cut from anything filed)
- Z rung. No idempotent and no switch in Cl_Z(p,q); index 4 of Cl_Z(1,1) in the matrices of one switch
  (integer-clifford-algebras-contain-no-switch). The integer states: two per rung in the switch form, five in
  the ladder form (selector-candidates..., clause (i)). So the Z row of lead R4 is stored.
- Z[1/2] rung. Only: with 1/2 the half-vectors are a switch (no-switch, clause (iii)). Nothing stored names
  the ring Z[1/2] (find_text for "Z[1/2]", "dyadic" in this sense, "24-cell": no hit).
- R1, first sentence (sector pure states with dyadic coordinates are (+-2, +-2)): NOT stated in the store, but
  it is one line from the stored Pell theorem, clause (i): a pure-state value P/Q in lowest terms has Q odd.
  So it is a corollary, not a result. Cut to a remark.
- R1, the caution (states with dyadic values reach every dyadic value below 2 sqrt 2): this is the stored
  base theorem, clause (iv): omega_r(x) = <(1 + K)(1 + rC)x>_0 is a state exactly for 8 r^2 <= 1, with value
  8r; for dyadic r it has dyadic values. Stored in substance; cite, do not claim.
- R2. The 24 rays with entries in {0, +-1} and r.r in {1, 2, 4} are in the stored proof of the additive-weights
  theorem as "the octahedral rays", with 24 frames whose relations have rank 15 (so additive weights on these
  24 are already linear: 24 - 15 = 9 = traceless symmetric). The eighteen Kochen-Specker atoms are stored and
  are visibly among the 24. NOT stored: that these 24 are exactly the atoms with coefficients in Z[1/2]; that
  Cl over Z[1/2] is the full matrix ring; the count for other numbers of modes.
- Q rung. Division; one ordering; four squares; every non-negative symmetric rational matrix is a sum of
  y y^T (so every state of (P) over Q is a mixture of atoms: stored clause (v) of the four-square result, not
  said in those words); Pell records and running maxima; linear additive weights. All stored.
- R rung. The unattained bound is attained when sqrt 2 is adjoined (base, clause (viii)); the length pi of the
  path to the sign. Stored.
- R3 (finite-order rational rotors have order 1, 2, 3, 4, 6): the plane case is clause (i) of
  synthesis.integral-twists-of-a-window-array-and-the-exact-entropy-at-twist-one-third (the other run, read in
  its findings file: "integer R + reverse(R)", crystallographic restriction). I do not file R3.

## 3. Routes
1. (the lead's own) Classify the atoms with coefficients in Z[1/2] on two modes by descent modulo 8, identify
   them with the stored octahedral rays, evaluate the stored CHSH element on them. Delivers: the exact
   Z[1/2] row of the ladder at the stored settings. Needs: the matrix model to be integral over Z[1/2] both
   ways. Fails if the blade order over Z[1/2] is not the full matrix ring (KR1).
2. (from another subject: the weights results of 18 and 24 November) Ask at the dyadic rung the three
   questions the store answered over Q: (a) are states mixtures of atoms; (b) are additive weights linear;
   (c) does non-negativity on the atoms give the CHSH bound. Over Q the answers are yes, yes, yes
   (S^2 < 8 under (RP)). Hand expectation: over Z[1/2], (a) no (finitely many atoms: the mixtures are a
   polytope), (b) yes (the stored rank 15), (c) unknown: a linear programme on 24 atoms, the largest L(C) for
   L(1) = 1, L >= 0 on the 24 atoms; it lies between 2 sqrt 2 and 4. This is where the orchestrator's caution
   becomes a statement: three notions that coincide over Q (mixtures of atoms; states of (P); weights
   non-negative on atoms) may separate over Z[1/2].
3. (my own, adversarial) Attack the lead "the pure-state value over Z[1/2] is exactly 2" by enlarging what
   is allowed while staying dyadic: (a) every configuration of dyadic observables on two modes (the dyadic
   orthogonal group of size four is finite, so this is a finite search); (b) one spectator mode: a dyadic atom
   of three modes restricted to the two-mode algebra. Hand expectation for (b): the lead FAILS there. The sum
   of four squares represents 2^k primitively only for k <= 2, but from five coordinates on it represents every
   power of two primitively (1 + four squares, by the stored four-square theorem), so the dyadic atoms of three
   modes are infinitely many, and a vector with sector parts (2,1) and (1,1) and norm 8 should give 18/8 = 9/4.
   To be checked with the actual matrices.
4. (the lead's last part) One prime 1 mod 4 in the denominators: the rational rotor (3 + 4J)/5 has infinite
   order, so over Z[1/5] the sector pure states are infinitely many. Classical; at most a remark. Adversarial
   point to test: atoms OUTSIDE the sector over Z[1/3] (norm 27 = 26 + 1) may exceed 2 with no prime 1 mod 4,
   which would make "primes 1 mod 4" a statement about the sector only.
Choice: routes 1, 2 and 3 together, as one entity about the Z[1/2] rung on two modes, because each is a finite
exact computation or a short descent, and because route 3 decides the scope the caution asks for. Route 4 goes
in a remark only.

## 4. Kill conditions (registered before computing)
- KR1 (RUN). The stored two-mode setting does not make the dyadic atoms the 24 rays: the blade order over
  Z[1/2] is not Mat_4(Z[1/2]) in the stored matrix units, or the adjoint is not the transpose there. Then
  restate or drop R2.
- KR2 (RUN). A dyadic pure state at the stored settings exceeds 2. Split in two before computing:
  KR2a, on two modes (an atom of Cl(2,2) with dyadic coefficients has |omega(C)| > 2): the lead is wrong.
  KR2b, with a spectator mode (an atom of Cl(3,3) with dyadic coefficients has |omega(C)| > 2 for the stored
  C of the first two modes): the lead is true on two modes only, and the entity must say so in its statement
  and may not say "the pure-state value over Z[1/2] is 2" without "of the two-mode algebra". I expect KR2b to
  fire.
- KR2c (mine). Some configuration of dyadic observables on two modes with a dyadic atom exceeds 2: then the
  value 2 is a property of the stored settings and not of the ring on two modes.
- KR3 (RUN). Everything provable is classical and the ladder adds nothing: file at most one short entity that
  says so, or nothing.
- KR4 (RUN). Nothing bears on (P) or its problem: say so.
- KR5 (mine). The linear programme of route 2(c) returns exactly the supremum of the states (no gap between
  "non-negative on the dyadic atoms" and (P)) or needs inexact arithmetic to certify: then clause dropped.
  It must be certified by an exact primal point and an exact dual decomposition.
- KR6 (mine). The dyadic rung turns out to be a renaming of a known finite structure with nothing tied to a
  stored result (for example only "the 24 rays are Peres' rays"): then no entity, a paragraph in the findings.

## 5. Literature to read before citing (status to be filled in)
Peres 1991 (24 rays); Cabello, Estebaranz, Garcia-Alcaine 1996 (18 of them; stored note); Kliuchnikov, Maslov,
Mosca 2013 and Amy, Glaudell, Ross 2020 (exact synthesis over Z[1/2] and extensions); Lubotzky, Phillips,
Sarnak (rotations from primes 1 mod 4); the stabiliser polytope and its polar (magic-state literature); the
real Clifford group and the Weyl group of F_4; Mordell and Ko on sums of squares of integral linear forms
(only if a purification statement is made). All from memory at this point; see section 10 for what was read.

## 6. Progress log
- (computed, exact, work/R/a1.py) KR1 does NOT fire. In the stored matrix units every blade of Cl(2,2) has an
  integer matrix, the adjoint is the transpose, every matrix unit s_i s_j^dagger has blade coefficients with
  denominator 4. So over Z[1/2] the blade order IS Mat_4(Z[1/2]); over Z its index in Mat_4(Z) is 2^16 = 65536.
- (computed) The atoms with dyadic coefficients are the 24 stored "octahedral" rays; the eighteen
  Kochen-Specker atoms are among them (the six others: (1,0,0,0), (0,1,1,0), (0,1,0,1), (0,0,1,-1),
  (1,1,-1,-1), (1,-1,1,1)). Values of the stored C on the 24: 0 (4 atoms), +-1 (8 + 8), +-2 (2 + 2). KR2a does
  not fire.
- (computed, exhaustive, work/R/a2.py) The orthogonal group over Z[1/2] in size four has order 1152; its
  symmetric elements, the observables with dyadic coefficients, are 140. Over all 2,364,736 configurations
  (two pairs of dyadic observables commuting across) and all 24 atoms the CHSH value is in {0, +-1, +-2}.
  KR2c does not fire: on two modes the value 2 is a property of the ring, not of the stored settings.
- (computed, work/R/a5.py) KR2b FIRES, as expected. The atom of three modes with vector
  (0,2,-1,-1 | 0,1,-1,0), r.r = 8, has dyadic coefficients and omega(C) = 9/4 for the stored C of the first two
  modes; best values found at r.r = 16, 32: 21/8, 43/16. So "the pure-state value over Z[1/2] is 2" holds for
  atoms of the two-mode algebra only. Reason: four squares represent 2^k primitively only for k <= 2; five or
  more represent every power of two primitively.
- (computed, work/R/a3.py, a4.py) KR5 does not fire. The linear programme (maximise L(C), L(1) = 1, L >= 0 on
  the 24 atoms) returns 4, at L(x) = <(1 + K + C)x>_0, which is the stored family omega_r at r = 1/2. Weights
  0, 1/2, 1 on the 24 atoms; correlators 1, 1, 1, -1 (the box). It is negative on the atom of (1,0,-1,1),
  r.r = 3 (weight -1/6). So over Z[1/2]: mixtures of atoms reach 2, states of (P) approach 2 sqrt 2, weights
  non-negative on the atoms reach 4; in the stored family: |r| <= 1/4, 8 r^2 <= 1, |r| <= 1/2. Over Q all
  three conditions are 8 r^2 <= 1 (stored).
- (computed) Frames among the 24 rays: 24, each ray in four; functions with equal frame sums have dimension
  10 = the rank of the 24 atoms in the symmetric matrices. So additive weights on the dyadic projectors are
  linear; the rank 15 behind this is already in the stored proof of the two-mode theorem (credited, not claimed).
- (computed) Adversarial point of route 4 confirmed: outside the sector no prime 1 mod 4 is needed. The atom of
  (-1,1,-1,0), r.r = 3, has omega(C) = 7/3 > 2, and (-1,1,-2,-1), r.r = 7, has 17/7. "One prime 1 mod 4" is a
  statement about pure states of the sector K rho = rho only.
- Midpoint reading of the other findings files (30 Nov). Author C plans the matrix structure over Z[1/2] in
  every signature through codes. Overlap kept small: I state "the blade order of the mode algebra over Z[1/2] is
  the full matrix ring in the stored matrix units" only as a preliminary lemma for Cl(l,l), with the stored
  matrix units; the general statement and the type are C's. The integral-twists entity has the rotors of finite
  order in a plane (its clause (i)); R3 is not filed here.

- (decision, after the first gate pass) The bookkeeping showed the entity as "holding given" the premise of
  positivity of values (through the stored bound and the stored circle) and seven hypotheses of the singularity
  papers (through the stored result on two-valued weights, whose past cone has them). Nothing in the entity is
  derived under any of them. So every fact taken from those three results is re-derived in a line or two
  (C^2 = 8 P_K; the family satisfies (P) iff 8 r^2 <= 1; a state has omega(C)^2 < 8; the parity count on the
  eighteen; the sector vectors with D' = +-1) and the three are lineage, not uses. Pins left: the two stored
  matrix-model theorems on additive weights, the ladder pairs, the four-square theorem. Holds-given is now empty.
  The foundation layer still lists F4 under the entity, through tower.ladder-pairs-satisfy-car-vectors, as it
  does for every stored weights result; no step uses real scalars. Listed as a decision for Leon.
- Before filing (30 Nov, second reading): author C filed
  synthesis.totally-singular-codes-of-blades-atoms-corners-and-the-clock-over-the-dyadic-ring, with the matrix
  structure over Z[1/2] in every signature; my preliminary lemma is its case (2,2) in the stored matrix units and
  the two agree (denominators 4). Neither cites the other. Author G filed on the sixteen channels; no overlap.
  The integral-twists entity has the finite-order rotors of a plane; R3 not filed.

## 7. What was established (labelled)
Entity filed: synthesis.dyadic-atoms-of-two-modes-and-the-three-notions-of-state-that-separate-there
(store/claims/, version 1, status proved, subject clifford-structure). Title: "Dyadic coefficients on two modes:
twenty-four atoms and three notions of state".
- Preliminary. PROVED: for every number of modes the blades have integer matrices in the stored matrix units and
  the matrix units have dyadic coefficients, so "dyadic coefficients" = "matrix entries in Z[1/2]". COMPUTED:
  index 2^16 of the integer blade combinations in Mat_4(Z).
- (i) PROVED (two finite lists computed). Pi_r is dyadic iff r.r is a power of two for the primitive vector.
  Dyadic atoms: 4 on one mode, 24 on two (r.r = 1, 2, 4), infinitely many from three (1 + four squares = 2^k,
  using the stored four-square theorem). On two modes: 24 contexts, each atom in four; the stored eighteen are
  among them, so no two-valued weight on the dyadic atoms; dyadic unitaries 1152, dyadic observables 140.
- (ii) PROVED by complete enumeration. Values of the stored C on the 24 atoms: 0 (4), +-1 (8, 8), +-2 (2, 2);
  the sector atoms are the four (+-2, +-2). For all 2,364,736 configurations of dyadic observables every dyadic
  atom has |omega(C')| <= 2. (A separate brute-force run over all 56,753,664 cases found the values exactly
  0, +-1, +-2; only the bound is stated.)
- (iii) PROVED. In the stored family omega_r = <(1 + K)(1 + rC) x>_0: mixture of dyadic atoms iff |r| <= 1/4;
  state of (P) iff 8 r^2 <= 1 (stored; re-derived by 16 rho_r = (2 P_K + 2rC)^2 + 4(1 - 8r^2) P_K);
  non-negative on the dyadic projectors iff |r| <= 1/2. Largest values of the three kinds over Z[1/2]: 2; every
  dyadic value of square below 8; 4. omega_{1/2} = <(1 + K + C) x>_0 has weights 0, 1/2, 1 on 14, 8, 2 atoms
  and the correlators 1, 1, 1, -1; it is negative on the atom of (1,0,-1,1) (-1/6). Additive functions on the
  dyadic projectors are linear (dimension 10; the rank 15 is the stored one). Over Q the three notions are one
  (stored). The bound 4 for non-negative weights is PROVED (each A_i B_j is a difference of two dyadic projectors).
- (iv) PROVED. With one spectator mode a dyadic atom has omega(C) = 9/4 (ray (0,2,-1,-1,0,1,-1,0), r.r = 8), and
  dyadic atoms of three modes come arbitrarily close to square 8 (explicit family; the check builds members
  above 14/5 and above 2.828).
- (v) PROVED (examples computed). Sector atoms with coefficients in Z[1/N], N free of primes 1 mod 4, are the
  four dyadic ones; outside the sector the atom of (-1,1,-1,0), r.r = 3, has 7/3 and (-1,1,-2,-1) has 17/7.
- Reading (ARGUED): the ladder table, each row tied to a stored result or a clause; what the step to Z[1/2]
  constrains (atoms, unitaries and pure states of at most two modes) and what it does not (values of states;
  pure states of three or more modes; non-negativity on its atoms does not give the bound).
- Ledger: transport-absent. Nothing here derives (P).
- Not stored, scratch only (COMPUTED): best three-mode values at r.r = 16, 32 are 21/8, 43/16. An OBSERVATION,
  proved in two lines but not filed: omega_r(Pi_a) = (t_a/2)(1 + r X_a), with t_a the weight of the atom in the
  sector and X_a the value of its sector part; so in the family, "non-negative on a set of atoms" holds iff
  |r| <= 1/M with M the largest |X| on the set, and the largest family value is 8/M. At Z[1/2]: 2 and 4; over
  Q: 2 sqrt 2 twice. This is the polar duality of the two polytopes restricted to one line; I did not put the
  product "2 times 4 = 8" in the entity because without the full polytopes it reads as numerology.

## 8. Kill conditions
- KR1 not fired. KR2a not fired. KR2c not fired. KR5 not fired (the programme returns 4, certified exactly).
- KR2b FIRED: a dyadic pure state exceeds 2 as soon as a spectator mode is present (9/4). Consequence taken:
  clause (ii) and the title say "two modes"; clause (iv) states the failure; the lead "the pure-state value over
  Z[1/2] is exactly 2" is true only for atoms of the two-mode algebra.
- The lead's "one prime 1 mod 4 is enough/needed" is true for the sector only: outside it 3 suffices (7/3).
- KR3 fired IN PART: every clause is classical mathematics or a finite enumeration (Peres' rays, the real
  stabiliser polytope and its polar, the finite orthogonal group over Z[1/2]). I judged that the placement adds
  three things tied to stored results (the family statement, the separation of three notions the store proved
  equal over Q, the two-mode scope) and filed ONE entity that says in its note that nothing is new mathematics.
  If the maintainer reads KR3 as fired in full, the entity should be dropped; that is decision 1 below.
- KR4 not fired, weakly: the entity bears on the (RP) reading and on "state = mixture of pure states", and
  derives nothing about (P). The open problem does not move.
- KR6 not fired (see KR3).

## 9. Gates (final, 30 November, each under flock /tmp/gate-0.lock; logs in gates/R-*.log)
- tp.lint: 0 errors, 0 warnings, 6 info (six check functions, each under 1 s).
- tp.checkone: all 6 checks passed.
- tp.mutants: exit 0, all six functions "ok", no W413 (survivors 2, 2, 1, 0, 2, 2 of 8; the survivors are sample
  indices and a threshold, listed in the log).
- tp check layers 1,2,3,5: "0 error(s), 3 warning(s)", the baseline's three (two W503, one W501, on other
  entities), no line naming the entity.
- (extra, before the links were reduced) colony/check4.py on the folder: 0 errors, 0 other findings.
- get_proof after the reduction: holds_given empty.

## 10. Literature (reading level)
- Peres 1991 (J. Phys. A 24, L175): from memory; reference confirmed from Waegell and Aravind.
- Waegell and Aravind, arXiv:1103.6058: read through a summarising tool (24 bases, each ray in four; two dual
  24-cells; the 18-ray proofs inside).
- Amy, Glaudell and Ross, Quantum 4, 252 (2020), arXiv:1908.06076: abstract through a summarising tool.
  Kliuchnikov, Maslov and Mosca: only as cited there.
- Okay, Chung and Ipek, arXiv:2210.10186: abstract and summary through a summarising tool (the polar of the
  two-qubit stabiliser polytope; its local part is a no-signalling polytope). So the value 4 of clause (iii)(c)
  is of a known kind; the real case and the family statement were not looked for there.
- From memory, not read: Zurel, Okay, Raussendorf; Gottesman-Knill; Weyl group of F_4 and the 24-cell; the
  2-adic anisotropy of four squares; Lubotzky, Phillips, Sarnak (not used); Mordell and Ko (not used);
  Cabello et al. (stored note).
No entry added to store/references.yaml. Nothing imported.

## Unexpected links
- The stored family omega_r of the CHSH bound passes through all three classical numbers on one line: |8r| <= 2
  (mixtures of dyadic atoms), (8r)^2 <= 8 ((P)), |8r| <= 4 (non-negative on dyadic atoms). The box functional
  that is non-negative on every dyadic atom is the stored family's own member at r = 1/2, not the stored box
  <(1 + C)x>_0, which is negative on the dyadic atom of (1,0,0,1).
- The dyadic local directions of one party (x e + z p with x^2 + z^2 = 1 dyadic) are only the four +-A_1, +-A_2:
  so the stored statement "non-negative weights at all pairs of local directions give the bound" has no content
  at the dyadic rung, consistent with clause (iii)(c). (Observed, one line; not in the entity.)
- The stored four-square theorem is what makes three modes different from two (1 + four squares = 2^k), and is
  also what makes states mixtures of atoms over Q: one stored result at both ends of the Z[1/2] to Q step.
- Target C: its clause on the matrix structure over Z[1/2] contains my preliminary lemma as the case (2,2).
- Target G / integral twists: the 24 dyadic unit vectors of Q^4 are the Hurwitz units; G records "16 + 8 = 24"
  for the sixteen channels as numerology with no map. I found no map either; the 24 here are rays of the
  two-mode module and the 16 + 8 split is "all entries odd" against "one entry". Same numbers, no stored map.
- The Pell step of the stored records: the sequence of sector vectors is generated by T(x, y) = (-y, 2y - x),
  i.e. Pell numbers (-P_n, P_{n+1}); the integral-twists entity notes the same unit 1 + sqrt 2 in its value.

## Proposed text for the open-problem record (op.positivity-of-values; status unchanged, open; NOT moved)
Append to "known":
(30 November.) The rung $\Z[\tfrac12]$ of the coefficient ladder, the first with a projector, is charted on two
modes (\claimref{synthesis.dyadic-atoms-of-two-modes-and-the-three-notions-of-state-that-separate-there}; proved,
with finite enumerations carried by its check). The atoms with coefficients in $\Z[\tfrac12]$ are exactly $24$
(infinitely many from three modes on), they admit no two-valued weight, additive functions on the dyadic
projectors are linear, and no dyadic atom exceeds the value $2$ at any configuration of dyadic observables. The
three notions that coincide over $\Q$ separate there, each strictly inside the next: mixtures of dyadic atoms with dyadic weights reach $2$; states of (P) with
dyadic values reach every dyadic value of square below $8$; weights that are non-negative and additive on the
dyadic projectors reach $4$, at the member $r = \tfrac12$ of the stored family, $\langle(1 + K + C)x\rangle_{0}$,
which an atom with denominator $3$ excludes. So that a state is a mixture of pure states is a fact about $\Q$
(four squares), and a derivation of the bound from non-negative weights of records on projectors (Hypothesis
(RP)) that stays within two modes must use projectors with an odd prime in their denominators. Both the bound
$2$ on dyadic pure states and the survival of the value $4$ are properties of the two-mode algebra: with one
spectator mode a dyadic atom has the value $\tfrac94$, such atoms approach the bound $2\sqrt{2}$, and no linear
extension of the functional of value $4$ is non-negative on the dyadic atoms of three modes (proved for that
functional; for all weights on three modes not decided). Nothing in it derives (P), and the problem is unchanged. Transport-absent.
No change proposed to "attack" or "success".

## Decisions for Leon
1. Keep or drop the entity. Its mathematics is classical or enumerated (KR3 fired in part); its claim to a place
   is the Z[1/2] row of the ladder at the stored settings, the separation of the three notions in the stored
   family, and the two-mode scope.
2. Links: the stored CHSH bound, the stored circle of pure states and the stored result on two-valued weights
   are lineage only, with their facts re-derived, so that holds-given is empty. Say if they should be uses edges
   (that would put (P) and seven singularity hypotheses under the entity).
3. No assumes edge to (P) is declared (the states of (P) are defined objects here). Confirm.
4. The foundation layer lists F4 under this entity through tower.ladder-pairs-satisfy-car-vectors, as for every
   stored weights result, though nothing here uses real scalars. A store-level question, not this entity's.
5. Whether the ladder table of the Reading should go to the primer (section on the bit), with rows Z, Z[1/2],
   Q, Q(sqrt 2)/R.
6. On the question "does physics need scalars beyond the ring the algebra generates" (ARGUED, not in the store):
   the ring generated once a switch exists is Z[1/2]. It already carries contextuality and every dyadic value
   of the CHSH element below the bound (as values of states, or as pure states with one spectator mode). What
   it lacks is not values but atoms: the equivalence of "state", "mixture of pure states" and "non-negative
   record weights" needs Q. So the dyadic ring does not confine physics to classical correlations, and it does
   not support the (RP) route to the bound.
7. Not done, possible follow-ups: the largest value of weights non-negative on atoms over Z[1/N], N odd;
   whether every dyadic state of two modes is the restriction of a dyadic atom of more modes (Ko's theorem on
   sums of squares of integral forms, from memory, would give five modes); the parity-even setting (four modes).
8. R3 (finite-order rational rotors) not filed: its plane case is clause (i) of the integral-twists entity.

## Fix round (30 November)
See findings/fixes-R.md. The proposed open-problem text above and decision 6 are to be read with the correction
of fix 4: the statement about odd denominators holds within two modes only.
