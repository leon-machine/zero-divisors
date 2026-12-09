# Attack WB: op.wall-class-invariant (cluster W, angle B)

Status: DONE. One derived entity filed, all gates clean. No import created. (Routes and kill conditions below were written before any computation and are left as registered.)

## Orientation (direct lookups)
Read: the record op.wall-class-invariant; synthesis.wall-rung-count-is-height-of-dying-line-class (clause (1)
necessity, clause (2) sufficiency by a subbundle of a trivial bundle); synthesis.lens-space-wall-rung-count-sees-
the-integral-twist (L(4,1): the indefinite side completed with two rungs by joining a wall form to the standard
form in the stable range); synthesis.three-rungs-do-not-complete-...; the Stolz import and its use.
Observation from the L(4,1) proof: its indefinite-side construction is general. A wall form
h_0 = Gbar | (hyperbolic pair (theta, a)) | B negative | C positive on V_1 + L + R^{2k}, with R^{2k} = A + B + C,
A = L, has P(h_0) = P(Gbar) + L + C. If C is trivial of rank k and q + k > dim Sigma, P(h_0) and P(G | H_k) are
isomorphic and then homotopic as subbundles (Stiefel connectivity), so the forms join. So on a side with enough
negative directions the question "do k rungs suffice" is STABLE: is there B of rank k-1 with L + B stably trivial
(needs 2k > dim Sigma to pass from stable to actual splitting of R^{2k}). The definite side is the unstable
version (L + B = R^k on the nose, the level).

