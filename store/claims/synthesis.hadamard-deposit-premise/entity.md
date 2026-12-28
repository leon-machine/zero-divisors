---
id: synthesis.hadamard-deposit-premise
kind: claim
version: 6
title: '(HD), the Hadamard deposit premise'
status: postulate
region: synthesis
subject: quantum-fields
tags: [thermal-premises, car-algebra, horizons, undetermined-input]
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
- name: Claude Fable 5.2
  role: 'restatement of the paragraph on the descent''s normal form: the radiation-type descent hypothesis is stated for a Cauchy collar only; the premise (HD) itself unchanged'
  version: 4
  source: 'maintainer pass of 2026-11-24 (run 2026-11-24-three-routes)'
- name: Claude Fable 5.2
  role: 'one sentence defining gauge invariance for the Dirac field of mass m_0 > 0 by the charge phase of right multiplication by I sigma_3 (audit of op.massive-dirac-unit-audit)'
  version: 5
  source: run 2026-12-09-promising
- name: Claude Fable 5.2
  role: 'wording at the maintainers decision: the two Kasner premises retired'
  version: 6
  source: 'maintainer pass 2026-12-28 (assumption audit)'
amendments:
- version: 6
  kind: restatement
  defect: 'the premise cited the two Kasner premises as registered; they are retired, and the Kasner branch is a branch the series does not hold'
- version: 4
  kind: restatement
  defect: 'the paragraph on the descent''s normal form attached to the radiation-type descent hypothesis three statements about the wall itself (the descent conformally a radical-normal tame wall, Cauchy slices from any collar, M = ma smooth at the origin); these hold for the exact radiation field as a prescribed field, and with the whole expected stress as source that field is not a solution given hypotheses (A) and (E) of the trace-anomaly result; the premise (HD), its equivalent form, what it gives and its refutation condition are unchanged'
  evidence: 'synthesis.trace-anomaly-leaves-no-exact-radiation-field-at-a-tame-wall: check.py::check_no_power_law_origin_is_tame_unless_the_anomaly_vanishes'
- version: 5
  kind: restatement
  defect: 'the statement quantifies over gauge-invariant quasi-free states of a Dirac field whose mass may be positive and writes its numbers with the field theory unit I_4, without saying for which phase the states are invariant; for m_0 > 0 the phase psi -> psi e^{I_4 theta} does not preserve the solutions'
  evidence: synthesis.two-units-on-the-range-of-a-null-projector-and-the-null-vacuum-they-share::check.py::check_left_i4_reverses_the_mass_and_right_i_sigma3_keeps_it
review: draft
about:
- obj.synthesis.gtg-flat-spacetime-gauge-fields
lineage:
  motivated_by:
  - synthesis.quasi-free-deposit-is-vacuum-plus-shot-noise
  - synthesis.frozen-point-geometry-reads-descent-as-vacuum
  - synthesis.radical-normal-tame-wall-is-a-regular-initial-surface-whose-smoothness-selects-no-state
  - synthesis.deposit-over-the-conformal-vacuum-is-hadamard-exactly-when-every-occupation-moment-is-finite
  - synthesis.massive-dirac-instantaneous-vacuum-and-non-smooth-descents-are-not-hadamard
  - synthesis.weyl-flat-fields-need-no-scaling-limit-premise-and-robertson-walker-generators-see-the-schwarzian
  - synthesis.hadamard-condition-leaves-the-deposit-spectrum-free-on-bounded-bands
  - synthesis.hadamard-scaling-limit-premise
