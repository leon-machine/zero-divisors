# Attack WA (cluster W, angle A, constructive): op.eigenbundle-class-of-degenerations

Target: the class of the eigenbundle of the position vector at an isolated degeneration in every
codimension m (RUN.md, paragraph WA). The lead is the orchestrator's, checked by hand for m = 5 only.
It is treated here as a conjecture. This first section was written BEFORE any computation.

## 0. Orientation (direct lookups, no computation)

- Stored: `synthesis.position-vector-eigenbundle-in-codimension-three-has-a-class-of-order-two@1`
  (Cl(3,0), generators of square +1, module S = Cl(3,0)(1+e3)/2, product <psi~ phi>_0, generators
  symmetric; frames pi(x)v; clutching = one full turn; rotor lift ends at -1; clause (L) lifting).
  Signature convention for KW2: Cl(m,0), all generators of square +1 and symmetric. The lead uses the
  same convention.
- Stored: `synthesis.fixed-form-completion-over-a-ball-exists-iff-the-eigenbundle-is-stably-trivial@1`:
  model completion exists iff G_+ (+) R^c has a CONTINUOUS frame on the bounding sphere for some c.
  "Trivial" there means a continuous frame; so the invariant of the lead must be shown to vanish on a
  clutching map that is only continuously null-homotopic. That is the continuous-versus-smooth gap.
- Stored: `synthesis.strict-completions-...@1` clause (8): g(x) = sum x_i E_i on a module of Cl(m,0);
  an extra symmetric anticommuting E_{m+1} repairs with no added direction; on least modules for
  m = 0, 4, 6, 7 mod 8 "by the dimensions of the classification".
- Stored table: `std-algebra.periodicity@2` (Cl(k,0) for k = 0..8 and the period-8 rule),
  `primer.classification-real-clifford-algebras@3` (simple except p - q = 1 mod 4),
  `std-algebra.pseudoscalar-commutation@1` (I central iff n odd; I^2 = (-1)^{n(n-1)/2}),
  `primer.centre@3`.
