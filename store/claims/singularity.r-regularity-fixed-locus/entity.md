---
id: singularity.r-regularity-fixed-locus
kind: claim
version: 6
title: '(R): regularity at the fixed locus'
status: proved
region: singularity
subject: thermality
tags: [thermal-premises, hawking-temperature, modular-theory]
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
  role: 'unit resolution pass, the Killing flow and KMS strip written with the transverse unit J'
  version: 4
  source: maintainer pass 2026-11-07 (resolve units)
- name: Leon Butler
  role: 'decisions of 3 and 4 December 2026: (R) to become a theorem with its hypotheses named, and the window reading of the atom''s ladders adopted'
  version: 5
  source: maintainer pass of 2026-12-04
- name: Claude Fable 5.2
  role: 'maintainer drafting of version 5: status postulate to proved, the derivation eternal-and-late-time from the edge-regularity premise and the window reading, its proof and check, and the notes on the ladder wording and on holes formed by collapse'
  version: 5
  source: maintainer pass of 2026-12-04
- name: Claude Fable 5.2
  role: maintainer pass
  version: 6
  source: maintainer pass 2026-12-04
amendments:
- version: 6
  kind: correction
  defect: 'the derivation pinned version 1 of the edge-regularity premise and took clause (H1) (gauge-invariant, quasi-free) from it as a standing clause; in version 2 of the premise (H1) is a hypothesis of forms (b) and (d) of (H3) only, and in forms (a), (c) and the normality form it follows from (H2) and (H3) by a theorem that the derivation did not use'
- version: 5
  kind: restatement
  defect: 'the statement was held as a postulate with no derivation, and its notes said that the ladder wording is recovered only for modes of vanishing Mellin width and that for a hole formed by collapse (R) remains a premise; the displayed relation is kept verbatim, the two hypotheses it now holds under are named in the formal level, and the two notes are replaced by the position of the results of 3 December 2026'
  evidence: 'check.py::check_displayed_relation_on_atom_ladders_from_the_edge_premise_and_the_window_reading'
review: typed
about:
- obj.synthesis.gtg-flat-spacetime-gauge-fields
- obj.hawking.continuum-mode-space
derivations:
- name: eternal-and-late-time
  uses:
  - synthesis.r-on-the-eternal-hole-from-boost-stationarity-and-a-local-condition-at-the-edge@1
  - synthesis.ladder-wording-of-r-on-window-modes-of-the-continuum-i-state@1
  - synthesis.stationary-states-regular-at-the-edge-are-the-null-vacuum-among-all-states@1
  assumes:
  - synthesis.premise-boundary-state-regular-at-the-edge@2
  - synthesis.premise-window-reading-of-the-atom-ladders@1
  proof: proof-eternal-and-late-time.tex
checked_by:
- kind: proof
  derivation: eternal-and-late-time
- kind: check
  ref: check.py::check_displayed_relation_on_atom_ladders_from_the_edge_premise_and_the_window_reading
- kind: check
  ref: check.py::check_displayed_relation_fails_off_the_period_the_weight_and_the_orientation
- kind: check
  ref: check.py::check_state_at_another_period_puts_the_weight_outside_the_window
lineage:
  motivated_by:
  - synthesis.hadamard-state-gives-the-late-time-hawking-state-of-a-collapse-hole
locators:
  paper: T05
  number: Premise 7.19
  label: prem:reg
  line: 1870
