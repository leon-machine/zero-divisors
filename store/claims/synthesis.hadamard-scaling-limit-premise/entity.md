---
id: synthesis.hadamard-scaling-limit-premise
kind: claim
version: 9
title: '(HS), the Hadamard scaling limit, now a theorem'
status: proved
region: synthesis
subject: thermality
tags: [thermal-premises, horizons, car-algebra, null-directions, needs-continuum]
proposed_by:
  kind: ai
  session: maintainer-2026-11-01
ai_involved: 'yes'
credit:
- name: Leon Butler
  role: direction
- name: Claude Opus 5.5
  role: proposal and drafting
  source: Co-Authored-By trailer of the commit that added it
- name: Claude Opus 5.5
  role: notation pass, imaginary unit written as the geometric-algebra pseudoscalar
  version: 5
  source: maintainer pass 2026-11-07 (GA units)
- name: Claude Opus 5.5
  role: unit pass, every imaginary unit resolved to the geometric-algebra unit it stands for
  version: 6
  source: maintainer pass 2026-11-07 (resolve units)
- name: Claude Opus 5.5
  role: 'maintainer pass on Leon''s decisions, the version history names the statement version (wording)'
  version: 7
  source: maintainer pass 2026-11-07 (decisions)
- name: Claude Opus 5.5
  role: consistency pass, the region renamed O
  version: 8
  source: maintainer pass 2026-11-07 (consistency, small items)
- name: Claude Fable 5.2
  role: 'restatement of the unit of the generator field values and of gauge invariance for the field of mass m_0 >= 0: right multiplication by I sigma_3 (audit of op.massive-dirac-unit-audit)'
  version: 9
  source: run 2026-12-09-promising
amendments:
- version: 9
  kind: restatement
  defect: 'version 8 named the unit of W_0 and of the generator field values, for every m_0 >= 0, as the field theory''s unit I_4 of the single-algebra field (even chiral values, a massless field) and did not say for which phase its states are gauge-invariant; for m_0 > 0 left I_4 on the even values reverses the sign of the mass and is not a unit of the field'
  evidence: synthesis.two-units-on-the-range-of-a-null-projector-and-the-null-vacuum-they-share::check.py::check_left_i4_reverses_the_mass_and_right_i_sigma3_keeps_it
review: draft
about:
- obj.synthesis.gtg-flat-spacetime-gauge-fields
- obj.hawking.continuum-mode-space
derivations:
- name: main
  uses:
  - synthesis.imported-dimock-dirac-car-algebra-on-a-gravitational-field@4
  - synthesis.imported-microlocal-hadamard-condition@2
  - synthesis.imported-dirac-hadamard-form-propagates-and-adiabatic-states-are-hadamard@3
  - synthesis.imported-hadamard-parametrix-of-the-squared-dirac-operator-leads-with-van-vleck-root-times-spin-transport@5
  - synthesis.hadamard-dirac-states-scale-to-the-flat-massless-vacuum-at-every-point-of-a-gravitational-field@7
  - synthesis.field-strength-cancels-from-the-leading-null-singularity-of-hadamard-dirac-states-on-null-hypersurfaces@7
  - synthesis.restricted-dirac-hadamard-parametrix-on-a-null-hypersurface-is-the-null-vacuum-plus-a-bounded-kernel@4
  - synthesis.dirac-states-restrict-to-null-hypersurfaces-through-the-flux-contraction-and-are-thin-layer-limits-under-the-generator-car@5
  - synthesis.dirac-causal-propagator-between-nearby-null-leaves-tends-to-the-generator-car-on-every-geodesic-null-hypersurface@6
  - synthesis.bulk-hadamard-states-restrict-to-the-generator-condition-on-flat-null-planes@6
  - synthesis.two-units-on-the-range-of-a-null-projector-and-the-null-vacuum-they-share@1
  proof: proof-main.tex
checked_by:
- kind: check
  ref: check.py::check_projector_identity_and_null_flux_of_the_dirac_current
- kind: check
  ref: check.py::check_null_hypersurface_identity_on_the_light_cone
- kind: check
  ref: check.py::check_time_function_kernel_is_bounded_and_scales_away
- kind: proof
  derivation: main
