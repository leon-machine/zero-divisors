---
id: synthesis.collapse-hole-transport-bound-over-all-channels-and-a-smooth-collapse-field
kind: claim
version: 1
title: 'Collapse hole: the transport bound over all channels, and a smooth collapse field'
status: proved
region: synthesis
subject: thermality
tags: [horizons, thermal-premises, hawking-temperature, car-algebra]
proposed_by:
  kind: ai
  session: 2026-12-04-known-solutions
ai_involved: 'yes'
credit:
- name: Leon Butler
  role: direction
- name: Claude Fable 5.2
  role: routes and kill conditions
  source: run 2026-12-04-known-solutions
- name: Claude Opus 5.5
  role: proposal, proof and drafting
  source: run 2026-12-04-known-solutions
review: draft
about:
- obj.synthesis.gtg-flat-spacetime-gauge-fields
- obj.hawking.continuum-mode-space
derivations:
- name: main
  uses:
  - synthesis.collapse-hole-dirac-modes-near-the-horizon-are-carried-between-ingoing-sheets@2
  - synthesis.horizon-channels-of-scalar-dirac-and-maxwell-fields-are-two-dimensional@2
  - synthesis.hadamard-state-gives-the-late-time-hawking-state-of-a-collapse-hole@2
  - synthesis.dirac-states-restrict-to-null-hypersurfaces-through-the-flux-contraction-and-are-thin-layer-limits-under-the-generator-car@4
  - hawking.imported-quasi-free-states-car-algebra@2
  - synthesis.imported-dirac-hadamard-form-propagates-and-adiabatic-states-are-hadamard@3
  - synthesis.imported-gtg-dictionary@2
  - synthesis.imported-gerard-stoskopf-dirac-hadamard-states-exist-on-globally-hyperbolic-fields@1
  - synthesis.gauge-covariance-of-the-generator-field-and-of-the-hadamard-scaling-limit@1
  proof: proof-main.tex
checked_by:
- kind: proof
  derivation: main
- kind: check
  ref: check.py::check_sphere_operator_is_symmetric_up_to_a_divergence_on_the_sphere
- kind: check
  ref: check.py::check_constants_of_the_channel_sum
- kind: check
  ref: check.py::check_orthogonal_sum_instance_of_the_combined_estimate
- kind: check
  ref: check.py::check_smooth_null_dust_field_is_kerr_schild_with_a_time_function_and_flat_causal_cones
- kind: check
  ref: check.py::check_schwarzschild_part_gauges_and_monotone_labels
- kind: check
  ref: check.py::check_standard_dirac_theorem_at_zero_charge_and_rotation_has_the_stored_temperature
lineage:
  motivated_by:
  - synthesis.collapse-hole-dirac-modes-near-the-horizon-are-carried-between-ingoing-sheets
  - synthesis.premise-boundary-state-regular-at-the-edge
  - synthesis.hadamard-state-gives-the-late-time-hawking-state-of-a-collapse-hole
