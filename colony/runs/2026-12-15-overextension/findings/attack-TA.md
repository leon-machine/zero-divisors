# attack-TA (constructive): clauses (A), (B), (C), then (E)

Status of this file: section 0 and section 1 were written before any script was run. Disclosure: while reading
the stored entities I did hand algebra on paper-sized identities (the Gram matrix of the three axes, the inner
product of two points of the stored parametrisation). Those are recorded in section 1 as expectations, not as
results; nothing below section 1 is claimed on their strength.

## 0. What the store already says (lookups only)

- `synthesis.kasner-wall-matter-maxwell-bounces-stiff-moves-residue` (v3) already holds: the DeWitt form
  G(x, y) = sum x_l y_l - (sum x_l)(sum y_l) on velocities of the logarithmic scales, C = -(1/2) G(alpha', alpha'),
  the inverse form on linear forms, "both limiting velocities lie on the null cone of G" (proof of (ii)), and
  clause (ii): a single exponential wall reflects the velocity by the G-reflection in the kernel of its form,
  which for the form alpha_1 (Maxwell) and 2 alpha_1 (curvature) is the BKL law. So two parts of (A) (the null
  cone and "the law is a reflection") are STORED. They are not results of this run.
- `synthesis.bkl-bounces-no-framewise-invariant` (v2): the law, p(u), u -> u - 1 and u -> 1/(u - 1), rational
  orbits end at Schwarzschild's exponents and then at the Taub point, no continuous invariant, the golden epoch
  is the fixed point, continued fractions named.
- `synthesis.kasner-curvature-wall-is-negative-weight-helicity` (iv): the law derived for the Bianchi II wall.
- The transport, as stored: `obj.transport.null-lift-completion`, `transport.minimality` (the minimal null-lift
  completion of a nondegenerate (V, Q) is the adjunction of one hyperbolic plane), `obj.transport.transport` (the
  transport of a nondegenerate (V, Q) is that completion with the null-ray representation; the transported
  reciprocal is the involution iota), `transport.totality` (iota[N] = [e_+ N e_+] is total, equals x -> x/Q(x) on
  invertible vectors, sends each x_0 with Q(x_0) = 0, "a null vector or the origin", to [x_0 + n_inf/2]),
  `transport.swap-rescale-normal-form` (iota(s, x, t) = (2t, x, s/2); three strata of ideal points),
  `transport.descent-read-out-map`, `transport.group-null-rotations` (R_u = 1 + v u, an abelian group isomorphic
  to (U, +)), `transport.representation-independent-minimality-completion` (any nondegenerate space whose null
  cone carries a normalised conformal chart of (V, Q) has p'' >= p + 1, q'' >= q + 1),
  `transport.rule-1-morita-trivial` (Cl(p+1, q+1) = M_2(Cl(p, q)) with the ladder pair as off-diagonal units),
  `conformal.minimal-nondegenerate-completion` (a space with radical of dimension r completes minimally to
  signature (p + r, q + r), uniquely up to an isometry fixing the space pointwise).
- The stored point embedding: `obj.std-algebra.conformal-algebra` and store/conventions.md, T01 form:
  X(x) = n_0 + x + (1/2) Q(x) n_inf with B(n_0, n_inf) = -1, and e_+ = -(n_0 - n_inf/2) with Q(e_+) = 1
  (`note.transport.setting-totality-transported-reciprocal`).
