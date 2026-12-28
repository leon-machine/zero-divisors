---
id: pred.dimmed-evaporation-bursts
kind: prediction
version: 9
title: Dimmed final evaporation bursts
status: live
subject: dark-matter
tags:
- live-prediction
- radiation-spectrum
region: programme
proposed_by:
  kind: extraction
  session: full-2026-10-20
ai_involved: 'yes'
credit:
- name: Leon Butler
  role: 'idea, direction and review'
- name: Claude Fable 5
  role: mathematics and drafting
  source: authorship disclosure of T14, deposited version
- name: Claude Fable 5.2
  role: 'pointer to the open problem on processes of a quantised gravitational field; prediction unchanged'
  version: 6
  source: maintainer pass of 2026-11-10
- name: Claude Fable 5.2
  role: 'wording: the population of the odd towers is now a registered premise'
  version: 7
  source: 'maintainer pass of 2026-11-11 (run 2026-11-11-contradictions)'
- name: Claude Fable 5.2
  role: 'the sentence on the gravitational term restated to the decision of 24 November 2026: the term g is kept on both sides of the ratio, with a proviso on the state near the hole; prediction, kill condition and status unchanged'
  version: 8
  source: 'maintainer pass of 2026-11-24 (run 2026-11-24-three-routes)'
- name: Claude Fable 5.2
  role: 'scope note at the maintainers decision: the emission count is the standard additive one and is not combined with J3'
  version: 9
  source: 'maintainer pass 2026-12-28 (assumption audit)'
amendments:
- version: 9
  kind: restatement
  defect: 'the entry did not say that its additive count of boson and fermion emission is unavailable under Premise J3, which other stored results use for the same horizon'
- version: 8
  kind: restatement
  defect: 'the formal and technical levels said that the series holds no quantum of the gravitational field and left open whether the term g is kept, with D = 2 + o at g = 0; since 24 November 2026 the series posits a canonical pair on the two free directions at first order, so g is kept and the ratio is (2 + g + o)/(1 + g), and 2 + o was the ratio to a baseline that is not the standard expectation'
  evidence: 'synthesis.first-order-gravitational-field-has-two-free-directions-at-null-momentum-and-four-constraints: check.py::check_burst_ratio_under_the_options_for_the_gravitational_term'
- version: 7
  kind: restatement
  defect: 'the text gave the population of the odd towers as an inference only; since 10 November it is the registered premise dark-matter.odd-towers-populated'
review: typed
kill_condition:
  threshold: An undimmed final burst at the standard luminosity
  data_source: Primordial-black-hole burst searches
  registered: 2026-08 (T17 stance table, row 11)
observations:
- date: 2026-09
  dataset: LHAASO burst search; KM3-230213A interpretations
  result: No final evaporation burst detected. LHAASO limits the local rate below 181 per cubic parsec
    per year (99%), assuming a standard burst; a dimmed burst is seen over a smaller volume, so the limit
    is weaker here. Reading the 220 PeV KM3NeT event as a standard explosion is strongly disfavoured;
    dark-charge variants keep it open. Nothing yet measures a dimming factor.
  verdict: pending
  source: LHAASO, PRL 135, 181005 (2025); Airoldi et al., arXiv:2505.24666 (2026); Baker et al., PRL 136
    (2026), arXiv:2505.22722; Dey et al., arXiv:2609.11511 (2026)
- date: 2026-08
  dataset: Primordial-black-hole burst searches
  result: 'Primordial-black-hole burst searches: registered as a minor prediction; the towers degree-of-freedom
    counts are not derived.'
  verdict: pending
  source: T17 stance table, row 11
locators:
  paper: T14
  number: T17 stance 11
  label: tab:stances
