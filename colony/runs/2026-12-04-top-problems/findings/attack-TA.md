# attack-TA (cluster T, constructive): sheaf.tameness

Status of this file: LIVE, written before computing (routes, choice, kill conditions), updated as results land.

## Orientation (direct lookups; all on the store at branch run/2026-12-04-top-problems)

- `sheaf.tameness` (v1, status postulate) is a DEFINITION stored as a postulate: (T1) smooth closed
  hypersurface, (T2) corank one with smooth radical line, (T3) first order. Nothing in it asserts that any
  physical gravitational field is tame.
- Direct dependants (derivation `assumes` edge): 22. Future cone on stored edges: 315 (RUN.md says 324 on
  4 December; my count walks `uses`/`assumes` only).
- All 22 are of the form "let (M, G) be a tame corank-one degeneration; then ...": tameness is a hypothesis
  in the statement, discharged only where a result is asserted of a named degeneration.
- Stored instance theorems (tameness PROVED for a case):
  - `sheaf.schwarzschild-degeneration-boundary-tame@6`: Schwarzschild at E (r = 0), in the weighted module W,
    BOUNDARY-tame (T1d, T2d, T3d of the note `note.sheaf.boundary-tameness-stated`), det G = -r.
  - `sheaf.variable-weight-boundary-tameness-completion-forced@5`: strict diagonal (Kasner-type) data, variable
    exponents, boundary-tame in the defining element rho = tau^(-2 p_1).
  - `odd-extensions.line-tame-wall`: the Lambda line, wall Lambda = 0.
  - `synthesis.radical-normal-tame-wall-...@4`: models G_{a,b} = diag(-t^a, t^b, 1, 1): tame exactly for
    (1,0) and (0,1); radiation-type origin (iv) tame in cosmic time for the conformal bracket exactly at w = 1/3.
  - `sheaf.tame-wall-induction`: shadow walls of a tame wall are tame.
  - lens-space / projective model walls: constructed tame on Sigma x R in the rung-count results.
- Stored criterion: `synthesis.tameness-splits-regularity-and-order@4` clause (1): (T1)-(T3) hold iff det G
  vanishes exactly on the wall with nonzero differential. This is the tool for every case below.
- The gap I see: the bridge from BOUNDARY-tame (a manifold with boundary, a weighted module, one side only)
  to the tame-wall theorems (stated for a hypersurface with two sides) is a NOTE
  (`note.sheaf.boundary-tameness-stated`: "the adaptations are minor and are itemised", technical level
  "pending"), not a theorem. Every Schwarzschild application of a tame-wall theorem passes through that note.
  The stored Schwarzschild theorem also covers only Lambda = 0, while the store uses Schwarzschild-de Sitter and
  Schwarzschild-anti-de Sitter fields.

## Routes