- Searches of the stored statements and proofs (grep over store/claims/*/entity.md, proof-main.tex, objects,
  notes; case-insensitive), 15 December: "PGL" 0 hits; "root lattice" 0; "fractional linear" 0; "Gauss map" 0;
  "ideal triangle" 0; "Serret" 0; "quadratic irrational" 0; "over-exten/overexten" 0; "Farey" 0; "SL(2,Z)" in
  three spellings 0; "Coxeter" 1 (a Standard Model currents entity, unrelated); "Weyl group" 1 (dyadic atoms,
  unrelated); "continued fraction" 1 and "golden" 1 (both `synthesis.bkl-bounces-no-framewise-invariant`);
  "DeWitt" 4 (one relevant, the wall-matter entity); "minisuperspace" 2; "billiard" 6 (all name the picture,
  none states a group); "Taub point" 4; "null cone of G" 1 (the wall-matter proof).

## 1. Registration before computing

### 1.1 The stored theorem each of (B) and (C) would be an instance of, with hypotheses one by one

(B) would be an instance of `conformal.minimal-nondegenerate-completion` (v6) with r = 1.
Its hypotheses, to be checked with exact arithmetic:
- H-B1. (W_0, B) is a real quadratic space with radical R of dimension r >= 1. Candidate: W_0 = real span of the
  two wall vectors that act within an era (the curvature wall a and one exchange b), B = the restriction of the
  form of W. To check: the restricted Gram matrix has rank 1, radical spanned by delta = a + b.
- H-B2. The nondegenerate part has a signature (p, q). To check: (1, 0), so m = 2.
- H-B3. A completion is a nondegenerate quadratic space containing W_0 with Q restricted to W_0 equal to B. To
  check: W is nondegenerate of dimension 3 = m + r.
Then the theorem gives: signature of W is (p + r, q + r) = (2, 1) (to be compared with the direct signature of
the stored form), and W is the unique minimal completion up to an isometry fixing W_0 pointwise.
What the theorem does NOT give, and (B) asks: anything about lattices. The integral question is separate
arithmetic: classify the integral lattices of rank 3 in W that contain the era's lattice A = Z a + Z b, up to
(i) isometries fixing A pointwise and (ii) isometries preserving A.
Expectation, to be tested: the real statement holds but is thin (every degenerate plane of a (2,1) space has
this property, so it uses only that the two walls of an era fix a common null vector); the integral completion
is not unique.

(C) would be an instance of the stored transport of a nondegenerate quadratic space
(`obj.transport.transport`, `transport.minimality`, `transport.totality`, `transport.swap-rescale-normal-form`,
`transport.group-null-rotations`, `transport.descent-read-out-map`) applied to a line (V, Q) of signature (1, 0).
Hypotheses, one by one:
- H-C1. (V, Q) is a nondegenerate real quadratic space. Candidate: V = R e, Q(e) = q > 0, to be found. This is
  the only hypothesis of `transport.totality` and of `obj.transport.transport`. To state plainly whatever the
  outcome: a definite line has no isotropic vector, so the trigger of Rule 1 in `transport.transport-principle`
  ("at an isotropic vector", which by `transport.existence-locus-type-n` needs pq != 0) is ABSENT; the only
  failure of the reciprocal on the line is the origin, which `transport.totality`(3) covers ("a null vector or
  the origin"). The algebra Cl(1, 0) has a central idempotent (p - q = 1 mod 4), for which the stored algorithm
  prescribes Rule 2, not the hyperbolic plane.
- H-C2. The completion is V + H with H spanned by null n_0, n_inf, B(n_0, n_inf) = -1, and
  X(x) = n_0 + x + (1/2) Q(x) n_inf. To check: there are n_0, n_inf, e in W with these relations and
  X(u e) proportional to the stored p(u) for all u, with the stored form or a named multiple of it.
- H-C3. e_+ = -(n_0 - n_inf/2), Q(e_+) = 1, and iota = conjugation by e_+. To check: whether the era's
  reciprocal u -> 1/u is conjugation by this e_+ or by another vector, and by which.
- H-C4 (`transport.group-null-rotations`). v null with hyperbolic partner w, U = {v, w}-perp nondegenerate,
  R_u = 1 + v u. To check: the epoch step u -> u - 1 is the action of one R_u with v on the ray of n_inf.
- H-C5 (`transport.representation-independent-minimality-completion`). A normalised conformal chart
  Phi(x).Phi(y) = -(1/2) Q(x - y). To check: the map u -> (unnormalised) p(u) satisfies it for the line found
  in H-C1.
Every choice is to be named: the scale of the form, the origin, the point at infinity, the unit and the
orientation of the line; and in how many ways the Kasner circle supplies them.

### 1.2 Kill conditions I test, and how (registered before computing)

- K1, for (B): fires if H-B1 to H-B3 fail in the stored form. Also reported, whatever the formal outcome: whether
  the instance has content beyond "two reflections with a common fixed null vector".
- K1, for (C): fires if no (n_0, n_inf, e) exists with X(u e) proportional to p(u) in the T01 convention for the
  stored form or a fixed positive multiple, or if the era's reciprocal is not conjugation by the stored e_+ for
  any such multiple. A pass "up to one fixed isometry and a scale" requires the scale to be named and the same
  scale to serve H-C2, H-C3 and H-C4 at once.
- K2: classify, by exact enumeration and by a short proof, the integral rank 3 lattices Lambda in W with
  A = Z a + Z b contained in Lambda. Invariants: k = B(v, delta) for a third generator v, the parity of
  Q(v), the residues of B(v, a). K2 fires if (a) more than one class exists at the least determinant, or
  (b) the lattice L of the three walls is singled out only by the third wall or by a choice of scale that no
  stored rule fixes. I also test whether the stored transported reciprocal preserves the integral lattice
  Z n_0 + Z e + Z n_inf of the stored form of the completion: if it does not, the integers and the stored
  reciprocal cannot be read in one normalisation, and that is reported under K2.
- K3 (TB's in full; my part): for each clause I state whether a stored theorem is applied with its hypotheses
  checked (not a relabelling) and what is textbook. I expect the group (PGL_2(Z)), its presentation, the lattice
  and the orbit statements to be textbook, and say so in the entity if one is filed.
- Not mine: K4 (TB), K5 (TB). I report anything I meet that bears on them.

### 1.3 Routes

1. The problem's own (cosmological billiards): walls as covectors, Gram matrix under the inverse form. Delivers
   the group quickly; needs the symmetry walls, which the stored class does not have as dynamical walls (the
   exchanges of axes are relabellings there). Fails as a stored derivation for that reason.
2. From the transport subject: start from the line of the Kasner parameter and build W as its stored
   completion; read the three generators as the model's reflection of the line, a point reflection and the
   transported reciprocal. Delivers (C) as an instance of stored theorems and the fractional linear action
   through the stored matrix-unit isomorphism. Fails if the scales do not match (K1 for (C)).
3. Mine: the three axes. The coordinate vectors of the logarithmic scales are null for the stored form
   (expected: they are the three Taub points, pairwise products equal). Then W, the lattice and the group are
   the data of three null lines with a symmetric normalisation: the group is generated by the permutations of
   the axes and the reflection that fixes two axes. Delivers (A) and the lattice with no wall form taken from
   the literature. Fails if the reflection fixing two axes is not the stored law.
Choice: route 3 for (A) and the lattice, route 2 for (C), the stored completion theorem for (B). Reason: each
uses only stored data (the form, the law, the axes, the T01 model).

## 2. Results (written after computing)

Scripts (exact rationals, lib/GA.py; Cl(S) computed in the orthonormal frame e = (-1,1,1), e_+ = (0,-1,1),
e_- = (0,1,1), squares 1, 1, -1 for Q = -C): work/TA/s1_form_group.py (form, axes, reflections, the model in
both normalisations), s2_lattice.py (K2: integral completions, invariant lattices, the stored e_+ with G),
s3_debug.py (pieces of the check), s4_pell.py (the Pell comparison). The filed check repeats all of it.

Name of the space: the store uses W for the vector space of the spacetime algebra (Lambda^2 W = so(1,3) in the
BKL entities), so the space of velocities of the logarithmic scales is S here and in the entity (TB's T9; taken).
Axes t_1, t_2, t_3 (on t_l only scale l moves). Two stored normalisations of one form: the DeWitt form G(x, y),
and the constraint function C = -(1/2) G(v, v). Q(v) = -C(v) = (1/2) G(v, v) = -(v1 v2 + v2 v3 + v3 v1), so in
Cl(S) the square of a vector is Q(v) and x y + y x = G(x, y). RUN.md's "Q(a) = 2" is G(a, a) = 2; Q(a) = 1.

### 2.1 Filed
ONE entity, status proved, all gates clean:
  store/claims/synthesis.kasner-bounce-group-three-null-axes-a-switch-and-the-era-map-as-translation-and-reciprocal/
  title "The group of the BKL law: three null axes, a switch, translation and reciprocal"
  (retitled at the end on TB's point that "bounce group" should not name a group containing relabellings;
  the id keeps the earlier wording because TB's proposed record text cites it; no change of statement)
  pins (each cited in the proof at the step that uses it and touched by a check):
    synthesis.kasner-wall-matter-maxwell-bounces-stiff-moves-residue@3, synthesis.bkl-bounces-no-framewise-invariant@2,
    transport.totality@3, transport.group-null-rotations@5, transport.descent-read-out-map@2,
    conformal.minimal-nondegenerate-completion@6, synthesis.set-and-clear-of-a-bit-generate-the-hyperbolic-plane@1,
    synthesis.integer-clifford-algebras-contain-no-switch@1; about: obj.std-algebra.conformal-algebra, obj.transport.transport.
  gates (each as flock /tmp/gate-0.lock ...): tp.lint 0 errors 0 warnings; tp.checkone 7 of 7 pass; tp.mutants no
  weak function (0, 0, 0, 0, 0 and twice 1 of 8 sampled perturbations survive; the two survivors are the
  divisor 2 in a Gram matrix whose signature is then read, harmless); colony/check4.py exit 0, "0 error(s), 0
  other finding(s); check result: pass".
It is a BRIDGE entity: known mathematics in the store's terms, labelled so in its note, technical text and lay
text. Labelled transport-convenient. No second entity: nothing else reached the standard, and one merged entity
is easier to referee than two that cite each other. Not filed: the Pell comparison (2.6), the invariant
lattices (2.3), the modulo 2 statement (TB's entity).

### 2.2 Clause (A): the reflection  [proved, except where marked]
- STORED already, cited and not claimed: the form G, the null cone ("both limiting velocities lie on the null
  cone of G"), "a wall reflects in its hyperplane", the integer formula of the law (wall-matter entity, clause
  (ii) and its proof).
- The Kasner circle is the projectivised null cone of S: Q is positive definite on sigma = 0, so a nonzero null
  vector has nonzero sum, and v -> v / sigma(v) is a bijection from null lines to the circle. [proved]
- Route 3 worked: the three coordinate axes are null with equal pairwise products (t_l t_m + t_m t_l = -1), and
  they are the three Taub points. The three Taub lines determine the axes up to ONE common factor (equal
  pairwise products), so the lattice L = Z t_1 + Z t_2 + Z t_3 is fixed by the three lines up to scale and no
  normalisation of a wall form enters it. In G it is the even lattice with Gram matrix I - J, determinant -2:
  the <2> plus hyperbolic plane of the pre-test. The three wall vectors of RUN.md (a, and the two exchanges) are
  a basis of Z^3 (determinant -1), so "the lattice of the walls" is the coordinate lattice. [proved]
- The stored law with bouncing axis l is the versor action v -> -a_l v a_l^{-1} of a_l = t_l - t_m - t_n
  (integer coordinates, G(a, a) = 2, Q(a) = 1), followed by the normalisation, with sigma -> 1 + 2 p_l. It is
  the stored R_omega for omega = alpha_l. The exchange of axes l, m is the versor action of t_l - t_m, of the
  same square. [proved; the stored value p_1' = 52/133 at u = 13/4 is reproduced]
- On the parameter: bounce on axis 1 is u -> -u; exchange 1,2 is u -> -1 - u; exchange 2,3 is u -> 1/u; the
  other two bounces are u -> -u - 2 and u -> -u/(1 + 2u). The stored epoch step u -> u - 1 is (exchange 1,2)
  after (bounce), and the era-end step u -> 1/(u - 1) is (exchange 2,3)(exchange 1,2)(bounce). [proved]
- The group. Gamma_0 = generated by the three bounces: every element is the identity on L/2L, and for labelled
  axes this is the group of the dynamics (in the stored class the exchanges carry no potential: they are
  relabellings; TB's T2, taken). Gamma = generated by one bounce and the exchanges = Gamma_0 semidirect S_3.
  Relations that hold: involutions, (x_12 x_23)^3 = 1, (s_1 x_23)^2 = 1, and s_l s_m and x_12 s_1 unipotent with
  one Jordan block, so of infinite order. Gamma acts FAITHFULLY on the null lines (it preserves the two halves
  of the negative cone, so -1 is not in it), and on u it is the group of ALL integer fractional linear maps of
  determinant +-1 (Euclid's algorithm on the first column). [proved] That the listed relations are all the
  relations (the Coxeter presentation) is classical, cited from memory, not proved and not used. The wall
  vectors a_1, a_2, a_3 alone span a sublattice of index 4 (coordinates of one parity).
- Labelled dynamics, a detail the unordered u hides [computed]: from u = 22/7 the bouncing axes are
  1,2,1,2,3,2,3,2,3,2 and the orbit ends on axis 2. Within an era two CURVATURE walls alternate (two bounces are
  u -> u - 2); "the curvature wall and one exchange" of RUN.md (B) is the unordered bookkeeping of the same thing.

### 2.3 Clause (B): the lattice and the transport  [real part proved and thin; integral part proved, negative]
- H-B1 to H-B3 hold. A = Z a_1 + Z c_21 (the two vectors whose versors make the epoch step): Gram for G is
  [[2,-2],[-2,2]], rank 1, radical Z t_3 (a_1 + c_21 = -t_3); the real span is t_3-perp, nondegenerate part of
  signature (1,0); S is nondegenerate of dimension 3 = m + r. So S is a minimal completion in the sense of
  conformal.minimal-nondegenerate-completion with r = 1, signature (2,1) as that theorem gives. [proved]
- Added: the only isometry of S fixing t_3-perp pointwise is the identity (Q(t_2 + s t_3) = -s). [proved]
- Content: none beyond "the two reflections of an era fix a common null vector". The same sentences hold for
  n-perp, n null, in every nondegenerate space. Said in the entity, clause (vi)(b). (TB's T7: I know of no
  statement of (B) over the reals that fails for a general null hyperplane of a (2,1) space.)
- What the integers add [proved, clause (vi)(b)]: lattices A + Z v with integer G are parametrised by
  x = G(v, a_1), y = G(v, c_21), z = G(v, v); determinant -2 k^2, k = x + y. At the least determinant (k = +-1)
  there are EXACTLY FOUR, by the parities of x and z: two even (Q integer valued), L = A + Z c_32 and its image
  under the reflection in a_1 - c_21 (which exchanges a_1 and c_21: the point reflection of the line at
  u = -1/4, not an integer map); two odd, one of them A + Z e_+' where e_+' = t_3/2 - t_2 is the stored e_+ of the
  model written with G. Neither the completion theorem nor integrality selects L; the third generator c_32 does.
- Not in the entity [computed, s2_lattice.py]: the group does not determine a lattice either. Among sublattices
  of Z^3 containing 8 Z^3 there are four Gamma-invariant ones not inside 2 Z^3: Z^3, {sum even} (index 2),
  {coordinates of one parity} (index 4, = the span of the three wall vectors) and Z(1,1,1) + 4 Z^3 (index 16).
  L is singled out among them as the lattice of the axes.

### 2.4 Clause (C): the line and its reciprocal  [proved, as an identity; a dictionary entry]
- H-C1: V = R e with e = -a_1, Q(e) = 1. Nondegenerate: the hypothesis of transport.totality and of
  obj.transport.transport holds. As registered: a definite line has NO isotropic vector, so the case of the
  stored trichotomy that prescribes the hyperbolic plane is absent; Cl(1,0) has a central idempotent, for which
  the stored algorithm prescribes Rule 2. What is repaired is the origin only (totality (3) with x_0 = 0).
- H-C2 holds VERBATIM, no isometry needed: n_0 = t_2, n_inf = 2 t_3 (n_0 . n_inf = -1), and
  N(u) = (1 + u + u^2) p(u) = X(u e) = n_0 + u e + (1/2) Q(u e) n_inf in the T01 convention.
- H-C3 holds: the stored e_+ = -(n_0 - n_inf/2) = t_3 - t_2, the vector of the exchange of axes 2 and 3; the
  stored iota is u -> 1/u.
- H-C4 holds: the epoch step is conjugation by R = 1 + n_inf (-e/2) = -c_21 a_1, the stored null rotation R_x
  with v = n_inf, x = -e/2; R X(u e) R^{-1} = X((u - 1) e) as vectors; k epochs are R_{kx}.
- H-C5 holds: N(u) . N(u') = -(1/2)(u - u')^2 = -(1/2) Q(u e - u' e): a normalised conformal chart.
- So: the era-end step is "a null rotation by a unit vector, then the stored transported reciprocal", in the
  store's words, in the normalisation Q = -C. The points where the reciprocal of the line fails: the origin
  u = 0 is the Taub point t_2 = (0,1,0), the ideal point is the Taub point t_3 = (0,0,1). The third Taub point
  t_1 is u = -1, and it is one of the two FIXED points of the reciprocal; the other is u = 1, Schwarzschild's
  exponents (-1/3, 2/3, 2/3); the bounce exchanges those two (the stored "bounce from Schwarzschild's exponents
  to (1,0,0)"). A stored rational orbit reaches u = 1, R carries it to the origin, iota to the ideal point,
  where the stored read-out is undefined: the orbit stops where the read-out refuses.
- Choices, all named: (1) the scale, see 2.5; (2) an ordered pair of Taub lines as origin and ideal point: six
  frames, permuted by S_3; the stored p(u) is the frame (t_2, 2 t_3, -a_1). Given the ordered pair, the frame
  is unique up to an overall sign (proved in the entity). Nothing else.
- Content (TB's T5, conceded): every parametrisation of degree 2 of a conic by null vectors is a stored point
  embedding, and the transport of the line R, Q = x^2 is already in the store as a remark, called classical
  (note.transport.setting-euclidean-plane-inversion-circle-riemann, last paragraphs; the primer note). What
  (C) says about Kasner epochs beyond that general fact is only which stored operation each stored step is
  (bounce = reflection of the base; exchange of the two axes that do not bounce = iota; epoch = unit null
  rotation; Taub points = origin, ideal point and a fixed point; Schwarzschild's point = the other fixed point).
  That is a dictionary entry, transport-convenient at most. Labelled so in the entity.

### 2.5 The scale (K1 for (C), K2)  [proved, clause (vi)(a)]
The stored equations fix the form up to a nonzero factor ((G, V) -> (lambda G, lambda V) leaves them unchanged).
- With G itself: N(u) = n_0 + u e + (1/2) G(ue, ue) t_3 with n_inf' = t_3, G(e, e) = 2; the lattice Z e + Z n_0 +
  Z n_inf' is L. But the stored e_+' = t_3/2 - t_2 is not in L, acts as u -> 1/(2u), sends t_1 out of L, and its
  product with the exchange of axes 1, 2 has order 4, not 3.
- With Q = -C: the stored iota is u -> 1/u, the roots have Q = 1, and n_inf = 2 t_3 is not primitive in L.
- One real number decides it: in the conformal space of a line whose translation step e has Q(e) = q, the point
  reflection b and e_+ have (b . e_+)^2 = (q/4) Q(b) Q(e_+); the product has order 3 only for q = 1 (4 for
  q = 2, 6 for q = 3). So the era map is "translation and the stored reciprocal" exactly when the epoch step is
  a translation by a UNIT vector, and what fixes that is the relation (x_12 x_23)^3 = 1, the three axes being
  permuted: a property of the law, not of the transport and not of the stored equations.
So TB's T1 is answered: the entity uses Q = -C throughout, states G(a, a) = 2 only as the value of the DeWitt
form, and never puts "Q(a) = 2" and "the stored transported reciprocal" in one normalisation.

### 2.6 Clause (v) of the entity: which integers  [proved; uses two stored theorems]
v = t_2 and w = -t_3 satisfy v^2 = w^2 = 0, v w + w v = 1: a switch in the sense of
synthesis.set-and-clear-of-a-bit-generate-the-hyperbolic-plane (hypothesis of its clause (iii) checked:
(alpha v + beta w)^2 = alpha beta). e^2 = 1 anticommutes with both, t_1 = -e + v - w. The ring of the axes over
Z is free on the eight products {1, e}.{1, v, w, vw}. The transported reciprocal is conjugation by v + w, the
stored exchange of the two states. By synthesis.integer-clifford-algebras-contain-no-switch (ii) there is NO
unital ring homomorphism from that ring to Cl_Z(p,q) for any p, q. The orthonormal frame e, e_+, e_- spans a
sublattice K of index 2 (x_2 + x_3 even), preserved by the bounce and by the exchange 2,3 and NOT by the
exchange 1,2 (it sends e_+ to e + e_+/2 - e_-/2), hence not by the epoch step. So (TB's T4): the stored
integer object that carries the law is <1> plus the set-and-clear plane; the integer Clifford algebra of an
orthonormal frame, which is what premises (F2), (F3) give, does not. "Read over the integers (premise (F3))"
is false as worded.

### 2.7 Clause (E): what is invariant  [proved where marked; classical throughout]
- Invariants of the law are functions on the orbits of Gamma on the circle (unordered epochs), of Gamma_0 for
  labelled epochs. [proved, trivial direction]
- Rational: the orbit of the three axes is the set of null lines that meet L (u rational or the line of t_3).
  [proved; that a rational orbit ends at a Taub point after finitely many steps is STORED]
- Tails: irrational u, u' are in one orbit exactly when their continued fractions have a common tail, and for
  u, u' > 1 exactly when some iterates of the law coincide. This is Serret's theorem; proved in the entity from
  the generators (three identities for u + 1, -u, 1/u) in about ten lines, so the converse direction is not
  taken from the literature. [proved; classical]
- Periodic: if the era sequence is periodic, u is fixed by a group element of infinite order, is a quadratic
  irrational, and N(u) is an eigenvector with eigenvalue the square of a unit. [proved] The converse (every
  quadratic irrational is eventually periodic) is Lagrange's theorem: cited from memory, NOT proved, not used.
  Pinned: one-epoch era, characteristic polynomial (x + 1)(x^2 - 3x + 1), the stored golden epoch; two-epoch
  era, (x + 1)(x^2 - 6x + 1), u = 1 + sqrt 2.
- Not proved and not claimed: density of orbits, ergodicity, that no countable family of Borel invariants
  separates the orbits (classical, from memory).
- Against the stored holonomy invariant: independent. The stored algebra Lambda^2 W is the same at every point
  of the circle with three nonzero exponents; the orbit is not constant. Their only contact is the Taub points,
  which here are the three null axes and the orbit of the rational parameters. [argued]
- Against the stored tail classes: the same word and a one-way inclusion, no map (TB's T8 and its example
  [1;2,1,2,...] against [2;1,2,1,...], which I accept). [argued]

## 3. Answers to TB's "For TA"
T1 (scale): 2.5. Q = -C in the entity; the two normalisations are never mixed; the factor is exactly 2 and it is
   reported as a choice.
T2 (dynamics or relabelling): 2.2. The entity states Gamma_0 (bounces only, trivial modulo 2, wall vectors of
   index 4) and Gamma = Gamma_0 semidirect S_3, says the exchanges are relabellings in the stored class, and that
   Gamma is the group of the law on unordered epochs. An exchange is never called a bounce.
T3 (the lattice is not an invariant of the law): agreed for wall forms. The entity does not take the lattice
   from a wall form. It takes the lattice of the three axes, which the three Taub lines fix up to one scale
   (clause (i)). That removes the Maxwell or curvature ambiguity but not the scale, and not the fact that the
   group has other invariant lattices (2.3). So: L is the lattice of the axes, a normalisation of scale only;
   it is not forced by the reflections.
T4 (which integers): 2.6; clause (v) of the entity.
T5 (content of (C)): conceded; "a dictionary entry", transport-convenient, both stored notes named in the note.
T6 (six frames): clause (iv). Independent of the choice: the group, the lattice, the orbit statements, and the
   sentence "the exchange of the two axes chosen as origin and ideal point is the transported reciprocal and the
   bounce on the third axis is the reflection of the base". Dependent on it: which exchange and which bounce.
T7 (content of (B)): none over the reals; said in clause (vi)(b).
T8 (tails, Pell): accepted for the tails. For the Pell entity there IS an exact map (section 5, link 3), and it
   is forced by arithmetic, so it carries no more than "the same unit".
T9 (notation): S, not W; the wall-matter entity is cited for the form, the cone and the reflection.
One point where I differ from TB's summary: TB's ledger calls (A) transport-absent and (C) convenient; I agree,
and I add that clause (v) is the one place where two stored theorems of the foundation are applied with their
hypotheses checked and give a statement about the law (no homomorphism to an integer Clifford algebra). It is
an obstruction to the proposal's integer reading, not support for it.

## 4. Kill conditions: fired or not, each with its evidence

K1 (analogy only). NOT FIRED in letter; no content in substance.
  (B): hypotheses H-B1 to H-B3 of conformal.minimal-nondegenerate-completion hold (Gram rank 1, radical t_3,
  signature (1,0) + radical, S nondegenerate of dimension 3; check_scope_the_scale_and_the_era_lattice). But the
  theorem applied to a null hyperplane of any nondegenerate space returns that space.
  (C): hypotheses H-C1 to H-C5 hold, the embedding verbatim with n_0 = t_2, n_inf = 2 t_3, e = -a_1, Q = -C
  (check_stored_model_of_a_line_and_the_era_map). But every conic with a parametrisation of degree 2 passes
  this test, the transport of a line is already stored as a classical remark, and the trigger of the stored
  trichotomy (an isotropic vector) is absent on a definite line.
  Reported as: an identity, not an analogy, and an identity without information of its own.
K2 (the null step). FIRED.
  (a) Scale: with the stored DeWitt form G the stored reciprocal is u -> 1/(2u), not in the group, order 4
      with the exchange; the match needs Q = -C, i.e. the epoch step a unit translation, fixed by
      (x_12 x_23)^3 = 1 and by nothing stored about the transport or the equations.
  (b) Completion: four integral lattices contain the era lattice at least determinant, two odd; the stored
      uniqueness clause has no integral analogue; the third generator c_32 selects L.
  (c) Which integers: the lattice is <1> plus the set-and-clear plane; the integer Clifford algebra of an
      orthonormal frame (premises (F2), (F3)) gives a sublattice of index 2 that the epoch step does not
      preserve, and the ring of the axes has no homomorphism to any Cl_Z(p,q).
  So the integers are an input of the match. What is NOT a choice (my one disagreement with a stronger reading
  of K2): given the three Taub lines, L is fixed up to scale.
K3 (stored or textbook). FIRED (TB's verdict in full; my part). Stored already: the form, the cone, the
  reflection, the law on u, rational orbits, no continuous invariant, the transport of a line. Textbook: the
  group, its presentation, the lattice, Serret, Lagrange. Stored theorems used otherwise than as relabelling:
  only the two foundation theorems of clause (v), and they give an obstruction. Per RUN.md, what is filed is the
  bridge statement, labelled known mathematics in the store's terms; the verdict on the principle is negative.
K4 (modulo 2). TB's. One fact of mine bears on it: Gamma_0, the group of the bounces, acts trivially on L/2L;
  modulo 2 only the relabellings are seen.
K5 (Einstein). TB's; nothing in (A), (B), (C), (E) reaches the two underived clauses. I met no counter-evidence.

## 5. Unexpected links

1. Two axes are a switch (clause (v)). The two Taub axes that do not bounce are, with one sign, the set and
   clear of the stored bit; the transported reciprocal is their exchange; the bounce is the sign change of the
   one remaining unit direction e. So the integer ring of the Kasner axes is "one bit and one sign". This is a
   link of structures (two stored theorems apply), and its consequence is negative for the proposal: that ring
   is not an integer Clifford algebra of the foundation's kind. [proved]
2. The two fixed points of the transported reciprocal on the Kasner circle are a Taub point and Schwarzschild's
   exponents. Trivial once seen (the point with two equal exponents is fixed by their exchange), but it places
   the Schwarzschild interior at the unit point u = 1 of the line, where Q(x) = 1, and the stored bounce from
   Schwarzschild to (1,0,0) is the reflection of the base exchanging the two unit points. [proved; a dictionary]
3. The stored Pell recursion IS the era map with two epochs. That element of the group has the axis
   r = (-1, 2, 0) (eigenvalue -1, G(r, r) = 4); on the lattice orthogonal to r, in the orthogonal basis
   x = (-1,-1,1), y = (-1,-2,0) with G = 2 and -4, it acts as (X, Y) -> (3X + 4Y, 2X + 3Y), exactly the step of
   synthesis.pell-values-are-the-running-maxima-of-the-pure-state-chsh-values-over-the-rationals, and the form
   there is 2(X^2 - 2Y^2), so the stored solutions of x^2 - 2Q^2 = -1 are an orbit of lattice vectors with
   G = -2. The constant 34 of that entity's clause (ii) is the trace of the square of the step. [computed,
   work/TA/s4_pell.py] Candour: this is forced. Both are the action of the unit 3 + 2 sqrt 2 on the one class
   of forms of discriminant 8; no property of CHSH values is transferred to epochs or back. The same number,
   with an exact and uninformative identification. Not filed.
4. Within an era, in labelled terms, two curvature walls alternate and each pair of bounces is u -> u - 2
   (2.2). The stored text counts epochs in the unordered u; nothing changes, but a statement about a fixed
   frame (the stored jump of at least 20/21 is one) lives on Gamma_0, where everything is trivial modulo 2.

## 6. Proposed text for the open-problem record (op.generic-weighted-limit, appended to "known")

(15 December 2026, the group of the law.) For the stored law the group and its orbits are now stored, as known
mathematics in the store's terms (\claimref{synthesis.kasner-bounce-group-three-null-axes-a-switch-and-the-era-map-as-translation-and-reciprocal}):
the three axes of the logarithmic scales are null for the DeWitt form and are the three Taub points; a bounce on
axis $l$ is the versor action of the integer vector $t_{l} - t_{m} - t_{n}$; the bounces of labelled epochs
generate a group that acts trivially modulo $2$ on the lattice of the axes, and with the six relabellings of
the axes they generate the group of all integer fractional linear maps of $u$ of determinant $\pm 1$, acting
faithfully on the Kasner circle. Every function of the epoch that is invariant under the law is a function on
the orbits of that group: the rational parameters are one orbit, that of the Taub points; irrational
parameters are in one orbit exactly when their continued fractions have a common tail; a periodic sequence of
eras is fixed by an element of infinite order. So a billiard-invariant limit statement can only concern data
constant on these orbits; with the stored absence of continuous invariants this leaves the tail class, which
is no continuous function of the exponents, and data that do not depend on the epoch at all, such as the
stored holonomy algebra. No limit theorem is obtained, and the first half of the success clause stays in its
negative form. The iteration of the law along an approach remains a hypothesis (the law is derived for one
wall), the exchanges of axes are relabellings in the stored class, and nothing is claimed for inhomogeneous
fields. The same entry records that reading this group as the series' transport applied to a line is an
identity without information of its own: the stored parametrisation is the stored point embedding of a line
and the era map is a unit null rotation followed by the transported reciprocal, but the scale and the third
generator are chosen and not derived.

Status of the problem: unchanged (partial).

## 7. What the maintainer would change, exactly

1. store/open_problems.yaml, op.generic-weighted-limit: append the paragraph of section 6 to `known`. No
   status change.
2. store/conventions.md, Notation: one line. "The space of velocities of the logarithmic scales of the
   homogeneous diagonal class is written $S$, with $Q(v) = -C(v) = \tfrac12 G(v, v)$, so that in $\Cl(S)$,
   $xy + yx = G(x, y)$ for the DeWitt form $G$; $W$ stays the vector space of the spacetime algebra."
   (TB's entity uses the same normalisation.)
3. Cross-check of the two entities of this run before the referees start: both state that the bounce is the
   identity modulo 2 (mine in clause (iii)(b), TB's in its clause (iii)). Keep both sentences; add a
   \claimref from each to the other in the maintainer pass, or cut mine to a citation. No other overlap: the
   set-and-clear clause is only in mine, the blade form only in TB's.
4. Literature cited from memory in my entity's note, for the routine import pass if wanted: Lagrange's theorem
   (cited, not used); the Coxeter presentation of the group (cited, not used); Damour, Henneaux, Nicolai 2003;
   Feingold and Frenkel 1983; Belinskii, Khalatnikov, Lifshitz. Serret's theorem needs no import: it is proved
   in the entity.
5. For the referee: the three places where a proof step is argued in words and not by the script are
   faithfulness ((iii)(c), the two halves of the negative cone), completeness of the two parities as
   invariants ((vi)(b)), and the infinite order of a periodic product ((vii)(d)). The check covers a ball of
   74 group elements, a window of lattice representatives, and five quadratic irrationals.
6. Two drafts of the record text exist (section 6 here, section 11 of attack-TB.md). They agree in substance;
   TB's also names its modulo 2 entity and the three readings not supported. Use one: I suggest TB's, with my
   sentence that the tail class is no continuous function of the exponents.
7. Title: changed at the end to "The group of the BKL law: three null axes, a switch, translation and
   reciprocal" (TB's item 2); the id still says "kasner-bounce-group". Rename the id in the maintainer pass if
   wanted, and then repoint TB's \claimref.
8. Nothing else. No existing store file was edited; no assumes edge, postulate or imported entity was created.

## 8. Decisions for Leon

1. The verdict on "the transport as over-extension". My recommendation: record it as NEGATIVE, as on 14
   December. K3 and K2 fired; K1 did not fire in letter, but the two stored theorems return what they were
   given. The principle is an identity every conic allows, plus a classical reflection group.
2. Accept the bridge entity, or store nothing but the record text of section 6? Recommendation: accept after
   review. It is labelled known mathematics; its use is that the group, the orbits and the two choices (scale,
   third generator) are on record with exact checks, so the match is not rediscovered and over-read.
3. The normalisation of the form on the logarithmic scales: Q = -C = G/2 (both entities of this run use it).
   Adopt the convention line of section 7, item 2?
4. A named hypothesis for "the approach passes through the sequence of epochs the law generates". The stored
   BKL entity and mine both state it in words. Should it become one named hypothesis that such results cite, so
   that the "holds given" set shows it? (Maintainer-only; I created nothing.)
5. Clause (v) says the integer structure that carries the law is the set-and-clear plane and not an integer
   Clifford algebra of premises (F2), (F3). If any later proposal reads a lattice "over the integers of (F3)",
   this is the test to apply first. Is that worth a line in the foundation's record, or is the entity enough?
6. The Pell identification (section 5, link 3) is exact and forced. File it as a remark on the Pell entity, or
   leave it in this file? Recommendation: leave it here.