extraction:
  maintainer_pass_2:
    by: maintainer-2026-12-28
    date: '2026-12-28'
    note: 'The formal level restated: Leon''s decision of 24 December 2026 (assumption audit), item 23: the two Kasner premises are retired; they remain hypotheses of the Kasner-exit results. Version 5 -> 6.'
  unit_audit_2026_12_09:
    by: run 2026-12-09-promising
    date: '2026-12-09'
    note: 'Audit of op.massive-dirac-unit-audit (Leon''s decision of 4 December 2026). I_4 stands in this entity only on numbers of kernels, logarithms and regularising shifts, or as the right unit on bispinor values; the defect was that gauge invariance was not defined for m_0 > 0. Restated with right multiplication by I sigma_3 (not a restriction to m_0 = 0) by one sentence at the end of the formal statement. The stored conclusion survives unchanged (synthesis.two-units-on-the-range-of-a-null-projector-and-the-null-vacuum-they-share, clauses (ii), (iii), cited in text, not pinned; the sentence mentions no generator field or null vacuum, since this premise has neither). No number, check or verdict changes; check.py is unchanged.'
  maintainer_pass_2026_11_24_three_routes:
    by: maintainer-2026-11-24
    date: '2026-11-24'
    note: 'Version 3 -> 4. By Leon''s decision of 24 November 2026 the radiation-type descent hypothesis is restated for the collar only: a hypothesis about a Cauchy collar of the descent (a smooth scale factor, Weyl-flatness, the conformal vacuum an admissible reference there), not a statement that the field is the exact radiation field down to the wall; a result that uses the wall itself must name what it assumes there. The paragraph ''Relation to the descent''s normal form'' (formal) and the corresponding sentence of the technical level are restated in that form, citing the tame-wall theorem as a theorem about a prescribed field and the trace-anomaly result with its named hypotheses (A) and (E), which stay hypotheses of that result (nothing imported). What (HD) asserts is unchanged, so results that cite version 3 cite the same premise. The sentence of the note of 1 November 2026 below (''conformally a radical-normal tame wall'') is kept as history and is superseded by this entry.'
  maintainer_pass_qft_full:
    by: maintainer-2026-11-02
    date: '2026-11-02'
    note: 'Version 2 -> 3, by Leon''s decisions of 2 November 2026: a marked note at the formal and technical levels that the selection of the deposit by the Dirac field''s spin product (the Fewster-Lang weighted spin-product state) is ruled out for massless fields, torsion included (synthesis.spin-product-state-of-the-massless-dirac-field-is-odd-under-chirality-and-never-hadamard), so that candidate does not derive (HD). What the premise asserts is unchanged.'
  open_problem: op.deposit-state-is-hadamard
  maintainer_pass:
    by: maintainer-2026-11-01
    date: '2026-11-01'
    note: >-
      New postulate, adopted by Leon's decision of 2026-11-01 (the deposit state): the descent's deposited
      state is a Hadamard state on a Cauchy collar of the descent, with the occupation profile over an
      admissible reference vacuum (the conformal vacuum for massless fields; an adiabatic vacuum of infinite
      order with M = ma smooth for massive ones) left as free data. Registered at Tier C, taken as given, with
      a refutation condition. Its purpose is to supply the one datum the chain from the descent to the
      series' later states lacks: with the propagation Facts (scalar and Dirac) it gives Hadamard states on
      every later field, with them the local form of (N+) at every horizon (premise-free on Weyl-flat regions
      for the massless Dirac field, given (HS) elsewhere), the short-distance condition of the collapse
      result, and the renormalised Dirac stress tensor. The descent's normal form is not part of it: the
      radiation-type descent (conformally a radical-normal tame wall) is a stated hypothesis of the results
      that need it, and the Kasner branch ((P1), (P2)) stays the alternative. Assumes edges only where a
      result states it as a hypothesis; none of the six results of 1 November on the deposit state does
      (they say which states it admits or excludes, or hold for every Hadamard state), so no assumes edge is
      added.
  maintainer_pass_hs_bound:
    by: maintainer-2026-11-02
    date: '2026-11-02'
    note: 'Version 1 -> 2, at Leon''s decisions of 2 November 2026 (Hadamard scaling bound): (HS), synthesis.hadamard-scaling-limit-premise, is now a theorem (version 4); the passages that cited it as a premise (what it is for, what it does not give, technical) now cite it as a theorem, and (HS) is removed from the list of what (HD) leaves open. What this entity asserts is unchanged.'
