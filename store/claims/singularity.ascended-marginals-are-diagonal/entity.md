---
id: singularity.ascended-marginals-are-diagonal
kind: claim
version: 6
title: Ascended marginals are diagonal
status: proved
region: singularity
subject: descent
tags: [descent-map]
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
- name: Claude Fable 5.2
  role: 'maintainer pass, the assumes edge to (P) removed: evenness is the stated hypothesis of the lemma'
  version: 6
  source: maintainer pass 2026-12-04
review: typed
about:
- obj.singularity.grading-parity-automorphism
derivations:
- name: main
  uses:
  - singularity.descended-form-state-independent@4
  proof: proof-main.tex
checked_by:
- kind: legacy
  script: verify_T05.py
  tags:
  - num:7.10
- kind: check
  ref: check.py::check_even_units_have_zero_ladder_expectation_and_diagonal_marginals
- kind: check
  ref: check.py::check_even_state_marginals_are_descended_gibbs
- kind: check
  ref: check.py::check_parity_protection_is_special_case
locators:
  paper: T05
  number: Thm 7.10
  label: thm:even
  line: 1786
extraction:
  maintainer_pass_2026_12_04:
    by: maintainer-2026-12-04
    date: '2026-12-04'
    note: 'At Leon''s decision of 4 December 2026 (DP), (P) is a theorem at version 3 for a hole''s stationary and late-time states, with a scoped premise (synthesis.premise-univalence-outside-the-edge-premise) for the systems the edge premise does not cover. This lemma was read before its edge was changed: its statement is conditional (''let omega satisfy (P)''), its proof uses only that omega is even, and it is applied to a hole''s stationary state (singularity.rate-discharge-hypothesis-iii, which has its own edge to the theorem), to the cosmological horizon''s modes (synthesis.de-sitter-temperature-frozen-point-norm, its own edge to the scoped premise) and to the state at any time of the internal dynamics (singularity.number-diagonal-dynamics-models-scrambling-derived, which had no edge of its own and is given one to the scoped premise in this pass, so that its use of evenness stays recorded). An edge from here to the theorem would bring the edge premise and the window reading into the cone of the de Sitter results, and an edge to the scoped premise would bring that premise into the cone of every result on the hole; so the assumes edge to singularity.p-univalence@2 is removed and not replaced, the formal level says that evenness is the hypothesis and names the two entries that supply it, and the three premise() calls on (P) are removed from the check (nothing else in it changed). This departs from the two-way rule of the pass (uses at version 3, or the scoped premise) and is listed for the maintainer''s confirmation; either edge can be restored in one line. Conclusion and proof unchanged.'
  maintainer_pass_tests:
    by: maintainer-2026-10-23-tests
    date: '2026-10-23'
    note: 'Own exact check added: every even matrix unit has zero ladder expectations and diagonal marginals (N <= 4), even states'' marginals are the descended Gibbs matrices, and the model states as the parity-protection case. Version 4 -> 5.'
  env: theorem
  context_refs:
  - singularity.modular-descent
  - singularity.parity-protection
  - singularity.pinching-against-partial-trace-scope-coincidence
  typing:
    by: ai-typing-pass
    removed:
    - transport.transport-algorithm
    added:
    - singularity.p-univalence
    note: 'added the univalence premise (P) to assumes as the statement''s hypothesis; removed the mechanical
      repair edge to the transport algorithm: the section frames its results as a step of that algorithm,
      but the proof is a self-contained computation and does not use it as a premise; the pinching-scope
      proposition, the modular-descent theorem and the parity protection lemma are cited only for comparison
      or as consequences, so they were not added Levels pass: the lay now names premise (P).'
  repair:
    notes:
    - 'lay text corrected after independent review: per-mode temperature only; the common temperature
      needs (R)'
    added:
    - transport.transport-algorithm
    instantiates: 'T05 states (its algorithm table) that this section executes a step of the T1 transport
      algorithm from Step 3 on: apply the rule, compute in the completion, descend, iterate'
  merged_from:
  - id: state-selection.ascended-marginals-are-diagonal
    version: 4
    locators:
      paper: T05-state-selection
      number: Thm 3.5
      label: thm:even
      line: 193
    about:
    - obj.state-selection.grading-parity-automorphism
    uses:
    - singularity.parity-protection@2
    - state-selection.descended-form-state-independent@1
    assumes:
    - singularity.p-univalence@3
    proof_files:
    - orig-proof-main.tex (kept here as merged-state-selection.ascended-marginals-are-diagonal-orig-proof-main.tex)
    - proof-main.tex (kept here as merged-state-selection.ascended-marginals-are-diagonal-proof-main.tex)
    formal: 'Let $\omega$ satisfy (P). Then for every mode $k$,

      \[

      \omega(v_k) \;=\; \omega(v_k^{*}) \;=\; 0 ,

      \]

      so the ascended marginal $\rho_k$ is diagonal in the number basis, coincides with $E_k(\rho_k)$, and is by Theorem
      \claimref{state-selection.descended-form-state-independent} the Gibbs state of $K_k$ at a unique $\beta_k$.
      Consequently, on every single-mode marginal, partial trace and pinching coincide, which is \cite[Prop.~9.2(i)]{ButlerT5}
      with hypothesis (ii) removed; and the parity protection lemma of the finite-ledger model, \cite[Lem.~12.1]{ButlerT5},
      is the special case of this theorem for the model''s states, which are even because every configuration in their
      support has even total occupation.'
  maintainer_pass:
    by: maintainer-2026-10-22
    date: '2026-10-22'
    note: 'Merged the state-selection note''s Thm 3.5 (state-selection.ascended-marginals-are-diagonal, retired to
      tombstones.yaml) into this entity: the same theorem; the T05 statement adds the zero-weight scope (the note''s
      unique beta fails at zero weight). Kept this statement, levels and checks; the note''s entity is recorded above
      and its proof files are kept in this folder. References to the note''s id were repointed here. Extraction-only
      change, so the version and the dependants'' pins are unchanged.'