## Item 1: the indefinite windows on L^5(4) (4 or 5) and L^7(4) (4 to 6)
Routes.
R1 (the record's own): obstruction theory for a rank-three complement over the five-skeleton. Delivers a
   yes/no; needs homotopy groups of SO/SO(3) and the identification of the primary obstruction with w_4, none
   stored; fails as W2 if a secondary operation is needed.
R2 (from another subject, the K-ring / spinor side): take B = 3L. Then L + B = 4L, and the question is whether
   4L is stably trivial on L^5(4) and L^7(4). Complex K-theory (stored ring) gives 2(1 - chi^2) = 0 on L^5(4)
   only; on L^7(4) it is 2 s^3, not zero, so the real statement needs more.
R3 (own): an explicit isomorphism by Clifford multiplication. For a unit vector v of R^{2N}, left multiplication
   by v maps even spinors to odd spinors and is equivariant for the quarter turn acting by its rotor; twisting
   the rotor action by a right phase gives four flat bundles on each side. Reading the real characters, two
   twists should give 2L + R^6 = 4 eta = 6L + R^2 on L^5(4) and R^4 + 12L = 8 eta = R^8 + 8L on L^7(4), hence
   4L stably trivial on both. Needs only GA; exact check by traces in GA.py.
Choice: R3, then the general criterion as clause one of one entity. Reason: explicit, exact, no new import, and
it decides both walls at once on every side with q >= dim Sigma - 3.
Prediction registered before computing: k = 4 on indefinite sides with q >= 2 of the L^5(4) walls and with
q >= 4 of the L^7(4) walls (the physical types (1,5) and (1,7) included); lower bound from the stored
three-rung theorem (in dimension five given the spin class).
KILL CONDITION (R3): the exact traces of the twisted rotor action on the even and odd spinor spaces do not give
the multiplicities above (so that the two isomorphisms do not combine to cancel to 4L), or the join step needs
a connectivity beyond the stored Stiefel Fact. Then fall back to R1 and, if that needs an unstored secondary
operation, W2 fires.
W2 (run-level): the indefinite side needs a cohomology operation the store neither stores nor can import.

## Item 2: the flagged value 6 on the definite side of L^7(4)
Routes.
S1 adversarial: an explicit five-component map of S^7 odd under the quarter turn would refute it. Quadratic odd
   maps are real parts of five complex quadratic forms q_j on C^4; no common zero iff the image of
   CP^3 -> CP^4 misses RP^4. No float search allowed here; structured candidates only.
S2 independent obstruction: the sphere bundle S(5L) over L^7(4). Primary obstruction w_5 = 0. Secondary: Sq^2 of
   the fibre class. Tertiary: top cell, pi_6(S^4).
S3 read the source (Stolz 1989) or Crabb 1989 for how m = 4 mod 8 is settled.
Choice: S2 by a restriction argument (no cup-two product), and S3 by lookup. Kill condition: S2 gives a nonzero
Steenrod-square obstruction (then 6 is confirmed by a primary operation, a result), or S1 produces a map (then
the import is refuted at m = 4).

## Item 3: attack WA (op.charged-centre): after reading findings/attack-WA.md midway.


## Results

### Filed (status proved; lint 0/0, checkone 5/5, mutants ok on every function, check4 0 errors)
`synthesis.rung-count-on-sides-with-few-positive-directions-is-a-stable-invariant-of-the-dying-line`
- (1) PROVED (given the stored imported Stiefel connectivity, used cell by cell): the stable criterion. With
  s(L) := least k such that L + B is stably trivial for some B of rank k - 1: k(Sigma) >= s(L) on every side; a
  k-rung completion exists whenever k >= max(p, s(L)) and 2k > dim Sigma. So k(Sigma) = s(L) when p <= s(L) and
  dim Sigma < 2 s(L). This is the stored L(4,1) indefinite-side construction with its stable range named
  (the condition is k >= p, the number of positive directions; not "indefinite" as such).
- (2) PROVED (exact traces over all basis blades, GA.py): X -> vX between the even and odd halves of the left
  ideal Cl(2N,0) f, f = prod (1 + B_1 B_j)/2, intertwines the quarter turn acting by X -> R X W_c. Characters:
  N = 3: (6 + 2 eps | 4 eta) at c = 0, (2 + 6 eps | 4 eta) at c = 2; N = 4: (8 eta | 12 + 4 eps) at c = 0,
  (8 + 8 eps | 8 eta) at c = 1. N = 2 reproduces the stored R + 2L = R^3 on L(4,1).
- (3) PROVED: R^6 + 2L = R^2 + 6L on L^5(4), R^12 + 4L = R^8 + 8L on L^7(4); 4L stably trivial on both.
- (4) PROVED (lower bound as stored: three-rung theorem, in dimension five given the spin class (L2)):
  k = 4 on every side with p <= 4 of the L^5(4) and L^7(4) walls: types (1,5), (2,4), (3,3), (4,2) and
  (1,7), (2,6), (3,5), (4,4). On L^7(4) with p = 5: 4 <= k <= 5 (new upper bound).
  Against 5 and 6 on the definite sides.
Kill condition (R3): did NOT fire (the traces came out as registered). W2: did NOT fire for p <= 4 (no
cohomology operation is needed: the question is stable there). It DOES describe the residue: for p >= 5 the
comparison is unstable (negative subbundles of rank q + k <= dim Sigma), see "not done".
Transport ledger: transport-convenient; the bundle theory is transport-absent.

### Item 1 as asked
- L^5(4), indefinite side: k = 4 (not 5) for the types with q >= 2, by an explicit stable isomorphism and the
  join in the stable range. The type (5,1) stays 4 <= k <= 5.
- L^7(4): k = 4 for q >= 4; p = 5: 4 or 5; p = 6, 7: 4 to 6.
- Consequence for the record's question "whether k = ht(w_1 L) on indefinite sides and which datum": on sides
  with p <= s(L) (and dim < 2 s) the count is s(L), a function of the stable class of L (its class in real
  K-theory, through its geometric dimension), not of the cohomology ring data listed in the success clause
  as such, and it depends on the signature through p, not only through definite/indefinite. On the lens
  family: 2(L - 1) != 0 (stored), 4(L - 1) = 0 (new) in dimensions 5 and 7.
- The record's conjecture "the secondary obstruction to four rungs on general walls is x u rho(a)^2" must be
  read for the definite side (the unstable problem): on L^5(4) that class is not zero, yet four rungs complete
  every side with p <= 4.

### Item 2: the flagged value 6 on the definite side of L^7(4): NOT confirmed, NOT refuted
- S3 (read the source): the paper could not be opened (EuDML and Springer give metadata only; the GDZ scan
  returned no text; a mirror of the PDF was refused by the permission system and not pursued). The zbMATH
  review was re-read through the MaRDI portal: same content as stored (bounds coincide except m = 4 mod 8; lower
  bound by Crabb's cohomotopy Euler class, upper bound from Adams' E_2 term). Nothing new; the flag stays.
- S2 (ARGUED, classical inputs from memory: Liao's secondary obstruction for sphere bundles, Steenrod squares,
  Thom class): a five-component odd map is a section of S(5L) over L^7(4). Primary obstruction w_5 = x^5 = 0.
  Secondary: Sq^2 a = w_2(5L) a + eps u^3 for the fibre class a in H^4, w_2(5L) = 0; restricting to the fibre
  RP^infinity of S^infinity x_{Z4} S^4 -> RP^4, on which u^3 restricts to z^6 != 0 and a to 0 or z^4 with
  Sq^2 z^4 = 0, gives eps = 0. So NO Steenrod-square obstruction exists on L^7(4) (unlike L^5(4), where the
  class x u^2 restricts to zero on that fibre and the stored cup-one computation finds it). The value 6 therefore
  rests entirely on the top-cell obstruction in H^7(L^7(4); pi_6(S^4)) = Z_2, which a primary operation cannot
  see: W2 fires for this item (it needs a secondary operation or the cohomotopy Euler class, neither stored
  nor importable from a source read here). The record's remark that a cell-model check "needs a cup-two
  product" is therefore too optimistic: the cup-two (Sq^2) test vanishes.
- Also from the filed result: the stable problem has a solution of rank 3 (B = 3L), so 6 against 5 is a purely
  unstable question; and a section of 5L exists over the 6-skeleton (argued).
- S1 (explicit map): not found; quadratic maps need CP^3 -> CP^4 by five quadrics missing RP^4, for which
  there is no mod-2 homological obstruction (the image class is even); no search was run (floats excluded).
Not filed: this is argued from unstored classical theory and does not reach the standard of a stored result.

### Item 3: attack on WA (op.charged-centre); WA's two entities read after they were filed
Independent exact recomputation (work/WB/attack_WA.py, own route):
- det h = l^2 + 2 eps mu nu beta^2 and the signatures (2,4) iff eps mu nu > 0, (1,5)/(3,3) otherwise: CONFIRMED.
- Power-law relations with a spacelike normal and a normal-aligned Maxwell stress: on a rational grid the only
  solution is p = (-1/2, 1/2, 1/2); by hand: lam_x = lam_y and S1 != 1 force p_2 = p_3 = b, p_0 = -b, then
  4b^2 = 2b. CONFIRMED, as is the sign flip of the time eigenvalue for a tangential alignment.
- Exponents from the profile itself (s = r^2/(2 sqrt q), g_tt ~ s^-1, r ~ s^(1/2)): CONFIRMED;
  8 pi rho s^2 = (q/r^4)(r^4/4q) = 1/4: CONFIRMED.
- Quotient fibres Cl(0,3) = H + H and Cl(1,2) simple: CONFIRMED (omega^2 = +1, -1).
Where the attack lands (not on the mathematics, on W1 and on decision 2):
1. "The two stand or fall together" is not right as stated. At the neutral centre the counting function r is
   the background's own defining function of the blown-up centre (dr != 0 in the background structure) and
   only the coefficient ring is enlarged (smooth in sqrt r). At a charged centre the counting function
   s = l^2 = r^2/N has ds = 0 at E in the background structure, where the definition (v2) asks for ds != 0; it
   becomes a defining function only after the smooth structure at E is replaced. The stored scope note of
   sheaf.tameness says exactly this ("outside: the charged centre counted in r"). Read against the definition
   as stored, W1 FIRES in the weak form: the completion needs a counting function that is not a defining
   function of the background; it does not fire if Leon takes WA's decision 2.
2. Decision 2 has a cost WA does not state: counted in its own dying entry EVERY diagonal corank-one profile
   is first order (diag(-1, r^4, -1, -1) is "tame counted in r^4"). If the counting function may be the dying
   entry, (T3) no longer tests anything; what remains of tameness is that the other Gram entries are smooth
   in the dying entry. WA's uniqueness clause (iv) has the counting function l^2 in its hypothesis, and l^2
   is the dying entry of the module being selected, so it does not supply an independent test either.
   Recommendation to Leon: do NOT rewrite the scope note of sheaf.tameness; if the charged centre is admitted,
   admit it as a named second class ("first order in the dying entry, on the Killing-bounded module") beside
   tameness, with WA's completion theorem attached to that class.
3. (K) is a definition that reproduces the stored choice at the neutral centre; nothing derives it (WA says so).
4. For q < M^2 the wall lies beyond the inner horizon (WA says so; argued there).
Nothing in WA's two entities is refuted. I filed nothing on op.charged-centre.

## Not done / next step
- The sides with p >= 5 (unstable comparison of N(Gbar) + 4L with N(Gbar) + R^4 in rank <= dim): on L^5(4)
  type (5,1) the question is whether l + 4L = l + R^4 for the line l = N(Gbar) (rank five over a five-complex,
  one Z_2 obstruction on the top cell).
- s(L) on L^{2n+1}(4) for n >= 4. The same Clifford isomorphisms give, with E_0, E_2, O_1, O_3 the sums of
  binomials C(N, j) over j = 0, 2, 1, 3 mod 4: 2(E_0 - E_2)(L - 1) = 2(O_1 - O_3)(L - 1) = 2(E_2 - O_3)(L - 1) = 0
  stably (computed by hand for N <= 6: order of L - 1 divides 2, 4, 4, 8, 8 for N = 2..6; not filed, the general
  N needs the check extended). Whether B can be taken of rank below 2^a - 1 when 2^a (L - 1) = 0 is the
  geometric-dimension question.
- An explicit frame (a polynomial map S^5 -> O(18) with the right equivariance) was not written out; the
  isomorphism is explicit up to the choice of complement C_1 and the basis change between isomorphic
  representations.

## Unexpected links
1. The spinor module does the cancelling: the two "halves" of the left ideal Cl(2N,0) f are exchanged by the
   position vector, the same even/odd exchange the series uses for ladder pairs; here it trivialises 4L.
2. The series' own L(4,1) relation R + 2L = R^3 (adjoint frame of the half-turn rotor) is the N = 2 row of the
   same table: the adjoint frame is the first case of twisted Clifford multiplication.
3. "Indefinite" is the wrong dividing line in the record: the dividing datum is p against k (few positive
   directions), and the definite side (q = 0, p maximal) is the extreme unstable case.
4. WA's observation 7 (the charged centre's dying line is trivial, one rung) is consistent with clause (1):
   s(L) = 1.