---

## formal
\emph{Premise (HD), the deposit is Hadamard.} Units $\hbar = c = 1$. Let $(\hb, \Omega)$ be the descended gravitational field on flat spacetime (Definition \claimref{obj.synthesis.gtg-flat-spacetime-gauge-fields}), on the region after the descent, and suppose its derived metric is smooth and globally hyperbolic there. A \emph{Cauchy collar of the descent} is an open neighbourhood $N$, in that region and adjacent to the descent, of a Cauchy surface $\Sigma_{\varepsilon}$ of it. The deposited state $\omega_{d}$ is the state in which the descent leaves the free fields of the descended phase: for the fermion modes a gauge-invariant quasi-free state, the vacuum plus quanta (Proposition \claimref{synthesis.quasi-free-deposit-is-vacuum-plus-shot-noise}), and for each free scalar field of the descended phase the quasi-free state the descent sets (as in Theorem \claimref{synthesis.frozen-point-geometry-reads-descent-as-vacuum}). The premise: \emph{there is a Cauchy collar $N$ of the descent on which $\omega_{d}$ is Hadamard}, that is, for the free Dirac field of each mass $\mathrm{WF}'(\mathcal{G}^{(\pm)}) = C^{(\pm)}$ on $N \times N$ (Fact \claimref{synthesis.imported-microlocal-hadamard-condition}(b)), and for each free scalar field $\mathrm{WF}'(\Lambda) = C^{+}$ on $N \times N$ (Fact \claimref{synthesis.imported-microlocal-hadamard-condition}(a)).

\emph{Equivalent form, and the free data.} Let an \emph{admissible reference vacuum} on $N$ be, for a massless conformally covariant field, the conformal vacuum where the field is Weyl-flat (Hadamard there: Theorem \claimref{synthesis.weyl-flat-fields-need-no-scaling-limit-premise-and-robertson-walker-generators-see-the-schwarzian}(i) for the Dirac field), and, for a massive Dirac field on a Robertson-Walker collar, a homogeneous state adiabatic of infinite order with $M = ma$ smooth (Hadamard: Fact \claimref{synthesis.imported-dirac-hadamard-form-propagates-and-adiabatic-states-are-hadamard}(c)). Since Hadamard two-point functions differ by smooth kernels (Fact \claimref{synthesis.imported-microlocal-hadamard-condition}), (HD) says that the two-point functions of $\omega_{d}$ differ from those of an admissible reference vacuum by smooth kernels on $N \times N$. The occupation (Bogoliubov) profile of $\omega_{d}$ over that reference is free data: (HD) fixes only its ultraviolet tail.

