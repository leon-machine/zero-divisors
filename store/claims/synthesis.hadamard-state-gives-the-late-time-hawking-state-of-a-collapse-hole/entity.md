---
id: synthesis.hadamard-state-gives-the-late-time-hawking-state-of-a-collapse-hole
kind: claim
version: 3
title: 'Collapse hole: Hadamard scaling limit at the horizon, and the per-ray late-time state'
status: proved
region: synthesis
subject: thermality
tags: [horizons, thermal-premises, hawking-temperature, car-algebra]
proposed_by:
  kind: ai
  session: 2026-12-03-r-theorem
ai_involved: 'yes'
credit:
- name: Leon Butler
  role: direction (the request that Premise (R) be derived as a theorem, by any route, from premises with no temperature in them)
- name: Claude Fable 5.2
  role: proposal, proof and drafting
  source: run 2026-12-03-r-theorem
- name: Claude Opus 5.5
  role: 'maintainer pass, version 2: hypothesis (G) deleted at every level and the stored gauge-covariance theorem pinned and cited in its place'
  version: 2
  source: maintainer pass 2026-12-04
- name: Claude Fable 5.2
  role: 'one sentence defining gauge invariance for the Dirac field of mass m_0 > 0 by the charge phase of right multiplication by I sigma_3 (audit of op.massive-dirac-unit-audit)'
  version: 3
  source: run 2026-12-09-promising
amendments:
- version: 2
  kind: restatement
  defect: 'the statement carried the gauge covariance of the stored scaling-limit theorem as a hypothesis (G), saying the store held no result for it; that covariance is a stored theorem (synthesis.gauge-covariance-of-the-generator-field-and-of-the-hadamard-scaling-limit, clause (iv)), so clauses (ii), (iii-a) and (iii-b) hold without (G)'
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
  - synthesis.hadamard-scaling-limit-premise@9
  - synthesis.null-vacuum-singularity-under-reparametrisation-and-dilation@1
  - synthesis.null-vacuum-on-a-horizon-generator@1
  - hawking.i-state-continuum@5
  - hawking.imported-quasi-free-states-car-algebra@2
  - synthesis.imported-dirac-hadamard-form-propagates-and-adiabatic-states-are-hadamard@3
  - synthesis.imported-microlocal-hadamard-condition@2
  - singularity.connection-bivector-computed@5
  - singularity.euclidean-section-period@6
  - synthesis.imported-gtg-dictionary@2
  - synthesis.gauge-covariance-of-the-generator-field-and-of-the-hadamard-scaling-limit@1
  proof: proof-main.tex
checked_by:
- kind: proof
  derivation: main
- kind: check
  ref: check.py::check_scaling_limit_survives_a_reparametrisation_that_is_only_c1
- kind: check
  ref: check.py::check_in_state_at_any_temperature_is_in_the_class
- kind: check
  ref: check.py::check_bounded_remainder_scales_away_at_the_rate_of_the_dilation
- kind: check
  ref: check.py::check_kruskal_parameter_is_regular_and_dilated_on_the_ingoing_sheet
- kind: check
  ref: check.py::check_limit_state_on_the_exterior_half_is_kms_at_two_pi_over_kappa
- kind: check
  ref: check.py::check_schwarzian_of_the_kruskal_parameter_at_the_crossing_is_finite
lineage:
  motivated_by:
  - singularity.r-regularity-fixed-locus
  - synthesis.collapsing-hole-flux-from-ground-state-on-the-ingoing-sheet
  - synthesis.collapse-in-vacuum-regular-at-future-horizon-selects-hawking-temperature
