# attack-HB (run 2026-12-04-known-solutions): cluster H, angle B

Targets: op.r-premises-external, op.null-positivity-curved-horizons. Assigned: the uniform-in-channel bound for
collapse holes (import the rigorous Dirac result if verified and say what it reaches); whether (S), (A) can be
discharged for a named collapse field; attack HA.
Sections 1 to 3 written before any computation or literature lookup.

## 1. Orientation (direct lookups)
- synthesis.collapse-hole-dirac-modes-near-the-horizon-are-carried-between-ingoing-sheets@1 (the earlier run's
  entity): per channel, leak bound L_0 = lambda^2 (rho_0 - 1) + 2 M^2 m_0^2 (rho_0^2 - 1), operator-norm bound
  C = (L_0 + L_0^2/2)^(1/2); sums of channels by the triangle inequality, c_F = sum_j C_j ||F_j||. "Not claimed:
  uniformity in the channel: C grows as |lambda|". Hypotheses (G), (S), (A), (Had).
- synthesis.dirac-states-restrict-to-null-hypersurfaces-...@4: the flux trace is a contraction; isometry (Iso) is
  proved only on light cones near the vertex and flat null planes. So lower bounds on field differences need (Iso).
- The store's only named collapse field is the null-shell (Vaidya) field of
  synthesis.collapse-in-vacuum-regular-at-future-horizon-selects-hawking-temperature: flat for v < v_0,
  Schwarzschild (Painleve-Gullstrand gauge) for v > v_0. It is not smooth on the shell; the collapse theorem's
  setting asks for a derived metric smooth on O.
- Literature to verify before any import (from memory at this point): D. Haefner 2009, Creation of fermions by
  rotating charged black holes (Dirac, collapse to Kerr-Newman); F. Melnyk 2004, The Hawking effect for spin 1/2
  fields (spherical, charged); A. Bachelot 1999 (scalar). Fredenhagen-Haag 1990 (scalar, Hadamard-type condition).

## 2. Routes
1. The problem's own: sharpen the per-channel estimate. The channel solutions of different sphere eigenvalues are
   orthogonal in both fluxes, so the squared bounds add: expect ||psi_{N_{c+tau}}(F) - psi_{N_c}(D F)||^2 <=
   sum_j min(C_j^2, 4) ||F_j||^2 <= 2 [ (rho_0 - 1) ||T F||^2 + 2 M^2 m_0^2 (rho_0^2 - 1) ||F||^2 ] (a graph-norm
   bound, uniform over channels), and by dominated convergence the double limit for EVERY square-integrable
   transverse profile, uniformly in tau, without a rate. Needs: orthogonality of channels in the leak. Fails if the
   leaked movers of two channels are not orthogonal on the sphere.
2. From outside (the standard solution): import the rigorous Hawking-effect theorem for Dirac fields and compare
   scope: which state, which geometry, which limit (fixed distance or scaled), all channels or one. Delivers the
   all-channel late-time limit for one named state. Fails (H1) if its hypotheses (a star boundary, a particular
   initial state, asymptotic flatness, Kerr-Newman exterior) are not the store's.
3. Own, adversarial: prove that NO operator-norm bound uniform in the channel exists (so the graph norm is needed):
   a lower bound on the leak at fixed lambda^2 (rho_0 - 1) from the first-order term of the Volterra series, with
   the second-order remainder bounded by the stored estimate; then ||phi_+(v_1) - X|| >= (leak/2)||X||.
4. (S), (A): show (A) is a consequence of a slightly stronger form (S') of (S) (a neighbourhood of the closed
   exterior to the future of N_c carries the Schwarzschild field), by monotonicity of v, of u in the exterior and
   of r inside the horizon along future causal curves; then (S') for the stored null-shell field (every c > v_0,
   rho_1 = infinity). Fails if a causal curve can leave and re-enter the exterior region.
Chosen: 1 + 3 + 4 in one derived entity (they are one statement: what the transport bound is across channels and
when its geometric hypotheses hold), with 2 as an imported Fact that the entity compares against. Reason: 1 and 3
together settle the assigned question in the store's own variables; 2 alone would import a theorem whose state and
geometry differ.

