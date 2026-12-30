---
id: pred.neutrino-mass-sum-floor
kind: prediction
version: 5
title: Neutrino mass sum at the oscillation floor
status: live
subject: neutrinos
tags:
- live-prediction
- seesaw-and-majorana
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
  source: authorship disclosure of T15, deposited version
- name: Claude Fable 5.2
  role: 'kill condition names the cosmological model in which the bound is read (w = -1, the series'' own); note on the opposite exposure of the two cosmological predictions'
  version: 3
  source: maintainer pass of 2026-11-10
- name: Claude Fable 5.2
  role: 'restatement at the maintainers decision: the kill condition names its prior and a statistic; one dated observation'
  version: 4
  source: 'maintainer pass 2026-12-28 (assumption audit)'
- name: Leon Butler
  role: 'direction and decision: Premise (H) restated as the choice of a region of the real texture with no 120'
  version: 5
  source: 'decision of 30 December 2026'
- name: Claude Fable 5.2
  role: 'drafting: what the prediction says under the restated premise, with the kill condition unchanged'
  version: 5
  source: 'maintainer pass 2026-12-30 (decisions of 30 December 2026)'
amendments:
- version: 5
  kind: restatement
  defect: 'the prediction was stated under Premise (H) as an inequality on the spectrum and described through the leading-order picture of a small second stage; by Leon Butler''s decision of 30 December 2026 the premise is the choice of a region of the real texture with no 120 (extent computed, six points certified), on whose certified points the second stage is not small. The predicted value and the registered kill condition are unchanged; restated are the premise named, the ground of normal ordering, and what a failure above the floor refutes'
- version: 4
  kind: restatement
  defect: 'the significance of the restated kill condition had been copied from the rule for w = -1; the maintainer fixed it at three standard deviations in two independent combinations'
- version: 4
  kind: restatement
  defect: 'the lower clause of the kill condition asked for a physical-prior bound below the floor; a bound computed with the floor imposed cannot lie below it, so the clause could not fire, and the prior was not named'
review: typed
kill_condition:
  threshold: 'Below: with the cosmological model held at w = -1 (the series'' own), two independent
    data combinations, each allowed the shared CMB prior, each disfavour the floor value of the sum
    (0.059 eV) at three standard deviations or more, by a published statistic that does not impose the
    floor: the frequentist distance of the floor from the best fit with the sum unrestricted, or the
    equivalent tension measure (Bayesian evidence against the floor recorded beside it). A 95 percent
    upper bound does not count by itself, whichever prior it uses; or confirmed inverted ordering.
    Above: a sum determined meaningfully above the floor (near 0.075 eV), or m1 measured above a few
    meV'
  data_source: Cosmological combinations
  registered: '2026-12-29 (significance and number of combinations fixed by Leon Butler: two independent
    combinations, three standard deviations; prior and statistic named on 2026-12-28 after the assumption
    audit; replaces the wording of 2026-08, T17 stance table, row 4: "a physical-prior cosmological bound,
    read in the cosmological model with w = -1, confirmed below the floor")'
observations:
- date: 2026-09
  dataset: Cosmological combinations
  result: Planck with Planck and ACT lensing and DESI BAO gives a sum below 0.069 eV (95%), above the
    0.059 eV floor. The DESI DR1 full-shape reanalysis gives below 0.049 eV in LCDM (below the floor;
    the authors attribute its sharpness to the CMB-BAO tension) and below 0.077 eV in w0waCDM, and disfavours
    inverted ordering at about 3.5 sigma in LCDM. No physical-prior bound is confirmed below the floor.
    KATRIN, below 0.45 eV, does not reach it.
  verdict: tension
  source: Figueroa, Sobotka and Erickcek, arXiv:2609.15970 (2026); Ivanov et al., arXiv:2601.16165 (2026,
    PRD)
- date: 2026-08
  dataset: Cosmological combinations
  result: 'Cosmological combinations: DESI DR2 with the CMB gives < 0.064 eV in LCDM; the tightest current
    bound, < 0.052 eV at 95% with a prior extending to zero, is read by its authors as a prior artefact,
    and gives < 0.092 eV with the physical floor imposed.'
  verdict: tension
  source: T17 stance table, row 4
- date: 2026-12
  dataset: 'Cosmological combinations (standing under the rule of 28 December 2026)'
  result: 'With w = -1 held: DESI DR2 with ground-based CMB data gives 95 percent upper bounds of 0.0565 eV without the Lyman-alpha full shape and 0.0592 eV with it, against a floor of 0.0587 eV from the JUNO splittings, so one bound lies below the floor and one at it; a P-ACT-LB combination reports a tension of 1.97 sigma with normal ordering and 3.16 sigma with inverted ordering. No two independent combinations disfavour the floor at three standard deviations (the rule fixed on 29 December 2026); the largest reported tension with normal ordering is 1.97 sigma, so the rule is not met. Figures read from the fetched text of the sources on 24 December 2026, not checked against the PDFs by eye.'
  verdict: tension
  source: 'DESI Collaboration, arXiv:2607.27410 (2026); Pang, Zhang and Huang, arXiv:2612.28119 (2026)'
