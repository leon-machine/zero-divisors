# attack-TB: tameness, failures and counter-models (cluster T, adversarial)

Status of this file: written before computing (routes, choice, kill conditions), then kept current.

## Orientation (direct lookups, done)

- `sheaf.tameness@1` (postulate; T04 Hyp 2.1): (T1) smooth closed hypersurface, (T2) corank exactly one with
  a smooth radical line bundle, (T3) the section delta of `sheaf.invariant-form-t3` nowhere zero.
- PROVED for a case: `sheaf.schwarzschild-degeneration-boundary-tame` (Gram on (rho = sqrt(r) dr, dt_PG,
  mu_1, mu_2) polynomial in r, det G = -r, radical k = rho + m dt_PG, the Killing-time covector on E) and
  `sheaf.variable-weight-boundary-tameness-completion-forced` (strict diagonal data; "first order in the
  canonical defining element varrho = tau^{-2 p_1(x)}", a statement over the variable-order algebra A).
- Already stored on the failure side: `synthesis.transverse-corank-two-walls-are-wild` (tameness not generic;
  transverse corank two is stable), `synthesis.tameness-splits-regularity-and-order` (tame iff the wall is the
  regular zero set of det G; which consumers use (T3)), `sheaf.edge-wall` (Taub edges: corank zero on Z, the
  wall ends on the edge), `synthesis.radical-normal-tame-wall-is-a-regular-initial-surface...` (tameness of a
  bracket is a property of the time coordinate), `synthesis.kerr-ring-blow-up-forced-cover-fixed-order`
  (the Kerr cometric has a nondegenerate limit on the double cover with weights (1/2, -1/2, 0, 0); nothing
  downstairs).
- How tameness reaches its future cone (shortest paths, scratch `work/TB/paths.py`): three hubs.
  (a) `dark-energy.imported-walls-sphere-theorem` (assumes) -> `dark-energy.frozen-point-makes-stelle-west-vector`
  -> all the de Sitter, SdS, frozen-point and wall-counterterm results.
  (b) `sheaf.one-sided-completion` (assumes) -> `singularity.type-n-only-type-n` ->
  `interior.gauge-trajectory-unipotent-ray` -> `interior.unipotency-across-kerr-family` -> every Kerr-ring
  result; and -> `one-relation.spacetime-manifold-vacuum-lines` -> de Sitter observer results.
  (c) `sheaf.exceptional-algebra-deformation-normal-cone` (assumes) -> `sheaf.exceptional-algebra-black-hole`
  -> `sheaf.weights-are-forced-are-kasner-exponents` -> the Kasner, SdS and mode-count results.

## Routes

R1 (the problem's own): take the store's forcing protocol of `sheaf.weights-are-forced-are-kasner-exponents`
(diagonal rescalings r^{a_i} of the static coordinate coframe, continuous limit at E, corank one with the
Killing-time entry dying at first order in the background radial coordinate r) and run it on the whole
static spherical family f = 1 - 2M/r + Q^2/r^2 - Lambda r^2/3. Delivers: a table (charged / neutral massive /
empty centre) of order of degeneration, sign of the dying entry, far-side signature, wall quotient form.
Needs: the cometric exactly; a real rational gauge at every r > 0 (the Kerr-Schild gauge, since the
Painleve-Gullstrand field needs beta^2 = 2H >= 0 and that fails near a charged centre). Fails if: charge
does not change the order (then no counter-model; kill condition K-R1 below).

R2 (from another subject: the interior/Kerr results): classify ALL corank-one continuous limits of the Kerr
cometric at the ring within the stored class of `synthesis.kerr-ring-blow-up-forced-cover-fixed-order`
clause 2 (diagonal rescalings of a smooth eta-null frame on the double cover). Delivers: either a tame
corank-one module that keeps the Kerr pulse and whose radical the field selects, or a proof that none
exists. Needs only the stored rescaled entries. Fails if such a module exists.

R3 (my own): attack the definition. (T3) is first order in a defining function, so it depends on the smooth
structure of the collar; the variable-weight theorem makes it hold by taking varrho itself as the defining
element. Test: is there a single smooth structure in which the Gram is smooth AND the Killing entry is first
order, for the charged centre? And the flat-space test: does the Schwarzschild module W at M = 0 still give a
tame wall (then (T1)-(T3) alone detect no gravitational field)?

R4 (considered, not chosen): Cauchy horizons. Reading the stored results, the cometric does not degenerate
there at all (the metric extends continuously; what diverges is the connection), so (T2) fails as corank
zero and no tameness-dependant is applied there; nothing to compute.

## Choice

R1 as the entity (it is exact, short, in GA from the Kerr-Schild gauge field, and it is the case RUN.md
names first after Schwarzschild), with the R3 tests as clauses or as findings; R2 second if time allows,
otherwise in this file as computed-not-filed.

## Kill conditions (registered before computing)

- K-R1: at Q != 0 the Killing-time entry of the cometric on the unweighted Killing covector vanishes at
  first order in r, with a finite nonzero radial entry for some radial weight. Then the charged centre is
  tame in the Schwarzschild profile and there is no counter-model: report tameness instead.
- K-R1b: the weights that restore first order at a charged centre give the same far-side signature (2,2) and
  the same quotient form (1,2) as Schwarzschild. Then charge changes nothing structural: say so.
- K-R2: a corank-one limit at the Kerr ring exists that keeps the pulse, has a smooth Gram in the cover's
  radial coordinate, first order, and a radical named by the field. Then the ring is tame on the cover.
- T1 (the run's): a dependant is USED on a degeneration that is provably not tame. To be decided from the
  table of dependants, by reading how each hub is applied.

## Results

Labels: PROVED (proof in the entity, exact checks), COMPUTED (exact arithmetic, scratch), ARGUED (read off
stored statements).

### Entity 1 (filed): the charged centre
`synthesis.order-of-the-central-wall-in-the-killing-profile-charge-makes-it-second-order` (status proved, v1).
Gates: tp.lint 0 errors 0 warnings; tp.checkone 8/8; tp.mutants every check "ok" (survivors are sample
points of identities); check4 0 errors, 0 other findings. Premises: sheaf.gauge-field-cometric@4,
sheaf.invariant-form-t3@2, synthesis.tameness-splits-regularity-and-order@4,
synthesis.completion-recovers-the-real-clifford-algebras@2; none rests on tameness, no assumes edge.

Static spherical gauge field in the null gauge, hb(a) = a + H (a.k) k, 2H = (2Mr - q + Lambda r^4/3)/r^2
(q the square of the charge), N = q - 2Mr + r^2 - Lambda r^4/3, n = order of N at r = 0. All PROVED:
- cometric a.b + 2H (a.k)(b.k), determinant -1 on the coordinate coframe at every r > 0 (no horizon is a
  degeneration); diag(-f, 1/f, -1, -1) on (dr, dt_S, mu), f = N/r^2;
- the stored forcing protocol forces the radial weight 1 - n/2, and with the Killing-time covector unweighted
  the Killing entry vanishes to order exactly 2 - n, det = -r^(2-n):
  neutral massive centre (n = 1): tame for every Lambda and either sign of M ((1,2)/(2,2) for M > 0,
  (0,3)/(0,4) for M < 0); charged centre (n = 0): corank one, radical dt_S, delta = 0, det = -r^2, signature
  (1,3) on both sides, (T3) FAILS; empty centre (n = 2): no wall;
- first order at a charged centre only with weight -1/2 on dt_S (an unbounded generator); then tame, but of
  the other type: quotient (0,3), far side (0,4);
- for M q != 0 no change of collar coordinate makes the unweighted profile first order with a smooth Gram
  (N has the odd term -2Mr); for M = 0 != q the coordinate r^2 does;
- no unit-lapse time label near a charged centre (Psi'^2 = 2H/f^2 < 0), so no Painleve-Gullstrand gauge and
  no rain there: the rain-bounded class of the stored uniqueness theorem is empty (the last half ARGUED);
- exceptional weights (1, -1, 1), exponents (-1/2, 1/2, 1/2) in proper distance: sums 1/2 and 3/4, not on the
  Kasner variety; the wall is timelike.
Kill conditions: K-R1 not fired (order is exactly two). K-R1b not fired (the type changes).

### Entity 2 (filed): the Kerr ring
`synthesis.kerr-ring-in-the-corank-one-profile-two-tame-annuli-joined-at-corank-two-faces` (status proved, v1,
extraction.open_problem op.kerr-ring). Gates: tp.lint 0/0; tp.checkone 6/6; tp.mutants every check "ok";
check4 0 errors, 0 other findings. Premises: synthesis.kerr-ring-blow-up-forced-cover-fixed-order@3,
synthesis.kerr-ring-double-cover-data@3, synthesis.tameness-splits-regularity-and-order@4,
synthesis.transverse-corank-two-walls-are-wild@3, synthesis.completion-recovers-the-real-clifford-algebras@2,
sheaf.schwarzschild-degeneration-boundary-tame@6, sheaf.gauge-field-cometric@4. The two Kerr-ring premises
carry tameness in their past cone through an edge that nothing uses (see Decisions 4).

In the stored class (diagonal rescalings of the smooth null frame on the double cover), all PROVED given the
two stored Kerr-ring theorems:
- the principal null covector eta(k, .) is null for the cometric identically; determinant of the rescaled
  cometric is -rho^(2 sum a), free of M;
- weights (1/2, 0, 0, 0): null block [[sigma, u], [u, 0]], sigma = 2M cos psi, u = sqrt(rho), det = -rho;
  off the faces it diagonalises to diag(sigma, -rho/sigma, -1, -1): a tame corank-one degeneration in the
  reading used at the Schwarzschild centre, radical the principal null covector, of Schwarzschild type with
  mass M cos psi on the sheet cos psi > 0 and of negative-mass type ((0,3)/(0,4)) on cos psi < 0;
- on the faces cos psi = 0 the corank is TWO: (T2) fails, the exceptional set is not a tame wall; the
  corank-two locus has codimension two and is not transverse (not the stable kind of the stored wild-wall
  theorem);
- the weights are forced ((1/2, 0) is the only pair with pulse kept, radical in the null block, first order);
  the other corank-one limits kill a transverse spacelike direction and exist on flat spacetime;
- at zero rotation the weighted module is the stored module W (explicit transition, determinant -1 at r = 0).
Kill condition K-R2: FIRED IN PART. A field-selected first-order corank-one limit exists (so the ring is not
"free of degeneration", as the records of op.kerr-ring and op.eigenbundle-class-of-degenerations say, argued),
but it is tame only off the faces.

### Not filed (COMPUTED in work/TB/flat_and_kerr.py, and now in TA's entity clause (3d))
The Schwarzschild module W on flat spacetime and on de Sitter (beta = c r): Gram
[[c^2 r^3 - r, -c s^3], [., 1]] + diag(-1, -1), det = -r, corank one at r = 0 with radical the frame covector
rho. (T1)-(T3) for a fixed weighted module detect no field. Not filed: TA's entity states it.

### Attack on TA (read at midpoint and before filing)
TA's entity `synthesis.boundary-tame-degenerations-double-to-tame-walls-and-the-painleve-gullstrand-class`
was read in full (formal statement). Tests and outcomes:
1. Clause (3a), det = -r for every beta: recomputed in my scratch for beta = 0 and beta = c r (agrees), and
   my clause (i) gives the same static Gram from the null gauge for 2H = beta^2. SOUND.
2. Clause (3b) residue lim r G^{-1} = -k (x) k: recomputed by hand from the inverse of the 2 x 2 block,
   -(1/r) [[1, n], [n, n^2 - r]]. SOUND.
3. Clause (1), the determinant criterion at a boundary: SOUND under setting (B), and (B) cannot be weakened
   to the store's usual boundary reading (entries smooth in u = sqrt(s), first order in s). Counter-model:
   the Kerr faces of Entity 2, where the Gram [[0, u], [u, 0]] + diag(-1, -1) is smooth in u, its
   determinant is -s exactly (simple zero in s, derivative -1), and the corank is two. TA's hypothesis
   (smooth in s in frames pulled back from E) excludes it; a reader who applies clause (1) to a module over
   u-smooth functions (the stored definition of an extension) without first finding a frame with s-smooth
   entries gets a false positive. Recommendation to TA and the maintainer: say so in the entity (one
   sentence), citing Entity 2 clause (iii) if both are accepted.
4. TA's case table, row "Kerr ring: cometric has a pole, not a radical; not a wall (STORED statement)": to be
   amended. In the nondegenerate profile there is no radical; in the corank-one profile there is one (the
   principal null covector) and the degeneration is boundary-tame on two annuli. The conclusion "no tame-wall
   theorem is applied at the ring" stands.
5. TA's doubling at a charged centre: TA does not claim it. If someone doubles the Killing-profile Gram of
   Entity 1 clause (ii)(b) the determinant is -r^2 and TA's clause (2) correctly does not apply; with the
   weight -1/2 it applies and gives far side (0,4) (dying entry positive: TA's first sign case). Consistent.
6. TA's reading that tameness is a definition and the 22 assumes edges are hypotheses: I agree (ARGUED), with
   one reservation: `dark-energy.imported-walls-sphere-theorem` asserts existence statements ("the Clifford
   sheaf continues across the wall") for "a tame corank-one wall" and its dependants then speak of "the
   Schwarzschild wall" and the Schwarzschild-de Sitter wall. The instance theorem for Lambda != 0 did not
   exist before this run (now TA (3c), and my (ii)(a)), so those dependants were resting on an unproved
   instance; this is repaired, not a fired T1.
Nothing of TA's is refuted.

### Kill condition T1 (a dependant used on a degeneration that is provably not tame)
NOT FIRED. Provably not tame: the charged centre on the Killing profile (Entity 1), the Kerr ring's
exceptional set (Entity 2, faces), the Taub edge (stored), transverse corank-two points (stored). No stored
result applies a consumer of tameness at any of them: grep of the store for charged or Reissner fields finds
only the Cauchy-horizon and Schwinger-discharge results, neither in the cone of tameness; the Kerr-ring
results are in the cone only through the edge interior.unipotency-across-kerr-family ->
interior.gauge-trajectory-unipotent-ray -> singularity.type-n-only-type-n -> sheaf.one-sided-completion and
use no wall theorem; sheaf.edge-wall says the wall ends on the edge. Dependants that WOULD be unsupported if
someone carried them to these cases (ARGUED, from the stored consumer audit):
- at a charged centre in the unweighted profile: everything that uses (T3) (sheaf.metrics-residue-square-
  root-twist: the pole of G^{-1} is double; sheaf.exceptional-algebra-deformation-normal-cone;
  sheaf.tame-walls-are-two-sided's identification of the conormal line); the one-sided completion survives
  (it needs no order, by the stored splitting result), with the sign of S opposite to Schwarzschild's;
- at a charged centre in the weight -1/2 profile: everything proved with the quotient Cl(1,2) and the far
  side (2,2) (the square-zero ideal with quotient Cl(1,2) of the variable-weight theorem, the Kasner
  relations of dark-energy.frozen-point-datum-kasner-wall (ii), the weighted limit theorem, whose admissible
  class is Einstein vacuum with a cosmological constant in synchronous gauge with a spacelike wall), and the
  uniqueness of the weighted module (no rain);
- at the Kerr faces: sheaf.degeneration-sheaf and everything after it (they need (T2)).

## Unexpected links
- Kerr ring and Schwarzschild centre are one structure: the corank-one profile at the ring is the stored
  Schwarzschild module carried by the null frame, with M cos psi for the mass (Entity 2 (ii), (v)). The
  r < 0 sheet of Kerr is the negative-mass row of Entity 1 (ii)(a): same quotient (0,3) and far side (0,4).
- Charge and negative mass give the same wall type ((0,3)/(0,4)): in both the centre repels and the dying
  direction is timelike on the physical side. The type of the wall is the sign of N_n(0) (= q, -2M).
- T and H (edge and collar): cluster H's edge premise concerns holes formed by collapse; if H ever treats a
  charged or rotating collapse, the wall data at the centre are NOT those of Schwarzschild (order two, or the
  other type; corank two on the Kerr faces), while with Lambda alone they are identical (TA (3c)).
- The determinant criterion and the square-root smooth structure: the store's boundary reading (u-smooth
  entries, first order in r) is safe at Schwarzschild only because a frame with r-polynomial entries exists;
  the Kerr faces are the counter-model where none does.

## Proposed text for the open-problem record
For op.kerr-ring, `known`, replace the sentence fragment "no completion statement applies, the Kerr cometric
not degenerating at the ring" (attack item 1) and add:
"In the class of diagonal rescalings of the smooth null frame on the double cover the cometric has two
regimes, as at the Schwarzschild centre: the nondegenerate one, weights $(\tfrac12, -\tfrac12, 0, 0)$
(\claimref{synthesis.kerr-ring-blow-up-forced-cover-fixed-order}), and a corank-one one, weights
$(\tfrac12, 0, 0, 0)$, in which the exceptional set carries a tame corank-one degeneration with radical the
principal null covector on the two annuli $\cos\psi \neq 0$, of Schwarzschild type with mass $M\cos\psi$ on
one sheet and of negative-mass type on the other, and corank two on the faces $\cos\psi = 0$
(\claimref{synthesis.kerr-ring-in-the-corank-one-profile-two-tame-annuli-joined-at-corank-two-faces}). So the
ring is not a tame wall, and it is not free of degeneration either. Open: whether the degeneration sheaf and
the one-sided completion of the two annuli extend over the faces, where the dying entry $-\rho/\sigma$ is
unbounded and changes sign; whether the deck transformation, which exchanges the annuli and the two wall
types, is the gluing datum; weights depending on $\psi$."
The same correction applies to the third attack item of op.eigenbundle-class-of-degenerations ("No
completion statement applies, since the Kerr cometric does not degenerate at the ring").

A new record, if wanted (none names the charged centre):
"op.charged-centre (research, walls/interior). Known: at the centre of a static charged gauge field the
unweighted Killing-time entry of the cometric dies at second order, first order returns only with an
unbounded weight and then with quotient signature $(0,3)$, no Painlev\'e-Gullstrand gauge exists there, and
the exceptional weights are the exponents $(-\tfrac12, \tfrac12, \tfrac12)$, off the Kasner variety
(\claimref{synthesis.order-of-the-central-wall-in-the-killing-profile-charge-makes-it-second-order}). Open:
the weighted limit of the rotation-gauge field at a charged centre and its residue relations (the analogue of
$\sum p = \sum p^{2} = 1$ with the Maxwell stress as source); whether the module with the weight $-\tfrac12$
is selected by a principle replacing rain-boundedness; the completion and its far side $(0,4)$."

## What would make the target premise a theorem (the maintainer's change, exactly)
I agree with TA's answer and add the boundary of it. `sheaf.tameness` is a definition; it becomes a theorem
only case by case, and after this run the cases are: Schwarzschild with or without Lambda and any smooth
positive mass function (stored + TA), neutral negative mass (Entity 1 (ii)(a)), strict diagonal Kasner data
(stored, over the variable-order algebra), the Lambda line, the radiation-type origin (stored). It is FALSE,
by theorem, at: a charged centre on the unweighted Killing profile (order two), the Kerr ring's exceptional
set (corank two on the faces), Taub edges (corank zero), transverse corank-two points. The maintainer's
change that follows: (1) re-kind `sheaf.tameness` as a definition and move the 22 `assumes` edges to `about`
(TA's steps 1-2); (2) in the statement of the definition or a note on it, say that first order is counted in
a named defining function and that at a boundary the entries may be smooth only in its square root, in which
case the determinant criterion needs a frame with entries smooth in the defining function itself (Entity 2
(iii) is the counter-model); (3) record the scope: neutral centres in, charged centres and the ring out.

## Decisions for Leon
1. Accept Entity 1 (charged centre)? Recommendation: yes. It is the first stored statement that a named
   physical degeneration fails tameness in the profile of the Schwarzschild results; no stored result is
   affected.
2. Accept Entity 2 (Kerr ring), and amend the two open-problem records as proposed? Recommendation: yes; the
   amendment corrects an argued sentence with a proved one.
3. Is the weight -1/2 module at a charged centre (unbounded generator, other wall type) admitted as a wall of
   the series, or is the charged centre recorded as outside its scope? Recommendation: outside, until a
   selection principle replaces rain-boundedness there (proposed record op.charged-centre).
4. The edge interior.unipotency-across-kerr-family -> interior.gauge-trajectory-unipotent-ray puts every
   Kerr result (eight entities and their cones) under "holds given tameness" although only identities of a
   null vector are used. Remove or re-type the edge (lineage)? Recommendation: re-type as lineage if the
   proof of the Kerr result does not use the ray's wall statements; a maintainer reading of that proof is
   needed (I read the statement only).
5. Overlap with TA on the neutral massive centre with Lambda (my (ii)(a), TA's (3c)): keep both,
   cross-cited after acceptance (same recommendation as TA).
6. TA's clause (1) to carry one sentence on the square-root smooth structure (attack item 3 above).
7. No new postulate, imported Fact or assumes edge is needed by either entity. Literature named from memory
   in Entity 1's note (Reissner, Nordstrom, Kottler; repulsion at a charged centre) is prior art and not used.
