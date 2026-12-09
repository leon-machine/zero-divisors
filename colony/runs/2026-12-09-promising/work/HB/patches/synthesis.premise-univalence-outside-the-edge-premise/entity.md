---
id: synthesis.premise-univalence-outside-the-edge-premise
kind: claim
version: 2
title: '(P) outside the edge premise: the cosmological window reading and stand-alone classes'
status: postulate
region: synthesis
subject: descent
tags: [univalence, grading-and-parity, superselection]
proposed_by:
  kind: ai
  session: maintainer-2026-12-04
ai_involved: 'yes'
credit:
- name: Leon Butler
  role: decision (4 December 2026, that (P) become a theorem for stationary and late-time states and that a scoped premise keep the cases the edge premise does not cover)
- name: Claude Fable 5.2
  role: maintainer drafting
  source: maintainer pass 2026-12-04
- name: Leon Butler
  role: 'decision of 9 December 2026 (D4): clause (a) reworded to the de Sitter residue (W$_{\Lambda}$), no new postulate'
  version: 2
  source: run 2026-12-09-promising
- name: Claude Fable 5.2
  role: 'drafting of version 2: clause (a) restated as the window reading (W$_{\Lambda}$) with flow invariance or a static-time mean; clause (b) unchanged'
  version: 2
  source: run 2026-12-09-promising
amendments:
- version: 2
  kind: restatement
  defect: 'clause (a) assumed evenness of the states of the cosmological horizon''s boundary modes outright, on the ground that no analogue of clauses (H0), (H2) of the edge premise was stored for that horizon; the analogue of (H0) is now a theorem and evenness on the generators follows from flow invariance or a static-time mean alone, so what clause (a) still assumes is the reading of the boundary modes on the generators, with that invariance'
  evidence: 'synthesis.edge-premise-and-univalence-on-the-de-sitter-static-patch-from-a-stationary-hadamard-state, check.py::check_static_flow_acts_on_the_horizon_generator_field_as_the_boost'
review: draft
about:
- obj.singularity.grading-parity-automorphism
- obj.synthesis.cosmological-horizon-boundary-modes
lineage:
  motivated_by:
  - singularity.p-univalence
  - synthesis.univalence-of-killing-stationary-states-of-the-generator-modes
  - synthesis.univalence-even-extension-split
  - singularity.imported-univalence-superselection-rule
  - synthesis.edge-premise-and-univalence-on-the-de-sitter-static-patch-from-a-stationary-hadamard-state