extraction:
  open_problem: op.r-premises-external
  maintainer_pass_2026_12_04_version_6:
    by: maintainer-2026-12-04
    date: '2026-12-04'
    note: 'Version 5 -> 6: the derivation pins the edge-regularity premise at version 2 and uses synthesis.stationary-states-regular-at-the-edge-are-the-null-vacuum-among-all-states, which supplies gauge invariance and quasi-freeness from (H2) and (H3) in forms (a), (c) and the normality form, (H1) remaining a hypothesis of the premise in forms (b) and (d); one sentence added to Step 1 of the proof and a premise() call to the first and third checks; statement unchanged.'
  maintainer_pass_2026_12_04:
    by: maintainer-2026-12-04
    date: '2026-12-04'
    note: 'Version 4 -> 5, at Leon''s decisions of 3 and 4 December 2026: status postulate to proved, with one derivation (eternal-and-late-time) that uses the result on the eternal hole and the window theorem and assumes the two new postulates synthesis.premise-boundary-state-regular-at-the-edge and synthesis.premise-window-reading-of-the-atom-ladders; the displayed relation of the formal level is kept verbatim, the hypotheses are named before it, and the notes on the ladder wording and on holes formed by collapse are replaced by the current position; proof file and check.py added; the per-ray collapse result is linked under lineage (motivated_by) as a model result, since a supports link runs from the supporting result and that entity was not edited. The sentence of extraction.typing that this entity has no derivation is removed.'
  maintainer_pass_resolve_units:
    by: maintainer-2026-11-07
    date: '2026-11-07'
    note: 'Unit principle U2: the Killing flow on the ladders {v_k, v_k^*} of the radial atom and its KMS strip are written with J = e_2 e_3, the atom''s complex unit: alpha_t = Ad(e^{J t omega_k K_k}) and F_{a,b}(t + J p) = omega(alpha_t(b) a), the sign of the core result''s KMS relation (synthesis.transverse-bivector-is-the-complex-unit-of-the-radial-atom, cited as a mention). The formal level says that the strip''s J and the Euclidean section''s I_5 (singularity.euclidean-section-period) are matched through the real period, not identified. Statement otherwise unchanged; declaration removed.'
  maintainer_pass_ga_units:
    by: maintainer-2026-11-07
    date: '2026-11-07'
    note: 'No unit replaced: the KMS strip t + ip and the flow Ad(e^{i t omega_k K_k}) are on the ladders of T05''s atom, which anticommute with I_4 (conventions, known limit 1). Declared complex-analysis.'
  env: premise
  context_refs:
  - singularity.euclidean-section-period
  typing:
    by: ai-typing-pass
    note: 'Levels and typing record only. The statement''s reliance on the Euclidean-section proposition (its context_ref) is not recorded as an edge of its own: the result on the eternal hole, which the derivation uses, pins that proposition.'
  i4_conversion:
    by: ai-i4-pass
    date: '2026-10-21'
    converted: []
    kept:
    - $F_{a,b}(t + ip)$ on the KMS strip (complex analysis)
  merged_from:
  - id: state-selection.r-regularity-fixed-locus
    version: 1
    locators:
      paper: T05-state-selection
      number: Premise 5.1
      label: prem:reg
      line: 264
    proof_files: []
    formal: The state's two-point functions, continued analytically in the rapidity parameter of the boost flow, are
      single valued and regular at the fixed locus of that flow, equivalently the state is regular in the frame of
      the infalling observer, whose null dyad has constant unit components at every radius up to the wall \cite[Prop.~8.23,
      Rem.~8.24]{ButlerT4}.
  maintainer_pass:
    by: maintainer-2026-10-23
    date: '2026-10-23'
    note: 'Version 2 (Leon''s decisions 1 and 13 of 23 October): adds a note that the continuum restatement of (R), for the eternal hole, follows from the new postulate synthesis.n-plus-null-ground-state by synthesis.positive-null-energy-gives-r-premises (iii), and that this point-spectrum wording is its discretisation; the premise keeps postulate status and its statement is unchanged. Version 1 -> 2.'
  maintainer_pass_2026_10_22:
    by: maintainer-2026-10-22
    date: '2026-10-22'
    note: 'Merged the state-selection note''s Premise 5.1 (state-selection.r-regularity-fixed-locus, retired to tombstones.yaml)
      into this entity: not the same premise: in its one satisfiable contentful reading on the boundary-mode algebra
      the note''s (R) is T05''s (R) plus vanishing inter-mode two-point functions (synthesis.state-selection-r-and-le-against-t05);
      its one consumer, state-selection.rate-discharge-hypothesis-iii, uses only the single-mode content T05''s (R)
      supplies and now assumes T05''s (R). Kept this statement, levels and checks; the note''s entity is recorded
      above and its proof files are kept in this folder. References to the note''s id were repointed here. Extraction-only
      change, so the version and the dependants'' pins are unchanged.'
  maintainer_pass_gtg:
    by: maintainer-2026-10-23-gtg
    date: '2026-10-23'
    note: 'Restated in Gauge Theory Gravity: the Euclidean section is that of the Schwarzschild field on flat spacetime, and its regularity is named as regularity at the tip, a local condition (DICTIONARY 14 item 5, Bifurcation surfaces section); a parenthetical points to the flag on (N+) for the eternal hole. Premise content, scope and postulate status unchanged (Leon 2026-10-23). Fix (Leon 2026-10-23, referee GR1): the regularity wording "equivalently, the state is regular across the horizon locus" replaced by "for a state that is KMS for the Killing flow, this is also the period at which it is regular across the horizon locus in the PG chart"; clauses, scope and status unchanged.'
---

