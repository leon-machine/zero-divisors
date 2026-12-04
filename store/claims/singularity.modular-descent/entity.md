---
id: singularity.modular-descent
kind: claim
version: 9
title: Modular descent
status: proved
region: singularity
subject: descent
tags: [modular-theory, descent-map, hawking-temperature, undetermined-input]
proposed_by:
  kind: extraction
  session: pilot-2026-10-20
ai_involved: 'yes'
credit:
- name: Leon Butler
  role: 'idea, direction and review'
- name: Claude Fable 5
  role: mathematics and drafting
  source: authorship disclosure of T05, deposited version
- name: Claude Opus 5.5
  role: notation pass, imaginary unit written as the geometric-algebra pseudoscalar
  version: 6
  source: maintainer pass 2026-11-07 (GA units)
- name: Claude Opus 5.5
  role: notation pass, imaginary units resolved by the unit principle
  version: 7
  source: maintainer pass 2026-11-07 (resolve units)
- name: Claude Opus 5.5
  role: consistency pass, modular flow no longer written with the letter of the boost element sigma
  version: 8
  source: maintainer pass 2026-11-07 (consistency)
- name: Claude Opus 5.5
  role: maintainer pass, pin of Premise (R) moved from assumes to uses after (R) became proved
  version: 9
  source: maintainer pass 2026-12-04
review: typed
derivations:
- name: main
  uses:
  - singularity.modular-structure-completed-pair@5
  - singularity.modular-theory-matrix-factor-proved-outright@6
  - singularity.plane-rate@4
  - singularity.schmidt-forcing-proved-outright@6
  - singularity.r-regularity-fixed-locus@5
  proof: proof-main.tex
- name: standard-route
  uses:
  - angle.imported-theorems-deliver-their-hypotheses@3
  proof: proof-standard-route.tex
checked_by:
- kind: legacy
  script: verify_T05.py
  tags:
  - num:7.3
- kind: check
  ref: check.py::check_invariant_cyclic_state_descends_to_kms_beta_free
- kind: check
  ref: check.py::check_hawking_temperature_and_fermi_dirac
- kind: check
  ref: check.py::check_hypotheses_sufficient_not_necessary
locators:
  paper: T05
  number: Thm 7.3
  label: thm:descent
  line: 1725
