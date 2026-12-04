---
id: singularity.p-univalence
kind: claim
version: 3
title: '(P): univalence of the stationary and late-time states of the boundary modes'
status: proved
region: singularity
subject: descent
tags: [univalence, grading-and-parity, superselection, car-algebra]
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
- name: Leon Butler
  role: 'decision of 4 December 2026 (DP): (P) to become a theorem for stationary and late-time states, assuming the edge premise and the window reading, with a scoped premise for the cases the edge premise does not cover'
  version: 3
  source: maintainer pass 2026-12-04
- name: Claude Fable 5.2
  role: 'maintainer drafting of version 3: status postulate to proved, the derivation stationary-and-late-time-states from the univalence theorem for the generator modes, its proof and check, and the scope and status notes'
  version: 3
  source: maintainer pass 2026-12-04
amendments:
- version: 3
  kind: restatement
  defect: 'the statement was held as a postulate with no derivation and with no scope (''physical states of the boundary modes are even''); for states invariant under the Killing flow and for late-time limits it follows from clauses (H0), (H2) of the edge premise and clauses (W1), (W3) of the window reading, while for a state at one time or a finite system alone it does not follow from invariance and is a normal form; the statement now names its hypotheses and its scope'
  evidence: 'check.py::check_even_state_restricted_to_window_ladders_has_no_odd_expectation'
review: typed
about:
- obj.singularity.grading-parity-automorphism
- obj.hawking.continuum-mode-space
derivations:
- name: stationary-and-late-time-states
  uses:
  - synthesis.univalence-of-killing-stationary-states-of-the-generator-modes@1
  assumes:
  - synthesis.premise-boundary-state-regular-at-the-edge@3
  - synthesis.premise-window-reading-of-the-atom-ladders@1
  proof: proof-stationary-and-late-time-states.tex
checked_by:
- kind: proof
  derivation: stationary-and-late-time-states
- kind: check
  ref: check.py::check_even_state_restricted_to_window_ladders_has_no_odd_expectation
- kind: check
  ref: check.py::check_mean_of_separated_translates_of_an_odd_element_is_small_in_every_state
- kind: check
  ref: check.py::check_grading_of_the_atom_ladder_is_conjugation_by_the_volume_element
lineage:
  motivated_by:
  - singularity.imported-univalence-superselection-rule
  - synthesis.univalence-even-extension-split
locators:
  paper: T05
  number: Premise 7.8
  label: prem:parity
  line: 1776
extraction:
  maintainer_pass_2026_12_04:
    by: maintainer-2026-12-04
    date: '2026-12-04'
    note: 'Version 2 -> 3, at Leon''s decision of 4 December 2026 (DP): status postulate to proved, with one derivation (stationary-and-late-time-states) that uses synthesis.univalence-of-killing-stationary-states-of-the-generator-modes@1 and assumes synthesis.premise-boundary-state-regular-at-the-edge@2 (only its clauses (H0), (H2) are used) and synthesis.premise-window-reading-of-the-atom-ladders@1 (only (W1), (W3)). The version 2 sentence is kept verbatim in the status note; the statement is scoped to stationary and late-time states, with the even-extension normal form for a state at one time and a finite system alone, and the scoped premise synthesis.premise-univalence-outside-the-edge-premise for the systems the edge premise does not cover (the cosmological horizon; the supplied class of a mode algebra taken alone). Proof file and check.py added. Circularity read off the graph: the past cone of the theorem used holds the four foundation postulates and none of (P), (Q), (R), (H_E) or the window reading. Direct dependants: those that use (P) on a hole''s boundary modes together with (R) version 5 move from an assumes edge at version 2 to a uses edge at version 3; the two results on the cosmological horizon and the descent-lift import move their assumes edge to the scoped premise; the result on the residue carries both; the lemma on ascended marginals, whose hypothesis is evenness of an arbitrary state, carries no edge to either (its three callers do, one of them by an edge to the scoped premise added in this pass). The title names the scope.'
  env: premise
  typing:
    by: ai-typing-pass
    note: 'Typing record of versions 1 and 2, when the entity was a postulate with no derivation and no edges; since version 3 it is proved and has one derivation (see maintainer_pass_2026_12_04).'
  merged_from:
  - id: state-selection.p-univalence
    version: 2
    locators:
      paper: T05-state-selection
      number: Premise 3.3
      label: prem:parity
      line: 183
    about:
    - obj.state-selection.grading-parity-automorphism
    lineage:
      motivated_by:
      - state-selection.imported-univalence-superselection-rule
    proof_files: []
    formal: |-
      Physical states of the ledger are even: $\omega \circ \alpha = \omega$, equivalently $\omega$ annihilates the odd sector $\Aod$.
  decision_pass:
    by: ai-decision-pass
    date: '2026-10-21'
    decision: 7
    note: 'Merged the state-selection note''s Premise 3.3 (state-selection.p-univalence, retired to tombstones.yaml)
      into this entity: the same premise word for word, the note''s "ledger" being the boundary-mode algebra.
      Kept this statement and levels; no derivations on either side. The note''s about link (its own copy
      of the grading definition) and its lineage motivated_by the note''s univalence import are recorded
      above and not carried as links, so this entity''s substantive content and version (2) are unchanged
      and the dependants'' pins @2 stay valid.'
