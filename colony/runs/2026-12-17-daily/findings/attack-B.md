# Attack B (cross-pollinating and adversarial), run 2026-12-17-daily

Status of this file: plan written before any computation (first section of each idea); results are added below
each plan as they are reached. Labels: proved / computed / argued / conjectured; transport-essential /
convenient / absent.

## I1. Einstein's cross term on a plane-fronted field

### Plan (written before computing)

Routes considered.
1. The record's own route (A's): the stored second-order stress, bilinear in a plane-fronted Fourier component
   and a wave of the two free directions, paired with the outgoing free directions on shell. Delivers the
   on-shell term in the normalisation of the day 2 script. Needs the stored second-order map. Fails if the
   on-shell term depends on the first-order gauge.
2. Second route, mine: the exact plane-fronted solution of Gauge Theory Gravity. For
   h-bar(a) = a + (f chi(u)/2)(a.k)k (a null rotation-free shear along k; k null, so h-bar is exactly
   invertible and the map is polynomial in f) the linear equation of a crossing wave is known in closed form,
   and it is linear in the profile exactly: no terms of order f^2. So the cross term can be read off from the
   exact wave operator on that background applied to a wave of the two free directions, without any
   second-order stress. Delivers the cross term as a linear map of the two free directions, at one Fourier
   component of the profile and for a whole profile; the term with the derivative of the front function is
   seen explicitly. Needs: the linearised vacuum equation on the background in a gauge, which I take in the
   derived-metric reading (the metric eta + f chi k k is of Kerr-Schild type, for which the raised metric is
   exactly eta - f chi k k) and state as a labelled reading. Fails if the transverse trace-free wave does not
   stay transverse trace-free on the background at the order kept (then constrained components mix in: that
   is the third registered test of this idea and would be a result).
3. From another subject: the stored helicity-one field and a scalar on the same background (the "method must
   be able to fail" test): the scalar wave operator on the Kerr-Schild background is box - f chi (k.grad)^2
   exactly; a Maxwell wave likewise. A scalar has no polarisation, so the test for helicity one is that the
   map on the two transverse directions is the identity times the same number.
4. A control that must NOT return the identity: the day 2 on-shell term of model D (trace-free), recomputed
   here on the same kinematics, and model C if the store has its second-order self-source (check).

Choice: route 2 for the number, with route 3 as the test that can fail and route 4 as the control. Reason:
independent of A's second-order stress, exact in the profile, and it shows what happens to the term in chi'.

The one number that matters: for h_s(a) = f chi(u)(a.k)k and a wave of the two free directions at null
momentum l, the coefficient c_E in "cross term on the two outgoing directions = c_E f (k.l)^2 times the
identity", and whether any trace-free or J_N part is present.

Tests registered before computing (mine).
- Gauge (second registered test of the idea): apply a first-order displacement Delta[xi] to the crossing wave
  and to the plane-fronted field; the on-shell pairing must change by at most the affine change of the
  profile. Tested by exact arithmetic at one Fourier component: a pure-gauge plane-fronted component (profile
  affine: momentum q -> 0 in the derivative sense) and a pure-gauge probe must give zero on shell.
- Must be able to fail: the same pipeline run on model D's bilinear term must return a non-identity map (it
  did on day 2: recompute); a deliberately wrong Einstein vertex (trace term dropped) should give a
  non-identity or a gauge-dependent answer.
- If Einstein's term has a trace-free part after the gauge freedom is used, that is the result (the first
  registered test fires).

Literature to read in session: Camanho, Edelstein, Maldacena, Zhiboedov, the four-dimensional section.

### Results

Scripts: work/B/i1_einstein_cross.py, i1_controls.py, i1_gauge_formula.py (frame components and Fractions; no
floats). Route: the second-order part of the contracted curvature of the derived metric eta + h, from its
definition (connection coefficients, their derivative, their product), on two plane waves. It does not use the
stored second-order stress or lib/gtg.py. A labelled reading in components, not store text.

R1 (COMPUTED, exact, nine kinematic points, three of them with the wave at oblique incidence, l with a
transverse part). With h_s = (a.k)k at k1 = q + lambda k, a wave of N_l at null l, p = l + k1 null, and the
outgoing directions built on m_j' = m_j - (m_j.p / k.p) k:
    M_E = -(k.l)^2 id, exactly, no trace-free part, no J_N part,
in the pairing sum_a eps'(e_a).R2(e^a), where the linear part is (1/2) Q(p) eps (checked: 8 at Q(p) = 8 on
n_+ with pairing 2). This is A's number (A: -(k.l)^2 id at the six head-on points of day 2, from the stored
second-order map). AGREEMENT, by two routes that share no code and no stored premise.

R2 (COMPUTED, exact; the closed form in momentum space). Off shell on both legs (any lambda, any q, l not
null), for a wave with eps(k) = 0 the transverse block of the cross term is exactly -(1/2)(k.l)^2 times the
transverse block of eps: no dependence on lambda (the front function) or on q (the profile). With the linear
part this is the operator -(1/2)(box - f chi (k.grad)^2) on the transverse block: the scalar wave operator of
the derived metric. Argued (standard, the connection coefficients of the plane-fronted field have no component
that feeds a k-transverse map back into its transverse block): the same holds exactly in the profile, not only
at first order. So in Einstein's theory the term in the derivative of the front function is absent from the two
free directions in the gauge eps(k) = 0; the constrained components are sourced but do not feed back.

R3 (COMPUTED, exact; scalar and helicity one, the test that could fail). Scalar on the derived metric (raised
metric eta - f chi k k exactly, unit determinant): cross term f (k.l)^2, linear part -Q(p). Helicity one
(Maxwell's equation on the same derived metric, potential a with a.k = 0): cross term f (k.l)^2 (a'.a), linear
part -Q(p) a; unchanged under a -> a + c l. All three fields: Q(p) - f (k.l)^2. One common delay, identity on
the polarisations. The stored Maxwell field on the first-order gravitational field was not used (I did not
find a stored coupling in a form runnable in the time; the equation used is the standard one on the derived
metric, a labelled reading).

R4 (COMPUTED, exact; the gauge freedom, K1.2). (a) h_s + Delta_{k1}[xi]: no change. (b) eps + Delta_l[xi]: no
change when the outgoing directions have eps'(k) = 0. (c) outgoing frame m' + c p: no change. (d) incoming
frame m + c l: no change. (e) In general the change under eps -> eps + Delta_l[xi] is exactly
    (1/2) Q(q) [ (xi.k1) eps'(k,k) + 2 (xi.k) eps'(l,k) ]        (verified at four points, two frames each),
the pairing of the outgoing direction with the displaced first-order equation of the plane-fronted component
(whose contracted curvature is (1/2) Q(q) (a.k)k). So the on-shell term at one Fourier component is invariant
up to a multiple of Q(q) times the component: in position space a multiple of the transverse Laplacian of the
profile, zero where the profile is harmonic, and zero in every frame with eps'(k) = 0.

R5 (COMPUTED, exact; a scope point A must state). "A multiple of the identity" is a statement relative to an
identification of N_l with N_p. With outgoing frames adapted to another null vector n (m'' = m - (m.p/n.p) n,
also orthonormal and orthogonal to p) Einstein's matrix is -(k.l)^2 times a REFLECTION of N (for example
[[-7/25, -24/25], [-24/25, 7/25]]), trace-free in appearance; M M^T = (k.l)^4 id in every frame. Reason, exact:
m''_i = m'_i - (2 p_i p_j / |p_T|^2) m'_j mod p, the reflection across the transverse part of p. The reflection
depends on the direction of the total transverse momentum, not on the fourth power of q, and it is the same
for helicity one ([[0,-1],[-1,0]] there). The invariant statement: Einstein's cross term is a multiple of an
orthogonal map (equal singular values), and it is the identity when the outgoing directions are the incoming
ones carried by the null rotation about k (the rotor 1 + (1/2) k v of the stored four-models result, clause
(i)). Model D's term added to it gives unequal singular values 1 +- l^4 |q|^4 / 4 in the same units.

