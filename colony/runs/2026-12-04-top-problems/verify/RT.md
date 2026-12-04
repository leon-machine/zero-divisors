# Referee RT: tameness (blind)

Entities reviewed (entity.md, proof-main.tex, check.py of each, and the stored statements they cite):

- E1 `synthesis.boundary-tame-degenerations-double-to-tame-walls-and-the-painleve-gullstrand-class`
- E2 `synthesis.order-of-the-central-wall-in-the-killing-profile-charge-makes-it-second-order`
- E3 `synthesis.kerr-ring-in-the-corank-one-profile-two-tame-annuli-joined-at-corank-two-faces`

Not read: `findings/`, `work/`. No store edit, no git change. Scripts: `verify/RT/mutate.py` (perturbations),
`verify/RT/recompute.py` (own recomputation), `verify/RT/cone{1,2,3}.json` (past cones from `labcli cone`).
No orchestrator check4 log was present in the run folder (only `baseline-layers1235.log`), so none was read.

## Verdicts

| Entity | Verdict |
|---|---|
| E1 doubling and the Painleve-Gullstrand class | SOUND WITH FIXES |
| E2 charged centre | OVERSTATED (formal clauses true; the headline and clause (iv)'s summaries claim more than is proved, and a counter-frame exists) |
| E3 Kerr ring | SOUND WITH FIXES |

## Gates and perturbations

`tp.checkone` and `tp.lint` (under `flock /tmp/gate-0.lock`): E1 7/7 pass, E2 8/8 pass, E3 6/6 pass; lint
0 errors, 0 warnings on all three.

Twenty targeted perturbations, every one detected (`mutate.py`):

- E1: radial weight 1/2 -> 1; beta -> 2 beta in the adjoint only; G(dt,dt) 1 -> 2 in the model;
  H(n_0,n_inf) -1 -> +1; transversal dt(u) 1/m -> 1; series coefficient lam/m^2 -> lam/m; far-side claim
  (2,2) -> (1,3); sample count 23 -> 22.
- E2: k = e_t - e_r -> e_t - 2e_r; mass term of N halved with the field unchanged; order claim
  g N = r^2 -> r^3; Killing coefficient -2H/f -> -2H; sign of the charge term in the field; charged far side
  (0,4) -> (2,2).
- E3: l not normalised (k.l = 2); weights (1/2,0,0,0) -> (1/2,1/2,0,0); H doubled; transition entry
  (s+2m) -> (s+m); face rank 2 -> 3; k made non-null.

Checks are not vacuous on the identities they pin. Two limits of what they cover, both acceptable but to be
known: E2 clause (iv) (the no-go) is not touched by any check beyond N(r) - N(-r) = -4Mr (it is a proof-text
argument); E2's check for clause (vi) and E3's grid check are arithmetic on the stated orders, with the
orders themselves verified against computed entries.

## Own recomputation (`recompute.py`, plain rational matrices, no GA.py; all pass)

- det G = -r on the weighted frame for hb = 1 - beta P, 20 samples including negative beta; Gram
  [[n^2 - r, -n], [-n, 1]] + diag(-1,-1); G(rho + n dt, rho + n dt) = -r; (2,2) at r < 0; (1,2,1) at r = 0.
  By hand: the block determinant is (n^2 - r) - n^2 = -r for any n.
- det h = r + 2 mu nu (r - m^2)/m^2 from the full 6 x 6 determinant at 28 points, both signs of mu nu;
  it agrees with the stored identity det h = det G (-(1 + 2 mu nu s)), s = G^{-1}(e,e) = (r - m^2)/(m^2 r).
- Charged family: Gram diag(-N_n, r^(2-n)/N_n, -1, -1), determinant -r^(2-n), n = 0, 1, 2; at n = 0 this is
  -r^2 and delta = d(r^2/N) = 0 at r = 0; unweighted determinant -1. 24 cases.
- Kerr block [[sigma, u], [u, 0]]: det -rho; diag(sigma, -rho/sigma) off the faces; corank two at
  sigma = 0 = rho; the zero-rotation transition has determinant -1 including s = 0.

## Past cones (what the graph shows)

- E1: 29 entities, no `sheaf.tameness`, no `holds_given`. Premise-free in the graph as claimed (apart from
  the four foundation postulates and four imported Facts every Schwarzschild result carries).
- E2: 28 entities, same: no `sheaf.tameness`.
- E3: 93 entities, and `sheaf.tameness` IS in the cone. The graph will display E3 as holding given
  `sheaf.tameness`. Exact path of pinned edges:
  E3 -> `synthesis.kerr-ring-blow-up-forced-cover-fixed-order@3` -> `interior.unipotency-across-kerr-family`
  -> `interior.gauge-trajectory-unipotent-ray` -> `singularity.type-n-only-type-n` ->
  `sheaf.one-sided-completion` (assumes `sheaf.tameness@1`), and -> `sheaf.localised-transport` ->
  `sheaf.degeneration-sheaf` (assumes it). `synthesis.kerr-ring-double-cover-data@3` carries it the same way.
  The entity's note names the first two hops only; the edge that actually imports the premise is
  `interior.gauge-trajectory-unipotent-ray` -> `singularity.type-n-only-type-n`. Nothing in E3's argument
  uses a tame wall (it needs only H = M cos psi / rho, the null frame and g^{-1} = eta^{-1} + 2H k (x) k), so
  this is inheritance through an edge and not circularity; but the formal statement does not say it.

## E1: SOUND WITH FIXES

Every proof step checked: Jacobi's formula one-sided, adj(G) = det(G_1) e_k e_k^T at corank one and 0 at
corank >= 2; independence of the extension of k; the factorisation det G^ = s w^ and the partition-of-unity
construction of eta; the Schur-complement signature argument; the Gram, inverse, residue -k (x) k and
rescaled limit; n - m = (Lambda/6m) r^3 + O(r^6); clause (4) including r_* and the (0,2)/(1,1) split of
H - c^T G^{-1} c. Pinned premises say what is used at the pinned versions. Hypothesis (X) appears in formal
clause (2), technical, lay ("if the numbers ... can be continued smoothly") and the one-liner; not in the
title, which the rules allow.

Fixes:

1. (X) versus (B), wrong label on the gap. Given Setting (B) as written (Gram smooth in (s, x) up to
   s = 0), (X) always holds by the extension theorem the note itself cites (Seeley; from memory on my side
   too). So (X) is a book-keeping hypothesis; the real restriction is smoothness IN s in (B). The
   "Not claimed" sentence in the formal Reading and the same sentence in the extraction note say "(X) for
   the variable-weight boundary degenerations ... whose coefficients are smooth in tau and not in the
   defining element": what fails there is (B), not (X). Replace "(X)" by "Setting (B) (smoothness in the
   defining element)" in both places.
2. Say outright that the criterion needs entries smooth in s and fails for entries smooth only in
   sqrt(s). Add to clause (1): "The hypothesis that the Gram matrix is smooth in s cannot be weakened to
   smoothness in s^{1/2}: [[0, u], [u, 0]] with s = u^2 has determinant -s, a simple zero in s, and corank
   two at s = 0." (Verified in recompute.py; it is E3's face.) At present this is only implicit in (B) and
   in the remark that the determinant is -u^2 in u.
3. Lay level: "as they can in the cases used" overreaches; the store also uses the variable-weight
   (Kasner-type) edges, for which the entity itself claims nothing. Replace by "as they can at the centre
   of a non-rotating uncharged black hole, with or without a cosmological constant".
4. Clause (3c), Lambda < 0: beta^2 = 2M/r + Lambda r^2/3 is negative for r^3 > 6M/|Lambda|, so the field
   with real beta exists only on 0 < r < (6M/|Lambda|)^{1/3}, while clause (3) says "beta any real function
   of position on r > 0". Add "on the region where 2M + Lambda r^3/3 > 0 (all r > 0 for Lambda >= 0)". The
   entity excludes the charged centre for exactly this reason, so it should say it here too. The statement
   at r = 0 is unaffected.
5. Reading: add that (2) supplies the hypothesis for results whose proofs use only the bundle with its form;
   stored results that use V = T^*M itself (the radical as the conormal, the pole of the metric as a tensor
   on vectors) need the anchor of the weighted module and are not covered by (2). The Reading is labelled
   argued, so this is a precision, not a retraction.
6. Check label: "22 exact samples" in the GA.check string of
   `check_cosmological_constant_of_either_sign`; the pinned count is 23 (confirmed by perturbation). Two
   checks share the label "(3d)".
7. Optional: clause (4) restricts (2,4) to 0 <= r <= m^2; det h is affine and positive for all r > r_*, and
   (2,4) holds for r > m^2 as well (sampled). The weaker statement is true; say "at least on" or extend.

Is anything physical claimed beyond stored instances? Yes, labelled: the fields with Lambda and with a
smooth mass function are gauge fields with no field equation used, and the identification with
Schwarzschild-(anti-)de Sitter is flagged as from memory.

## E2: OVERSTATED

What is right. Clauses (i), (ii), (iii), (v), (vi) are proved and I recomputed them: the order 2 - n, the
determinants -r^(2-n), delta = 0 at n = 0 with r as defining function, signature (1,3) on both sides, the
types (0,3)|(0,4), 1/f - f Psi'^2, the exponents (-1/2, 1/2, 1/2). Clause (iv) is PROVED, not argued, for
exactly what its formal sentence says: frames containing dt_S and x^c d theta, x^c sin theta d phi with c
constant. The proof is valid (2c = 1 is forced, then r smooth in x with r(0) = 0 contradicts r^2 = x w,
w(0) > 0).

What is overstated. The restriction "angular generators a pure power of the new collar coordinate" is
carried by the formal sentence only. The heading of (iv), the technical level ("no change of the collar
coordinate makes the unweighted profile first order with a smooth Gram"), the lay level ("no relabelling of
the distance to the centre undoes this"), the one-liner ("for Mq != 0 no change of collar coordinate repairs
the unweighted profile") and the extraction note drop it, and without it the statement is false:

Counter-frame (exact, recompute.py; its ingredient G(r dr, r dr) = -N is already in the entity's own
check). Let q != 0, any M and Lambda. Put x := r^2/N(r) = G(dt_S, dt_S), an increasing function of r near
0, and take the frame (r dr / sqrt N, dt_S, mu_1, mu_2): the Killing-time covector unweighted, the unit
angular covectors of clauses (ii) and (iii) themselves, and the unit radial covector. Its Gram is

    diag(-1, x, -1, -1),   determinant -x,

smooth and first order in x. The transition from the frame (r dr, dt_S, mu_1, mu_2) of clause (ii)(b) is
diag(N^{-1/2}, 1, 1, 1), smooth and invertible in r near r = 0, so this is a frame of the SAME module; and
y = r / sqrt N is a smooth coordinate equivalent to r with x = y^2. That is exactly the reading in which the
stored Schwarzschild centre is tame (coefficients smooth in u = sqrt r, Gram smooth and first order in
r = u^2), and it meets Setting (B), (X) and boundary-tameness of E1 with s = x. So by E1 the charged centre
in the unweighted Killing profile doubles to a tame wall, of type (0,3)|(0,4). What makes clause (iv) go
through for Mq != 0 is that r(x) d theta is not x^c d theta: r(x) = x^{1/2} sqrt N, a pure power times a
unit smooth in x^{1/2} but not in x.

Underlying point: "first order" is relative to the function in which the order is counted. In the manifold
coordinate of the stored blow-up, u = sqrt r, the Schwarzschild dying entry -u^2 also has vanishing
differential; the store counts in r by convention ("r-conormal line"). E2 counts in r at a charged centre,
where the function playing the role of the stored r is x ~ r^2/q. In proper radial distance s the charged
Killing entry is 2s/sqrt(q) (1 + O(s^{1/2})), first order; at a neutral centre it is of order 2/3 in proper
time. So the lay sentence "loses its length at a quadratic rate, twice as fast in order" is a statement
about the coordinate r.

True weaker statement, to be carried at every level:

- Title: keep "in the Killing profile" and add the counting function, e.g. "Order of the central wall
  counted in the background radius: two at a charged centre".
- One-liner and technical: "... a charged centre has corank one and its unweighted Killing-time entry is of
  order two in the background radial coordinate r (determinant -r^2, signature (1,3) on both sides in r).
  Counted in x = r^2/N, the entry itself, the same module has the Gram diag(-1, x, -1, -1): first order,
  with quotient signature (0,3) and far side (0,4), where a neutral centre of positive mass has (1,2) and
  (2,2). Within frames whose angular generators are x^c d theta no coordinate does this when Mq != 0."
- Clause (iv): heading "(No collar coordinate with pure-power angular weights ...)", and add the
  counter-frame as a clause (iv').
- Clause (ii)(b): keep "(T3) fails" with "for the defining function r" in the same sentence (it is in the
  preamble only).
- Clause (iii): "first order in r if and only if a_t = -1/2" is right; delete "only" from the summaries
  ("first order returns only with the unbounded weight") or add "counted in r".
- Lay: replace the second and third paragraphs' claims by: measured against the radial coordinate the
  series uses, the rate is quadratic; measured against the dying length itself it is a tame wall of a
  different kind (the dying direction is a time direction; beyond the wall four space directions). Delete
  "no relabelling of the distance to the centre undoes this" and "The result marks where the class of tame
  walls ends among the simplest black holes".
- Extraction note: "what fails is tameness in the profile in which the stored Schwarzschild results are
  proved" -> "... with the background radius as the counting function"; drop "no change of collar
  coordinate repairs it".

What survives as the content: the type of the wall at a charged centre ((0,3)|(0,4), dying direction
timelike on the physical side), the relation of the counting function to the area radius (x ~ r^2 against
x = r), no unit-lapse static time (clause (v)), and the exponents off the Kasner variety (clause (vi)).

Smaller points:

- (ii)(a) and (iii) say "is a tame corank-one degeneration" for a boundary datum; the object is
  boundary-tame and its rational continuation to r < 0 is tame (the far-side signature is the same for every
  smooth continuation, by E1 clause (2)). Say "boundary-tame, tame on the double".
- Lay: "nothing falling freely from rest far away can reach it" is the reading of clause (v) for
  Lambda = 0 (unit-energy radial fall has r-dot^2 = 2H < 0); with Lambda != 0 "rest far away" has no
  meaning. Restrict it or phrase as "unit-energy free fall".
- Decision (2) of the note (say in the stored Schwarzschild and forcing theorems that first order is counted
  in the background radial coordinate) becomes the main decision: the store needs one rule for which
  function counts the order.

## E3: SOUND WITH FIXES

Checked: entries (kk = 2H, kl = 1, ll = 0, pulse in the kk entry only); determinant -rho^(2 sum a), free of
M; the diagonalising covector and diag(sigma, -rho/sigma, -1, -1); corank two at sigma = 0 = rho, which is
frame-independent within the module; the argument that no frame of the module near a face has a Gram smooth
in rho (determinant -rho c^2 with c(0) != 0 against corank >= 2); non-transversality (the block map has
identically vanishing ll entry, rank of differential at most 2 < 3, matching the stored definition through
the normal space Sym^2 of the radical); the forcing (a_k = 1/2 from the pulse, a_i = 0, Schur complement
-rho^(1 + 2 a_l)/sigma); the zero-rotation transition. The premises say what is needed at the pinned
versions: H = M cos psi / rho exactly, the smooth null frame on the cover, the exact cometric.

Fixes:

1. Past cone. Add to the closing sentence of the formal statement: "The two stored Kerr-ring theorems are
   recorded in the graph as holding given sheaf.tameness, through interior.unipotency-across-kerr-family,
   interior.gauge-trajectory-unipotent-ray and singularity.type-n-only-type-n (which pins the one-sided
   completion and the localised transport); no clause here uses a tame wall." Correct the note: the
   inheriting edge is gauge-trajectory-unipotent-ray -> type-n-only-type-n, two hops beyond the one named
   in decision (2). Unpinning is not possible without re-deriving H on the cover, so it is the maintainer's
   edge decision.
2. The reading of "tame" in clause (ii) and decision (3). "Entries smooth in u, first order in the defining
   function rho" is the weak reading under which the determinant criterion fails, and the entity's own faces
   are the counterexample (clause (iii)). What holds on the annuli is stronger and is what the proof shows:
   a frame of the module (transition smooth in u, invertible at u = 0) whose Gram is smooth in rho, with
   determinant a simple zero in rho. Restate the parenthesis in (ii) and decision (3) that way. As worded,
   decision (3) would ask Leon to adopt the reading that makes the faces pass the determinant test.
3. The field-free caution, as E1 has in its clause (3d). Add to (iii): "At M = 0 (flat spacetime) sigma
   vanishes identically and the profile (1/2, 0, 0, 0) has corank two on the whole exceptional set, with the
   same determinant -rho: the determinant is an identity of the weights, and the field enters through sigma
   alone. The corank-one degeneration on the annuli is present because of the pulse; the faces are where
   the weighted frame is left without it." (recompute.py). Clause (i) says the determinant is free of M and
   (iv) mentions flat spacetime for the transverse radicals only.
4. "Corrects" the records of op.kerr-ring and op.eigenbundle-class-of-degenerations (note and lay). The
   records' sentence is about the cometric as it stands (determinant that of eta^{-1}); the same is true of
   the Schwarzschild cometric in the null gauge, which the store nonetheless treats as degenerate in its
   weighted module. So the entity qualifies the sentence (it is profile-dependent) and does not refute it.
   Replace "corrects" by "qualifies", and in the lay level "is corrected by this result" by "holds at one
   magnification and not at the one used for the non-rotating hole".
5. Forcing, clause (iv): "first order in rho" fixes a_l = 0 because rho is taken as the counting function.
   For a_l = 1/2 the Schur complement -rho^2/sigma is first order in rho^2 with entries smooth in rho, the
   same pattern one level up (a different module). The clause is true as stated; add "counted in rho" to
   the technical sentence "The weights are forced". Same convention point as in E2.
6. Clause (ii): "tame corank-one degeneration" on the annuli is boundary-tame, tame on the double, as in E2.
   The one-sided use of the stored two-sided criterion in clause (iii) is harmless (Jacobi's formula is
   valid one-sidedly) but should say "in its one-sided form".

## Across the three

- Contradiction of reading between E2 and E1/E3. E1's Setting (B) leaves the collar coordinate s free; E3
  accepts frames related by transitions smooth in the square root of the counting function. Under either,
  the charged centre of E2 is boundary-tame in the unweighted Killing profile (s = r^2/N). E2 says it is
  not, because it fixes r as the counting function. One rule is needed for the store; with it E2 is either
  the weaker statement above or a statement about a named convention.
- Overlaps, all consistent, none a duplicate: E1 (3c) and E2 (ii)(a) are the neutral massive centre with
  Lambda in two gauges (both notes say so; a merge is the maintainer's); E2 (i) and E3 (v) both tie the null
  gauge at zero charge and rotation to the stored Painleve-Gullstrand Gram; E2's negative-mass type
  (0,3)|(0,4) is E3's sheet cos psi < 0; E2 (v) agrees with E1's exclusion of the charged centre from the
  Painleve-Gullstrand class.
- No contradiction with a stored result. E1 recovers `sheaf.schwarzschild-degeneration-boundary-tame@6`
  at n = m; E3's corank-two faces are non-transverse, so `synthesis.transverse-corank-two-walls-are-wild`
  does not apply, as stated.
- Physical claims beyond stored instances: E1 (fields with Lambda, smooth mass function) and E2 (the charged
  family) are statements about gauge fields with no field equation used, and say so; the names
  (Schwarzschild-de Sitter, charged mass) are labelled readings with literature flagged as from memory.
  E2's lay level speaks of electric charge though no electromagnetic field appears in the entity; q is a
  parameter of H.
- Spot-check of the claim that no stored result applies a tameness consumer at a non-tame degeneration
  (not a full audit). `sheaf.tameness@` is pinned by 22 entities, all conditional theorems about abstract
  tame walls or explicit lens, torus and parameter walls. Of their 44 direct dependants, those naming a
  gravitational degeneration (`sheaf.exceptional-algebra-black-hole`,
  `sheaf.residue-square-root-twist-black-hole`, `sheaf.wall-fibre-black-hole`,
  `singularity.type-n-only-type-n`) pin `sheaf.schwarzschild-degeneration-boundary-tame@6` alongside the
  consumer. No entity mentioning Kerr or a charged centre pins any of the 22, except
  `synthesis.radical-normal-tame-wall-...`, where Reissner-Nordstrom enters as an imported Cauchy-horizon
  Fact and the wall is a tame model by hypothesis. I found no counterexample. Not checked: the variable-weight
  (Kasner) consumers, which E1 leaves open, and deeper levels of the cone.

## Decisions for Leon that this review adds or sharpens

1. Which function counts the order of a boundary degeneration (the background radius, the dying entry, any
   function in which some frame of the module has a smooth Gram). E2's headline, E3's forcing of a_l and
   E3's decision (3) all turn on it.
2. The edge `interior.gauge-trajectory-unipotent-ray` -> `singularity.type-n-only-type-n`, which makes every
   Kerr-ring result, E3 included, display as holding given `sheaf.tameness`.
3. Whether Seeley's extension theorem is imported, which would remove (X) from E1 and leave smoothness in
   the defining element as the single hypothesis.
