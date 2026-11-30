# Referee report: synthesis.integral-twists-of-a-window-array-and-the-exact-entropy-at-twist-one-third (v1)

Blind referee. Read: REFEREE.md, colony/BRIEF.md, the entity (entity.md, proof-main.tex, check.py), the cited
theorems window-energy-tests...@2 (entity and proof), thermal-test-on-the-ground-conic...@1 (formal and proof),
imported-theta-function-identities@2 (formal), residue-from-mode-entropy@4 and the-residue-requires-two-arrays...@1
(statements), antiperiodic-array...-window-length-r (statements). Not read: findings/, work/, RUN.md, the
bit-to-number run.

## Verdict: SOUND WITH FIXES

The exact value, its proof from the stored Fact clauses (a) to (d), and the lattice proof of the degree-three
identity are correct and complete. I found no root chosen without reason and no unstated identity. The
consequences for the open problem are stated as conditional on hypothesis (B) at every level. The fixes are small:
two gaps in the asymptotic lemma, one wording that oversells the rotor reading, one attribution to the store that
is not there, and prior art missing from the statement levels.

## 1. The exact value (proof checked line by line)

- Setting and the Weber forms. I re-derived all five forms from the defining product with Fact (a) and (b):
  Phi_{1/2} = f(r)^2, Phi_{1/4} = f(2r), Phi_{1/3} = f_1(3r)/f_1(r) (from the parent's eta quotient through
  f_2 = sqrt2 e(2s)/e(s) and (W4)), Phi_{1/6} = f(3r)/f(r) (prefactor exponents 1/12 + 1/24 - 1/8 = 0), and
  Phi_0 = f_1(r)^2. The x-variable products with factors 1 - t y + y^2 are correct.
- (W1) to (W4) follow from clauses (d), (c), the products, and (b) at tau = I_4 s (the square root is positive on
  the axis, as the Fact states). The functions f, f_1 and f_2 are positive, and f_1 is strictly increasing.
- The lattice lemma is a complete proof. (m, n) -> ((m - 3n)/2, (m + n)/2) preserves m^2 + 3n^2. It is a bijection
  from integer pairs with m + n odd onto half-odd pairs with a - b even, and the inverse is given explicitly with
  its integrality shown. The reflection b -> -b exchanges the two classes of half-odd pairs. The series converge
  absolutely for x < 1, so they may be rearranged. Dividing by e(s)e(3s) gives (W5).