extraction:
  maintainer_pass_r_theorem:
    by: maintainer-2026-12-04
    date: '2026-12-04'
    note: Version 8 -> 9. Premise (R) became a proved claim at version 5 (holds given the window reading of the atom ladders and the edge-regularity premise), so its pin moved from assumes@4 to uses@5; statement and proof unchanged.
  maintainer_pass_consistency:
    by: maintainer-2026-11-07
    date: '2026-11-07'
    note: "The proof wrote the modular flow as sigma_t while sigma is the boost element v*v - vv* of the same entity; it is now written t -> Ad(rho^{Jt}), a pure notation change."
  maintainer_pass_resolve_units:
    by: maintainer-2026-11-07
    date: '2026-11-07'
    note: 'Version 6 -> 7. The phase flow Ad(e^{it sigma/2}) and the modular flow Ad(rho^{it}) act on the completed-pair atom, so by U2 their unit is J = e_2 e_3 (synthesis.transverse-bivector-is-the-complex-unit-of-the-radial-atom, cited as a mention): Ad(e^{J t sigma/2}), Ad(rho^{J t}); the proof says that the matrix-factor lemma, stated over span{1, I_4}, is read over span{1, J}. proof-standard-route.tex has no unit. Declaration removed.'
  maintainer_pass_ga_units:
    by: maintainer-2026-11-07
    date: '2026-11-07'
    note: 'No unit replaced; every bare i stays and is declared outside_ga (complex-analysis): the phase flow Ad(e^{it sigma/2}) and the modular flow Ad(rho^{it}) act on the complexified atom pair, whose modes anticommute with I_4 (conventions, known limit 1), so I_4 is not their unit.'
  maintainer_pass_tests:
    by: maintainer-2026-10-23-tests
    date: '2026-10-23'
    note: 'Own exact check added: invariant cyclic separating states descend to KMS states at a free beta of either sign, T = kappa/(2 pi) = 1/(8 pi M) with the Fermi-Dirac occupancy, and the two examples showing sufficiency without necessity. Version 4 -> 5.'
  env: theorem
  context_refs:
  - singularity.descended-form-state-independent
  - singularity.descent-what-it-erases
  - singularity.pinching-against-partial-trace-scope-coincidence
  typing:
    by: ai-typing-pass
    removed:
    - transport.transport-algorithm
    added:
    - angle.imported-theorems-deliver-their-hypotheses
    - singularity.r-regularity-fixed-locus
    note: 'kept the four premises the proof invokes and added (R) to assumes because the Hawking-temperature
      clause is stated under it, though the KMS-at-free-beta clause does not need it; the pinching-scope
      proposition and the state-independence theorem are cited in the statement as cross-references and
      commentary, not premises, so they were not added; removed the mechanical repair edge to the transport
      algorithm: the section frames its results as a step of that algorithm, but the proof is a self-contained
      computation and does not use it as a premise; the standard route through the Bisognano-Wichmann-Sewell
      import recovers the Hawking-temperature clause, not the free-beta and sufficiency clauses, so treating
      it as a full second derivation is the main doubt Levels pass: conditions already kept.'
  repair:
    added:
    - transport.transport-algorithm
    instantiates: 'T05 states (its algorithm table) that this section executes a step of the T1 transport
      algorithm from Step 3 on: apply the rule, compute in the completion, descend, iterate'
  cite_pass:
    by: ai-cite-pass
    date: '2026-10-21'
    cited:
    - singularity.r-regularity-fixed-locus
    note: "Cited (R) at the normalisation step, which the statement identifies as premise (R): the KMS period 2 pi / kappa of each single-mode marginal."
  source_formal: |-
    Let the ascended algebra of the horizon pair carry any state that is (i) pure, (ii) invariant under the boost flow generated by $\sigma$, and (iii) entangling across the two ends of the pair (cyclic and separating for the one-sided subalgebra). Then the descended state, the partial trace over the partner, which for such a state coincides with the restriction under the pinching $E$ of Proposition \claimref{singularity.descent-what-it-erases} (Proposition \claimref{singularity.pinching-against-partial-trace-scope-coincidence}(i); the coincidence is exactly single-mode, Proposition \claimref{singularity.pinching-against-partial-trace-scope-coincidence}(ii)), is KMS for the $\sigma$-flow at some inverse temperature $\beta \in \R$ in rapidity, and the hypotheses leave $\beta$ free, its sign included: nothing in (i) to (iii) forces $\beta > 0$ (the descended form of Theorem \claimref{singularity.descended-form-state-independent} allows the closed range $[-\infty, +\infty]$, and hypothesis (iii) removes exactly the endpoints), and positivity arrives with (R). If the modular parameter is normalised to the geometric period, one modular period being one period $2\pi/\kappa$ of rapidity-time (the Bisognano-Wichmann normalisation, which Section \ref{subsec:selection} names as premise (R) and proves irreducible), then $\beta = 2\pi$ in rapidity and, by Proposition \claimref{singularity.plane-rate}, the physical temperature is
    \[
    T \;=\; \frac{\kappa}{2\pi} \;=\; \frac{1}{8\pi M} \;=\; \TH ,
    \]
    exactly the Hawking temperature. For the CAR pair, the reduced density matrix per mode of frequency $\omega$ is then the Fermi-Dirac matrix $\operatorname{diag}(1, e^{-\omega/T})/Z$ with occupancy $1/(e^{\omega/T} + 1)$. The hypotheses are sufficient, not necessary: a state violating (ii) or (iii) need not descend thermally, and the projection cannot make it do so, but some such states do (the proof exhibits one), and Theorem \claimref{singularity.descended-form-state-independent} explains why no hypothesis on the state can be necessary for the \emph{form}.
  flow_note: 'both: invariance (ii) is under the rotor flow exp(lambda sigma/2) (T05 Thm 6.3, T08 Lem 4.2)
    and is the same condition under its phase flow (each says the state commutes with sigma); the KMS conclusion
    is for the phase flow e^{-i omega t} on the modes (T05 Thm 7.16, T07 Def 2.7), the Euclidean rotation
    of T05 Prop 7.21, as the proof''s modular flow Ad(rho^{it}) shows.'
  decision_pass:
    by: ai-decision-pass
    date: '2026-10-21'
    decision: 4
    note: 'The two boost flows: flow_note recorded; formal, one-liner, technical now name the flow (original
      formal in source_formal, proof in orig-proof-*.tex where changed; version bumped).'