extraction:
  maintainer_pass_2:
    by: maintainer-2026-12-28
    date: '2026-12-28'
    note: 'The formal level restated: Leon''s decision of 24 December 2026 (assumption audit), item 14: the emission count named as the standard additive one, not to be combined with J3. Version 8 -> 9. The technical level restated: Leon''s decision of 24 December 2026 (assumption audit), item 14: the emission count named as the standard additive one, not to be combined with J3.'
  maintainer_pass_2026_11_24_three_routes:
    by: maintainer-2026-11-24
    date: '2026-11-24'
    note: 'Version 7 -> 8, on Leon''s decision of 24 November 2026 (the canonical pair on the two free directions adopted as Premise (TT), at first order: synthesis.premise-canonical-pair-on-the-two-null-directions; the burst ratio is (2 + g + o)/(1 + g)). The closing sentence of the formal and technical levels, which said that the series holds no quantum of the gravitational field and that whether g is kept is part of open problem op.graviton-rate-as-classical-field-process (g = 0 giving D = 2 + o), is restated: g is kept on both sides, with the proviso that the premise selects no state, so the term is the standard one provided the state of the pair near the hole is the one regular on the future horizon; the earlier sentence is kept as dated history. No number of the prediction changes: the ratio was already stated in the form (2 + g + o)/(1 + g). The prediction, its status and its kill condition are unchanged. No assumes edge to the premise is added to the basis; whether one should be is put to Leon.'
  maintainer_pass_2026_11_11:
    by: maintainer-2026-11-11
    date: '2026-11-11'
    note: 'Version 6 -> 7. One clause reworded; no edge added and the prediction is unchanged.'
  maintainer_pass_2026_11_10_graviton:
    by: maintainer-2026-11-10
    date: '2026-11-10'
    note: 'Version 5 -> 6, by Leon''s decision of 10 November 2026 (flag now, derive later): one sentence added to the formal and technical levels pointing to open problem op.graviton-rate-as-classical-field-process. The prediction, its status, its kill condition and every number are unchanged.'
  env: table row
  source: T17 tab:stances
  typing:
    by: ai-typing-pass
    note: 'No derivations to review; the basis is the infall proposition on parallel boundary mode spaces, which
      states the dimming, not linked here. Basis linked at the end of the build, as the dark-matter typing pass
      proposed. Levels pass: conditions already kept.'
  source_formal: 'Dimmed final evaporation bursts: the hole radiates into all six populated towers, five of them
    dark, so the visible burst is dimmed by the ratio of total to visible light degrees of freedom.'
  decision_pass:
    by: ai-decision-pass
    date: '2026-10-21'
    decision: correction-2026-10-22
    note: 'Corrected ''all six populated towers, five of them dark'': only this tower (by observation) and the mirror
      (under P2, by the copy theorem) are populated by the series'' own results; the four odd towers are inferred
      from the observed dark remainder at observation level (dark-matter.which-towers-are-populated, conjectured).
      The dimming is now stated as at least the mirror''s factor, more if the odd towers are populated. The kill
      condition is unchanged.'
  maintainer_pass_2026_10_31:
    by: maintainer-2026-10-31
    date: '2026-10-31'
    note: 'Version 4 -> 5. Scope note added to the formal and technical levels: with a populated five-dimensional tower the time-rescaled copy holds only for masses well above the crossover M_x of synthesis.five-dimensional-tower-kaluza-klein-channels-steepen-burst (under the interface premise); below it M^4 = 4 B tau and the primary tail steepens to E^-4. The basis pin to synthesis.dimmed-burst-time-rescaled-copy moves to @2, its version after the same scope note. The kill condition is unchanged.'
  maintainer_pass:
    by: maintainer-2026-10-26
    date: '2026-10-26'
    note: 'Version 3 -> 4. Restated on synthesis.dimmed-burst-time-rescaled-copy, added to the basis: "dimmed by the ratio" now holds only for the primary high-energy tail and for the visible fraction of the power at fixed mass; the visible energy in a fixed final window dims by D^(2/3) and the temperature at fixed time to the end by D^(1/3); against the standard expectation (this tower plus gravitons) the factor is D = (2 + g + o)/(1 + g), at least 2 only if the odd towers emit at least as much as the gravitational sector, replacing "at least a factor of about two". The kill condition is unchanged.'
