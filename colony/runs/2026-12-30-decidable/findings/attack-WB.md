# attack-WB: cluster W, angle B (cross-pollinating and adversarial)

Run 2026-12-30-decidable. Problems: op.wall-class-invariant, op.eigenbundle-class-of-degenerations.
Status of this file: routes and kill conditions written BEFORE any script was run (section 0 to 3);
results are added below them as they come.

## 0. What was read
Open-problem records in full; store/objects/sheaf.tameness (v2); the rung-count chain
(synthesis.wall-rung-count-is-height-of-dying-line-class v3, synthesis.lens-space-wall-rung-count-sees-the-integral-twist,
synthesis.two-rungs-need-the-doubled-dying-line-stably-trivial, synthesis.three-rungs-do-not-complete-...,
synthesis.rung-count-on-sides-with-few-positive-directions-is-a-stable-invariant-of-the-dying-line (9 December),
synthesis.external-tensor-powers-of-a-dying-line-need-boundedly-many-rungs (22 December),
synthesis.imported-stolz-level-..., synthesis.cohomology-of-the-quarter-turn-lens-spaces-...),
synthesis.eigenbundle-class-of-a-corank-one-wall-is-the-dying-line, the codimension-three result, the
fixed-form completion theorem, synthesis.imported-stiefel-connectivity-and-grassmannian-classification,
synthesis.imported-chern-weil-and-chern-simons-forms.

Observation that sets the angle (read off the stored statements, no computation): the stored necessity clause
reads N(Gbar) + L + N = N(Gbar) + R^k, with N(Gbar) the negative eigenbundle of the form induced on the wall.
That bundle is a datum of the cometric G, not of the cross-section, the dying line or the signature. The success
clause of op.wall-class-invariant lists "the integral cohomology ring with x, the class a, and the side's
signature". If the count can depend on N(Gbar) beyond its rank, two walls with THE SAME cross-section, dying line
and signature can have different k, and the second exit is met with identical (not merely isomorphic) ring data.
Stiefel-Whitney classes cannot see this (N(Gbar) cancels from the Whitney formula); an unstable class can.

