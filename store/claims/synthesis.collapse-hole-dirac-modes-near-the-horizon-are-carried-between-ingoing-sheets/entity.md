---
id: synthesis.collapse-hole-dirac-modes-near-the-horizon-are-carried-between-ingoing-sheets
kind: claim
version: 3
title: 'Collapse hole: Dirac modes near the horizon are carried between ingoing sheets'
status: proved
region: synthesis
subject: thermality
tags: [horizons, thermal-premises, hawking-temperature, car-algebra]
proposed_by:
  kind: ai
  session: 2026-12-04-top-problems
ai_involved: 'yes'
credit:
- name: Leon Butler
  role: direction
- name: Claude Fable 5.2
  role: proposal, proof and drafting
  source: run 2026-12-04-top-problems
- name: Claude Opus 5.5
  role: 'maintainer pass, version 2: hypothesis (G) deleted at every level, the stored gauge-covariance theorem pinned and cited in its place, the collapse theorem repinned at its version 2'
  version: 2
  source: maintainer pass 2026-12-04
- name: Claude Fable 5.2
  role: 'one sentence defining gauge invariance for the Dirac field of mass m_0 > 0 by the charge phase of right multiplication by I sigma_3 (audit of op.massive-dirac-unit-audit)'
  version: 3
  source: run 2026-12-09-promising
amendments:
- version: 2
  kind: restatement
  defect: 'the statement carried as a hypothesis (G) the gauge covariance of the generator field and of the stored scaling-limit theorem under displacement and rotation gauge changes, saying the store held no result for it; that covariance is a stored theorem (synthesis.gauge-covariance-of-the-generator-field-and-of-the-hadamard-scaling-limit, clauses (ii), (iv), (vi), with (v) in the case of (vi)), so clauses (v), (vi) and what they give for (H_E) hold without (G)'
- version: 3
  kind: restatement
  defect: 'the statement quantifies over gauge-invariant quasi-free states of a Dirac field whose mass may be positive and writes its numbers with the field theory unit I_4, without saying for which phase the states are invariant; for m_0 > 0 the phase psi -> psi e^{I_4 theta} does not preserve the solutions'
  evidence: synthesis.two-units-on-the-range-of-a-null-projector-and-the-null-vacuum-they-share::check.py::check_left_i4_reverses_the_mass_and_right_i_sigma3_keeps_it
review: draft
about:
- obj.synthesis.gtg-flat-spacetime-gauge-fields
- obj.hawking.continuum-mode-space
derivations:
- name: main
  uses:
  - synthesis.scope-of-the-collapse-route-to-r-orientation-rigid-transport-and-coupled-channels@1
  - synthesis.horizon-channels-of-scalar-dirac-and-maxwell-fields-are-two-dimensional@2
  - synthesis.hadamard-state-gives-the-late-time-hawking-state-of-a-collapse-hole@3
  - synthesis.gauge-covariance-of-the-generator-field-and-of-the-hadamard-scaling-limit@1
  - synthesis.dirac-states-restrict-to-null-hypersurfaces-through-the-flux-contraction-and-are-thin-layer-limits-under-the-generator-car@5
  - hawking.imported-quasi-free-states-car-algebra@2
  proof: proof-main.tex
checked_by:
- kind: proof
  derivation: main
- kind: check
  ref: check.py::check_channel_pair_in_null_labels_preserves_norms_and_conserves_the_two_fluxes
- kind: check
  ref: check.py::check_flux_through_an_ingoing_sheet_is_the_norm_of_the_outgoing_mover
- kind: check
  ref: check.py::check_leak_integrals_are_rational_in_the_radius
- kind: check
  ref: check.py::check_constants_of_the_estimate_and_the_dilations
- kind: check
  ref: check.py::check_exact_unitary_lattice_instance_of_the_leak_bound
lineage:
  motivated_by:
  - synthesis.premise-boundary-state-regular-at-the-edge
  - synthesis.hadamard-state-gives-the-late-time-hawking-state-of-a-collapse-hole
  - synthesis.scope-of-the-collapse-route-to-r-orientation-rigid-transport-and-coupled-channels