lineage:
  motivated_by:
  - synthesis.bulk-hadamard-states-restrict-to-the-generator-condition-on-flat-null-planes
  - synthesis.microlocal-condition-on-a-generator-gives-the-local-null-ground-state
  - synthesis.n-plus-null-ground-state
  - synthesis.imported-haag-local-normality
  - synthesis.attachment-transport-is-flat-only-where-weyl-vanishes
extraction:
  unit_audit_2026_12_09:
    by: run 2026-12-09-promising
    date: '2026-12-09'
    note: 'Audit of op.massive-dirac-unit-audit (Leon''s decision of 4 December 2026). Kind (a): the stored text gave the unit I_4 to the values of the Dirac field of mass m_0 >= 0. Restated with right multiplication by I sigma_3 (not a restriction to m_0 = 0): the formal statement and the Conventions of the proof say that the numbers of W_0 act on the generator field values through right multiplication by I sigma_3 and that gauge invariance is invariance under psi -> psi e^{I sigma_3 theta}; the reading with the single-algebra field''s I_4 is kept for m_0 = 0. Clauses (a), (b) and the local form of (N+) are statements about the limit state, which is the same for both units. The stored conclusion survives unchanged, because every map used is a left multiplication or acts on the affine parameter, and the null vacuum of a generator is the same state for both units (synthesis.two-units-on-the-range-of-a-null-projector-and-the-null-vacuum-they-share, clauses (i), (iii), (iv)). No number or verdict changes; check.py gains one premise() call for the new pin.'
  maintainer_pass_small_items:
    by: maintainer-2026-11-07
    date: '2026-11-07'
    note: 'Notation (DECISIONS H5, second round answer 8, as D3 did in dirac-causal-propagator): the region U is renamed calligraphic O, since U is the Hadamard coefficient Delta^(1/2) R in the proof. No content change. Version 7 -> 8.'
  maintainer_pass_pin_review:
    by: maintainer-2026-11-07
    date: '2026-11-07'
    note: 'Pin review: synthesis.hadamard-dirac-states-scale-to-the-flat-massless-vacuum-at-every-point-of-a-gravitational-field repinned 5 -> 6 after reviewing the change that (HS), which it cited as a premise, is now Theorem synthesis.hadamard-scaling-limit-premise; the statement is unchanged; the use here holds as cited.'
  maintainer_pass_decisions:
    by: maintainer-2026-11-07
    date: '2026-11-07'
    note: 'Wording in the formal level (DECISIONS G12, R02 item 11): the version history said ''Version 4 (this one)'' while the entity is at a later version; it now says ''Statement version 4 (the current statement)''. No content change; the version is raised only because the formal text changed.'
  maintainer_pass_resolve_units:
    by: maintainer-2026-11-07
    date: '2026-11-07'
    note: 'Version 5 -> 6. The infinitesimal shift of the spacetime separation that regularises the bulk kernels (the I_4 0-regularised restriction of (c) and of the setting note) is written with the field unit in scalar form (U1, the Hadamard chain; U3, scalar form of a shifted vector), as in synthesis.restricted-dirac-hadamard-parametrix-on-a-null-hypersurface-is-the-null-vacuum-plus-a-bounded-kernel, so every number is in span{1, I_4}. No i remains; declaration removed. Premise content, status and links unchanged.'
  maintainer_pass_ga_units:
    by: maintainer-2026-11-07
    date: '2026-11-07'
    note: 'By Leon''s ruling R2 (7 November 2026) the Hadamard chain carries the field theory''s unit I_4: the null vacuum W_0 = (I_4/2 pi)(u - u'' + I_4 0)^{-1}, its i0 on both sides of the leaf, the generator kernels and the bulk limit I_4 nabla D_+(y - y'')e_0 (an even value), numbers read in span{1, I_4}. Stays: the i0 regularisation of the spacetime separation in the transverse-smeared bulk kernel, declared complex-analysis.'
  maintainer_pass:
    by: maintainer-2026-11-01
    date: '2026-11-01'
    note: >-
      New postulate, adopted by Leon's decision of 2026-11-01 (Hadamard scaling limits): Hadamard states have
      vacuum-like scaling limits at points of fields with nonzero field strength. Registered at Tier C, taken as
      given, with a refutation condition. Its purpose is to carry the conclusion of the flat-field restriction
      result (bulk Hadamard states give the generator condition on flat null planes) to every local Rindler
      horizon, for the local form of (N+); the recorded open premise of 1 November (the series' states satisfy
      the Hadamard condition on horizon generators) is thereby reduced, for the use the store makes of it, to
      the series' states being Hadamard plus this premise. No stored result states it as a hypothesis, so no
      assumes edge is added; the flat-field result cites it in a marked note. Literature context: the
      requirement that physical states have the vacuum as short-distance scaling limit is the principle of
      local stability of Haag, Narnhofer and Stein (Fact synthesis.imported-haag-local-normality), and scaling
      limits in generally covariant quantum field theory are those of K. Fredenhagen and R. Haag, Commun. Math.
      Phys. 108 (1987) 91-115, DOI 10.1007/BF01210704 (bibliographic data checked against the Crossref record;
      content cited from memory, not checked). That for free fields the bulk clause (a) follows from the
      Hadamard parametrix, whose leading singularity in a normal gauge is the flat massless one, is cited from
      memory and not checked; it is adopted as a premise because no such theorem, and no restriction of a
      Hadamard state to a null surface of a field with nonzero field strength, is in the store. The absence of
      a locally covariant choice of state is from S. Hollands and R. Wald (2001) and, as a model-independent
      theorem, C. Fewster and R. Verch, arXiv:1106.4785 (the statement checked against its arXiv text, Sec. 1).
      Transport-absent.
  maintainer_pass_deposit_state:
    by: maintainer-2026-11-01
    date: '2026-11-01'
    note: 'Version 1 -> 2, at Leon''s decisions of 2026-11-01 (deposit state): a marked note after the refutation condition records that the premise''s Weyl-flat massless case is now a theorem at the leading order at which the premise is posed (synthesis.weyl-flat-fields-need-no-scaling-limit-premise-and-robertson-walker-generators-see-the-schwarzian), and that the premise''s content is the Weyl-curved and massive cases. What the premise asserts and its status are unchanged.'
  maintainer_pass_hs_scaling:
    by: maintainer-2026-11-02
    date: '2026-11-02'
    note: 'Version 2 -> 3, at Leon''s decisions of 2 November 2026 (Hadamard scaling): the premise is restated with the same id. Clause (a), the bulk scaling limit, is retired, being now the theorem synthesis.hadamard-dirac-states-scale-to-the-flat-massless-vacuum-at-every-point-of-a-gravitational-field (any gauge with hb(x0) = 1); clause (b) is restated as a premise about the field, not states: the restriction of the Dirac Hadamard parametrix to the generators of a local Rindler horizon, minus its null-vacuum term, has generator scaling degree below one, uniformly in compactly supported transverse profiles. With that theorem and synthesis.field-strength-cancels-from-the-leading-null-singularity-of-hadamard-dirac-states-on-null-hypersurfaces it gives the old clause (b), hence the local form of (N+), for every gauge-invariant quasi-free Hadamard state (argued, at the strength of that result). Title, all levels, what it is for, what it does not give and the refutation condition updated; a note records the retired clause and the restatement; the Weyl-flat note now says that its bulk part is subsumed by the theorem. No result states the restated premise as a hypothesis, so no assumes edge is added.'
  maintainer_pass_hs_bound:
    by: maintainer-2026-11-02
    date: '2026-11-02'
    note: 'Version 3 -> 4, at Leon''s decisions of 2 November 2026 (Hadamard scaling bound), taken by Leon as maintainer: (HS) is retired to a theorem, status postulate -> proved, same id. The remainder bound posed by version 3 is proved for the epsilon-regularised restriction (synthesis.restricted-dirac-hadamard-parametrix-on-a-null-hypersurface-is-the-null-vacuum-plus-a-bounded-kernel); the flux contraction gives the characteristic-data embedding and state independence (synthesis.dirac-states-restrict-to-null-hypersurfaces-through-the-flux-contraction-and-are-thin-layer-limits-under-the-generator-car); the causal propagator gives the generator anticommutation relations and the thin-layer restriction, which agrees with the regularised one modulo a bounded time-function-dependent kernel (synthesis.dirac-causal-propagator-between-nearby-null-leaves-tends-to-the-generator-car-on-every-geodesic-null-hypersurface). Title and all levels restated as the theorem the chain proves, at the strength of those results; a proof assembling the chain, a check (premise() on each premise; the projector identity, the null-hypersurface identity on the light cone, the time-function kernel) and coverage added; uses edges to the chain at stored versions (the bulk theorem and the flat null-plane result at their version 3, after wording updates naming (HS) a theorem); the history of versions 1 to 3 kept in a note. No assumes edge pointed to the premise, and none is added.'
  flags:
  - 'standard inputs cited from memory inside the assembled proofs, not imported: the existence of a local null foliation containing a small piece of a geodesic null hypersurface; the Morse lemma with parameters (Hormander Vol. III, App. C, lemma number not checked) and the pullback theorem (Hormander Vol. I, Thm. 8.2.4); the achronality of local Rindler horizons, which gives (S) there; the divergence theorem on a compact region with Lipschitz boundary'
  - 'within the imported Facts, the parts their notes mark as cited from memory: the Lichnerowicz identification of the connection of the squared Dirac operator, the four-dimensional leading Hadamard coefficient, and the bundle case of the fundamental-solution form (checked against the source for scalar and vector fields only)'
  - 'the epsilon-regularised restriction depends on the time function by a smooth kernel; it agrees with the flux-trace restriction modulo a bounded time-function-dependent kernel, not identically'
  - 'local Rindler horizons are named as in the local-horizon premise synthesis.c-loc-local-horizon-premise, which is cited in text only; nothing it asserts is used'