locators:
  paper: T15
  number: T17 stance 4
  label: tab:stances
extraction:
  maintainer_pass_3:
    by: maintainer-2026-12-30
    date: '2026-12-30'
    note: 'Version 4 -> 5, Leon Butler''s decision of 30 December 2026 (Premise (H) restated as a region, labelled computed). All four levels restated to name the premise in its new form; a note added to the formal level. Unchanged: the predicted value (the floor, about 0.059 eV, to within about 0.1 meV), the kill condition as registered on 29 December 2026 (two independent combinations at three standard deviations, w = -1 held; above, a sum determined meaningfully above the floor or m1 above a few meV; or confirmed inverted ordering), and the observation rows. The pin of the premise in the basis derivation is left for the repin.'
  maintainer_pass_2:
    by: maintainer-2026-12-29
    date: '2026-12-29'
    note: 'The formal level restated: Leon''s decision of 29 December 2026: the significance of the mass-sum kill condition fixed at three standard deviations in two independent combinations. The technical level restated: Leon''s decision of 29 December 2026: the significance of the mass-sum kill condition fixed at three standard deviations in two independent combinations. The lay level restated: Leon''s decision of 29 December 2026: the significance of the mass-sum kill condition fixed at three standard deviations in two independent combinations.'
  maintainer_pass:
    by: maintainer-2026-12-28
    date: '2026-12-28'
    note: 'The formal level restated: Leon''s decision of 24 December 2026 (assumption audit), item 19: the kill condition names its prior and a statistic that can fire. Version 3 -> 4. The technical level restated: Leon''s decision of 24 December 2026 (assumption audit), item 19: the kill condition names its prior and a statistic that can fire. The lay level restated: Leon''s decision of 24 December 2026 (assumption audit), item 19: the kill condition names its prior and a statistic that can fire.'
  maintainer_pass_2026_11_10:
    by: maintainer-2026-11-10
    date: '2026-11-10'
    note: 'Version 2 -> 3: the kill condition did not name the cosmological model in which a cosmological bound is derived; it now says the bound is read in the model with w = -1, the series'' own by its registered dark-energy prediction, and a note labelled argued records that the two cosmological predictions are exposed in opposite senses (the same data give a bound below the floor with w = -1 held and above it with the dark-energy parameters free, as the stored observation rows show). The prediction is unchanged.'
  env: table row
  source: T17 tab:stances
  typing:
    by: ai-typing-pass
    note: 'basis edges unchanged (rank-one seesaw, assuming (H)). Levels pass: the lay dropped Premise
      (H), on which the formal says the sum is a prediction; it now names it.'
derivations:
- name: basis
  uses:
  - neutrino.rank-one-seesaw-ordering-sum-double@9
  assumes:
  - neutrino.h-second-stage-hierarchical@2
lineage:
  derived_from:
  - neutrino.double-prediction-sum-predicted-floor
---

## formal
Under Premise (H) (\claimref{neutrino.h-second-stage-hierarchical}: the lepton sector is a point of the region of the real texture with no $120$ that fits the stored windows in normal ordering with lightest mass at most $0.1$ meV) the neutrino mass sum lies at the oscillation floor, approximately $0.059$ eV, with normal ordering: $\mnu \ge \sqrt{\Delta m^{2}_{21}} + \sqrt{\Delta m^{2}_{31}}$, the floor of $0.0580$ to $0.0593$ eV over the stored splitting windows, and $\mnu$ exceeds it by at most about $0.1$ meV ($0.1007$ meV at $m_{1} = 0.1$ meV; Proposition \claimref{neutrino.rank-one-seesaw-ordering-sum-double}(2)). The sum is a prediction only under (H).

\emph{Note (the premise as a region, 30 December 2026).} Premise (H) was restated on 30 December 2026 as the choice of a region; its threshold, a lightest mass of at most $0.1$ meV, is unchanged, and the predicted value with it. Three things change in what this prediction says. First, its premise is a region whose extent and boundary are computed by floating-point sampling and not certified; the prediction does not depend on the extent, only on the threshold, and that the region is not empty is certified at eight points, one of which has lightest mass exactly zero and sum between $58.0$ and $59.3$ meV (\claimref{synthesis.lightest-neutrino-mass-on-the-real-texture-with-no-120}, clauses (iv) and (vii)). Second, the ordering: normal ordering is part of the definition of the region, so it is assumed by (H) and no longer derived, and on that texture inverted ordering is excluded by the stored three-sigma range of $\delta_{CP}$ (the same result, clause (vi)), not by rank and the smallness of the breaking, because at the certified points of the region the second stage is not small ($\|B\|^{2}|M_{3}/\alpha| > 4$). Third, what a failure above the floor refutes: the choice of region, not the texture. The same texture has certified fitting points outside the region with sum between $61.3$ and $62.6$ meV, above $109.0$ meV and above $165.0$ meV, so without (H) the sum is a lower bound and not a value. The kill condition is unchanged, the rule of 29 December 2026 included.