extraction:
  unit_audit_2026_12_09:
    by: run 2026-12-09-promising
    date: '2026-12-09'
    note: 'Audit of op.massive-dirac-unit-audit (Leon''s decision of 4 December 2026). I_4 stands in this entity only on numbers of kernels, logarithms and regularising shifts, or as the right unit on bispinor values; the defect was that gauge invariance was not defined for m_0 > 0. Restated with right multiplication by I sigma_3 (not a restriction to m_0 = 0) by one sentence at the end of the formal statement. The stored conclusion survives unchanged (synthesis.two-units-on-the-range-of-a-null-projector-and-the-null-vacuum-they-share, clauses (i), (iii), (iv), cited in text, not pinned). No number, check or verdict changes; check.py is unchanged.'
  maintainer_pass_2026_12_04_ks:
    by: maintainer-2026-12-04
    date: '2026-12-04'
    note: 'Version 1 -> 2, at Leon''s decision of 4 December 2026 (D1): hypothesis (G) is deleted from the hypotheses, from clauses (v) and (vi), from what the result gives for (H_E), from what is not claimed, from the lay text and the one-liner, and from the proof; synthesis.gauge-covariance-of-the-generator-field-and-of-the-hadamard-scaling-limit@1 is pinned and cited at the gauge step (its clauses (ii), (iii), (iv), and (vi) with (v) in that case; premise() called in the check on the flux through an ingoing sheet), and synthesis.hadamard-state-gives-the-late-time-hawking-state-of-a-collapse-hole is repinned at version 2, whose clause (ii) holds under (Had) alone. Not changed: the bound per channel, clause (iv), and the phrase of clause (v) on the operator norm; the bound summed over all channels is synthesis.collapse-hole-transport-bound-over-all-channels-and-a-smooth-collapse-field. The note below keeps its wording as the record of the first filing; its decision (2) is taken by this version.'
  open_problem: op.r-premises-external
  note: >-
    Filed against the attack item of 4 December 2026 in op.r-premises-external (the field-level late-time limit
    for holes formed by collapse). Route: the stored channel pair of the Dirac field, written in the null labels of
    the static gauge, has two conserved fluxes and couplings whose squared norm, integrated against the tortoise
    coordinate, is a rational function of the radius that vanishes at the horizon; a backward characteristic
    problem on a rectangle cut off by an outgoing sheet then bounds what leaves the rigidly transported mover,
    uniformly in the Killing time, and duality against an arbitrary solution turns the bound into an operator
    norm, with no reference to the state. Kill condition registered before computing (the remainder, taken
    uniformly in the Killing time, does not tend to zero as the mode is scaled into the crossing, at fixed
    channel): not fired. What is weaker than a naive reading, stated plainly: (1) at a fixed distance from the
    horizon the remainder does not decay with the Killing time, and the late ingoing data enter there; the
    thermal state is reached only in the limit of modes scaled into the crossing, and the theorem bounds the
    difference at each distance. (2) The bound is per channel and grows with the eigenvalue of the sphere
    operator; nothing uniform in the channel is claimed. (3) The step from the stored scaling-limit theorem,
    stated in a gauge with hb equal to the identity at the point, to the static gauge on the exterior is the
    hypothesis (G); it contains hypothesis (G) of the collapse theorem and adds the rotation gauge. (4) (S) and
    (A) are hypotheses on the collapse geometry. A simulation of the pair in floating point (a scratch
    computation of the run, not evidence and not in the check) gave, for the massless channels with eigenvalue
    1 and 2 and supports within rho_0 = 1.01, 1.05, 1.2, a leak close to 0.26 times L_0 for a smooth profile,
    saturating in the Killing time and never decaying, consistent with clauses (iv) and with the Reading. Near
    entries, none a duplicate: the collapse theorem proves the scaling limit on one sheet and the late-time
    statement in the per-ray model only; the scope theorem proves that rigid transport holds for no channel and
    argues the double limit; hawking.greybody-inheritance-under-interface-premise concerns the asymptotic
    channels. Prior art, not premises, all cited from memory and not read for this entry: K. Fredenhagen and
    R. Haag, 1990 (reference FredenhagenHaag1990), for the derivation of the late-time radiation of a collapse
    hole from the short-distance form of the state near the horizon, for the scalar field, including the
    backscatter; the scattering theory of Dirac fields on the Schwarzschild field (A. Bachelot; J.-P. Nicolas;
    F. Melnyk) and J. Dimock and B. Kay for the comparison of the dynamics with rigid transport near the
    horizon, of which clause (iv) is the characteristic form. No novelty is claimed beyond the statement in the
    series' variables, the exact rational constants and the check. Decisions for the maintainer: (1) whether
    scope (2) of (H_E) is restated to say that for collapse holes the premise, in the scaling limit, for
    finitely many channels, is this theorem given (Had), (G), (S), (A) (this is compatible with removing the class
    clause (H1) from the forms of (H3) other than (d): here the class comes from (Had), so (H1) would stay as a
    hypothesis of form (d) only), and whether the assumes edge of (R) version 5 is then
    split by case; (2) whether (G) is stored as a result (the covariance of the flux trace and of the stored
    scaling-limit theorem under displacement and rotation gauge changes), which would remove it from this
    theorem and from the collapse theorem; (3) whether (A) is stored for the collapse fields the series uses;
    (4) whether clause (iii-c) of the collapse theorem and the Reading (a) of the scope theorem are repointed to
    this entry; (5) the open problem's attack item of 4 December is then met in the form stated here, with the
    two smaller steps it names still open ((G); the premise-free split of the boost computation). Leads, not
    tested and not used: clause (v) is independent of the state, so with the time-mean bound of the result on
    univalence of Killing-stationary states filed in the same run it would bound the odd one-point part for
    every state (the flux trace is only shown to be a contraction on exterior profiles, which that argument
    would have to strengthen to an isometry); the truncated functions of a state with the Hadamard form are
    said to be smooth for n above two (Sanders 2010, from memory, not looked up), which would let (Had) drop
    the quasi-free clause. Ledger: transport-absent (the pinned results bring the four foundation postulates
    into the past cone; none is used in the argument).
