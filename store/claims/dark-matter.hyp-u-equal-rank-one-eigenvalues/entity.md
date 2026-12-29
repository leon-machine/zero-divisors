---
id: dark-matter.hyp-u-equal-rank-one-eigenvalues
kind: claim
version: 4
title: 'Hypothesis (U): equal rank-one eigenvalues at the ceiling (retired as a valuation)'
status: postulate
region: dark-matter
subject: neutrinos
tags:
- hypothesis-u
- mass-generation
proposed_by:
  kind: human
  author: leon (stated in the paper); entered by the build
ai_involved: 'yes'
credit:
- name: Leon Butler
  role: 'idea, direction and review'
- name: Claude Fable 5
  role: mathematics and drafting
  source: authorship disclosure of T14, deposited version
- name: Claude Fable 5.2
  role: 'restatement at the maintainers decision: retired as a valuation of the heavy scale'
  version: 4
  source: 'maintainer pass 2026-12-28 (assumption audit)'
amendments:
- version: 4
  kind: restatement
  defect: 'the hypothesis valued the heavy-neutrino scale and identified the ceiling with it; it fails in both readings on the stored fits, and the Majorana scale is a registered free input, so the valuation is retired and the identification of the ceiling is left unvalued'
review: typed
locators:
  paper: T14
  number: Hypothesis (U)
  label: ''
  line: 596
extraction:
  maintainer_pass_2:
    by: maintainer-2026-12-28
    date: '2026-12-28'
    note: 'The formal level restated: Leon''s decision of 24 December 2026 (assumption audit), item 25: Hypothesis (U) retired as a valuation of the heavy scale, in favour of the Majorana-scale premise. Version 3 -> 4. The technical level restated: Leon''s decision of 24 December 2026 (assumption audit), item 25: Hypothesis (U) retired as a valuation of the heavy scale, in favour of the Majorana-scale premise. The lay level restated: Leon''s decision of 24 December 2026 (assumption audit), item 25: Hypothesis (U) retired as a valuation of the heavy scale, in favour of the Majorana-scale premise. The one-liner level restated: Leon''s decision of 24 December 2026 (assumption audit), item 25: Hypothesis (U) retired as a valuation of the heavy scale, in favour of the Majorana-scale premise. Title restated: Leon''s decision of 24 December 2026 (assumption audit), item 25: Hypothesis (U) retired as a valuation of the heavy scale, in favour of the Majorana-scale premise.'
  env: hypothesis
  typing:
    by: ai-typing-pass
    note: Stated inline in the ceiling proposition as the paper's own hypothesis, attacked in its premises section;
      formal text is the defining clause verbatim.
  decision_pass:
    by: ai-decision-pass
    date: '2026-10-21'
    decision: 11
    note: 'Linked as contradicting Premise (EW) of T12: (U) makes the neutrino''s Dirac entry in the heavy direction
      the common rank-one value m_t at the ceiling, while (EW) sets (M_nu)_33 = 0 in the top''s direction (seed/CONTRADICTIONS_VALUES.md
      M4). No result may rest on both.'
  maintainer_pass:
    by: maintainer-2026-10-22
    date: '2026-10-22'
    note: 'Version 3 rewords the rationale of the contradicts link to standard-model.premise-ew-equal-weight; the link
      is kept and the formal level is unchanged. Rationale now: contradicts in the entry reading of (U), (M_nu)_33 = m_t;
      consistent in the eigenvalue reading, which is what the formal level states.'
  contradicts_rationale: 'Hypothesis (U) and Premise (EW) contradict in the entry reading of (U), (M_nu)_33 = m_t, since
    (EW) sets the neutrino Dirac entry in the top''s direction to zero; they are consistent in the eigenvalue reading
    (equal rank-one eigenvalues), with or without a rank-one presupposition. Sources: synthesis.hypothesis-u-under-ew-is-a-charged-fermion-condition
    (under (S) and (EW), without a 120, (U) is a condition on the down-minus-lepton matrix, with a rank-one witness
    for the eigenvalue reading) and synthesis.hypothesis-u-readings-on-the-rung-coupling-line (the top and bottom
    readings of (U) on the rung coupling line). If the sectors share their leading direction, (EW) excludes both
    readings. The link is kept to record the entry reading''s conflict, so a result resting on both is still flagged.'