---

## formal
Let $\omega$ be an even state of the boundary modes, $\omega\circ\alpha = \omega$ (the condition that (P) states; evenness is the hypothesis of this lemma, and whatever supplies it for the state at hand is named by the result that applies the lemma: Theorem \claimref{singularity.p-univalence} for a hole's stationary and late-time states, Premise \claimref{synthesis.premise-univalence-outside-the-edge-premise} for the cosmological horizon and for a mode algebra taken alone). Then $\omega(v_k) = \omega(v_k^{*}) = 0$ at every mode, so the ascended marginal $\varrho_k$ is diagonal in the number basis, coincides with $E_k(\varrho_k)$, and is by Theorem \claimref{singularity.descended-form-state-independent} the Gibbs state of $K_k$ at a unique $\beta_k$ for $\omega_k \neq 0$ (at a zero-weight mode diagonality still holds, and the Gibbs form requires $p_k = \tfrac12$, Theorem \claimref{singularity.descended-form-state-independent}'s parenthesis). Consequently partial trace and pinching coincide on every single-mode marginal, which is Proposition \claimref{singularity.pinching-against-partial-trace-scope-coincidence}(i) with hypothesis (ii) of Theorem \claimref{singularity.modular-descent} removed; and the parity protection lemma of the finite-mode model, Lemma \claimref{singularity.parity-protection}, is the special case of this theorem for the model's states, which are even because every configuration in their support has even total occupation.

## technical
For a state $\omega$ satisfying univalence, $\omega \circ \alpha = \omega$, the odd ladder elements of each mode have vanishing expectation: $\omega(v_k) = \omega(\alpha(v_k)) = -\omega(v_k)$, so $\omega(v_k) = \omega(v_k^{*}) = 0$. These are exactly the off-diagonal entries of the single-mode marginal $\varrho_k$ in the number basis, so $\varrho_k$ is diagonal and equals $E_k(\varrho_k)$. By the state independence of the descended form it is then the Gibbs state of $K_k$ at a unique $\beta_k$ when $\omega_k \neq 0$; at a zero-weight mode diagonality still holds, but the Gibbs form requires $p_k = \tfrac12$.

Consequently partial trace and pinching coincide on every single-mode marginal of such a state, without the extra hypothesis that was needed before. The parity protection lemma of the finite-mode model is the special case of the model's states, which are even because every configuration in their support has even total occupation.

## lay
If the physical states of the boundary modes are required to be even under fermion parity (premise (P)), then each mode, looked at on its own, carries no coherence between being empty and being occupied. Its description reduces to a pair of probabilities. When the mode has nonzero weight, that pair is exactly a thermal distribution at a temperature of its own, so the thermal form of each single mode follows from parity rather than being assumed. That every mode shares the Hawking temperature needs a further premise and is not part of this result.

## one-liner
Under univalence every single-mode marginal is diagonal in the number basis, hence equal to its descent and, at nonzero weight, a Gibbs state of the boost generator at a unique $\beta_k$.