5. Bridge (not tested beyond this remark): complex K-theory is blind to 4(L-1) vs 2(L-1) exactly where the
   stored result needed the spin class q_1; the Clifford route sees the real class directly and might give a
   series-internal substitute for (L2) (a derivation of "2L is not stably trivial on L^5(4)" from the same
   character table would retire the hypothesis). Not attempted.
6. (Bridge B7, looked up by the bridge-hunter.) The stored order-four result says the rotor lift of the
   quarter turn in three planes has fourth power -1 on L^5(4) (an order-eight structure, L^5(4) not spin). The
   right factor W_c of the new entity contains the eighth root 2^(-1/2)(1 - B_1) for N = 3, and R X W_c has
   order four on both halves: the four flat bundles are that order-eight structure turned into bundles by a
   right phase. The two results should cite each other (maintainer pointer); nothing is claimed for
   op.order-four-anomaly-and-sixteen.

## Bridge leads tested
- B6 (scope): pressed. For q < M^2 the charged-centre collar lies wholly beyond the inner horizon, which the
  store's own results treat as generically singular (charged Vaidya threshold, the imported stress divergence).
  So "admitted as a wall of the series" would admit a wall that, for a hole with horizons, generic data never
  reach; it is reached for exactly static fields, for q > M^2 and for negative mass. This is an objection to
  WA's decision 3 as worded: the admission should carry that scope in the record (WA agrees in its file).