---

## formal
\emph{Hypotheses.} (1) Clauses (H0) and (H2) of Premise (H$_{E}$), \claimref{synthesis.premise-boundary-state-regular-at-the-edge}: the late-time state of the boundary modes is the restriction, to the algebra of the exterior half of the horizon's generators, of a state on their continuum mode space (Definition \claimref{obj.hawking.continuum-mode-space}) that is invariant under the Killing flow, the flow acting as the boost about the edge; for a hole formed by collapse, in the reading of that premise's scope (2). Its clauses (H1) (gauge invariance and quasi-freeness) and (H3) (regularity at the edge) are not used. (2) Clauses (W1) and (W3) of the window reading of the atom's ladders, \claimref{synthesis.premise-window-reading-of-the-atom-ladders}: the ladders $\{v_{k}, v_{k}^{*}\}$ are read as ladders of orthonormal window modes of that continuum, and the state on their algebra is the restriction of the generators' state. Its clauses (W2) and (W4) are not used. Neither hypothesis names a temperature, a period or a parity. Given both:

The stationary and late-time states of the boundary modes are even: $\omega \circ \alpha = \omega$ for the grading $\alpha$ (Definition \claimref{obj.singularity.grading-parity-automorphism}), equivalently $\omega$ annihilates the odd sector $\Aod$. In particular every product of an odd number of ladder operators, of one mode or of several, has expectation zero.

\emph{Scope (what is derived, and what is not).} (a) \emph{Derived.} Evenness of every state of the generators' modes that is invariant under the Killing flow; of every limit point of the Killing-time means of any state; and of every late-time limit, where it exists. For every state $\omega$ and every odd element $A$ localised in $\{a \le |u| \le b\}$ the mean of $\omega(\beta_{t}(A))$ over a Killing time $T \ge \tau = \kappa^{-1}\ln(b/a)$ is at most $2\|A\|\sqrt{\tau/T}$ in modulus, with no condition on the state (Theorem \claimref{synthesis.univalence-of-killing-stationary-states-of-the-generator-modes}(ii), (iii), (iv)). (b) \emph{Not derived.} For a state at one time that is not stationary, and for a finite system of modes standing alone, evenness does not follow from invariance: on $N$ modes there is a state invariant under every permutation of the modes that gives each Majorana element the value $N^{-1/2}$ (clause (v) of that theorem). There the statement ``physical states are even'' is the \emph{even-extension normal form}: observables that commute at orthogonal localisations and are carried into one another by the dynamics are even, a state is fixed on all of them by its restriction to the even subalgebra, and evenness selects the one even state with that restriction, changing no expectation of an observable (clause (vii) of that theorem, proved for finite windows; Theorem \claimref{synthesis.univalence-even-extension-split}(i)); a result that needs it as an input takes it from clause (b) of the scoped premise named next. (c) \emph{Outside the edge premise.} For systems to which Premise (H$_{E}$) does not apply (the boundary modes of the cosmological horizon, and the supplied state class of a mode algebra taken alone) evenness is not this theorem; it is the scoped premise \claimref{synthesis.premise-univalence-outside-the-edge-premise}.

