# attack-EB: the rung (Higgs) field as a quantum field, cluster E, angle B

Problems: op.qft-bosons-and-the-rung-field, op.qft-non-abelian-gauge-fields. Written before computing.

## Orientation (direct lookups)
- Stored scalar content: c = alpha.v + beta.w, eight real components, kinetic term N(dc) (Hermitian form G),
  D-term V_D = g^2/8 (N^2 - |Q|^2) + g'^2/8 (m - xi)^2 (synthesis.rung-field-d-term-action-and-tree-masses-on-the-
  lift-locus v6); the linear field adds W(N), k10 |Q + H^2|^2, k8 Re Q^2, k9 Im Q^2 (synthesis.linear-rung-field-...).
  In the two-doublet reading (alpha, conj(beta) both of hypercharge 1/2) V_D is the supersymmetric D-term potential:
  k1 = k2 = (g^2 + g'^2)/32, k3 = (g^2 - g'^2)/16, k10 = -g^2/8, all other k zero.
- Already stored: the one-loop running of all ten quartics k1..k10 with the Ytilde-only third-family coupling
  (synthesis.rung-field-quartics-run-to-strong-coupling-..., clause (ii), and its check's beta1). Not stored: what
  that running does to the D-term surface; the coupling with BOTH family matrices Y (on c) and Ytilde (on c*).
- Yukawa: standard-model.yukawa-pattern-two-rung-module (v couples up-type, w down-type);
  synthesis.rung-field-coupling-to-its-conjugate-is-the-second-family-matrix (M_d = beta Y + conj(alpha) Ytilde,
  M_u = alpha Y + conj(beta) Ytilde); the imported bidoublet Fact.

## Routes
1. (The problem's own.) One-loop effective potential on the level branch in Landau gauge, as a function on the
   orbit space (N, m, Q). Delivers the counterterm structure and mass shifts; needs a regulator statement; fails to
   give numbers because the finite parts are scheme data.
2. (From another subject: the stored running.) Evaluate the stored exact one-loop beta function of the potential
   (the imported general formula, Fact synthesis.imported-general-quartic-running-...(i)) at the D-term point and
   project on the normal directions of the D-term surface; then extend the fermion coupling to both family matrices
   and ask which quartics and which kinetic form the one-loop divergences need. Delivers exact rational
   coefficients, scheme-independent at one loop. Fails only if the D-term surface is invariant.
3. (Own.) A symmetry argument: the D-term relations are protected only by a symmetry that the stored content does
   not have (no superpartners); find the largest symmetry of the stored action (Peccei-Quinn phase alpha -> u alpha,
   the conjugation c -> c*) and read the closed families of couplings from it; test each with route 2.
Choice: route 2 with route 3 as the organising statement. Reasons: exact, short, reuses a stored and refereed
method, and decides kill condition E2 by one number.

## Kill conditions (pre-registered)
- E2 (the run's): the one-loop scalar sector needs a counterterm outside the stored D-term form. Sharpened before
  computing: with R = k1 + k2 + k3 + k10 (R = 0 on every D-term potential, for any strengths of the two D-terms),
  E2 fires in the strict sense iff beta_R != 0 at the D-term point with gauge and scalar loops alone. Expectation
  (standard physics, from memory): it fires; the supersymmetric relations are not protected without superpartners.
- E2' (mine, for the wider stored form V_D + W(N) + k10|Q + H^2|^2 + k8, k9 and the Hermitian kinetic term): fires
  iff with the stored Yukawa coupling the one-loop divergences need (a) one of k4..k7, or (b) a kinetic term
  outside G. Expectation: does not fire for one family matrix, fires when both Y and Ytilde are nonzero.
- For target (2): "the stored structures fix the Yukawa pattern" is refuted by an exact two-parameter family of
  invariant couplings all meeting the stored clauses; it would be confirmed if gauge invariance or the stored
  vacuum forced one matrix to vanish.

## Status: what was established
Filed: `synthesis.one-loop-closure-of-the-rung-field-d-term-action-and-the-two-family-couplings` (status proved,
given hypothesis (L), the stored one-loop formula for the running of the potential, and the Krein premise for
its gauge terms; transport-absent). Scratch: work/EB/s1.py, s2.py, s3.py.

1. Target (1), the one-loop scalar sector on the stored content. PROVED given (L), exact:
   - The D-term point is k1 = k2 = (g^2+g'^2)/32, k3 = (g^2-g'^2)/16, k10 = -g^2/8. Scalar and gauge loops there:
     16 pi^2 (k1', k2', k3', k10') = ((g^4+g'^4)/8, same, (g^4 - g^2 g'^2 + g'^4)/4, g^4 + (5/4) g^2 g'^2).
   - R = k1 + k2 + k3 + k10 is zero on every D-term potential (any strengths of the two D-terms) and
     16 pi^2 R' = (3/2) g^4 + g^2 g'^2 + (1/2) g'^4 > 0. KILL CONDITION E2 FIRED (strict sense): the D-term
     action is not closed under one-loop renormalisation; the missing counterterm is one quartic number, and the
     stored linear field already carries it (W'' or k10). So W'' and k10 are forced counterterms, and the tree
     relations m_h = M_Z, m_pm = M_W hold at one scale at most.
   - Closed family under scalar and gauge loops: a N^2 + b m^2 + k10 |Q|^2 (three numbers; symmetry: the phase
     alpha -> u alpha and the conjugation c -> c*).
   What the store fixes at one loop: nothing among the quartics beyond gauge invariance and those two symmetries.
   Free renormalised inputs on the level branch: a, b, k10 (and e, the N m coefficient, once the family coupling
   distinguishes the doublets), the level xi, W', the coefficient of Re Q.
2. Target (2), the Yukawa pattern. PROVED: the coupling
   eps(q, alpha yu + conj(beta) ytu) u^c - (q.(beta yd + conj(alpha) ytd)) d^c is gauge invariant for four
   independent numbers per family (exact model; so the stored gauge structure does not fix the pattern). The
   decided covariant completion leaves two (y on c, ytilde on c*). At the stored vacuum a single coupling gives
   the mass ratio H^2/lambda^2 or its inverse, so two massive sectors need both; the masses fix |y|, |ytilde| and
   leave the phase of z = conj(y) ytilde free. So: free at the level of the stored structures; fixed up to one
   phase per family by covariance plus the masses at the stored vacuum.
3. Both couplings at one loop. PROVED given (L): Y2 = 12 S N + 24 Re(z conj Q), S = |y|^2 + |ytilde|^2; on
   k4..k7 = 0 the odd quartics run with 24[(2k1 + k3 + k10 - S) z + kappa conj(z)] (and k2 for k6, k7), which is
   -24 S z on the D-term surface; kappa = k8 + I4 k9 gains -24 z^2. KILL CONDITION E2' FIRED exactly when
   y ytilde != 0: the one-loop counterterms then include k4..k7 and the bilinear kinetic form Re(conj(z) Q(dc)),
   both outside the stored form. The stored running clause "the branch k4 = .. = k7 = 0, which the running
   preserves" is true only for its coupling (ytilde alone, Y_33 neglected).
   At alpha = 0, beta = (-lambda, 0) the running potential has slope 24 S lambda^3 Re(z conj(eps)) along the normal
   pair, massless for the pure D-term.
4. ARGUED (readings in the proof, not in the statement):
   - If the D-term relation is imposed at a matching scale mu0, the top term gives
     m_h^2 ~ M_Z^2 + (3 m_t^4 / (pi^2 v^2)) ln(mu0 / v): 125 GeV for mu0 near 1.3 TeV at leading log, 137 to 142 GeV
     for mu0 = 2.5 to 3.5 TeV before the running of the coupling and the gauge terms (which lower it; from memory,
     by roughly 10 GeV). Risk of fitting the number: flagged; nothing stored imposes the relation.
   - With both couplings the vacuum value of Q moves from -rho H^2 by an amount of order k6 lambda^4 / m_H^2,
     against H^2/lambda^2 ~ 1e-88: the exact value Q(c) = -H^2 at the vacuum is not radiatively stable unless the
     odd quartics are tuned at that scale or the constraint is exact (k10 -> infinity, outside perturbation theory).
5. Not done: the finite parts of the effective potential on the level branch (scheme data, no stored input fixes
   them); the running of the dimensionful terms; several families (traces; textures with vanishing traces not
   examined); two loops.

## Target (3): attack on EA's broken-phase identity
EA had filed nothing when read (twice). Tests made against the identity as EA states it
(k k Pi^AA + k Pi^Ah.W + W W Pi^hh + tadpole term = 0):
- Zero-momentum corner, logarithmic parts, exact (work/EB/s3.py): with beta_V the one-loop running potential at
  the D-term point, (t_a v).beta_V''.(t_b v) + (t_a t_b v).grad beta_V = 0 for all sixteen pairs, with one coupling
  and with both. The tadpole part is nonzero (11130233/80000 at the sample), so the identity FAILS without its
  tadpole term; with it, it holds. This is gauge invariance of beta_V (it lies in the span of the ten invariants,
  checked in the entity).
- My slope along the normal pair does not enter EA's identity at alpha = 0: t_a t_b v has no alpha component
  there (corrected in the fix round after EA: at a valley point with both doublets nonzero it has one). So EA's
  sharpened E1(b) (a tadpole along the flat normal pair) does not fire through the identity itself.
- What it does do: with both couplings the Goldstone directions t_a v acquire one-loop two-point entries with
  the alpha components (the normal pair and the charged pair), equal to minus the slope: e.beta_V''.(t_a v) =
  -grad beta_V.(t_a e). So the identity must be stated for the full matrix Pi^hh contracted with W_a, W_b, not
  for "the Goldstone self-energy" as a diagonal block; and for the pure D-term the expansion point alpha = 0 is
  not the one-loop vacuum once both masses are present (massless normal pair, nonzero slope).
- The fermion part needs only the couplings of the Goldstone directions, which at the stored vacuum are fixed by
  the masses under every pattern of item 2 (the stored chiral-couplings result); E1(a) should not fire. The
  pattern enters only through the physical heavy doublet, which the W/Z self-energies do not see at one loop.
- Open point for EA: the pure D-term linear field has a flat valley (B - A fixed, N free) along which M_W, M_Z
  vary; the identity should be stated at a point of the valley, and the valley's end alpha = 0 is singled out
  only by the phase symmetry that the second coupling breaks.

## Unexpected links
- The D-term relation as a boundary condition reproduces the supersymmetric leading-log Higgs-mass formula with
  the superpartner scale replaced by the matching scale, and the stored second-doublet scale (2.5 to 3.5 TeV,
  from B mixing) is in the range where that formula is near the measured mass. Two stored numbers from different
  subjects (flavour bound; tree relation m_h = M_Z) meet. Argued only.
- The bilinear kinetic form Q(dc), which the stored two-readings clause sets aside, comes back as a one-loop
  counterterm with weight conj(z).
- Bridge lead (E against G, scalar admixture of the gravitational source): not tested by computation. The only
  contact found: the curvature coupling xi_R of the doublets (stored open datum) would run with the same
  Y2 mixing matrix, so with both couplings a mixed curvature term Re(conj(z) Q) R would be needed as well
  (argued, by the same anomalous-dimension matrix; not computed).

## Proposed text for the open-problem record (op.qft-bosons-and-the-rung-field), to append to `known`
(9 December, one loop.) The D-term action is not closed under one-loop renormalisation: with
R = k_1 + k_2 + k_3 + k_10, zero on every D-term potential, the scalar and gauge loops give
16 pi^2 dR/dln mu = (3/2) g^4 + g^2 g'^2 + (1/2) g'^4 > 0, so W'' (or k_10) of the linear field is a counterterm
the theory needs and m_h = M_Z, m_pm = M_W hold at one scale at most
(\claimref{synthesis.one-loop-closure-of-the-rung-field-d-term-action-and-the-two-family-couplings}, given the
stored one-loop formula and the Krein premise). The family coupling is gauge invariant for four numbers; the
covariant completion leaves two, and two massive sectors at the stored vacuum need both; then the odd quartics
k_4..k_7 run with -24 S conj(y) ytilde on the D-term surface and the Hermitian kinetic form mixes with the
bilinear one, so the stored form (D-term, W, k_10, k_8, k_9, Hermitian kinetic term) is not closed either, and
the stored vacuum alpha = 0 has a one-loop slope along the normal pair.
Attack item one becomes: "The branch with a level: the finite one-loop potential with the full ten quartics and
both family couplings; whether the D-term relation is imposed at a matching scale (then m_h is a prediction);
the radiative stability of Q(c) = -H^2 at the vacuum."

## What the maintainer would change, exactly
1. open_problems.yaml, op.qft-bosons-and-the-rung-field: append the paragraph above to `known`; replace attack
   item one as above; add the new id to `entities`.
2. A dated note on synthesis.rung-field-quartics-run-to-strong-coupling-... clause (ii): "the branch
   k4 = .. = k7 = 0 is preserved for the coupling on c* alone; with both couplings it is not (new id, clause (iii))".
   No version change needed if added as a note.
3. A dated note on synthesis.rung-field-d-term-action-and-tree-masses-on-the-lift-locus Scope ("Loop corrections
   ... are not addressed"): point to the new id.
4. Nothing else. No status change, no assumes edge.

## Decisions for Leon
1. Krein premise: the new entity states it as a hypothesis in its text and reaches it through the pinned running
   result; no assumes edge was added. Add the edge, or leave as is?
2. Record W'' and k10 as forced counterterms (not optional additions) in the open-problem record?
3. The D-term relation at a matching scale: register it as a premise (then m_h becomes a prediction, to be
   computed with the full running; my leading-log estimate is not good enough to call), or leave the relation as
   a tree statement with no scale?
4. The exact constraint Q(c) = -H^2 against the one-loop slope (reading 3 of the proof): accept as a tuning, take
   the exact-constraint limit, or look for a symmetry (a family texture with tr(Y^dag Ytilde) = 0 and vanishing
   quartic traces) that forbids the odd quartics? The last is a concrete next problem.
5. Literature cited from memory in the entity's note (Haber-Hempfling; Okada-Yamaguchi-Yanagida; Ellis-Ridolfi-
   Zwirner 1991; Branco et al. Section 5): import as Facts or leave as prior art? No import was made in this run.