R1 (the problem's own). Case-by-case by the determinant criterion: for each degeneration the store uses,
   compute the weighted Gram exactly, show det has a simple zero. Delivers instance theorems. Needs the Gram
   in a named module. Fails where the Gram does not extend or the zero is not simple.
R2 (from another subject: the GTG singularity results). One theorem for the whole Painleve-Gullstrand
   family hb = 1 - beta P: on the frame (rho, dt, mu_1, mu_2) the Gram is [[r beta^2 - r, -sqrt(r) beta],
   [-sqrt(r) beta, 1]] + diag(-1,-1), so det G = -r IDENTICALLY in beta; boundary-tame iff n = sqrt(r) beta
   extends smoothly with n(0) != 0 (a simple pole of G(dr, dr)). Covers Schwarzschild, SdS, SAdS, any smooth
   mass function, in one statement; horizons (black-hole, cosmological, Reissner-Nordstrom inner and outer in
   the gauge's range) are corank zero. Fails for Reissner-Nordstrom at r = 0 (pole of order two), which is
   then the boundary of the class.
R3 (my own). Doubling: a boundary-tame datum whose Gram entries are restrictions of smooth functions of the
   defining function is the physical side of a two-sided tame corank-one degeneration in the literal sense of
   sheaf.tameness (extend the entries; det has a simple zero, so (T1)-(T3) hold on a collar by the stored
   criterion; the signature jumps by one). Then every tame-wall theorem applies AS STATED on the double and
   restricts to the physical closure; nothing on the closure depends on the extension. Replaces the note by a
   theorem. Needs: the extension (explicit in every stored case: polynomial entries); sign mirror G -> -G
   where the dying eigenvalue is negative on the physical side. Fails if a stored Schwarzschild consequence
   is not reproduced by the general theorem on the double.
R4 (maintainer's route, no entity). Re-kind: tameness is a definition; the 22 `assumes` edges are
   hypotheses in the statements. Table every dependant by case.

## Choice
R2 + R3 in ONE entity (R1 is the method inside both), plus the R4 table in this file. Reason: R3 turns the
note into a theorem for every stored boundary case at once; R2 extends the stored Schwarzschild theorem to
the fields with Lambda the store uses and gives the exact boundary of the class.

## Kill conditions (registered before computing)
- T1 (run's): a dependant is used on a degeneration that is provably not tame.
- KA1: for the Painleve-Gullstrand family, det G on the weighted frame is not -r identically, or the radical
  is not k = rho + n dt with G(k, k) = -r.
- KA2: on the double of Schwarzschild, the general theorems (applied to -G) do not reproduce the stored
  Schwarzschild consequences: quotient signature (1,2), exceptional Gram diag(m^2,-1,-1,-1), residue
  lim r G^{-1} = -k (x) k, completion signature (2,4). If any fails the double is the wrong bridge.
- KA3: the far-side continuation of the double is not of signature differing by one unit (then (T3)'s
  sign-crossing reading fails).

## Results

Labels: PROVED (proof in the entity, exact checks), COMPUTED (exact arithmetic, scratch or check), ARGUED
(read off stored statements, not a theorem), STORED (already a theorem of the store).

### Entity filed (one)
`synthesis.boundary-tame-degenerations-double-to-tame-walls-and-the-painleve-gullstrand-class`
(store/claims/..., status proved, version 1, title "Boundary-tame degenerations double to tame walls; the
weighted-frame identity"). Gates: tp.lint 0 errors 0 warnings; tp.checkone 7/7 pass; tp.mutants run once,
every check "ok" (survivors are changes of sample points of identities); check4 0 errors, 0 other findings.
Premises pinned: sheaf.gauge-field-cometric@4, sheaf.invariant-form-t3@2,
synthesis.tameness-splits-regularity-and-order@4, synthesis.completion-recovers-the-real-clifford-algebras@2,
sheaf.schwarzschild-degeneration-boundary-tame@6. None of them lies in the future cone of sheaf.tameness
(checked with work/TA/deps.py), so the entity does not hold given tameness. No assumes edge.

Clauses, all PROVED:
1. Criterion at a boundary: boundary-tame iff det G = 0 and d/ds det G != 0 on the boundary (one-sided Jacobi);
   d/ds det G = det(G_1) d/ds G(k,k).
2. Doubling: given a smooth extension of the Gram entries across the boundary (hypothesis (X), explicit in the
   instances), every extension is on a neighbourhood of the boundary a tame corank-one degeneration in the
   literal sense of sheaf.tameness, with the same radical line, induced form and delta; signature on the far
   side differs by one unit, direction fixed by the sign of d/ds G(k,k); when that sign is negative (the
   Schwarzschild case), -G is in the stored convention. Nothing on s >= 0 depends on the extension; the far
   side does.
3. Painleve-Gullstrand class hb = 1 - beta P, ANY beta: on (rho, dt, mu_1, mu_2) the Gram is
   [[n^2 - r, -n], [-n, 1]] + diag(-1,-1), n = sqrt(r) beta, det G = -r identically, signature (1,3) at every
   r > 0 (so horizon loci beta^2 = 1, black-hole or cosmological, are corank zero: not walls). If n is smooth
   at r = 0: boundary-tame, radical k = rho + n_0 dt, G(rho + n dt, rho + n dt) = -r exactly, delta = -dr,
   induced form (1,2), far side (2,2), residue lim r G^{-1} = -k (x) k, rescaled limit diag(n_0^2,-1,-1,-1).
   Instances: Schwarzschild (n = m, the stored theorem, recovered); Schwarzschild-de Sitter and anti-de Sitter
   (n^2 = 2M + Lambda r^3/3; wall data at E identical to Schwarzschild's, Lambda enters n at order r^3); any
   smooth mass function positive at r = 0.
   Caveat in the statement (3d): the identity holds for the flat field too (n_0 = 0, radical the frame covector
   rho itself). Boundary-tameness of the fixed module W does not by itself say the field is singular; n_0 does.
   Also in the statement: first order is in r; in the stored coordinate u = sqrt(r) the zero has order two.
4. Completion on the Schwarzschild double (polynomial extension, u = d_t/m, bump 1):
   det h = r + 2 mu nu (r - m^2)/m^2 for every real r (agrees with the stored determinant on r > 0);
   signature (2,4) on 0 <= r <= m^2 for mu nu < 0; if 2|mu nu| < m^2 one simple zero at
   r_* = 2 mu nu/(1 + 2 mu nu/m^2) < 0, signature (3,3) beyond: a first-order shadow wall on the far side,
   which belongs to the extension and the bump, not to the field.

Kill conditions: KA1 not fired (det = -r for every beta; radical as stated). KA2 not fired (quotient (1,2),
rescaled limit, residue, completion determinant and signature all reproduced). KA3 not fired (far side (2,2)).

What it does NOT do: (X) for the variable-weight (Kasner-type) boundary data with non-constant coefficients
(smooth in tau, not in the defining element tau^(-2 p_1)); compactness and trivial-radical hypotheses of the
wall-iteration results; the charged centre; the Kerr ring. The doubling theorem is elementary (Hadamard's lemma
plus Jacobi's formula). Its value is bookkeeping: the note becomes a theorem, and far-side conclusions are
separated from physical-side ones. Transport-absent.

### Overlap with TB (read at midpoint and again before filing)
TB filed `synthesis.order-of-the-central-wall-in-the-killing-profile-charge-makes-it-second-order` (static
family with charge, Kerr-Schild gauge, Killing frame). One instance in common: tameness of the neutral massive
centre for every Lambda (TB clause (ii)(a) on the Killing frame; my clause (3c) on the stored module W in the
Painleve-Gullstrand gauge). Not duplicated: charge, empty centre under the forcing protocol, failure of (T3)
are TB's; doubling, general-beta identity, regular-centre caveat for the fixed module, completion on the
double are mine. The two regular-centre statements are consistent: under TB's forcing protocol (radial weight
chosen so the radial entry has a finite nonzero limit) an empty centre has no wall; in the fixed module W
(radial weight 1/2 whatever the field) the determinant is -r anyway. The overlap is recorded in my entity's
extraction note. Merge decision is the orchestrator's or the maintainer's.

### Case table: is tameness a theorem for the degenerations the store uses?

| degeneration | locus, module | corank / order | tame? | status |
|---|---|---|---|---|
| Schwarzschild centre | E (r = 0), W = (sqrt(r) dr, dt_PG, mu) | 1 / first in r | boundary-tame; two-sided tame on the double | STORED (sheaf.schwarzschild-degeneration-boundary-tame); double PROVED here |
| Schwarzschild-de Sitter, anti-de Sitter centre | same | 1 / first in r | same wall data as Schwarzschild | PROVED here (3c); also TB (ii)(a) on the Killing frame |
| any PG field with smooth mass function, M(0) > 0 | same | 1 / first | yes | PROVED here |
| Kasner-type strict diagonal data, variable exponents | tau = 0, module with weights (0,0,p_2,p_3) | 1 / first in rho = tau^(-2p_1) | boundary-tame in the variable-order algebra | STORED (sheaf.variable-weight-boundary-tameness-completion-forced); (X) in rho only for constant coefficients, so the double is NOT claimed in general |
| Taub edge of the Kasner wall | Z in E | 0 | no wall there | STORED (sheaf.edge-wall) |
| radiation-type origin (conformal bracket), models G_{a,b} | t = 0, cosmic time | 1 / first exactly for (1,0), (0,1); w = 1/3 | tame exactly there | STORED (synthesis.radical-normal-tame-wall-...) |
| Kasner fields in cosmic time, Milne and isotropic points | t = 0 | not tame | used only to say so | STORED (synthesis.kasner-field-is-weyl-flat-only-...(iv)) |
| Lambda line | Lambda = 0, bundle I_Lambda^perp | 1 / first (speed -1/3) | tame | STORED (odd-extensions.line-tame-wall) |
| shadow walls of a tame wall | far side | 1 / first | tame for good couplings, compact wall | STORED (sheaf.tame-wall-induction) |
| lens-space and projective model walls | Sigma x R | 1 / first | tame by construction | STORED (existence clauses of the rung-count results); no gravitational field |
| horizon loci (Schwarzschild, SdS black-hole and cosmological, inner horizon of a charged hole within the gauge's range) | beta^2 = 1 | 0 | not a degeneration of the cometric | PROVED here (3a): det = -r != 0; no dependant is applied there |
| de Sitter centre / flat centre in W | r = 0 | 1 / first, radical the frame covector | "tame" as an artefact of the fixed weight | PROVED here (3d); no dependant applied |
| charged centre | r = 0 | 1 / second | (T3) fails on the Killing profile | TB's entity; no dependant applied (scan: no tame-wall result cites a charged field) |
| Cauchy horizons (weak null) | - | 0 for the cometric | not a wall; treated by tractor transport | ARGUED from stored records (op.cauchy-horizon-transport); no dependant applied |
| Kerr ring | exceptional set of the double cover | unweighted cometric: a pole, not a radical (stored sentence). In the corank-one profile (TB's Kerr entity): two boundary-tame annuli, corank two on the faces | tame on the annuli (doubling clause (2) applies there, bridge L7); not on the faces | TB's entity `synthesis.kerr-ring-in-the-corank-one-profile-two-tame-annuli-joined-at-corank-two-faces` (amended in the fix round, collision C5(d)); no stored tame-wall theorem is applied at the ring |

### Table of the 22 direct dependants (each has an `assumes` edge to sheaf.tameness)

"Needs" is from the stored consumer audit (synthesis.tameness-splits-regularity-and-order, technical level)
and from reading each statement; "applied to" lists where its conclusion is asserted of a named degeneration
(second-level dependants in brackets). Cone = future cone on stored edges.

| # | dependant | cone | needs of tameness | applied to | covered by an instance theorem? |
|---|---|---|---|---|---|
| 1 | sheaf.degeneration-sheaf | 312 | (T1), (T2) only | Schwarzschild E (sheaf.wall-fibre-black-hole); Kasner-type data via sheaf.wall-gram; Lambda line (odd-extensions.imported-frozen-point-degenerate-algebras); general (sheaf.localised-transport) | yes: Schwarzschild stored + double; Kasner stored; Lambda line stored |
| 2 | sheaf.one-sided-completion | 285 | (T1), (T2), trivial radical line; not (T3) | Schwarzschild E (sheaf.one-sided-completion-singularity proves it directly on W; singularity.type-n-only-type-n; singularity.matching-steps-4b-4c-join-equation; one-relation.spacetime-manifold-vacuum-lines); general (sheaf.infinite-wall-sequence) | yes for Schwarzschild; with Lambda by clause (3c) |
| 3 | sheaf.metrics-residue-square-root-twist | 211 | (T3) | Schwarzschild E (sheaf.residue-square-root-twist-black-hole, "applied one-sidedly per the remark") | yes: residue recomputed for the whole class in clause (3b); the remark is replaced by clause (2) |
| 4 | dark-energy.imported-walls-sphere-theorem | 192 | restatement of 1-3 plus the sphere theorem (which needs Indifference, not tameness) | generic walls (dark-energy.gravity-pre-metric-forces-degenerate-exactly; dark-energy.frozen-point-makes-stelle-west-vector, locators only); horizon modes (dark-energy.lift-inherits-no-go-steps-itemised uses the sphere clause only: tameness idle); Kasner (synthesis.kasner-field-is-weyl-flat-only-..., to say NOT tame) | no named wall is asserted tame through it; conditional statements |
| 5 | sheaf.tame-wall-induction | 104 | compact wall, finite order | general only (sheaf.infinite-wall-sequence) | not applied to a named physical wall (E = R x S^2 is not compact) |
| 6 | sheaf.exceptional-algebra-deformation-normal-cone | 81 | (T3) | Schwarzschild E (sheaf.exceptional-algebra-black-hole -> sheaf.weights-are-forced-are-kasner-exponents -> Kasner, SdS, mode counts) | yes: rescaled limit in clause (3b), with Lambda in (3c) |
| 7 | sheaf.conservation-degeneracy-absolute-form | 27 | two nonempty sides, signature change; not (T3) | general; Lambda line (odd-extensions: the excluded case) | a boundary wall has no far side: applies on a double only (clause (4) shows the instance) |
| 8 | synthesis.wall-class-one-rung-obstruction | 13 | compact separating wall, collar; (T3) unused | model walls | hypothesis of a classification; walls constructed there |
| 9 | synthesis.twisted-wall-induction-conserves-dying-line-class | 9 | as 5, twisted | model walls | same |
| 10 | synthesis.wall-rung-count-is-height-of-dying-line-class | 8 | as 8 | model walls on Sigma x R | same |
| 11 | tower.wall-package | 8 | restatement of 2, 5, 7 | general | - |
| 12 | tower.answers-iteration-question | 7 | restatement | readings in five results (synthesis.s-wave-array-is-a-boundary-mode-set, scrambling.no-attic-route, one-relation.imported-completion-ladder, two tower results): "one ascent completes on the physical closure; further rungs on shadow walls" | physical-closure half: yes at Schwarzschild (stored). Shadow-wall half: at Schwarzschild it is a statement about a double (clause (4)), not about the field: wording decision below |
| 13 | synthesis.lens-space-wall-rung-count-sees-the-integral-twist | 5 | as 8 | L(4,1) model wall | constructed |
| 14 | synthesis.radical-normal-tame-wall-... | 5 | definition only (it proves which models are tame) | radiation-type origin (synthesis.trace-anomaly-..., synthesis.wall-conjugation-invariance-...) | yes, its own clause (iv) |
| 15 | odd-extensions.imported-tame-walls-exceptional-algebra-residue | 3 | restatement | Lambda line (odd-extensions.line-tame-wall, proved) | yes |
| 16 | synthesis.lens-space-walls-need-more-rungs-than-the-mod-two-height | 3 | as 8 | lens model walls | constructed |
| 17 | synthesis.two-rungs-need-the-doubled-dying-line-stably-trivial | 3 | as 8 | lens model walls | constructed |
| 18 | synthesis.three-rungs-do-not-complete-the-quarter-turn-lens-walls-on-any-side | 2 | as 8 | lens model walls | constructed |
| 19 | synthesis.definite-side-rung-count-on-the-quarter-turn-lens-wall-of-dimension-five | 1 | as 8 | L^5(4) | constructed |
| 20 | synthesis.definite-side-rung-count-on-every-quarter-turn-lens-wall-is-the-level | 0 | as 8 | L^(2n+1)(4) | constructed |
| 21 | dark-energy.sheaf-papers-wall-soldering-variables | 0 | (T3) (residue) | a tame wall of a gravitational field, generic | conditional; instances are rows 1-3 |
| 22 | sheaf.tame-walls-are-two-sided | 0 | signature change only | general | - |

Reading of the table (ARGUED): the postulate status of sheaf.tameness overstates what the store assumes.
No stored result asserts that a physical gravitational field is tame without an instance theorem: every
named application is to Schwarzschild's centre (stored theorem, plus the bridge note), the Kasner-type
boundary data (stored theorem), the Lambda line (stored), the radiation-type origin (stored), or a model wall
built in the same result. The 315 entities of the cone inherit "holds given tameness" from a DEFINITION.
The two real gaps were the bridge note (now clause (2)) and the fields with Lambda (now clause (3c), and TB's
(ii)(a)).

### Kill condition T1 (a dependant used on a degeneration that is provably not tame)
NOT FIRED on my reading of the 22 direct and 27 second-level dependants (list in work/TA/lvl2.json) and a
keyword scan of the whole cone (charged, Cauchy, Kerr, de Sitter, Taub fields: no tame-wall theorem is cited
for them; work/TA scan). Three places come close and are flagged, none a failure:
(a) tower.answers-iteration-question and its five users place "the rungs beyond the first on shadow walls
    outside the physical region". At Schwarzschild the wall E = R x S^2 is not compact and has no far side;
    the stored completion there forms no shadow wall on the physical side. On a double a first-order shadow
    wall does appear (clause (4)), at a position that depends on the extension and the bump. The users only
    need "nothing on the physical closure demands a second rung", which is stored. Wording, not logic.
(b) The first-order clause at Schwarzschild is first order in r, second order in the stored smooth coordinate
    u = sqrt(r); the store says so (its conventions read (T3) in the r-conormal). Clause (3b) repeats it.
(c) Boundary-tameness of the fixed module W holds for flat space (clause (3d)); what certifies the
    Schwarzschild wall as physical is n_0 != 0 together with the stored uniqueness of W in the rain-bounded
    class, not the determinant.

## Unexpected links
- (Fix round, bridge L8: the next item is corrected.) The edge of (H_E) is the edge point u = 0 of the
  horizon's generators, not the exceptional set E at r = 0, and by clause (3a) the horizon is corank zero; no
  filed H result uses wall data at E. What survives: the wall data at E do not see Lambda or a smooth mass
  function, while the horizon's surface gravity does, so no datum of the wall fixes the weights in units of
  kappa (ARGUED, supports HB's fired H2).
- T and H (edge and collar), AS FIRST WRITTEN, superseded by the item above: the residue lim r G^{-1} = -k (x) k and the rescaled frame (rho, dr + beta dt)
  hold for every member of the Painleve-Gullstrand class with the same n_0, so any edge statement of cluster H
  that uses only the wall data at E (radical, induced form, delta, residue) is insensitive to Lambda and to a
  smooth mass function. For collapse holes with a time-dependent mass function M(t, r) smooth and positive at
  r = 0 the same clause applies (n may depend on t and the angles). COMPUTED for the Gram; nothing is claimed
  about states.
- dr + beta dt is the unit radial covector of the rain frame (G = -1 on it for every beta): the "exceptional
  rescaling" k/sqrt(r) of the sheaf paper is, on this class, the passage from the weighted frame back to the
  rain frame. ARGUED reading of clause (3b).
- The far-side shadow wall on the double sits where the ambient signature goes (2,4) -> (3,3): the stored
  conservation-of-degeneracy theorem made visible in one affine function. COMPUTED.

## Proposed text for the open-problem record
No op.* record names tameness (the splitting result carries `extraction.open_problem: pr.tameness`, which is
not in store/open_problems.yaml). If a record is wanted, proposed text:

"pr.tameness (premise target). Known: tameness is a definition; (T1)-(T3) hold exactly when det G has a
regular zero set (synthesis.tameness-splits-regularity-and-order), and which consumers use (T3) is audited
there. Instances proved: the Schwarzschild centre in the weighted module, with a cosmological constant of
either sign and for every Painleve-Gullstrand field with a smooth positive mass function
(sheaf.schwarzschild-degeneration-boundary-tame; synthesis.boundary-tame-degenerations-double-to-tame-walls-
and-the-painleve-gullstrand-class, clause (3)); Kasner-type strict diagonal data
(sheaf.variable-weight-boundary-tameness-completion-forced); the Lambda line (odd-extensions.line-tame-wall);
the radiation-type origin (synthesis.radical-normal-tame-wall-...). A boundary-tame degeneration with a
smoothly extendable Gram is the physical side of a two-sided tame wall (clause (2) of the doubling result), so
the tame-wall theorems apply as stated and their physical-side conclusions do not depend on the extension.
Not tame, and not used as tame: the charged centre on the Killing profile (second order), transverse
corank-two points, Kasner fields in cosmic time away from the two tame models, the faces of the Kerr ring's
corank-one profile (corank two; the open annuli are boundary-tame, per the Kerr-ring result of this run;
amended in the fix round, C5(d)). The charged centre is second order counted in the background radius r and
first order counted in the dying entry itself (referee RT on TB's entity): the record needs the convention
for the counting function (Leon's decision DT scopes neutral centres in, the charged centre counted in r and
the Kerr ring faces out). Open: hypothesis (X) for variable-weight boundary data with non-constant coefficients (a smooth
structure in which tau^(-2 p_1) is a coordinate and the coefficients are smooth), or a proof that the
fibrewise results suffice there; the wall-iteration results on non-compact walls; whether a selection
principle like the rain-bounded class exists at a charged centre."

## What would make the target premise a theorem (the maintainer's change, exactly)
The premise cannot become "a theorem" because it is a definition; what can change is that nothing rests on
it as a premise. Exactly:
1. Re-kind `sheaf.tameness` from `kind: claim, status: postulate` to an object
   (`obj.sheaf.tame-corank-one-degeneration`, status defined), tombstone the old id with `replaced_by`.
2. In the 22 direct dependants (table above) move `sheaf.tameness` from `derivations[].assumes` to `about`
   (the statement already says "let (M, G) be a tame corank-one degeneration"). For row 14
   (synthesis.radical-normal-tame-wall-...) the edge is definitional already, by its own note.
3. Accept the doubling entity, and in `note.sheaf.boundary-tameness-stated` replace the itemised adaptations by
   a citation of its clause (2); fill the note's pending technical level.
4. In the Schwarzschild instance results that pass through the note (sheaf.wall-fibre-black-hole,
   sheaf.exceptional-algebra-black-hole, sheaf.residue-square-root-twist-black-hole,
   sheaf.one-sided-completion-singularity) add the doubling entity to `uses` only if their statements are to
   hold for the fields with Lambda; otherwise leave them.
After 1 and 2 the future cone of the postulate is empty and every application holds given an instance theorem.
If Leon prefers to keep tameness as a postulate (a standing hypothesis of T04), nothing in the store breaks;
the 315 "holds given" entries then keep recording a definition.

## Decisions for Leon
1. Re-kind sheaf.tameness to a definition (steps 1-2 above)? Recommendation: yes. It is the largest single
   reduction of "holds given" in the store (315 entities) and loses nothing: every use is hypothetical or has
   an instance theorem.
2. Accept the doubling entity; have the boundary-tameness note cite it. Recommendation: yes.
3. One instance (neutral massive centre with Lambda) is in both TA's and TB's entities, on different frames
   and gauges. Keep both (they are related by the stored frame transition), or strike clause (3c)'s Lambda
   sentence here and cite TB's. Recommendation: keep both, cross-cited after acceptance.
4. Wording of tower.answers-iteration-question clause (1) and its users at Schwarzschild: say "on a two-sided
   extension the degeneration relocates to a shadow wall; on the physical closure nothing demands a second
   rung" (the shadow wall is not a datum of the field). Recommendation: a wording fix in the maintainer pass.
5. Seeley's extension theorem (hypothesis (X) in general) is cited from memory as prior art and not used.
   Import as a Fact only if the general doubling without (X) is wanted. Recommendation: do not import.
6. Hypothesis (X) for the variable-weight Kasner data is open (see proposed record). Recommendation: add as
   an attack item to op.generic-weighted-limit or a new record.
7. Should the stored module W carry, in its definition, the remark that det G = -r on it for every field
   (clause (3d)), so that boundary-tameness is never read as evidence of a singular field? Recommendation: a
   one-line note on obj.sheaf.weighted-coframe-module.
