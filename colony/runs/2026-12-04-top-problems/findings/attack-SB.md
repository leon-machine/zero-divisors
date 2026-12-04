# attack-SB (cluster S, angle B): the fermionic slots, and the attack on SA

Status of this file: written before computing (routes, choice, kill conditions), then kept current.

## 0. Orientation (direct lookups, 4 December)

Target: the "fermionic slots" clause of `standard-model.slot-module-hypothesis` (op.hypothesis-s).

What the store already says (read at source):
- Version 5 of the premise does NOT assume fermionic slots. Its clauses are (a) shape, (b) hypercharge from
  the centre, (G) unique vacuum and one doublet of slot creation operators, (CPT) chirality a CPT halving
  commuting with Pati-Salam, (f) one group of signed directions. Fermionic slots are an OUTPUT:
  `synthesis.cpt-closure-forces-slot-module-and-chirality`(3): (G) + CPT closure give F = Lambda C^2 and
  exclusion, no anomaly condition; `synthesis.fock-slot-module-is-cpt-closed-only-over-one-doublet`: a
  Fock module of EITHER statistics + CPT closure gives the exterior algebra over one doublet.
- So the statistics clause is already a theorem given (G) (or the Fock clause) and CPT closure. The
  question this run poses is narrower: can SPIN supply the statistics (so that (G) or the Fock clause
  could be dropped or weakened), or is that route closed (kill condition S2)?