extraction:
  unit_audit_2026_12_09:
    by: run 2026-12-09-promising
    date: '2026-12-09'
    note: 'Audit of op.massive-dirac-unit-audit (Leon''s decision of 4 December 2026). I_4 stands in this entity only on numbers of kernels, logarithms and regularising shifts, or as the right unit on bispinor values; the defect was that gauge invariance was not defined for m_0 > 0. Restated with right multiplication by I sigma_3 (not a restriction to m_0 = 0) by one sentence at the end of the formal statement. The stored conclusion survives unchanged (synthesis.two-units-on-the-range-of-a-null-projector-and-the-null-vacuum-they-share, clauses (i), (iii), (iv), cited in text, not pinned). No number, check or verdict changes; check.py is unchanged.'
  maintainer_pass_2026_12_04_ks:
    by: maintainer-2026-12-04
    date: '2026-12-04'
    note: 'Version 1 -> 2, at Leon''s decision of 4 December 2026 (D1): hypothesis (G), the gauge covariance of the stored scaling-limit theorem, is deleted at the formal, technical and one-liner levels and in the proof, and synthesis.gauge-covariance-of-the-generator-field-and-of-the-hadamard-scaling-limit@1 is pinned (its clause (iv) is (G) of this result; premise() called in the check of the change of parameter at the crossing). Clauses (ii), (iii-a) and (iii-b) now hold under (Had) alone, (iii-b) in the per-ray model (T) as before. The note below keeps its wording as the record of the first filing; its decision (2) is taken by this version.'
  open_problem: op.r-premises-external
  note: >-
    Filed against op.r-premises-external, for the request that Premise (R) be derived as a theorem from premises
    that carry no temperature and no period, for holes formed by collapse. Where it stands: the content of (R) on
    the continuum is a theorem for a state of the per-ray model in the class that the Hadamard form (with (G)) gives on the sheet, and for the field only as a scaling limit sheet by sheet (clause (iii-a)); it is not a
    theorem about the late-time state of the field (clause (iii-c)). Route: assembly of stored results. The
    Hadamard scaling-limit theorem (synthesis.hadamard-scaling-limit-premise, clause (b)) is applied on the
    ingoing null sheet through a late point of the future horizon; the reparametrisation and dilation theorem
    carries the bounded remainder to the regular parameter U and scales it away; the premise-free theorem on the
    null vacuum of one generator gives the factor 2 pi on the exterior half. New in this entry: the lemma of
    clause (i) (the scaling limit survives a change of parameter that is only C^1, by an operator argument, with
    the slope-jump and orientation counter-statements); the sheet is not a local Rindler horizon, and the passage
    from small pieces of it to the whole sphere of generators (distinct generators are not causally related);
    clause (iv), which extends the null-shell result (analytic map, vacuum in-state) to C^1 maps and in-states at
    any temperature, in the same model. Overlap with stored results: clause (iii-a) is an instance of the stored
    scaling-limit theorem, clauses (b) and (d), on a particular sheet, with the stored null-vacuum theorem (iii);
    clause (iii-b) is clause (v) of synthesis.collapsing-hole-flux-from-ground-state-on-the-ingoing-sheet (version
    6) with its condition discharged by the stored Hadamard theorem, and that result's clause (vi) already says,
    as argued, that a Hadamard-type condition suffices; the preamble rederives its clauses (i), (ii) (Kruskal
    parameter, r affine, the dilation) and the Schwarzian of the null-shell result. If the maintainer takes
    decision (4) below, this entry reduces to the lemma (i), clause (ii) and clause (iv), with (iii-b) a one-line
    corollary of the stored clause (v). Audit of the two stored collapse results, done before this entry was
    written. The null-shell result (synthesis.collapse-in-vacuum-regular-at-future-horizon-selects-hawking-
    temperature, version 5) holds given J3 only. The ingoing-sheet result (version 6) lists ten postulates under
    holds given; they enter through two of its eight uses edges and through no step of its proof. Its edge to
    synthesis.positive-null-energy-gives-r-premises brings (N+): the proof takes from that theorem its clauses (i)
    and (ii) and the name of the boost, and both clauses are, in that theorem's own text, citations of
    synthesis.null-vacuum-on-a-horizon-generator (ii) and (iii), which assume no premise. Its edge to
    synthesis.r-loc-needs-sheet-labelled-modes brings (R), (R_Lambda), (C_loc), the intrinsic clock (IC), (P),
    (C1), (C2) and tameness: the proof takes from that proposition one phrase, the name of the labelling of mode
    sets by null direction, and no statement. This entry has neither edge, and its past cone has none of those
    postulates; because (Had), (G) and (T) are named in the statement and carry no edge, the build reports that it
    holds given nothing, although clause (iii-b) holds only in a model: the wording carries the restriction. Kill
    conditions registered before computing: (C1) a step needs (R), (N+), a stationarity of the state or a period
    that cannot be removed: did not fire (the limit exists because the remainder is bounded, not because the state
    is invariant); (C2) the general collapse needs more than a C^1 ray-tracing map and the Hadamard form: did not
    fire in the per-ray model (C^1 with nonzero derivative at the last escaping ray suffices by clause (i), and a
    slope jump there fails); (C-id) the identification of the per-ray carrier with the generator field of the
    Hadamard theorem needs more than the stored premises: fired in this sense, that per-ray transport (T) holds
    for no channel of the Dirac field, so the late-time clause is a statement about the model; (T) has no period
    in it. What is weaker than the request: the late-time statement is for the per-ray model, not the field; the
    result is on the continuum, with the unit I_4 and the dilation flow, and the stored wording of (R), on ladders
    with the unit J and a phase-acting flow, is not delivered (it is reached, for the limit state only and mode by
    mode, through a discretisation result and the window reading of the atom's ladders, with weak convergence and
    no rate); the Hadamard clause (ii) is for the free Dirac field only and rests on the gauge hypothesis (G).
    Decisions for the maintainer: (1) whether (T) is recorded as a modelling premise of its own (it is not a
    clause of J3 as stored; no assumes edge is declared here); (2) the gauge hypothesis (G): restate clause (b) of
    the stored scaling-limit theorem without the gauge condition, or store its displacement covariance (of the
    flux trace, the area density, the projector and the affine parameter), after which (G) is discharged; (3)
    whether (Had) is recorded as an assumes edge to synthesis.hadamard-deposit-premise for the series' deposited
    state (none is declared; the clauses hold for every Hadamard state); (4) whether the ingoing-sheet result is
    repinned from synthesis.positive-null-energy-gives-r-premises to synthesis.null-vacuum-on-a-horizon-generator
    and its naming citation of synthesis.r-loc-needs-sheet-labelled-modes turned into a mention; (5) whether the
    note on Premise (R), which says that for a hole formed by collapse (R) remains a premise, is amended to cite
    this entry for the per-ray model; (6) whether the lemma of clause (i) is split out and synthesis.null-vacuum-
    singularity-under-reparametrisation-and-dilation(i) cites it for the C^1 case; (7) the id still says that the
    Hadamard state gives the late-time Hawking state, which is true of the model only; renaming is the
    maintainer's call. Prior art, not premises, cited from memory and not read for this entry: S. W. Hawking, 1975
    (reference Hawking1975), for the effect and the ray-tracing argument; K. Fredenhagen and R. Haag, 1990
    (reference FredenhagenHaag1990), for the derivation in four dimensions from the short-distance form of the
    state at the horizon, including the backscatter left out here; R. Haag, H. Narnhofer and U. Stein, 1984, for
    the scaling-limit route to the horizon temperature. No novelty is claimed for the physics; what is new to the
    store is the C^1 lemma with its exact counter-statements, the scaling limit on the ingoing sheet over the
    whole sphere of generators, and the exact checks. Ledger: transport-absent (expected: the result recovers
    standard physics and is not evidence for the transport completion).