- The six values. A, 2A, 3A, 6A are closed under inversion. FG = G' and F'H' = H follow from (W3). HG' = sqrt2
  follows from (W1) at A with (W4). p = (FF')^2 > 0 gives p = 1 + sqrt3, the positive root. c and d lie in (0, 1)
  by (W2), so sqrt(cd) = 2 - sqrt3. Each fourth root (Z^24 -> Z^6) is the positive real one, because
  (1 - c^2)/(2c) > 0. The step c + d = 1 - cd takes the positive sign, because c + d > 0 and 1 - cd > 0; this is
  implicit in the text but sound. Z^6 + Z^-6 = 6. The root Z^6 = 3 + 2 sqrt2 is selected because Z > 1, which
  holds since q^{-1/36} > 1 and every factor exceeds 1. Every algebraic identity re-checks exactly.
- The entropy is ln Z because the thermal test holds there (parent clause (ii), or the entity's (ii) with the
  parent's lemma).
- Nothing is used that is neither stored nor proved. The route needs only Fact (a) to (d) and the parent's eta
  quotient.

**Independent confirmation (classical route).** Scratch file: verify/referee/classical_route.py.

- The entity's identities give Z = f_1(sqrt6)^2/sqrt2 = g_6^2, Ramanujan's class invariant
  g_n = 2^{-1/4} f_1(sqrt(-n)).
- Classical facts used: g_n^12 = k_n'^2/(2 k_n) (MathWorld, "Ramanujan g- and G-functions", eq. 13), and the
  singular modulus k_6 = (2 - sqrt3)(sqrt3 - sqrt2) (MathWorld, "Elliptic lambda function", eq. 16).
- In exact arithmetic over Q(sqrt2, sqrt3): 1 - k_6^2 = 2 k_6 (3 + 2 sqrt2). So Z^6 = (1 + sqrt2)^2 and
  Z^3 = 1 + sqrt2. This agrees.
- Also exact: k_6 solves t^2 - (1 - gamma) t + gamma = 0, so the entity's c is exactly the singular modulus k_6.
  Its formula Z^6 = (1 - c^2)/(2c) is the classical g_6^12 = k'^2/(2k).
- Numerically (mpmath, 60 digits; exploration only), all of the following hold to 1e-60:
  - Z^3 - (1 + sqrt2) is zero, with Z taken from the defining product in q = e^{-2 pi/r}.
  - d ln Phi/dr is zero at sqrt(2/3).
  - The entropy sum equals ln(1 + sqrt2)/3.
  - k_6 computed from Jacobi thetas equals (2 - sqrt3)(sqrt3 - sqrt2).
  - The degree-three identity holds at a random point.
- The entity's own check encloses Z^3 rigorously, to a width below 1e-18.

## 2. The classification

- The list is complete. |t| <= 2 forces t in {-2, ..., 2}, so delta is one of 0, 1/6, 1/4, 1/3, 1/2 or their
  mirrors.
- Formal (iii) is exact about the two directions:
  - "If" (integral twist and B_2 < 0 implies the array passes) is the list together with stored clause (ii).
    Calling it "proved here" is generous: it adds only the list.
  - "Only if" is the stored exhaustion followed by inspection, and it is said to have no mechanism.
- The technical level and the one-liner say the same.
- The lay level does not present the agreement as a mechanism, but it does not say it is unexplained either (fix F5).
- Note for Leon: once B_2 < 0 is imposed, the condition is exactly "the conic has a point". The content is
  therefore that, among the twists on the conic, the passing ones are the crystallographic ones. That is an
  agreement of three-element lists under a definition chosen after the fact, and it is thin evidence for any
  reading.

## 3. The lemma c = -12 B_2(delta)

- The r -> 0 end is proved: sum ln(1 + q^w) <= (q^delta + q^{1-delta})/(1 - q).
- The r -> infinity end has a gap (fix F1). The proof bounds only the difference of the sums over W. It omits the
  difference of the prefactors, (pi/r)(B_2(1/2) - B_2(delta)), which tends to 0. The conclusion is unaffected.
- Domain mismatch (fix F1). Clause (ii) is stated for 0 < delta < 1, yet it is applied to twist 0 ("at twists 1/6
  and 0 no such duality exists"). At delta = 0 the zero mode adds ln 2 at both ends, and the limits are unchanged.
- The lemma is absent from the parent. The parent only checks that each of the three points lies on the conic.
  The entity's wording "only possible self-dual point" is correct: it gives a necessary condition, not that every
  point of the conic is self-dual.

## 4. The relations at twists 1/6 and 0

I recomputed both (60 digits, at r = 0.8):
- Phi_{1/6}(1/(3r)) Phi_{1/6}(r) - 1 ~ 1e-61.
- Phi_0(1/r) - f_2(r)^2 ~ 1e-60 and Phi_0(r) - f_1(r)^2 ~ 1e-60.

The proofs are correct. Phi_0(1/r) differs from Phi_0(r) for r != 1, by the monotonicity of f_1.

## 5. Independence of ln(1 + sqrt2) and ln 2

- The norm argument in Z[sqrt2] is correct, and so is the sign handling.
- The consequence in formal (v) is stated for exactly the right entropies: each array in its Gibbs state, at the
  Hawking temperature, at its own passing point.
- The technical sentence "no collection of passing arrays ... carries a whole number of bits" should add "at the
  Hawking temperature, each at its self-dual ratio" (fix F6).
- The area-law form is correct: residue = U/(4S) = 1/(4 ln 2) iff S = U ln 2, iff n_3 = 0 and 2n_2 + n_4 = 4U.

## 6. The count unit

- Hypothesis (B) is named, and marked as not stored, at every level where the consequence appears: in formal
  ("Consequence ... conditional"), in technical ("If a registered unit is assumed ..."), in lay ("if one assumes
  ... That assumption is not proved") and in the one-liner ("a unit assumed to carry a whole number of bits ... a
  conditional statement").
- The title names a classification and a value, not a derivation.
- No level suggests that the count unit is derived. The text says twice that (B) with N = 1 is entropy matching
  restated, and that the unit is fixed only up to splitting an array into its halves.
- The link to the foundation is labelled "Reading (argued, not proved)" in formal, and "a reading: no stored
  premise requires it" in technical. The lay level makes no claim about the foundation.
- The lay sentence "for exactly five rotations the rotation fits on a grid; three of those five give the three
  arrangements" could be read as explanatory (fix F5).

## 7. Novelty against the parent

Already stored, and presented here:
- The three passing arrays and the exhaustion, which the entity says is stored.
- Self-duality at twist 1/2 (antiperiodic-array... (i)) and at twist 1/3 (parent (ii)), which the entity says is
  stored.
- The lemma F(c/s) = F(s) => F'(sqrt c) = 0 (parent proof), which the entity cites.
- The entropies (1/2) ln 2 and (1/4) ln 2 and the enclosures, which the entity cites.
- The parity-clause selection of 1/2, 1/4 and 3/4 (parent (iv)). The entity's remark that R has integer
  components exactly there restates it, and it says so.

Misattribution in the other direction (fix F3): the invariance Phi_{1/4}(1/(4r)) = Phi_{1/4}(r) is not stated
anywhere in the store, though formal (i) and the note say it is stored. It is proved in one line here, so the text
should say so.

Genuinely new to the store:
- the closed form (classical in substance, see point 8);
- the lemma c = -12 B_2;
- the Weber forms of the five functions;
- the relations at twists 1/6 and 0;
- the independence and its conditional consequences.

Nothing is presented as new that the parent states.

## 8. Literature

- All prior art is in the extraction note, cited from memory and flagged. I confirmed the following against
  MathWorld:
  - k_6 = (2 - sqrt3)(sqrt3 - sqrt2) is correct.
  - f_1(sqrt(-6))^6 = 4 + 2 sqrt2 follows exactly from that modulus via g_n^12 = k'^2/(2k).
- The degree-three identity divided by theta_3(s)theta_3(3s) is sqrt(kl) + sqrt(k'l') = 1, Legendre's modular
  equation of degree three, so the attribution is right.
- The Borwein-book proof and the Kronecker limit formula remark are flagged as unverified, which is correct. The
  Kronecker remark is vague and could be dropped.
- Defect (fix F4): the statement levels present the value without saying it is classical. Formal (iv) says
  "Equivalently f_1(sqrt6)^6 = 4 + 2 sqrt2" with no credit, and lay says "This result finds the exact number". The
  value is Weber's (equivalently Ramanujan's g_6^12 = (1 + sqrt2)^2). What is new is the proof from the stored
  Fact and its placement on the array.

## 9. House style

- No em dashes. No "honest", "load-bearing", agent names or method names in the statement or proof text; the run
  name appears only in the credit and proposed_by metadata, as the format requires.
- Macros \Q, \Z and \rev are in notation.yaml.
- No bare imaginary unit appears: I_4 is used only where the Fact is applied, and the Weber functions are on the
  real variable as required.
- Lint: 0 errors.

## Check and perturbations

- tp.checkone: all 7 checks pass, in 13 s.
- Scratch file: verify/referee/mutate.py, run on a copy, with the entity untouched. Seven targeted mutants, all
  killed:
  - Z^3 target changed to 1 + sqrt3;
  - twist-1/3 Weber form changed to f(3r)/f(r);
  - the lattice changed to m^2 + 5n^2;
  - the self-dual ratio changed from sqrt6 to sqrt7 in the entropy sum;
  - the wrong root 4 - 2 sqrt2 used for f_1(sqrt6)^6;
  - the twist-1/6 inversion changed from 1/(3r) to 1/(2r);
  - the twist-1/3 duality changed from 2/(3r) to 1/r.
- The gate's two surviving mutants are range bounds, which is harmless.
- The coefficient check of the theta identity runs only to N = 40. The proof does not rest on it; the bijection
  does.

## Fixes (exact)

- **F1** (proof (ii)). After "the sums over W differ by at most 2 ln 2" add: "and the prefactors differ by
  (pi/r)(B_2(1/2) - B_2(delta)), which tends to 0". Also either extend (ii) to 0 <= delta < 1 with the sentence
  "at delta = 0 the mode of weight zero adds ln 2 to ln Phi, which changes neither limit", or drop twist 0 from
  the sentence "no such duality exists" and rest that case on (i).
- **F2** (formal (i)). Replace "the factor of a pair of modes is (1 - R y)(1 - rev(R) y)" with "the factor of the
  n-th term of the product in x = e^{-pi r} (the inverted channel, not the array's own modes, which are in
  q = e^{-2 pi/r}) is (1 - R y)(1 - rev(R) y)". Make the same change in the proof's last sentence of "The five
  functions".
- **F3** (formal (i) and the note). Replace "they are stored (clause (ii) of the cited theorem and the results it
  cites)" with "those at twists 1/2 and 1/3 are stored (\claimref{synthesis.antiperiodic-array-against-the-light-ray-continuum-at-window-length-r}(i),
  clause (ii) of the cited theorem); that at twist 1/4 is proved here from (W4)".
- **F4** (formal (iv), technical, lay). Add to formal (iv): "This is a classical singular value: Weber's
  f_1(sqrt(-6))^6 = 4 + 2 sqrt2, equivalently Phi_{1/3}(sqrt(2/3)) = g_6^2 with Ramanujan's g_6^12 = (1 + sqrt2)^2
  (cited from memory; see the note). What is proved here is that it follows from the stored Fact." Add a short
  clause to the same effect in technical. In lay, replace "This result finds the exact number" with "This result
  identifies it with a known classical number and proves that from identities the series already stores".
- **F5** (lay). After "three of those five give the three arrangements" add: "why only these pass is not
  explained; the two lists simply agree".
- **F6** (technical). After "no collection of passing arrays that includes one at twist one third carries a whole
  number of bits" add "at the Hawking temperature, each at its own self-dual ratio".

## Could not verify

- Weber's 1908 tables and the Borweins' book were not consulted directly. The classical value was confirmed
  through MathWorld's k_6 and g_n formula together with exact arithmetic.