## formal
\emph{Hypotheses.} (1) Premise (H$_{E}$), \claimref{synthesis.premise-boundary-state-regular-at-the-edge}: the late-time state of the boundary modes is the restriction to the exterior half of the horizon's generators of a state on their continuum mode space (Definition \claimref{obj.hawking.continuum-mode-space}) that is invariant under the Killing flow, acting as the boost about the edge, is gauge-invariant and quasi-free, and is regular at the edge. (2) The window reading of the atom's ladders, \claimref{synthesis.premise-window-reading-of-the-atom-ladders}: the ladders $\{v_{k}, v_{k}^{*}\}$ are ladders of window modes of that continuum, the unit $J$ is matched to $I_{4}$ with positive Killing frequency of the future-directed flow going to positive weight of $K_{k}$, the state is the restriction of the generators' state, and $\omega_{k}$ is the mode's effective Killing weight. Neither hypothesis names a temperature or a period. Given both:

For every mode $k$ and every pair $a, b$ of elements of its ladder $\{v_k, v_k^{*}\}$, the correlation function $F_{a,b}(t) := \omega\bigl(a\,\alpha_t(b)\bigr)$ of the Killing flow $\alpha_t = \operatorname{Ad}(e^{Jt\omega_k K_k})$, written with the atom's complex unit $J = e_{2}e_{3}$, which commutes with the ladder (\claimref{synthesis.transverse-bivector-is-the-complex-unit-of-the-radial-atom}), an entire function of $t$ in the field $\mathrm{span}\{1, J\}$, continues in imaginary Killing time to a single-valued function on the regular Euclidean section of the Schwarzschild gravitational field on flat spacetime (Proposition \claimref{singularity.euclidean-section-period}; Definition \claimref{obj.synthesis.gtg-flat-spacetime-gauge-fields}): its two orderings are the two sides of the cut, and they meet after one period,
\[
F_{a,b}\bigl(t + J\,p\bigr) \;=\; \omega\bigl(\alpha_t(b)\,a\bigr), \qquad p = \frac{2\pi}{\kappa} .
\]
The strip's unit is $J$, acting on the ladder; the Euclidean section's Wick rotation is written with the central unit $I_{5}$ of $\Cl(2,3)$, acting on the coordinates; the two are matched through the real period $p$ and are not identified.
In words: each single-mode marginal is KMS for the Killing flow at exactly the period the Euclidean section's smoothness at its tip dictates. The regularity is local, posed at the tip of the Euclidean section (a polar chart about the tip of the Wick-rotated flat background); for a state that is KMS for the Killing flow, this is also the period at which it is regular across the horizon locus in the Painlev\'e-Gullstrand chart.

\emph{Note (status, 4 December 2026).} Up to version 4 this statement was a premise of the series. It is now derived from the two hypotheses above: under (H$_{E}$) the state of the generators' modes is the null vacuum, whose restriction to the exterior half is the continuum I-state at $\beta = 2\pi/\kappa$ for the Killing flow (Theorem \claimref{synthesis.r-on-the-eternal-hole-from-boost-stationarity-and-a-local-condition-at-the-edge}(i), (ii)); on the ladders of window modes that state satisfies the displayed relation exactly, at each mode's effective weight (Theorem \claimref{synthesis.ladder-wording-of-r-on-window-modes-of-the-continuum-i-state}(i), (ii)); the window reading carries the relation to the atom's ladders. The period is not in the hypotheses; it comes out of the Mellin symbol of the null vacuum. The derivation is a characterisation and not a derivation from a weaker input: within stationary gauge-invariant quasi-free states, on the exterior half the one-sided form of the regularity hypothesis is equivalent to the continuum form of (R), and on the whole generator it is strictly stronger (clause (iv) of the first theorem). So a thermal input is replaced by a regularity input of the same strength on the exterior. It is transport-absent: recovery of standard physics (the mechanism of Kay and Wald on the generator algebra), not evidence for the programme.

\emph{Note (continuum restatement, and the ladder wording).} Posed on the continuum of the horizon's null generators (Definition \claimref{obj.hawking.continuum-mode-space}), the content of (R) is that the state of the exterior half is the continuum I-state at $\beta = 2\pi/\kappa$ for the Killing flow, $\beta = 8\pi M$ for the eternal (Kruskal) hole. For the eternal hole this also follows from Premise \claimref{synthesis.n-plus-null-ground-state} by Theorem \claimref{synthesis.positive-null-energy-gives-r-premises}(iii), a route the derivation here does not use. The wording above, on the ladders $\{v_{k}, v_{k}^{*}\}$ with a phase-acting flow, is recovered from the continuum statement on window ladders: exactly, at the same period, at each mode's effective weight, which lies in the mode's spectral window, the ladders of disjoint windows being jointly in the Gibbs product state; the phase flow agrees with the Killing flow on the mode with an error of at most $|t|$ times the width of the window, and the relation of the true flow holds exactly for every mode whatever its width (Theorem \claimref{synthesis.ladder-wording-of-r-on-window-modes-of-the-continuum-i-state}(i) to (iii)). No element of the continuum mode space other than a scalar is multiplied by a phase under the Killing flow, so a ladder with its phase flow is a reading of the continuum and not a subsystem of it (Theorem \claimref{synthesis.no-exact-ladder-for-r-inside-the-continuum-mode-space}(i)). With the weights read as effective weights, the relation on one ladder alone holds at any period for one weight; what carries content is that the weight lies in the window, the product structure, and the bound on the flow. (N$_{+}$) itself cannot be posed on point spectrum.

