# Referee RE (blind, gate lock 0): electroweak and Higgs

Entities:
- E1 = synthesis.one-loop-closure-of-the-rung-field-d-term-action-and-the-two-family-couplings (v1)
- E2 = synthesis.broken-phase-one-loop-slavnov-taylor-identity-of-the-two-doublets-in-the-thooft-feynman-gauge (v1, EA's)

Not read: findings/, work/. Read: REFEREE.md, BRIEF.md, RUN.md, both entities in full (entity.md, proof-main.tex,
check.py), the pinned premises' statements where a step depends on them.

## Verdicts
- E1: SOUND WITH FIXES (wording at technical/lay level, one overstatement in the technical text, one precision fix on the
  phase of z). The mathematics is right; I recomputed the D-term running and the fermion trace independently.
- E2: SOUND WITH FIXES (one misidentified zero mode in (ii); a check weakness in the projector helper; two citations).
  The general proof of (i) is correct step by step; I recomputed T(v) by hand from the formula.

## Gates run
- `tp.checkone`: E1 4/4 pass (about 10 s); E2 7/7 pass (about 16 s). `tp.lint`: both 0 errors, 0 warnings.
- All pinned versions are current: d-term@6, linear@5, lift-locus@5, conjugate-coupling@4, running@4,
  imported running formula@1 (imported), field-level BRST@1, one-loop ghost@1, chiral@1 (all proved).
- Past cone: E1 186 entities, 10 postulates; E2 200 entities, 9 postulates. The Krein-form postulate is in E1's cone
  (through the running result) and is named in E1's formal statement and one-liner. Neither entity is in its own cone
  (no circularity). The other postulates (slot-module hypothesis, rung-unit-second-free-number, the bit, minimal
  non-commutativity, superposition over the integers, continuum completion, p2/p3, indifference) enter through the
  pins that define the rung field and its D-term; no clause uses them beyond that definition.

## Perturbations (copies in verify/RE/<name>/check.py, one line changed each)
- e1p1: hypercharge of u^c from -2/3 to -1/2 in the fermion generators. Caught: the invariance check fails; the
  others pass, as they should (they do not use the fermion generators).
- e1p2: gauge term of gamma with 2 g^2 t t (gauge parameter 1) in place of Landau's 3. Caught: checks 2, 3, 4 fail
  (D-term running, closed family, closed forms with couplings, instance). Check 1 passes, as it should.
- e2p1: scalar part of the gauge-direction leg +W_a in place of -W_a (the sign error the extraction note records).
  Caught: the bosonic identity, the pieces and the extended-potential identity all fail.
- e2p2: Goldstone coupling of the Dirac vertex doubled on one leg. Caught: the Dirac doublet check fails; the bosonic
  checks pass.
- e2p3 (extra): tree point moved off the valley (zeta + 1/3). Caught (gradient nonzero in check 1, identity fails in
  check 2), but see check weakness W1: the failure of check 2 here is not a clean test, because the projectors are
  then built from wrong eigenvalues without any error.

## Recomputations (my own route, exact)
E1, point (1). Map to the standard two-doublet notation (Phi_1 = alpha, Phi_2 = conj(beta), real components of
kinetic coefficient one so A = 2|Phi_1|^2): k1 = lambda_1/8, k2 = lambda_2/8, k3 = lambda_3/4, k10 = lambda_4/4;
the D-term point is the supersymmetric tree point lambda_1 = lambda_2 = (s + t)/4, lambda_3 = (s - t)/4,
lambda_4 = -s/2 (s = g^2, t = g'^2). With the standard one-loop two-doublet equations (from memory, used only as an
independent cross-check):
16 pi^2 beta_lambda1 = s^2 + t^2, beta_lambda3 = s^2 - st + t^2, beta_lambda4 = 4 s^2 + 5 st, so
beta_k1 = (s^2 + t^2)/8, beta_k3 = (s^2 - st + t^2)/4, beta_k10 = s^2 + (5/4) st and
16 pi^2 R' = (3/2) g^4 + g^2 g'^2 + (1/2) g'^4. Agrees with (ii) and with the check's field computation.
Fermion part by hand: tr(M_F M_F^dag)^2 = 6(|p|^4 + |r|^4 + 2|eps(conj p, r)|^2) with eps(conj p, r) =
(|y|^2 - |yt|^2) eps(conj alpha, beta) and |eps|^2 = AB - |Q|^2: reproduces every coefficient of (iii), the
-24 Re(z^2 conj Q^2) (so kappa' gains -24 z^2), -24 S (A + B) Re(z conj Q), and R' loses 12 S^2 + 24|z|^2.
Normalisation of the top term: with m_t = |yt| v, -6|yt|^4 in beta_k2 is the standard -6 y_t^4 in beta of the SM
quartic. Reading (2) numbers: 3 m_t^4/(pi^2 v^2) = about 4500 GeV^2, m_h = 125 GeV needs ln(mu0/v) = 1.6,
mu0 = 1.25 TeV; mu0 = 2.5 to 3.5 TeV gives 136 to 142 GeV. As stated (and labelled argued, from memory).
E1, point (3): beta_b for b = 2k1 - k3 (coefficient of m^2) is st/4 at the D-term point (used below).
E2: T(v) from the formula, by hand. Vector part (3/2) tr(P_m d_v M^2) = 3 m^2 mult_m. Scalar part: V''' (v) =
2 Hess(v) - 2 H2 with H2 = -g'^2 zeta D^2 mu_Y = (3/8) diag(1, -1) at g = 3/5, g' = 4/5, v = (1, 2), zeta = -75/64;
tr(P_m Hess) = m^2 (mult_m - number of Goldstones at m); tr(P_m diag(1, -1)) = 6/5, 0, -6/5 on the masses 0, M_W^2,
M_Z^2. Result: T(v) = -9/20 A(0) + 18/5 A(M_W) + 109/20 A(M_Z). Agrees with (ii); and (g^2/4) T(v),
((g^2 + g'^2)/4) T(v) reproduce the stated W and Z remainders.
E2 (iv) by hand: the four pieces (vector (v^2 + a^2)<k l k l'>_0 + (v^2 - a^2) m^2 Q(k); each mixing -8 a^2 m^2 Q(k);
Goldstone 8 a^2 m^2 (Q(k) - D - D'); tadpole 16 a^2 m^2/D) are right, and the vector piece's one-line terms cancel in
the normal form (D'/D + D/D' - 2 = Q(k)(1/D + 1/D') modulo odd terms).

## E1: proof steps and findings
(i) Invariance of the four terms (hypercharges 1/6 + 1/2 - 2/3 = 0 and 1/6 - 1/2 + 1/3 = 0), the entries at a rung-4
point and the ratio H^2/lambda^2 with one coupling: correct, checked.
(ii) Substitution into the stored closed forms: correct (recomputed above). The closed three-parameter family and its
symmetry reason (the phase alpha -> u alpha and the conjugation): correct.
(iii) Fermion trace, Y2 and the term phi.Y2.grad V: correct line by line (block form, Lagrange identity,
delta Q = 12 S Q + 12 z (A + B)).
(iv) (a) slope -lambda^3 Re(w_B conj(eps)): correct; the check's five-point stencil is exact for a quartic. (b) Y2 as
the fermion part of the field-strength renormalisation mixing N(dc) with Re(conj(z) Q(dc)): standard (kinetic mixing
of a two-doublet model whose doublets both couple to the same fermions). (c) follows from (i).
Readings (Higgs mass near 125 GeV at a matching scale; Q(c) = -H^2 tuning): labelled argued, kept out of the formal
statement, measured values flagged from memory. Point (4): yes.

Findings:
E1-1 (point (1), hypothesis naming). (L) and the Krein premise are named in the formal statement and the one-liner,
  not in the technical or lay text. Fix, technical, first paragraph, replace "The result evaluates the stored one-loop
  formula for the running of the potential on that potential, exactly." by "The result evaluates the stored one-loop
  formula for the running of the potential (hypothesis (L), the imported general formula, with its gauge terms held
  under the Krein premise) on that potential, exactly." Fix, lay, after "This result asks whether the rule survives the
  first quantum correction." add "It uses the standard formula for that correction, taken from the literature and
  assumed for the series' field, not derived in the series."
E1-2 (overstatement, technical). "and the two tree relations hold at one scale at most" is stronger than shown. Shown:
  R = 0 (the relation behind m_h = M_Z) is not preserved, since R' > 0 at every D-term point (scalar and gauge loops).
  Not shown: that R cannot return to zero later along the flow (R' is only computed on the surface), nor anything for
  the second relation b = g'^2/8 (m_pm = M_W): beta_b = st/4, so d(b - g'^2/8)/d ln mu = (st/4 - b_Y t^2/8)/16 pi^2
  for 16 pi^2 dg'^2/d ln mu = b_Y g'^4, which is not shown nonzero and vanishes at s = b_Y t/2. Replace by: "so the
  relation behind m_h = M_Z is not preserved by the running: wherever it holds, the one-loop flow leaves it; the
  relation behind m_pm = M_W is discussed in the proof's readings only."
E1-3 (scope of "not closed" with matter). Technical and one-liner draw "the D-term action is not closed under
  renormalisation" from the scalar and gauge loops; with the family coupling (ii) gives R' = (3/2) g^4 + g^2 g'^2 +
  (1/2) g'^4 - 12 S^2 - 24|z|^2, which vanishes on a hypersurface of couplings (and is negative for a top-like
  coupling). The conclusion stands for generic couplings. Add to (ii) after "... - 24|z|^{2} there": "which vanishes
  only on the hypersurface 12S^{2} + 24|z|^{2} = \tfrac32 g^{4} + g^{2}g'^{2} + \tfrac12 g'^{4} of the couplings, so
  off it the surface is not preserved either."
E1-4 (point (2), the phase of z). (i) says the two masses "leave the phase of z free". True as a statement about what
  the stored structures fix, but on the pure D-term the phase is not physical: the rephasing alpha -> u alpha,
  beta -> v beta (a symmetry of V_D, which depends on Q only through |Q|), with q, u^c, d^c rephased so that
  y_u = y_d and yt_u = yt_d stay equal (possible for every u, v: it needs only e^{I4(b - c)} = v/u for the phases b, c
  of u^c, d^c), sends z -> uv z and Q -> uv Q. So z can be made real; it is physical only relative to a term that
  fixes the phase of Q: k8, k9 (kappa, through arg(z^2 conj kappa)), the coefficient of Re Q, or the constraint
  Q = -H^2 of the stored extension. Fix, (i), replace "they fix the two moduli and leave the phase of $z$ free." by
  "they fix the two moduli; the phase of $z$ is not fixed, and it is physical only relative to the terms that fix the
  phase of $Q$ ($k_{8}$, $k_{9}$, the coefficient of $\operatorname{Re}Q$, the constraint $Q = -H^{2}$): on the pure
  D-term a rephasing of $\alpha$, $\beta$ and of the fermions that keeps the covariant completion takes $z$ to
  $uvz$." The results of (iii), (iv) are unaffected (the slope is nonzero for every phase).
E1-5 (basis remark, optional). "outside the stored form" for the bilinear kinetic term and k4..k7 is relative to the
  series' basis (alpha on v_a, beta on w_a, Q = c^2 fixed). In two-doublet language a change of doublet basis can
  remove the kinetic mixing; such a change does not preserve Q, so the statement is right in the series' variables.
  One clause in (iv)(c) would pre-empt the objection: "(in the series' variables; a change of doublet basis that
  removes the mixing does not preserve $Q(c)$)".
E1-6 (title, optional). "One-loop closure of ..." names the question but reads as a positive result; the result is
  non-closure. Suggest "One-loop renormalisation of the rung field's D-term action and the two family couplings".
E1-7 (cone). Add to the extraction note: "The postulates of the past cone other than the Krein premise enter through
  the pins that define the rung field and its D-term action and are used by no clause."

## E2: proof steps and findings
(i) Checked every step: the two derivatives of the invariance identity; K R = -Sigma - F^T M and (2); the variation
of (1/2) Tr ln K reduced to -Tr rho - Tr[K^{-1} F^T F rho]; the ghost variation; the closure rho(eps) R_eps' -
rho(eps') R_eps = R_[eps, eps'] (I verified the vector part: f(grad eps' eps - grad eps eps') = grad of the bracket);
traces of antisymmetric matrices zero; (3) linear in S'; first order with B = r(eps') where S''(0) r(eps') = 0; the
scalar part of rho(eps) r(eps') is theta_a theta_b v at zero momentum. Correct. Hidden hypotheses: none beyond (R),
(Sh), stationarity of v, orthogonal representation and totally antisymmetric f, all named. The connected-function
reading needs M_s^2 invertible, said.
(ii) The check is a genuine diagram computation (vertices from the density, spectral projectors, normal form), not a
restatement; the tadpole it adds is the diagrammatic one, compared separately with the formula. Point (5): 1PI form at
a named point (the tree point v, a point of the valley), tadpole term explicit, the whole scalar matrix on the
Goldstone legs (all internal states), exact coefficients: yes.
(iii) Line identity, the telescoping, the grade argument for the constant and for the odd term, tr[S Y(W_a)] = 0:
correct; the check verifies the integrand identity pointwise at two momenta for all sixteen pairs and two choices of
the eight free couplings. Chiral loops included: yes; the stored -8 a^2 m^2 defect cancels (iv), recomputed.
(v) Values computed; the family-point Dirac statement is a reading (argued), not checked here.

Findings:
E2-1 (error in (ii), the second zero mode). "0 (two: the normal pair, the valley direction (v_2, v_1) and its
  J-partner)" with J phi = phi e12 on both doublets as the formal statement defines it: at v = (1, 2) the J-partner
  (0, 2, 0, 0, 0, 1, 0, 0) is not a null vector of M_s^2 (it overlaps the neutral Goldstone direction, which is
  (0, 2/5, 0, 0, 0, 4/5, 0, 0) for Y); the null vector is (0, 2, 0, 0, 0, -1, 0, 0), J on phi_1 and -J on phi_2, which
  is the J-partner in the linear field's variables (phi_2 is the conjugate of beta). Computed exactly in
  verify/RE/probe/probe.py. At the family point (v_1 = 0) the two agree. The check tests only Hess(J flat) = 0, which
  holds on the whole plane. Fix, (ii): replace "the valley direction $(v_{2}, v_{1})$ and its $J$-partner" by "the valley
  direction $(v_{2}, v_{1})$ and its partner $(Jv_{2}, -Jv_{1})$ (the $J$-partner in the variables $\alpha$, $\beta$)".
  Add to check 1: `alt = flat_j[:4] + [-x for x in flat_j[4:]]` and require M_s^2 alt = 0.
E2-2 (check weakness W1). `projectors()` asserts sum_m P_m = 1 and sum_m m P_m = M, but both hold for every matrix
  M by Lagrange interpolation, so they do not test that the given eigenvalues are the spectrum. In the checks the
  spectrum is verified separately for the valley point (check 1) and the extended family point (check 5), but not for
  the pure-D-term family point used in check 4 (I verified it: multiplicities (2, 4, 2) and (1, 2, 1), so the stated
  values are right). Fix: in `projectors`, assert P_m P_m = P_m for each m (or assert the multiplicities in check 4).
E2-3 (citations). (v) Reading, "(a doublet with both members massive there needs both family couplings)" is clause (i)
  of E1, and E1 (iv)(a) is the logarithmic form of the same tilt at alpha = 0. Cite
  \claimref{synthesis.one-loop-closure-of-the-rung-field-d-term-action-and-the-two-family-couplings} there (lineage or
  text; not a pin, the reading is argued). In "Not claimed", the regularisation of chiral loops beyond (Sh): name the
  stored result that dimensional continuation with I4 as the gamma-5 needs finite symmetry-restoring counterterms
  (synthesis.chiral-abelian-loops-with-i4-as-the-bmhv-gamma5-need-finite-symmetry-restoring-counterterms, cited in the
  pinned one-loop entity), so a reader sees that (Sh) for the Dirac part is an assumption the stored continuation does
  not meet without those counterterms.
E2-4 (cone). As E1-7: add "The postulates of the past cone enter through the pins that define the doublets and the
  D-term potential and are used by no clause; (i) holds for every invariant potential."

## Overlap and consistency between the two
No duplication: E1 is the running of the potential (renormalisation of the quartics and the field), E2 the
Slavnov-Taylor identity of the two-point functions. They agree where they meet: E1 (iv)(a) (slope of the running
potential along the normal pair at alpha = 0 with both family couplings) and E2 (v) (tadpole along the valley, which is
the normal pair, and the Dirac couplings breaking the reflection at the family point) describe the same tilt; E1 (i)
supplies E2's statement that both family couplings are needed. Both say the Yukawa pattern is not fixed by the store
(E1: four numbers, two after the completion; E2: an 8-dimensional affine space of equivariant maps at fixed masses for
one quark-like doublet, the identity insensitive to it) and both say the kill condition E1 does not fire for the
identity while E2's (renormalisation) fires for the D-term form. One remark for a reader: E2's identity is for the
regularised one-loop expressions under (Sh); a renormalised form at the pure D-term point needs the counterterm in R
that E1 shows is outside the D-term form. Neither entity contradicts the stored chiral result (it says no gauge or ghost
loop removes the defect, which belongs to the Goldstone sector; E2 shows the Goldstone sector does).

Literature: both flag their prior art as cited from memory and claim no novelty; transport-absent in both, stated.