- What a slot is: the C^2 of the minimal massive hierarchy C^2 (x) C^3 (two conformal spinors of three
  pairs each, `standard-model.gauge-algebra-minimal-massive-composite`); the slot mixing U(2) is weak
  isospin. Slot operators, where the store gives them an algebraic home, are elements of the
  complexified floor F_C, F = Cl(5,5) spanned by the composite's five rungs (`standard-model.no-spectator-
  slots`, `synthesis.even-slots-need-a-spectator-generator`), or with a spectator, v_k g.
- Spin-statistics in the store: Pauli's argument for the attached free fields
  (`synthesis.locality-of-the-attached-free-fields-fixes-their-statistics`), Guido-Longo and Kuckert
  imported, and the wedge-reflection result (R(2 pi) = the Bose-Fermi grading k for covariant normal
  fields, conditional on modular P1CT symmetry). All are statements about FIELDS localised in spacetime
  regions with a covering-group action.
- No earlier run tried the spin route on the slots (grep of colony/runs/*/findings).

## 1. Routes

R1 (the run's own idea): spin-statistics applied to the slot operators. Delivers: slot operators
anticommute because they carry half-integer rotation or boost weight. Needs: (i) a rotation or boost
generator acting on the slot operators with half-integer weight (in the normalisation where spinor values
have weight 1/2), (ii) a locality structure for slot quanta (spacelike separation), (iii) positive norm.
Fails if the slot operators have integer weight (S2), or no localisation.

R2 (from the tower / standard-algebra subjects and the wedge-reflection result): compare the two
candidate "gradings". The slot statistics is the Clifford grading of the five-mode system; the
spin-statistics theorems identify the Bose-Fermi grading with Ad(U(2 pi)). Test exactly, in the tower
algebra, whether the grading of the slot system is implemented by any rotor of the base (the 2 pi rotor),
or only by the pseudoscalar of the floor (a product of half-turns, the central inversion). Delivers: an
exact obstruction or an exact identification. Fails if the tower has no rotation action on the floor at
all (then the answer is S2 by absence).

R3 (own): univalence bookkeeping on the composite space. All 32 states of V = V_+ + V_- label Weyl
fields of spin 1/2 (16 left-handed components and their conjugates,
`synthesis.slot-module-light-ray-arrays-are-weyl-components`). An operator on V that changes the slot
number maps half-integer spin to half-integer spin, so it is univalence-even: integer rotation weight,
by a two-line argument independent of the tower. If each mode carried odd univalence, the univalence on V
would be (-1)^(n+k) up to sign, i.e. the chirality, and V_- (the CPT conjugates of V_+) would have
integer spin: contradiction with CPT (conjugates have the same spin). Delivers: S2 in a
construction-independent form, plus the positive statement of what spin-statistics DOES give (the 16
Weyl fields are Fermi fields; second-quantised slot-number-changing operators are bilinear, hence even,
Bose: no conflict). Independence: two slot modules with the same spacetime data and different slot
content (b = 1 and b = 3 of the stored CPT-closure theorem (2)).

R4 (literature, cross-subject): the SO(10) "oscillator" construction of the 16 (five fermionic
oscillators as bookkeeping for the spinor of so(10); Mohapatra and Sakita 1980, Wilczek and Zee 1982,
cited FROM MEMORY). There the oscillators are representation-theoretic devices, not quanta; nobody
derives their anticommutation from spin. Delivers a reading only, no theorem.

## 2. Choice and kill conditions (pre-registered before any computation)

Choice: R2 + R3 as one result (an obstruction theorem, with the positive consistency clause), R1 being the
route it tests. Reason: R1 can only succeed if (i) holds, and (i) is a finite exact computation in the
tower algebra; R3 makes the outcome independent of the particular algebraic home of the slot operators.

Kill condition S2 (the run's): fires if every stored form of the slot operators (elements of F_C; the
spectator form v_k g with g a base generator) has integer weight under every bivector of the base
Cl(1,3) and of the conformal base Cl(2,4), in the normalisation where spinor values have weights 1/2.

Kill condition for MY obstruction (what would refute the negative result): a stored rotation, boost or
helicity generator under which a slot operator has half-integer weight; or a stored locality structure
(net, spacelike separation) for slot quanta. I look for these in the store before filing
(find_text: slot + helicity / boost / rotor; `standard-model.imported-twistor-charge-helicity`).

Kill condition for the consistency clause: a second-quantised slot-number-changing operator that is odd in
the Bose-Fermi grading of the Weyl fields (would make the derived slot statistics contradict the stored
spin-statistics results).

Predictions written down first: (a) base bivectors commute with all ten rung null vectors, so weight 0
for floor slots; (b) spectator slots v_k g have weights in {-1, 0, +1} (a vector's), integer; (c) the
only blade of the floor anticommuting with all ten generators is its pseudoscalar, whose adjoint action
is the grading; Ad(-1) is the identity; so grading != Ad(2 pi rotor).

## 3. Execution log and what was established

Scripts: work/SB/scratch1.py (weights, grading blades), work/SB/scratch_SA.py (attack on SA).

Kill condition S2 FIRED. All three written predictions (a), (b), (c) held exactly.

Established (entity `synthesis.rotation-weight-of-the-slot-operators-and-the-spin-route-to-slot-statistics`,
status proved, filed against op.hypothesis-s):
- (i) PROVED + computed: every element of the floor F = Cl(5,5) commutes with the even base algebra
  Cl^+(2,4); every element of F_C = F + I_4 F with Cl^+(1,3). Under the no-spectator premise slot operators
  (Klein-twisted included) have rotation weight 0 and boost weight 0. (15 bivectors x 10 null vectors; I_4
  commutes with 7 of the 15 conformal bivectors, the 6 Lorentz ones among them, and anticommutes with 8.)
- (ii) PROVED + computed: spectator slots v_k g have the weights of the base vector g (boost +1, -1, 0;
  rotation 1 or 0). The rotor of the turn by 2 pi is J^2 = -1; its adjoint action is the identity on every
  operator of every algebra. Half-integer weight is a property of values in a left ideal, never of an
  operator. So "half-integer boost weight of the twistor slot operators" does not exist in any algebraic home.
- (iii) PROVED + computed: of the 2^16 blades of base + floor, exactly 64 implement the floor's grading by
  conjugation (32 odd base blades, 32 = P_F times even base blades); none is in the even base algebra. The
  grading is Ad(P_F) (half turn in each of five mode planes, the stored
  synthesis.univalence-from-even-stationary-dynamics(1)), P_F^2 = +1, not the 2 pi rotor.
- (iv) PROVED (elementary) + computed: an involution u on V = Lambda(C^2 + W) commuting or anticommuting
  with the ten mode operators is +-sigma_s^n sigma_p^k; multiplicities on (V_+, V_-): (16|0,16|0) for (+,+),
  (8|8,8|8) for (-,+) and (+,-), (16|0,0|16) for (-,-). With every state a Weyl component (reading (W), the
  stored light-ray entity's reading) only (+,+) is possible: slot operators have integer rotation weight in
  ANY realisation, not only the tower's. This is S2 in a construction-independent form.
- (v) PROVED + computed: the slot modules with b = 1 and b = 3 doublets (unique vacuum) both have
  anomaly-free CPT halvings (4 each; 0 for b = 2), both label spinor fields only; one is the exterior algebra
  and the other is not. So no field-level condition valid for arbitrary anomaly-free CPT-closed content,
  spin-statistics included, implies the fermionic slot module.
- Reading (ARGUED): the slot CAR are relations on the label space of the fields (like those of the spacetime
  generators on spinor values), not exchange relations; label operators act on the field algebra through
  bilinears (even, integer weight); no conflict with the stored spin-statistics results, no implication.

What this means for the target clause (plainly). The clause "the slots are fermionic" is not a premise
of version 5; it is already a theorem given (G) + CPT closure (stored), or given the Fock clause + CPT
closure (stored). The spin route would have been a third, independent derivation; it is closed. Nothing in
this result weakens (G), (CPT) or (f). The premise's future cone is unchanged. This is a change of
knowledge about routes, not of the premise's strength.

Standard-physics inputs that WOULD shorten the premise (argued, not filed, decisions for Leon below):
the first half of clause (CPT) (V has a CPT halving) is the CPT theorem of local field theory applied
under reading (W); the store has dark-matter.premise-cpt-covariance and the Clifford CPT antiunitary
(synthesis.cpt-conjugation-pseudoscalar-rotor-times-complex-conjugation) but no imported CPT theorem. If
imported as a Fact, "V is CPT-closed" becomes a theorem given (W), and what stays premise in (CPT) is only
the Pati-Salam (neutral-singlet) bit. That does not touch (G).

Gates on the entity (lock 1): tp.lint 0 errors 0 warnings; tp.checkone 5/5 pass; tp.mutants ok on all five
functions (3 surviving index literals of 40 sampled, none an expected value); check4 exit 0, 0 findings.

Kill condition for my own negative result: not fired. Search of the store (grep over entities and proofs
for slot + helicity / boost weight / rotor / spin-statistics) found no generator giving a slot operator a
half-integer weight and no localisation of slot quanta. `standard-model.imported-twistor-charge-helicity`
is about the charge on CS (the pair Fock space), not the slot label; `rungs.ladder-group-rung-mixing-group-
one` matches slots with new rungs ("available, not forced"), which is the floor home of clause (i).
This is a search, not a proof of absence.

## 4. Attack on SA (read at midpoint 09:5x and again before filing; SA had routes and kill conditions, nothing
established yet at either reading)

SA's chosen route 3: for the boost beta_t on CAR(L^2(R, du) (x) K), odd local elements with dilated-apart
supports anticommute, so every beta-stationary state (and every late-time limit state) is even; (P) from
(H0) + (H2) + CAR + (W1), (W3), no quasi-freeness or gauge invariance.

Tests made:
1. Core lemma, checked independently: for self-adjoint odd A_1..A_N mutually anticommuting,
   (sum A_i)^2 = sum A_i^2, so |omega(A)| <= ||A|| / sqrt(N) for an invariant state. SOUND. For self-adjoint
   A the constant is 1, not SA's 2 (2 is for a general A split into two self-adjoint odd parts).
2. Sharpness / S1 (work/SB/scratch_SA.py, exact): N = r^2 Majoranas with the cyclic shift,
   rho = (1 + X)/2, X = (1/r) sum mu_i, X^2 = 1: a shift-invariant state with omega(mu_i) = 1/r = 1/sqrt(N)
   exactly (N = 4: 1/2; N = 9: 1/3). So the bound is attained, and on a finite system invariant states need
   not be even: S1 fires for standalone finite windows, as SA expects. SA's K-SA-2 answer: the rate
   1/sqrt(N) is tight.
3. Density (possible gap, checked by argument): supports must be bounded away from the fixed point u = 0
   of the boost and from infinity for beta_t to separate them. Functions with compact support in
   (0, inf) (or in R minus 0) are dense in L^2, a(f) is norm continuous in f, so the conclusion extends to
   every odd element. SOUND, but SA must say it: an odd element localised on an interval CONTAINING the edge
   point is never moved off itself, and the proof reaches it only through the density step.
4. Stationarity must be for the continuum flow tau_t, not the atom's phase flow alpha_t on the window
   ladders: the window modes are not eigenvectors of h, the window algebra is not tau-invariant, and the
   stored counter-states (zero-weight mode, odd resonance (1,2,3)) are alpha-stationary states of the finite
   algebra. They are not restrictions of tau-stationary states; SA's statement has to be worded so that this
   is visible (hypothesis: omega o beta_t = omega on the carrier, (H2)), otherwise the stored
   synthesis.univalence-from-even-stationary-dynamics(4) reads as a counterexample.
5. Change of kind or of strength? Of strength, I think: (H1) "gauge-invariant" already contains evenness
   (gauge angle pi), so inside (H_E) (P) was a one-liner; SA's theorem gets it from (H0) + (H2) alone,
   strictly less. But "(P) for every physical state" is NOT obtained: non-stationary states (transients
   before the late-time limit, states with an odd vector component in the vacuum folium, e.g.
   (Omega + a^*(f)Omega)/sqrt 2) are not even at finite time; they become even only in the limit t -> inf
   (the dilation group has absolutely continuous spectrum). For those, (P) is the Wick-Wightman-Wigner
   import plus the stored even-extension normal form, as before. SA should check which of the 12 direct
   dependants use (P) on non-stationary states (singularity.chains-state-class-stability uses the CLASS of
   even states; rate-model results evolve states).
6. Route 1 (2 pi rotor) and my result: on operators Ad(2 pi rotor) is the identity (my clause (ii)), so
   "R(2 pi) acts as the grading" is true only for the unitary implementing the rotation on FIELD VALUES
   (one-sided action). For the boundary modes this needs the modes to be spinor-valued with the transverse
   rotation acting from one side; see the link below. If SA files route 1 it must name that as a
   hypothesis; the tower grading of a floor is not a rotation of the base (my clause (iii)).
No error found in SA's plan; items 3, 4, 5 are scope statements SA's entity needs. Re-read before my
report: see the last line of this file.

## Unexpected links

1. (S with H; argued.) The atom's complex unit is J = e_2 e_3, the transverse bivector
   (synthesis.transverse-bivector-is-the-complex-unit-of-the-radial-atom). The gauge transformation
   v_k -> e^{J theta} v_k of clause (H1) of (H_E) is then the one-sided action of the transverse rotor
   e^{-J phi/2} at phi = -2 theta: gauge angle pi is the spatial turn by 2 pi about the generator, and that
   is the grading (stored: the grading is the half turn in every mode plane). So "gauge-invariant" in (H1)
   reads as axial symmetry of the state about each generator, and (P) is its 2 pi member. Under (W2)
   J <-> I_4 this reading is lost on the continuum side (I_4 is the duality rotation unit), which is worth a
   look by the H cluster: the two units give two different geometric meanings to the same U(1).
2. (S with K.) Clause (ii)/(iv) is the general form of the ghost case in
   synthesis.locality-of-the-attached-free-fields-fixes-their-statistics(2): statistics opposite to the
   spin-statistics connection is possible exactly where one of the theorem's hypotheses is absent
   (positive norm for ghosts; localisation and one-sided rotation action for label operators). The slot
   operators are a third instance beside ghosts and the tower's rung vectors (rotation scalars with CAR).
3. The tower's own rung vectors are rotation scalars obeying CAR as vectors. That is not a violation of
   spin-statistics for the same reason, but it means "tower-odd" must never be read as "univalence-odd":
   the two gradings are different automorphisms (clause (iii)). (P) is about the grading of the boundary
   modes' CAR algebra; whether that grading is the univalence of spacetime rotations is exactly the
   hypothesis in link 1.

## Proposed text for the open-problem record (op.hypothesis-s, append to `known`; not edited by me)

    (4 December.) The spin route is closed. The slot operators carry no half-integer rotation or boost
    weight: inside the composite's floor they commute with every rotor of the base (weight zero), with a
    spectator generator they have that vector's weights, and since the rotor of the turn by $2\pi$ is $-1$
    no operator has half-integer weight under the adjoint action; the grading for which the slot and pair
    operators are odd is conjugation by the floor's pseudoscalar, which no rotor of the base implements.
    With every state of the composite space read as a Weyl component, slot creation commutes with the turn
    by $2\pi$ in any realisation (if it did not, eight of the sixteen components of the particle half, or
    the whole conjugate half, would be fields of integer spin). The one-doublet and three-doublet slot
    modules pass every field-level condition alike, so no spin-statistics argument for the fields replaces
    clause (G) or the Fock clause
    (\claimref{synthesis.rotation-weight-of-the-slot-operators-and-the-spin-route-to-slot-statistics}).
    The slot statistics remains a consequence of (G) and CPT closure.

and to `attack`, a line: "Not through spin: see the 4 December entry of `known`."

## What would make the target premise a theorem (the maintainer's change, exactly)

Nothing in this result does. Exactly what would:
- The fermionic-slots statement is already derived; no change needed for it.
- Clause (CPT), first half ("V admits a CPT halving"): import the CPT theorem for local covariant fields
  as a Fact (maintainer-only), adopt reading (W) explicitly (the light-ray entity already uses it), and
  restate the clause's first sentence as a consequence; the Pati-Salam sentence stays a premise (one bit).
- Clause (G) (unique vacuum, one doublet): no standard-physics input found. By clause (v) of the new
  entity nothing at the level of the fields can supply it: b = 3 is a consistent anomaly-free theory with
  vectorlike doublets. It needs a statement about the composite (the label copy of the pair space, the
  Fock clause, or tower membership of the slot quanta), i.e. the attack items already listed.
- Clause (f): unchanged (a Klein convention plus the choice of ten directions, as stored).

## Decisions for Leon

1. Accept the negative result as an entity (it is a no-go on a route, not a new premise), and add the
   proposed paragraph to op.hypothesis-s. Recommendation: yes; it stops the route being retried.
2. Whether to import the CPT theorem (Jost; Streater and Wightman, cited FROM MEMORY) as a Fact and adopt
   reading (W) as a named reading, so that the first half of clause (CPT) becomes a theorem. Recommendation:
   yes in principle, low priority: it removes a sentence from the premise but not the bit that matters.
3. Reading (W) itself (every state of V labels a Weyl component; rotors act on values from the left) is
   used as a named hypothesis in clause (iv). It is already how
   synthesis.slot-module-light-ray-arrays-are-weyl-components reads V. Recommendation: no new postulate;
   keep it a named reading.
4. No new postulate, imported entity, assumes edge or status change is requested.
5. For cluster H / SA (link 1): decide whether the gauge U(1) of (H1) is to be read as the transverse
   rotation (atom side, J = e_2 e_3) or the duality rotation (continuum side, I_4); only the first makes
   (P) the univalence of spacetime rotations.

Literature cited from memory in this file: Mohapatra and Sakita 1980, Wilczek and Zee 1982 (oscillator
construction of the so(10) spinor); Bratteli and Robinson vol. 2 Example 5.2.21 (SA's citation); Jost,
Streater and Wightman (CPT theorem). None is cited in the store entity.

## Addendum: SA's filed entity, read before my report

SA has filed `synthesis.univalence-of-killing-stationary-states-of-the-generator-modes` (its findings file
still said "nothing yet" when the entity was already in the store). Read in full (formal statement, the
density step of the proof, the check; its check runs 5/5 under runcheck; I ran no gate on it).

Verdict of the attack: no error found. Point by point:
- (i) separation: correct, including |t| = tau (supports meet in a null set).
- (ii) constants recomputed by my own route: with M the time mean, |omega(M)|^2 <= omega(M^*M) <=
  ||M^*M + MM^*||, the anticommutator {A_t^*, A_s} vanishes for |t - s| >= tau, and the set |t - s| < tau
  in [0,T]^2 has area 2 tau T - tau^2: bound 2 ||A||^2 (2 tau T - tau^2)/T^2, half of it for A = A^*.
  SA's constants are right (the "2 ||A|| sqrt(tau/T)" of its plan is the weaker second form).
- (iii) the density step I asked for (item 3 above) is in the proof. (a) for a single period delta: right.
- (iv) hypotheses (St) and (W) are named; stationarity is posed on the carrier, not on the atom's phase
  flow, and (v)(c) says so: my item 4 is answered.
- (v) the sharp family is the one I computed independently (omega(mu_n) = N^(-1/2); N = 4, 9 exact): agrees.
  S1 fires for standalone finite systems and states at one time, and SA says what replaces (P) there
  ((vii): the even extension, no observable content). My item 5 is answered in SA's Reading (3), (4).
- (vi) arithmetic checked by hand: (5 + 4B)/3 is a rotor, dilates gamma_1 +- gamma_0 by 1/9 and 9,
  multiplies 1 + B from the left by 3. (c) third group: weights odd multiples of kappa/2 put the grading at
  Killing time 2 pi/kappa; that is a link to HB's Matsubara reading of the weights kappa(k + 1/2).
- (vii) [X, Y] = 2 X_- Y_- and the trace factorisation: correct; needs finite-dimensional localisations,
  as stated.
Remaining observations for the referee and the maintainer, none a defect:
(a) OVERLAP: SA's (vi)(a) ("on operators acted on from two sides the rotation by 2 pi is the identity, and
    the grading is conjugation by the volume element, not by R_2pi") is the same general fact as my clauses
    (ii) and (iii). Mine applies it to the slot operators (weights, the blade count across base and floor,
    the univalence table, the two slot modules); SA's to the boundary ladders. Neither cites the other (an
    unaccepted entity cannot be pinned). The maintainer may want a cross-reference after acceptance.
(b) What SA's theorem does not give is stated by SA and should stay visible in any restatement of (P):
    (P) for a state at one time is still the Wick-Wightman-Wigner import plus the even-extension
    convention. A dependant that uses (P) on a transient state does not get a theorem.
(c) (Rot) in (vi) is a hypothesis, not stored; with link 1 above (J = e_2 e_3 on the atom side) it is the
    statement that the gauge U(1) of (H1) is the transverse rotation acting on values from one side.