## 1. op.wall-class-invariant, second exit: routes
R1 (the problem's own). Two different cross-sections with isomorphic integral rings, x, a: lens spaces against
   fake or twisted ones, products, connected sums. Delivers a pair in the intended sense. Needs an exact count
   on both, which the store has only on definite sides (level) and on sides with p <= 4 of L^5(4), L^7(4).
   Fails if every pair is separated by a (the 9 November search found none) or if no count is exact.
R2 (from another subject: the eigenbundle problem of this cluster). Same cross-section, dying line and
   signature, two cometrics whose induced forms have different negative eigenbundles N(Gbar). Candidate:
   cross-section L(4,1) x S^2, signature (4,2), N(Gbar) trivial against N(Gbar) = the positive eigenbundle of the
   position vector of R^3 on the least module of Cl(3,0) (the stored codimension-three bundle, one full turn).
   Expected: k = 2 against k = 3, the difference being the product of the Euler class of N(Gbar) with beta x.
   Needs: (i) both walls tame; (ii) a two-rung completion on the first (stored adjoint frame, stable range for
   the negative subbundles); (iii) no two-rung completion on the second: nu + 2L not isomorphic to nu + R^2,
   which is an unstable statement (the two are stably isomorphic) and needs the Euler class in degree four,
   not in the store beyond plane bundles (background (G)). Fails as listed under K1.
R3 (my own). Dimension four first: classify what the count can depend on for closed four-dimensional walls
   (H^4 is Z or Z_2, so 2-torsion products die), to decide whether a pair of type R2 can occur in dimension four
   and what is left for type R1 (twisted integral cohomology H^2(Sigma; Z^x) and its square).
Choice: R2, with R3 as the lowest-dimension statement. Reason: R2 needs one new non-isomorphism and otherwise
stored constructions; R1 needs exact counts the store does not have. R3 is argued only (classification of
bundles of rank three and four over four-complexes is not stored).

Kill conditions registered now (orchestrator's KW4 and mine):
KW4  every candidate pair has different ring data once the class a and the side are included.
K1a  wall B is not tame in the sense of sheaf.tameness (T1 to T3), or its N(Gbar) is not the bundle claimed.
K1b  the exact Gram computation of the two-rung wall form on wall A fails: not single valued under the quarter
     turn, wrong signature, restriction to T*M not G, negative frame not global, or the range inequality
     d <= m - r - 1 fails (d = 5, m = 10, r = 4).
K1c  in the product cell model e(nu) u e(2L) = 0 in H^4(L(4,1) x S^2; Z): then no lower bound and no pair.
K1d  an explicit two-rung completion exists on wall B (the pair collapses).
K1e  the Euler-class mechanism already occurs in dimension four (then the pair is not in the lowest dimension
     and the statement about dimension four is wrong).

## 2. op.eigenbundle-class-of-degenerations, two-sided against one-sided count: routes
R1 (the problem's own). Compare on the smallest stored wall: cylinder, torus, L(4,1).
R2 (from the rung-count subject). Run the stored sufficiency construction with the far form's negative bundle as
   the negative rung block: a one-sided completion exists iff a two-sided one exists whose far positive
   eigenbundle contains a copy of the dying line. Then find when that copy is automatic.
R3 (my own). Go the other way first: every one-sided completion extends to a two-sided one with the same number
   of rungs (deform the wall form's negative bundle to N(Gbar) + L + N_K).
Choice: R3 then R2. Kill conditions:
K2a  on an exact instance the deformation of R3 loses rank (the subbundle is not a subbundle at some parameter).
K2b  an explicit two-sided completion with fewer rungs than the stored one-sided count on a stored wall
     (a first-class result: the counts differ).
K2c  the equality range does not cover the stored walls with a determined count (then say which wall is open).

## 3. Attack on WA's lead: what is tested and how it could fail
A1  continuous against smooth. The Maurer-Cartan integral needs a differentiable clutching map; the stored
    completion theorem and the stored codimension-three proof are continuous. Closing the gap needs (i) uniform
    approximation of continuous maps of a sphere by smooth (polynomial) ones, (ii) that the integral of an exact
    form over a sphere vanishes. Test: does the store hold (i) and (ii)? Kill K3a: the store holds neither; then
    WA's clause is conditional on a named analytic fact.
A2  conventions. Stored m = 3 result: Cl(3,0), S = Cl(3,0) p, p = (1+e_3)/2, product <psi~ phi>_0, repair by e_4
    in Cl(4,0). Test in exact GA: the frame R(x) = (1 + x e_{m+1})/sqrt2 conjugates e_{m+1} to x and is orthogonal
    for the stored product. Kill K3b: it is not.
A3  the trace for m = 5 on both least modules, exactly, in Cl(5,0). Kill K3c: it vanishes, or has the same sign
    on the two modules (then "opposite classes" is wrong).
A4  which clock. Compare the pattern {0,4,6,7 vanish; 2,3 order at most two; 1 mod 4 opposite pair} with
    std-algebra.periodicity (the stored clock is the classification by p - q mod 8). Kill K3d: the pattern is not
    a function of the stored table.
A5  already stored? Search Maurer-Cartan, winding, degree, Chern-Simons, instanton. Kill K3e: it is stored
    (then WA must cite, not introduce).

## 4. Results (written after the computations; labels: proved / computed / argued / conjectured)

Scratch: work/WB/s1_walls.py (the two walls and their wall forms), work/WB/s4_wa.py (attack on WA).
Literature looked up in this session: Milnor and Stasheff, Characteristic Classes, Section 9 (Properties 9.2,
9.3, 9.5, 9.6, 9.7) and Theorem 12.5, from a scanned copy read through a machine summary; Hatcher, Algebraic
Topology, Theorem 3.15 (Kunneth with one factor of free cohomology), same way. Cited from memory, not looked up
to the statement: Dold and Whitney 1959 (classification of oriented bundles of rank three and four over a
four-complex; the paper's text was not reachable, only its title page and a later paper quoting it for closed
orientable four-manifolds), van der Blij's lemma (norm of a characteristic vector is the signature mod 8),
Donovan and Karoubi, Bott and Atiyah-Bott-Shapiro.

### 4.1 op.wall-class-invariant, second exit: MET, with identical ring data (route R2)
Filed: synthesis.rung-count-depends-on-the-negative-eigenbundle-of-the-wall-form (status proved, given the
imported Euler class, the imported Stiefel connectivity, the stored background (G) and the Kunneth formula).
- (proved) On M = L(4,1) x S^2 x R two cometrics G^A, G^B are tame with the same wall, the same radical line L
  (x != 0 = x^2), the same signatures (4,2) | (3,3), determinant t for both. They differ in N(Gbar): trivial
  for A; for B the positive eigenbundle nu of the position vector of R^3 on the least module of Cl(3,0).
- (proved, given the imported Euler class) General necessary condition for two rungs, one-sided or two-sided:
  e(N(Gbar)) u e(L+L) = 0 in H^{q+2}(Sigma; Z) when N(Gbar) is orientable.
- (proved, given Stiefel) Wall A: k = 2 (stored adjoint frame; comparison of negative subbundles, in range
  because k >= q: 5 <= 10 - 4 - 1).
- (proved, given the imports, (G), Kunneth) Wall B: k = 3. Three rungs: explicit wall form, 5 <= 12 - 5 - 1.
  No two rungs: e(nu) u e(L+L) = +-2 (y x h), the element of order two of H^4 = Z_4.
- (computed) all Gram statements at 7 rational rotors x 6 rational points of the sphere x 4 values of t; the
  group Z_4 and the residue 2 from the cell model, independently of Kunneth.
- (argued, sanity check not used) a section with zero set twice the generating circle of H_1(L(4,1)) = Z_4.
Consequence (proved): k is not a function of (cross-section, dying line, signature), hence not of the ring
data of the success clause. The datum to add is the isomorphism class of N(Gbar) (here its Euler class).
The obstruction is unstable: nu + L + L and nu + R^2 are isomorphic after one trivial line is added.
Kill conditions: KW4 NOT fired for this pair (ring data identical). K1a, K1b, K1c, K1d NOT fired.
K1e NOT fired, in the sense below.

Dimension four (route R3; ARGUED, not filed; classical inputs from memory):
- (proved given the Euler class and Poincare duality, written here only) On a closed wall of dimension four
  the class of the general condition vanishes for every orientable N(Gbar): for q = 2 it lies in
  H^4(Sigma; Z), which is Z or Z_2, it is 2-torsion and its reduction mod 2 is w_2(N(Gbar)) x^2 = 0; for q = 1
  an orientable line is trivial; for q >= 3 the degree exceeds four. So the mechanism of the pair starts in
  dimension five, which is also where the store's first indefinite-side failure of k = ht(x) sits.
- (argued, given Dold-Whitney from memory) On a closed ORIENTABLE four-dimensional wall the count does not
  depend on N(Gbar) at all, and: x = 0: k = 1; x != 0 = beta x: k = 2 on every side; x^2 = 0 != beta x: k = 3 on
  the definite side and k = 2 on every other side (R + 2L is trivial because a^2 is a torsion class in H^4 = Z;
  the class a plays no role in dimension four on orientable walls); x^3 != 0: k = 4 on every side;
  x^2 != 0 = x^3: k = 3 if some u in H^2(Sigma; Z^x) with reduction x^2 has u^2 = 0, else k = 4, on every side.
  The last case is the only one where the ring data of the success clause might not decide: the datum is the
  square on a coset of the TWISTED integral cohomology, which is not in the list. That form is unimodular of
  signature sigma(Sigma) (twisted Poincare duality, from memory), so an anisotropic coset needs a local
  obstruction at 2: u characteristic and sigma(Sigma) = 4 mod 8.
- (conjectured, unverified candidate; do not build on it) a free quotient of a K3 surface by a group of order
  four (an Enriques surface divided by a free antiholomorphic involution: signature -4, twisted form of
  rank 6 and signature -4, hence odd) would have k = 4 > ht(x) = 3 on every side if x^2 + w_2 is the
  reduction of a torsion twisted class. Not checked; no partner with the same ring data identified.
- Non-orientable four-dimensional walls: not analysed.
So for the task's alternative ("or a proof that the stored results exclude such a pair in the lowest dimension
where it could occur"): the stored results alone exclude nothing in dimension four (they give
ht(x) <= s(L) <= k <= max(s(L), p, 3)); with the classical classification the same-cross-section pair is
excluded on orientable four-dimensional walls (argued), and the lowest dimension in which a pair is exhibited
is five.

Also found on the way (argued; the special cases used are proved inside the two filed entities):
the general form of the criterion. With N' of rank k-1 and C of rank k:
 (N1) N(Gbar) + L + N' = N(Gbar) + R^k, (N2) P(Gbar) + L + C = P(Gbar) + L + R^k, (N3) L + N' + C = R^{2k}
are all necessary for a k-rung completion; (N1) and (N3) suffice when k >= q; (N2) and (N3) suffice when
k >= p. The stored criterion is the second with C trivial and 2k > d (which gives (N3) from stable triviality).
For two rungs on a four-dimensional wall, (N3) reads: beta x is a sum of two classes of square zero (argued,
through the two spin classes of a bundle of rank four; from memory).

### 4.2 op.eigenbundle-class-of-degenerations, two-sided against one-sided count: PARTLY SETTLED
Filed: synthesis.two-sided-rung-count-equals-the-one-sided-count-above-half-the-wall-dimension (status proved,
the equality above half the dimension given the imported Stiefel connectivity).
- (proved) k_2 <= k_1 always: a one-sided completion is the physical half of a two-sided one with the same
  number of rungs.
- (proved) k_1 is the least k for which a two-sided completion exists whose far form's positive eigenbundle
  contains a copy of the dying line.
- (proved given Stiefel) the mirrored stable criterion: for k >= q and 2k > d, a one-sided k-rung completion
  exists iff N(Gbar) + L + N = N(Gbar) + R^k for some N of rank k - 1.
- (proved) k_2 = k_1 when k_2 <= 2, when 2 k_2 > d (given Stiefel), when p = 1, when q = 0. Hence on every tame
  wall of dimension at most five.
- (computed) the passage through the wall on the stored L(4,1) wall form, explicitly; the three deformations on
  a sheared wall form; 25 stored walls with a determined count all fall under the equality cases.
- NOT decided: whether k_2 < k_1 occurs. It needs d >= 6, p >= 2, q >= 1, 3 <= k_2 <= d/2. Smallest stored wall
  where they could differ: L^9(4) on a side with p >= 2, q >= 1, and only if k_2 = 4 there.
Kill conditions: K2a NOT fired (ranks constant at every sampled parameter). K2b NOT fired (no example of
k_2 < k_1). K2c NOT fired (every stored wall with a determined count is covered).
On the two walls of 4.1 the two-sided counts are also 2 and 3.

### 4.3 Attack on WA's lead: it STANDS; four qualifications
WA filed synthesis.position-vector-eigenbundle-class-by-codimension-clock-and-pseudoscalar-trace. I read its
statement and proof and recomputed independently (work/WB/s4_wa.py).
A1 continuous against smooth (KW1, K3a). The store holds no approximation theorem and no Stokes theorem as
   entities (search: Weierstrass appears only inside three proofs; Stokes in one imported Fact). WA closes the
   gap inside the proof: mollification on a shell, straight-line homotopies between nearby smooth maps (which
   stay invertible), and the variation formula with the divergence theorem on a shell. I checked the three
   steps: the homotopy H of its clause (9b) is continuous with smooth ends, so (8b) applies; the estimate
   |(1-s)h_j + s h_{j+1} - H(., t_j)| < epsilon is right; the divergence argument (a field homogeneous of degree
   zero has divergence 1/|y| times the surface divergence, zero flux through both spheres) is right.
   Qualification 1: the proof uses two calculus facts that are not stored (differentiation under the integral
   sign, the divergence theorem); WA flags them in the proof text. K3a did not fire as a kill; it is a
   dependence to record.
A2 conventions (KW2, K3b): NOT fired. Stored m = 3 result: Cl(3,0), S = Cl(3,0)(1+e_3)/2, <psi~ phi>_0,
   repair by e_4 in Cl(4,0); WA uses the same. Computed: R e_4 R^{-1} = x and R~ R = 1 at four rational points.
A3 the trace (K3c): NOT fired. Computed in Cl(5,0) on both least modules: the antisymmetrised product of the
   three Maurer-Cartan values at u = e_1 is 6 e_1e_2e_3e_4, with trace +24 on the pole's eigenspace of the
   module with pseudoscalar +1 and -24 on the other: opposite classes, as claimed.
A4 which clock (K3d): NOT fired, with a distinction. The vanishing pattern is a function of the stored table
   (std-algebra.periodicity) read at the two adjacent positions m and m+1: least-module dimensions
   1,1,2,4,8,8,16,16,16,16,32,... (m = 0..), equal at m = 0,4,6,7 mod 8 and doubled at 1,2,3,5 (computed to
   m = 16). That is the stored clock, but it is not the reading "clock mismatch 2" used for walls, and it
   gives upper bounds only. Qualification 2: the lower bound has period FOUR (trace of the central
   pseudoscalar), and the clock does not give non-vanishing; for m = 2, 3 mod 8, m >= 10, non-vanishing on odd
   multiples of the least module is not proved (WA says so). So "the stored clock governs it" is established
   for the vanishing and the order bound, and for the full class only in the residues 0, 1, 4, 5, 6, 7.
A5 already stored? (K3e): partly. The integral is the winding number that clause (c) of the imported Fact
   synthesis.imported-chern-weil-and-chern-simons-forms mentions for gauge transformations, without proof.
   Qualification 3: the invariant is not new to the store as a notion; it is new as a proved statement, and WA
   proves the invariance without pinning the import. For m = 5 the clutching map on the pole's eigenspace is
   left (or right) multiplication by unit quaternions, so the integer (a - b) is an instanton number.
A6 (my own) dependence between the two cluster results. Qualification 4, a link and not a defect: the bundle
   WA's clause (6) reproduces at m = 3 is the bundle that separates the two walls of 4.1.
Not found: any error in WA's clauses (1) to (11). KW3 (contradiction with m = 3) NOT fired: the trace
invariant vanishes at m = 3, where the stored class has order two.

## Unexpected links
1. The two problems of cluster W meet: the eigenbundle of the position vector in codimension three (stored;
   one full turn) is the negative eigenbundle that changes a wall's rung count from 2 to 3. The rung count of
   a wall depends on an eigenbundle class of the wall FORM, which is what op.eigenbundle-class-of-degenerations
   studies, and not only on the dying line.
2. With WA's result: in codimension five the eigenbundle over S^4 is the charge-one bundle of the quaternions
   (the clutching map is u -> u e_1 acting as a unit quaternion); its Euler class generates H^4(S^4). As
   N(Gbar) on L(4,1) x S^4 it gives e u beta x != 0 in H^6, so a wall there has no two-rung completion; whether
   the partner wall with trivial N(Gbar) has one is outside the stable ranges (q = 4 > k) and was not decided.
3. The winding number of WA's clause (8) is the one the store imports for gauge transformations
   (synthesis.imported-chern-weil-and-chern-simons-forms, clause (c)) and uses for the anomalous weak process
   (synthesis.imported-lattice-crossover-and-freeze-out-of-the-anomalous-weak-process): the integer that
   classifies the degeneration of the position vector of R^5 is the integer that the weak vacuum's winding
   counts. Argued from the statements; nothing computed.
4. The class a with 2a = beta x of the success clause is exactly the choice of spin structure of R + 2L
   (a bundle of rank three with w_2 = 0 over a four-complex has a class in H^4 modulo squares of 2-torsion
   classes, and for R + 2L it is a^2): this explains "defined up to 2-torsion" (argued, from memory).

## Proposed text for the open-problem record

op.wall-class-invariant, `known`, to append:
"(30 December 2026.) The second exit of the success clause is met, with identical ring data. On
$L(4,1) \times S^{2}$ two tame walls with the same dying line and the same signature $(4,2)$ have rung counts
$2$ and $3$ (\claimref{synthesis.rung-count-depends-on-the-negative-eigenbundle-of-the-wall-form}; proved given
the Euler class, imported as \claimref{synthesis.imported-euler-class-of-oriented-vector-bundles}, the imported
connectivity of Stiefel manifolds, the stored cellular background and the K\"unneth formula). They differ in the
negative eigenbundle $N(\overline G)$ of the form induced on the wall, trivial on the first and the eigenbundle
of the position vector in codimension three on the second, and with two rungs a completion needs
$e(N(\overline G)) \cup e(\shL \oplus \shL) = 0$. So the rung count is not a function of the cross-section, the
dying line and the signature, and no function of the ring data computes it: the isomorphism class of
$N(\overline G)$ has to be added. The obstruction is not stable. Argued, not filed: on closed walls of dimension
four that class vanishes, and on closed orientable four-dimensional walls, given the classification of Dold and
Whitney (from memory), the count does not depend on $N(\overline G)$ and is decided by $x$, $\beta x$ and
definiteness except when $x^{2} \neq 0 = x^{3}$, where it is $3$ or $4$ according to whether the square on
the classes of $H^{2}(\Sig; \Z^{x})$ reducing to $x^{2}$ represents zero, a datum of the twisted cohomology.
The two-sided count equals the one-sided count on every wall of dimension at most five
(\claimref{synthesis.two-sided-rung-count-equals-the-one-sided-count-above-half-the-wall-dimension})."
`success`, proposed restatement: "The exact rung count of every tame wall of dimension at least four as a
function of the wall's data: the integral cohomology ring with $x$ and, where $x^{2} = 0$, a class $a$ with
$2a = \beta x$; the cohomology with coefficients twisted by $x$ with its products; the isomorphism class of
the negative eigenbundle of the form induced on the wall (or of the positive one), not only its rank; or a
pair of walls with isomorphic data in this enlarged sense and different $k$. The pair with the unenlarged
data is found (30 December 2026)."
`attack`, new item: "Decide dimension four: file the table for closed orientable walls (needs the
classification of Dold and Whitney as an imported Fact, which is Leon's decision), and decide the case
$x^{2} \neq 0 = x^{3}$ through the twisted square; non-orientable walls."

op.eigenbundle-class-of-degenerations, `known`, to append:
"(30 December 2026.) Two-sided against one-sided rungs
(\claimref{synthesis.two-sided-rung-count-equals-the-one-sided-count-above-half-the-wall-dimension}, proved):
the two-sided count is at most the one-sided count; the one-sided count is the least $k$ for which a two-sided
completion exists whose far form's positive eigenbundle contains a copy of the dying line; the two agree when
the two-sided count is at most $2$ or more than half the dimension of the wall, on sides with one positive
direction and on definite sides, hence on every wall of dimension at most five and on every stored wall with a
determined count. Not decided: whether they differ on some wall of dimension at least six (first stored
candidate $L^{9}(4)$). The eigenbundle of the wall form enters the rung count itself
(\claimref{synthesis.rung-count-depends-on-the-negative-eigenbundle-of-the-wall-form})."
`success`: replace "the two-sided number of rungs shown equal to the stored one-sided count or shown to differ"
by "the two-sided number of rungs shown equal to the one-sided count on walls of dimension at least six with
between three and half-the-dimension rungs, or shown to differ there (equal elsewhere, 30 December 2026)".

## What the maintainer would change, exactly
1. store/open_problems.yaml: the two `known` paragraphs, the `success` restatements and the new `attack` item
   above; add the three new ids to `entities` of op.wall-class-invariant (the pair, the import) and of
   op.eigenbundle-class-of-degenerations (the two-sided result, the pair).
2. synthesis.rung-count-on-sides-with-few-positive-directions-is-a-stable-invariant-of-the-dying-line: its
   title-level reading "the dividing datum is p against k" is right for its range; a note pointing to the
   mirrored criterion (k >= q, with N(Gbar) in the isomorphism) would prevent the reading that only the stable
   class of L matters outside the definite side. No change of statement needed.
3. synthesis.eigenbundle-class-of-a-corank-one-wall-is-the-dying-line: its sentence "the relation to the
   one-sided rung count is not decided" can point to the new result.
4. sheaf.wall-class (conjectured): its clause (a) speaks of a class of the wall; the pair shows that the price
   in rungs is not a function of that class and the signature. A sentence in its record, not a restatement.
5. Nothing of mine edits an existing store file; references.yaml was not touched (MilnorStasheff1974 and
   Hatcher2002 exist).

## Decisions for Leon
1. Import: synthesis.imported-euler-class-of-oriented-vector-bundles (Milnor and Stasheff, Section 9 and
   Theorem 12.5; looked up, through a machine summary of a scanned copy). Recommendation: accept; it is the
   one classical tool the pair needs and no derivation in the store's terms is short (the obstruction is a
   degree in H^4; I looked for a proof by lifting, as in the stored L(4,1) argument, and the sign lifts do not
   see it).
2. The Kunneth formula is used in the pair's proof as a stated, looked-up background (Hatcher, Theorem 3.15),
   not as an entity; the store has only the mod-2 form imported. Decide: leave as background, or import the
   integral form with a free factor as a Fact (recommendation: import, one Fact, so the pair pins it).
3. Restate the success clause of op.wall-class-invariant with the enlarged data (text above), and record the
   second exit as met for the data as written. Recommendation: yes.
4. Dold-Whitney as an imported Fact, to file the dimension-four table (the same kind of decision as the
   bundles-over-three-complexes item of 9 November). Recommendation: only if dimension four is wanted as a
   theorem; the paper itself was not reachable in this session, so it would have to be read first.
5. Whether the rung count should be redefined to remove the dependence (for instance the minimum over all
   cometrics with the given wall, line and signature). I recommend against: the dependence is the finding.
