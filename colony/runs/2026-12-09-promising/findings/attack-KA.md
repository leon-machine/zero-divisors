# attack-KA (cluster K, constructive): the one-loop non-abelian step

Targets: op.qft-non-abelian-gauge-fields, op.qft-loops-and-renormalisation. Run 2026-12-09-promising.
Status: routes, choice and kill conditions written BEFORE computing; results appended below as they land.

## Orientation (direct lookups, 9 December)
- (KF) v5 premises only the interacting charge with covariant lines and ghost loops inside loops for the series'
  content. Its text names the gap: "the non-abelian loops, where contracting the cubic vertex with its momentum
  leaves a term the abelian telescoping does not remove".
- Stored: the first-order coupling L_1 = -f((A^b.grad)A^a).A^c + f(grad cb^a . A^b)c^c + j_a.A^a and its cubic
  vertex V(u,w) (synthesis.yang-mills-with-dirac-fermions-...-tree-level v1, proved); the quartic coefficient mu = 1;
  ghosts odd (ghost-quanta entity); the gauge algebra as twelve bivectors of Cl(9,0) with kappa = -<T_a T_b>_0
  (field-level BRST entity v3); Hurth 1995 imported for loops.
- Stored one-loop non-abelian numbers: synthesis.one-loop-running-coefficients-from-spacetime-algebra-spin-traces v3
  gets b = -11/3 C_2 + 4/3 T per Dirac field from the BACKGROUND Feynman gauge by the imported heat-kernel
  coefficient (gauge vector -10/3, ghosts -1/3). No stored result computes a non-abelian self-energy in the
  ordinary covariant gauge, and none states a Slavnov-Taylor identity (grep "slavnov": only (KF)'s text and notes).
- Earlier runs: 2026-12-04 KA/KB settled the abelian line (dressing, shift) and the tree level. Not redone.

## Routes
R1 (the record's own; chosen). Integrand-level algebra in Cl(1,3) at gauge parameter one. (a) Line identity:
   the cubic vertex contracted with its own momentum equals the difference of the inverse lines of the other two legs
   minus the longitudinal defect (q.b)(q.c) - (p.b)(p.c); the defect is the product of the ghost vertices (the
   one-loop Slavnov-Taylor mechanism). (b) Contract the summed self-energy integrand (gluon loop, quartic term, ghost
   loop, Dirac loop) with the external momentum: target = single-line (one-denominator) terms that are shift
   differences or odd, i.e. zero for every integration invariant under shifts and the reflection l -> -l (hypothesis
   (Sh), the one the stored abelian closed-loop result uses), with the gluon part alone leaving exactly minus the
   ghost part. (c) Logarithmic coefficients by exact angular averages of the degree -4 part: target gluon loop
   (19/12, -11/6) C_A, ghost (1/12, 1/6) C_A, Dirac -(4/3) T per field, total (5/3 C_A - 4/3 T)(Q(k) g - kk).
   Delivers exact rational statements, checkable with GA.py. Needs: shift-invariant integration for (b); the
   standard loop rules (sum over Wick contractions of L_1, L_2, odd ghosts: minus sign on the ghost loop) as a
   named hypothesis. Fails if (b) leaves a two-denominator term (then covariance of the integration is also needed).
R2 (another subject: the stored background-gauge determinants). The background-field identity makes the two-point
   function alone give the running; compare the ordinary-gauge 5/3 with the background 10/3 + 1/3 = 11/3 and locate
   the difference 2 C_A in the ghost sector (Z~_1/Z~_3). Delivers the reconciliation with the stored number; needs
   the ghost self-energy and ghost vertex logs (two more small computations).
R3 (own, abstract). Derive the two-point Slavnov-Taylor identity from s-invariance of the stored density
   (field-level BRST v3) by the Zinn-Justin equation at one loop. Delivers the identity for all gauge parameters,
   but needs a regularisation keeping s and the functional formalism, neither stored; it would be an argument, not
   an exact computation. Rejected as the main route; cited as the reading.
Choice: R1 for clauses (1), (2); R2 for clause (3) if time allows. Reason: R1 is finite algebra at rational momenta,
the same evidential standard as the stored abelian results, and it decides exactly what the ghost loop does.

## Kill conditions (pre-registered, before computing)
- K1 (run): transversality or the identity needs a ghost state or a gauge-fixing datum the store does not carry.
  Concretely fires if the ghost coupling needed to cancel the defect is not the stored f(grad cb . A)c with the
  stored relative sign, or the loop sign of the ghost is not the stored oddness.
- KA-a: after adding the ghost loop, the contracted integrand keeps a two-denominator term that is not a shift
  difference (then (Sh) is not enough; say what is).
- KA-b: the degree -4 angular averages are not (19/12, -11/6), (1/12, 1/6), -4/3 in units of C_A, C_A, T; in
  particular if the total is not transverse or the gluon part alone IS transverse.
- KA-c: C_A/T from the stored bivector realisation is not 4 (su(2)) and 6 (su(3)), or the u(1) has a nonzero adjoint
  coefficient.
- KA-d (clause 3): the ordinary-gauge combination Z~_1/(Z~_3 Z_3^(1/2)) does not reproduce the stored -11/3 C_A +
  4/3 T. Signs of the ghost-vertex diagrams are fixed from the stored L_1 BEFORE comparing; no sign is adjusted to
  match (the risk named in BRIEF: fitting the number being predicted).
- KA-e (clause 2, registered before the three-point computation): with G2 = -5/3 C_A (gluon two-point log, already
  derived by hand: gluon loop + quartic term + ghost), Gh2 = -1/2 C_A (ghost two-point), GhV = +1/2 C_A (ghost
  vertex, two diagrams 1/8 + 3/8; signs taken from the stored L_1, derived by hand before any comparison), the
  one-loop Slavnov-Taylor relation of the logarithms, V3 - G2 = GhV - Gh2 (universality of the coupling), predicts
  the three-gauge-quantum vertex log V3 = -2/3 C_A. The mechanical second-variation computation (gluon triangle,
  three quartic-cubic terms, ghost triangle) must give exactly -2/3 C_A times the tree vertex, or the identity (or
  my rules) fails. Hand results so far (argued, to be checked exactly): the contracted two-point integrand is
  a sum of terms odd under l -> -l-k, shift differences and odd terms; KA-a does not fire (the one two-line term,
  K2(2l+k).b/(4 L2 Q2), is odd under the swap of the two lines).

## Results (9 December)
Filed (one derived entity, no import):
synthesis.one-loop-gauge-field-self-energy-at-gauge-parameter-one-ghost-loop-and-slavnov-taylor-logarithms v1,
status proved, a theorem about the expressions the covariant loop rules define (Hypothesis (R), named in the
statement; no assumes edge; (KF) not in the past cone). Pins: field-level BRST @3, Yang-Mills tree @1, ghost quanta
@2, gauge-change @1, imported one-loop integrals @3. Gates (lock 0): tp.lint 0 errors 0 warnings; tp.checkone 5/5;
tp.mutants ok on all five (survivors are perturbed instance data on which the identities still hold; no W413);
check4 exit 0, "0 error(s), 0 other finding(s); check result: pass". Checks run in about 6 s.

Clauses and labels
- (i) proved: V with a leg contracted with its own momentum = (Q(q) - Q(p)) b.c + (p.b)(p.c) - (q.b)(q.c): the
  abelian difference of inverse lines plus a defect that is a difference of products of ghost-vertex factors.
- (ii) proved (hand derivation in the proof, exact instances in Cl(1,3)): with pi = gauge loop + quartic term +
  rho * ghost loop (units g^2 C), k.pi(l) = h(l+k) - h(l) + w(l) - w(-l-k) + (rho - 1) ((l+k).k)(l.b)/(Q Q'),
  h = (2 l.b - 5/4 k.b)/Q(l), w = Q(k)(2l+k).b/(8 Q Q'). Null under (Sh) (translations and reflection) exactly at
  rho = 1; the Dirac loop (vector current, one mass) is a shift difference by the stored line identity.
- (iii) proved, averages computed exactly (24 roots of D4, a design of strength five; series in the external
  momentum): gauge loop with quartic term (-19/12, +11/6), ghost (-1/12, -1/6), sum -5/3 (Q(k) u.w - (k.u)(k.w)),
  Dirac +4/3 per unit index; at C = 0 the stored e^2/(12 pi^2).
- (iv) proved, averages computed exactly (su(2) of the stored bivectors, one configuration; uniqueness of the
  antisymmetric form and the colour reduction proved in the text): three quanta 13/8 - 9/4 - 1/24 = -2/3 C, Dirac
  triangle +4/3 T; ghost two-point -1/2 C; ghost vertex 1/8 + 3/8 = 1/2 C. Slavnov-Taylor relation of the logs:
  V3 - G2 = GhV - Gh2 = C (Z_1/Z_3 = Z~_1/Z~_3), zero on both sides in the abelian case.
- (v) computed, the reading as the running coupling argued: b = -11/3 C + 4/3 T by either vertex; the stored
  background-gauge weights (-10/3 - 1/3, 4/3). The two-point function alone gives -5/3; the other -2C is the
  ghost sector.
- (vi) computed: stored bivectors have C = 2, 3, 0 with T = 1/2 for the doublet and the triplet (h = 4 kappa on the
  weak block, 8 kappa on the colour block); cubic trace identity on all twelve generators.

Kill conditions: K1 (run) did NOT fire: the ghost datum needed is exactly the stored coupling f(grad cb . A)c and
the stored oddness (the sign of the loop); nothing new about ghosts is needed. What IS needed and not stored is
(R), the one-loop rules themselves (the premised part of (K4)), and (Sh). KA-a, KA-b, KA-c, KA-d, KA-e did not fire.
Candour on two bookkeeping errors, both found from a mismatch and corrected from the rules, not by tuning: (1) the
quartic-cubic term first lacked the overall 1/2 of (1/2) Tr ln K (read -9/2; total -35/12 against the registered
-2/3); (2) the Dirac triangle first had its line momenta in the wrong cyclic order (read -1/3 at index 1/2 against
+2/3). After the fixes the per-diagram values are the textbook ones (cited from memory). A referee should recheck
both factors independently; the ghost-vertex signs were derived by hand before any comparison and were not changed.

Decision on "which stored results need which identity" (clause Reading of the entity):
- abelian line identity (stored): every closed Dirac loop with gauge quanta attached, non-abelian too.
- background-gauge identity (gauge invariance of the background functional; not stored as a result, standard): the
  running coefficients, the gauge terms of the rung-field quartics, the gauge parts of the slot-module
  coefficients, the Krein quartet of the induced coefficient. These are determinants or zero-point sums with the
  ghost count 4 - 2; none needs the Slavnov-Taylor relation. (Read from their statements; their proofs were not
  re-derived here.)
- Slavnov-Taylor relation ((i), (ii), (iv) here): what the ORDINARY covariant gauge of (K4) and of the Hurth import
  needs. No stored number depended on it before this entity; it is the consistency of (R) that (KF) premises.

KB's attack (read midway and at the end; attack-KB.md R3), all four points accepted and written into the entity:
vector-current Dirac loop with one mass only (for the stored chiral content: 2/3 per Weyl field with its own index,
non-transverse with non-commuting masses, KB's entity); (Sh) named in the one-liner, with the remark that no
four-dimensional cut-off has it on the one-line terms and that the stored scheme realising it is dimensional
continuation, where chiral loops need the stored finite counterterms; unbroken directions only (massive vectors in
the 't Hooft-Feynman gauge need the Goldstone functions); su(3) by the colour algebra. KB filed
synthesis.chiral-couplings-at-first-order-...; no overlap.
No bridge-hunter lead reached me.

Not done: gauge parameter other than one (the two-point log is (13/6 - xi/2) C there, from memory, not computed);
the Dirac line's self-energy and vertex (Z_1F/Z_2 leg of the relation); mass terms; finite parts; chiral and
scalar matter; two loops. No import was needed or made.

## Unexpected links
- The defect of the cubic vertex is literally a difference of products of two stored ghost-vertex factors, and the
  ghost loop integrand at u = k is the same expression as the missing term: the tree-level closure of the stored
  ghost-quanta result (iv) (norm overcount 2 phi(alpha)^2) and the one-loop transversality are one mechanism.
- The stored background-gauge split -10/3 - 1/3 and the ordinary-gauge split -5/3 - 2 (two-point; ghost vertex and
  ghost two-point) are two decompositions of the same -11/3; the difference is exactly where the Slavnov-Taylor
  relation is needed.
- The D4 roots as an exact design make every one-loop logarithm of the store a finite rational sum: usable for the
  scalar-matter and 't Hooft-gauge logs (the rung-field quartics) as checks without Feynman parameters.
- At C = 0 clause (iii) reproduces the stored e^2/(12 pi^2), with no regulator field (a third route beside the
  Pauli-Villars and extension routes).

## Proposed text for the open-problem record
op.qft-non-abelian-gauge-fields, known, append: "(9 December 2026, one loop in the ordinary covariant gauge.) For
the one-loop expressions that the covariant rules define at gauge parameter one (a named hypothesis), the
gauge-field two-point integrand contracted with its momentum is a shift difference plus a term odd under the
exchange of the two lines exactly when the ghost loop has the stored coupling and sign; its logarithm is
$-\tfrac53C + \tfrac43T$ times the transverse form; the three-quantum, ghost two-point and ghost-vertex logarithms
are $-\tfrac23C + \tfrac43T$, $-\tfrac12C$, $\tfrac12C$, so the Slavnov-Taylor relation of the logarithms holds and
the running coefficient $-\tfrac{11}{3}C + \tfrac43T$ of the background-gauge result is recovered
(\claimref{synthesis.one-loop-gauge-field-self-energy-at-gauge-parameter-one-ghost-loop-and-slavnov-taylor-logarithms}).
Vector-coupled Dirac matter of one mass and unbroken directions only; the loop rules stay premised."
attack, add an item: "The remaining legs at one loop: the Dirac line's self-energy and vertex with a gauge quantum
($Z_{1F}/Z_{2}$), a general gauge parameter, and the massive vectors with their Goldstone functions in the
't Hooft-Feynman gauge."
op.qft-loops-and-renormalisation, known, append one sentence: "The non-abelian one-loop two- and three-point
logarithms in the ordinary covariant gauge are computed exactly by averages on a design, with no regulator field
(same claim)."

## What the maintainer would change, exactly
1. (KF) v5, "What of (K4) is covered", item (1), last sentence "Not covered: ... the non-abelian loops, where
   contracting the cubic vertex with its momentum leaves a term the abelian telescoping does not remove": add "at
   one loop and gauge parameter one that term is cancelled by the ghost loop with the stored coupling and sign, and
   the Slavnov-Taylor relation of the logarithms holds (Theorem <this id>(ii), (iv)); this checks the rules and
   does not derive them". No change to what is premised.
2. synthesis.one-loop-running-coefficients-from-spacetime-algebra-spin-traces: add a sentence citing clause (v) as
   the ordinary-gauge route to the same weights (a pin is optional; this entity does not pin that one, to keep (KF)
   out of its cone).
3. Open-problem records: the texts above.

## Decisions for Leon
1. Accept the entity (proved, transport-absent, standard physics restated in the series' variables).
   Recommendation: accept after a referee rechecks the two bookkeeping factors named above.
2. Hypothesis (R) (the one-loop second-variation formula with the ghost determinant): keep as a named hypothesis
   (it is the premised part of (K4)), or import the standard one-loop formula as a Fact after a lookup.
   Recommendation: keep as named hypothesis; it is what (KF) asserts.
3. The background-gauge identity that the stored one-loop non-abelian numbers rely on is not stored as a result.
   Recommendation: store it (short: invariance of the background functional) or name it in those entities.
4. Literature cited from memory in the entity's note (Faddeev-Popov 1967, Slavnov 1972, Taylor 1971,
   Gross-Wilczek 1973, Politzer 1973, the textbook per-diagram values): look up or leave as prior art.
5. Next step if wanted: the Dirac line's leg (Z_1F/Z_2) and general gauge parameter, same method (about one
   more entity); and the same computation with the two doublets as scalar matter.