---

## formal
Units $\hbar = c = 1$. Numbers are read in $\mathrm{span}\{1, I_{4}\}$, $I_{4}$ the field theory's unit. \emph{Carrier.} For an open interval $J \ni 0$ of a parameter $U$ and a separable space $K$ of transverse and internal labels, $\mathfrak{h}_{J} = L^{2}(J, dU)\otimes K$ and $\CAR(\mathfrak{h}_{J})$ is the continuum mode space of Definition \claimref{obj.hawking.continuum-mode-space} on a piece of one null generator, with fields of weight $\tfrac12$. A gauge-invariant quasi-free state $\omega$ on it is given by its symbol $S$, $0 \le S \le 1$, $\omega(a^{*}(f)a(g)) = \ip{g}{Sf}$ (Fact \claimref{hawking.imported-quasi-free-states-car-algebra}). The null vacuum $\omega_{0}$ of Theorem \claimref{synthesis.null-vacuum-on-a-horizon-generator}(ii) has symbol $P_{-} = \chi_{(-\infty,0)}(P)\otimes\id_{K}$ on $L^{2}(\R, dU)\otimes K$ and kernel $W_{0}(U, U') = \tfrac{I_{4}}{2\pi}(U - U' + I_{4}0)^{-1}\otimes\id_{K}$. The weight-$\tfrac12$ dilation is $(D_{\varepsilon}f)(U) = \varepsilon^{-1/2}f(U/\varepsilon)$, $\varepsilon > 0$, unitary on $L^{2}(\R, dU)\otimes K$; it commutes with $P_{-}$. \emph{Definition (SL).} With $E_{J}$ the projection onto $\mathfrak{h}_{J}$, the state has the null vacuum as its scaling limit at $U = 0$ if $S_{\varepsilon} := D_{\varepsilon}^{*}E_{J}SE_{J}D_{\varepsilon} \to P_{-}$ weakly as $\varepsilon \to 0^{+}$; it has it \emph{on the side} $U < 0$ if $\ip{g}{S_{\varepsilon}f} \to \ip{g}{P_{-}f}$ for all $f, g$ supported in $U < 0$. By quasi-freeness (SL) is the convergence $\omega\circ\delta_{\varepsilon} \to \omega_{0}$ on every element of the algebra of a bounded piece, $\delta_{\varepsilon}(a(f)) = a(D_{\varepsilon}f)$. A kernel $W_{0}$ plus a function bounded near $(0, 0)$ has (SL) (Theorem \claimref{synthesis.null-vacuum-singularity-under-reparametrisation-and-dilation}(ii)).

\emph{Setting.} Let $(\hb, \Omega)$ be a gravitational field on flat spacetime (Definition \claimref{obj.synthesis.gtg-flat-spacetime-gauge-fields}), spherically symmetric, whose derived metric is smooth and globally hyperbolic on a region $\mathcal{O}$, and which on a subregion $\mathcal{O}_{\mathrm{ext}} \subset \mathcal{O}$ is the Schwarzschild field of mass $M$ in the Painlev\'e-Gullstrand gauge, $\hb = 1 - \beta P$, $\beta^{2} = 2M/r$, with the rotation-gauge field of Proposition \claimref{singularity.connection-bivector-computed}: a hole formed by collapse, $\mathcal{O}_{\mathrm{ext}}$ the region outside the matter. The background translation $t \mapsto t + \tau$ is a symmetry of the field on $\mathcal{O}_{\mathrm{ext}}$ (Fact \claimref{synthesis.imported-gtg-dictionary}(vi)), with future horizon $\mathcal{H}^{+} = \{r = 2M\}$ and surface gravity $\kappa = 1/(4M)$ (Theorem \claimref{singularity.euclidean-section-period}). Let $v$ be the advanced label of the ingoing radial null worldlines, $N_{c} = \{v = c\}$ the ingoing sheet, and suppose $\mathcal{O}_{\mathrm{ext}}$ contains a neighbourhood of the piece $N = \{v = c,\ |r - 2M| < \delta\}$ of it, which crosses $\mathcal{H}^{+}$ in the sphere $\Sigma_{c}$. On $N$, $r$ is an affine parameter of the generators and $U := (1 - \rho)\,e^{\rho - 1}$, $\rho = r/2M$, is a parameter with $dU/d\rho = -\rho\,e^{\rho - 1} \ne 0$, zero exactly on $\Sigma_{c}$, negative outside and increasing to the future; the symmetry maps the point of $N_{c}$ with parameter $U$ and the outgoing radial null worldline through it to the point of $N_{c + \tau}$ on the worldline through the point $e^{-\kappa\tau}U$ of $N_{c}$ (it is $e^{\kappa c - 1}$ times the function $U$ of clause (i) of Theorem \claimref{synthesis.collapsing-hole-flux-from-ground-state-on-the-ingoing-sheet}, which is not a premise here; the facts are rederived). Let $\psi$ be the free Dirac field of mass $m_{0} \ge 0$ on $\mathcal{O}$ and $\psi_{N}$ its canonical generator field on $N$ (the flux trace $\sqrt{2a}\,\Lambda\psi$ of Theorem \claimref{synthesis.hadamard-scaling-limit-premise}), read in the parameter $U$ with weight $\tfrac12$, with $K = L^{2}(\Sigma_{c})\otimes V_{\Lambda}$.

\emph{Hypotheses.} (Had) $\omega$ is a gauge-invariant quasi-free state of $\psi$ whose two-point functions have the Hadamard form on $\mathcal{O}$ (Fact \claimref{synthesis.imported-microlocal-hadamard-condition}(b), with the time orientation in which $t$ increases to the future). By Fact \claimref{synthesis.imported-dirac-hadamard-form-propagates-and-adiabatic-states-are-hadamard}(b) it is enough that they have it on a neighbourhood of one Cauchy surface of $\mathcal{O}$, for instance one before the collapse. \emph{Gauge.} The conclusion of Theorem \claimref{synthesis.hadamard-scaling-limit-premise}(b), which is stated in a gauge with $\hb = 1$ at the point, holds in every gauge, in particular in the Painlev\'e-Gullstrand gauge, where $\hb = 1 - \beta P$ is not the identity at the crossing (Theorem \claimref{synthesis.gauge-covariance-of-the-generator-field-and-of-the-hadamard-scaling-limit}(iv)); it is used in (ii), (iii-a) and (iii-b). In version 1 this was a hypothesis, (G). (T) (Per-ray transport; a model, not a property of the field.) The outgoing sector near $\mathcal{H}^{+}$ is one weight-$\tfrac12$ field per outgoing radial null worldline, constant along it: the map $\alpha_{\tau}$ induced by the symmetry on the modes of the sheet is $\delta_{\varepsilon}$, $\varepsilon = e^{-\kappa\tau}$. (T) holds for the exactly decoupled chiral carrier of the two stored collapse results. It holds for no channel of the free Dirac field, massless or massive (every channel has $\lambda = \pm(j + \tfrac12) \ne 0$ and the two movers are coupled; companion result, clause (ii)); for the field it is the leading behaviour of modes scaled into the horizon, with corrections of order $\sqrt{1 - 2M/r}$ at the mode's position that do not decay with $\tau$ (argued, not proved here). No hypothesis contains a temperature, a period, or an invariance of $\omega$ under the symmetry or under null translations; Premise (R) (\claimref{singularity.r-regularity-fixed-locus}) and Premise (N$_{+}$) (\claimref{synthesis.n-plus-null-ground-state}) are not assumed. The partial-wave reduction J3 (Premise \claimref{hawking.joint-j3-s-wave-reduction}) is not a hypothesis: its stored text speaks of channels and current bosons and has no transport clause.
\begin{enumerate}
\item[(i)] \emph{(Lemma: the scaling limit survives a $C^{1}$ change of parameter.)} Let $I, J$ be open intervals containing $0$ and $\xi : J \to I$ a $C^{1}$ bijection with $\xi(0) = 0$ and $\xi' > 0$. The weight-$\tfrac12$ pull-back $(Vf)(U) = \xi'(U)^{1/2}f(\xi(U))$ is unitary from $\mathfrak{h}_{I}$ onto $\mathfrak{h}_{J}$, and a state with symbol $S$ in the parameter $\lambda = \xi(U)$ has symbol $VSV^{*}$ in the parameter $U$. If $S$ has (SL) at $\lambda = 0$, then $VSV^{*}$ has (SL) at $U = 0$. The same holds on one side with $\xi$ of class $C^{1}$ on that side up to $0$, with nonzero one-sided derivative. Only $C^{1}$ is used: the remainder need not be bounded (for $\xi'(U) = (1 + |U|^{1/2})^{2}$ the pulled-back null vacuum has a remainder of modulus $\tfrac13|U|^{-1/2}(1 + O(|U|^{1/2}))$ at $(U, 0)$, outside the class of Theorem \claimref{synthesis.null-vacuum-singularity-under-reparametrisation-and-dilation}(i), which asks for $C^{3}$). The hypothesis cannot be weakened to continuity with one-sided slopes, and the orientation matters (maps differentiable at $0$ with $\xi'$ discontinuous there are neither covered nor excluded). If $\xi' < 0$ (the pull-back then taken with $|\xi'|^{1/2}$) the limit is the state with symbol $1 - P_{-}$, the ground state for the reversed translations: the orientation of the parameter is a datum. If $\xi$ is continuous with one-sided slopes $a \ne b$ at $0$, both positive, the scaling limit of the pulled-back null vacuum has kernel $\tfrac{I_{4}}{2\pi}(ab)^{1/2}(aU - bU')^{-1}$ for $U < 0 < U'$, which differs from $W_{0}$ by a nonzero kernel homogeneous of degree $-1$, and is $W_{0}$ on each side separately.
\item[(ii)] \emph{(A Hadamard state is in the class on the ingoing sheet.)} Under (Had), for every pair of transverse profiles of class $C^{4}$ on $\Sigma_{c}$ the two-point function of $\psi_{N}$ in the affine parameter is $W_{0}\otimes\id_{K}$ plus a function bounded near the crossing (Theorem \claimref{synthesis.hadamard-scaling-limit-premise}(b) for profiles supported in one small piece of $N$; for profiles with disjoint supports the kernel is smooth, because points on distinct generators of $N$ are not causally related). The same holds in the parameter $U$ (Theorem \claimref{synthesis.null-vacuum-singularity-under-reparametrisation-and-dilation}(i); here $U$ is analytic in $r$ with Schwarzian $-3/(4M^{2})$ at the crossing). Hence the restriction of $\omega$ to $\CAR(\mathfrak{h}_{J})$, $J = (-U_{1}, U_{1})$, has (SL) at $U = 0$: for all $F, G \in L^{2}(\R, dU)\otimes K$, $\omega(\psi_{N}(E_{J}D_{\varepsilon}G)^{*}\psi_{N}(E_{J}D_{\varepsilon}F)) \to \omega_{0}(\psi(G)^{*}\psi(F))$ (the projection $E_{J}$ onto the piece as in Definition (SL); it is the identity on $D_{\varepsilon}F$ for $F$ of compact support once $\varepsilon$ is small), and for $F = f\otimes\chi$, $G = g\otimes\chi'$ with $f, g$ bounded of compact support and $\chi, \chi'$ of class $C^{4}$ the difference is at most $\varepsilon\,C_{\chi,\chi'}\,\|f\|_{1}\|g\|_{1}$ once $\varepsilon$ is small, $C_{\chi,\chi'}$ the bound of the remainder.
\item[(iii-a)] \emph{(The field: scaling limit at the crossing.)} Under (Had), for every $A$ in $\mathfrak{A}_{\mathrm{ext}} = \CAR(L^{2}((-U_{1}, 0), dU)\otimes K)$, the algebra of the exterior outgoing modes near the horizon,
\[
\lim_{\varepsilon\to 0^{+}}\omega(\delta_{\varepsilon}(A)) = \omega_{0}(A),
\]
at the rate $\varepsilon$ on the two-point functions of (ii). The dilations $\delta_{e^{-\kappa\tau}}$ are the action of the symmetry on the labels of the outgoing radial null worldlines through $N$, and the restriction of $\omega_{0}$ to the exterior half is the continuum I-state of Theorem \claimref{hawking.i-state-continuum} at $\beta = 2\pi/\kappa = 8\pi M$ for that one-parameter group, $U \mapsto e^{-\kappa\tau}U$ on $\CAR(L^{2}(\R_{-}, dU)\otimes K)$ (Theorem \claimref{synthesis.null-vacuum-on-a-horizon-generator}(iii), past half): jointly KMS at temperature $\kappa/2\pi = 1/(8\pi M)$, even, the unique KMS state at that $\beta$, Fermi-Dirac with occupation $(1 + e^{2\pi\varpi/\kappa})^{-1}$ in the frequency $\varpi$ of that group; in the Killing label $u$ of the outgoing worldlines, $U = -e^{-\kappa u}$ up to a constant, its kernel is $\tfrac{I_{4}}{2\pi}\,\tfrac{\kappa}{2}\,\sinh\bigl(\tfrac{\kappa}{2}(u_{1} - u_{2}) + I_{4}0\bigr)^{-1}$. This is a statement on one sheet; it is an instance of the stored scaling-limit theorem and makes no statement about late times.
\item[(iii-b)] \emph{(The per-ray model: late times.)} In the per-ray model (T), let the state of the outgoing carrier on $N$ have (SL) at $U = 0$ on the side $U < 0$ with a remainder bounded near the crossing, the property that (ii) proves for the generator two-point function of the field under (Had). Then $\lim_{\tau\to\infty}\omega(\alpha_{\tau}(A)) = \omega_{0}(A)$ for every $A$ in $\mathfrak{A}_{\mathrm{ext}}$, at the rate $e^{-\kappa\tau}$ on the two-point functions of (ii). Beyond (iii-a) this clause adds only the model's reading of $\varepsilon$ as $e^{-\kappa\tau}$. This is the content of Premise (R) on the continuum for the per-ray model of a collapse hole: for every unit $F$ in $L^{2}(\R_{-}, dU)\otimes K$ and $a, b \in \{\psi(F), \psi(F)^{*}\}$ the function $t \mapsto \omega_{0}(a\,\alpha_{t}(b))$ satisfies the KMS relation of Theorem \claimref{hawking.i-state-continuum} at the period $2\pi/\kappa$, with the flow of the model itself. \emph{Modes not supported near the crossing.} A mode of compact spectral (Mellin) support for the dilations, such as a window mode, is not supported in $(-U_{1}, 0)$ and is not an element of $\mathfrak{A}_{\mathrm{ext}}$. It is reached through the weak scaling limit of (ii), which holds for all $F, G$ in $L^{2}(\R, dU)\otimes K$ with the projection $E_{J}$, or equivalently through the extension of the limit state from $\mathfrak{A}_{\mathrm{ext}}$ to $\CAR(L^{2}(\R_{-}, dU)\otimes K)$ that is invariant under the flow, which is unique (the flow for $\tau \ge 0$ maps $\mathfrak{A}_{\mathrm{ext}}$ into itself and the union of its preimages is dense) and is the restriction of $\omega_{0}$. The convergence is weak and never in norm (the weight-$\tfrac12$ dilation is unitary), and the rate $e^{-\kappa\tau}$, which needs integrable functions of compact support, does not transfer to such modes.
\item[(iii-c)] \emph{(The field at late times: not proved.)} For the free Dirac field the statement that can hold is a double limit, modes first scaled into the crossing and then carried to late Killing time, uniformly in the late ingoing data; it is not proved here and is the content of the literature's theorem (Fredenhagen and Haag 1990, cited from memory), which includes the backscatter that (T) leaves out.
\item[(iv)] \emph{(The per-ray model: $C^{1}$ ray tracing is enough.)} In the per-ray chiral reduction of the stored null-shell result (each outgoing ray's field is the field of the ingoing ray it came from, $\psi_{\mathrm{in}}(v) = p'(v)^{1/2}\psi_{U}(p(v))$ with $p$ the ray-tracing map from the advanced time $v$ at past null infinity to $U$ on $N$, $p(v_{H}) = 0$ at the last escaping ray, the rays $v < v_{H}$ escaping), let $p$ be of class $C^{1}$ on $(v_{H} - \delta, v_{H}]$ with $p'(v_{H}) > 0$, and let the in-state be gauge-invariant quasi-free with (SL) at $v_{H}$ on the side $v < v_{H}$. Then the state of the exterior outgoing modes on $N$ has (SL) on the side $U < 0$, and the conclusion of (iii-b) holds. The in-state may be the null vacuum of $v$, or a state KMS for the translations of $v$ at any inverse temperature $b$, whose kernel $\tfrac{I_{4}}{2\pi}\tfrac{\pi}{b}\sinh(\tfrac{\pi}{b}(v_{1} - v_{2}) + I_{4}0)^{-1}$ is $W_{0}$ plus the bounded remainder $-\tfrac{I_{4}}{2\pi}\tfrac{\pi^{2}}{6b^{2}}(v_{1} - v_{2}) + \dots$: the late-time temperature is $\kappa/2\pi$ whatever the temperature of the in-state. For the null shell $p$ is analytic (Theorem \claimref{synthesis.collapse-in-vacuum-regular-at-future-horizon-selects-hawking-temperature}(i), not a premise here).
\end{enumerate}
\emph{What is not claimed.} (1) The ladder wording of (R), on the point spectrum of the radial atom with the unit $J = e_{2}e_{3}$ and a phase-acting flow: (iii-a) and (iii-b) are continuum statements with the unit $I_{4}$ and the dilation flow itself; the passage to a ladder is a discretisation and is a separate statement. (2) The late-time state of the field: see (T) and (iii-c); the mass term is absent from the model too. (3) The flux at infinity and greybody factors. (4) Fields other than the free Dirac field in (ii); (i), (iii-b) given the class, and (iv) are statements on the carrier and hold for any multiplicity space. (5) The eternal hole, and any statement at finite time: the equality with the I-state holds in the limit only. (6) That the state of the world is Hadamard: that is the hypothesis (Had); for the series' deposited state it is Premise \claimref{synthesis.hadamard-deposit-premise}, not used here.

\emph{Beyond one flat chart.} The Painlev\'e-Gullstrand chart covers both sides of $\mathcal{H}^{+}$, so (ii), (iii-a) and (iii-b) are statements on one flat chart with one gravitational field near $N$; the region before the collapse and past null infinity in (iv) are reached through the propagation Fact and the ray-tracing map and are not carried by that chart.

\emph{The unit and gauge invariance.} A gauge-invariant state is one invariant under the charge phase $\psi \mapsto \psi e^{I\sigma_{3}\theta}$, right multiplication by the unit that commutes with the massive Dirac operator ($I\sigma_{3} = \gamma_{2}\gamma_{1}$; on bispinor values it is the right unit $x \mapsto xI_{4}$); numbers are written in $\mathrm{span}\{1, I_{4}\}$ and act on the even values of the generator field through that unit. At $m_{0} = 0$ left multiplication by $I_{4}$ may be used instead; the null vacuum is the same state for both (Theorem \claimref{synthesis.two-units-on-the-range-of-a-null-projector-and-the-null-vacuum-they-share}(i), (iii), (iv)).

## technical
Premise (R) fixes the Hawking temperature by asking that each boundary mode be thermal at the period $2\pi/\kappa$. For a hole formed by collapse the store had a condition from which that follows (the short-distance ground-state condition on the ingoing light rays at the future horizon), an exact model in which the condition holds (the collapse of a null shell), and the statement that (R) remains a premise. This result joins them to the Hadamard theorem. Take any gauge-invariant quasi-free state of the free Dirac field that has the Hadamard form near one Cauchy surface, for instance before the collapse; no stationarity and no temperature is asked of it. The Hadamard form propagates (imported), and the stored Hadamard scaling-limit theorem then gives, on the ingoing null sheet through a late point of the future horizon, a two-point function equal to the null vacuum plus a bounded function, in the affine parameter $r$ and hence in the Kruskal-type parameter $U$, which is analytic in $r$ with nonzero derivative at the crossing. The stored theorem is stated in a gauge with $\hb = 1$ at the point; its use in the Painlev\'e-Gullstrand gauge rests on the stored theorem on the gauge covariance of the generator field and of the scaling limit (a named hypothesis, (G), in the first version of this result). The partition-of-unity step that carries the kernel from small pieces of the sheet to the whole sphere of generators uses only that distinct generators of the sheet are not causally related.

What follows for the field is a statement on one sheet: scaled into the horizon crossing, the state of the exterior outgoing modes tends to the null vacuum restricted to the exterior half, which by the stored premise-free theorem on the null vacuum is the continuum I-state at $\beta = 2\pi/\kappa$ for the dilation that the Killing symmetry induces on the labels of the outgoing light rays. That says nothing about late times. The late-time statement holds in the per-ray model (T), in which each outgoing light ray carries its own field unchanged: there the Killing translation is that dilation, a bounded remainder is scaled away at the rate $e^{-\kappa\tau}$, and the late-time state is the I-state, jointly KMS at $\kappa/2\pi$ and unique. That is the content of (R) on the continuum for the per-ray model of a collapse hole, with hypotheses a state of the model in the class that (ii) establishes for the field (the Hadamard form) and per-ray transport. Per-ray transport holds for no channel of the Dirac field (the two movers of every channel are coupled), so for the field the late-time statement would be a double limit, modes first scaled into the crossing and then carried to late time, uniformly in the late ingoing data; that is not proved here.

Two further clauses. A lemma shows that the scaling limit at a point is kept by any change of parameter that is $C^{1}$ with nonzero derivative there, by an operator argument that needs no bound on the remainder (the stored lemma asks for $C^{3}$ and a bounded remainder); it fails for a slope jump, and an orientation-reversing map gives the opposite ground state, so the time orientation is a datum of the result. With it, in the per-ray model, a ray-tracing map that is $C^{1}$ with nonzero derivative at the last escaping ray is enough, and the in-state may be thermal at any temperature: the late-time temperature is $\kappa/2\pi$ regardless.

Limits. The result is on the continuum with the unit $I_{4}$ and the dilation flow; the stored wording of (R) on ladders with a phase-acting flow is a discretisation that this result does not supply. Modes of compact spectral support, such as window modes, are reached only through the weak scaling limit, or the flow-invariant extension of the limit state; the convergence is weak, not in norm, and the rate does not transfer to them. Greybody factors and the flux at infinity are not treated. The Hadamard clause is for the free Dirac field. The result is transport-absent: it is the standard derivation of the Hawking effect from the short-distance form of the state (Hawking; Fredenhagen and Haag), assembled from stored results, and it recovers known physics. Its use is that the thermal chain for collapse holes then rests, in the per-ray model, on the short-distance class of the Hadamard form, not on a thermal premise.

## lay
The series fixes the temperature of a black hole by an assumption, Premise (R): each mode at the horizon is taken to be thermal at the Hawking temperature. This result shows that, in the simplified model in which each light ray carries its own field and nothing scatters, the assumption can be replaced by one with no temperature in it; for the real field it shows the same only for modes examined ever closer to the horizon. Assume only that, before the collapse, the quantum field was in a reasonable state, one that looks like empty space at very short distances (a Hadamard state); it need not be static or thermal, and it may even be hot at any temperature. That short-distance property is carried forward in time, so near the horizon the field still looks like empty space at short distances. In the model, late-time radiation comes from light rays that left from ever closer to the horizon, so what an observer sees late is exactly the short-distance structure there, stretched by the black hole's time flow. Empty space stretched in this way is thermal, at exactly the Hawking temperature. In that model the temperature follows; it is not assumed. A real field scatters, a mode at a finite distance from the horizon contains a scattered part, and that case is not proved here. It is a recovery of a known result of standard physics, not a new prediction.

## one-liner
For a spherical collapse hole and a gauge-invariant quasi-free Dirac state with the Hadamard form near one Cauchy surface (no stationarity, no temperature): on each late ingoing sheet the generator two-point function is the null vacuum plus a bounded function, so its scaling limit at the horizon crossing is the continuum I-state at $\beta = 2\pi/\kappa$ for the dilation the Killing symmetry induces on the outgoing rays (in the Painlev\'e-Gullstrand gauge by the stored gauge covariance of the scaling-limit theorem). In the per-ray model, where each outgoing ray carries its own field unchanged, this is the late-time state, for a $C^{1}$ ray-tracing map with nonzero derivative at the last escaping ray and an in-state at any temperature. Per-ray transport holds for no channel of the Dirac field, so for the field the late-time statement is not proved; neither (R) nor (N$_{+}$) is assumed; the ladder wording of (R) is not delivered.
