# attack-EA: the broken-phase one-loop Slavnov-Taylor identity, cluster E, angle A (constructive)

Problems: op.qft-non-abelian-gauge-fields (and op.qft-loops-and-renormalisation). Written before computing.

## Orientation (direct lookups)
- synthesis.field-level-brst-of-the-two-doublets-and-the-thooft-feynman-gauge v1: two doublets as even elements of
  Cl(3,0), weak bivectors on the left, hypercharge y e12 on the right; s h = -g rho(c)(v + h); the 't Hooft fermion;
  at xi = 1 vectors, Goldstone modes and ghosts share masses. Tree level only.
- synthesis.one-loop-gauge-field-self-energy-at-gauge-parameter-one-... v1: unbroken directions, hypotheses (R)
  (covariant one-loop rules as second-variation determinants) and (Sh) (integration invariant under shifts and
  reflection); contracted integrand = shift differences exactly with the stored ghost loop.
- synthesis.chiral-couplings-at-first-order-... v1: Goldstone couplings mu S = [M, V], mu P = {M, A}; chiral Dirac
  loop contracted with k leaves -8 a^2 m^2 (k.w)/(D D').
- synthesis.rung-field-d-term-action-and-tree-masses-on-the-lift-locus v6, synthesis.linear-rung-field-... v5: the
  D-term potential V_D = g^2/8 (N^2 - |Q|^2) + g'^2/8 (m - xi)^2 on two doublets (alpha, conj(beta)), kinetic term
  1/2 |d alpha|^2 + 1/2 |d beta|^2; on the linear field the neutral normal pair is massless for the pure D-term (an
  exactly flat valley |beta_1|^2 - |alpha_1|^2 = const, my reading before computing).
- (KF) v6: chiral couplings and the two doublets are one item still asserted beyond first order.

## The identity aimed at
For gauge directions a, b, with W_a = theta_a v, F^a = div A^a - W_a . h (xi = 1): the one-loop two-point functions
satisfy  k k Pi^{AA}_{ab} + (k Pi^{Ah}_a . W_b + a<->b) + W_a W_b Pi^{hh} + (tadpole term) = 0,
for all pairs among the four electroweak directions (W+W-, ZZ, Z-photon, photon-photon), as an identity of
integrands modulo shift differences and reflection-odd terms.

## Routes
1. (The problem's own; diagrammatic.) Enumerate the one-loop functions AA, Ah, hh and the tadpole from the rules
   (R) extended by the scalar second variation, contract, and reduce each two-line term N/(D_m D_n') to the normal
   form  R/(D_m D_n') + (affine)/D + const  by the line identities; the identity is the vanishing of every normal-form
   coefficient. Delivers exact rational coefficients per sector. Needs: a rational spectrum (true for the pure
   D-term: masses 0, M_W, M_Z only) or a resolvent (matrix) form. Fails if a sector needs a coupling the store
   does not fix (E1).
2. (From the Dirac sector: the line identity.) The contracted chiral vertex is an inverse-line difference,
   G_a = (V_a - A_a e)(p - M) - (p' - M)(V_a + A_a e) once the Goldstone coupling is the stored one; so the fermion
   loops telescope analytically for every multiplet. Delivers the cancellation of -8 a^2 m^2 in closed form and
   says exactly which Yukawa data enter (expected: only the equivariance of the Yukawa map along theta_a theta_b v).
3. (Own; functional.) One-loop Zinn-Justin argument: with S the gauge-fixed action and s Phi = R(Phi),
   R.Gamma_1' + 1/2 S' . Tr(S''^{-1} R'') = -STr R', cyclicity of the trace being (Sh). Delivers a general proof
   for any invariant potential; needs care to reach the linear two-point form; the exact coefficients do not come
   out of it.
Choice: route 2 for the fermion loops (analytic, general multiplet) and route 1 for the bosonic loops in the stored
model (exact polynomial computation in the momenta), with route 3 only as the explanation of why it must close.
Reason: the run asks for exact rational coefficients and for the -8 a^2 m^2 defect to be seen cancelled.

## Kill conditions (pre-registered, before any computation)
- E1 (the run's): the identity needs a scalar-sector coupling (Yukawa pattern, potential term) that the stored rung
  field does not fix. Sharpened: (a) the fermion part needs a Yukawa coupling of a physical scalar beyond
  Y(theta_a theta_b v); (b) the bosonic part fails or is undefined for the pure D-term (for example a tadpole along
  the flat normal pair that enters through a zero-momentum line of zero mass).
- E1': some normal-form coefficient (two-line, one-line or constant) is nonzero with the stored ghost coupling and
  signs: then the stored 't Hooft-Feynman rules are not consistent at one loop as stored.
- E1'': the bosonic sector closes only together with the fermion loops (or the reverse): then the Goldstone/scalar
  loops do not cancel the fermion defect separately, contrary to expectation; report which.

## Status: what was established
Filed: `synthesis.broken-phase-one-loop-slavnov-taylor-identity-of-the-two-doublets-in-the-thooft-feynman-gauge`
(status proved under the named hypotheses (R), (Sh), and (Y) for the Dirac part; transport-absent). Gates: lint
0/0, checkone 7 of 7, mutants no function weak, check4 0 errors. Scratch: work/EA/ (eng.py, model.py, ferm.py,
ferm2.py, run1-3.py). No imports made.

1. PROVED under (R), (Sh), for any gauge algebra, real scalar multiplet, invariant potential and stationary point:
   Pi(g_a(k), g_b(-k)) + T(theta_a theta_b v) ~ 0, g_a(p) the gauge-direction leg (vector with polarisation p and
   the scalar -W_a), Pi the one-particle-irreducible two-point function (whole scalar matrix), T the tadpole.
   Proof: invariance differentiated once and twice, K^{-1} F^T = -(R + K^{-1} Sigma) M^{-1}, cyclicity (= shift)
   and transposition (= reflection). Tadpole: T(Z) = sum_m A(m)[3/2 tr(P_m dM^2(Z)) + 1/2 tr(P^s_m d^3V(Z))].
2. COMPUTED exactly (diagram sums, normal form B(m,n), A(m), constant) for the stored two doublets with the pure
   D-term at the valley point g = 3/5, g' = 4/5, v = (1, 2), all ten pairs: every two-line coefficient and the
   constant vanish identically in Q(k); the one-line remainder is -T(theta_a theta_b v) (W: -81/2000, 81/250,
   981/2000; Z: -9/80, 9/10, 109/80 on A(0), A(M_W), A(M_Z)). Pieces separately nonzero (Z pair on (M_W, M_W):
   vector -63/250, mixing +351/500, scalar -9/20, times Q(k)); without the ghost loops it fails. Also for the
   stored extension W(N) + k8 Re Q^2 + k10 |Q|^2 at the family point (seven masses, the stored tree formulas
   reproduced).
3. PROVED (Dirac loops, any multiplet): with an equivariant Yukawa map (Y) the gauge-direction vertex is
   S^{-1}(l+k) T_a - T~_a S^{-1}(l); loop + tadpole on theta_a theta_b v = shift difference + odd term, exactly.
   Only Y(W_a) and Y(theta_a theta_b v) enter, both fixed by the masses and generators. The axial defect:
   two-line terms 8, -8, -8, 8 times a^2 m^2 Q(k) (vector, two mixings, Goldstone); one-line -8 a^2 m^2 (1/D + 1/D')
   against the tadpole 16 a^2 m^2 / D. On the stored doublets with a quark-like doublet: 16-dimensional space of
   equivariant maps, 8 free at fixed masses, the identity holds on all of it.
4. COMPUTED, reading ARGUED: the pure D-term has a valley of stationary neutral points (v1^2 - v2^2 fixed), which
   is the stored normal pair; the tadpole along it is 72/25 A(M_W) + 4 A(M_Z) at the instance, nonzero, and
   theta_W theta_W v has a component on it when v1 v2 != 0. At the family point both vanish for bosonic loops.

Limits, stated plainly: the bosonic identity is machine-checked at two exact parameter instances, not
symbolically in g, g', v; its generality rests on the proof text. (R) and (Sh) are hypotheses. Chiral loops are
treated at the level of (Sh) only (no dimensional-continuation counterterms). One-leg identities not done.

## Kill conditions
- E1: NOT fired for the identity (no Yukawa pattern, no extra potential term needed). Fired in the weaker sense of
  E1(b) for the form with connected functions: for the pure D-term that form has a zero-mass line at zero
  momentum carrying a nonzero tadpole (valley points with v1 v2 != 0; the family point once both family couplings
  are present, as EB found). The identity is therefore stated in one-particle-irreducible form at a named tree
  point. Missing datum, named exactly: whatever lifts the valley (W'' or k10 of the linear field; EB's E2 says the
  one-loop counterterm supplies it).
- E1' and E1'': not fired.

## Sibling and bridge
EB filed synthesis.one-loop-closure-of-the-rung-field-d-term-action-and-the-two-family-couplings (not duplicated).
EB's attack points agree with the filed statement: the tadpole term is needed; Pi^hh is the whole matrix; the
pattern does not enter. Correction to one of EB's remarks: "t_a t_b v has no alpha component" holds at alpha = 0
only; at a valley point with both doublets nonzero it has one (-9/25 at the instance). Bridge link L1 (the valley
is the normal pair; name the expansion point; one-particle-irreducible form) is folded into clause (v).

## Unexpected links
- The one-line remainder of the W and Z identities is M_W^2/v^2 and M_Z^2/v^2 times T(v): the same quantity that
  EB's zero-momentum corner sees as the slope of the running potential.
- The relation M_s^2 W_a = W_c M^2_ca is what lets the gauge-fixing function act as the gauge direction on a leg;
  it is the stored "one mass for vector, Goldstone mode and ghost".

## Proposed text for the open-problem record (op.qft-non-abelian-gauge-fields, append to `known`)
(9 December, broken phase.) Under the covariant one-loop rules at gauge parameter one and a shift- and
reflection-invariant integration (hypotheses), the massive vectors with the two doublets satisfy the one-loop
identity Pi(g_a(k), g_b(-k)) + T(theta_a theta_b v) = 0 on gauge-direction legs, for every invariant potential and
stationary point, computed exactly for the stored D-term; chiral Dirac loops satisfy it alone given an equivariant
Yukawa map, the axial defect cancelling against the mixing and Goldstone functions
(\claimref{synthesis.broken-phase-one-loop-slavnov-taylor-identity-of-the-two-doublets-in-the-thooft-feynman-gauge}).
For the pure D-term the tree point is not the one-loop stationary point in general (flat normal pair). Open: the
rules (R) themselves, identities with one contracted leg and for vertices, other gauge parameters, finite parts.
The same sentence, shortened, for op.qft-loops-and-renormalisation.

## What the maintainer would change, exactly
- (KF) v6: the item on chiral couplings and the two doublets beyond first order may cite the new entity for the
  one-loop two-point identity; nothing is removed from what (KF) asserts.
- The stored one-loop gauge-field entity's scope sentence ("the identity involves the Goldstone functions, which
  are not treated") may cite the new entity.
- open_problems.yaml: append the text above; status stays partial.

## Decisions for Leon
1. Hypothesis (R) is now used by two entities as a named hypothesis: make it one stored hypothesis or an imported
   Fact (the standard one-loop formula), or leave it named in each.
2. The expansion point: adopt a rule that one-loop statements on the rung field name their tree point, since the
   pure D-term's valley is lifted at one loop (with EB's E2: W'' or k10 is a forced counterterm).
3. Prior art (Lee and Zinn-Justin, Fujikawa-Lee-Sanda, Denner's review) is cited from memory, not imported.