R6 (COMPUTED; controls). A wrong vertex (the term -p_s H_mn dropped from the second-order connection) gives
M = 0 and changes under both displacements: the gauge tests detect it. Day 2's model D script rerun on the same
kinematics and frames gives the trace-free map -(1/4)(k.l)^2 S(z^4). Dropping the products of connection
coefficients does not change the on-shell value in this gauge (so that control does not discriminate; noted).

R7 (derived from R1 and day 2's matrix, independent of A's result 3): on a harmonic profile Re z^4 and Im z^4
correspond to 2 d_++ and 2 d_+x, so model D's map is f(b) id + (l^4/2) D^4 f(b) in units where Einstein's is
f(b) id: gamma/alpha = l^4/2; for the logarithmic profile the eigenvalues are 2 kappa (-log|b| +- 12 l^4/|b|^4).
A's result 3 has the same: AGREEMENT. Only the magnitude is sign-convention free (the eigenvalues come in a
pair); the relative sign of l^4 Theta against G2 in the stored equation is A's.

R8 (PROVED, one line; model C). For a plane-fronted first-order field the stored contracted curvature is
(1/2) Q(p)(a.k)k and its scalar is (1/2) Q(p) Q(k) = 0, so model C's operator agrees with Einstein's on it:
model C has the same plane-fronted solutions and the same harmonic profile. The store holds model C at first
order only, so its cross term cannot be run. Argued: with the completion by the square of the curvature scalar
the extra terms are (Q(p) id - P_p) applied to the second-order scalar, which pair to zero with a transverse
trace-free map at null p; then "identity only" is the correct answer for model C and this test does not
separate it from Einstein's theory. K1.5 for model C: not run, with this reason.

Literature (prior art, not premises).
- Camanho, Edelstein, Maldacena, Zhiboedov, arXiv:1407.5597. READ IN THIS SESSION through the reading tool, in
  five parts of the ar5iv page (characters 0 to 500000): sections 2.1 to 2.4 in part, 3.1 to 3.5, 4.1 (end) to
  4.5, 5.1, start of 5.2. Paraphrase of the tool's answers; equation numbers as the tool gave them. Section
  3.5 (four dimensions): the Gauss-Bonnet structure vanishes; the three-point function is Einstein's plus a
  cubic-curvature structure (alpha_4; helicities +++ and ---). The phase shift is a 2 x 2 matrix in helicity,
  delta = 2 G s ( -log|beta| id + (3 gamma / beta^4) |-><+| + conjugate ), beta = b_1 + (unit) b_2, with
  eigenvalues 2 G s ( -log|beta| +- 3 |gamma| / |beta|^4 ). Einstein's part is the identity; the cubic part
  enters only with a flip of helicity. The infrared length of the logarithm is removed by the criterion of Gao
  and Wald (compare with the same field far away), and the paper says a repeat in anti-de Sitter space shows it
  is not an issue. Hypotheses (sections 3.1, 3.3): tree level, weak coupling, local three-point functions, no
  exponential growth, 1/(s b^2) << delta << 1, and N of order 1/delta repeated crossings so that the total
  phase is of order one (the advance must exceed the quantum uncertainty). Conclusions (4.1 to 4.5): massive
  spin-two exchange does not cure it; a finite number of higher spins makes it worse; an infinite tower with
  masses at the scale of the coefficient can; compositeness discussed and judged not to help.
  Against this run's numbers: identity for Einstein (agrees with R1); fourth derivative and helicity flip (the
  stored D^4 class); dictionary |gamma| = 4 l^4 (from 3 |gamma| / b^4 = 12 l^4 / b^4), not checked beyond this.