\emph{Note (the cosmological model of the bound).} The cosmological bound of the kill condition is read in the cosmological model with $w = -1$, the series' own (\claimref{pred.dark-energy-w-minus-one}): while that prediction stands by its registered rule, a bound obtained with $(w_{0}, w_{a})$ free does not count for or against the floor. The two predictions are exposed in opposite senses (argued): in the stored observations the same data give a bound below the floor with $w = -1$ held and bounds above it with $(w_{0}, w_{a})$ free, so if $w = -1$ falls by its rule the floor is relieved, not refuted, and while $w = -1$ stands the floor is the prediction under pressure.

\emph{Note (the prior and the statistic, 28 December 2026).} The kill condition's lower clause read ``a physical-prior cosmological bound confirmed below the floor''. In the series' usage a physical prior is one with the floor imposed, and an upper bound computed with the floor imposed lies above the floor by construction, so that clause could not fire; with a prior from zero a bound below the floor has already been published and was set aside as an artefact of the prior. The clause is therefore restated with a statistic that can pass a threshold: with $w = -1$ held, two independent data combinations each disfavour the floor value at three standard deviations or more, by a statistic that does not impose the floor (the frequentist distance of the floor from the best fit with the sum unrestricted, or the equivalent tension measure). A $95$ percent upper bound alone does not count, whichever prior it uses. The significance and the number of combinations were fixed by Leon Butler on 29 December 2026; the rule is less conservative than the five standard deviations fixed for \claimref{pred.dark-energy-w-minus-one}, by decision.

## technical
At leading order the rank-one seesaw gives normal ordering with $m_{1} = m_{2} = 0$. Premise (H), since 30 December 2026 the choice of a region of the real texture with no $120$, says that the lepton sector fits the data in normal ordering with $m_{1} \lesssim 0.1$ meV, so the sum sits at the kinematic floor of normal ordering, $\mnu = \sqrt{\Delta m^{2}_{21}} + \sqrt{\Delta m^{2}_{31}} \approx 0.059$ eV, within about $0.1$ meV of it. The picture of a second stage that lifts $m_{2}$ and, far less, $m_{1}$ as a small correction is the motivation only: at the certified points of the region the second stage is not small, the ordering is normal because the region is defined so, which makes normal ordering part of what (H) assumes, and inverted ordering is excluded on the texture by the stored range of $\delta_{CP}$ at three sigma. The extent of the region is computed and not certified; the predicted value does not depend on it. Without (H) the same texture has certified fitting points with sums between $61.3$ and $62.6$ meV, above $109.0$ meV and above $165.0$ meV, so the sum is then a lower bound only. The prediction fails below if, with $w = -1$ held, two independent data combinations each disfavour the floor value at three standard deviations or more by a statistic that does not impose the floor (an upper bound alone does not count, whichever prior it uses), or inverted ordering is confirmed, and above if the sum is determined meaningfully above the floor or $m_{1}$ is measured above a few meV. The cosmological bound is read in the model with $w = -1$, the series' own; bounds with the dark-energy parameters free do not count while that prediction stands, and the two predictions are exposed in opposite senses (argued).

## lay
If the lightest neutrino is nearly massless (Premise (H), stated since 30 December 2026 as a choice among the settings of one mass pattern that fit the measured data; how large that set of settings is has only been explored by computer search), the framework predicts that the three neutrino masses add up to the smallest total that oscillation experiments allow, about 0.059 eV, with the normal ordering (the ordering is part of what Premise (H) now assumes). Cosmological surveys are now close to this value, so it is a near-term test. The surveys' limit depends on what is assumed about dark energy; the limit that counts here is the one obtained with unchanging dark energy, which the framework itself predicts. Since 28 December 2026 the test is stated so that it can actually fail: the prediction falls if two independent data sets each rule out this smallest total at three standard deviations, measured without assuming in advance that the total cannot be smaller. Without Premise (H) the same mass pattern allows totals up to nearly three times larger, so a total found clearly above the smallest value would refute the premise and leave the pattern standing.

## one-liner
Under Premise (H), since 30 December 2026 the choice of a region of the real texture with no $120$ that fits the data in normal ordering, with lightest mass at most $0.1$ meV (eight points certified, extent computed and not certified), the neutrino mass sum lies at the normal-ordering floor, $\mnu \approx 0.059$ eV; the cosmological bound that tests it is read in the model with $w = -1$.