---

## formal
Units $\hbar = c = 1$. \emph{Setting.} That of Theorem \claimref{synthesis.hadamard-state-gives-the-late-time-hawking-state-of-a-collapse-hole}: a spherically symmetric gravitational field $(\hb, \Omega)$ on flat spacetime (Definition \claimref{obj.synthesis.gtg-flat-spacetime-gauge-fields}) whose derived metric is smooth and globally hyperbolic on a region $\mathcal{O}$ and which on $\mathcal{O}_{\mathrm{ext}} \subset \mathcal{O}$ is the Schwarzschild field of mass $M$, $\kappa = 1/(4M)$, $\rho = r/2M$; the ingoing sheets $N_{c'} = \{v = c'\}$, each crossing the future horizon in a sphere; the parameter $U = (1 - \rho)e^{\rho - 1}$ on each sheet, negative outside the horizon, with the weight-$\tfrac12$ dilations $D_{\varepsilon}$; the free Dirac field $\psi$ of mass $m_{0} \ge 0$ with its solution space $\mathcal{K}$ and fields $\psi(\Phi)$, $\|\psi(\Phi)\| = \|\Phi\|$, and the generator field $\psi_{N}(F) = \psi(\iota_{N}F)$ of a sheet, $\iota_{N}$ the adjoint of the flux trace (Theorem \claimref{synthesis.dirac-states-restrict-to-null-hypersurfaces-through-the-flux-contraction-and-are-thin-layer-limits-under-the-generator-car}(i)); the null vacuum $\omega_{0}$ on the continuum mode space (Definition \claimref{obj.hawking.continuum-mode-space}). On the exterior the static gauge, $f = 1 - 2M/r$, the tortoise coordinate $r_{*}$, $W = \sqrt f/r$, the rescaled even field $\Phi = r f^{1/4}\psi$, the sphere operator $\tilde T$ and the equation $(A\Phi + WK\Phi)I\sigma_{3} = m_{0}\sqrt f\,\Phi\gamma_{0}$ are those of Theorem \claimref{synthesis.horizon-channels-of-scalar-dirac-and-maxwell-fields-are-two-dimensional}(2); $s = \gamma^{0}\gamma^{1}$, $\Phi_{\pm} = \tfrac12(1 \pm s)\Phi$ (the outgoing and ingoing movers) and the channel pair are those of Theorem \claimref{synthesis.scope-of-the-collapse-route-to-r-orientation-rigid-transport-and-coupled-channels}(ii). Null labels $u = t - r_{*}$, $v = t + r_{*}$; on $N_{c'}$, $U = -e^{\kappa c' - 1}e^{-\kappa u}$. For even $X, Y$: $X^{\dagger} = \gamma_{0}\tilde X\gamma_{0}$, $\ip{X}{Y} = \langle X^{\dagger}Y\rangle_{0}$, $|X|^{2} = \ip{X}{X}$, a positive definite real form. For an eigenvalue $\lambda$ of $\tilde T$, $\mathcal{X}_{\lambda}$ is the space of square-integrable $X(u, \cdot)$ on the sphere with values in the $+$ eigenspace of $s$ and $\tilde TX = \lambda X$ (a \emph{channel profile}), $\|X\|^{2} = \int\!\!\int|X|^{2}\,du\,d\Omega$. For $\rho_{0} > 1$ put
\[
L_{0}(\rho_{0}) = \lambda^{2}(\rho_{0} - 1) + 2M^{2}m_{0}^{2}(\rho_{0}^{2} - 1), \qquad C(\rho_{0}) = \bigl(L_{0} + \tfrac12L_{0}^{2}\bigr)^{1/2}.
\]
\emph{Hypotheses.} (S) (The near-horizon exterior to the future of $N_{c}$ is the vacuum field.) For some $\rho_{1} > 1$, $\mathcal{O}_{\mathrm{ext}}$ contains $\{v \ge c,\ 1 < \rho < \rho_{1}\}$. (A) (Achronality.) For $u_{F} < u_{1}$ and $\tau \ge 0$ let $\Gamma$ be the union of the piece $\{v = c,\ u_{F} \le u \le u_{1}\}$ of $N_{c}$ and the piece $\{u = u_{F},\ c \le v \le c + \tau\}$ of an outgoing radial null hypersurface, both inside the region of (S). Each such $\Gamma$ is achronal in $\mathcal{O}$, and so is the piece $\{v = c + \tau,\ u_{F} \le u \le u_{1}\}$ of each later sheet. \emph{Gauge.} The generator field of a null hypersurface, and the conclusion of Theorem \claimref{synthesis.hadamard-scaling-limit-premise}(b) as used in clause (ii) of the collapse theorem, are carried between displacement and rotation gauges by Theorem \claimref{synthesis.gauge-covariance-of-the-generator-field-and-of-the-hadamard-scaling-limit}: displacements leave the class generator field unchanged and a rotation gauge change moves it by a smooth field of fibre unitaries ((ii), (iii)), the scaling limit holds in every gauge ((iv)), and for the Painlev\'e-Gullstrand and static gauges of the Schwarzschild exterior the induced map on flux-normalised profiles is the identity, independent of the radius ((vi), with (v) in that case). In version 1 this was a hypothesis, (G). (Had) As in the collapse theorem: $\omega$ is a gauge-invariant quasi-free state of $\psi$ whose two-point functions have the Hadamard form on $\mathcal{O}$ (it is enough near one Cauchy surface, for instance before the collapse). No hypothesis contains a temperature, a period, an invariance of $\omega$, or a condition on the data that enter the exterior after $N_{c}$; Premises (R), (N$_{+}$) and (H$_{E}$) are not assumed, and the per-ray hypothesis (T) of the collapse theorem is not used.
\begin{enumerate}
\item[(i)] \emph{(The channel pair in null labels and its two fluxes.)} With $\Theta(X) = \gamma_{0}X\gamma_{0}$ and $z = \lambda W - m_{0}\sqrt f\,I\sigma_{3}$ the stored pair is $\partial_{v}\Phi_{+} = \tfrac12\Theta(\Phi_{-})z$, $\partial_{u}\Phi_{-} = -\tfrac12\Theta(\Phi_{+})\tilde z$. Each coupling multiplies norms by $w = \tfrac12(\lambda^{2}W^{2} + m_{0}^{2}f)^{1/2}$: $|\partial_{v}\Phi_{+}| = w|\Phi_{-}|$, $|\partial_{u}\Phi_{-}| = w|\Phi_{+}|$. For two solutions, $\partial_{v}\ip{\Phi'_{+}}{\Phi_{+}} + \partial_{u}\ip{\Phi'_{-}}{\Phi_{-}} = 0$; for two solutions of the equation of the setting, not restricted to a channel, the same holds after integration over the sphere.
\item[(ii)] \emph{(The generator field of an ingoing sheet is the outgoing mover.)} For the tangent $k$ of an ingoing radial null worldline the canonical projector is $\gamma_{0}k/(2\,k\cdot\gamma_{0}) = \tfrac12(1 + s)$, and the flux of the Dirac current of $\psi = r^{-1}f^{-1/4}\Phi$ through a piece of $N_{c'}$ is $\int\!\!\int|\Phi_{+}|^{2}\,du\,d\Omega$; through a piece of an outgoing radial null hypersurface it is $\int\!\!\int|\Phi_{-}|^{2}\,dv\,d\Omega$. So in the static gauge the canonical generator field of the exterior part of $N_{c'}$, in the label $u$ with weight $\tfrac12$, is $\Phi_{+}$. A radial boost multiplies $\Phi_{\pm}$ by positive numbers.
\item[(iii)] \emph{(The leak integrals are rational.)} $w^{2}\,dr_{*} = \tfrac14(\lambda^{2}/r^{2} + m_{0}^{2})\,dr$, and with $w_{1} = \int_{-\infty}^{r_{*}}w^{2}\,dr_{*}$, $w_{2} = \int_{-\infty}^{r_{*}}w_{1}\,dr_{*}$: $w_{1} = \tfrac{\lambda^{2}}{4}(\tfrac{1}{2M} - \tfrac1r) + \tfrac{m_{0}^{2}}{4}(r - 2M)$, $w_{2} = \tfrac{\lambda^{2}}{8M}(r - 2M) + \tfrac{m_{0}^{2}}{8}(r^{2} - 4M^{2})$, and $4w_{2}(2M\rho_{0}) = L_{0}(\rho_{0})$.
\item[(iv)] \emph{(Transport between sheets in a channel; no state, no gauge hypothesis.)} Let $\mathcal{R} = [u_{F}, u_{1}]\times[v_{1}, v_{2}]$ lie in the exterior, let $2M\rho_{0}$ be the radius of its corner $(u_{F}, v_{2})$, and let $X \in \mathcal{X}_{\lambda}$ be continuous with support in $[u_{F}, u_{1}]$. The pair has a unique solution $\phi$ on $\mathcal{R}$ with $\phi_{+} = X$ on $v = v_{2}$ and $\phi_{-} = 0$ on $u = u_{1}$, and: (a) $\int\!\!\int|\phi_{+}(u, v)|^{2}\,du\,d\Omega \le \|X\|^{2}$ on every sheet; (b) the leak through the outgoing side satisfies $\int_{v_{1}}^{v_{2}}\!\!\int|\phi_{-}(u_{F}, v)|^{2}\,d\Omega\,dv \le L_{0}(\rho_{0})\|X\|^{2}$; (c) the carried mover satisfies $\|\phi_{+}(\cdot, v_{1}) - X\| \le 2^{-1/2}L_{0}(\rho_{0})\|X\|$; (d) for every continuously differentiable solution $\Phi$ of the equation of the setting near $\mathcal{R}\times S^{2}$,
\[
\Bigl|\int\!\!\int\ip{X}{\Phi_{+}}\big|_{v = v_{2}}\,du\,d\Omega - \int\!\!\int\ip{X}{\Phi_{+}}\big|_{v = v_{1}}\,du\,d\Omega\Bigr| \le C(\rho_{0})\,\|X\|\,\Bigl(\int\!\!\int_{v = v_{1}}|\Phi_{+}|^{2}\,du\,d\Omega + \int\!\!\int_{u = u_{F}}|\Phi_{-}|^{2}\,dv\,d\Omega\Bigr)^{1/2},
\]
the integrals on the right over the two pieces of the boundary of $\mathcal{R}$. The bounds do not depend on $v_{2} - v_{1}$ or on $u_{1}$.
\item[(v)] \emph{(The field: the Killing flow carries near-horizon modes as the dilation, up to a bounded leak.)} Assume (S), (A). Let $F$ be a channel profile of the eigenvalue $\lambda$ in the parameter $U$, supported in $-U_{0} < U < 0$ with $(\rho_{0} - 1)e^{\rho_{0} - 1} = U_{0}$, $\rho_{0} < \rho_{1}$. Then for every $\tau \ge 0$
\[
\bigl\|\psi_{N_{c+\tau}}(F) - \psi_{N_{c}}(D_{e^{-\kappa\tau}}F)\bigr\| \le C(\rho_{0})\,\|F\|,
\]
an operator norm, the same for every state. The left side compares the mode with profile $F$ on the later sheet with the mode on $N_{c}$ carried by the same outgoing radial null worldlines.
\item[(vi)] \emph{(The double limit.)} Assume (S), (A), (Had). Let $F = \sum_{j}F_{j}$, $G = \sum_{j}G_{j}$ be finite sums of channel profiles (eigenvalues $\lambda_{j}$) supported in $-U_{0} < U < 0$, and $c_{F}(\varepsilon) = \sum_{j}C_{\lambda_{j}}(\rho_{0}(\varepsilon U_{0}))\|F_{j}\|$, which is $O(\varepsilon^{1/2})$ since $L_{0} \le \lambda^{2}\varepsilon U_{0} + 2M^{2}m_{0}^{2}\varepsilon U_{0}(2 + \varepsilon U_{0})$. Then for $0 < \varepsilon \le 1$ and $\tau \ge 0$, with $\varepsilon' = \varepsilon e^{-\kappa\tau}$,
\[
\bigl|\omega\bigl(\psi_{N_{c+\tau}}(D_{\varepsilon}G)^{*}\psi_{N_{c+\tau}}(D_{\varepsilon}F)\bigr) - \omega_{0}\bigl(\psi(G)^{*}\psi(F)\bigr)\bigr| \le \bigl|\omega\bigl(\psi_{N_{c}}(D_{\varepsilon'}G)^{*}\psi_{N_{c}}(D_{\varepsilon'}F)\bigr) - \omega_{0}\bigl(\psi(G)^{*}\psi(F)\bigr)\bigr| + c_{G}(\varepsilon)\|F\| + c_{F}(\varepsilon)\|G\| .
\]
The first term on the right tends to $0$ as $\varepsilon' \to 0$ (clause (ii) of the collapse theorem), at the rate $\varepsilon e^{-\kappa\tau}$ for product profiles $f\otimes\chi$, $g\otimes\chi'$ with $f, g$ bounded of compact support and transverse factors of class $C^{4}$, and it is the only term that depends on the state. Hence
\[
\lim_{\varepsilon\to 0^{+}}\ \sup_{\tau \ge 0}\ \bigl|\omega\bigl(\psi_{N_{c+\tau}}(D_{\varepsilon}G)^{*}\psi_{N_{c+\tau}}(D_{\varepsilon}F)\bigr) - \omega_{0}\bigl(\psi(G)^{*}\psi(F)\bigr)\bigr| = 0,
\]
and at fixed $\varepsilon$ the upper limit as $\tau \to \infty$ is at most $c_{G}(\varepsilon)\|F\| + c_{F}(\varepsilon)\|G\|$, whatever the state and whatever enters the exterior after $N_{c}$. \emph{Fields on two sheets.} The same holds for fields on two sheets: for $\tau_{2} \ge \tau_{1} \ge 0$ and $a_{i} = e^{-\kappa\tau_{i}}$,
\[
\bigl|\omega\bigl(\psi_{N_{c+\tau_{1}}}(D_{\varepsilon}G)^{*}\psi_{N_{c+\tau_{2}}}(D_{\varepsilon}F)\bigr) - \omega_{0}\bigl(\psi(D_{a_{1}}G)^{*}\psi(D_{a_{2}}F)\bigr)\bigr| \le \bigl|\omega\bigl(\psi_{N_{c}}(D_{\varepsilon a_{1}}G)^{*}\psi_{N_{c}}(D_{\varepsilon a_{2}}F)\bigr) - \omega_{0}\bigl(\psi(D_{a_{1}}G)^{*}\psi(D_{a_{2}}F)\bigr)\bigr| + c_{G}(\varepsilon)\|F\| + c_{F}(\varepsilon)\|G\| ,
\]
by (v) applied on each sheet ($D_{\varepsilon}F_{j}$ is supported within $\varepsilon U_{0}$ on both). The first term tends to $0$ with $\varepsilon$ by clause (ii) of the collapse theorem, uniformly in $\tau_{1}, \tau_{2}$ for product profiles $f\otimes\chi$ with $f$ bounded of compact support and $\chi$ of class $C^{4}$ (the bound $\varepsilon a_{1}C\|g\|_{1}\|D_{a_{2}/a_{1}}f\|_{1} \le \varepsilon C\|g\|_{1}\|f\|_{1}$), and for general profiles uniformly on compact sets of $\tau_{2} - \tau_{1}$. So the limit of the two-time functions is $t \mapsto \omega_{0}(\psi(G)^{*}\beta_{-t}\psi(F))$ on the exterior half, $t = \tau_{2} - \tau_{1}$, $\beta$ the dilation group, which satisfies the KMS relation at $2\pi/\kappa$ (clause (iii-a) of the collapse theorem). The same holds for every monomial in the fields $\psi_{N_{c+\tau}}(D_{\varepsilon}F_{i})$ and their adjoints (determinants of two-point functions, Fact \claimref{hawking.imported-quasi-free-states-car-algebra}), and, without a rate, for $E_{J}D_{\varepsilon}F$ with $F$ any finite sum of channel profiles in $L^{2}(\R_{-}, dU)$. So the late-time state of the exterior outgoing modes of a finite set of channels, in the limit of modes scaled into the crossing, is the restriction of the null vacuum to the exterior half, the continuum I-state at $\beta = 2\pi/\kappa$ for the dilations $U \mapsto e^{-\kappa\tau}U$ (clause (iii-a) of the collapse theorem), and on a mode at scale $\varepsilon$ the translation of the sheets agrees with that dilation group to within $c_{F}(\varepsilon)$ in operator norm, by (v).
\end{enumerate}
\emph{What it gives for Premise (H$_{E}$).} For a hole formed by collapse and the free Dirac field, given (Had), (S) and (A), the statement of Premise \claimref{synthesis.premise-boundary-state-regular-at-the-edge} holds for the boundary modes read as the outgoing modes of finitely many channels scaled into the crossing: the Killing flow, which on a collapse hole exists only as the translation of the sheets $N_{c} \to N_{c+\tau}$, $\tau \ge 0$, inside the region of (S), agrees with the carrier's boost on a mode at scale $\varepsilon$ to within $c_{F}(\varepsilon)$ in operator norm, uniformly in $\tau$ ((H0) in the scaling limit, by (v); exact on no mode), and their late-time state is the exterior restriction of the null vacuum, which is gauge-invariant quasi-free, invariant and regular ((H1) to (H3)). The per-ray hypothesis (T) is not needed. This is a derivation from data before the collapse, not a restatement of the premise: no invariance and no condition at late times is assumed. It is a statement in the limit only.