\emph{What it is for.} (1) \emph{Hadamard states on every later field.} By the propagation of the Hadamard form (Fact \claimref{synthesis.imported-propagation-of-hadamard-form} for the scalar field, Fact \claimref{synthesis.imported-dirac-hadamard-form-propagates-and-adiabatic-states-are-hadamard}(b) for the Dirac field), $\omega_{d}$ is Hadamard on the whole domain of dependence of $\Sigma_{\varepsilon}$: every later field it determines, regions of nonzero Weyl curvature and holes formed by collapse included, up to any Cauchy horizon, where the domain of dependence ends (and where, on the Reissner-Nordstr\"om-de Sitter field, the stress tensor of every Hadamard scalar state generically diverges, Fact \claimref{synthesis.imported-hadamard-stress-tensor-diverges-at-the-reissner-nordstrom-de-sitter-cauchy-horizon}). (2) \emph{The local form of (N$_{+}$) at every horizon.} On Weyl-flat regions every quasi-free Hadamard state of the massless Dirac field has the local form of (N$_{+}$) at every point of every local Rindler horizon, at the leading order at which those horizons are defined, with no further premise (Theorem \claimref{synthesis.weyl-flat-fields-need-no-scaling-limit-premise-and-robertson-walker-generators-see-the-schwarzian}(ii)); at points of nonzero Weyl curvature, and for massive fields, it follows by Theorem \claimref{synthesis.hadamard-scaling-limit-premise}, (HS) (formerly a premise), with Theorem \claimref{synthesis.bulk-hadamard-states-restrict-to-the-generator-condition-on-flat-null-planes}. So the open premise that the series' states are Hadamard on horizon generators is supplied, for the local form of (N$_{+}$), by (HD), the propagation Facts and (HS). (3) \emph{The collapse result's state.} For a hole formed by collapse inside that domain, the propagated deposit is Hadamard at the horizon, and its short-distance form on the ingoing sheet, the condition (N$_{+}^{\mathrm{coll}}$) of Theorem \claimref{synthesis.collapsing-hole-flux-from-ground-state-on-the-ingoing-sheet}(v), follows given (HS) at the horizon point (argued: that result works with the s-wave reduction of its modes). (4) \emph{The renormalised stress tensor.} On the same domain the expected stress tensor of the Dirac part of $\omega_{d}$ is defined and covariantly conserved (Fact \claimref{synthesis.imported-renormalised-stress-tensor-of-hadamard-dirac-states}); for the scalar fields the corresponding Hadamard point splitting is standard and not imported.

\emph{What it does not give.} (1) \emph{Which state.} The occupation profile over an admissible reference vacuum stays free. For the massless Dirac field on a Robertson-Walker collar, a homogeneous deposit diagonal over the conformal vacuum satisfies (HD) exactly when every moment of its occupation profile is finite, and the thermal deposit does (Theorem \claimref{synthesis.deposit-over-the-conformal-vacuum-is-hadamard-exactly-when-every-occupation-moment-is-finite}); the number and energy spread of the quanta do not decide it. For the massive Dirac field (HD) excludes the instantaneous vacuum at an instant where $ma' \neq 0$, every deposit diagonal over it, and every state carried through a descent across which $M = ma$ is not smooth (Theorem \claimref{synthesis.massive-dirac-instantaneous-vacuum-and-non-smooth-descents-are-not-hadamard}). Neither the wall's smoothness nor the descent's conditional expectation selects a state (Theorem \claimref{synthesis.radical-normal-tame-wall-is-a-regular-initial-surface-whose-smoothness-selects-no-state}), and no locally covariant choice of state exists. (2) \emph{The ground-state clause of (N$_{+}$).} Every Hadamard state passes the local form, thermal ones included; on a Robertson-Walker field the conformal vacuum is the ground state of the physical affine translations on every null generator only on de Sitter and flat fields (Theorem \claimref{synthesis.weyl-flat-fields-need-no-scaling-limit-premise-and-robertson-walker-generators-see-the-schwarzian}(iii)). (3) \emph{The spectrum, the deposit's infrared datum.} Relative to a homogeneous Hadamard reference, (HD) leaves the amplitude and index of the spectrum free on every bounded band, allows a power-law ratio for the conformally coupled field on no band unbounded toward short scales, and, by the infrared divergence (Fact \claimref{synthesis.imported-ford-parker-infrared-divergence}), a red law on no band reaching $k = 0$ for slice fields of nonzero mean; a red band needs ends $k_{\mathrm{IR}}$ and $k_{\mathrm{UV}}$ that (HD) does not fix (Theorem \claimref{synthesis.hadamard-condition-leaves-the-deposit-spectrum-free-on-bounded-bands}). (4) Anything beyond the domain of dependence of the collar. ((HS) at points of nonzero Weyl curvature or for massive fields, listed here before, is now Theorem \claimref{synthesis.hadamard-scaling-limit-premise}.)