- Not stored: Stokes' theorem as a claim (grep: no entity); structure of modules of a matrix algebra
  (no entity found); a Maurer-Cartan winding invariant as a proved claim. Stored as IMPORTED:
  `synthesis.imported-chern-weil-and-chern-simons-forms@1`, clause (c): "a closed form whose integral
  over a closed manifold is a topological (winding) number". The lead's invariant is that winding for
  the pure-gauge connection g^{-1}dg. It is imported there in a loose form; I will prove what I need
  inside the entity and not pin the import (Leon's preference: derive in the entity where short).
- Earlier run 2026-11-18-leads (attack-W.md, lines 120-124) stopped at m = 5 for want of "an integer
  invariant of a three-sphere of rotations that survives stabilisation".

## 1. Routes

Route 1 (the problem's own, the lead): clutching construction on hemispheres as in the stored m = 3
proof; upper bounds from one more generator; lower bound for m = 1 mod 4 from the integral over the
equator S^{m-2} of the trace of the top power of g^{-1}dg, g(u) = u e_1 on the pole's eigenspace.
Delivers: zeros, order-two bounds, infinite order for m = 1 mod 4. Needs: homotopy invariance for
continuous null-homotopies (mollification + straight-line homotopies + the variation formula +
Stokes on the sphere); the least-module dimensions from the stored table; for statements about "the
least module" in general m, uniqueness of the irreducible module of a matrix algebra (short proof
inside, or state for explicitly built modules). Fails if: the trace vanishes (it does for m = 3 mod 4
since I^2 = -1 there, and for even m by cyclicity: so nothing for residues 2, 3 mod 8); or the form
is not invariant under continuous homotopy.

Route 2 (from another subject: the stored rotor-lift technique of codimension three, clause (L)):
generalise "lift of the clutching loop does not close" to higher spheres. Delivers: at best Z/2
invariants (the double cover only sees pi_1). Fails: for m >= 4 the equator S^{m-2} is simply
connected, every map lifts to rotors and closes; the double cover carries no information. So this
route cannot reach m = 5 (confirms the store's remark) and gives nothing for m = 10, 11 either.
Not pursued beyond this remark.

Route 3 (my own, algebraic shortcuts for the upper bounds that avoid structure theory):
(a) G_- is G_+ of the module with every vector's sign reversed, and G_+ (+) G_- = M is trivial, so
[G_-] = -[G_+] always. (b) For even m the pseudoscalar I anticommutes with every vector, so I maps
G_+ onto G_-: then 2[G_+] = 0 for EVERY module and every even m, with no classification. (c) For
m = 0 mod 4, I is itself symmetric of square +1: I is the extra generator on every module, so the
class vanishes on every module. For m = 2 mod 4, I (x) J on M (+) M (J the quarter turn of R^2) is
an extra generator on two copies. Delivers: the even residues uniformly on all modules, not only the
least. Fails if a sign is wrong (I~ versus I, checked in the computation).

Route 4 (for the lower bound in residues 2, 3 mod 8, m >= 10): a mod-2 invariant (mod-2 index of the
Dirac operator, or the real K-theory product with the generator in degree 8). Needs Bott periodicity
or the Atiyah-Bott-Shapiro isomorphism: not in the store, not short. Not attempted as a proof; this is
exactly "what is left" and will be stated as such (possible import: a decision for Leon, who decided
on 18 November not to import the periodicity theorem).

## 2. Choice

Route 1 with route 3 for the even residues. Reason: route 1 gives a real-valued invariant with a
pointwise exact evaluation (a Clifford product at one point), so the exact-arithmetic check can pin
it; route 3 removes the dependence on module structure theory for half the residues. One entity is
planned: the class in every codimension (zeros; order at most two; exactly detected by the trace of
the pseudoscalar for m = 1 mod 4), with the continuous case closed inside the proof.

## 3. Kill conditions (registered before computing)

Orchestrator's:
- KW1: the top-power trace vanishes, or is not homotopy invariant on continuous maps.
- KW2: the frame of the extension clause fails on a stored module or signature convention.
- KW3: contradiction with the stored m = 3 statement.
Mine:
- KA1: for m = 5 and m = 9 the exact antisymmetrised product of the m-2 Maurer-Cartan values at a
  rational point of the equator, computed in GA over Fractions on an explicit least module, is NOT
  (m-2)! times det(u, a_1, ..., a_{m-2}) times the pseudoscalar on the pole's eigenspace, or its
  trace is zero. (Then clause (2) of the lead is dead.)
- KA2: u -> u e_1 on the pole's eigenspace is NOT the transition between the two hemisphere frames
  pi(x)v (v in the pole's +1 space) and pi(x)e_1 v, at rational equator points, for m = 4, 5, 6, 8, 9.
- KA3: the trace of the pseudoscalar on the pole's eigenspace is not half its trace on the module,
  or is nonzero on a module that carries one more generator (that would contradict clause (1) and
  show the invariant is not an invariant).
- KA4: the least-module dimensions computed as ranks of explicit left ideals for m = 1..10 differ
  from 1, 2, 4, 8, 8, 16, 16, 16, 16, 32, or an explicit least module for m = 4, 6, 7, 8 does not
  carry a symmetric anticommuting E_{m+1} of square one, or one for m = 1, 2, 3, 5, 9 does (linear
  system for symmetric maps anticommuting with all generators has a solution of square one).
- KA5: the sign claims of route 3 fail (I not symmetric of square one for m = 0 mod 4; I (x) J not
  symmetric of square one for m = 2 mod 4), exact check on m = 2, 4, 6, 8.
- KA6 (the gap): I cannot write a complete proof that a smooth map S^n -> GL(N) that is null-homotopic
  through CONTINUOUS maps has zero invariant, using only compactness, a smooth bump, straight-line
  homotopies and Stokes on the sphere. If that fails the result is conditional on smoothness and is
  filed as conjectured, not proved.
- KA7: for m = 3 the general clutching formula does not reproduce the stored full turn, or the
  invariant does not vanish there (it must: the class has order two).

Prediction recorded before computing (to be compared): pointwise value on an oriented orthonormal
frame at any point of the equator: (m-2)! * tr_{P_+}(I) = 24 * 4 = 96 for m = 5 on the least module
with I = +1 (the RUN text says "trace 4 times 6", that is 24 per unit of trace 4: same number read
differently), and 5040 * 8 = 40320 for m = 9; sign + for both (my hand computation gives the sign
(-1)^{(m-1)/2}, which is + for m = 1 mod 4).

## 4. Execution log

Scratch: `work/WA/explore.py` (slow build of the ideals), `modlib.py` (fast exact builder, agrees with the
slow one for m = 1..10), `explore2.py` (top power, traces), `explore3.py` (clutching, extension frame,
extra generators, pseudoscalar shortcuts). All exact (integers and Fractions through GA.blade_mul).

Kill conditions after the computation:
- KA1 NOT fired. Alternating product of the Maurer-Cartan values = (-1)^{(m-1)/2} Q(u)^{(m-3)/2} (m-2)!
  det(u, a) E_1..E_{m-1}, exact, for m = 3, 5, 7, 9 on modules at integer (non-orthonormal) frames and in
  Cl(m,0) itself at the standard frame for m = 3..13 odd. Trace over P_+ at the standard frame: 24 (m = 5),
  40320 (m = 9), 0 (m = 3, 7).
  CORRECTION of my registered prediction: I wrote "24 * 4 = 96" for m = 5. That was an arithmetic slip in
  the registration: (m-2)! tr_{P_+}(I) = 6 * 4 = 24, which is what RUN.md says ("trace 4 times 6") and what
  the computation gives. The m = 9 prediction 5040 * 8 = 40320 and both signs were right.
- KA2 NOT fired: g(u)E_1 on P_+ is the transition between the frames pi(x)v and pi(x)E_1 v, m = 2..10.
- KA3 NOT fired: tr_{P_+} I = tr_M I / 2 (4 of 8 for m = 5, 8 of 16 for m = 9); zero on the restriction of
  the ideal of Cl(m+1,0) for m = 5, 9.
- KA4 NOT fired: ideal dimensions 1, 2, 4, 8, 8, 16, 16, 16, 16, 32, 64, 128, 128 for m = 1..13; symmetric
  anticommuting maps on the least ideal: dimension 0, 0, 0, 1, 0, 3, 2, 1, 0, 0, 0, 1, 0 (m = 1..13; for
  m <= 9 by a rational linear solve and by a signed union-find, which agree; for m = 10..13 by the
  union-find).
- KA5 NOT fired: I symmetric of square one and anticommuting for m = 4, 8, 12; I (x) J symmetric of square
  one and anticommuting on two copies for m = 2, 6, 10.
- KA7 NOT fired: for m = 3 the general formula gives [[c, s], [-s, c]] on P_+ = span(p, e1e2 p), the
  stored full turn; the trace invariant vanishes there (I^2 = -1), as it must for a class of order two.
- KW2 NOT fired: the stored m = 3 result uses Cl(3,0) with symmetric generators of square +1, the
  convention of the lead; the frame (1 + g(x)E_{m+1})/sqrt2 is exact on the ideals for m = 4, 6, 7, 8.
- KW3 NOT fired (see KA7).
- KW1 / KA6: see section 5 (proof obligations).

## 5. Proof obligations (KW1 and KA6: the continuous-versus-smooth gap)

NOT fired. The gap is closed inside the entity, clause (8b), as follows.
- The invariant w(f) = integral over S^n (n odd) of tr (f^{-1}df)^n is DEFINED on smooth maps only.
- Smooth homotopies: d/dt of the trace form is n d tr(eta omega^{n-1}) (three sign rules of the graded
  trace, each checked exactly on rational matrices; d omega = -omega omega), so the integral is constant
  (Stokes on the sphere).
- Smoothing: a continuous map of the sphere into End(V) is a uniform limit of smooth maps, by convolution
  of its radial extension with a smooth bump (written out; no Weierstrass theorem needed).
- Continuous homotopies between smooth ends: eps = 1/sup|H^{-1}| > 0 by compactness; cut [0,1] so that H
  moves by less than eps/3 per step; approximate each slice within eps/3 by a smooth map (the two ends
  exactly); the straight segment between consecutive approximations stays within eps of a slice, hence
  invertible (|X| < 1 implies 1 + X invertible); each segment is a smooth homotopy.
- A stable trivialisation of G_+ gives continuous alpha_N, alpha_S on the hemispheres with
  gamma (+) 1 = alpha_N alpha_S^{-1} on the equator; sliding the two points to the poles is a continuous
  homotopy of gamma (+) 1 to a constant. Both ends are smooth (gamma is linear in u), so w(gamma) = 0.
What is used and NOT stored (standard calculus, flagged in the entity): Stokes' theorem for a smooth
form on a sphere (reduced in the proof to the divergence theorem of R^{n+1} on a shell, the form in
which stored proofs already use it, for example the Hodge split of the two-sphere), differentiation
under the integral sign, a smooth bump, uniform continuity on compact sets. WB's attack item A1 asks
whether the store holds (i) polynomial approximation and (ii) Stokes: (i) is not needed (convolution is
proved in the text), (ii) is cited as standard calculus. If the maintainer does not accept Stokes'
theorem as standard calculus, clause (9b) is conditional on it and nothing else.

## 6. What was established (one entity)

Filed: `store/claims/synthesis.position-vector-eigenbundle-class-by-codimension-clock-and-pseudoscalar-trace/`
(status proved; gates: tp.lint 0 errors 0 warnings; tp.checkone 8 of 8 pass; tp.mutants 0 survivors on the
sampled literals of every function, and 0 on every literal with --every; colony/check4.py 0 errors, 0 other
findings).

For g(x) = sum x_i E_i on a module M of Cl(m,0) (symmetric anticommuting generators of square one), with
I = E_1...E_m:
- (1) reversal: G_+(M^-) = G_-(M), G_+ (+) G_- trivial. PROVED.
- (2) one more generator E_{m+1} gives the global frame R(x) = (1 + g(x)E_{m+1})/sqrt2. PROVED; exact
  instances m = 4, 6, 7, 8 COMPUTED.
- (3) m = 0 mod 4: I is the further generator on EVERY module (no classification needed). m = 2 mod 4:
  (psi, phi) -> (-I phi, I psi) is one on M (+) M for every module. PROVED; m = 2..12 COMPUTED.
  (This is route 3; it was not in the lead.)
- (4) structure of modules (sums of irreducibles; one class, or two for m = 1 mod 4, split by I = +-1;
  isometric isomorphisms; d_m from the stored table). PROVED from the stored classification and centre by
  a short argument (simplicity, minimal left ideal); dimensions COMPUTED for m = 1..13.
- (5) the clock: every module carries one more generator for m = 0, 4, 6, 7 mod 8; S (+) S does and S does
  not for m = 2, 3 mod 8; for m = 1 mod 4 iff tr_M I = 0. PROVED. Counts of further generators on the
  least ideals COMPUTED for m = 1..13: 0, 0, 0, 1, 0, 3, 2, 1, 0, 0, 0, 1, 0.
- (6) clutching function gamma(u) = g(u)E_1 on the pole's eigenspace. PROVED; COMPUTED m = 3, 4, 5, 6, 8, 9;
  reproduces the stored turn at m = 3.
- (7) top power: alternating product = (-1)^{(m-1)/2} (m-2)! det(u, a) E_1..E_{m-1}; on P_+ this is I.
  PROVED; COMPUTED m = 3..13 odd in the algebra and m = 3, 5, 7, 9 on modules (24 and 40320).
- (8) the invariant w, additive, zero on constants, invariant under CONTINUOUS homotopy between smooth
  maps. PROVED (with standard calculus as listed in section 5).
- (9) m = 1 mod 4: stably trivial iff tr_M I = 0 iff one more generator iff a model completion exists;
  infinite order on the least modules; no multiple of a least module is repaired; the classes form an
  infinite cyclic group indexed by tr_M I / d_m. PROVED (m = 1 by ranks; m >= 5 by the invariant).
- (10) m = 2: odd multiples not stably trivial (determinant of the clutching function at -e_1). PROVED
  (new for k > 1; k = 1 was stored). m = 3: the stored result.
- (11) what is left, stated in the entity: for m = 2, 3 mod 8 with m >= 10, that the class of the least
  module is not zero. NOT PROVED (classical; conjectured in the store's terms).
Transport ledger: transport-convenient (classical mathematics, real K-theory of spheres through Clifford
modules, proved in the store's terms and read on the zero divisor x = 0); the same label as the stored
codimension-three result. It could as well be called transport-absent: nothing in the proof uses the
transport principle.

The three parts of the lead:
- Lead (1) (upper bounds by one more generator): STANDS, and is strengthened for even m (every module).
- Lead (2) (real-valued invariant, infinite order for m = 1 mod 4): STANDS. The RUN text's number for
  m = 5 (trace 4 times 6 = 24) is confirmed exactly. The lead's remark "the top power is a multiple of
  the pseudoscalar, central of square +1 exactly for m = 1 mod 4" is right; precisely it is the
  equatorial pseudoscalar E_1..E_{m-1}, which equals I on the pole's eigenspace.
- Lead (3): what is left is exactly the nonvanishing in residues 2, 3 mod 8 for m >= 10. Nothing of
  (1)-(2) failed.
No kill condition fired. One registered number of mine was wrong (96 for 24, an arithmetic slip, see
section 4).

Midway reading of attack-WB.md: WB attacks this lead in its section 3 (A1 to A5), no results written
there at the time of reading. A1 answered in section 5; A2 (conventions) and A3 (opposite signs on the
two least modules of Cl(5,0): +24 and -24, pinned in the check) agree with what is filed; A4: the
pattern is a function of the stored table (clauses (4), (5)), but the LOWER bound has period four, not
eight, and in residues 2, 3 it is not proved beyond m = 3; A5: the store holds the winding number only
as a loosely stated clause (c) of the imported synthesis.imported-chern-weil-and-chern-simons-forms;
the entity cites it in its Reading as related and not used, and proves the invariance itself. WB filed
nothing on this clause, so there is no duplicate.

## Unexpected links

1. The invariant is the Chern-Simons form of the flat connection f^{-1}df: the stored imported result
   synthesis.imported-chern-weil-and-chern-simons-forms, clause (c), is the same winding number for
   gauge transformations, stated there without proof. Clause (8) of the new entity proves it for maps of
   an odd sphere into invertible matrices, continuous homotopies included; it could replace the "winding"
   half of that import for spheres. For m = 5 the clutching map u -> u e_1 on the pole's eigenspace (a
   quaternionic line) is the identity map of the three-sphere of unit quaternions: the eigenbundle of the
   position vector of R^5 on the least module is the basic instanton bundle over the four-sphere, and
   tr_M I / d_m is its instanton number (argued from the formula; the identification with the literature's
   instanton is from memory).
2. Residues 0 and 4 (argued, not tested): exactly for m = 0 mod 4 the pseudoscalar is a symmetric
   anticommuting map of square one on every module, so x + beta I, with square Q(x) + beta^2, repairs
   the zero divisor with no doubling: a "pseudoscalar mass". The stored premise
   dark-matter.single-ideal-at-residues-zero-and-four singles out the same two residues for a different
   reason (one chiral ideal, a reversion pairing that vanishes). Whether the two are one fact is not
   examined here; it is a lead for whoever next works on that premise.
3. For WB's route R2 (walls whose induced form has a twisted negative eigenbundle): clause (9) supplies
   bundles over the four-sphere and the eight-sphere with classes of infinite order (G_+(kS_+), k = 1,
   2, ...), where WB uses the order-two bundle over the two-sphere. If the rung count sees the class of
   N(Gbar), these give candidate walls with cross-section containing S^4 whose counts differ while ring
   data, dying line and signature agree. Not tested.
4. The frame R(x) = (1 + g(x)E_{m+1})/sqrt2 is the rotor that carries the new direction e_{m+1} to x: the
   degeneration is repaired exactly when the module already lives one dimension up (one rung, in the
   series' words), and the class is the obstruction to taking that step on the same module. The clock
   positions where the least module does not grow (0, 4, 6, 7) are where the obstruction vanishes.
5. The structure lemma in clause (4) (irreducible modules with symmetric generators, uniqueness, isometric
   isomorphism, dimensions d_m) is not stored elsewhere as far as search_claims shows; several stored
   results quote "the least module" from the classification. It is citable from this entity.

## Proposed text for the open-problem record (op.eigenbundle-class-of-degenerations)

For `known` (append):
"(30 December.) The class of the position vector's eigenbundle is decided in every codimension on every
module, except for one lower bound (\claimref{synthesis.position-vector-eigenbundle-class-by-codimension-clock-and-pseudoscalar-trace}).
A module that carries one more anticommuting generator has the explicit global frame
$(1 + g(x)E_{m+1})/\sqrt2$; by the stored table this is every module for $m \equiv 0, 4, 6, 7 \pmod 8$
(for $m \equiv 0 \pmod 4$ the pseudoscalar itself is the generator, with no classification) and every even
multiple of the least module for $m \equiv 2, 3 \pmod 8$. For $m \equiv 1 \pmod 4$ the eigenbundle is stably
trivial, and a completion with a fixed exterior form exists, exactly when the trace of the pseudoscalar on
the module vanishes; the two least modules carry opposite classes of infinite order, and no multiple of one
of them is repaired with any added directions. The proof uses no import: the integral over the equator of
the trace of the top power of $\gamma^{-1}d\gamma$, $\gamma(u) = g(u)E_{1}$ the clutching function, is
$\tfrac12(m-2)!\,|S^{m-2}|\,\tr_{M}I$ and is invariant under homotopies that are only continuous (smoothing
by convolution; Stokes' theorem on a sphere is used as standard calculus). The stored clock governs the
upper bounds through two adjacent positions ($d_{m+1} = d_{m}$ or $2d_{m}$); the lower bound for
$m \equiv 1 \pmod 4$ has period four. Not proved: that the class of the least module is not zero for
$m \equiv 2, 3 \pmod 8$ with $m \geq 10$ (classical; the invariant vanishes identically there)."

For the first `attack` item (replace its last two sentences, "What remains: ... not imported."):
"What remains after 30 December
(\claimref{synthesis.position-vector-eigenbundle-class-by-codimension-clock-and-pseudoscalar-trace}):
only the residues $m \equiv 2, 3 \pmod 8$ with $m \geq 10$, where twice the class of the least module
vanishes and its nonvanishing is cited (Atiyah, Bott and Shapiro, Theorem (11.5), not imported). A proof
needs an invariant with values modulo two on spheres of dimension nine and ten; neither the rotor lift
of codimension three nor the trace invariant of codimension five reaches it."

For `statement` ("What is open: the class of an isolated degeneration in codimension five and beyond ...
and whether the stored clock of period eight governs it;"): replace by "What is open: for an isolated
degeneration, only whether the class of the least module is nonzero in codimensions $m \equiv 2, 3
\pmod 8$, $m \geq 10$ (everything else is decided, and the clock governs it);".

For `success`: first clause "done for every codimension except the lower bound in residues 2 and 3 from
codimension ten; the clock is derived for the upper bounds". The second clause (class relative to the
whole base; two-sided against one-sided rung count) is untouched by this attacker.

`entities` and `work_in_store`: add the new id. Status of the problem: stays `reformulated` (the second
half of the success clause is open).

## What the maintainer would change, exactly

1. `store/open_problems.yaml`, op.eigenbundle-class-of-degenerations: the four edits above.
2. `synthesis.strict-completions-exist-exactly-when-the-signature-does-not-jump`, Reading, last
   sentences ("that on the least module it is not removable ... for every m = 1, 2, 3, 5 mod 8 ... is the
   periodicity theorem of Bott ... cited from memory"): restate as proved for m = 1 mod 4 (new entity,
   clause (9)) and m = 2, 3 (stored), cited for m = 2, 3 mod 8, m >= 10. Clause (8) there says "by the
   dimensions of the classification, for m = 0, 4, 6, 7 mod 8": the new clauses (4), (5a) are the
   written-out argument. A restatement with version + 1; no content of that entity becomes false.
3. `synthesis.position-vector-eigenbundle-in-codimension-three-has-a-class-of-order-two`, Reading and
   extraction note ("Codimension five and beyond are not treated ... needs an integer invariant ... that
   the store does not hold"): add a pointer to the new entity. Wording only.
4. `synthesis.fixed-form-completion-over-a-ball-exists-iff-the-eigenbundle-is-stably-trivial`, Reading
   ("its values by codimension are the periodicity theorem of Bott (cited from memory, not used)"): add
   that for the position vector the values are now stored except in residues 2, 3 from m = 10.
5. Nothing is retired, no status changes, no new postulate, no `assumes` edge, no reference appended.

## Decisions for Leon

1. Standard calculus in a proved entity. Clause (8) uses Stokes' theorem on a sphere (reduced in the text
   to the divergence theorem on a shell), differentiation under the integral sign and a smooth bump,
   none of them stored. Recommendation: accept as standard calculus, as stored proofs already use the
   divergence theorem; alternative: store Stokes' theorem on spheres as a Fact and pin it.
2. Whether clause (8) (the invariant and its invariance under continuous homotopy) should be cut out as
   an entity of its own so that others can cite it, as clause (L) of the codimension-three result is
   cited. Recommendation: leave inside for now; cut out when a second result needs it.
3. The residues 2, 3 mod 8 from m = 10. They can be closed in one line by importing Atiyah, Bott and
   Shapiro, "Clifford modules", Theorem (11.5) (the map from Clifford modules modulo those that extend by
   one generator to the real K-groups of a point is a ring isomorphism; Table 2: Z_2, Z_2, 0, Z, 0, 0, 0,
   Z). I read the statement and the table on a copy of the paper in this session
   (https://www.math.ens.fr/~benoist/refs/ABS.pdf, fetched 30 December 2026; journal data, Topology 3
   supplement 1, 1964, pages 3 to 38, are from memory and the fetched copy does not show them). I did NOT
   create the import: your decision of 18 November was not to import the periodicity theorem, and
   Theorem (11.5) rests on Bott's theorem. Recommendation: do not import; record the remainder as the
   named open item. If you want the first success clause closed outright, this single Fact does it.
4. Ledger label: filed as transport-convenient, the label of the stored codimension-three result. Nothing
   in the proof uses the transport principle; transport-absent would also be defensible.
5. The lead in unexpected link 2 (pseudoscalar repair at residues 0 and 4 against the stored premise
   (SI) at the same residues): worth an attack item on that premise, or not.