- Critics. READ IN THIS SESSION (first 100000 characters of the ar5iv page, through the tool): de Rham, Tolley,
  Zhang, arXiv:2112.05054. They distinguish asymptotic causality (the net delay, violated when -T >~ 1/omega)
  from infrared causality (the correction to Einstein's delay, violated when -delta T >~ 1/omega, their eq. 8),
  argue the first is necessary but not sufficient, and state the regime in which an effective theory is under
  control (impact parameter times cutoff large, probe frequency below cutoff squared times impact parameter,
  their eq. 4). The part read treats a quartic curvature operator, not the cubic one. FROM MEMORY, not read:
  Hollowood and Shore (2015) and Goon and Hofman (2016), who argue that within the regime of validity of the
  low-energy theory the advance from one crossing is not resolvable; Accettulli Huber, Brandhuber, De Angelis,
  Travaglini (2020) for the eikonal phase matrix with cubic terms.
- For K1.6: model D is a stated exact model, not a low-energy theory with a cutoff, so the critics' regime
  argument does not apply as it stands; but the result is of first order in the plane-fronted field, and a
  resolvable advance needs (X/2) 24 kappa l^4 / b^4 above the wavelength, which at first order means many
  crossings or a strong field. Whether that is inside the order kept is NOT decided here.

## I2. The storey against the free first-order curvature: the ratio of the two constants

### Plan (written before computing)

My part is adversarial: the list of every stored map that could exchange the two tube-point spaces
V_{+I_4} and V_{-I_4} (or the two helicities), with the exact reason each does or does not fix the ratio of
the two constants; helicity one against the stored Maxwell modes; cones.

Routes.
1. Parity-type maps: a reflection of a spatial vector of spacetime (reverses the transverse orientation,
   exchanges self-dual and anti-self-dual parts, i.e. the two eigenspaces of the duality rotation by I_4),
   commutes with H = (P_e0 - K_e0)/2 if the reflected vector is orthogonal to e_0. Candidate: exchanges
   helicity at fixed sign of energy. Question: does it map V_{+I_4} to V_{-I_4} or does it map each to
   itself? The spaces are labelled by the tube point t = +-I_4 (sign of energy relative to the unit) and each
   may contain both helicities or one. Read the stored entity to settle which.
2. Antilinear maps: the stored C_t itself, a conjugation of the attachment (the reciprocal, the reflection
   of e_-), time reversal. These exchange the sign of the unit; an invariant form goes to its conjugate.
3. The storey side: a stored map exchanging storey charge +2 and -2 (the reflection of e_-, the reciprocal
   in field-theory.twistor-attachment), carried through the day 3 dictionary.
4. Obstruction route (mine): if the two spaces are inequivalent modules of the real conformal algebra with no
   intertwiner in the connected group, then the ratio is fixed only by an element outside the connected
   group; list which of the four components of the conformal group each stored candidate lies in, and
   whether the stored statements make it a symmetry of the stored free equation.

Choice: 1 to 3 as a hunt with find_text and search_claims, then 4 as the statement. The test registered in
the run plan (the ratio is free) fires if every candidate fails.

Helicity one: read field-theory.fock-space-maxwell-modes for the weight and the relation between the two
helicities' normalisations there (is the ratio fixed by a stored statement, and by which map).

Cones: cone by id at limit 5000 for the three I2 entities and the candidates; Premise (TT) id
synthesis.premise-canonical-pair-on-the-two-null-directions must not be in them unnoticed.

### Results

First half: no exact computation on this idea; a hunt of the store, three short derivations from stored
relations, and the cones. Labels on each line. The second half (further down, "Results, second half") replaces
the argued items 1 to 5 and the obstruction by proved statements with checks, and corrects item 5.

What the stored entities already say (read at current versions). The tube-point entity (v1): V_{I_4} is the
space of helicity +2 with H = +I_4 (3 + n), V_{-I_4} that of helicity -2 with H = -I_4 (3 + n) (helicity
argued there); the invariant form has one free real constant per sign. The day 3 entity (v1), clause (vii)(c):
"the ratio of the two positive constants, which the conformal algebra leaves free and which the stored theorem
on hypothesis (AF) fixes by locality, under (AF)". So the store already names the mechanism; what follows
tests it and lists the candidate maps.

Candidates, each with the exact reason (all ARGUED from stored relations unless marked).
1. The reciprocal K_2 of the stored reciprocal theorem (the inversion of points; in the completion, the
   reflection of one direction of the added plane): does NOT exchange the spaces. It is antilinear for I_4 and
   K_2 P_a K_2 = K_a gives K_2 H K_2 = -H, so H K_2 v = -K_2 (t (3 + n) v) = t (3 + n) K_2 v: the two reversals
   cancel and each V_t is carried to itself. On the lowest level this is one identity (verified by hand):
   x^{-1} - t e_0 = -x^{-1} conj(t) (x - t e_0) e_0, so K_2 C_t W_0 = C_t W_0' with W_0' the conjugate of W_0 by
   e_0 times a number. It is the time-reversal-like element: it keeps the helicity.
2. Reflection of a spatial direction, or the space inversion x -> e_0 x e_0 with W -> e_0 W(e_0 x e_0)(e_0 C
   e_0) e_0: DOES exchange them. Antilinear for I_4 (e_0 I_4 e_0 = -I_4), commutes with H, sends P_a, K_a to
   P_abar, K_abar, commutes with K_2 and conjugates the substitution, so it carries C_t to C_{-t} and V_t to
   V_{-t}. It carries an invariant form to an invariant form. It is outside the identity component. It is not
   stored as a map on the free curvature; the day 3 proof says "the parity map is antilinear for I_4 on the
   values of the field, so it carries V_t to V_{-t} ... neither step is carried out". Stored relative: the
   massless frequency-sign result (flips exactly under P and PT, for spinors).
3. The total reflection x -> -x, W(x) -> W(-x): DOES exchange them. Linear for I_4, P_a -> -P_a, K_a -> -K_a,
   H -> -H, so V_t -> V_{-t}. Also outside the identity component (it reverses both the timelike and the
   spacelike orientation of the completion). Carries invariant forms to invariant forms.
4. Their product (time reversal x -> -e_0 x e_0): antilinear and H -> -H: keeps each V_t, like K_2.
5. The conjugation C_t itself: antilinear, not in the real group (stored clause (iv)(6)); it maps polynomial
   solutions to V_t, not V_t to V_{-t}. C_{-t} C_t^{-1} : V_t -> V_{-t} is real-linear and LINEAR for I_4 (two
   antilinear maps); it intertwines D-conjugates: C_t D = -t H C_t gives H -> -H between the two, and P_a to
   the same P_a-image E_a^t -> E_a^{-t}. On constants it replaces t by -t in the stored kernel. Whether it
   equals candidate 3 composed with a constant is one exact computation (not done; A's route R3).
6. Storey side: the exchange of the two kinds of oscillator variables (the day 3 proof: "the case s <= 0 is the
   same with the two kinds of variable exchanged") exchanges charge +2 and -2 and preserves the Fock form. So on
   the storey side the two modules ARE normalised jointly (one vacuum, one Fock form). The reversal of the
   orientation of I_6 exchanges the roles of the two planes (day 3, clause on the orientation). No stored
   statement says that this exchange corresponds to candidate 2 or 3 on the field side.
7. The stored CPT conjugation (grade involution, reversal, flag conjugate, on the completion): acts as -1 on
   the six vectors, an element of the identity component there (stored clause (1)), with complex conjugation
   for the unit I_7. Not a map on the free curvature in the store; on fields it would be candidate 3 with a
   conjugation. Not tested.

Obstruction (ARGUED; one paragraph of representation theory, not machine-checked). There is no nonzero
real-linear map V_{I_4} -> V_{-I_4} that commutes with the fifteen generators, linear or antilinear for I_4.
Reason: it would commute with H^2, so preserve levels; the lowest levels are five-dimensional over
span{1, I_4}, each trivial under one of the two commuting rotation algebras of the compact part (spanned by
the spatial M_B and the (P_a + K_a)/2 for spatial a) and of spin two under the other, and candidates 2 and 3
both exchange those two algebras; a real-linear map between a space trivial under the first and one trivial
under the second that commutes with both is zero; the levels are generated from the lowest. So V_{I_4} is
neither V_{-I_4} nor its conjugate as a module of the real algebra. Consequence: invariance under the conformal
algebra cannot relate the two constants; any relation needs (a) an element outside the identity component
taken as an isometry (candidates 2, 3: then the ratio is +1 in the normalisations linked by that map), or
(b) locality.

Locality (stored; this is the cross-pollination, and the store already points to it). Theorem
synthesis.free-fields-at-every-helicity-locality-the-sign-of-the-form-and-the-soft-source@1, clause (ii): a
free field of the two-part form with one polarisation sum of degree d for both parts and one-quantum values
w_1, w_2 is local exactly when w_1 + eta (-1)^d w_2 = 0. At d = 4: w_2 = w_1 with the commutator, or
w_2 = -w_1 with the anticommutator. So locality fixes the MODULUS of the ratio to 1 and ties its SIGN to the
bracket; it does not fix the sign (clause (ii)(b), (d) of that theorem). The day 3 sentence "fixes by
locality, under (AF)" is right because (AF) also asks for a positive form on both parts.

Helicity one (K2.5). field-theory.fock-space-maxwell-modes@5, clause (4): the stored field operator has ONE
normalisation N in front of both parts, F = sum N 2X [exp(-I_4 k.x) a_+ + exp(+I_4 k.x) a_-^*]. The stored
every-degree theorem at d = 2 gives w_1 = w_2 with the commutator. So at helicity one the store has ratio 1,
fixed by locality (and written into the field operator), not by a stored reflection. A method that fixes the
ratio at helicity two by reflection as an isometry agrees with this (ratio 1); a method that fixed any other
value would contradict it. No stored Maxwell statement uses a reflection to relate the two helicities.

Cones (K2.4), by id at limit 5000 (work/B/cones.py). Premise (TT),
synthesis.premise-canonical-pair-on-the-two-null-directions, is in NO past cone of: the day 3 storey entity
(cone 314), the tube-point entity (291), the (AF) reduction (286), the every-helicity theorem (284),
field-theory.fock-space-maxwell-modes (0), field-theory.twistor-attachment (45). The imported palatial
relation field-theory.imported-statistics-no-go-palatial-algebra IS in the cone of the first four and of the
attachment: any entity that pins them names it. The day 3 entity's cone also holds the postulates (J3) and (Q)
(hawking.joint-j3-s-wave-reduction, singularity.q-joint-quasi-freeness-s-wave) and the Krein-form premise,
unused there (known from day 3).

What is left between the storey premise and (AF), as I read it: (H5); the correspondence of the storey's
exchange of oscillator kinds with a reflection on the field side (or locality in its place); completeness.

### Results, second half (constructive side; machine-checked)

Scratch: work/B/i2_maps.py (uses the stored tube-point check as a library; 19 s). Gates: work/B/gates/
(lint 0 errors 0 warnings; checkone 5 of 5; mutants all "ok", no weak check; check4 0 errors, pass).

FILED: synthesis.reflections-and-the-reciprocal-on-the-tube-point-spaces-of-the-free-first-order-curvature
(status proved; pins the tube-point theorem @1 only; open problem op.gravitational-field-at-null-momentum).
Maps: Theta W(x) = W(-x); Pi W(x)(C) = e0 W(e0 x e0)(e0 C e0) e0; K_2 the stored reciprocal map.

1. (PROVED, elementary; table machine-checked on fields that are not solutions, both weights.) Theta is
   linear for I_4, anticommutes with P_a and K_a, commutes with D and M_B (7 commute, 8 anticommute on a
   frame), so Theta H = -H Theta. Pi is antilinear, sends P_a, K_a to P_abar, K_abar, fixes D, sends M_B to
   M_{e0 B e0} (6 commute, 9 anticommute), so Pi H = H Pi. K_2 is antilinear, exchanges P_a and K_a, D -> -D,
   M_B fixed (derived from the stored relations), so K_2 H K_2 = -H.
2. (PROVED; exact instances on levels 0, 1, 2, both helicities.) Theta C_t = C_{-t} Theta and
   Pi C_t = C_{-t} Pi on the polynomial solutions, so Theta C_t p = (-1)^n C_{-t} p and Pi C_t p = C_{-t} Pi p:
   both exchange the two spaces, level by level. The suggestion made to A is settled: C_{-t} C_t^{-1} is
   (-1)^n Theta on level n, which is -Theta e^{pi H}; it is NOT x -> -x times a constant.
3. (PROVED on levels n <= 2: the lowest level by exact computation on a basis over span{1, I_4}, both signs;
   levels 1 and 2 by the raising operators with the stored generation; one field of level one checked
   directly.) K_2 C_t p = -C_t Pi p at helicity two (+ at helicity one; the sign follows the convention of Pi
   on values). The reciprocal keeps each space. Conditional for every level on generation by the K_a.
4. (PROVED on levels 0 and 1, where the stored theorem fixes an invariant form by one constant c_t.)
   <Theta a, Theta b>_{-t} = (c_{-t}/c_t) <a, b>_t;  <Pi a, Pi b>_{-t} = (c_{-t}/c_t) conj <a, b>_t;
   <K_2 a, K_2 b>_t = conj <a, b>_t. So each reflection carries the form with constant c on one space to the
   form with the SAME constant c on the other: equality of the two constants is equivalent to the reflection
   being an isometry (antilinear for Pi). The reciprocal is an antilinear isometry for every value of the
   constants: no condition.
5. (PROVED.) No nonzero real-linear map V_t -> V_{-t} commutes with the fifteen generators (it preserves
   levels, is antilinear, and after composition with Pi acts on the lowest level as a number that anticommutes
   with (P_a + K_a)/2, which is -t C_t M_{a^e0} C_t^{-1} there and not zero; higher levels by the lowering
   operators). Machine-checked inputs: the commutant of I_4 and the spatial rotations on the constants has
   real dimension 2; (P_a + K_a)/2 C_t v = -t C_t(M_{a^e0} v).
This replaces "argued" by "proved" for the list of the first half, with one correction: the route through
C_{-t} C_t^{-1} gives Theta times a level-dependent sign.

Claim (c), the match with the form of (AF): NOT REACHED (no computation). Where it stands, as a reduction
(argued, nothing checked):
- For null k, k C k = 2 k ^ (C . k) lies on the photon line of k, so N_k(W_0) = k W_0(k C k) k is a number
  times the stored plane-wave value w_k, antilinear in W_0. If N_x(W_0) is harmonic in x (one polynomial
  check, not run), the stored every-degree theorem (clause (i), degree 4) gives N_grad(W_0)(1/Q) =
  384 N_x(W_0)/Q^5, so C_t W_0 is the superposition of the waves exp(-t k.(x - t e0)) N_k(W_0) with the
  invariant measure, given the imported massless two-point function. Its amplitude on the line of w_k is
  exp(-k.e0) conj(beta_k(W_0)) with |beta_k|^2 = h_0(N_k W_0, N_k W_0)/h_0(w_k, w_k).
- A form of constant weights is then, on the lowest level, the integral over the cone of exp(-2 k.e0)
  beta_k(V) conj(beta_k(W)): rotation invariant, so a positive multiple of conj h_0 by the commutant
  computation of item 5. On the lowest level the match holds up to one positive constant with no further
  computation, for each sign, with the SAME constant for both signs if the weights of the two parts are equal
  (this is where the locality theorem's w_1 = w_2 becomes c_+ = c_-, given item 2: Theta maps one part to the
  other).
- The content of the match is level one: the level-one vectors are 4 P_abar u - 2 W_a u with W_a compact
  (2H for a = e0, -(P_a + K_a) for spatial a, both known on the lowest level), translations multiply
  amplitudes by t (a.k), and the Gram matrix of a constant-weight form is a finite set of integrals of
  polynomials over the cone with exp(-2 k.e0), exact rational multiples of pi. Comparing it with the stored
  -(1/4) c h_0(v, P_a K_bbar w) is one exact computation (about 40 lines on the helpers of the filed check).
  Dilation invariance of the constant-weight form holds exactly at weight 3 (scaling count); invariance under
  K_a is what the level-one comparison tests.
- Helicity one is the same computation with N_k(F) = k F k and weight 2, against the stored Maxwell modes.
K2.2 is therefore neither fired nor passed. Claim (a), the explicit map on the five lowest states: not
attempted.

## I3. The rate of lepton-number violation by exchange of a heavy neutral singlet

### Plan (written before computing)

Routes.
1. The record's route (A's): amplitudes in the spacetime algebra from the stored Majorana element, cross
   sections, thermal rate.
2. Mine: read the published rate in session and convert it to the stored conventions (v, the Planck mass,
   g_*), independently; then the exact enclosure of T_W from stored numbers only.
3. From another subject: the stored cap on the lightest heavy neutrino and the stored equilibrium mass
   m_* in (1.06, 1.15) meV of the leptogenesis entity: Gamma_W/H at T is of order (T/M) (m/m_*) type; check
   whether the stored m_* already fixes the number (cross-pollination: the store may already hold the
   coefficient in another guise).

Choice: 2 with 3 as a cross-check.

The one number that matters: T_W with Gamma_W(T)/H(T) = T/T_W, for sum of m_i^2 from the stored masses.

Tests registered before computing.
- What the store holds (third registered test of the idea's second item): the light mass map as a map or
  only through eigenvalues; v and its convention; the Planck mass; g_*. By id and version.
- The stored rank-one seesaw has a massless lightest neutrino (check): then sum m_i^2 on that branch is
  m_3^2 (+ m_2^2 after breaking); state which.
- On-shell side: with (R), the heavy singlets are Boltzmann suppressed, not absent; the on-shell inverse
  decay rate at T < alpha carries exp(-alpha/T): at T = alpha it is NOT small (K about 45 for the democratic
  direction). So (R) as worded (T_desc <= alpha) does not by itself give "no washout": quantify how far below
  alpha the descent must reheat for the Boltzmann factor to beat K. This is the adversarial point to test.
- What the proof of neutrino.leptogenesis-suppressed-alignment-reheating-premise-new uses for "against
  washout".

### Results

Scripts: work/B/i3_enclosure.py (Fractions; irrational factors enclosed between rationals),
work/B/i3_onshell_estimate.py (floating point, labelled as an estimate, not evidence).

Published rate, READ IN THIS SESSION through the reading tool (two parts of the ar5iv page of Buchmuller, Di
Bari, Plumacher, "Leptogenesis for pedestrians", arXiv:hep-ph/0401240, characters 0 to 200000; the last 8000
not read). As transcribed by the tool: eq. (3) H = sqrt(8 pi^3 g_*/90) M_1^2 / (M_Pl z^2), z = M_1/T; eq. (5)
m_* = 16 pi^{5/2} sqrt(g_*) v^2 / (3 sqrt5 M_Pl) = 1.08e-3 eV; eq. (6) K = mtilde_1/m_*; eq. (21) W_ID =
(1/4) K z^3 K_1(z); introduction: W = Gamma_W/(H z), W = W_0 + Delta W; eqs. (130), (131), at low temperature
    Delta W = (omega / z^2) (M_1 / 10^10 GeV) (mbar / eV)^2,
    omega = 9 sqrt5 M_Pl 10^-8 GeV^3 / (4 pi^{9/2} g_l sqrt(g_*) v^4) = 0.186,
with v = 174 GeV, M_Pl = 1.22e19 GeV, g_* = 106.75, mbar^2 = m_1^2 + m_2^2 + m_3^2. The tool could not give
g_l; the value 2 reproduces the published omega (0.1873 from the stored constants against 0.186, a difference
below one per cent), so g_l = 2 is INFERRED, not read. Not read: the cross-sections behind eq. (130), the
statistics used (from memory: classical), the appendix. Giudice, Notari, Raidal, Riotto, Strumia,
arXiv:hep-ph/0310123: one part fetched (characters 100000 to 200000), which holds v = 174 GeV and the list of
the two classes of processes but not the rate; so its coefficient is FROM MEMORY and carries no weight (from
memory: reaction density about 3 T^6 mbar^2 / (4 pi^5 v^4), which reproduces eq. (130) with Gamma_W = 2 gamma /
n_l and n_l = 2 T^3 / pi^2).

Conversion to the stored conventions (COMPUTED). Gamma_W / H = z Delta W = T / T_W with
    T_W = pi^{9/2} g_l sqrt(g_*) v^4 / (9 sqrt5 M_P mbar^2),   g_l = 2,   v the STORED v = 246.22 GeV,
(the published v is the stored one divided by sqrt2, so the published 4 v^4 is the stored v^4), M_P the stored
non-reduced Planck mass. Equivalent form through the equilibrium mass: T_W = pi^2 m_* v^2 / (12 mbar^2), and
on the rank-one branch, with K = m_3/m_* the stored washout strength, T_W = pi^2 v^2 / (12 K m_3).
Gamma_W here is the rate at which the B - L density itself is damped (the term -W N_{B-L} of the published
equation), so the fraction lost after reheating at T_R is 1 - exp(-T_R/T_W) <= T_R/T_W.

Exact enclosure (COMPUTED from stored numbers only; the published formula is the one hypothesis).
- mbar^2 = m_3^2 (rank-one branch at leading order, 0.050 +- 0.0006 eV): 2.084e13 < T_W < 2.186e13 GeV.
- m_3^2 <= mbar^2 <= (sum)^2 with the stored sum floor (taken as at most 0.060 eV): 1.482e13 < T_W < 2.186e13.
- no stored mass input beyond m_3 as a lower bound, each mass below 0.12 eV: T_W > 1.235e12 GeV.
- m_* from the stored v, M_P, g_*: 1.070e-3 eV, inside the stored bracket (1.06, 1.15) meV of the stored
  leptogenesis result; through the ends of that bracket T_W lies between 2.06e13 and 2.35e13 GeV.
Against the stored cap 7.3e8 GeV: T_W / cap > 2.0e4 (stored sum) and > 1.6e3 (no stored sum). Lost fraction
at T_R = cap: at most 4.9e-5 (3.5e-5 on the rank-one branch). K3.1 NOT FIRED, with a margin of more than three
orders beyond the factor ten.
Without the cap, on the stored tuned rows (alpha < 8.9, 15.4, 29.2 x 10^11 GeV), (R) alone allows T_R/T_W up
to 0.043 to 0.060, 0.074 to 0.10, 0.14 to 0.20: not negligible at the factor-ten margin. So (W) follows from
the CAP (Premise (EW) and the untuned fit, with (R)), not from (R).

What the store holds (K3.2), by id and version.
- v: quantity.fermi-scale@1, v = 246.22 GeV = (sqrt2 G_F)^{-1/2}; its note: "The store reads v^2 = 2N for the
  rung field". The seesaw entity writes "v approximately 246 GeV". The published rates use 174 GeV: a factor 4
  in v^4, which changes the bound by 4 if mistaken. Resolved above; A must state it in the entity.
- Planck mass: quantity.planck-mass@1 (non-reduced, 1.220890e19 GeV); quantity.reduced-planck-mass@1 exists and
  its note says the store writes the reduced mass with the same letter in the graviton-rate Fact: a factor
  sqrt(8 pi) = 5.0 if confused. The published H uses the non-reduced mass.
- g_*: quantity.sm-relativistic-degrees-of-freedom@1 = 427/4 exactly. Under (R) the plasma is N_f copies of the
  fifteen plus the bosons; with the store's rung sector (two doublets on some branches) g_* is larger and T_W
  grows as its square root: 106.75 is the conservative end.
- Expansion law: not a stored quantity or claim of its own. find_text "1.66" finds it inside
  dark-matter.seeding-gravity-floor-dark-towers-temperature, dark-matter.stored-asymmetry-charge-not-number
  and dark-matter.total-function-thickness. It is the standard law of a radiation plasma: a hypothesis of the
  result (as the run plan says), to be named.
- Light masses: quantity.heaviest-neutrino-mass@1 (0.050 +- 0.0006 eV, "normal ordering, lightest massless");
  pred.neutrino-mass-sum-floor@3 (sum about 0.059 eV under Premise (H), a live prediction, not a theorem);
  neutrino.rank-one-seesaw-ordering-sum-double@9 (rank one at leading order: one nonzero mass; assumes (M),
  (H)); neutrino.seesaw-what-gauge-invariance-proves-what@4 (the block inversion m = -m_D M_R^{-1} m_D^T at
  leading order; one generation as scalars). The light mass MAP is stored only through this formula and the
  eigenvalue statements; no stored mixing data is needed, because the flavour sum is Tr(m m~) = sum of squares.
- Equilibrium mass: not a quantity; the bracket (1.06, 1.15) meV and K in (43, 48) are inside
  neutrino.leptogenesis-suppressed-alignment-reheating-premise-new@8, attributed to Davidson, Nardi, Nir.
- The stored tree-level results in the spacetime algebra are for the photon and gauge quanta
  (synthesis.electron-positron-to-muon-pairs-in-the-spacetime-algebra-lsz-tree-cross-section-and-one-loop-
  unitarity, field-theory.coupled-system-tree-level, synthesis.yang-mills-with-dirac-fermions-...); none has a
  line with a Majorana element, so the amplitude of clause (a) has no stored template with that element.

What the stored leptogenesis proof uses for "by Premise (R) against washout" (read: proof-main.tex of
neutrino.leptogenesis-suppressed-alignment-reheating-premise-new@8). Step (2) of the proof computes K in
(43, 48) from m_3 and the bracketed m_*, and the resonance ratio of the pair; then: "The temperature statement
is Premise (R)". Nothing else. No rate, no Boltzmann factor, no off-shell exchange. The sentences "no heavy
state ever thermalised, the washout of N_u' is Boltzmann-suppressed, the pair was never produced thermally,
and the descent's B - L is untouched" are part of the premise's own text. No stored result bounds this
washout (search_claims and find_text for washout: six entities, all of them the premise, its users, the
registered free input and two setting notes).

The on-shell side, clause (d) (ARGUED; numbers are floating-point estimates, not evidence).
- Published form: the exponent of the washout by inverse decays of a heavy state of mass M and strength K
  after reheating at T_R = M/z_R is (K/4) int_{z_R}^infinity z^3 K_1(z) dz; the whole integral is 3 pi/8
  (exact). Estimates of the integral per unit K: 1.12 at z_R = 1, 0.21 at 5, 6.0e-3 at 10, 5.4e-4 at 13,
  1.0e-4 at 15, 1.3e-6 at 20.
- The coupled state N_u' (mass M_3, K about 45): without any bound on T_R the democratic direction is erased
  (exponent 53). With T_R <= M_3/13 the exponent is below 0.025; with T_R <= M_3/15 below 0.005. (R) asks
  T_R <= alpha, and the premise's text says alpha is nearly two orders below M_3 on the branch taken: then the
  exponent is below 1e-30. So for N_u', (R) is sufficient and far stronger than needed: T_R <= M_3/15 does it.
- The pair at mass alpha: at T_R = alpha (which (R) allows) it is NOT Boltzmann-suppressed (z_R = 1, the
  integral is 95 per cent of its total). Its strength is not stored. A lower bound follows from the stored
  light masses (proved in two lines, standard): with A = M_D M_R^{-1/2} in the heavy eigenbasis the light map
  is A A^T, so sum_j m_j <= ||A||_F^2 = sum_i mtilde_i. With the stored sum about 59 meV and mtilde_u' = m_3
  at leading order, the pair carries at least about m_2, about 9 meV, so K_pair >~ 8 in total and the exponent
  at T_R = alpha is about 9 (in the lepton directions the pair couples to, which after the breaking are not
  orthogonal to the democratic one in general). The leading-order step (mtilde_u' = m_3) is argued.
  So Premise (R) as worded, with equality allowed, does NOT keep the heavy singlets out of the plasma: the
  stored sentence "the pair was never produced thermally" needs T_desc <= alpha/z_0 with z_0 about 12 to 15
  (exponent below 0.01 at K = 8 for z_0 = 12), not T_desc <= alpha. On the stored cap this costs a factor 15:
  T_desc < 4.9e7 GeV, still far above the stored nucleosynthesis floor and far below T_W.
- Verdict for the question "is (R) needed or only sufficient": for the off-shell exchange (W), (R) is neither
  needed nor sufficient; what is needed is T_desc << T_W, about 2e13 GeV, which the cap supplies and (R) alone
  does not. For the on-shell processes a bound of the kind of (R) is needed (without one the democratic
  direction is erased), (R) is sufficient for N_u' with room to spare, and (R) with equality is not sufficient
  for the pair; the sufficient form is T_desc <= min(alpha, M_3)/15.
- The low-temperature formula of eq. (130) is valid for T << M_1. Under the strengthened bound z >= 15 it
  applies; at T near alpha the resonance-subtracted rate differs and the published paper treats it in an
  appendix not read.

## For A

Read of attack-A.md: midway (plan and I1 result 1) and near the end (I1 results 1 to 3; no I3 or I2 result was
in the file at either read, and the I1 entity folder held only check.py).

I1 (your entity synthesis.wave-of-the-two-free-directions-crossing-a-plane-fronted-field-at-first-order).
1. Agreement: M_E = -(k.l)^2 id by my independent route (definition of the contracted curvature of the derived
   metric, no stored second-order map), at your six points and at three with l oblique. gamma/alpha = l^4/2 and
   the eigenvalues +-24 kappa l^4/|b|^4 also agree.
2. State the identification. "Identity" holds with the outgoing directions carried from the incoming ones by
   the null rotation about k (your m_j'). With frames adapted to another null vector Einstein's matrix is
   -(k.l)^2 times a reflection across the transverse part of p (exact; my R5), which looks trace-free. Say in
   the formal statement that the frames are the k-adapted ones and why that choice is the canonical one (k is
   the field's own null direction; the rotor is the stored 1 + (1/2) k v), or state the invariant form: equal
   singular values for Einstein's term, unequal by 1 +- l^4 |q|^4/4 with model D's.
3. Gauge. Your "unchanged, exactly" under a displacement of the wave leg holds only for outgoing directions
   with eps'(k) = 0. In general the change is (1/2) Q(q) [(xi.k1) eps'(k,k) + 2 (xi.k) eps'(l,k)] (exact,
   verified). Please state invariance as "up to a multiple of Q(q), the transverse Laplacian of the profile,
   and exactly in the k-adapted frames".
4. Oblique incidence: your points are head-on (l along e0 - e3). Add one oblique point to the check, or state
   the restriction; my three oblique points give the identity.
5. Controls. Helicity one and a scalar give the same operator Q(p) - f (k.l)^2 (my R3), so the method returns
   "identity" for all three known cases, and a trace-free map for model D, and zero with gauge dependence for a
   wrong vertex (my R6). Model C: its plane-fronted fields are Einstein's (the stored scalar curvature of a
   plane-fronted first-order field is zero, one line), and it is stored at first order only, so it cannot be
   run; do not list it as a passed control. Say "not run, no stored second-order completion".
6. Your result 3 says "(DL) holds in this first-order, thin-front sense for both theories". For model D this
   needs the matter term T_2 of the source and the polarisation tilt, which you list; keep the status of that
   clause "computed at first order under named hypotheses", not "(DL) holds".
7. Scope (K1.6): the published four-dimensional result has Einstein's part as the identity and the cubic part
   only with a flip of helicity, eigenvalues 2 G s (-log|b| +- 3|gamma|/|b|^4) (read in this session through
   the tool; section 3.5). Your eigenvalues give the dictionary |gamma| = 4 l^4; cite it as a comparison read
   through a reading tool, not as a check. The critics' criterion read in session (de Rham, Tolley, Zhang):
   an advance counts only if the correction to Einstein's delay exceeds 1/omega inside the regime of validity.
   Your entity should say that resolvability is not decided.

I3 (nothing of yours to check yet; what your entity must answer).
8. The convention of v: the store has v = 246.22 GeV (quantity.fermi-scale@1); the published rates use 174 GeV.
   My conversion: T_W = pi^{9/2} g_l sqrt(g_*) v^4 / (9 sqrt5 M_P mbar^2) with the stored v and the non-reduced
   stored M_P, g_l = 2; enclosure 1.48e13 < T_W < 2.19e13 GeV with the stored masses. Does your coefficient,
   derived from cross-sections, give the same? State the factor between your Gamma (per lepton doublet?) and
   the damping rate of the B - L density: the published W damps the density itself.
9. g_l = 2 is inferred from the published number 0.186, not read. If your derivation has a different counting
   (per isospin component, or quantum statistics) say what factor it changes; the margin is 2e4.
10. (W) follows from the cap, not from (R): on the stored tuned rows T_R/T_W reaches 0.04 to 0.2. Word clause
    (c) so.
11. The on-shell side: Premise (R) with equality allowed does not keep the pair out of the plasma; from the
    stored masses K_pair >~ 8 (sum of the effective masses >= sum of the light masses, two lines), and at
    T = alpha the exponent is about 9. The sufficient form is T_desc <= min(alpha, M_3)/15. Either adopt that
    form in clause (d) as a named strengthening, or show the pair's couplings avoid the datum's direction.
12. The expansion law is not a stored claim (it appears inside three dark-matter entities); name it as a
    hypothesis, with the non-reduced Planck mass.

I2.
13. Before computing a ratio from a map: the reciprocal keeps each tube-point space (it reverses H and is
    antilinear: the two cancel). The maps that exchange them are the reflection of a spatial direction
    (antilinear) and x -> -x (linear), both outside the identity component. No real-linear map commuting with
    the fifteen generators exists between the two spaces (argued above). So a "ratio fixed by a stored map" is
    a ratio fixed by the hypothesis that a reflection is an isometry; say so. Your route R3
    (C_{+I_4} C_{-I_4}^{-1}) is linear for I_4 and reverses H: check whether it is x -> -x up to a constant.
14. The day 3 entity already says the ratio is fixed by locality under (AF). The stored every-degree theorem
    fixes only the modulus; the sign goes with the bracket. At helicity one the stored field operator has one
    normalisation for both parts. Any value other than 1 at helicity two contradicts the helicity-one case.

## Kill conditions: fired or not, each with its evidence

I1.
- K1.1: NOT FIRED. Einstein's cross term is -(k.l)^2 id in the k-adapted frames at nine points (three
  oblique), by a route independent of A's; A has the same at six. Caveat recorded: in other frames it is a
  reflection (R5), so the statement needs the identification named.
- K1.2: NOT FIRED as a refutation; sharpened. Invariant exactly under displacements of the plane-fronted
  component; under displacements of the wave it changes by exactly (1/2) Q(q)[...] (R4), a multiple of the
  transverse Laplacian of the profile, zero in k-adapted frames and on harmonic profiles. Rotation gauge
  changes: not tested by me (A reports no change).
- K1.3: first prong NOT FIRED for Einstein's theory (R2: no dependence on the front variable in the transverse
  block, off shell); the constrained components do not feed back (argued for the exact field, computed at
  first order). For model D the step is A's (result 3), not recomputed by me.
- K1.4: NOT FIRED as far as I recomputed: the coefficient is l^4/2 relative to Einstein's, nonzero (R7); its
  order against the terms dropped in the thin-front limit is A's.
- K1.5: NOT FIRED. Scalar and helicity one give the common delay and nothing else (R3); model D gives a
  trace-free map; a wrong vertex fails the gauge test (R6). Model C: not run; its plane-fronted fields are
  Einstein's and it has no stored second-order completion (R8).
- K1.6: applied. Nothing here excludes model D or derives (Q'). Resolvability of the fourth-derivative term in
  the regime of a thin front and short wavelength: not decided; the critics' criterion is quoted.

I2.
- K2.1: FIRED, now with a check behind it (the filed entity). No map commuting with the fifteen generators
  relates the two spaces (proved). The reciprocal keeps each space (proved on levels n <= 2). The two
  reflections exchange them (proved) and each carries the invariant form with constant c to the form with the
  same constant on the other space (proved on levels 0 and 1): the ratio is fixed only by the hypothesis that
  a reflection is an isometry, or by locality (stored, under (AF), modulus only).
- K2.2: NOT TESTED. The match with the form of (AF) was not computed; the reduction to one exact level-one
  computation is written under I2.
- K2.3: NOT TESTED (no explicit map written).
- K2.4: NOT FIRED. The filed entity pins the tube-point theorem only; neither (TT), (AF) nor the storey
  premise is an input; (TT) is in no relevant past cone (by id, limit 5000). The imported palatial relation
  and unused postulates of other subjects come with the pin's cone and are named in the entity's note.
- K2.5: NOT FIRED. Every clause was run at helicity one (weight 2) and holds, with the reciprocal's constant
  +1 there; the stored Maxwell field operator has one normalisation for both parts, consistent with a
  reflection taken as an isometry and with locality.
- K2.6: MET. Title and one-liner say what is computed and that the ratio is not fixed, (H5) and completeness
  untouched, nothing derived or constructed.

I3.
- K3.1: NOT FIRED. T_W > 1.48e13 GeV (stored masses), cap 7.3e8 GeV: margin above 2e4. Without the cap, on the
  tuned rows, it WOULD fire (T_R/T_W up to 0.2): (W) follows from the cap, not from (R).
- K3.2: FIRED in part, as a list of named inputs: the convention of v (factor 4), reduced against non-reduced
  Planck mass (factor 5), the expansion law (not a stored claim), the sum of squares of the light masses
  (stored through m_3, a live prediction for the sum, and rank one at leading order under (M), (H)), g_*
  (106.75 is the conservative end). None changes the verdict of K3.1 at the worst case (T_W > 1.2e12 GeV).
- K3.3: not tested by me; the published formula's statistics were not read.
- K3.4: my conversion of the published rate is in the file; A had no coefficient at my last read, so the
  comparison is pending. The published omega is reproduced from stored constants to one per cent with g_l = 2.
- K3.5: applied; one more condition found: the on-shell processes at T near alpha (the pair), which (R) with
  equality does not exclude.
- K3.6: A's.

## Unexpected links

1. The off-shell washout temperature is already in the store in another guise: T_W = pi^2 v^2 / (12 K m_3) on
   the rank-one branch, with K = m_3/m_* the washout strength that the stored leptogenesis result brackets in
   (43, 48). No new constant enters hypothesis (W) beyond the ones that result holds.
2. The stored mass-sum floor bounds the pair's on-shell strength from below (sum of effective masses >= sum of
   light masses), so pred.neutrino-mass-sum-floor and Premise (R) are linked: a massless lightest neutrino with
   m_2 near 9 meV means the degenerate pair washes with K >~ 8 if the plasma reaches alpha.
3. Einstein's cross term is "the polarisation is carried by the null rotation about k": the same rotor
   1 + (1/2) k v that the stored four-models result (clause (i)) and the stored soft-source clause use. The
   identity of Einstein's term and the covariance condition "J(k) is a multiple of k" are one fact seen twice.
4. Frames adapted to two different null vectors differ by the reflection across the transverse momentum; on
   the two free directions that is a helicity exchange without any dynamics. A candidate bound "no exchange of
   the two helicities" (day 2, decision 9) must be worded relative to the k-adapted identification, or it is
   frame dependent.
5. The published helicity-flip term and the stored D^4 class are the same object; dictionary |gamma| = 4 l^4.
6. The reciprocal of the first paper, acting on the free curvature, is the time-reversal-like element (keeps
   helicity); the helicity exchange needs a reflection of a spacetime direction. The stored frequency-sign
   result for spinors (flips exactly under P and PT) is the same statement at helicity one half.
7. Model C cannot be told from Einstein's theory by any plane-fronted test at first order: the scalar
   curvature of a plane-fronted first-order field vanishes identically.

## Proposed text for the open-problem records

op.einstein-from-the-field-theory, `known`, add: "17 December 2026: Einstein's cross term between a
plane-fronted component and a wave of the two free directions, paired on shell with the outgoing directions
carried by the null rotation about k, is -(k.l)^2 times the identity (two independent computations); in frames
adapted to another null vector it is that multiple of a reflection, so the statement is relative to the
identification. Under a displacement of the wave it changes by a multiple of the transverse Laplacian of the
profile. A scalar and a wave of helicity one on the derived metric have the same operator. Model D's term is
(l^4/2) D^4 f in the same units. Model C has the same plane-fronted fields as Einstein's theory and no stored
second-order completion. Not done: resolvability of the fourth-derivative term; beyond first order in the
plane-fronted field; the cone."

op.gravitational-field-at-null-momentum, `known`, add: "17 December 2026: the reciprocal keeps each tube-point
space; the maps that exchange the two are reflections of a spacetime direction, outside the identity
component; no map commuting with the fifteen generators relates them (argued). The ratio of the two constants
is fixed in modulus by the stored locality theorem under (AF) and in sign with positivity; a reflection taken
as an isometry would fix it too, and is not stored. At helicity one the stored field operator has ratio 1.
Proved on 17 December 2026 in synthesis.reflections-and-the-reciprocal-on-the-tube-point-spaces-of-the-free-
first-order-curvature (levels 0 to 2 for the maps, levels 0 and 1 for the forms). Not done: the match of the
invariant form with a form of constant weights at level one; the explicit map on the lowest states."

op.matter-asymmetry-origin, attack item (W), replace "The standard estimate, cited from memory and not stored"
by: "The published rate (Buchmuller, Di Bari, Plumacher 2004, eqs. (130), (131), read in session on 17
December 2026) gives Gamma/H = T/T_W with T_W = pi^{9/2} g_l sqrt(g_*) v^4 / (9 sqrt5 M_P mbar^2), g_l = 2, v
= 246.22 GeV; with the stored masses 1.5e13 < T_W < 2.2e13 GeV. Under (R) with the stored cap the loss is
below 5e-5; on the tuned rows (R) alone allows up to 0.2. Not stored as a result unless the rate is derived or
imported." Item (b), add: "(R) with equality does not exclude on-shell washout by the degenerate pair: the
stored masses give K_pair >~ 8 (argued); the sufficient form is T_desc <= min(alpha, M_3)/15."

## What the maintainer would change, exactly

1. neutrino.r-descent-reheats-below-lower-heavy (a postulate; Leon's decision): the sentence "under it no heavy
   state ever thermalised ... the pair was never produced thermally" is not implied by T_desc <= alpha with
   equality. Either reword the premise to T_desc <= alpha/z_0 with a stated z_0 (15 gives an on-shell exponent
   below 0.005 at K = 45), or keep the inequality and move the sentence to a result that proves it from a
   bound on the pair's coupling.
2. neutrino.leptogenesis-suppressed-alignment-reheating-premise-new, one-liner: "by Premise (R) against
   washout" covers the on-shell washout only (and by assertion); add "the exchange of virtual heavy states is
   not covered by (R); it is slow below about 10^13 GeV (published rate), which the stored cap ensures".
3. synthesis.conditional-inheritance-of-b-minus-l-..., hypothesis (W): replace "the standard estimate ... about
   10^13 GeV" by the number with its source and conventions once a result or an import holds it.
4. quantity.fermi-scale: a note that published leptogenesis rates use v/sqrt2 = 174.10 GeV.
5. A quantity or Fact for the expansion law of a radiation plasma with the non-reduced Planck mass (three
   entities use the 1.66 form without a common source).
6. synthesis.storey-helicity-modules-..., clause (vii)(c): after "fixes by locality, under (AF)" add "in
   modulus; the sign goes with the bracket (clause (ii) of the every-helicity theorem)", and a pointer to the
   entity filed here; its sentence "the parity map ... carries V_t to V_{-t} ... neither step is carried out"
   can now cite clause (ii) of that entity.
7. synthesis.delay-maps-across-a-plane-fronted-field-...: in Hypothesis (DL) add that the polarisation of the
   outgoing wave is compared with the incoming one through the null rotation about k.

## Next steps per thread

Thread 1, Einstein.
- Put the frame statement (R5) and the exact gauge formula (R4) into A's entity, or file them as a short
  companion after review.
- Model C at second order: write the completion by the square of the curvature scalar in the stored language
  and run the same pairing (expected: Einstein's value; a real control).
- Second order in the plane-fronted field for model D (is the exact plane-fronted field still a solution? The
  square of the curvature of a plane-fronted field is of type N; Theta of a single plane-fronted field at one
  null direction is expected to vanish, which would make the profile equation unchanged at all orders: one
  exact computation).
- Resolvability: the size of the advance against the wavelength at the edge of first order, with N crossings.
Thread 1, storey.
- Done in the second half: the reflections and the reciprocal on the two spaces (filed).
- The level-one comparison of the invariant form with a form of constant weights (the reduction is written
  under I2): one exact computation; then the same at helicity one against the stored Maxwell modes.
- The reflection x -> -x (or the spatial reflection) against the storey's exchange of the two kinds of
  oscillator variables through the day 3 dictionary. If they correspond, the storey's single Fock form fixes
  the ratio to 1 with no appeal to locality.
- The explicit map on the five lowest states.
Thread 6.
- Derive the two cross-sections in the spacetime algebra (A's clause (a)) and compare with the converted
  published coefficient above.
- The pair's coupling after the breaking (K_pair as a function of the breaking), exactly on the stored
  matrices; then the on-shell bound as a theorem with z_0.
- Flavour: which lepton directions the pair washes, against the direction of the datum.

## Decisions for Leon

1. Premise (R): reword to a strict form (T_desc <= min(alpha, M_3)/z_0, z_0 about 15), or keep it and record
   that it does not by itself keep the degenerate pair out of the plasma? Recommendation: record now; reword
   after the pair's coupling is computed.
2. Hypothesis (W): once A's rate is reviewed, state it in the inheritance theorem as "follows from the stored
   cap (Premises (R), (EW), the untuned fit) and the published rate", not "follows from (R)"? Recommendation:
   yes, in that wording; without the cap (W) stays a hypothesis.
3. Import the published low-temperature rate (Buchmuller, Di Bari, Plumacher 2004, eqs. (130), (131)) as a
   Fact, after a reading of the paper itself and not of a tool's summary, with the convention of v stated?
   Recommendation: only if A's derivation in the spacetime algebra is not completed; g_l = 2 must be read.
4. A stored quantity or Fact for the expansion law of a radiation plasma and for the equilibrium mass m_*.
   Recommendation: yes; three entities and this thread use them unsourced.
5. Hypothesis (DL): add the clause that polarisations are compared through the null rotation about k.
   Recommendation: yes (wording; the classification is unchanged).
6. Thread 1, storey: is "a reflection of a spacetime direction is an isometry of the one-particle form" to be
   a named hypothesis, or is locality (already inside (AF)) the intended source of the ratio? Recommendation:
   locality; name the reflection only as an alternative.
7. Day 2's decision 9 ("no exchange of the two helicities at first order in a plane-fronted field" as a
   candidate for (Q')): word it relative to the k-adapted identification, or it is frame dependent.
   Recommendation: reword before any further test.
8. Nothing to import was needed. Filed in the second half: one entity,
   synthesis.reflections-and-the-reciprocal-on-the-tube-point-spaces-of-the-free-first-order-curvature. Its pin
   of the tube-point theorem brings that theorem's cone (the imported palatial relation and postulates of
   other subjects, unused). Ask for a self-contained version (no pin) in a later pass, as day 3's decision 10
   asks for the storey result? Recommendation: yes, together with that one.
9. Decision 1 of day 3 (put the storey premise forward as the source of the existence of states "after the
   two computations"): one of the two is now done, with the outcome that the storey premise does not fix the
   ratio of the two constants by itself; it needs a reflection as an isometry or locality. The other (the
   match with the form of (AF)) is reduced to one exact level-one computation, not run. Recommendation: wait
   for that computation; if you decide now, word the premise as supplying states on each helicity module and
   name "reflection invariance or locality" as the second ingredient.
10. The first-half items for I1 and I3 were not filed by this attacker (the Einstein number is A's theorem;
    the on-shell washout point rests on a published formula read through a tool and on float estimates).