---

## formal
Let the ascended algebra of the horizon pair carry any state that is (i) pure, (ii) invariant under the boost flow generated by $\sigma$, and (iii) entangling across the two ends of the pair (cyclic and separating for the one-sided subalgebra). Then the descended state, the partial trace over the partner, which for such a state coincides with the restriction under the pinching $E$ of Proposition \claimref{singularity.descent-what-it-erases} (Proposition \claimref{singularity.pinching-against-partial-trace-scope-coincidence}(i); the coincidence is exactly single-mode, Proposition \claimref{singularity.pinching-against-partial-trace-scope-coincidence}(ii)), is KMS for the phase flow $\operatorname{Ad}(e^{Jt\sigma/2})$ of $\sigma$, $J = e_{2}e_{3}$ the complex unit of the atom (\claimref{synthesis.transverse-bivector-is-the-complex-unit-of-the-radial-atom}), at some inverse temperature $\beta \in \R$ in rapidity, and the hypotheses leave $\beta$ free, its sign included: nothing in (i) to (iii) forces $\beta > 0$ (the descended form of Theorem \claimref{singularity.descended-form-state-independent} allows the closed range $[-\infty, +\infty]$, and hypothesis (iii) removes exactly the endpoints), and positivity arrives with (R). If the modular parameter is normalised to the geometric period, one modular period being one period $2\pi/\kappa$ of rapidity-time (the Bisognano-Wichmann normalisation, which Section \ref{subsec:selection} names as premise (R) and proves irreducible), then $\beta = 2\pi$ in rapidity and, by Proposition \claimref{singularity.plane-rate}, the physical temperature is
\[
T \;=\; \frac{\kappa}{2\pi} \;=\; \frac{1}{8\pi M} \;=\; \TH ,
\]
exactly the Hawking temperature. For the CAR pair, the reduced density matrix per mode of frequency $\omega$ is then the Fermi-Dirac matrix $\operatorname{diag}(1, e^{-\omega/T})/Z$ with occupancy $1/(e^{\omega/T} + 1)$. The hypotheses are sufficient, not necessary: a state violating (ii) or (iii) need not descend thermally, and the projection cannot make it do so, but some such states do (the proof exhibits one), and Theorem \claimref{singularity.descended-form-state-independent} explains why no hypothesis on the state can be necessary for the \emph{form}.

## technical
Let the ascended algebra of the horizon pair carry a state that is (i) pure, (ii) invariant under the boost flow generated by $\sigma$, and (iii) entangling across the two ends of the pair, that is cyclic and separating for the one-sided subalgebra. Then the descended state, the partial trace over the partner, is KMS for the phase flow $\operatorname{Ad}(e^{Jt\sigma/2})$ of $\sigma$, $J = e_2e_3$ the atom's complex unit, at some inverse temperature $\beta \in \R$ in rapidity, and the hypotheses leave $\beta$ free, its sign included; positivity arrives only with (R).

Under the geometric normalisation (R), one modular period equal to one period $2\pi/\kappa$ of rapidity-time, one gets $\beta = 2\pi$ in rapidity, and the rapidity-to-time conversion gives the physical temperature $T = \kappa/2\pi = 1/8\pi M = \TH$. For the CAR pair the reduced density matrix of a mode of frequency $\omega$ is then the Fermi-Dirac matrix $\operatorname{diag}(1, e^{-\omega/T})/Z$. The hypotheses are sufficient, not necessary: some states violating (ii) or (iii) still descend thermally, and some do not.

## lay
Suppose the quantum state of a horizon mode and its partner is pure, unchanged by the boost, and genuinely entangled across the pair. Then what is seen on one side is thermal, although these conditions alone do not fix the temperature, not even its sign. Adding the premise that ties the state's intrinsic time to the geometric period of the horizon gives exactly the Hawking temperature, with a Fermi-Dirac occupation for each mode. The conditions are enough for this conclusion but are not required for it.

## one-liner
A pure, boost-invariant, entangling state of the horizon pair descends to a KMS state of the phase flow $\operatorname{Ad}(e^{Jt\sigma/2})$ ($J = e_2e_3$) at a free $\beta$, and under the geometric normalisation (R) to the Fermi-Dirac state at exactly $\TH = \kappa/2\pi = 1/8\pi M$.