extraction:
  restatement_2026_12_09:
    date: '2026-12-09'
    note: >-
      Version 1 -> 2, at Leon's decision of 9 December 2026 (D4). Clause (a) is reworded to its residue after the
      theorem on the de Sitter static patch: the window reading (W_Lambda) of the cosmological horizon's boundary
      modes on the exterior half of the horizon's generators, together with invariance of the field's state under
      the static flow for one nonzero time, or the state of the generators being a limit point of static-time
      means. Evenness is then a consequence (clause (viii) of that theorem), so the dependants under clause (a)
      hold given nothing more than before: version 1's clause (a) follows from version 2's. Clause (b), its
      refutation condition and the list of dependants are unchanged. No new postulate is created: the reading
      is a clause of this premise. The mirror tower's modes are covered by the same reading on a Dirac field on
      the same gravitational field, which is argued in the theorem, its field not being constructed.
  maintainer_pass_2026_12_04:
    by: maintainer-2026-12-04
    date: '2026-12-04'
    note: >-
      New postulate, registered at Leon's decision of 4 December 2026 (DP). Premise (P), singularity.p-univalence,
      became a theorem at its version 3 for the stationary and late-time states of a hole's boundary modes, given
      clauses (H0), (H2) of the edge premise and clauses (W1), (W3) of the window reading. Five stored results use
      (P) on systems or states to which the edge premise does not apply, and for them the swap would have replaced one
      premise by two that do not fit (a different horizon, or no horizon). This entry states (P) for exactly those
      systems and nothing else: (a) the boundary modes of the cosmological horizon, the mirror's included, used by
      synthesis.de-sitter-temperature-frozen-point-norm, synthesis.de-sitter-temperature-mirror-and-status and
      clause (iv) of synthesis.residue-from-mode-entropy; (b) a state at one time, not assumed stationary, and the supplied state class of a mode
      algebra taken alone, used by descent-lift.imported-descent-modes-univalence-supplied-class and by
      singularity.number-diagonal-dynamics-models-scrambling-derived (which held given (P) through the lemma on ascended
      marginals until that lemma's edge was removed). It is what (P) was for them
      up to version 2, so nothing is added to what they hold given; an assumes edge runs from each of the five.
      The dependants were read before the edges were moved; the lemma singularity.ascended-marginals-are-diagonal,
      whose hypothesis is evenness of an arbitrary state, carries no edge to this entry. Clause (a) would become
      a theorem under an analogue of (H0), (H2) and of the window reading for the cosmological horizon's
      generators, none of which is stored; clause (b) is a normal form with no observable content. The results
      named in the text are named by claimref only (a postulate has no derivation). Transport-absent.
---

## formal
\emph{Premise (P), scoped to the systems the edge premise does not cover.} Let $\alpha$ be the grading of an algebra of fermion modes, $\alpha(v_{k}) = -v_{k}$, $\alpha(v_{k}^{*}) = -v_{k}^{*}$ on its ladders (Definition \claimref{obj.singularity.grading-parity-automorphism}), and call a state $\omega$ even if $\omega\circ\alpha = \omega$, equivalently if it annihilates the odd sector $\Aod$. For the stationary and late-time states of the boundary modes of a hole, evenness is a theorem given two clauses of the edge premise and two of the window reading (\claimref{singularity.p-univalence}, version 3). The premise has two clauses; under each, the physical states of the system named are even, in (a) as a consequence of the reading it states and in (b) by assumption.
\begin{itemize}
\item[(a)] \emph{(The cosmological horizon: the window reading (W$_{\Lambda}$), with flow invariance.)} Let $(\hb, \Omega)$ be the de Sitter gravitational field of Hubble rate $H$ in its dilation gauge, $N$ the horizon of a static patch, $\lambda$ the physical affine parameter of its generators with $\lambda = 0$ at the edge, $K$ the transverse and internal labels, and $\omega_{N}$ the state that the state $\omega$ of the free Dirac field induces on the continuum mode space $\CAR(L^{2}(\R, d\lambda)\otimes K)$ of the generators (Theorem \claimref{synthesis.edge-premise-and-univalence-on-the-de-sitter-static-patch-from-a-stationary-hadamard-state}(iii), (iv)). (W$_{\Lambda}$): the ladders $\{v_{j}, v_{j}^{*}\}$ of the boundary modes of the cosmological horizon of a static observer (Definition \claimref{obj.synthesis.cosmological-horizon-boundary-modes}) are read as ladders $\{a(f_{j}), a^{*}(f_{j})\}$ of orthonormal vectors $f_{j} \in L^{2}(\R_{+}, d\lambda)\otimes K$ of the exterior half of the generators, and the state on their algebra is the restriction of $\omega_{N}$; the same for the modes of the mirror tower at that horizon, read on the generator field of a Dirac field on the same gravitational field. With it: either $\omega$ is invariant under the static flow of the patch for one time $\delta \neq 0$, or $\omega_{N}$ is a limit point of static-time means. Then the state of these boundary modes is even (clause (viii) of that theorem; for the mirror tower argued there, its field not being constructed). The reading names no temperature, no period and no class of states, and fixes neither the number of modes nor their weights.
\item[(b)] \emph{(States at one time, and a mode algebra taken alone.)} A state of the boundary-mode algebra considered at one time and not assumed stationary, for instance at injection or during the internal dynamics; and the supplied class of states of the mode algebra on finitely many modes, taken without reference to a horizon's generators, as in the descent on $\nu$ modes: the supplied class is the class of even states.
\end{itemize}
The premise says nothing about any other system, and it names no temperature and no period.

\emph{Why these are not covered by the theorem.} (a) The edge premise (\claimref{synthesis.premise-boundary-state-regular-at-the-edge}) is posed for the generators of a hole's horizon with its Killing flow, and the window reading (\claimref{synthesis.premise-window-reading-of-the-atom-ladders}) for the radial atom's ladders. For the cosmological horizon the analogue of clause (H0) is a theorem with no premise (the static flow acts on the generator field as the carrier's boost with $\kappa = H$), and every state of the Dirac field that is invariant under the static flow, and every static-time mean, is even on the generators, with no condition on the class of the state (Theorem \claimref{synthesis.edge-premise-and-univalence-on-the-de-sitter-static-patch-from-a-stationary-hadamard-state}(iii), (v), by Theorem \claimref{synthesis.univalence-of-killing-stationary-states-of-the-generator-modes}(iii)). What no theorem supplies is the step from the generators to the finitely many tower copies of the completed pair, whose number and weights their definition leaves free: that step is the reading (W$_{\Lambda}$), a modelling identification of the same kind as the window reading for a hole, and it is what clause (a) assumes. Version 1 of this premise assumed the evenness itself; version 2 assumes the reading with flow invariance, from which the evenness follows. (b) On finitely many modes invariance under the system's own symmetry or flow does not give evenness: there is a state invariant under every permutation of $N$ modes that gives each Majorana element $N^{-1/2}$, and a state at one time need not be even (clause (v) of that theorem). So (b) cannot be derived from stationarity. It has no observable content: observables that commute at orthogonal localisations and are carried into one another by the dynamics are even, a state is fixed on all of them by its restriction to the even subalgebra, and (b) selects the one even state with that restriction (clause (vii) of that theorem, proved for finite windows; Theorem \claimref{synthesis.univalence-even-extension-split}(i)). It is the univalence superselection rule in the form in which the series uses it (Fact \claimref{singularity.imported-univalence-superselection-rule}), a normal form and not a claim that could be tested.

\emph{Which results use it} (each has an assumes edge to it): the temperature of the cosmological horizon's boundary modes (Theorem \claimref{synthesis.de-sitter-temperature-frozen-point-norm}) and its corollary on the mirror and on the status of that temperature (\claimref{synthesis.de-sitter-temperature-mirror-and-status}), both under clause (a); clause (iv) of the result on the residue from mode entropy (\claimref{synthesis.residue-from-mode-entropy}), under clause (a), its other clauses resting on the theorem for the hole; the import of the descent's mode results for the descent-lift note (\claimref{descent-lift.imported-descent-modes-univalence-supplied-class}), under clause (b); and the result that number-diagonal dynamics keeps every marginal (\claimref{singularity.number-diagonal-dynamics-models-scrambling-derived}), which applies the lemma below to the state at any time of the internal dynamics, under clause (b). The lemma that an even state has diagonal ascended marginals (\claimref{singularity.ascended-marginals-are-diagonal}) takes evenness as the hypothesis of its statement and rests on neither this premise nor the theorem; each result that applies it says which of the two supplies the evenness.

\emph{Refutation condition.} Clause (a) is to be withdrawn if a result of the series needs, of the cosmological horizon's boundary modes, something no family of orthonormal modes of the exterior half-generators can carry in a restricted state (a nonzero expectation on an odd element in a state invariant under the static flow, or the static flow acting on a ladder by an exact phase for all times), or if a derivation from the series' premises shows the state of the field at that horizon to be neither invariant under the static flow nor a static-time mean; it is retired, not refuted, if a window reading for the cosmological horizon is adopted as a premise in its own right. Clause (b) is to be withdrawn if a result of the series needs, of a state of the supplied class, a nonzero odd expectation, or needs an observable that is not even; no observation can refute it otherwise.

## technical
The univalence premise (P) said that physical states of the boundary modes are even under the grading: odd quantities have zero expectation. On 4 December 2026 it became a theorem for the settled, late-time state of a black hole's boundary modes, given that the hole's time flow acts on the horizon's light-ray modes as a dilation that leaves the state unchanged, and given the reading of the atom's ladders as modes on those light rays. Some stored results use (P) where those hypotheses are not available, and this entry is the premise for them.

There are two such cases. The first is the cosmological horizon. Since 9 December 2026 the horizon side is a theorem: on the de Sitter field the static observer's time acts on the horizon's light-ray modes as a dilation, and every state unchanged by it, and every long-time average, is even on those modes. What is still assumed is the reading (W$_{\Lambda}$): that the finitely many boundary modes the series attaches to this horizon (the mirror tower's included) are modes on the exterior half of those light rays, in the restricted state, with the state unchanged by the static flow or a time average. Evenness of the boundary modes then follows. The second is a state considered at one time and not assumed settled, or a finite algebra of modes taken on its own, as in the descent on a few modes. There evenness cannot follow from invariance, since explicit invariant states that are not even exist; but it also costs nothing, because observables are even and a state is fixed on them by its even part. In that case the premise is the choice of the even representative, the usual form of the univalence superselection rule.

Three results on the cosmological horizon, one import for the descent-lift note and one result on the internal dynamics of the boundary modes assume it. It adds nothing to what they held given before: it is (P) as it was, restricted to the systems they concern.

## lay
The series used to assume, for every system it considered, that physical states give zero average to quantities that change the number of fermions by an odd amount. For the settled state of a black hole's boundary this has become a result. This entry keeps the assumption for the two situations the new result does not reach. One is the horizon of an expanding universe. There the argument for black holes now applies to the light rays of the horizon, and what is still assumed is smaller than before: that the handful of abstract modes the series attaches to this horizon are modes on those light rays, in a state that does not change under the observer's time or is a long-time average. The other is a small collection of modes considered on its own at a single moment, where the assumption is a harmless convention: nothing that can be measured distinguishes an even state from its non-even variants, so one may as well pick the even one. A few results about the temperature of the cosmological horizon rest on it.

## one-liner
Premise: physical states are even under the grading, $\omega\circ\alpha = \omega$, for the two systems the theorem (P) version 3 does not cover: the boundary modes of the cosmological horizon (mirror included), where since version 2 the premise is the window reading (W$_{\Lambda}$) of those modes on the exterior half of the horizon's generators with invariance of the state under the static flow or a static-time mean, evenness then following from the theorem on the de Sitter static patch, and states at one time and the supplied state class of a finite mode algebra taken alone, where evenness is the even-extension normal form with no observable content; assumed by the de Sitter temperature results, the descent-lift import and the result on number-diagonal dynamics.