extraction:
  open_problem: op.r-premises-external
  note: >-
    Filed against op.r-premises-external (the late-time state of the boundary modes of a hole formed by collapse),
    on the three items the stored transport theorem leaves: uniformity in the channel, the geometric hypotheses (S)
    and (A), and the non-vacuity of the Hadamard hypothesis on a named collapse field; and against the standard
    rigorous solution of the Hawking effect for the Dirac field. Routes: (1) the problem's own, the channel sum of
    the stored estimate, using that the sphere operator is symmetric, so that the carried solutions and leaked
    movers of distinct channels are orthogonal in the flux; (2) the standard solution, Häfner's Theorem 1.1
    (D. Häfner 2009, arXiv:math/0612501, read for this entry; prior art, not imported), compared; (3) a lower bound showing no operator-norm bound uniform in the channel exists, reduced
    to an argued Reading because it needs the isometry of the flux trace on the sheets, which the store lacks; (4)
    (A) from a global advanced time, and a smooth null-dust field on which (S), (A), the setting and the existence
    of Hadamard states all hold. Kill conditions registered before computing: (K1) the carried solutions of
    distinct channels are not orthogonal: not fired (clause (i)); (K2) the first-order leak at fixed
    lambda^2 (rho_0 - 1) tends to zero as rho_0 tends to 1: not fired at the level of the argued Reading (the
    first-order leak tends to a positive multiple, up to about 0.81, of L_0); (K3) (A) fails for a field with a
    global advanced time, or the stored null-shell field fails the smoothness of the setting: first half not
    fired (clause (iv)); second half fired (the null-shell field is not smooth across the shell, so the collapse
    theorem's setting does not hold for it), and resolved by the smooth field of clause (v); restated as "the onset
    singularity of the smooth field is visible near the horizon": not fired when v_1 - v_0 < 4M; (H1) the standard
    theorem needs hypotheses the store cannot supply: fired for it as a proof of (H_E) (a star with a
    timelike boundary and an MIT condition, a particular initial state, a fixed-position late-time limit at
    infinity), so the standard theorem reaches a different object, stated in the paragraph on it. Literature: the
    imported Fact (Gérard and Stoskopf) was looked up in this session (its note gives the URLs and what was
    confirmed); Häfner 2009 was read on arXiv (Theorem 1.1, Eq. (1.2), Sec. 5.2) and is cited as prior art only. Cited from
    memory as prior art only, not read for this entry: the classical theory of causal structure (domains of
    dependence, Geroch's theorem that a Cauchy surface makes a region globally hyperbolic; Hawking and Ellis 1973,
    ch. 6), elliptic regularity of the sphere operator's eigenfunctions, the Vaidya field (P. C. Vaidya 1951) and the
    onset singularity of its accretion models, the Kerr-Newman horizon radii and surface gravity used in the last
    check (classical), and F. Melnyk 2004 and A. Bachelot 1999 for the Hawking effect in spherical symmetry for
    spin one-half and spin zero. Decisions for the maintainer: (1) the imported Fact filed alongside (Gérard and Stoskopf); (2)
    hypothesis (G) of the earlier collapse results is discharged here by pinning
    synthesis.gauge-covariance-of-the-generator-field-and-of-the-hadamard-scaling-limit@1 (its clauses (ii), (iv), (v)
    in the case of (vi)); if that entity changes version, repin; (3) whether op.r-premises-external records the
    collapse case of (H_E), in the scaling form, as met for every channel, and whether clause (vi) of the eternal-hole
    entity filed alongside is repointed here (all channels); (4) whether the "not claimed (2)" of the stored transport
    theorem is repointed to clause (ii) here (one version bump of that entity, together with the deletion of its (G));
    (5) the unit of the massive field: "gauge-invariant" here means invariant under the charge phase
    psi -> psi e^{I sigma_3 theta}, the unit that commutes with the massive Dirac operator (left I_4 does only at
    m_0 = 0); the store-wide reading of that field's numbers is the maintainer's decision. Ledger: transport-absent (the pinned results bring the foundation postulates into the past
    cone; none is used in the argument).
---

## formal
Units $\hbar = c = 1$. \emph{Setting and notation} are those of Theorem \claimref{synthesis.collapse-hole-dirac-modes-near-the-horizon-are-carried-between-ingoing-sheets}: the collapse setting of Theorem \claimref{synthesis.hadamard-state-gives-the-late-time-hawking-state-of-a-collapse-hole} (region $\mathcal{O}$, exterior part $\mathcal{O}_{\mathrm{ext}}$ of mass $M$, $\kappa = 1/(4M)$, $\rho = r/2M$, ingoing sheets $N_{c'}$, parameter $U$, dilations $D_{\varepsilon}$, generator fields $\psi_{N}$, null vacuum $\omega_{0}$), the static-gauge channel notation ($f = 1 - 2M/r$, $u = t - r_{*}$, $v = t + r_{*}$, $\Phi = rf^{1/4}\psi$, $s = \gamma^{0}\gamma^{1}$, $\Phi_{\pm}$, the pairing $\ip{X}{Y} = \langle X^{\dagger}Y\rangle_{0}$, $X^{\dagger} = \gamma_{0}\tilde X\gamma_{0}$), the sphere operator $\tilde T\Phi = s(K\Phi)\gamma_{0}$, $K = \gamma^{2}(\partial_{\vartheta} + \tfrac12\cot\vartheta) + \gamma^{3}(\sin\vartheta)^{-1}\partial_{\varphi}$ (Theorem \claimref{synthesis.horizon-channels-of-scalar-dirac-and-maxwell-fields-are-two-dimensional}(2)), the channel profile spaces $\mathcal{X}_{\lambda}$, $L_{0}(\rho_{0}) = \lambda^{2}(\rho_{0} - 1) + 2M^{2}m_{0}^{2}(\rho_{0}^{2} - 1)$, $C_{\rho_{0}}(\lambda) = (L_{0} + \tfrac12L_{0}^{2})^{1/2}$, and the hypotheses (S), (A), (Had) of that theorem; its hypothesis (G) is not assumed here, being the content of Theorem \claimref{synthesis.gauge-covariance-of-the-generator-field-and-of-the-hadamard-scaling-limit} (clauses (ii), (iv), and (v) in the case of (vi)). A gauge-invariant state is one invariant under the charge phase $\psi \mapsto \psi e^{I\sigma_{3}\theta}$, right multiplication by the unit that commutes with the massive Dirac operator (left $I_{4}$ reverses the sign of $m_{0}$ and is a unit only at $m_{0} = 0$). Channel profiles are taken with transverse factors bounded on the sphere and smooth off the poles of the frame (the eigenfunctions of $\tilde T$ are smooth spinor fields; classical, as (C1) of the channel theorem). Let $\mathcal{X}_{\mathrm{ch}}$ be the closure, in $\|X\|^{2} = \int\!\!\int|X|^{2}\,du\,d\Omega$, of the finite sums of channel profiles of all eigenvalues; it is the whole space of square-integrable profiles with values in the $+$ space of $s$ given (C1). For $F \in \mathcal{X}_{\mathrm{ch}}$, $F_{\lambda}$ is its component in $\mathcal{X}_{\lambda}$ and $g(\tilde T)F = \sum_{\lambda}g(\lambda)F_{\lambda}$. Write $\Delta_{\tau}F = \psi_{N_{c+\tau}}(F) - \psi_{N_{c}}(D_{e^{-\kappa\tau}}F)$.
\begin{enumerate}
\item[(i)] \emph{(The sphere operator is symmetric; proved, computed.)} With $b_{a}(X, Y) = \langle\tilde X\gamma_{0}s\gamma^{a}Y\rangle_{0}$, $a = 2, 3$, for even fields $X, Y$ on the sphere, smooth off the poles,
\[
\ip{X}{\tilde TY} - \ip{\tilde TX}{Y} = (\sin\vartheta)^{-1}\bigl(\partial_{\vartheta}(\sin\vartheta\,b_{2}(X, Y)) + \partial_{\varphi}b_{3}(X, Y)\bigr),
\]
so $\int\ip{X}{\tilde TY}\,d\Omega = \int\ip{\tilde TX}{Y}\,d\Omega$ when $X, Y, \tilde TX, \tilde TY$ are bounded; and $\tilde T$ commutes with left multiplication by $s$. Hence channel profiles of distinct eigenvalues are orthogonal, and so are, on a rectangle $\mathcal{R}$ of clause (iv) of the cited theorem, the carried solutions $\phi$ of their data at every point, their deviations $\phi_{+} - X$ on every sheet and their leaked movers $\phi_{-}$ on every outgoing side.
\item[(ii)] \emph{(The transport bound summed over channels; proved.)} Assume (S), (A). Let $F \in \mathcal{X}_{\mathrm{ch}}$ be supported in $-U_{0} < U < 0$, $(\rho_{0} - 1)e^{\rho_{0} - 1} = U_{0}$, $\rho_{0} < \rho_{1}$. Then for every $\tau \ge 0$, in the norm of the field algebra, which for a smeared field is the one-particle norm and does not depend on the state,
\[
\|\Delta_{\tau}F\| \le \sqrt2\,\bigl\|\min(C_{\rho_{0}}(\tilde T), 2)F\bigr\| \le 2\bigl((\rho_{0} - 1)\|\tilde TF\|^{2} + 2M^{2}m_{0}^{2}(\rho_{0}^{2} - 1)\|F\|^{2}\bigr)^{1/2},
\]
the last for $F$ in the domain of $\tilde T$, and $\|\Delta_{\tau}F\| \le \|C_{\rho_{0}}(\tilde T)F\|$ whenever the right side is finite. The middle bound holds for every $F \in \mathcal{X}_{\mathrm{ch}}$ supported there; at fixed $F$ it tends to $0$ as the support is scaled into the crossing.
\item[(iii)] \emph{(The double limit for every profile; proved.)} Assume (S), (A), (Had). For all $F, G \in \mathcal{X}_{\mathrm{ch}}$ supported in $U < 0$,
\[
\lim_{\varepsilon\to 0^{+}}\ \sup_{\tau \ge 0}\ \bigl|\omega\bigl(\psi_{N_{c+\tau}}(D_{\varepsilon}G)^{*}\psi_{N_{c+\tau}}(D_{\varepsilon}F)\bigr) - \omega_{0}\bigl(\psi(G)^{*}\psi(F)\bigr)\bigr| = 0,
\]
and if $F, G$ lie in the domain of $\tilde T$ with support in $-U_{0} < U < 0$ the part of the difference not due to the state on $N_{c}$ is at most $2(\varepsilon U_{0})^{1/2}\bigl(A_{\varepsilon}(F)\|G\| + A_{\varepsilon}(G)\|F\|\bigr)$, $A_{\varepsilon}(F)^{2} = \|\tilde TF\|^{2} + 2M^{2}m_{0}^{2}(2 + \varepsilon U_{0})\|F\|^{2}$, uniformly in $\tau$, and uniformly over profiles of bounded graph norm $\|\tilde TF\|^{2} + \|F\|^{2}$. The two-sheet functions converge to $t \mapsto \omega_{0}(\psi(G)^{*}\beta_{-t}\psi(F))$, $t = \tau_{2} - \tau_{1}$, uniformly on compact sets of $t$, and every monomial in the fields $\psi_{N_{c+\tau}}(D_{\varepsilon}F_{i})$ and their adjoints converges likewise. So the late-time state of the exterior outgoing modes of all channels together, in the limit of modes scaled into the crossing, is the exterior restriction of the null vacuum, the continuum I-state at $\beta = 2\pi/\kappa$ for the dilations.
\item[(iv)] \emph{((A) from a global advanced time; proved.)} In the collapse setting assume (S) and (V): the advanced label $v$ of $\mathcal{O}_{\mathrm{ext}}$ extends to a continuous function on $\mathcal{O}$ that increases strictly along every future timelike curve, and for some $v_{1} < c$ the part of $\mathcal{O}$ with $v > v_{1}$ lies in $\mathcal{O}_{\mathrm{ext}}$. Then (A) holds.
\item[(v)] \emph{(A smooth collapse field; proved, computed.)} Let $m$ be a smooth nondecreasing function, $m = 0$ for $v \le v_{0}$, $m > 0$ for $v > v_{0}$, $m = M$ for $v \ge v_{1}$, with $v_{1} - v_{0} < 4M$ (fast accretion). On flat spacetime with labels $t$, $r$ and the radial unit vector $e_{r}$, put $v = t + r$, $l = \gamma_{0} - e_{r}$ and, off the half-line $\{r = 0,\ t \ge v_{0}\}$,
\[
\hb(a) = a + \frac{m(v)}{r}\,(a\cdot l)\,l ,
\]
with $\Omega$ its torsion-free rotation-gauge field: the smooth null-dust (Vaidya) field. (a) $l$ is null, $\hb^{-1}(a) = a - (m/r)(a\cdot l)l$, the derived square is $Q(\hb^{-1}a) = Q(a) - 2(m/r)(a\cdot l)^{2}$, so every causal vector of the derived metric is causal for the flat one, and $Q(\hb(\nabla t)) = 1 + 2m/r > 0$: $t$ is a time function. For $v < v_{0}$ the field strength vanishes; for $v > v_{1}$ the field is the Schwarzschild field of mass $M$ in the Kerr-Schild gauge, which the displacement $t \mapsto t + h(r)$, $h(r) = 4M(x - \ln(1 + x))$, $x = (r/2M)^{1/2}$, takes to the derived metric of the Painlev\'e-Gullstrand gauge. (b) With $q$ the onset point $(t, r) = (v_{0}, 0)$, which is not a point of the domain, and the causal future of $q$ the set of points reached by future causal curves of the domain whose past end is $q$, the region $\mathcal{O}$, the domain of the field minus the closure of the causal future of $q$, is globally hyperbolic with Cauchy surface $\{t = t_{0}\}$ for every $t_{0} < v_{0}$, and contains $\{v \ge v_{1},\ r > \hat r\}$ for some $\hat r < 2M$. (c) With $\mathcal{O}_{\mathrm{ext}} = \mathcal{O}\cap\{v > v_{1}\}$, the setting holds up to that gauge change (a displacement and a rotation gauge change, which the gauge-covariance theorem carries), the neighbourhood of the crossing it asks for exists for every $c > v_{1}$, and (S) holds with $\rho_{1} = \infty$. (d) (V) holds with $v = t + r$, so (A) holds, by (iv). (e) Gauge-invariant quasi-free states of the free Dirac field with the Hadamard form on $\mathcal{O}$ exist (Fact \claimref{synthesis.imported-gerard-stoskopf-dirac-hadamard-states-exist-on-globally-hyperbolic-fields}, with the equivalence of the wave front set condition and the Hadamard form, Fact \claimref{synthesis.imported-dirac-hadamard-form-propagates-and-adiabatic-states-are-hadamard}), so (Had) is satisfiable. Hence for this field the conclusion of (iii) holds for every such state and for every pair of profiles, with no further hypothesis: (H$_{E}$) of Premise \claimref{synthesis.premise-boundary-state-regular-at-the-edge} for this collapse hole, in the scaling limit, for all channels.
\end{enumerate}
\emph{The standard theorem, compared (prior art, not a premise: D.~H\"afner, Creation of fermions by rotating charged black holes, 2009, Theorem 1.1, \cite{Haefner2009}).} H\"afner's theorem gives, for a star with an MIT boundary condition collapsing to a Kerr-Newman hole, under the source's assumptions on the motion of the surface, and the vacuum of the static star as initial state, the late-time limit of the two-point function of time-translated test spinors at a fixed position, for all angular momenta: thermal at $\kappa_{+}/2\pi$ on the part coming from the horizon (at $a = Q = 0$: $\kappa_{+} = \kappa$ and no chemical potential), the vacuum on the part coming from infinity. Its hypotheses (a timelike boundary with a boundary condition, one initial state, the surface's asymptotics) are not the store's (a smooth field, every Hadamard state), and its object (the fixed-position limit, which contains the scattering of the outgoing radiation) is not the scaling limit of (iii). Whether the static star's vacuum is Hadamard is not known here, so the comparison is between different classes of states. The two agree where both speak (a reading of the two statements side by side, not proved): by (iii) the modes scaled into the crossing are thermal for every Hadamard state, and at a fixed position the outgoing part is thermal while the incoming part carries the state of the data that enter later, in the standard theorem the vacuum, in accordance with Reading (a) of the cited transport theorem.

\emph{What is not claimed.} (1) A bound on the map $F \mapsto \Delta_{\tau}F$ in the $L^{2}$ operator norm, uniform in the channel, other than the trivial $\|\Delta_{\tau}\| \le 2$ (see the Reading); the uniform statements are in the graph norm of $\tilde T$ or without a rate. (2) That the existence theorem for Hadamard states gives a state invariant under any symmetry. (3) Any statement at a fixed distance from the horizon beyond the bounds. (4) The eternal hole, fields other than the free Dirac field, and the flux at infinity. (5) That the state of the world is Hadamard. (6) That the stored null-shell field satisfies the setting: it does not, its derived metric being only continuous across the shell.

\emph{Reading (argued, not proved).} At fixed $L_{0}$ the leak of clause (iv)(b) of the cited theorem does not tend to zero as $\rho_{0} \to 1$ and $|\lambda| \to \infty$: near the horizon $W \approx (2M)^{-1}e^{\kappa r_{*} - 1/2}$, and for a profile constant in $u$ on an interval of length $\ell$ the first-order leaked mover gives, over a long rectangle, a leak close to $16M\,L_{0}(1 - e^{-x})^{2}\|X\|^{2}/\ell = 2(1 - e^{-x})^{2}x^{-1}L_{0}\|X\|^{2}$, $x = \ell/(8M)$, up to about $0.81\,L_{0}\|X\|^{2}$ (at $e^{x} = 1 + 2x$), with a second-order remainder of norm at most $2^{-1/2}L_{0}^{3/2}\|X\|$. So the bound $L_{0}$ is sharp in its scaling, and the carried mover loses a fixed fraction of its norm at fixed $\lambda^{2}(\rho_{0} - 1)$. That this makes $\|\Delta_{\tau}\|$ on one channel bounded below at fixed $L_{0}$ would follow from the isometry of the flux trace on the sheets, which the store does not hold.

Transport-absent (the pinned results bring the four foundation postulates into the past cone; none is used in the argument).

## technical
\emph{(i)} $(\tilde TX)^{\dagger} = -(KX)^{\sim}s\gamma_{0}$, $\gamma^{a}s\gamma_{0} = \gamma_{0}s\gamma^{a}$ for $a = 2, 3$ and the scalar part is cyclic, so both pairings are sums of $b_{a}(\cdot, \partial_{a}\cdot)$ and the cotangent term, and their difference is the stated divergence; the flux of the bounded field $(b_{2}, b_{3})$ through small circles about the poles tends to zero. $\gamma^{2}, \gamma^{3}$ commute with $s$.

\emph{(ii)} For a finite sum $X = \sum_{j}X_{j}$ of continuous channel profiles the carried solution is $\sum_{j}\phi^{(j)}$; in the Green identity of the cited clause (iv)(e) the deviation and the leak are orthogonal sums by (i), so $\|\phi_{+} - X\|^{2} \le \sum_{j}\tfrac12L_{0,j}^{2}\|X_{j}\|^{2}$ and the leak is at most $\sum_{j}L_{0,j}\|X_{j}\|^{2}$, and the Cauchy-Schwarz step gives $\sum_{j}C_{j}^{2}\|X_{j}\|^{2}$; the flux inequality through $\Gamma$ under (A) and the density argument of the cited clause (v) give $\|\Delta_{\tau}F\| \le \|C(\tilde T)F\|$. With $\|\Delta_{\tau}\| \le 2$ ($\iota$ is a contraction) on the channels where $C > 2$, $(x + y)^{2} \le 2(x^{2} + y^{2})$, and $\min(C^{2}, 4) \le 2L_{0}$.

\emph{(iii)} Truncate $F, G$ to finitely many channels and to a support in $-U_{0} < U < 0$ at a cost $2\delta$ in norm, uniformly in $\tau$ and $\varepsilon$; on the truncation (ii) gives a bound uniform in $\tau$ that tends to zero with $\varepsilon$; the state term is clause (ii) of the collapse theorem on $N_{c}$ at the scale $\varepsilon e^{-\kappa\tau} \le \varepsilon$, which holds for all profiles in $L^{2}\otimes K$. The rate uses $\rho_{0}(\varepsilon U_{0}) - 1 \le \varepsilon U_{0}$.

\emph{(iv)} A future timelike curve in $\mathcal{O}$ between two points of $\Gamma$ has $v$ increasing strictly, so it lies in $v > v_{1}$, the Schwarzschild field; there $r \le 2M$ is future invariant (at $r = 2M$ future causal vectors have $dr \le 0$), so it stays in the exterior, where $u$ increases strictly ($f\,dv\,du = Q$ on radial vectors). Both labels cannot increase between two points of $\Gamma$, nor $v$ between two points of a later sheet.

\emph{(v)} (a) is algebra in the spacetime algebra (checked); radial vectors give the derived square $(1 - 2m/r)\,dv^{2} - 2\,dv\,dr$. (b) Along future causal curves $dr \le \tfrac12(1 - 2m/r)\,dv$; inside $r < 2m(v)$ future causal vectors have $dr < 0$, so no past-inextendible causal curve ends on the singular half-line at $t > v_{0}$; the outgoing radial null curve through $(v_{1}, 2M)$ stays above $2M - (v_{1} - v)/2 > 0$ on $[v_{0}, v_{1}]$, and by comparison with the outgoing null curve from a point $(v_{0}, r_{\star})$, $0 < r_{\star}$ below it, every causal curve from $q$ has $r \le \hat r < 2M$ for $v \ge v_{1}$. Flat-causality bounds the flat speed by one, so causal curves of bounded $t$ have endpoints; an inextendible causal curve of $\mathcal{O}$ therefore meets $\{t = t_{0}\}$, exactly once. (c), (d) follow; the Kerr-Schild and Painlev\'e-Gullstrand forms agree under $h' = \beta/(1 + \beta)$, $\beta = (2M/r)^{1/2}$ (checked). (e) is the cited existence theorem on the globally hyperbolic $\mathcal{O}$. The reading in the static gauge and the gauge change to the Painlev\'e-Gullstrand form are carried by the gauge-covariance theorem.

## lay
A black hole formed by collapse should settle into a state in which the parts of a quantum field hugging the horizon are thermal at the Hawking temperature. The store had a control of how the geometry scatters those parts, for the electron field, one angular pattern at a time, with a bound that grows for patterns with more structure on the sphere, and it needed two assumptions about the geometry of the collapse that no named collapse satisfied, because the only collapse in the store, a shell of light falling in, has a kink.

This entry removes both limitations. The angular patterns do not mix, so their errors add in quadrature, and the control holds for every field configuration at once, uniformly in time. And it writes down a smooth collapse, a thick shell of infalling radiation, checks that its future can be predicted from an early instant, that the region outside the hole near the horizon is clean, and that the two geometric assumptions hold for it; mathematicians have proved that states with the right short-distance behaviour exist on such geometries. With a companion result showing that the choice of frame does not matter, this means that for this collapse the late-time Hawking state of the near-horizon modes follows from regularity before the collapse alone. The entry also sets this beside the rigorous Hawking effect for electrons proved by Häfner for a star with a sharp surface: that theorem answers a different, far-from-the-hole question, and, read side by side, the two agree where they overlap.

## one-liner
For the free Dirac field on a hole formed by collapse, the sphere operator is symmetric, so the channel bounds of the stored transport theorem add in quadrature: given (S) and (A) the mode on a later ingoing sheet differs from the dilated mode on the first by at most $\sqrt2\|\min(C(\tilde T), 2)F\| \le 2((\rho_{0} - 1)\|\tilde TF\|^{2} + 2M^{2}m_{0}^{2}(\rho_{0}^{2} - 1)\|F\|^{2})^{1/2}$ (a bound in the graph norm of $\tilde T$; the double limit holds for every profile without a rate), and with (Had) the late-time state of the modes scaled into the crossing is the null vacuum's exterior restriction for every profile of every channel; for a smooth null-dust collapse with $v_{1} - v_{0} < 4M$ the setting, (S), (A) and the existence of Hadamard states hold, so there (H$_{E}$) in the scaling form holds for every Hadamard state, the gauge hypothesis of the earlier collapse results being discharged by the stored gauge-covariance theorem.