\emph{Relation to the descent's normal form.} (HD) needs only a Cauchy collar on the descended side; the normal form of the descent is not part of it. The radiation-type descent hypothesis, a stated hypothesis of the results that need it and not a postulate, is a hypothesis about a Cauchy collar of the descent and nothing more (restated for the collar only by Leon's decision of 24 November 2026): on the collar the scale factor is smooth, the field is Weyl-flat and the conformal vacuum is an admissible reference (for the conformally covariant fields); so $M = ma$ is smooth on the collar and the jump law of the massive result does not fire there. It does not say that the field is the exact radiation field down to the wall, and a result that uses the wall itself (a mass term linear in conformal time through it, a continuation across it, the wall as the initial slice of half of Minkowski space) must name what it assumes there. The statements attached to the hypothesis in this paragraph up to version 3, that the descent is conformally a radical-normal tame wall, that the descended side is globally hyperbolic with Cauchy slices from any collar, and that $M = ma$ is smooth at the origin, are statements about the exact radiation field as a prescribed field (Theorem \claimref{synthesis.radical-normal-tame-wall-is-a-regular-initial-surface-whose-smoothness-selects-no-state}(i), (iv), which stands as a theorem about that field) and are no part of the hypothesis. With the whole expected stress as the source the exact radiation field is not a solution of the field equation, given hypotheses (A) and (E) of Theorem \claimref{synthesis.trace-anomaly-leaves-no-exact-radiation-field-at-a-tame-wall}, which are named hypotheses of that result and not stored premises. That theorem leaves the collar standing: at the temperature it takes as the stored ceiling the anomalous term is a negligible fraction of the density (its clause (vi), computed, with the conditions stated there), and a smooth scale factor and the vanishing of the Weyl part stand on the collar (its Reading, argued). On the Kasner branch, hypotheses (P1) and (P2) of the Kasner-exit results (registered premises of the series from 1 November to 28 December 2026, now retired: by the decision of 20 December 2026 the series keeps no stage before the radiation field), the four-dimensional Kasner approach is Weyl-curved except at the Milne and isotropic points (Theorem \claimref{synthesis.kasner-field-is-weyl-flat-only-at-the-milne-and-isotropic-points}), the wall is a curvature singularity and no conformal vacuum is available as reference; there (HD) asserts that the state carried by (P2) into the descended phase is Hadamard on a collar after the descent.

\emph{Refutation condition.} The premise is false if either of the following is established: (a) a derivation from the series' premises that the deposited state fails the Hadamard condition on every Cauchy collar of the descent, for example that the descent deposits, for a massive Dirac field, the instantaneous vacuum where $ma' \neq 0$ or a state diagonal over it, or the tracial state (occupation one half at every momentum), or an occupation profile with an infinite moment over the conformal vacuum, or that $M = ma$ is not smooth across the descent (a kink or jump in the scale factor or its derivatives); (b) an observation of a relic free field of the descended phase whose occupation numbers over the vacuum fall off at large momentum no faster than a power, at arbitrarily large momentum, which no Hadamard state has.

\emph{Note (the spin-product selection, 2 November 2026).} One candidate for deriving (HD), selecting the deposit by the Dirac field's own spin product (the Fewster-Lang weighted spin-product state on a collar, the finite-time form of the fermionic projector state; Fact \claimref{synthesis.imported-fewster-lang-spin-product-states-of-the-dirac-field}), is ruled out for massless fields: the spin product is odd under chirality, so the selected state is Hadamard on no open set of any collar on which its operator is injective, torsion included, with occupation one half over the conformal vacuum on Robertson-Walker collars for every weight; for massive fields it is Hadamard only with a smooth time weight (\claimref{synthesis.spin-product-state-of-the-massless-dirac-field-is-odd-under-chirality-and-never-hadamard}). The premise is unchanged.
\emph{The unit and gauge invariance.} A gauge-invariant state is one invariant under the charge phase $\psi \mapsto \psi e^{I\sigma_{3}\theta}$, right multiplication by the unit that commutes with the massive Dirac operator ($I\sigma_{3} = \gamma_{2}\gamma_{1}$; on bispinor values it is the right unit $x \mapsto xI_{4}$); numbers are written in $\mathrm{span}\{1, I_{4}\}$ and act on the field's values through that unit (Theorem \claimref{synthesis.two-units-on-the-range-of-a-null-projector-and-the-null-vacuum-they-share}(ii), (iii)). For a massless field left multiplication by $I_{4}$ may be used instead.

