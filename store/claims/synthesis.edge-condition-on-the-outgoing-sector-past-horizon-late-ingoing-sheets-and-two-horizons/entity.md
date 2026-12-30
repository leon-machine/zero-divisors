---
id: synthesis.edge-condition-on-the-outgoing-sector-past-horizon-late-ingoing-sheets-and-two-horizons
kind: claim
version: 1
title: 'Edge condition on the outgoing sector: past horizon, late ingoing sheets, two horizons'
status: proved
region: synthesis
subject: thermality
tags: [thermal-premises, horizons, car-algebra, hawking-temperature]
proposed_by:
  kind: ai
  session: 2026-12-30-decidable
ai_involved: 'yes'
credit:
- name: Leon Butler
  role: direction
- name: Claude Fable 5.2
  role: proposal, proof and drafting
  source: run 2026-12-30-decidable
review: draft
about:
- obj.synthesis.gtg-flat-spacetime-gauge-fields
- obj.hawking.continuum-mode-space
derivations:
- name: main
  uses:
  - synthesis.double-wedge-state-of-the-dirac-field-on-the-kruskal-field-is-the-null-vacuum-on-both-horizons@1
  - synthesis.h-e-on-the-eternal-hole-from-the-hadamard-condition-in-a-kruskal-gauge@2
  - synthesis.stationary-states-regular-at-the-edge-are-the-null-vacuum-among-all-states@1
  - synthesis.r-on-the-eternal-hole-from-boost-stationarity-and-a-local-condition-at-the-edge@2
  - synthesis.univalence-of-killing-stationary-states-of-the-generator-modes@1
  - synthesis.collapse-hole-transport-bound-over-all-channels-and-a-smooth-collapse-field@1
  - synthesis.collapse-hole-dirac-modes-near-the-horizon-are-carried-between-ingoing-sheets@3
  - synthesis.hadamard-state-gives-the-late-time-hawking-state-of-a-collapse-hole@3
  - synthesis.scope-of-the-collapse-route-to-r-orientation-rigid-transport-and-coupled-channels@1
  - synthesis.imported-gerard-stoskopf-dirac-hadamard-states-exist-on-globally-hyperbolic-fields@1
  - synthesis.imported-gtg-dictionary@2
  - hawking.imported-quasi-free-states-car-algebra@2
  proof: proof-main.tex
checked_by:
- kind: proof
  derivation: main
- kind: check
  ref: check.py::check_killing_flow_is_the_boost_on_n_and_the_inverse_boost_on_the_past_horizon
- kind: check
  ref: check.py::check_painleve_gullstrand_field_on_all_radii_has_kruskal_null_labels
- kind: check
  ref: check.py::check_the_surface_v_times_v_plus_u_equal_one_half_is_a_spacelike_section
- kind: check
  ref: check.py::check_two_channel_occupancies_and_the_three_conditions_that_exclude_each_other
- kind: check
  ref: check.py::check_two_horizons_future_occupancies_from_null_vacua_on_both_past_horizons
- kind: check
  ref: check.py::check_projection_compression_forces_a_zero_cross_block
lineage:
  motivated_by:
  - synthesis.premise-boundary-state-regular-at-the-edge
  - hawking.premise-i-interface-identification
  - synthesis.imported-kay-wald-uniqueness-and-no-go
