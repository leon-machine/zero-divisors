# Attack findings: integral twists (author), run 2026-11-30-integral-twists

Written before any computation. Target: op.residue-killing-weights (count unit), idea 1 of Leon's survey.
Stored and NOT to be re-proved: the parent (three points, eta-quotient involutions, the lemma "a function
invariant under r -> c/r is stationary at sqrt c"), the three-points theorem (no fourth point), the imported
theta identities (a) to (d).

## Orientation (direct lookup)
- Parent clause (ii) proves the thermal test at twist 1/3 through the involution of Phi_{1/3}; clause (iii)
  stores the entropy there only as an enclosure, "no closed form is claimed". Its check already records
  "twist 1/6 lies on no real window" and "zero twist lies on no window" (the conic has no point there).
- The parent checks "the point lies on the conic" case by case. It does not say that the constant of a
  duality r -> c/r is forced to be -12 B_2(delta), so that the ground test IS "r is the self-dual point".
- F3 says the coefficient ring of the foundation is Z. It says nothing about the twist of an array.
- The new-rung result gives a two-state system with weight 1/2 as the one symmetric extension; no stored
  result says that a registered unit is such a rung, or that a unit's thermal entropy is a whole number
  of bits. The registered residue 1/(4 ln 2) is the area-law calibration.

## Routes for clause B (exact entropy at twist 1/3)
1. (problem's own, RUN route a) Schlafli's modular equation of degree three for Weber's f_1, at the fixed
   point where u v = sqrt2. Delivers Z^6 - Z^-6 = 4 sqrt2 in one line. Needs: Schlafli's equation, which is
   not stored, so a named classical hypothesis and a maintainer import. Fails if the equation is misquoted
   (sign pattern under tau -> tau + 1).
2. (RUN route b) derive inside the entity: the degree-three theta identity
   theta_3(r) theta_3(3r) = theta_4(r) theta_4(3r) + theta_2(r) theta_2(3r) by a sixth-turn of the lattice
   with form m^2 + 3 n^2, then algebra with the stored imports (inversion, quartic identity, triple product)
   and the elementary duplication f f_1 = f_1(2 .). The four points r = A, 2A, 3A, 6A with 6 A^2 = 1 are
   closed under r -> 1/r, so the twelve Weber values reduce to few unknowns. Needs: the system to pin Z
   (finitely many solutions, the right one selected by an inequality). Fails if a one-parameter family is
   left.
3. (from another subject: number theory) Z = (1/sqrt3) (eta(I sqrt(2/3))/eta(I sqrt6))^2 is a ratio of eta
   values at the two classes of forms of discriminant -24 = 8 x (-3); Kronecker's limit formula for the genus
   character gives ln of the fundamental unit of Q(sqrt2). Delivers the reason the unit 1 + sqrt2 appears.
   Needs: the limit formula and genus theory, neither stored. Too heavy an import for one value; kept as an
   explanation flagged from memory.
4. (fallback) certified enclosure only: the value agrees with (1/3) ln(1 + sqrt2) within 10^-12. Computed,
   not proved.
Choice: route 2, because Leon prefers derivation in the entity to import and the pieces are stored or
elementary. If it does not close: route 1 with the hypothesis in statement and title; if that is in doubt
too, route 4 labelled computed.

## Routes for clause A (classification)
- A1: pair factor 1 + t y + y^2 with t = 2 cos 2 pi (delta - 1/2) integral: a finite list by |t| <= 2.
  "Integral over Z" must be said carefully: every root of unity is an algebraic integer, so the condition
  is "integer scalar part" (the rotor satisfies a monic quadratic over Z, lies in Z, Z[J] or Z[omega]),
  the crystallographic restriction, not algebraic integrality.
- A2: constant of a would-be duality from the two ends of ln Z: needs only the product (r -> 0) and a
  Riemann-sum bound (r -> infinity), no Poisson summation for general twist.
- A3: at twists 1/6 and 0 exhibit what replaces the duality (expected: Z_{1/6}(r) Z_{1/6}(1/(3r)) = 1 from
  f(1/r) = f(r); Z_0 = f_1^2 goes to f_2^2), so the exclusion is a statement and not only a sign.
Choice: all three are short; the equivalence "passes both tests iff integral and real self-dual point" is
assembled from A1/A2 (forward, with the parent) and the stored three-points theorem (converse). The
converse is a comparison of two finite lists; it will be labelled so.

## Routes for clause C (count unit)
- C1: linear independence of ln(1 + sqrt2) and ln 2 over Q by norms in Z[sqrt2]: any finite set of passing
  arrays with entropy a rational multiple of ln 2 has no twist-1/3 member. Proved, elementary.
- C2: find the stored statement that a registered unit carries a whole number of bits. Candidates: capacity
  ln 2 of a ladder pair; the symmetric extension of a new rung; the registered residue. To be read before
  wording C.
- C3: under the area law, as in the 9 November result: with twist-1/3 arrays the residue is
  3/(4 u ln(1 + sqrt2)), never 1/(4 ln 2) for rational u. This uses the area law and the registered value.

## Kill conditions (RUN's K1 to K4, plus mine; registered before computing)
- K1. Z^3 is not 1 + sqrt2 (40 digits, and outside a certified enclosure) or no route closes: B filed as
  computed, or not at all.
- K2. A, B or C already stored in substance: cut it; if nothing is left, file nothing.
- K3. The count-unit consequence needs the area law or a clause of (Q): C conditional, problem not moved.
- K4. No stored premise requires integrality of the twist: D stays a Reading; title must not suggest a
  derivation from the foundation.
- K5 (mine). Route 2's system leaves more than the pair {Z^6, Z^-6}: route 2 is dead, go to route 1.
- K6 (mine). The degree-three identity fails numerically in the store's normalisation, or the lattice map
  is not a bijection onto the half-odd pairs: the derivation is dead.
- K7 (mine). The "integral rotor" wording cannot be made precise without also admitting twists that are
  not in the list (for instance all rational twists): then A is stated with the pair factor only and the
  rotor language goes to the Reading.

## Progress log
- Numerics at 45 digits (work/author/explore.py): every identity of RUN items 1 to 4 holds; Z^3 = 1 + sqrt2,
  Z^6 + Z^-6 = 6. K1, K5, K6 do not fire.
- Route 2 closes by hand. With A = 1/sqrt6 the points A, 2A, 3A, 6A are closed under inversion; write
  F, G, H = f, f_1, f_2 at A and F', G', H' at 2A. Duplication at A and at 3A gives FG = G', F'H' = H, so
  H G' = sqrt2. The degree-three identity at A reads (FF')^2 = (GH')^2 + 2 with (FF')(GH') = sqrt2, so
  (FF')^2 = 1 + sqrt3. With c = (G/F)^4, d = (H'/F')^4 the two octics give Z^6 = (1 - c^2)/(2c) = 2d/(1 - d^2),
  hence c + d = 1 - cd, and cd = (2 - sqrt3)^2 =: g. Then Z^6 + Z^-6 = (1 - g)^2/(2g) = 6 because
  (1 - g)^2 = 12 g. Z > 1 picks Z^6 = 3 + 2 sqrt2 = (1 + sqrt2)^2. No classical identity beyond the stored
  import is taken as a hypothesis; the degree-three theta identity is proved in the entity by the sixth-turn.
- The value is classical in other words: f_1(sqrt6)^6 = 4 + 2 sqrt2 (Weber's class invariant for
  discriminant -24), equivalently the singular modulus k_6 = (2 - sqrt3)(sqrt3 - sqrt2). From memory; the
  sources could not be read here (see Literature below).

## What was established (labelled)
Entity filed: synthesis.integral-twists-of-a-window-array-and-the-exact-entropy-at-twist-one-third
(store/claims/, version 1, status proved, subject thermality). Pins: the parent@2, the three-points theorem@1,
the imported theta identities@2, synthesis.residue-from-mode-entropy@4.
- (i) PROVED. Integral twists (integer R + reverse(R) for the window rotor R = e^{2 pi J delta}): 1/2, 1/3,
  1/4, 1/6, 0 up to mirror. Weber forms f(r)^2, f_1(3r)/f_1(r), f(2r), f(3r)/f(r), f_1(r)^2. The three
  invariances are STORED and only rewritten. New and small: Phi_{1/6}(1/(3r)) Phi_{1/6}(r) = 1 and
  Phi_0(1/r) = f_2(r)^2. "Integral over Z" had to be made precise: every root of unity is an algebraic
  integer, so the condition is degree two (crystallographic restriction). K7 did not fire.
- (ii) PROVED. If Phi_delta(c/r) = Phi_delta(r) then c = -12 B_2(delta); so the ground conic is the locus of
  possible self-dual windows and the thermal test follows there by the stored lemma. The parent does not
  say this (it checks the conic point by point). The r -> infinity end is obtained from the stored twist-1/2
  duality and monotonicity, with no new integral and no Poisson summation.
- (iii) "If" PROVED here (with the parent); "only if" is the STORED three-points theorem plus inspection.
  The equivalence is the agreement of two finite lists; no mechanism for "only if".
- (iv) PROVED given the imported theta identities. Phi_{1/3}(sqrt(2/3))^3 = 1 + sqrt2, entropy
  (1/3) ln(1 + sqrt2) = 0.2937911..., per thermal period ln(1 + sqrt2)/sqrt6 = 0.35981..., arrays per ln 2
  3 ln 2/ln(1 + sqrt2) = 2.35931.... Route 2 (derivation) closed; Schlafli's equation not used, no new
  hypothesis. One lemma proved in the entity: the degree-three theta identity by a sixth-turn rotor.
  The check also COMPUTES: six Weber values to 10^-18 with every relation satisfied; entropy sum to 10^-15.
- (v) PROVED. ln(1 + sqrt2), ln 2 independent over Q; total entropy of n2, n4, n3 passing arrays is a
  rational multiple of ln 2 only if n3 = 0; N ln 2 iff n3 = 0 and 2 n2 + n4 = 4N.
- Consequence for the count unit: CONDITIONAL on hypothesis (B) (a unit is a finite set of passing arrays
  with a whole number of bits), which is NOT stored. Stored: capacity ln 2 of a ladder pair (a maximum),
  and the registered residue (area-law calibration). Area-law form: the registered residue excludes the
  third slope for every grouping. Neither derives "one unit is two arrays".
- Reading, ARGUED: (a) integer components along 1 and J select twists 0, 1/4, 1/2, 3/4, the parity-clause
  list, while twist 1/3 needs sqrt3; no stored premise requires it. (b) Pell: x_n + Q_n sqrt2 =
  (1 + sqrt2)^(2n+1), the stored recursion is multiplication by Z^6; one unit group in two places, no map.
- Ledger: transport-absent.

## Kill conditions
- K1 not fired (value exact, route 2 closed). K5, K6, K7 not fired.
- K2 fired in part: the three self-dualities, the stationarity lemma and "twists 1/6 and 0 lie on no window"
  are stored; they are cited, not claimed.
- K3 fired in substance: the consequence needs neither the area law nor a clause of (Q), but it needs (B),
  which is entropy matching in other words. The problem's question is not answered.
- K4 fired: no stored premise requires integrality; D is a Reading and the title names a classification.

## Gates (final, 30 November, each under flock /tmp/gate-0.lock; logs in gates/)
- tp.lint: 0 errors, 0 warnings, 7 info.
- tp.checkone: all 7 checks passed.
- tp.mutants: exit 0, all seven functions "ok", no W413 (survivors at most 1 of 8, both range bounds).
- tp check layers 1,2,3,5: "0 error(s), 3 warning(s)", the baseline's three, no line naming the entity.
- (extra) colony/check4.py on the folder: 0 errors, 0 other findings.

## Literature
All from memory; none read (30 November: one AMS abstract page and one arXiv paper on other Weber functions
were fetched and held nothing usable; Wikipedia and MathWorld were not reachable). Weber's class invariant
f_1(sqrt(-6))^6 = 4 + 2 sqrt2 (Lehrbuch der Algebra III, 1908); singular modulus k_6; Legendre's modular
equation of degree three in theta form; the Borweins' Pi and the AGM as the recalled place for lattice-turn
proofs (unverified); Kronecker's limit formula for -24 = 8 x (-3) as the classical reason for the unit;
the crystallographic restriction. None is a premise. No entry was added to store/references.yaml.

## Unexpected links
- The lattice turn that proves the degree-three identity is the rotor of order six, the same rotor as the
  window rotor of the mirror twist 1/6 (and its square is the twist-1/3 rotor). Description only.
- Integer components on the orthonormal frame (Z[J]) return exactly the parity-clause survivors of the
  parent's clause (iv): at those twists R^2 = -1 or R = -1, which is the parity clause.
- Phi_{1/6} is anti-self-dual: ln Phi_{1/6} is odd under r -> 1/(3r) and vanishes at r = 1/sqrt3.

## Proposed text for the open-problem record (op.residue-killing-weights; status unchanged, "reformulated")
Append to "known":
(30 November.) The entropy of the third array admitted by the energy equalities is exact: at twist one third
and ratio $\sqrt{2/3}$ the partition function satisfies $\Phi^{3} = 1 + \sqrt2$, so the array carries
$\tfrac13\ln(1 + \sqrt2)$, given the imported theta identities
(\claimref{synthesis.integral-twists-of-a-window-array-and-the-exact-entropy-at-twist-one-third}). Since
$\ln(1 + \sqrt2)$ and $\ln 2$ are independent over $\Q$, no finite content of passing arrays that includes one
at twist one third carries a rational number of bits. Under the area-law hypothesis the registered residue
therefore excludes the third slope for every grouping; and if a registered unit is assumed to carry a whole
number of bits, a hypothesis that is not stored, the slope is excluded with no clause of (Q) and without the
area law. The three passing arrays are those whose window rotor has integer $R + \tilde R$ and whose duality
constant $-12B_{2}(\delta)$ is positive; the constant of any duality is forced to be that number, so the
ground conic is the locus of possible self-dual windows. None of this derives the count unit: the hypothesis
of whole bits is entropy matching in other words, and given it the unit is fixed only up to replacing an
array by its two halves. That the foundation's integers select these twists is a reading; no premise requires
it.
Add the entity to "entities". The problem did not move on its question (the count unit); what moved is the
slope freedom, from three slopes to one family, on a hypothesis or with the area law.

## Decisions for Leon
1. Hypothesis (B), whole bits per registered unit: adopt as a named hypothesis or premise (a new postulate,
   maintainer-only), or leave as the condition of a conditional statement.
2. Amend the parent's clause (iii) and one-liner ("no closed form is claimed", "about 0.2938") to point to
   the closed form (a version 3 restatement of the parent; not done here).
3. Accept the proposed open-problem text and add the entity to the problem's list.
4. Whether integrality of the window rotor on the foundation's frame deserves a premise: it would return the
   parity-clause list. Recorded as a Reading only.
5. Whether to draw a graph link to the CHSH Pell results (no edge drawn; observation only).
6. Whether to import Weber's value or Schlafli's equation as a Fact for provenance, and to add the references
   after reading them; the proof needs neither.
7. Whether the equivalence in (iii) should be worded more weakly still, given that "only if" is exhaustion.