contradicts:
- standard-model.premise-ew-equal-weight@1
---

## formal
\emph{Hypothesis (U)}, that the rank-one eigenvalues of the different sectors coincide at the ceiling, so that the neutrino's Dirac eigenvalue $m_{D}$ there is the common leading-order value, which the top retains and the second-order breaking splits for the down-type and charged-lepton sectors.

\emph{Retired as a valuation (28 December 2026).} By the maintainer's decision of 24 December 2026 this hypothesis is no longer the series' valuation of the heavy scale. It did two jobs. (1) It valued the heavy-neutrino scale, $M_{\mathrm{rung}} = M_{R}$ between $3.5 \times 10^{11}$ and $6 \times 10^{14}$ GeV (Proposition \claimref{dark-matter.ceiling-valued-inherited-success}). That job passes to Premise \claimref{synthesis.majorana-scale-free-input}: the Majorana scale is a registered free input, fixed by the observed $m_{3}$. On the four stored Pati-Salam fits, which satisfy Premise (EW) and in which this hypothesis fails in both readings (Theorem \claimref{synthesis.stored-fits-are-models-of-not-u}), the heaviest Majorana mass is $10^{10}$ to $1.5 \times 10^{11}$ GeV, between $0.03$ and $0.42$ of this hypothesis's lower end (a calculation of 24 December 2026, checked by a second model, not stored as a result). (2) It identified the ceiling, the scale at which this tower and the mirror share a coupling, with the heavy-neutrino scale. That identification is not replaced, and no postulate is registered in its place: the one result that needed a value of the ceiling, the fragility clause of Proposition \claimref{dark-matter.mirror-share-one-how-fragile}(ii), is restated for a ceiling that is not valued. \emph{What is kept.} The entry is kept, as a hypothesis the series no longer uses to value anything, because three stored results are stated under it (\claimref{dark-matter.ceiling-valued-inherited-success}, \claimref{neutrino.imported-ceiling-under-hypothesis-u-arrow}, \claimref{neutrino.leptogenesis-suppressed-alignment-reheating-premise-new}); they stand as conditional statements, and their values are not the series' values of the heavy scale. An entry that quotes the ceiling range of Hypothesis (U) quotes a retired valuation. The gravitational floor of the mirror's temperature at the top of that range, $6.6 \times 10^{-4}$, is likewise not a bound the series asserts (\claimref{synthesis.mirror-temperature-measures-deposit-under-r}).

## technical
Hypothesis (U) states that the rank-one eigenvalues of the different fermion sectors coincide at the ceiling, so that the neutrino's Dirac eigenvalue $m_{D}$ there is the common leading-order value, which the top retains and the second-order breaking splits for the down-type and charged-lepton sectors.

The alignment of the families paper gives one rank-one Dirac mass per sector but never equates magnitudes across sectors; (U) supplies that equality as a hypothesis, not a theorem. Its two readings, the neutrino's Dirac mass retained like the top's or split like the bottom's, are the ends of the range in which the scales that depend on it are valued.

Since 28 December 2026 the hypothesis is retired as a valuation. The heavy-neutrino scale is valued by the registered Majorana-scale premise and the stored fits (heaviest Majorana mass $10^{10}$ to $1.5 \times 10^{11}$ GeV), in which this hypothesis fails in both readings. Its second job, identifying the ceiling with the heavy-neutrino scale, is not replaced; the fragility clause that needed the ceiling is restated for a ceiling that is not valued. The entry is kept because three stored results are stated under it; they stand as conditional statements.

## lay
This is an assumption, not a result: at the highest energy the framework describes, the basic mass of each kind of matter particle is taken to be one common number. The top quark keeps that value, while smaller later effects pull the others apart. Because the assumption can be read in two ways, the quantities that rest on it come as ranges rather than single values. Since 28 December 2026 the series no longer uses this assumption to assign a value to its highest mass scale: the fits the series itself stores do not satisfy it, and the scale is now treated as an input fixed by the measured neutrino mass. The assumption is kept on file only because three earlier results are stated in terms of it.

## one-liner
Premise (U): the rank-one eigenvalues of the fermion sectors coincide at the ceiling, so the neutrino's Dirac eigenvalue there is the common leading-order value. Retired as a valuation since 28 December 2026: the heavy scale is the registered Majorana-scale input, and the ceiling is not valued.