## technical
The series' field theory on a gravitational field needs a state, and the store's chain from the descent to the later fields lacked one datum: that the state the descent deposits is of the regular, Hadamard kind. This premise supplies it, as an assumption: there is a thin collar after the descent, a neighbourhood of a Cauchy surface, on which the deposited state of the Dirac field and of the scalar fields is Hadamard. Equivalently, its two-point functions differ by smooth kernels from those of an admissible reference vacuum: the conformal vacuum for massless conformally covariant fields where the field is Weyl-flat, and an adiabatic state of infinite order, with the mass term $ma$ smooth, for massive Dirac fields. The occupation profile above that reference is left free; the premise fixes only its high-momentum tail.

With the imported propagation of the Hadamard form, for the scalar and the Dirac field, the deposited state is then Hadamard on every later field in the collar's domain of dependence, regions of nonzero Weyl curvature and collapsing holes included, up to any Cauchy horizon. On Weyl-flat regions the local form of (N$_{+}$) follows for the massless Dirac field with no further premise; elsewhere it follows by the scaling-limit theorem (HS). The collapse result's short-distance condition follows, argued, given (HS) at the horizon point, and the renormalised stress tensor of the Dirac field is defined and conserved.

It does not say which state is deposited (for the massless Dirac field any diagonal profile with all moments finite, the thermal one included; for massive fields not the instantaneous vacuum and not a descent with a kink); it does not give the ground-state clause of (N$_{+}$); and it does not give the spectrum, which stays the deposit's infrared datum: free on bounded bands, with ends at both large and small scales that it does not fix. The descent's normal form is separate: the radiation-type descent hypothesis, a stated hypothesis of the results that need it, is about a Cauchy collar of the descent only (a smooth scale factor, a Weyl-flat field and the conformal vacuum available there; restated for the collar only by Leon's decision of 24 November 2026), not about the field down to the wall, and a result that uses the wall itself must name what it assumes there; under the Kasner branch the state carried across the wall must itself be Hadamard after it. It would be refuted by a derivation that the descent deposits a non-Hadamard state, such as the instantaneous vacuum of a massive field, or through a non-smooth descent, or by a relic field whose occupations fall off only as a power at arbitrarily high momentum.

(Note, 2 November 2026: selecting the deposit by the Dirac field's own spin product is ruled out for massless fields, where the selected state is never Hadamard, so that candidate does not derive this premise, \claimref{synthesis.spin-product-state-of-the-massless-dirac-field-is-odd-under-chirality-and-never-hadamard}.)
## lay
Quantum fields in a gravitational field make sense only in well-behaved states, called Hadamard states, which look like empty space at very short distances. The series' account of the universe's earliest moment, the descent, leaves its fields in some state, but nothing in the series yet shows that state is well behaved. This premise assumes it: just after the descent the state is of the well-behaved kind. Since good behaviour, once present, is kept by the equations of motion, every later situation, including black holes formed by collapse, then has well-behaved states, which is what the series' horizon results and the energy of quantum fields need. The premise does not say which well-behaved state it is, how many particles of each energy were left behind, or what pattern of primordial ripples they carry; those remain open inputs.

## one-liner
Premise (HD): the descent's deposited state is a Hadamard state on a Cauchy collar of the descent (Dirac and scalar fields), equivalently a smooth-kernel difference from an admissible reference vacuum (conformal vacuum for massless fields, adiabatic of infinite order with $ma$ smooth for massive ones), the occupation profile staying free; with the propagation Facts it gives Hadamard states on every later field, the local form of (N$_{+}$) (premise-free on Weyl-flat regions for the massless Dirac field, given (HS) elsewhere), the collapse result's short-distance condition and the renormalised Dirac stress tensor; not which state, not the ground-state clause, not the spectrum; refuted by a non-Hadamard deposit derived from the series' premises or a relic power-law ultraviolet tail.
