---
id: synthesis.field-strength-cancels-from-the-leading-null-singularity-of-hadamard-dirac-states-on-null-hypersurfaces
kind: claim
version: 7
title: 'Field strength cancels from the leading null singularity of Hadamard kernels'
status: proved
region: synthesis
subject: thermality
tags: [thermal-premises, horizons, car-algebra, null-directions, needs-continuum]
proposed_by:
  kind: ai
  session: 2026-11-02-hs-scaling
ai_involved: 'yes'
credit:
- name: Leon Butler
  role: direction
- name: Claude Opus 5.5
  role: proposal and drafting
  source: Co-Authored-By trailer of the commit that added it
- name: Claude Opus 5.5
  role: notation pass, imaginary unit written as the geometric-algebra pseudoscalar
  version: 4
  source: maintainer pass 2026-11-07 (GA units)
- name: Claude Opus 5.5
  role: unit pass, every imaginary unit resolved to the geometric-algebra unit it stands for
  version: 5
  source: maintainer pass 2026-11-07 (resolve units)
- name: Claude Opus 5.5
  role: 'notation: the smooth kernels of (iii) and (iv) renamed S and S_omega'
  version: 6
  source: maintainer pass 2026-11-07 (decisions, second round)
- name: Claude Fable 5.2
  role: 'one sentence defining gauge invariance for the Dirac field of mass m_0 > 0 by the charge phase of right multiplication by I sigma_3 (audit of op.massive-dirac-unit-audit)'
  version: 7
  source: run 2026-12-09-promising
amendments:
- version: 7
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
  - synthesis.imported-gtg-dictionary@2
  - synthesis.imported-microlocal-hadamard-condition@2
  - synthesis.imported-dirac-hadamard-form-propagates-and-adiabatic-states-are-hadamard@3
  - synthesis.imported-hadamard-parametrix-of-the-squared-dirac-operator-leads-with-van-vleck-root-times-spin-transport@5
  - synthesis.imported-dimock-dirac-car-algebra-on-a-gravitational-field@3
  - synthesis.bulk-hadamard-states-restrict-to-the-generator-condition-on-flat-null-planes@5
  - synthesis.microlocal-condition-on-a-generator-gives-the-local-null-ground-state@6
  proof: proof-main.tex
checked_by:
- kind: check
  ref: check.py::check_plane_wave_field_in_gtg
- kind: check
  ref: check.py::check_closed_form_is_the_synge_function
- kind: check
  ref: check.py::check_null_hypersurface_crossing_the_wave
- kind: check
  ref: check.py::check_transverse_hessian_of_sigma_on_the_horizon
- kind: check
  ref: check.py::check_van_vleck_on_the_generator
- kind: check
  ref: check.py::check_field_strength_cancels_from_the_null_coefficient
- kind: check
  ref: check.py::check_canonical_projector_algebra
- kind: check
  ref: check.py::check_generator_scaling_of_leading_term_and_smooth_differences
- kind: check
  ref: check.py::check_non_commuting_model
- kind: check
  ref: check.py::check_projected_transverse_connection_keeps_only_the_expansion
- kind: proof
  derivation: main
lineage:
  motivated_by:
  - synthesis.hadamard-scaling-limit-premise
  - synthesis.bulk-hadamard-states-restrict-to-the-generator-condition-on-flat-null-planes
  - synthesis.weyl-flat-fields-need-no-scaling-limit-premise-and-robertson-walker-generators-see-the-schwarzian
  - synthesis.c-loc-local-horizon-premise