- B6 (technique), tested by hand: (a) k . Sch(k) = 0 for radial null k: CONFIRMED (argued): the (t, r) block of
  the source, the Lambda part and the trace part are each a multiple of the metric on that block, so they
  vanish on a radial null vector; the scale slot is affine along radial null free fall. (b) Does "bounded along
  radial null free fall" select WA's module? NO. The radial null tangents are (1/f) d/dt +- d/dr up to a
  constant; a form a dt + b dr pairs to a/f +- b, and 1/f = eps l^2 -> 0 at a charged centre, so every
  l-smooth form is bounded along them: the principle selects the whole l-smooth module (dt, dr), whose Gram
  diag(l^2, -1/l^2) is unbounded, not the Killing-bounded module (l dr, dt). At a charged centre null free
  fall therefore does not replace (K); the selecting is done by (K)'s orthonormal-frame condition. (At the
  Schwarzschild centre 1/f -> 0 as well and the same remark applies: rain, not light, selects there.)
- B7: recorded under Unexpected links, item 6.

## Proposed text for the open-problem record (op.wall-class-invariant)
known (append): "(9 December 2026.) The construction of the indefinite side of the L(4,1) result is general:
when the number k of rungs is at least the number p of positive directions of the physical side and
2k > dim Sigma, a k-rung completion exists if and only if the dying line plus some bundle of rank k - 1 is
stably trivial; so with s(L) the least such k, s(L) <= k(Sigma) <= max(s(L), p, floor(dim Sigma / 2) + 1),
given the imported connectivity of Stiefel manifolds. On L^5(4) and L^7(4) four copies of the dying line are
stably trivial, by an explicit isomorphism (Clifford multiplication by the position vector between the even
and odd halves of a left ideal of Cl(2N,0), twisted by a phase), so k(Sigma) = 4 on every side with at most
four positive directions, the types (1,5) and (1,7) included, against 5 and 6 on the definite sides
(\claimref{synthesis.rung-count-on-sides-with-few-positive-directions-is-a-stable-invariant-of-the-dying-line};
the lower bound as stored, in dimension five given the spin class). Open: the type (5,1) on L^5(4)
(4 or 5), p = 5 on L^7(4) (4 or 5), p = 6, 7 on L^7(4) (4 to 6). Argued, not filed: on L^7(4) the
Steenrod-square obstruction to a five-component odd map vanishes, so the definite-side value 6 (Stolz) rests
on the top-cell obstruction alone and cannot be checked by a cup-two computation in the cell model; the
paper was again not read."
attack item 5 (replace "the indefinite sides of the L^5(4) walls, where k is 4 or 5 ..."): "the sides with five
or more positive directions that are not definite; the conjectured secondary obstruction x u rho(a)^2 is a
statement about definite sides only."
success (sharpen): add "on sides with few positive directions the count is the stable codimension s(L); name
the ring datum that computes s(L), or show it is not a function of the ring data".
entities: add the new id.