\emph{What is not claimed.} (1) Any statement at a fixed distance from the horizon beyond the bound of (v) and (vi): there the remainder need not decay with the Killing time (Reading). (2) Uniformity in the channel: $C$ grows as $|\lambda|$. (3) The hypotheses (S), (A) themselves. (4) The eternal hole. (5) The ladder wording of (R), the window reading, the flux at infinity and greybody factors. (6) Fields other than the free Dirac field. (7) That the state of the world is Hadamard.

\emph{Reading (argued, not proved).} (a) At fixed $\rho_{0}$ the leak of (iv)(b) is not zero and does not decay: to leading order in $L_{0}$ the leaked mover is $\phi_{-}(u_{F}, v) = \tfrac12\int_{u_{F}}^{u_{1}}\Theta(X(u'))\,\tilde z(u', v)\,du'$, which is not zero for a profile of one sign, and its squared norm increases with $v_{2} - v_{1}$ to a finite limit. The leaked part pairs with the data entering the exterior after $N_{c}$, which the Hadamard condition leaves free (clause (iii) of the scope theorem), so the late-time two-point function at a fixed distance depends on those data, within the bound. (b) (A) holds when the exterior to the future of $N_{c}$ is the Schwarzschild field: $u$ and $v$ then have future null gradients there and do not decrease along future causal curves, and a causal curve that enters the hole does not return. (c) The dilations commute with the generator of the dilation group, so a mode of bounded spectral support for that group (a window mode) scaled into the crossing is a mode of the same window; it is not of compact support in $U$ and is covered by the last statement of (vi), without a rate. For a collapse hole the window reading therefore applies in the limit of modes scaled into the crossing only; at a fixed distance the occupation of such a mode need not be the Fermi-Dirac value, by (a). (d) For a transverse profile in the domain of $\tilde T$ the bounds hold with $\lambda^{2}\|X\|^{2}$ replaced by $\|\tilde TX\|^{2}$, given that the eigenfunctions of $\tilde T$ span (a classical fact, cited from memory in the stored channel theorem).

\emph{Beyond one flat chart.} Clauses (i) to (iv) are statements on the static chart of the exterior; (v) and (vi) use the region $\mathcal{O}$ of the collapse theorem through (A) and the flux inequality, and the crossing itself only through the cited clause (ii).

Transport-absent (the pinned results bring the four foundation postulates into the past cone; none is used in the argument).

\emph{The unit and gauge invariance.} A gauge-invariant state is one invariant under the charge phase $\psi \mapsto \psi e^{I\sigma_{3}\theta}$, right multiplication by the unit that commutes with the massive Dirac operator ($I\sigma_{3} = \gamma_{2}\gamma_{1}$; on bispinor values it is the right unit $x \mapsto xI_{4}$); numbers are written in $\mathrm{span}\{1, I_{4}\}$ and act on the even values of the generator field through that unit. At $m_{0} = 0$ left multiplication by $I_{4}$ may be used instead; the null vacuum is the same state for both (Theorem \claimref{synthesis.two-units-on-the-range-of-a-null-projector-and-the-null-vacuum-they-share}(i), (iii), (iv)).

## technical
\emph{(i)} Multiplying the stored pair by $\gamma_{0}$ on the left and $-I\sigma_{3}$ on the right gives the two equations in null labels; $\Theta$ is an isometry exchanging the eigenspaces of $s$, and right multiplication by $x + yI\sigma_{3}$ multiplies norms by $(x^{2} + y^{2})^{1/2}$. The conservation law is the cancellation $\langle\tilde\Phi'_{+}\Phi_{-}z\rangle_{0} - \langle z\tilde\Phi'_{+}\Phi_{-}\rangle_{0} = 0$. Off a channel, the sphere term is the divergence on the sphere of the vector field with components $\langle\Phi'^{\dagger}\gamma_{0}\gamma^{a}\Phi\rangle_{0}$, $a = 2, 3$ (symmetric forms), and the mass term is an antisymmetric form.

\emph{(ii)} $\gamma_{0}(\gamma_{0} - \gamma_{1})/2 = \tfrac12(1 + s)$. In the derived metric $f\,du\,dv - r^{2}d\Omega$ (a reading) the flux through $v = $ const is $\int\tfrac12\sqrt f\,r^{2}J\cdot(\gamma^{0} + \gamma^{1})\,du\,d\Omega$, and $(\gamma^{0} + \gamma^{1})\Phi = 2\gamma^{0}\Phi_{+}$.

\emph{(iii)} $dr_{*} = dr/f$ and $w_{1}/f = \lambda^{2}/(8M) + m_{0}^{2}r/4$.

\emph{(iv)} The backward characteristic problem is a Volterra system, solved by iteration. The conserved fluxes give (a). The second equation integrated from the side $u = u_{1}$ and the Cauchy-Schwarz inequality give $|\phi_{-}|^{2} \le 2w_{1}\|X\|^{2}$ at each point; integrating along the side $u = u_{F}$, where $dv = 2\,dr_{*}$, gives (b); the first equation and Minkowski's inequality give (c), through $\int 4w_{1}w_{1}'\,dr_{*} = 2w_{1}^{2}$. The rectangle is cut off by the outgoing sheet $u = u_{F}$, so $r_{*}$ never exceeds its value at the corner, however long the rectangle is in $v$; the integrals converge at the horizon because $w^{2}\,dr_{*}$ is a bounded multiple of $dr$. (d) is Green's identity for the two fluxes on the rectangle and the Cauchy-Schwarz inequality.

\emph{(v)} The pairing of $\iota_{N}X$ with a solution is the flux pairing of (ii). By (iv)(d) the difference of the pairings on the two sheets is at most $C\|X\|$ times the square root of the flux of the solution through $\Gamma$, and that flux is at most the squared norm of the solution because the current is conserved and future causal and $\Gamma$ is compact and achronal (the argument of Step 2 of the cited restriction theorem). On the sheets $U = -e^{\kappa c' - 1}e^{-\kappa u}$, so one function of $u$ is the profile $F$ on $N_{c+\tau}$ and $D_{e^{-\kappa\tau}}F$ on $N_{c}$.

\emph{(vi)} $|\omega(b^{*}a) - \omega(b'^{*}a')| \le \|b - b'\|\|a\| + \|b'\|\|a - a'\|$, clause (ii) of the collapse theorem on $N_{c}$ at the scale $\varepsilon e^{-\kappa\tau} \le \varepsilon$, and quasi-freeness.

## lay
A black hole formed by collapse is expected to settle into a state in which the modes of a quantum field that hug the horizon are thermal at the Hawking temperature. The store had this as a theorem only for a simplified model in which each outgoing light ray carries its own piece of the field unchanged. A real field scatters off the geometry: part of every outgoing wave is turned back, and part of whatever falls in later is turned outward.

This entry controls that scattering for the electron-type (Dirac) field, one angular channel at a time. The strength of the scattering falls to zero at the horizon fast enough that the total amount turned back, however long one waits, is bounded by an explicit number proportional to the distance of the mode from the horizon. So a mode close to the horizon is carried forward in time almost exactly as the simplified model says, and the closer it is the better. Combined with the stored result that a state which is regular before the collapse looks like the vacuum on small scales at the horizon, this gives the Hawking state for modes scaled into the horizon, with no assumption about what falls in afterwards.

Two things are not claimed. At a fixed distance from the horizon the correction does not fade with time; it stays within the bound. And the result leans on two stated conditions on the geometry of the collapse. A third condition of the first version, that the stored small-scale theorem can be used in the gauge in which the channels are written, is now a stored theorem.

## one-liner
For the free Dirac field on a hole formed by collapse, in each channel of the sphere operator, the backscatter of a mode supported within the radius $2M\rho_{0}$ of the horizon is bounded for all Killing times by $L_{0} = \lambda^{2}(\rho_{0} - 1) + 2M^{2}m_{0}^{2}(\rho_{0}^{2} - 1)$ (proved from the stored channel pair); hence, given the geometric hypotheses (S) and (A) (the gauge step is the stored gauge-covariance theorem), the mode on a later ingoing sheet differs in operator norm from the dilated mode on the first sheet by at most $(L_{0} + L_{0}^{2}/2)^{1/2}$ times its norm, and, given also the Hadamard form before the collapse, the late-time state of the modes scaled into the crossing is the exterior restriction of the null vacuum, uniformly in the Killing time and whatever enters later: (H$_{E}$) for collapse holes in the scaling limit, for finitely many channels, without the per-ray hypothesis.