## 3. Kill conditions (registered before computing)
- HB1 (against route 1): leaked movers of distinct channels are not orthogonal, or the sum over channels of
  min(C_j^2, 4)||D_eps F_j||^2 does not tend to zero. Then only the triangle-inequality bound stands.
- HB2 (against route 3; if it fires the earlier entity's "not claimed (2)" can be removed): the first-order leak at
  fixed delta = lambda^2 (rho_0 - 1) tends to zero as rho_0 -> 1, or is dominated by the remainder. Then a uniform
  operator-norm bound may exist.
- HB3 (against route 4): (A) fails for some field satisfying (S'), or the null-shell field fails the collapse
  theorem's setting (smoothness). The second half is expected to fire: then the residue is smoothness, stated.
- H1 (the run's): the imported theorem needs a hypothesis the store cannot supply. Expected to fire in part
  (initial state and star model); to be stated exactly after reading the source.

## 4. Continuation (resumed after the earlier session stopped; plan kept, refined before computing)
Refinements, written before the checks were run:
- Route 1 does not need the orthogonality of the leaked movers against an arbitrary solution: in the Green
  identity of the stored (iv)(e) only the carried solution phi of the data X = sum_j X_j enters on the data side,
  and phi = sum_j phi^(j) with phi^(j) in the lambda_j eigenspace of the sphere operator. What is needed is that
  eigenspaces of distinct eigenvalues are orthogonal in L^2(du dOmega), i.e. that the sphere operator
  T~ Phi = s (K Phi) gamma_0 is symmetric. Plan: prove <X, T~Y> - <T~X, Y> is a divergence on the sphere from
  gamma^a s gamma_0 = gamma_0 s gamma^a (a = 2, 3), checked exactly. Then ||Delta F|| <= ||C(T~) F|| for finite
  sums, and with the norm-2 bound on the channels where C > 2, ||Delta F|| <= sqrt2 ||min(C(T~), 2) F||
  <= 2 [(rho_0 - 1)||T~F||^2 + 2 M^2 m_0^2 (rho_0^2 - 1)||F||^2]^(1/2). The double limit for every profile in the
  closed span of the channels follows by splitting off the high channels (norm-2 bound) instead of by dominated
  convergence; the state-dependent term is clause (ii) of the stored collapse theorem, which already holds for all
  of L^2 x K.
- Route 4 is carried out for a named smooth field: the Vaidya field h(a) = a + (m(v)/r)(a.l) l, l = gamma_0 - e_r,
  v = t + r, m smooth, nondecreasing, 0 for v <= v_0, positive after, M for v >= v_1, with v_1 - v_0 < 4M (fast
  accretion). Claims to prove: t is a time function and every causal vector of the derived metric is causal for
  the flat one; O = (field's domain) minus the closure of the causal future of the onset point is globally
  hyperbolic with Cauchy surface {t = t_0}, t_0 < v_0; O contains {v >= v_1, r > r^} for some r^ < 2M; (S) holds
  for every c > v_1 with rho_1 infinite; (A) holds (v strictly increasing on timelike curves, r <= 2M future
  invariant for v >= v_1, u strictly increasing on timelike curves in the exterior).
  Kill condition HB3 (restated): the onset singularity of the smooth field is visible from the exterior near the
  horizon (then O cannot contain the region of (S)), or (A) fails.
- Route 2: Haefner 2009 verified (arXiv math/0612501, Theorem 1.1); to be imported as a Fact and compared.
  Non-vacuity of (Had) for the named field: Gerard and Stoskopf (arXiv 2108.11630, Theorem 7.2: pure Hadamard
  states of a Dirac operator exist on every even-dimensional globally hyperbolic spacetime with a spin structure;
  states are gauge-invariant quasi-free by their Definition 3.3 and Hadamard by the wave front condition of their
  Definition 3.6). To be imported as a Fact.
- Route 3 (lower bound) is reduced to a Reading (argued): the first-order leak of a profile constant in u over
  an interval of length l, near the horizon, is about 2 (1 - e^(-x))^2 / x times L_0 ||X||^2, x = l/(8M), up to
  0.81 L_0 ||X||^2, so the bound of (iv)(b) is sharp in its scaling and is not uniform in the channel at fixed
  rho_0. Turning this into a lower bound on the operator norm needs the isometry (Iso) of the flux trace on the
  sheets, which the store does not have; so it is argued, and HB2 is not decided.

## 5. Results (labelled)
Filed (all gates clean: lint 0/0, checkone 6/6, mutants ok on every function after pinning tallies, check4 pass):
- DERIVED synthesis.collapse-hole-transport-bound-over-all-channels-and-a-smooth-collapse-field (v1, proved):
  (i) the sphere operator T~ = s K(.) gamma_0 is symmetric on the sphere: <X, T~Y> - <T~X, Y> is the sphere
      divergence of b_a(X, Y) = <X~ gamma_0 s gamma^a Y>_0, from gamma^a s gamma_0 = gamma_0 s gamma^a (PROVED,
      COMPUTED); so channels are orthogonal in every flux. HB1 NOT FIRED.
  (ii) given (S), (A), (G): ||Delta_tau F|| <= ||C(T~)F|| and <= sqrt2 ||min(C(T~), 2) F||
      <= 2 ((rho_0 - 1)||T~F||^2 + 2 M^2 m_0^2 (rho_0^2 - 1)||F||^2)^(1/2), for every F in the closed span of the
      channels (PROVED). The middle bound is finite for every F and tends to 0 under scaling into the crossing.
  (iii) given also (Had): the double limit (uniform in Killing time) for EVERY profile of every channel, with rate
      O(eps^(1/2)) in the graph norm of T~ for the transport part; two-sheet functions and monomials (PROVED). The
      stored "not claimed (2)" (uniformity in the channel) is answered: uniform in the graph norm and, without a
      rate, on all of L^2; not as an operator norm.
  (iv) (A) follows from (S) and (V): a global advanced time strictly increasing on timelike curves with the part
      v > v_1 inside the Schwarzschild region (PROVED).
  (v) the smooth null-dust (Vaidya) field, Kerr-Schild form hb(a) = a + (m(v)/r)(a.l) l, m smooth, fast accretion
      v_1 - v_0 < 4M: t is a time function, derived cones inside flat ones (COMPUTED); O = domain minus the closed
      causal future of the onset point is globally hyperbolic with Cauchy surface {t = t_0}, and contains
      {v >= v_1, r > r^}, r^ < 2M (PROVED, classical causal theory cited from memory); (S) with rho_1 infinite and
      (A) hold; Kerr-Schild to Painleve-Gullstrand by T = t + h(r), h = 4M(x - ln(1 + x)) (COMPUTED); Hadamard
      states exist (imported). So for this collapse hole (H_E) in the scaling form holds for all channels given (G)
      alone. HB3: first half not fired; second half fired for the stored null-shell field (not smooth), resolved.
  Reading (ARGUED): the bound L_0 of the leak is sharp in scale (first-order leak up to ~0.81 L_0 ||X||^2 for a
      profile constant in u), so no channel-uniform operator-norm bound comes from this method; a proof needs the
      isometry (Iso) of the flux trace on the sheets. HB2 not decided rigorously (not fired at the argued level).
- IMPORTED synthesis.imported-haefner-hawking-effect-for-dirac-fields-in-a-collapse-to-kerr-newman (Haefner 2009,
  Mem. SMF 117, arXiv math/0612501, Theorem 1.1; read on arXiv and Numdam). What it reaches: the late-time limit of
  the collapse vacuum on time-translated test spinors at a FIXED position, all angular momenta, charged massive
  Dirac, Kerr-Newman: KMS at kappa_+/(2 pi) with chemical potential on 1_{R+}(P^-) (from the horizon), vacuum on
  1_{R-}(P^-) (from infinity). H1 FIRED for it as a proof of (H_E): it needs a star with a timelike boundary and an
  MIT boundary condition, one particular initial state (the static star's vacuum), and the surface asymptotics; its
  object is the fixed-position limit with backscatter, not the scaling limit. Consistent with the store where both
  speak (checked: at a = Q = 0, eta = 0 and kappa_+ = 1/(4M)).
- IMPORTED synthesis.imported-gerard-stoskopf-dirac-hadamard-states-exist-on-globally-hyperbolic-fields (Gerard and
  Stoskopf, arXiv 2108.11630, Theorem 7.2, Defs 2.3, 3.3, 3.6): existence of pure gauge-invariant quasi-free
  Hadamard states of a Dirac operator (mass allowed) on every even-dimensional globally hyperbolic spacetime with spin
  structure. Used for non-vacuity of (Had) on the named field.
- references.yaml: appended Haefner2009, GerardStoskopf2022 (keys checked absent first).

## 6. Attack on HA (read at midpoint and again before filing)
HA filed synthesis.gauge-covariance-of-the-generator-field-and-of-the-hadamard-scaling-limit ((G) proved) and
synthesis.h-e-on-the-eternal-hole-from-the-hadamard-condition-in-a-kruskal-gauge.
1. DEFECT (computed, work/HB/unit_on_generator_fibre.py): clause (i) of the gauge-covariance entity says the fibre
   E_k = even/ker(k.) is a Hilbert space over span{1, I_4} because "I_4 commutes with every P(t, k)", i.e. with I_4
   acting by left multiplication. For m_0 > 0 left multiplication by I_4 is not a symmetry of the Dirac-Hestenes
   equation D psi I sigma_3 = m_0 psi gamma_0 (it maps solutions of mass m_0 to mass -m_0; checked on a rest-frame
   plane wave: psi0 solves, psi0 I sigma_3 solves, I_4 psi0 does not), and on E_k left I_4 and right I sigma_3 differ
   (k(I_4 X - X I sigma_3) != 0). So the trace from solutions to E_k is complex-linear only if the unit acts on E_k by
   right multiplication by I sigma_3 (Hestenes' unit, which preserves ker_k and commutes with every P(t, k));
   store/conventions.md ("Where the unit stands") already says left and right I_4 agree only on even elements and
   that on a massive Dirac line Hestenes' unit is the right factor I sigma_3, not identified with I_4. Fix: state that
   the abstract unit of the kernels acts on E_k as right multiplication by I sigma_3; the maps T_U (left
   multiplication by rotors) commute with it, so (ii) to (vii) survive unchanged. Verdict suggested: SOUND WITH FIXES.
   The same identification should be checked in the eternal-hole entity's clause (iii) parenthesis ("a rotation about
   k acts on E_k as a phase in span{1, I_4}").
2. Consequence clause of the gauge-covariance entity ("those theorems hold with (G) deleted"): agreed for the
   collapse theorem and the transport theorem; my entity keeps (G) as a named hypothesis so that it does not depend on
   an unaccepted sibling; repointing is a decision for Leon (below).
3. Eternal-hole entity clause (vi) (collapse holes, assembly) states the result for finitely many channels given
   (Had), (S), (A): my entity strengthens it to all channels and supplies (S), (A), (Had)-existence for a named field;
   no duplication (different statements), but the maintainer may want (vi) to cite mine for "all channels".
4. KV (existence of a Killing-invariant Dirac Hadamard state across the bifurcation sphere): I searched once more and
   found only scalar results (Sanders 2015, arXiv 1310.5537; Gerard 2016/2018, arXiv 1608.06739, 1806.07645) and the
   Dirac Unruh state of Gerard-Haefner-Wrochna (exterior and interior, not across the bifurcation sphere). Agree with
   HA: open for Dirac. Note: on the collapse side my Gerard-Stoskopf import gives existence of Hadamard states, but not
   of invariant ones, which is what the collapse route does not need.
5. Eternal-hole clause (i): the field is defined on the image of {X^2 - T^2 > -1}, as stated; the left exterior's
   infinity is squeezed onto rho -> 0. No defect found. Clause (iv) (isometry of the flux trace on the whole horizon
   from the local CAR at the edge and the Killing flow) is plausible; it uses that profiles on distinct generators
   anticommute (spacelike separation) to patch the sphere, which the proof should say.

## Unexpected links
- HA's isometry of the flux trace on the whole eternal horizon (its clause (iv)) is exactly what my Reading needs to
  become a theorem on that geometry: with (Iso) on the sheets, the first-order leak computation gives a lower bound
  on ||Delta_tau|| per channel at fixed lambda^2 (rho_0 - 1), i.e. no channel-uniform operator-norm transport bound.
  On collapse sheets (Iso) is still open.
- The fixed-position thermal limit of the standard theorem (Haefner) is the store's open "flux at infinity and
  greybody factors" item: it is proved there for the Dirac field with the vacuum on incoming data, so the store's
  Reading (a) (fixed distance depends on later ingoing data) is the same statement with the incoming state left free.
- Gerard-Stoskopf existence also makes (Had) satisfiable for every smooth globally hyperbolic collapse, which bears on
  the W cluster's and C cluster's use of Hadamard hypotheses on collapse fields.

## Proposed text for the open-problem record (op.r-premises-external)
"Collapse holes, scaling form: for the free Dirac field the late-time state of the exterior outgoing modes scaled
into the crossing is the exterior restriction of the null vacuum for every profile of every channel, uniformly in
Killing time, given (Had), (S), (A), (G) (synthesis.collapse-hole-transport-bound-over-all-channels-and-a-smooth-
collapse-field (iii)); for a smooth null-dust collapse with v_1 - v_0 < 4M, (S), (A), the setting and the existence of
Hadamard states hold, so only (G) remains, which the gauge-covariance theorem filed alongside proves. Remaining: an
operator-norm bound uniform in the channel is not available (argued; needs isometry of the flux trace on the sheets);
the fixed-distance statement and the flux at infinity are not covered (the standard theorem, Haefner 2009, covers the
latter for a star with an MIT boundary and the static vacuum, imported as a Fact); fields other than Dirac."

## What would make the target premise a theorem (the maintainer's change, exactly)
For collapse holes, scope (2) of synthesis.premise-boundary-state-regular-at-the-edge (H_E) becomes a theorem in the
scaling form for all channels once (G) is discharged: accept synthesis.gauge-covariance-of-the-generator-field-and-of-
the-hadamard-scaling-limit, then bump this entity to v2 pinning it and deleting (G) from (ii), (iii), (v)(e); then
(H_E) for the smooth null-dust hole holds for every gauge-invariant quasi-free Hadamard state with no hypothesis left,
and for a general collapse hole given (Had), (S), (A) (or (S) and (V)). The premise record's collapse scope can then
point at clause (iii) here; the eternal-hole scope is HA's.

## Decisions for Leon
1. Accept the two imported Facts (Haefner 2009 Theorem 1.1; Gerard-Stoskopf Theorem 7.2), both looked up this session
   (URLs in their notes). Recommendation: accept; the first as comparison only, the second as used.
2. After the gauge-covariance entity is accepted, repoint this entity to it and delete (G) (v2). Recommendation: yes.
3. Whether op.r-premises-external records the collapse case of (H_E), scaling form, as met for all channels (text
   above). Recommendation: yes, with the stated residue.
4. Whether "not claimed (2)" of the stored transport theorem is repointed to clause (ii) here. Recommendation: yes.
5. The unit on the generator fibre (attack item 1): a store-level point. Recommendation: in the gauge-covariance
   entity, and wherever the generator field of the massive Dirac field is given a complex structure, the unit acts as
   right multiplication by I sigma_3; never as left I_4 for m_0 > 0.
Cited from memory (not imported): classical causal theory (Hawking-Ellis ch. 6, Geroch), elliptic regularity of the
sphere operator's eigenfunctions, Vaidya 1951 and its onset singularity, the Kerr-Newman radii and surface gravity,
Melnyk 2004 and Bachelot 1999.