## What the maintainer would change, exactly
1. store/open_problems.yaml, op.wall-class-invariant: the text above; add the new id to `entities`.
2. synthesis.definite-side-rung-count-on-every-quarter-turn-lens-wall-is-the-level, extraction note, last
   sentence "On indefinite sides nothing new is obtained beyond the upper bound": add a pointer to the new
   result (optional, wording only).
3. synthesis.three-rungs-do-not-complete-...: clause (4) says "with four rungs ... the argument does not
   extend"; optional pointer that four rungs do suffice for p <= 4.
4. Nothing else. No reference added to store/references.yaml (no new citation key is used).

## Decisions for Leon
1. Accept the new entity as proved? It uses the stored imported Stiefel Fact beyond its literal statement in
   one place (cell-by-cell application to a bundle of monomorphisms, proof paragraph (S2)); the alternative is
   to widen the Fact's clause (ii) to subbundles of an arbitrary bundle (maintainer wording).
2. The lower bound four on L^5(4) is still conditional on the spin class (L2), not stored. Unchanged by this run.
3. The value 6 on the definite side of L^7(4) is still unverified against the paper; this run shows it cannot
   be checked by Steenrod squares (argued). Someone with library access should read Stolz (Comment. Math. Helv.
   64 (1989) 661-674) or Crabb (Contemp. Math. 96 (1989) 109-124) for m = 4.
4. On WA's decision 2 (counting function = dying entry): recommended NO as a rewrite of sheaf.tameness's scope;
   admit the charged centre, if at all, as a separate named class (reasons under item 3 above).
5. On WA's decision 3 (admit the charged centre): if admitted, the record should say that for q < M^2 the
   wall lies beyond the inner horizon, where the stored Cauchy-horizon results apply (bridge B6).
6. Literature from memory in this file and in the entity's note (KO of lens spaces; Liao; Paechter's tables):
   prior art only, nothing rests on it.