extraction:
  unit_audit_2026_12_09:
    by: run 2026-12-09-promising
    date: '2026-12-09'
    note: 'Audit of op.massive-dirac-unit-audit (Leon''s decision of 4 December 2026). I_4 stands in this entity only on numbers of kernels, logarithms and regularising shifts, or as the right unit on bispinor values; the defect was that gauge invariance was not defined for m_0 > 0. Restated with right multiplication by I sigma_3 (not a restriction to m_0 = 0) by one sentence at the end of the formal statement. The stored conclusion survives unchanged (synthesis.two-units-on-the-range-of-a-null-projector-and-the-null-vacuum-they-share, clauses (i), (iii), (iv), cited in text, not pinned). No number, check or verdict changes; check.py is unchanged.'
  maintainer_pass_decisions_2:
    by: maintainer-2026-11-07
    date: '2026-11-07'
    note: 'Notation (Leon, second round, answer 8; DECISIONS H5, consistency-R02 item 10): R was the spinor transport rotor of (ii) (U = Delta^{1/2} R, R = 1 in the parallel frame) and also the smooth kernel of (iii) and the remainder kernel R_omega of (iv) and (b). The rotor keeps R (the GA rotor letter); the smooth kernel is now S and the remainder S_omega, in formal and proof. S was unused in the entity''s mathematics. No content change.'
  maintainer_pass_pin_review:
    by: maintainer-2026-11-07
    date: '2026-11-07'
    note: 'Pin review: synthesis.imported-gtg-dictionary repinned 1 -> 2 after reviewing its correction of the component reading in clause (iv) to R(g_mu ^ g_nu) = -R(e_mu ^ e_nu), agreeing with the store''s sign R(B) = -R(hb(B)) the clause already stated, with GA wording in (ii) and (iv); the translation rules are unchanged; the use here holds as cited.'
  maintainer_pass_consistency:
    by: maintainer-2026-11-07
    date: '2026-11-07'
    note: 'No version change: the one-liner brought up to date (it called the leading Hadamard coefficient cited from memory; it is the imported Fact the derivation pins).'
  maintainer_pass_resolve_units:
    by: maintainer-2026-11-07
    date: '2026-11-07'
    note: 'Version 4 -> 5. The infinitesimal shift of the spacetime separation along a time function is written in scalar form with the field unit, the I_4 0 of the boundary values and the regulator sigma_epsilon = sigma + I_4 epsilon s with its transverse integrand (U3 scalar form, citing std-algebra.complexification-is-the-odd-extension(iii); U1, the Hadamard chain), so the regulator and the evaluated kernels and logarithms, already in span{1, I_4}, carry one unit. No i remains; declaration removed. Mathematics, links and checks unchanged.'
  maintainer_pass_ga_units:
    by: maintainer-2026-11-07
    date: '2026-11-07'
    note: 'By Leon''s ruling R2 (7 November 2026) the Hadamard chain carries the field theory''s unit I_4: the null vacuum W_0 = (I_4/2 pi)(u - u'' + I_4 0)^{-1}, the generator terms (u - u'' + I_4 0)^{-1}, the logarithms log(-I_4 s) and log(-I_4(u - u'')), numbers read in span{1, I_4}. Stays: the i0 of a time function and the regulator sigma + i epsilon s with its integrand (a shift of the spacetime separation); declared complex-analysis.'
  open_problem: op.qft-on-gtg-fields
  note: >-
    Bears on clause (b) of the adopted premise (HS), synthesis.hadamard-scaling-limit-premise: the scaling
    limit at a point and the restriction to the generators of a local Rindler horizon commute. Clause (a) is
    the subject of the result
    synthesis.hadamard-dirac-states-scale-to-the-flat-massless-vacuum-at-every-point-of-a-gravitational-field.
    The refutation clause (b) of (HS) names "a curvature term at the order of the null-vacuum singularity" as
    the way (b) would fail. Answer: no such term appears in the coefficient of the null singularity, on any null
    hypersurface generated by affine null geodesics, whatever the Weyl and Ricci field strength along the
    generators and whatever the expansion and shear. The reason is an exact cancellation (proved): the
    transverse integration that produces the delta(y - y') of the generator kernel divides the Van Vleck factor
    Delta^(1/2) of the Hadamard leading term by sqrt(det M), M the transverse Hessian of -sigma, and both are
    fixed by the same Jacobi map A along the generator, M = du Jbar(u') A^-1 J(u), Delta = du^2/det A, so the
    ratio is (a(u) a(u'))^(-1/2) with a the area density, which the canonical normalisation of the generator
    field removes. With the projected Dirac operator (only the derivative along the generator yields
    (u - u')^-1), the coefficient of the null singularity is that of the flat field's null vacuum (computed at
    leading order, with the leading Hadamard coefficient Delta^(1/2) R from the imported Fact and the restriction
    computed as an epsilon-regularised transverse integral). The derivative along the generator also produces
    a log-order term proportional to the expansion, -pi theta (log epsilon + log(-is)) delta^2, and the
    projected transverse spin connection carries the expansion only (an exact Clifford identity); that these
    log epsilon terms cancel is argued, not computed. Since two Hadamard states differ by smooth bisolutions
    (imported Fact), and given the characteristic-data embedding of the generator field (cited from memory),
    (b) holds for all Hadamard states or for none: it is a statement about the parametrix, local geometry, not
    about the state. What is not proved is the remainder bound: that the terms beyond the coincident-label
    coefficient give generator kernels of scaling degree below one; power counting says they do (argued).
    Closest prior art: Kay and Wald (Phys. Rep. 207 (1991) 49) showed that on bifurcate Killing horizons the
    restricted two-point function of a Hadamard state invariant under the Killing flow has the universal
    affine form, and computed the leading singular part on the horizon for the scalar field; there the tidal
    map, expansion and shear vanish, so the cancellation is not tested (cited from memory, not checked).
    Ultralocal restrictions of free fields to general null surfaces are argued in the literature on
    null-surface quantisation (A. Wall, 2011; R. Bousso, Z. Fisher, J. Koeller, S. Leichenauer and A. Wall,
    2016; cited from memory, not used). The Jacobi-map facts (second variation with the null second
    fundamental form, the Wronskian, the Van Vleck determinant on null separation) are standard differential
    geometry, proved in the proof. New in the store: the exact identity on a generic geodesic null
    hypersurface with field strength along the generator, checked exactly on two plane-wave fields crossed by
    a null hypersurface (one with the deviation, Jacobi and tidal maps not commuting), and the reduction of
    (HS)(b) to a state-independent remainder bound. Gauge: the computation uses a rotation gauge in which the
    frame parallel along one generator is the constant background frame (Omega(k) = 0 along it); (HS) is posed
    in a gauge with hb(x0) = 1 and Omega(x0) = 0, which is compatible with it at x0 when the expansion-shear map
    vanishes there (local Rindler horizons), and in any case the results are gauge-covariant. Transport-absent:
    free field theory on a Gauge Theory Gravity field; Gauge Theory Gravity is convenient (one global spinor
    trivialisation; the flat projector algebra applies literally in the parallel gauge). The leading Hadamard
    coefficient U = Delta^(1/2) R and the time-function independence of the i0 prescription, cited from memory
    in version 1, are the imported Fact
    synthesis.imported-hadamard-parametrix-of-the-squared-dirac-operator-leads-with-van-vleck-root-times-spin-transport.
    The characteristic-data embedding stays cited from memory: a search on 2 November 2026 found the Dirac
    characteristic initial value problem stated, with half the field as free data and the flux of the Dirac
    current as norm, by D. Hafner and J.-P. Nicolas, arXiv:0903.0515 (data on a future light cone in a
    geodesically convex neighbourhood; a Lipschitz-hypersurface version on spatially compact fields, not read),
    and for two transversely intersecting null hypersurfaces for the Einstein equations by A. D. Rendall, Proc.
    R. Soc. Lond. A 427 (1990) 221-239 (abstract only); neither was confirmed to cover data on a general null
    hypersurface for the Dirac field, so nothing is imported. The premise (HS) has since been restated
    (version 3): clause (a) is retired, being the result cited above, and clause (b) is now a premise about the
    restricted parametrix, the remainder bound of (iv); "clause (b) of (HS)" here names the clause of its
    version 2.
  maintainer_pass:
    by: maintainer-2026-11-02
    date: '2026-11-02'
    note: 'Version 1 -> 2, at Leon''s decisions of 2 November 2026: uses edges to the imported Fact on the Dirac Hadamard parametrix (new) and to the Dirac Hadamard-form Fact at its version 2 replace the citations from memory of the leading Hadamard coefficient and of the time-function independence; the characteristic-data embedding stays cited from memory (no source confirmed for a general null hypersurface; see note); cross-citation of the clause (a) result added in formal (iv); a sentence records that (HS) has been restated. Statement, proof steps and checks otherwise unchanged.'
  maintainer_pass_hs_bound:
    by: maintainer-2026-11-02
    date: '2026-11-02'
    note: 'Version 2 -> 3, at Leon''s decisions of 2 November 2026 (Hadamard scaling bound): a marked note (formal, proof, technical) records that the argued parts are now proved elsewhere: (ii)''s exclusion of other terms and the log epsilon cancellation and (iv)''s remainder bound by the bound result (synthesis.restricted-dirac-hadamard-parametrix-on-a-null-hypersurface-is-the-null-vacuum-plus-a-bounded-kernel), and (iii) unconditionally by (i) and (iii-a) of the flux-contraction result (synthesis.dirac-states-restrict-to-null-hypersurfaces-through-the-flux-contraction-and-are-thin-layer-limits-under-the-generator-car); the epsilon-regularised restriction is said to depend on the time function by a smooth kernel (the time-function independence of the parametrix Fact concerns bulk distributions); text citations only, no uses edges (those results use this one); the parametrix and Dimock Facts repinned at version 2, the flat null-plane and microlocal-generator results at their current versions (wording only). What the result asserts is unchanged.'
  flags:
  - 'the remainder bound in (iv) is argued here by power counting; it is proved, with the exclusion of other terms of the order of the null singularity in (ii) and the cancellation of the log epsilon terms, by synthesis.restricted-dirac-hadamard-parametrix-on-a-null-hypersurface-is-the-null-vacuum-plus-a-bounded-kernel (marked note; text citation, no uses edge)'
  - 'the leading Hadamard coefficient U = Delta^(1/2) R (Friedlander 1975; Baer, Ginoux and Pfaeffle 2007) and the independence of the i0 prescription from the time function (Kay and Wald 1991; Sahlmann and Verch 2001) are the imported Fact on the Dirac Hadamard parametrix'
  - 'the restriction in (ii) is computed as the epsilon -> 0 limit of the transverse-smeared regularised parametrix, which depends on the time function by a smooth kernel (defined modulo smooth kernels); its agreement with the restriction defined through the characteristic-data embedding is not shown here: by (iii)(b) of synthesis.dirac-causal-propagator-between-nearby-null-leaves-tends-to-the-generator-car-on-every-geodesic-null-hypersurface with the bound result they differ by a bounded kernel containing a smooth time-function-dependent term'
  - 'the characteristic-data embedding of the generator field (data on the hypersurface give a solution of finite norm; flux integral) is cited from memory in the proof; it is (i) of synthesis.dirac-states-restrict-to-null-hypersurfaces-through-the-flux-contraction-and-are-thin-layer-limits-under-the-generator-car, whose (iii-a) makes (iii) unconditional (marked note)'
---

## formal
Units $\hbar = c = 1$. Let $(\hb, \Omega)$ be a gravitational field on four-dimensional flat spacetime (Definition \claimref{obj.synthesis.gtg-flat-spacetime-gauge-fields}) whose derived metric $g$ is smooth and globally hyperbolic on a region $U$ of its invertible region (Fact \claimref{synthesis.imported-gtg-dictionary}), on which gauge-invariant quasi-free Hadamard states of the Dirac field exist. Let $\mathcal{H} \subset U$ be a null hypersurface generated by affinely parametrised null geodesics $u \mapsto X(u, y)$, labels $y$ in an open set of $\R^{2}$, with physical tangent $k$, considered on a geodesically convex neighbourhood of a cut of $\mathcal{H}$. Along each generator take a physical null frame $\{k, n, f_{1}, f_{2}\}$ parallel along $k$, $k\cdot n = 1$, and let the screen plane be the span of $f_{1}, f_{2}$, identified along the generator by the frame, with the positive product $-w\cdot w'$. Let $J(u)$ be the linear function from label displacements to the screen plane (the screen part of $\partial_{\eta}X$), $a(u) = |\det J(u)|$ the area density of $\mathcal{H}$ in its labels, $B = J'J^{-1}$ the expansion-shear function (expansion $\theta = \mathrm{tr}\,B$), $T(w) = -(\mathcal{R}(w\wedge k)\cdot k)_{\perp}$ the tidal function of the field strength along $k$ (so $J'' = -TJ$), $A(u, u')$ the Jacobi map ($A'' = -TA$, $A(u') = 0$, $A'(u') = 1$), and $\bar X$ the adjoint for the screen product. Let $\sigma$ be the Synge function of $g$ and $\Delta$ its Van Vleck determinant; boundary values carry the $I_{4}0$ of a time function (an infinitesimal shift of the spacetime separation, written in scalar form as a shift of $\sigma$ by a number: the square of a shifted vector is a number, Theorem \claimref{std-algebra.complexification-is-the-odd-extension}(iii); every value, the null-vacuum kernel and the logarithms included, is a number read in $\mathrm{span}\{1, I_{4}\}$, with the field theory's unit $I_{4}$) (the independence of the bulk distributions from the time function: Fact \claimref{synthesis.imported-hadamard-parametrix-of-the-squared-dirac-operator-leads-with-van-vleck-root-times-spin-transport}(c); the $\epsilon$-regularised restriction of (ii) depends on it by a smooth kernel, so it is defined modulo smooth kernels, note below).
\begin{enumerate}
\item[(i)] \emph{(Transverse Hessian and Van Vleck factor; proved, computed.)} For $x = X(u, y' + \eta)$, $x' = X(u', y')$, $u \neq u'$, $\sigma(x, x') = -\tfrac12 M(u, u')(\eta, \eta) + O(|\eta|^{3})$, $M$ the Hessian of $-\sigma$ in the labels, with
\[
M(u, u')(\eta, \eta') = (u - u')\,\bigl(J(u')\eta\bigr)\star\bigl(A(u, u')^{-1}J(u)\eta'\bigr),\qquad \Delta(X(u, y'), X(u', y')) = \frac{(u - u')^{2}}{\det A(u, u')},
\]
$\star$ the screen product (in matrix reading $M = (u - u')J(u')^{T}A^{-1}J(u)$), hence
\[
\frac{\Delta^{1/2}}{\sqrt{\det M}} = \bigl(a(u)\,a(u')\bigr)^{-1/2}.
\]
The tidal function (its trace, the Ricci term, and its trace-free Weyl part), the expansion and the shear of $\mathcal{H}$ change $\Delta$, $\det M$ and $a$ but cancel from this ratio. Exactly computed on two plane-wave fields crossed by null hypersurfaces with both parts of $T$, the expansion and the shear nonzero, one with $J$, $A$ and $T$ not commuting.
\item[(ii)] \emph{(The leading restricted Dirac kernel; computed at leading order.)} Let $\psi$ be the free Dirac field of mass $m_{0} \ge 0$ on $(\hb, \Omega)$ and $\omega$ a gauge-invariant quasi-free Hadamard state (Fact \claimref{synthesis.imported-microlocal-hadamard-condition}(b)), whose two-point functions near $\mathcal{H}$ are the Dirac operator applied to a Hadamard parametrix of its square plus a smooth kernel (Fact \claimref{synthesis.imported-dirac-hadamard-form-propagates-and-adiabatic-states-are-hadamard}(a)), with leading coefficient $U = \Delta^{1/2}R$, $R$ the spinor transport rotor along the geodesic (Fact \claimref{synthesis.imported-hadamard-parametrix-of-the-squared-dirac-operator-leads-with-van-vleck-root-times-spin-transport}(a), (b)). With $\Lambda = \tfrac12 nk$ the canonical projector and the canonical generator field $\psi_{\mathcal{H}}(u, y) = \sqrt{2a(u, y)}\,\Lambda\psi(X(u, y))$, labels as multiplicity space $K = L^{2}(\R^{2}, d^{2}y)\otimes V_{\Lambda}$ as in Theorem \claimref{synthesis.bulk-hadamard-states-restrict-to-the-generator-condition-on-flat-null-planes}, and the restriction computed as the $\epsilon \to 0$ limit of the transverse-smeared regularised kernel, the term of $\omega(\psi_{\mathcal{H}}^{*}(u', y')\psi_{\mathcal{H}}(u, y))$ coming from the coincident-label coefficient of $U/\sigma$ and of the form $c(u, u')(u - u' + I_{4}0)^{-1}\delta^{2}(y - y')$ is
\[
W_{0}(u, u')\,\delta^{2}(y - y')\,\Lambda,\qquad W_{0}(u, u') = \frac{I_{4}}{2\pi}(u - u' + I_{4}0)^{-1},
\]
the flat field's null vacuum (that theorem's (ii) at $m_{0} = 0$), with no correction from the field strength, the expansion, the shear or the mass. It comes only from the projected Dirac operator, $\Lambda\,p\,e_{0}\Lambda = (p\cdot k)\Lambda$, acting along $k$, where $R = 1$ in the parallel frame and the canonical factor $(a(u)a(u'))^{1/2}$ times $\Delta^{1/2}/\sqrt{\det M}$ is $1$ by (i). The same derivative and the transverse part of the projected Dirac operator also give log-order terms, $-\pi\theta(u)(\log\epsilon + \log(-I_{4}s))\delta^{2}(y - y')$ and connection and first-order transport terms; the projected transverse connection carries the expansion only ($\Lambda f^{a}\Omega(f_{a})e_{0}\Lambda = \theta\Lambda$ when $\Omega(f_{a})\cdot k = B(f_{a})$; exact), and none of these terms has a derivative along $k$. That no other term contributes at the order of $(u - u' + I_{4}0)^{-1}\delta^{2}$, and that the $\log\epsilon$ terms cancel, is part of the argued bound of (iv).
\item[(iii)] \emph{(State independence; proved, given the imported Facts and the characteristic-data embedding of the generator field, cited from memory.)} For two gauge-invariant quasi-free Hadamard states the restricted kernels differ, in each $K$-component with compactly supported transverse profiles, by a smooth function of $(u, u')$, and $\lambda S(u_{0} + \lambda x, u_{0} + \lambda x') \to 0$ at rate $\lambda$ for every smooth $S$. So whether the generator scaling limit of the restriction at a point of $\mathcal{H}$ is the null vacuum, and whether the restriction satisfies the generator microlocal condition of Theorem \claimref{synthesis.microlocal-condition-on-a-generator-gives-the-local-null-ground-state}(i), is the same for every such state: a property of $(\hb, \Omega)$ and $\mathcal{H}$.
\item[(iv)] \emph{(What it leaves of (HS)(b).)} Write the restricted kernel as $W_{0}\otimes\id_{K} + S_{\omega}$. By (iii), at a point $x_{0} = X(u_{0}, y_{0})$ of $\mathcal{H}$, clause (b) of Premise \claimref{synthesis.hadamard-scaling-limit-premise} holds for every gauge-invariant quasi-free Hadamard state of the Dirac field if and only if, for one of them, $\lambda S_{\omega}(u_{0} + \lambda x, u_{0} + \lambda x') \to 0$ in each $K$-component with compactly supported transverse profiles (proved). By (ii), $S_{\omega}$ has no coincident-label term of the order of the null singularity with a field-strength coefficient; it collects the higher orders of $\sigma$ and $U$ in the label difference, the spinor transport off the generator, the log-order terms of (ii), $V\log\sigma$, the mass term and the smooth part. That these give generator kernels of scaling degree below one, uniformly in the transverse profiles, with the $\log\epsilon$ terms cancelling, is argued and not proved here: it is the one ingredient (HS)(b) still needs. (Here (HS)(b) is the clause (b) of version 2 of the premise; the premise has since been restated as this bound, posed on the restricted parametrix. Its bulk clause (a) is Theorem \claimref{synthesis.hadamard-dirac-states-scale-to-the-flat-massless-vacuum-at-every-point-of-a-gravitational-field}.)
\end{enumerate}
Nothing in (i) to (iii) uses vanishing expansion or shear at $x_{0}$: the conclusions are the same for every geodesic null hypersurface through $x_{0}$ tangent to a given null plane, so the choice of local Rindler horizon does not matter. The computation uses a rotation gauge in which the frame parallel along a generator is the constant background frame ($\Omega(k) = 0$ along it); this is compatible with the gauge $\hb(x_{0}) = 1$, $\Omega(x_{0}) = 0$ of (HS) at $x_{0}$ when $B(x_{0}) = 0$, and the results are gauge-covariant in any case. Clause (b) scales the generator parameter at fixed transverse profiles, so it tests every generator of the cut $u = u_{0}$ in the profiles' support, not $x_{0}$ alone; it needs the Hadamard property near that cut, which the states of (HS), Hadamard on $U$, have.

\emph{Note (later results; added 2 November).} What this result leaves argued is now proved elsewhere in the store, by results that use this one (cited here in text only). The remainder bound of (iv), with the two parts of it named in (ii), that no other term contributes at the order of $(u - u' + I_{4}0)^{-1}\delta^{2}(y - y')$ and that the $\log\epsilon$ terms cancel, is Theorem \claimref{synthesis.restricted-dirac-hadamard-parametrix-on-a-null-hypersurface-is-the-null-vacuum-plus-a-bounded-kernel} ((i) to (iii)), on every piece of a geodesic null hypersurface whose distinct generators are spacelike separated, for every mass. (iii) holds without the cited embedding: the characteristic-data embedding of the generator field is (i) of Theorem \claimref{synthesis.dirac-states-restrict-to-null-hypersurfaces-through-the-flux-contraction-and-are-thin-layer-limits-under-the-generator-car} (the flux contraction), and the smooth-difference statement is its (iii-a). The $\epsilon$-regularised restriction of (ii) depends on the time function by a smooth kernel (Theorem \claimref{synthesis.restricted-dirac-hadamard-parametrix-on-a-null-hypersurface-is-the-null-vacuum-plus-a-bounded-kernel}(ii)): it, and the remainder, are defined for a chosen time function and modulo smooth kernels; the time-function independence of Fact \claimref{synthesis.imported-hadamard-parametrix-of-the-squared-dirac-operator-leads-with-van-vleck-root-times-spin-transport}(c) is a statement about the bulk distributions. Clause (b) of version 2 of (HS) is now part of Theorem \claimref{synthesis.hadamard-scaling-limit-premise}, with Theorem \claimref{synthesis.dirac-causal-propagator-between-nearby-null-leaves-tends-to-the-generator-car-on-every-geodesic-null-hypersurface}. What this result asserts is unchanged.

\emph{The unit and gauge invariance.} A gauge-invariant state is one invariant under the charge phase $\psi \mapsto \psi e^{I\sigma_{3}\theta}$, right multiplication by the unit that commutes with the massive Dirac operator ($I\sigma_{3} = \gamma_{2}\gamma_{1}$; on bispinor values it is the right unit $x \mapsto xI_{4}$); numbers are written in $\mathrm{span}\{1, I_{4}\}$ and act on the even values of the generator field through that unit. At $m_{0} = 0$ left multiplication by $I_{4}$ may be used instead; the null vacuum is the same state for both (Theorem \claimref{synthesis.two-units-on-the-range-of-a-null-projector-and-the-null-vacuum-they-share}(i), (iii), (iv)).

## technical
Clause (b) of the scaling-limit premise (HS) says that near a point of a gravitational field, the state of the Dirac field on the light rays of a local horizon looks like the null vacuum, the state the series' horizon temperature needs. Its stated way to fail is a curvature term at the order of the null singularity. This result shows that the coefficient of that singularity carries no such term, on every null hypersurface built from null geodesics, whatever the field strength along the light rays and however the rays converge or shear.

The singularity of a Hadamard state across a null hypersurface comes from points on nearby light rays: integrating over the transverse separation turns the leading term $\Delta^{1/2}/\sigma$ into a delta function in the transverse labels with coefficient $\Delta^{1/2}/\sqrt{\det M}$, $M$ the transverse Hessian of $-\sigma$. Both $\Delta$ and $M$ are fixed by the Jacobi map of the light ray, and their ratio is exactly the inverse square root of the area densities at the two points, which the normalisation of the light-ray field removes (proved). The Dirac projector keeps only the derivative along the ray for the term singular as the inverse separation, so its coefficient is the flat one (computed at leading order, with the standard leading Hadamard coefficient imported from the literature); log-order terms carrying the expansion also appear, and their cancellation is argued. Because two Hadamard states differ by smooth kernels, clause (b) is a property of the field and the hypersurface, the same for all Hadamard states (given the characteristic-data embedding of the light-ray field, cited from memory). What remains is a bound on the lower-order terms of the Hadamard parametrix restricted to the hypersurface, argued by power counting and not proved here. (Note added later: that bound, with the cancellation of the logarithms, is proved by a later result in the store for the regularised restriction, which depends on the time function only by a smooth kernel; a second later result supplies the light-ray embedding, so the state independence no longer rests on a cited step.) The exact checks use plane-wave fields crossed by a null hypersurface, where the Synge function and the Jacobi maps are rational, one of them with non-commuting maps. The result is transport-absent.

## lay
The series assumes that, looked at closely along the light rays that make up a small horizon, any reasonable quantum state of the electron field resembles empty space, even where gravity is present. One way this could fail is if gravity's tidal stretching of the light rays left a mark on the state at the shortest distances. This result shows that, at the leading order, it does not: the tidal effects change how light rays spread and how distances between them are measured, but the two changes cancel exactly. It also shows that the assumption is either true for all reasonable states or for none, so it is really a question about gravity's geometry, not about which state the world is in. Smaller correction terms needed a technical estimate, argued here and proved by a later result.

## one-liner
On any null hypersurface generated by null geodesics of a gravitational field, Weyl and Ricci field strength along the generators, expansion and shear cancel exactly from the coefficient of the leading null singularity of a restricted Hadamard Dirac kernel ($\Delta^{1/2}/\sqrt{\det M} = (a(u)a(u'))^{-1/2}$, proved), which at leading order in the canonical normalisation is the null vacuum (computed, with the leading Hadamard coefficient imported as a Fact); Hadamard states differ there by smooth kernels, so (HS)(b) is state-independent and reduces to one remainder bound on the parametrix, argued here (and proved by a later result, cited in a note).