\emph{Note (holes formed by collapse).} A hole formed by collapse has no bifurcation surface and its state is not stationary; (H$_{E}$) is posed there for the late-time limit state, read on the ingoing sheet through a late sphere of the future horizon, and is a premise supported by a model theorem. In the per-ray model, in which each outgoing ray carries its own field unchanged, it is proved that a gauge-invariant quasi-free state with the Hadamard form near one Cauchy surface has the continuum I-state at $2\pi/\kappa$ as its late-time limit on the exterior outgoing modes, given the gauge hypothesis named there (Theorem \claimref{synthesis.hadamard-state-gives-the-late-time-hawking-state-of-a-collapse-hole}(iii-b), a model result). Per-ray transport holds for no channel of the free Dirac field (Theorem \claimref{synthesis.scope-of-the-collapse-route-to-r-orientation-rigid-transport-and-coupled-channels}(ii)); for the field the late-time statement is a double limit, modes first scaled into the horizon crossing and then carried to late Killing time, and it is open. (The whole generator of the eternal horizon lies beyond one flat chart; see Premise (H$_{E}$), scope.)

## technical
(R) states the KMS condition on each single-mode marginal at a fixed period. It was a premise of the series up to version 4 and is now a theorem given two premises that name no temperature: that the late-time state of the horizon's modes is stationary, gauge-invariant quasi-free and regular at the edge (H$_{E}$), and the window reading of the atom's ladders. For mode $k$, with Killing flow $\alpha_t = \operatorname{Ad}(e^{Jt\omega_k K_k})$, $J = e_{2}e_{3}$ the complex unit of the atom, and $a, b \in \{v_k, v_k^{*}\}$, the entire correlation function $F_{a,b}(t) = \omega(a\,\alpha_t(b))$ is required to continue in imaginary Killing time to a single-valued function on the regular Euclidean section of the Schwarzschild field, its two orderings being the two sides of the cut, which meet after one period: $F_{a,b}(t + Jp) = \omega(\alpha_t(b)\,a)$ with $p = 2\pi/\kappa$.

The period is the one that smoothness of the Euclidean section at its tip dictates, a local condition. The condition is imposed on the single-mode marginals only.

The derivation: a stationary state of the light rays' modes that is regular at the edge is the light-ray vacuum, whose restriction to the exterior half is thermal for the Killing flow at $2\pi/\kappa$; a mode of that continuum with frequency content in a window carries the single-mode statement exactly, at the same period, at an effective weight inside the window; the window reading identifies the atom's ladders with such modes. The Killing flow acts on a window mode as the phase flow only to within the elapsed time multiplied by the window's width. The regularity premise is as strong as (R) on the exterior half (each singles out one state), so the theorem changes the form of the input, a regularity condition with no period in it, and not its strength. For a hole formed by collapse the regularity premise is supported by a theorem for the per-ray model; the corresponding statement for the field, a double limit, is open.

## lay
This statement says that each boundary mode, taken on its own, looks thermal with respect to the black hole's time flow. It used to be an assumption of the series. It is now derived from two other assumptions that do not mention temperature: that the quantum state on the horizon's light rays is unchanging and smooth where those rays cross, and a dictionary reading the series' modes as narrow-band modes of those light rays. The first of these is as strong as the old assumption, so what is gained is that the temperature comes out of a smoothness condition and is no longer put in. The temperature is fixed by the gravitational field: it is exactly the one for which the imaginary-time version of the field describes a smooth geometry, with no cone-shaped point.

## one-liner
Given the edge-regularity premise (H$_{E}$) on the late-time state of the horizon's modes and the window reading of the atom's ladders, neither naming a period: each single-mode marginal of the boundary-mode state is KMS for the Killing flow at the period $2\pi/\kappa$ dictated by regularity of the Euclidean section at its tip, at the mode's effective Killing weight.