\emph{Note (status, 4 December 2026).} Up to version 2 this statement was a premise of the series, worded without scope: ``Physical states of the boundary modes are even: $\omega \circ \alpha = \omega$, equivalently $\omega$ annihilates the odd sector $\Aod$.'' It is now derived, for the stationary and late-time states, from the two hypotheses above: odd local elements of the generators' modes anticommute with their boosts after the Killing time $\tau$, so a state invariant under the Killing flow gives them zero, and the window reading carries the state to the ladders by restriction. What changed in strength: (P) no longer needs a premise of its own. Relative to Premise (H$_{E}$) taken whole, nothing is gained in what the dependants hold given: wherever the state is gauge-invariant, evenness is immediate, the gauge transformation at angle $\pi$ being $\alpha$. The gain is that (P) rests on (H0) and (H2) alone and survives any change to the class clause or to the edge condition. The derivation is the classical theorem that states invariant under an asymptotically abelian group of graded automorphisms are even, with the Killing flow as the group; it is transport-absent, recovery of standard physics and not evidence for the programme.

\emph{Note (holes formed by collapse).} Their state is not stationary. The time-mean bound of (a) holds for every state and needs no limit, given that the Killing flow acts on the carrier as the boost; on a collapse hole that holds in the scaling limit only (Premise (H$_{E}$), scope (2); Theorem \claimref{synthesis.collapse-hole-dirac-modes-near-the-horizon-are-carried-between-ingoing-sheets}(v)). That the two combine to give evenness on a collapse hole for every state, with no Hadamard condition, is argued and not proved: two steps are unchecked (that the map from exterior profiles to sheet modes is isometric, and the passage from one mode to odd polynomials).

## technical
Premise (P) said that every physical state $\omega$ of the boundary modes is even under the grading automorphism $\alpha$, that is $\omega \circ \alpha = \omega$: odd elements of the boundary-mode algebra have zero expectation value. Since version 3 it is a theorem for the states that matter most, with its scope stated.

The hypotheses are two clauses of the edge premise (the black hole's time flow acts on the modes of the horizon's light rays as a dilation about the edge point, and the late-time state does not change under it) and two clauses of the window reading (a postulate: the atom's ladders are ladders of window modes of those light rays, in the restricted state). The dilation moves any odd element localised away from the edge off itself after a finite time, and odd elements at disjoint places anticommute; so the average over time of an odd expectation tends to zero in every state, at a stated rate, and a state that is invariant, or a late-time limit, gives every odd element zero. No assumption is made about the kind of state: not that it is quasi-free, not that it is regular at the edge.

The scope is exact. On finitely many modes, invariance under the system's symmetry does not give evenness (there is an explicit invariant state that is not even), and a state at one time need not be even. There (P) is a normal form with no observable content: observables are even, a state is fixed on them by its even part, and (P) picks the even representative. For the cosmological horizon and for a mode algebra taken alone the edge premise does not apply, and evenness is a separate, scoped premise.

## lay
It used to be an assumption of the series that the physical states of the modes living on a black hole's boundary give zero average to every quantity that changes the number of fermions by an odd amount. For the states that matter most, the settled state long after the hole has formed, this is now a result and no longer an assumption. It follows from two things the series already assumes: that the far-away time acts on the horizon's modes as a stretch about one point and the settled state does not change under it, and that the modes of the series' 'atom' are read as modes on the horizon. The stretch pulls any odd quantity away from itself, and odd quantities at different places cancel in the long-time average. For a state caught at one instant, or for a small system on its own, the statement cannot be derived this way; there it is a harmless convention, because nothing that can be measured tells an even state from its non-even variants. For the horizon of an expanding universe it remains a separate assumption.

## one-liner
Theorem (a premise up to version 2): the stationary and late-time states of the boundary modes are even under the grading, $\omega \circ \alpha = \omega$, so they vanish on the odd sector; derived from clauses (H0), (H2) of the edge premise (the state is invariant under the Killing flow, acting as the boost) and clauses (W1), (W3) of the window reading, with no condition on the class of the state; for a state at one time or a finite system alone it is the even-extension normal form, and outside the edge premise's scope it is a separate scoped premise.