derivations:
- name: basis
  uses:
  - dark-matter.parallel-boundary-mode-spaces-one-wall@5
  - synthesis.dimmed-burst-time-rescaled-copy@2
---

## formal
Dimmed final evaporation bursts: the hole radiates into every populated tower, so it loses mass faster than the standard expectation (this tower plus gravitons) by the factor $D = \Psi_{\mathrm{tot}}/\Psi_{0}$ of total to standard emission, and the visible burst of its last $\tau$ is the standard burst of its last $D\tau$ divided by $D$ (Theorem \claimref{synthesis.dimmed-burst-time-rescaled-copy}). Dimming by the full ratio holds for the primary high-energy tail and for the visible fraction of the power at fixed mass; the visible energy in a fixed final window is dimmed by $D^{2/3}$, and the temperature at a fixed time before the end is lowered by $D^{1/3}$. The populated towers are this one and, under P2, the mirror, whose light content copies ours (Theorem \claimref{dark-matter.mirror-tower-copy-one}), so $D = (2 + g + o)/(1 + g)$, with $g$ and $o$ the gravitational and odd-tower emission relative to this tower's: $D \ge 2$ if and only if $o \ge g$, and $D = 2 - g/(1 + g)$ if the odd towers emit nothing. If the four odd towers hold matter, which Premise \claimref{dark-matter.odd-towers-populated} now postulates on the inference of Observation \claimref{dark-matter.which-towers-are-populated} from the observed dark remainder, then $o > 0$ and the dimming is larger. \emph{Scope note.} The time-rescaled copy assumes constant emission coefficients; if a five-dimensional tower is populated, its Kaluza-Klein levels are emission channels under the interface premise and the copy holds only for holes well above the crossover mass $M_{\times}$ of \claimref{synthesis.five-dimensional-tower-kaluza-klein-channels-steepen-burst}(ii): below it $M^{4} = 4B\tau$ and the primary high-energy tail steepens from $E^{-3}$ to $E^{-4}$, so a search for the final burst then tests that law, not the rescaled copy. The baseline ``this tower plus gravitons'' counts emission into the helicity-2 channels of the gravitational field as standard physics does, through the term $g$. By Premise \claimref{synthesis.premise-canonical-pair-on-the-two-null-directions}, called (TT) and adopted by Leon's decision of 24 November 2026, the series posits at first order a canonical pair on the two free directions of that field at null momentum, so the hole's emission into them is counted on both sides and $g$ is kept: $D = (2 + g + o)/(1 + g)$, the option $g_{\mathrm{h}} = g_{\mathrm{s}} = g$ of Theorem \claimref{synthesis.first-order-gravitational-field-has-two-free-directions-at-null-momentum-and-four-constraints}(viii). \emph{Proviso.} (TT) selects no state: the term is the standard $g$ provided the state of the pair near the hole is the one regular on the future horizon, as for the other fields, which the premise does not address. Without emission into the two directions the ratio against the standard expectation would be $(2 + o)/(1 + g)$, lower by $g/(1 + g)$ (about $0.02$ at $g = 2/98$, the value quoted in that clause); the kill condition does not distinguish the two. (Until 24 November 2026 this sentence said that the series holds no quantum of that field and that whether $g$ is kept was part of open problem op.graviton-rate-as-classical-field-process, with $D = 2 + o$ at $g = 0$; that is the ratio to a baseline from which the term has also been removed, which is not the standard expectation.) The prediction, its status and its kill condition are unchanged.

\emph{Counting (28 December 2026).} The emission coefficients of this prediction count each field of each tower separately, bosons in addition to fermions, as standard physics does. That count is not available under Premise J3 (\texttt{hawking.joint-j3-s-wave-reduction}), in which the bosonic channels are densities of the boundary-mode fermions and are not counted in addition to them. The prediction does not rest on J3 (its basis rests on the interface premise, on (Q) and on the edge premise), so the count stands as the standard one; it is not to be combined with a result that rests on J3.