extraction:
  open_problem: op.r-premises-external
  note: >-
    Filed against op.r-premises-external, the item added on 28 December 2026 (one premise on the outgoing sector:
    state the edge condition on the outgoing modes on both branches, rerun the null-vacuum and univalence arguments
    with the past horizon in place of the future one, say which stored results change, and check the pair of
    conditions on the hole's and the cosmological horizon). Routes considered: (1) the record's own, the stored
    carrier theorems reread on the past horizon of the Kruskal field; (2) from the collapse results, one condition
    for both branches, obtained by showing that the eternal field is itself an instance of the stored collapse
    setting; (3) a two-channel computation showing what the stored eternal branch, posed on the future horizon,
    does and does not give for the flux. All three are carried out. Kill conditions registered before computing:
    (KO1) a stored carrier argument uses the direction of the Killing flow on the generator: not fired (both use
    invariance under the group, and the comparison state is the same ground state); (KO2) the Killing flow on the
    past horizon is not stored: not fired (clause (iv) of the double-wedge theorem holds it; recomputed in the
    check); (KO3) the stored collapse setting needs the collapse itself: not fired (it asks for a smooth globally
    hyperbolic region that contains a piece of an ingoing sheet across the future horizon, and the
    Painleve-Gullstrand field on all radii is one; the stored theorem's remark that the eternal hole is not
    claimed there is thereby superseded for the scaling form); (KO4) the future-horizon occupancies with two
    horizons differ from n_b + Gamma (n_c - n_b) and n_c - Gamma (n_c - n_b): not fired; (KO5) the two
    outgoing-sector conditions cannot hold together: not fired. One correction to the wording of the record: the
    two future-horizon conditions do not "fail together" in every state; they fail in the state regular on both
    past horizons, and are satisfiable by themselves; what cannot hold is the four conditions at once, unless Gamma (n_c - n_b) = 0, which is shown to be necessary and not
    shown to be sufficient. What is
    proved here is a set of corollaries and one small algebra, not a derivation of the premise: the condition on
    the outgoing sector is as strong an input as the stored one, and nothing here comes from a principle of the
    series. Clauses (iv) and (v) are theorems about two mixed modes; that the modes of the Dirac field between a
    horizon and infinity, or between two horizons, are such a pair is hypothesis (Sc), which the store does not
    hold (asymptotic completeness for the Dirac field on these fields; prior art, cited from memory, not read for
    this entry: J.-P. Nicolas 1995, F. Melnyk 2003, T. Daude 2010, D. Haefner and J.-P. Nicolas 2004). Cited from
    memory as prior art only: the classical causal theory (a region with a Cauchy surface is globally
    hyperbolic; Hawking and Ellis 1973, ch. 6), the Unruh state and its Hadamard property on the exterior and
    interior of the Schwarzschild field (W. G. Unruh 1976; C. Dappiaggi, V. Moretti and N. Pinamonti 2011 for the
    scalar field; C. Gerard, D. Haefner and M. Wrochna 2020 for the massless Dirac field), and the corresponding
    state with two horizons (S. Hollands, R. M. Wald and J. Zahn 2020). Decisions for the maintainer: (1) whether
    branch (1) of Premise (H_E) is restated on the outgoing sector, in the exact form of clause (ii) or in the
    common form of clause (iii); (2) whether the remark "not claimed: the eternal hole" of the pinned all-channels
    theorem is amended to point here; (3) whether the sentence on the two future horizons in the record is
    corrected as above; (4) whether hypothesis (Sc) is sought as an import. Ledger: transport-absent (the pinned
    results bring the foundation postulates into the past cone; none is used in the argument).
---

## formal
Units $\hbar = c = 1$; $M > 0$, $\kappa = 1/(4M)$. The carrier $\CAR(L^{2}(\R)\otimes K)$ of a horizon's generators, its boost $\beta_{t}(\psi(u)) = e^{\kappa t/2}\psi(e^{\kappa t}u)$, the null vacuum $\omega_{0}$ and the remainder $R = W_{\omega} - W_{0}$ of a state are those of Theorem \claimref{synthesis.r-on-the-eternal-hole-from-boost-stationarity-and-a-local-condition-at-the-edge}; the carrier's unit is $I_{4}$, read as the restricted right unit $I\sigma_{3}$ where the modes are the flux trace of a massive Dirac field. \emph{Sectors.} On the Kruskal field of Theorem \claimref{synthesis.h-e-on-the-eternal-hole-from-the-hadamard-condition-in-a-kruskal-gauge}, with horizons $N = \{U = 0\}$ (affine parameter $V$) and $N' = \{V = 0\}$ (affine parameter $U$), Killing flow $\alpha_{t}$ and exterior wedge $X > |T|$, the half $V > 0$ of $N$ is the future horizon of the exterior and the half $U < 0$ of $N'$ its past horizon. The \emph{infalling sector} is the data on $N$, of the solutions that leave the exterior through its future horizon; the \emph{outgoing sector} is the data on $N'$, of the solutions that enter the exterior through its past horizon. For a hole formed by collapse the outgoing sector is read on a late ingoing sheet $N_{c}$ (Theorem \claimref{synthesis.hadamard-state-gives-the-late-time-hawking-state-of-a-collapse-hole}), whose generators carry the same parameter $U$ up to a constant factor. Branch (1) of Premise (H$_{E}$) (\claimref{synthesis.premise-boundary-state-regular-at-the-edge}, version 4) is posed on $N$, the infalling sector; its branch (2) on the outgoing sector.
\begin{enumerate}
\item[(i)] \emph{(The Killing flow on the past horizon; proved, an assembly of stored clauses, recomputed.)} $U$ increases to the future along the generators of $N'$. The flux trace of $N'$ is isometric, so every state $\omega$ of the Dirac field of mass $m_{0} \ge 0$ on the Kruskal field induces a state $\omega_{N'} = \omega\circ\psi_{N'}$ of the carrier, and profiles supported in $U < 0$ are carried into the exterior wedge. The tangent $k' = \tfrac12F_{H}^{1/2}(e_{t} - e_{\rho})$ satisfies $\tilde U_{t}k'U_{t} = e^{\kappa t}k'$, and $\tilde U_{t}$ acts on the classes modulo the kernel of $k'$ as $e^{-\kappa t/2}$, so
\[
\alpha_{t}(\psi_{N'}(U, y)) = e^{-\kappa t/2}\,\psi_{N'}(e^{-\kappa t}U, y) = \beta_{-t}(\psi_{N'}(U, y)),
\]
exactly, on every mode: on the past horizon the Killing flow is the inverse of the carrier's boost.
\item[(ii)] \emph{(The null vacuum and univalence on the past horizon; proved.)} Let $\omega$ be a state of the Dirac field on the Kruskal field, of any class, that is invariant under the Killing flow (hypothesis (Stat)) and whose carrier state on the past horizon has a remainder $R = W_{\omega_{N'}} - W_{0}$ that is, in each $K$-component, a bounded function or a square-integrable kernel on a neighbourhood of $(0, 0)$. Then $\omega_{N'} = \omega_{0}$: gauge-invariant, quasi-free, even and pure; and its restriction to the algebra of the half $U < 0$, the outgoing modes of the exterior, is the continuum I-state at $\beta = 2\pi/\kappa = 8\pi M$ for the Killing flow, jointly KMS at that period with positive sign, and the only KMS state at it. With no condition at the edge: every state invariant under $\alpha_{\delta}$ for one $\delta \ne 0$ is even on the modes of $N'$, and every limit point of Killing-time means of any state is. Neither stored argument is changed by the exchange of the horizons: both use invariance under the group $\{\beta_{t}\}$, which is the group $\{\beta_{-t}\}$, and the comparison state is in both cases the ground state of the translations towards the future along the generator. The hypotheses are satisfiable: the double-wedge state $\omega_{*}$ has $\omega_{*}\circ\psi_{N'} = \omega_{0}$ exactly.
\item[(iii)] \emph{(One condition for both branches, in the scaling form; proved.)} The Schwarzschild field of mass $M$ in the Painlev\'e-Gullstrand gauge, taken on the whole region $r > 0$ of flat spacetime (the exterior, the future horizon and the interior of the eternal hole; neither the past horizon nor the bifurcation sphere), is an instance of the collapse setting of Theorem \claimref{synthesis.hadamard-state-gives-the-late-time-hawking-state-of-a-collapse-hole} with $\mathcal{O} = \mathcal{O}_{\mathrm{ext}} = \{r > 0\}$. (a) With $x = (r/2M)^{1/2}$, $\rho = r/2M$, $f = 1 - 2M/r$ and the advanced label $v = t + r - 4Mx + 4M\ln(1 + x)$, its derived metric is $f\,dv^{2} - 2\,dv\,dr - r^{2}d\Omega^{2}$, smooth on $r > 0$; with $V = e^{\kappa v}$ and $U = (1 - \rho)e^{\rho - \kappa v}$ it is $F\,dU\,dV - r^{2}d\Omega^{2}$, $F = 16M^{2}e^{-\rho}/\rho$, and $(v, r) \mapsto (U, V)$ maps $r > 0$ onto $\{V > 0,\ UV < 1\}$. (b) The hypersurface $\Sigma = \{V(V + U) = \tfrac12\}$, that is $(\rho - 1)e^{\rho} = e^{v/2M} - \tfrac12$, is met exactly once by every inextendible causal curve of the region, so the region is globally hyperbolic. (c) Hypothesis (S) of Theorem \claimref{synthesis.collapse-hole-dirac-modes-near-the-horizon-are-carried-between-ingoing-sheets} holds for every $c$ with $\rho_{1} = \infty$, and hypothesis (A) holds, by clause (iv) of Theorem \claimref{synthesis.collapse-hole-transport-bound-over-all-channels-and-a-smooth-collapse-field}. (d) Gauge-invariant quasi-free states of the Dirac field with the Hadamard form on the region exist (Fact \claimref{synthesis.imported-gerard-stoskopf-dirac-hadamard-states-exist-on-globally-hyperbolic-fields}). Hence, for every gauge-invariant quasi-free state $\omega$ of the Dirac field whose two-point functions have the Hadamard form on a neighbourhood of one Cauchy surface of this region, with no invariance of $\omega$ assumed and no condition at the bifurcation sphere, and for all profiles $F, G \in \mathcal{X}_{\mathrm{ch}}$ supported in $U < 0$,
\[
\lim_{\varepsilon\to 0^{+}}\ \sup_{\tau \ge 0}\ \bigl|\omega\bigl(\psi_{N_{c+\tau}}(D_{\varepsilon}G)^{*}\psi_{N_{c+\tau}}(D_{\varepsilon}F)\bigr) - \omega_{0}\bigl(\psi(G)^{*}\psi(F)\bigr)\bigr| = 0,
\]
with the other conclusions of clause (iii) of that theorem: on the eternal hole too, the late-time state of the exterior outgoing modes of all channels, scaled into the crossing, is the exterior restriction of the null vacuum, the continuum I-state at $8\pi M$ for the dilations. So the single hypothesis
\begin{itemize}
\item[(O)] the state is gauge-invariant and quasi-free, with two-point functions of Hadamard form near one Cauchy surface of a globally hyperbolic region of the collapse setting on which (S) and (A) hold,
\end{itemize}
gives the edge condition on the outgoing sector for the eternal hole and for a hole formed by collapse alike, in the scaling form. It is weaker in its conclusion than (ii), which is exact on every mode of the past horizon, and it needs no stationarity.
\item[(iv)] \emph{(Two mixed modes: the condition on the infalling sector does not give the flux; proved. That the modes of the field are such a pair is hypothesis (Sc) below.)} Let $a_{h}, a_{i}$ be two modes in a gauge-invariant quasi-free state with $\omega(a_{j}^{*}a_{k}) = n_{j}\delta_{jk}$, and $b_{\infty} = \tau a_{h} + \rho\,a_{i}$, $b_{+} = -\bar\rho\,a_{h} + \bar\tau a_{i}$, with $\tau, \rho$ in $\mathrm{span}\{1, I_{4}\}$ (or in the span of $1$ and the restricted right unit), the bar the conjugation of that span, $|\tau|^{2} + |\rho|^{2} = 1$ and $\Gamma = |\tau|^{2}$. Then
\[
\omega(b_{\infty}^{*}b_{\infty}) = \Gamma n_{h} + (1 - \Gamma)n_{i}, \qquad \omega(b_{+}^{*}b_{+}) = (1 - \Gamma)n_{h} + \Gamma n_{i}.
\]
Fix $n_{F} \in (0, 1)$ and $\Gamma \in (0, 1)$ and consider: (F) $\omega(b_{+}^{*}b_{+}) = n_{F}$; (B) $n_{i} = 0$; ($\Phi$) $\omega(b_{\infty}^{*}b_{\infty}) = \Gamma n_{F}$. Each two exclude the third: (F) and (B) give $n_{h} = n_{F}/(1 - \Gamma)$ and $\omega(b_{\infty}^{*}b_{\infty}) = \Gamma n_{F}/(1 - \Gamma) = \Gamma n_{F} + \Gamma^{2}n_{F}/(1 - \Gamma)$, and no state at all when $n_{F} > 1 - \Gamma$; (B) and ($\Phi$) give $n_{h} = n_{F}$ and $\omega(b_{+}^{*}b_{+}) = (1 - \Gamma)n_{F}$; (F) and ($\Phi$) give $n_{i} = -\Gamma^{2}n_{F}/(1 - 2\Gamma)$ for $\Gamma \ne \tfrac12$, which is negative for $\Gamma < \tfrac12$ and not zero for $\Gamma > \tfrac12$, and are contradictory at $\Gamma = \tfrac12$. And (F) holds together with the outgoing condition $n_{h} = n_{F}$ exactly when $n_{i} = n_{F}$, the equilibrium, in which $\omega(b_{\infty}^{*}b_{\infty}) = n_{F}$ and the net flux vanishes. Read with (Sc), $a_{h}$ a mode of the outgoing sector, $a_{i}$ a late ingoing mode, $b_{\infty}$ the mode at infinity and $b_{+}$ the mode on the future horizon, $n_{F}$ the Fermi occupancy at $8\pi M$: branch (1) of the stored premise, clause (b) of Premise (I) (\claimref{hawking.premise-i-interface-identification}) and the flux $\Gamma n_{F}$ cannot hold together on a mode with $\Gamma > 0$; the condition on the outgoing sector with clause (b) gives the flux $\Gamma n_{F}$, and then the infalling occupancy is $(1 - \Gamma)n_{F}$, so branch (1) fails there.
\item[(v)] \emph{(Two horizons; proved, given (Sc) for the reading.)} (a) Let $\omega$ be a state, of any class, on $\CAR(\mathfrak{h}_{1}\oplus\mathfrak{h}_{2})$ whose restriction to $\CAR(\mathfrak{h}_{1})$ is the gauge-invariant quasi-free state of a projection $P$. Then $\omega(a^{*}(g)a(f)) = 0$ and $\omega(a(g)a(f)) = 0$ for all $f \in \mathfrak{h}_{1}$, $g \in \mathfrak{h}_{2}$. (b) Let $a_{b}, a_{c}$ be modes of the exterior halves of the past generators of two horizons, whose carrier spaces are orthogonal summands, as in (a), of surface gravities $\kappa_{b}, \kappa_{c}$, at one Killing frequency $\varpi > 0$, mixed as in (iv) into $b_{c} = \tau a_{b} + \rho\,a_{c}$ on the future generators of the second horizon and $b_{b} = -\bar\rho\,a_{b} + \bar\tau a_{c}$ on those of the first. If the carrier states of both past horizons are the null vacuum, then the two modes are uncorrelated, $n_{b} = (1 + e^{2\pi\varpi/\kappa_{b}})^{-1}$, $n_{c} = (1 + e^{2\pi\varpi/\kappa_{c}})^{-1}$, and
\[
\omega(b_{b}^{*}b_{b}) = n_{b} + \Gamma(n_{c} - n_{b}), \qquad \omega(b_{c}^{*}b_{c}) = n_{c} - \Gamma(n_{c} - n_{b}).
\]
So the occupancies that the conditions on the two future horizons require, $n_{b}$ and $n_{c}$, are met exactly when $\Gamma(n_{c} - n_{b}) = 0$, that is, $\Gamma = 0$ or $\kappa_{b} = \kappa_{c}$; this is necessary for those conditions, and sufficiency on the whole generators (the conditions are statements about the whole generator, the correlations across the edge included) is not claimed. The two conditions on the outgoing sectors are satisfiable together (the product of the two null vacua); so, by the same algebra read backwards, are the two on the infalling sectors; all four hold together only when $\Gamma(n_{c} - n_{b}) = 0$ on every mode.
\end{enumerate}
\emph{Hypothesis (Sc), used only in the readings of (iv) and (v).} The one-particle space of the exterior splits, at each frequency of the Killing flow and in each channel, into the pair of an outgoing-sector mode and a late ingoing mode (for two horizons, the modes of the two past horizons), and the pair of modes on the future boundary is its image under a unitary commuting with the flow, with transmission $\Gamma$; for two horizons, the carrier spaces of the two past horizons are orthogonal in the one-particle space. The store holds this as an argued reading only (the Reading of Theorem \claimref{synthesis.scope-of-the-collapse-route-to-r-orientation-rigid-transport-and-coupled-channels}); no Schwarzschild-de Sitter field is stored.

\emph{What changes if branch (1) of the premise is posed on the outgoing sector (argued; a reading of the stored statements, none recomputed).} The carrier theorems are unchanged (they are statements about a generator and a flow); (H0) on the past horizon is clause (i), with $\beta_{-t}$; the conclusion is the I-state at $8\pi M$ on the half $U < 0$ of $N'$, so the continuum form of (R), the split of (Q) and Premise (P) keep their statements, read on the modes of the past horizon, and the window reading has to name those modes; the sufficient condition (Had-K) with (Stat) is stored for $N$ only (clause (v) of the Kruskal theorem), and the same argument on $N'$, which would give both sectors at once, is not carried out here; the double-wedge state satisfies both (proved, clause (ii)); the flux formula under Premise (I) then has its horizon occupancy from the premise, which by (iv) it does not have from branch (1) as stored.

\emph{What is not claimed.} (1) A derivation of the condition on the outgoing sector from a principle of the series; it is an input of the same strength as the stored branch. (2) Hypothesis (Sc) for any stored field. (3) Any statement at a fixed distance from the horizon in (iii), or the flux at infinity as a theorem about the field. (4) That a state with (Stat) and the Hadamard form on the region of (iii) restricts to the null vacuum on the past horizon. (5) That the state of the world satisfies (O).

Transport-absent (the pinned results bring the foundation postulates into the past cone; none is used in the argument).

## technical
The stored edge premise has two branches that constrain opposite sectors: for the eternal hole the carrier state on the future horizon, which holds the modes falling in, and for a collapse hole the outgoing modes on a late ingoing sheet. Three things are shown. First, on the past horizon of the Kruskal field the Killing flow is the inverse of the carrier's boost, and the stored null-vacuum and univalence theorems apply without change: a Killing-invariant state with a bounded remainder at the edge is the null vacuum there, and the outgoing modes of the exterior are thermal at $8\pi M$, exactly. Second, the Painlev\'e-Gullstrand field on all radii is a globally hyperbolic instance of the stored collapse setting, so the stored double-limit theorem holds for the eternal hole as it stands: every gauge-invariant quasi-free Hadamard state on that region, stationary or not, has the null vacuum as the late-time state of its outgoing modes scaled into the crossing. One Hadamard hypothesis then serves both branches. Third, for two modes mixed with transmission $\Gamma$: thermal occupancy on the future horizon, no late ingoing quanta, and the flux $\Gamma n_{F}$ exclude each other in pairs when $\Gamma > 0$; and with two horizons the future-horizon occupancies in the state that is the null vacuum on both past horizons are $n_{b} + \Gamma(n_{c} - n_{b})$ and $n_{c} - \Gamma(n_{c} - n_{b})$, so the conditions on all four half-horizons can hold only if $\Gamma = 0$ or the surface gravities agree (a necessary condition on the occupancies; sufficiency is not claimed). That the field's modes form such a pair is a named hypothesis, not proved.

## lay
A black hole's horizon has two kinds of traffic: things falling in and radiation on its way out. The stored assumption about the quantum state at the horizon was written, for the idealised eternal hole, on the falling-in traffic, and for a hole formed from a collapsing star on the outgoing traffic. This entry shows that the same mathematics works when the assumption is written on the outgoing traffic in both cases, and that a single standard regularity condition covers both, for late times and close to the horizon. It also shows, in a two-channel model, that the falling-in version cannot be combined with "nothing is coming in from far away" to give the usual formula for the radiated flux; the outgoing version can. With a cosmological horizon as well as the hole's, the outgoing versions on the two horizons are compatible with each other, while asking for all four versions at once is ruled out unless the two horizons have the same temperature (whether it is then possible is not shown). None of this derives the assumption; it puts it in the right place.

## one-liner
Posed on the outgoing sector, the edge condition gives the null vacuum on the past horizon of the eternal hole exactly and, through one Hadamard hypothesis, on late ingoing sheets of eternal and collapse holes alike; in a two-channel model, given the scattering hypothesis (Sc), the future-horizon condition with no ingoing quanta does not give the flux $\Gamma n_{F}$, and with two horizons the four conditions hold together only if $\Gamma(n_{c} - n_{b}) = 0$.
