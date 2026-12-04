# attack-HA (cluster H, constructive): the field-level double limit for the Dirac field on a collapse hole

Target: synthesis.premise-boundary-state-regular-at-the-edge (H_E), scope (2), through the attack item of
4 December in op.r-premises-external. Status of this file: written before computing; updated as work proceeds.

## Orientation (direct lookups)
- (H_E)@1 postulate; for collapse holes "supported, not implied" by the per-ray model theorem.
- synthesis.hadamard-state-gives-the-late-time-hawking-state-of-a-collapse-hole@1: (ii) Hadamard + (G) gives
  W_0 + bounded on each ingoing sheet N_c, hence (SL) at the crossing; (iii-a) scaling limit on ONE sheet;
  (iii-b) late times only in the per-ray model (T); (iii-c) the field: double limit, not proved.
- synthesis.scope-of-the-collapse-route...@1: (ii) no rigidly transported outgoing mover in a coupled channel
  (the pair of channel equations in the static gauge, couplings lambda W +- m sqrt f); (iii) mixing with late
  ingoing data at finite distance.
- synthesis.dirac-states-restrict-to-null-hypersurfaces...@4 (i): psi_H(F) = psi(iota_H F), iota_H the adjoint
  of the flux trace, a contraction on the solution space K; ||psi(Phi)|| = ||Phi||. So a statement about the
  field on two sheets is a statement about ||iota_{N'} F' - iota_N F|| in K: STATE INDEPENDENT.
- synthesis.horizon-channels...@2 (2), (4): channel equation, couplings ~ e^{kappa r_*}.

## The statement to prove (what "double limit" means, made precise)
Killing-transported mode: psi_{N_{c+tau}}(F), same profile in the Killing-invariant parameter U of the sheet.
Scaled mode: D_eps F. Wanted: for exterior profiles in a fixed channel,
  || psi_{N_{c+tau}}(D_eps F) - psi_{N_c}(D_{eps e^{-kappa tau}} F) ||  <=  C(eps) ||F||,   C(eps) -> 0,
UNIFORMLY in tau >= 0 and with no reference to the state. Then, with (ii) of the collapse theorem on N_c,
  lim_{eps->0} sup_{tau>=0} | omega(alpha_tau delta_eps A) - omega_0(A) | = 0,
so tau -> infinity first and eps -> 0 second gives the exterior null vacuum whatever the late ingoing data
(they enter through a term bounded in operator norm by C(eps)).

## Routes
R1 (problem's own; characteristic energy estimate). In null labels (u, v) of the static gauge the channel pair
   is d_v Phi_+ = q-coupled Phi_-, d_u Phi_- = q-coupled Phi_+ with |coupling| = q = (1/2) sqrt(lambda^2 W^2 + m^2 f).
   Backward Goursat problem from N_{c+tau} on the characteristic rectangle {u >= u_F, c <= v <= c+tau}, which lies
   wholly in the exterior within radius rho_0 of the horizon. Conservation d_v|Phi_+|^2 + d_u|Phi_-|^2 = 0 gives the
   leak through the outgoing side u = u_F  <=  ||F||^2 * 4 * int q^2 (x_0 - x) dx, and the integral is elementary in r.
   Then duality against an arbitrary solution (Green on the rectangle) + the flux inequality gives the norm bound.
   Delivers: the uniform estimate with explicit constants, massless AND massive, each channel. Needs: matching of the
   sheet's flux-trace field with the outgoing mover of the static gauge; flux inequality through a long achronal
   piecewise null surface; the region to the future of N_c near the horizon to be vacuum. Fails if: the leak integral
   diverges (it does not if q^2 ~ e^{2 kappa x}), or uniformity in tau is lost (the factor (x_0 - x) is the only place
   tau could enter; it is tau-independent because the rectangle is cut by u >= u_F, not by v).
R2 (another subject: Duhamel / Cook method on Killing-time slices, as in scattering theory of Dirac fields on
   Schwarzschild; Bachelot, Dimock-Kay, Melnyk: from memory). ||U(t)phi - U_0(t)phi|| <= int ||V U_0 phi||.
   Delivers the same exponent. Fails here: Killing-time slices run to the bifurcation region, which a collapse hole
   does not have; needs the eternal exterior. Rejected for the collapse setting; R1 is its characteristic form.
R3 (own; scaling-limit algebra / abstract). Show that the Killing flow on the scaling algebra at the crossing is the
   boost by Theorem killing-horizon-value-factor (geometric, on the horizon itself) and avoid dynamics off the
   horizon. Fails: the sheets N_{c+tau} are different surfaces; relating fields on them IS the dynamics; and on the
   future horizon itself the modes are the interior-exterior ones, not the exterior outgoing modes.
R4 (adversarial fallback): exhibit a non-decaying remainder (H1) by lower bound on the leak at fixed eps.

## Choice
R1. Reasons: stays in the exterior where the stored channel pair holds; state independent; gives exact rational
constants (the integrals of W^2 and f against dr_* are rational in r); covers m > 0.

## Kill conditions (pre-registered, before computing)
H1 (RUN.md): backscatter leaves a late-time remainder that does not decay, at fixed channel. Precise form used here:
   H1 FIRES if sup_{tau >= 0} of the norm difference above does not tend to 0 as eps -> 0 (i.e. the leak integral
   4 int q^2 (x_0 - x) dx is infinite or not o(1) as x_0 -> -infinity). H1 does NOT fire merely because the
   remainder at FIXED eps does not decay in tau: that is expected (scope entity (iii)) and will be recorded.
H1b: the conserved form is not positive, or the couplings are not norm preserving (then no L^2 estimate).
H1c: the bound is not uniform in the channel: expected (constant ~ |lambda|); recorded as scope, not a kill.
H1d: the matching (M) between the sheet's generator field and the static mover fails to be continuous at the crossing
   (then the channel estimate does not transfer to the stored scaling-limit theorem).
Numerical sanity (scratch only, floats allowed in scratch, never in the check): simulate the pair, compare leak
with the bound; if the simulated leak exceeds the bound, the algebra is wrong.

## Results (after computing)

### Kill conditions
- H1 NOT FIRED in the pre-registered sense. The remainder, taken uniformly in the Killing time, tends to zero as the
  mode is scaled into the crossing: leak <= L_0 = lambda^2 (rho_0 - 1) + 2 M^2 m_0^2 (rho_0^2 - 1), rho_0 the outer
  radius of the mode's support on its sheet. PROVED (channel level), exact rational constant.
- The expected weaker fact holds and is recorded: at FIXED rho_0 the remainder does not decay with Killing time
  (ARGUED in the entity's Reading; seen in a float simulation in scratch, /home/claude/scratch/HA/sim.py: leak about
  0.26 L_0 for a sin^2 profile, saturating by tau ~ 20M, lambda = 1, 2; massive case inside the bound). So "the
  late-time state of the field at a fixed distance is the Hawking state" is FALSE in general; the true statement is
  the limit of modes scaled into the crossing. This is the scope entity's reading, now with a proved bound.
- H1b not fired (the form is positive definite; couplings are isometries times w). H1c as expected: C ~ |lambda|,
  per channel only. H1d: not tested as a computation; the matching is exact in the static gauge (proved: the
  canonical projector of an ingoing sheet is (1 + s)/2 and the flux density is |Phi_+|^2 du dOmega), and the step
  from the stored scaling-limit theorem's gauge to the static gauge is the named hypothesis (G).

### What was established
PROVED (no hypothesis beyond the two pinned channel results):
 (i)  pair in null labels, d_v Phi_+ = (1/2) Theta(Phi_-) z, d_u Phi_- = -(1/2) Theta(Phi_+) z~; two conserved
      fluxes; same law off a channel after integrating over the sphere.
 (ii) canonical generator field of an ingoing sheet in the static gauge = outgoing mover Phi_+ in the label u.
 (iii) w^2 dr_* = (lambda^2/r^2 + m_0^2) dr / 4; w_1, w_2 rational; 4 w_2 = L_0.
 (iv) backward characteristic problem on [u_F, u_1] x [v_1, v_2]: leak^2 <= L_0 |X|^2, deviation <= L_0/sqrt2 |X|,
      duality bound with C = (L_0 + L_0^2/2)^(1/2); uniform in v_2 - v_1 and u_1. Massless and massive.
PROVED GIVEN (S), (A), (G):
 (v)  || psi_{N_{c+tau}}(F) - psi_{N_c}(D_{e^{-kappa tau}} F) || <= C(rho_0) ||F||, all tau >= 0, operator norm,
      state independent. This is (H0) of (H_E) for collapse holes in the horizon limit, with a rate.
PROVED GIVEN (S), (A), (G), (Had) and clause (ii) of the stored collapse theorem:
 (vi) lim_{eps -> 0} sup_{tau >= 0} | omega(alpha_tau delta_eps .) - omega_0(.) | = 0 on two-point functions and all
      monomials, finite sets of channels; state-dependent part decays as eps e^{-kappa tau}, state-independent part
      O(eps^{1/2}). The per-ray hypothesis (T) is not used.
ARGUED: non-decay at fixed distance; (A) for Schwarzschild exterior to the future of N_c; extension to transverse
profiles in the domain of the sphere operator.
NOT DONE: (G) as a stored result; uniformity in the channel; the eternal hole; anything about (Q) or ladders.

### Entity
synthesis.collapse-hole-dirac-modes-near-the-horizon-are-carried-between-ingoing-sheets (status proved, version 1).
Gates (lock 0): tp.lint 0 errors 0 warnings; tp.checkone 5 of 5 pass; tp.mutants all functions ok (no W413 after
pinning the constants check); check4 0 errors, 0 other findings, check result pass.
Pins all hold given nothing (get_claim derived.holds_given = [] for the four proved pins), so no circularity:
neither (R), (N+) nor (H_E) is in the past cone.
Transport-absent.

### Midpoint read of attack-HB.md
HB works on (Q) (entity synthesis.split-of-q-under-the-edge-premise-and-the-window-reading). No overlap with this
entity; at the time of reading HB's file held no attack on the double limit. HB's route 1 uses (H_E) as a premise;
this entity is what would stand behind (H_E) for collapse holes.

## Unexpected links
- The leak integral is exactly rational in r: w^2 dr_* is (lambda^2/r^2 + m_0^2) dr/4. The mass coupling m sqrt f
  vanishes at the horizon at the same rate as the centrifugal one, so the massive field needs no separate argument.
- (ii) gives clause (H0) of (H_E) a static-gauge reading: the carrier field on a sheet is the outgoing mover, and the
  boost weight 1/2 is the weight of du^(1/2). Possible use for the "smaller step" of the attack item (split out the
  boost computation premise-free): in the static gauge the Killing flow is the translation of t at fixed r, which
  shifts u; no connection term is needed.
- Cluster T (edge and collar): the bound is linear in rho_0 - 1, the collar coordinate. Nothing tested.
- Cluster S: nothing. The estimates are real-linear and use no grading.

## Proposed text for the open-problem record (op.r-premises-external; the maintainer's to add under "known")
(4 December 2026, later; the field-level late-time limit.) The attack item of 4 December is met in the following
form (\claimref{synthesis.collapse-hole-dirac-modes-near-the-horizon-are-carried-between-ingoing-sheets}). In each
channel of the sphere operator the stored channel pair of the Dirac field, massless or massive, has two conserved
fluxes in the null labels of the static gauge, and the part of an outgoing mode supported within the radius
$2M\rho_{0}$ that is not rigidly transported between two ingoing sheets has squared norm at most
$L_{0} = \lambda^{2}(\rho_{0} - 1) + 2M^{2}m_{0}^{2}(\rho_{0}^{2} - 1)$ times that of the mode, for every Killing time
(proved). Given the gauge covariance of the generator field and of the stored scaling-limit theorem (hypothesis (G),
which extends the gauge hypothesis of the collapse theorem to the rotation gauge) and two hypotheses on the collapse
geometry ((S): the near-horizon exterior to the future of the first sheet is the vacuum field; (A): achronality of
the null pieces used), the mode on a later sheet differs in operator norm from the dilated mode on the first sheet
by at most $(L_{0} + L_{0}^{2}/2)^{1/2}$ times its norm, whatever the state; and for a gauge-invariant quasi-free
state with the Hadamard form before the collapse the two-point functions of modes scaled into the crossing tend to
those of the null vacuum uniformly in the Killing time, the only state-dependent term decaying as
$\varepsilon e^{-\kappa\tau}$. The per-ray hypothesis (T) is not used. At a fixed distance from the horizon the
remainder does not decay with the Killing time and depends on the late ingoing data (argued); the bound is per
channel and grows with $|\lambda|$. Still open on this route: (G) as a stored result; the premise-free split of the
boost computation; a bound uniform in the channel. Transport-absent.
And in the attack list, replace the item of 4 December by its two smaller steps and "a bound uniform in the channel,
or a proof that none holds at fixed radius".

## What would make the target premise a theorem (the maintainer's change, exactly)
(H_E) is one postulate with two scopes. The change concerns scope (2) only.
1. In synthesis.premise-boundary-state-regular-at-the-edge, scope (2): replace "There (H_E) is supported, not
   implied ... the limit at the level of the field is open" by: "For the free Dirac field, read on the outgoing modes
   of finitely many channels scaled into the crossing, (H0) to (H3) are a theorem given the Hadamard form near one
   Cauchy surface, the gauge hypothesis (G) and the geometric hypotheses (S), (A)
   (Theorem synthesis.collapse-hole-dirac-modes-near-the-horizon-are-carried-between-ingoing-sheets (v), (vi)); at a
   fixed distance from the horizon the late-time state is within the bound of that theorem of the exterior null
   vacuum and depends on the late ingoing data."
2. To remove the postulate from the collapse case altogether the maintainer would (a) store (G) as a result (or adopt
   it as a named hypothesis of (R) for collapse holes), (b) accept (Had) for the series' state, which is the stored
   Hadamard deposit premise (HD) with propagation, (c) decide that "boundary modes" of a collapse hole MEANS the
   horizon-limit modes (the scaling algebra at the crossing). Then singularity.r-regularity-fixed-locus version 5
   could hold, for collapse holes, given (HD), (G), (S), (A) and the window reading, in place of (H_E).
   This is a change of strength, not only of kind: no invariance of the state and no late-time condition is assumed.
3. For the eternal hole nothing changes: (H_E) stays the premise there (its stationarity clause is an assertion).
4. What is NOT obtained: (H_E) as literally worded ("the late-time state ... is the restriction of a state on this
   carrier") for modes at a fixed distance. That statement is false for the field in general (late ingoing data).

## Decisions for Leon
1. Reading of "boundary modes" for a collapse hole: the modes scaled into the crossing (recommended; it is the only
   reading on which (H_E) is true of the field), with the bound of clause (v) stated for modes at finite distance.
2. (G): store the gauge covariance of the flux trace and of the scaling-limit theorem as a result (recommended; it is
   now a hypothesis of two entities), or keep it as a named hypothesis.
3. (A) and (S): keep as hypotheses on the collapse geometry (recommended), or store for a named collapse field (the
   null shell of the stored collapse results would do).
4. Whether (R) version 5's assumes edge to (H_E) is split by case (eternal: (H_E); collapse: (HD) + this theorem).
   New assumes edges are the maintainer's; none is declared in the entity.
5. Literature cited from memory in the entity's note (Fredenhagen and Haag 1990; Bachelot, Nicolas, Melnyk;
   Dimock and Kay): import as Facts or leave as prior art (recommended: prior art; nothing rests on them).