## technical
An evaporating black hole radiates into every populated tower, in proportion to each tower's light degrees of freedom once its temperature exceeds their gaps, because barriers and greybody factors belong to the shared exterior metric. The hole therefore passes through the same masses, with the same visible spectrum at each, as in the standard case (this tower plus gravitons), but faster by the ratio $D$ of total to standard emission: the visible burst of its last $\tau$ is the standard burst of its last $D\tau$ divided by $D$. At a fixed time before the end, the primary high-energy tail is dimmed by the full $D$, the visible energy only by $D^{2/3}$, and the temperature is lower by $D^{1/3}$.

The series populates two towers by its own results, this one by observation and the mirror under P2, whose light content copies ours, so $D = (2 + g + o)/(1 + g)$ with $g$ the gravitational and $o$ the odd towers' emission relative to this tower's. $D$ is at least two only if the odd towers emit at least as much as the gravitational sector; with no odd-tower emission it is $2 - g/(1 + g)$, just below two. The towers' degree-of-freedom counts are not derived, so $o$, and with it the size of the dimming above the mirror's share, is not fixed. If a five-dimensional tower is populated, these laws hold only for holes well above the crossover mass of \claimref{synthesis.five-dimensional-tower-kaluza-klein-channels-steepen-burst}; below it the burst follows $M^{4} = 4B\tau$, with a steeper high-energy tail. The baseline ``this tower plus gravitons'' counts emission into the helicity-2 channels of the gravitational field as standard physics does, through the term $g$. By Premise \claimref{synthesis.premise-canonical-pair-on-the-two-null-directions}, called (TT) and adopted by Leon's decision of 24 November 2026, the series posits at first order a canonical pair on the two free directions of that field at null momentum, so the hole's emission into them is counted on both sides and $g$ is kept: $D = (2 + g + o)/(1 + g)$, the option $g_{\mathrm{h}} = g_{\mathrm{s}} = g$ of Theorem \claimref{synthesis.first-order-gravitational-field-has-two-free-directions-at-null-momentum-and-four-constraints}(viii). \emph{Proviso.} (TT) selects no state: the term is the standard $g$ provided the state of the pair near the hole is the one regular on the future horizon, as for the other fields, which the premise does not address. Without emission into the two directions the ratio against the standard expectation would be $(2 + o)/(1 + g)$, lower by $g/(1 + g)$ (about $0.02$ at $g = 2/98$, the value quoted in that clause); the kill condition does not distinguish the two. (Until 24 November 2026 this sentence said that the series holds no quantum of that field and that whether $g$ is kept was part of open problem op.graviton-rate-as-classical-field-process, with $D = 2 + o$ at $g = 0$; that is the ratio to a baseline from which the term has also been removed, which is not the standard expectation.) The prediction, its status and its kill condition are unchanged.

The emission count is the standard one, each field counted separately. Under Premise J3 the bosonic channels are densities of the boundary-mode fermions and would not be counted in addition; the prediction does not rest on J3, and is not to be combined with a result that does.

## lay
A small black hole ends its life in a final flash of radiation. In this framework the hole radiates into the dark towers as well as into ours, so it loses mass faster and runs through its final stages in less time than standard physics expects. The mirror world alone, whose particles copy ours, roughly doubles the rate. The very high energy light emitted directly by the hole is then dimmed by the full factor, about two, while the total light seen in the last seconds is dimmed less, by that factor to the power two thirds, and the burst looks cooler at a given time before its end. If the other dark towers also hold matter, every one of these effects is larger.

## one-liner
Final black-hole evaporation bursts are the standard burst rescaled in time by $D = (2 + g + o)/(1 + g)$, the ratio of total emission to that of this tower plus gravitons: the primary high-energy tail dims by $D$, the energy in a fixed final window by $D^{2/3}$; $D$ is about two from the mirror under P2 (at least two only if the odd towers emit at least as much as gravity), and more if the odd towers are populated.