---

## formal
\emph{Theorem (HS), the Hadamard scaling limit (version 4; versions 1 to 3 were a premise, note below).} Units $\hbar = c = 1$. Let $(\hb, \Omega)$ be a gravitational field on four-dimensional flat spacetime (Definition \claimref{obj.synthesis.gtg-flat-spacetime-gauge-fields}) whose derived metric $g$ is smooth and globally hyperbolic on a region $\mathcal{O}$ of its invertible region, $x_{0} \in \mathcal{O}$ any point (the field strength there arbitrary), in a gauge with $\hb(x_{0}) = 1$. Let $\psi$ be the free Dirac field of mass $m_{0} \ge 0$ on it (Fact \claimref{synthesis.imported-dimock-dirac-car-algebra-on-a-gravitational-field}) and $\omega$ a gauge-invariant quasi-free Hadamard state (Fact \claimref{synthesis.imported-microlocal-hadamard-condition}(b); Fact \claimref{synthesis.imported-dirac-hadamard-form-propagates-and-adiabatic-states-are-hadamard}(a)). Let $\mathcal{H}$ be a local Rindler horizon through $x_{0}$ (in the sense of Premise \claimref{synthesis.c-loc-local-horizon-premise}, whose assertions are not used), or any piece through $x_{0}$ of a null hypersurface generated by affinely parametrised null geodesics $u \mapsto X(u, y)$, $x_{0} = X(u_{0}, y_{0})$, taken small enough to lie in a geodesically and causally convex neighbourhood with distinct generators spacelike separated; with the canonical projector $\Lambda$, area density $a$, canonical generator field $\psi_{\mathcal{H}} = \sqrt{2a}\,\Lambda\psi$ and multiplicity space $K = L^{2}(\R^{2}, d^{2}y)\otimes V_{\Lambda}$ of Theorem \claimref{synthesis.field-strength-cancels-from-the-leading-null-singularity-of-hadamard-dirac-states-on-null-hypersurfaces}, and $W_{0}(u, u') = \tfrac{I_{4}}{2\pi}(u - u' + I_{4}0)^{-1}$ the null vacuum (numbers are read in $\mathrm{span}\{1, I_{4}\}$; on the even values $V_{\Lambda}$ of the generator field they act through the unit of the Dirac field of mass $m_{0}$ in the even form, right multiplication by $I\sigma_{3}$, and a gauge-invariant state is one invariant under the charge phase $\psi \mapsto \psi e^{I\sigma_{3}\theta}$; at $m_{0} = 0$ the unit may equally be the field theory's $I_{4}$ of Definition \claimref{obj.field-theory.single-algebra-field}, by left multiplication; on $V_{\Lambda}$ the two agree on one half and are opposite on the other, and the null vacuum is the same state for both, Theorem \claimref{synthesis.two-units-on-the-range-of-a-null-projector-and-the-null-vacuum-they-share}(i), (iv)). Then, for every $m_{0} \ge 0$:
\begin{enumerate}
\item[(a)] \emph{(Bulk scaling limit.)} The scaling limit of $\omega$ at $x_{0}$ is the vacuum $\omega_{\mathrm{fl}}$ of the massless Dirac field on the flat field: $l^{3}\omega(\psi(x_{0} + ly)\psi^{\dagger}(x_{0} + ly')) \to I_{4}\nabla D_{+}(y - y')e_{0}$ as $l \to 0^{+}$, the other ordering likewise, whatever the Weyl and Ricci field strength at $x_{0}$ (Theorem \claimref{synthesis.hadamard-dirac-states-scale-to-the-flat-massless-vacuum-at-every-point-of-a-gravitational-field}(iii)).
\item[(b)] \emph{(Generator scaling limit.)} The generator field obeys the canonical anticommutation relations $\{\psi_{\mathcal{H}}(u, y), \psi_{\mathcal{H}}(u', y')^{*}\} = \delta(u - u')\,\delta^{2}(y - y')\,\Lambda$, and the restriction of $\omega$ to the generators through the flux trace, $\psi_{\mathcal{H}}(F) = \psi(\iota_{\mathcal{H}}F)$, has two-point function $W^{+}_{\mathcal{H},\omega} = W_{0}\otimes\id_{K} + r + D^{\omega}_{0,0}$, where for each pair of transverse profiles $r(u, u')$ is a bounded function, bounded uniformly for profiles bounded in $C^{4}$ with support in a fixed compact set, and $D^{\omega}_{0,0}$ is smooth. Hence $\lambda^{\varpi}(W^{+}_{\mathcal{H},\omega} - W_{0}\otimes\id_{K})(u_{0} + \lambda x, u_{0} + \lambda x') \to 0$ in $\mathcal{D}'$ for every $\varpi > 0$: the generator scaling limit of $\omega$ at $x_{0}$ is the null vacuum $\omega_{0}$, on both orderings.
\item[(c)] \emph{(The $\epsilon$-regularised restriction.)} The restriction of the Dirac Hadamard parametrix to the generators as the $\epsilon \to 0$ limit of the transverse-smeared, $I_{4}0$-regularised kernel, the form in which versions 1 to 3 posed the premise, is $W_{0}\otimes\id_{K}$ plus a bounded kernel, defined for a chosen time function and modulo smooth kernels (Theorem \claimref{synthesis.restricted-dirac-hadamard-parametrix-on-a-null-hypersurface-is-the-null-vacuum-plus-a-bounded-kernel}). It differs from the flux-trace restriction of the parametrix, $W^{+}_{\mathcal{H},\omega} - D^{\omega}_{0,0}$ (the same for every such state), by a bounded kernel that contains a smooth term depending on the time function, nonzero when the derivative of the time function along the generators varies along them; they agree modulo that kernel, not identically. Both have generator scaling degree at most $0$, so the clause of version 3 holds with every $\varpi \in (0, 1)$.
\item[(d)] \emph{(Scaling and restriction commute; the local form of (N$_{+}$).)} The generator scaling limit of (b) is the restriction of the bulk scaling limit of (a) to the null plane through $x_{0}$ tangent to $\mathcal{H}$ (Theorem \claimref{synthesis.bulk-hadamard-states-restrict-to-the-generator-condition-on-flat-null-planes}(ii) at $m_{0} = 0$), which was clause (b) of version 2. So every gauge-invariant quasi-free Hadamard state of the Dirac field, of any mass, has the local form of (N$_{+}$) (Premise \claimref{synthesis.n-plus-null-ground-state}, local form) at every point of every local Rindler horizon of every gravitational field in this scope.
\end{enumerate}
The proof assembles Theorems \claimref{synthesis.restricted-dirac-hadamard-parametrix-on-a-null-hypersurface-is-the-null-vacuum-plus-a-bounded-kernel}, \claimref{synthesis.dirac-states-restrict-to-null-hypersurfaces-through-the-flux-contraction-and-are-thin-layer-limits-under-the-generator-car} ((i), (iii-a), (iii-b)), \claimref{synthesis.dirac-causal-propagator-between-nearby-null-leaves-tends-to-the-generator-car-on-every-geodesic-null-hypersurface} ((i) to (iii)), \claimref{synthesis.field-strength-cancels-from-the-leading-null-singularity-of-hadamard-dirac-states-on-null-hypersurfaces}(i) and \claimref{synthesis.hadamard-dirac-states-scale-to-the-flat-massless-vacuum-at-every-point-of-a-gravitational-field}. Nothing in it uses the field equations, vanishing expansion or shear, or the value of the field strength.

\emph{What remains cited.} Proved given the imported Facts (within them, the parts their notes mark as cited from memory: the Lichnerowicz identification of the connection of the squared Dirac operator, the four-dimensional leading Hadamard coefficient, and the bundle case of the four-dimensional form of the fundamental solutions, which was checked against the source for scalar and vector fields) and, inside the proofs of the assembled results, standard inputs cited from memory and not imported: the existence of a local null foliation containing a small piece of a geodesic null hypersurface; the Morse lemma with parameters (H\"ormander, Vol.~III, App.~C, lemma number not checked) and the pullback of distributions (H\"ormander, Vol.~I, Thm.~8.2.4); the achronality of local Rindler horizons, which gives the spacelike separation of distinct generators there; the divergence theorem on a compact region with Lipschitz boundary.

\emph{What it does not give.} (1) Not the ground-state clause of (N$_{+}$): every Hadamard state passes, the thermal states of the field included, and on a generator the affine-KMS states have the same scaling limit (Theorem \claimref{synthesis.microlocal-condition-on-a-generator-gives-the-local-null-ground-state}(iv)); a global datum, such as stationarity at the edge, is still needed. (2) Not (Loc), the entropy clause of Premise \claimref{synthesis.c-loc-local-horizon-premise}. (3) Not which state: the series' states being Hadamard is Premise \claimref{synthesis.hadamard-deposit-premise}, (HD), with the propagation of the Hadamard form (Fact \claimref{synthesis.imported-dirac-hadamard-form-propagates-and-adiabatic-states-are-hadamard}(b)); no locally covariant choice of state exists (Hollands and Wald; Fewster and Verch), and the attachment's tractor transport supplies no state where the Weyl curvature is nonzero (Theorem \claimref{synthesis.attachment-transport-is-flat-only-where-weyl-vanishes}). (4) Not the generator microlocal condition on intervals (Theorem \claimref{synthesis.microlocal-condition-on-a-generator-gives-the-local-null-ground-state}(i)), only the scaling limit at each point. (5) Not the identity of the two restrictions: they agree modulo a bounded time-function-dependent kernel. (6) Not fields other than the free Dirac field. (7) The passage from the local form of (N$_{+}$) to the period of (R$_{\mathrm{loc}}$) where the field strength is nonzero stays the stored leading-order argument (Theorem \claimref{synthesis.positive-null-energy-gives-r-premises}), argued.

\emph{Relation to the open premise of 1 November.} That the series' states satisfy the Hadamard condition on horizon generators was recorded as an open premise (scope note on Premise \claimref{synthesis.n-plus-null-ground-state}). For the use the store makes of it, the local form of (N$_{+}$) at every point of every local Rindler horizon, it now rests on the bulk statement that the series' states are gauge-invariant quasi-free Hadamard states ((HD) and the propagation of the Hadamard form) and on this theorem, with no further premise.

\emph{Note (history: the premise, versions 1 to 3).} Version 1 (1 November 2026, adopted by Leon's decision as a premise at Tier C) asserted, at a point $x_{0}$ of a gravitational field with nonzero field strength, in a gauge with $\hb(x_{0}) = 1$ and $\Omega(x_{0}) = 0$, of every gauge-invariant quasi-free Hadamard state $\omega$ of the Dirac field: (a) that its scaled two-point kernels, on both orderings, converge as distributions to those of the flat massless vacuum $\omega_{\mathrm{fl}}$; and (b) that the state of its modes on the generators of every local Rindler horizon through $x_{0}$ has at $x_{0}$ the scaling limit $W_{\mathrm{fl},N}$, the restriction of $\omega_{\mathrm{fl}}$ to the tangent null plane $N$ (scaling and restriction commute). Its refutation condition named a curvature term at the order of the null-vacuum singularity. Version 2 (1 November) added a note that on Weyl-flat fields the conclusion is a theorem for the massless field at the leading order at which the premise is posed (Theorem \claimref{synthesis.weyl-flat-fields-need-no-scaling-limit-premise-and-robertson-walker-generators-see-the-schwarzian}(i), (ii)), so that the content was the Weyl-curved and massive cases. Version 3 (2 November) retired clause (a), which had become Theorem \claimref{synthesis.hadamard-dirac-states-scale-to-the-flat-massless-vacuum-at-every-point-of-a-gravitational-field}, and restated the premise as a statement about the field: the restriction of the Dirac Hadamard parametrix to the generators, as the $\epsilon \to 0$ limit of the transverse-smeared, $I_{4}0$-regularised kernel, minus $W_{0}\otimes\id_{K}$, has generator scaling degree below one at $x_{0}$, uniformly in compactly supported transverse profiles; the passage to states was argued, given the characteristic-data embedding (cited from memory) and the agreement of the two restrictions (not shown); its refutation condition was a restricted parametrix with a remainder as singular as the null vacuum. Statement version 4 (the current statement): the remainder bound of version 3 is proved, with degree at most $0$ (Theorem \claimref{synthesis.restricted-dirac-hadamard-parametrix-on-a-null-hypersurface-is-the-null-vacuum-plus-a-bounded-kernel}); the embedding is the flux contraction (Theorem \claimref{synthesis.dirac-states-restrict-to-null-hypersurfaces-through-the-flux-contraction-and-are-thin-layer-limits-under-the-generator-car}(i)); the agreement of the restrictions holds modulo a bounded time-function-dependent kernel (Theorem \claimref{synthesis.dirac-causal-propagator-between-nearby-null-leaves-tends-to-the-generator-car-on-every-geodesic-null-hypersurface}(iii)(b)); so (HS) is a theorem, and clause (b) of version 2 holds for every mass, at every point, whatever the field strength, with $\Omega(x_{0}) = 0$ not needed. The refutation conditions of versions 1 to 3 are void: each negation contradicts a proved result of the chain. No stored result stated any version as a hypothesis, so no assumes edge pointed to it.

## technical
This was the premise (HS) of the series; it is now a theorem. It says that every reasonable state of the Dirac field (gauge-invariant, quasi-free and Hadamard) looks like empty space at short distances near any point of a gravitational field, both in the bulk and along the light rays (generators) of every local Rindler horizon through the point, which is the local form of the null ground-state premise (N$_{+}$). The bulk part is a standard theorem of Sahlmann and Verch, redone in the store. The light-ray part follows from three results: the flux of the conserved Dirac current through a null sheet is at most the norm, which defines the light-ray field inside the field algebra and makes any two Hadamard states differ there by smooth kernels; the causal propagator restricted between the sheet and a nearby one tends to the canonical delta kernel, the only correction cancelling by the half-density law, which gives the canonical anticommutation relations on the light rays; and the Hadamard parametrix restricted to the light rays, either through thin layers or with the standard regularisation, is the null vacuum plus a bounded kernel, the logarithms cancelling by the same identity. A bounded kernel scales away, so every such state has the null vacuum as its scaling limit on the light rays, for every mass and whatever the field strength, given the imported standard results and a few standard inputs cited from memory (a local null foliation, the Morse lemma with parameters, the pullback theorem). The regularised restriction depends on the chosen time function by a smooth kernel, so the two restrictions agree up to a bounded kernel, not exactly. It does not give the ground-state clause of (N$_{+}$), since thermal states pass too, nor the entropy clause (Loc), nor which state the world is in: for the series' states it applies given that they are Hadamard, which is the separate premise (HD). It is stated for the free Dirac field only.

## lay
Physicists require that any reasonable quantum state, looked at closely enough, resembles empty space. The series had assumed this along the light rays of the small horizons used to derive the equations of gravity, wherever gravity is present. It is now proved, for the electron field of any mass, given standard results from the literature: the flow of electric charge through a sheet of light can never exceed the total, signals travel at or below light speed, and two growing corrections cancel because the area of the sheet and the focusing of its light rays are tied together. So every reasonable state looks like empty space along those light rays at short distances, which is what the series' horizon temperature needs locally. It does not pick out which state the world is in, and it does not by itself give the full horizon assumption, since warm states pass the test too.

## one-liner
Theorem (HS), formerly a premise: for every gauge-invariant quasi-free Hadamard state of the Dirac field of any mass on a gravitational field, at every point of every local Rindler horizon, the bulk scaling limit is the flat massless vacuum and, given the imported Facts and standard inputs cited from memory (local null foliation, Morse lemma with parameters), the restriction to the generators through the flux trace obeys the generator CAR and is $W_{0}\otimes\id_{K}$ plus a bounded and a smooth kernel, so its generator scaling limit is the null vacuum (the epsilon-regularised restriction agrees modulo a bounded time-function-dependent kernel); hence the local form of (N$_{+}$) there, not its ground-state clause, not (Loc), not which state.
