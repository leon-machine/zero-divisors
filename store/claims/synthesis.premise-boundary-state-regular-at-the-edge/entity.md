---
id: synthesis.premise-boundary-state-regular-at-the-edge
kind: claim
version: 1
title: '(H$_{E}$): the boundary-mode state is stationary and regular at the edge'
status: postulate
region: synthesis
subject: thermality
tags: [thermal-premises, boundary-modes, horizons, car-algebra]
proposed_by:
  kind: ai
  session: maintainer-2026-12-04
ai_involved: 'yes'
credit:
- name: Leon Butler
  role: decision (3 and 4 December 2026, that Premise (R) become a theorem with its hypotheses named)
- name: Claude Fable 5.2
  role: maintainer drafting
  source: maintainer pass of 2026-12-04
review: draft
about:
- obj.hawking.continuum-mode-space
- obj.synthesis.gtg-flat-spacetime-gauge-fields
lineage:
  motivated_by:
  - synthesis.r-on-the-eternal-hole-from-boost-stationarity-and-a-local-condition-at-the-edge
  - synthesis.hadamard-state-gives-the-late-time-hawking-state-of-a-collapse-hole
  - synthesis.scope-of-the-collapse-route-to-r-orientation-rigid-transport-and-coupled-channels
  - synthesis.n-plus-null-ground-state
  - singularity.r-regularity-fixed-locus
  - synthesis.imported-kay-wald-uniqueness-and-no-go
extraction:
  open_problem: op.r-premises-external
  maintainer_pass:
    by: maintainer-2026-12-04
    date: '2026-12-04'
    note: >-
      New postulate, registered at Leon's decision of 3 and 4 December 2026 that Premise (R) become a theorem
      with its hypotheses named. (R) is a premise about the series' own boundary-mode state, so a theorem that
      replaces it has to hold given a premise about that state; this is that premise. It collects the hypotheses
      (E0), (E1) and (E2) of the result on the eternal hole filed on 3 December, with gauge invariance and
      quasi-freeness, as one statement about the late-time state of the boundary modes: the Killing flow acts on
      the generators' carrier as the boost, the state is invariant under it, and it satisfies a local condition
      at the edge. It names no temperature and no period, and states the time orientation. It is not a weaker
      input than (R) on the exterior half: there its one-sided form is equivalent to the continuum form of (R)
      (clause (iv)(a) of that result), each singling out one state; on the whole generator it is strictly
      stronger than the thermal statement on the two halves. So a thermal input is replaced by a regularity
      input of the same strength on the exterior. For a hole formed by collapse the premise is supported, not
      implied, by the per-ray collapse result of the same date; the late-time limit at the level of the field is
      open. (E0), which the eternal result names as an argued hypothesis, is part of the premise here because
      the derivation of (R) needs it and the stored computation of it sits in a result whose past cone holds
      (N+). An assumes edge is added from singularity.r-regularity-fixed-locus version 5. The results named in
      the text are named by claimref only (a postulate has no derivation).
---

## formal
\emph{Premise (H$_{E}$), the boundary-mode state is stationary and regular at the edge.} Units $\hbar = c = 1$. Take the carrier of Theorem \claimref{synthesis.r-on-the-eternal-hole-from-boost-stationarity-and-a-local-condition-at-the-edge}: the continuum mode space $\CAR(L^{2}(\R, du)\otimes K)$ (Definition \claimref{obj.hawking.continuum-mode-space}) on the generators of a horizon of surface gravity $\kappa > 0$ with an edge, $u$ the affine parameter of a generator, increasing to the future, with $u = 0$ at the edge point, $K$ the transverse and internal labels, the unit $I_{4}$, the boost $\beta_{t}(\psi(u)) = e^{\kappa t/2}\psi(e^{\kappa t}u)$, the null vacuum $\omega_{0}$ with kernel $W_{0}(u, v) = \tfrac{I_{4}}{2\pi}(u - v + I_{4}0)^{-1}\otimes\id_{K}$, and for a state $\omega$ the kernel $W_{\omega}(u, v) = \omega(\psi^{*}(v)\psi(u))$ and the remainder $R = W_{\omega} - W_{0}$. The premise: the late-time state of the boundary modes of the hole is the restriction, to the algebra of the exterior half of the generators, of a state $\omega$ on this carrier such that
\begin{itemize}
\item[(H0)] \emph{(the Killing flow is the carrier's boost)} the Killing flow of the hole, $t$ the Killing time increasing to the future, acts on the generator field as $\beta_{t}$, mapping each generator to itself and acting trivially on $K$ (hypothesis (E0) of that theorem; computed for the eternal hole in Theorem \claimref{synthesis.positive-null-energy-gives-r-premises}(iii)(a), a clause that does not use that theorem's premise);
\item[(H1)] \emph{(the class)} $\omega$ is gauge-invariant and quasi-free;
\item[(H2)] \emph{(stationarity)} $\omega\circ\beta_{t} = \omega$ for all $t$ (hypothesis (E1));
\item[(H3)] \emph{(regularity at the edge)} $\omega$ satisfies the local condition (E2) of that theorem at the edge, in any one of its forms: (a) $R$ is square integrable on an interval containing the edge, in each $K$-component (in particular if $\omega$ is locally normal to $\omega_{0}$ there); (b) the microlocal spectrum condition of Theorem \claimref{synthesis.microlocal-condition-on-a-generator-gives-the-local-null-ground-state} on an interval containing the edge; (c) $R$ is a bounded function on a neighbourhood of $(0, 0)$, in each $K$-component; (d) $\omega$ is the restriction to the generators, through the flux trace, of a gauge-invariant quasi-free Hadamard state of the free Dirac field on a gravitational field (Definition \claimref{obj.synthesis.gtg-flat-spacetime-gauge-fields}) given on a neighbourhood of the edge points concerned, in the sense and scope of Theorem \claimref{synthesis.hadamard-scaling-limit-premise}. Under (H1) and (H2) each form forces $R = 0$ (clause (i) of the theorem), so within the class the forms are equivalent.
\end{itemize}
\emph{Time orientation.} Every form of (H3) compares $\omega$ with $\omega_{0}$, the ground state of the translations towards increasing $u$, the future direction of the generators (in form (d), the future-directed covectors of the Hadamard condition), and (H0) is posed for the future-directed Killing flow. With the opposite orientation the same premise would give the reflected symbol and the period $-2\pi/\kappa$. The orientation is the direction of time and carries no magnitude. No clause names a temperature, a period or a KMS condition.

\emph{What it gives.} Under (H$_{E}$) the state $\omega$ is the null vacuum, and the state of the boundary modes, its restriction to the exterior half, is the continuum I-state at $\beta = 2\pi/\kappa$ for the Killing flow: jointly KMS, even, and unique (clauses (i) and (ii) of Theorem \claimref{synthesis.r-on-the-eternal-hole-from-boost-stationarity-and-a-local-condition-at-the-edge}; the future half for $\beta_{t}$, the past half for $\beta_{-t}$). With the window reading of the atom's ladders (\claimref{synthesis.premise-window-reading-of-the-atom-ladders}) this gives Premise (R) in its ladder wording; (R) version 5 is derived so (\claimref{singularity.r-regularity-fixed-locus}).

\emph{Strength (stated plainly).} (H$_{E}$) is not a weaker input than (R). Within stationary gauge-invariant quasi-free states, by clause (iv) of the same theorem: on the exterior half alone the one-sided form of (H3) (the remainder square integrable on $(0, \epsilon)^{2}$ for some $\epsilon > 0$) is equivalent to the continuum form of (R), the statement that the state of the half is KMS for the future-directed boost at rapidity period $2\pi$; the equivalence holds trivially, each condition singling out one state of the class, and it is a characterisation of the type of Kay and Wald's (stored for the scalar field as Fact \claimref{synthesis.imported-kay-wald-uniqueness-and-no-go}, not used). On the whole generator (H$_{E}$) is strictly stronger than the thermal statement on the two halves: the product of the two half I-states at rapidity period $2\pi$ is stationary, gauge-invariant, quasi-free and thermal on each half, and fails (H3), its cross-edge block being zero. So (H$_{E}$) replaces a thermal input by a regularity input of the same strength on the exterior, not by a weaker one. What changes is the form of the input: it names no period, and the $2\pi$ comes out of the Mellin symbol of the null vacuum.

\emph{Scope.} (1) \emph{The eternal hole.} The carrier is that of the Killing horizon's generators, the edge is the bifurcation surface and $\kappa = 1/(4M)$; the whole generator through the edge lies beyond one flat chart, and form (d) is a conditional, no gravitational field on a neighbourhood of the bifurcation surface being stored. Stationarity is an invariance of the state that the premise asserts. (2) \emph{A hole formed by collapse.} It has no bifurcation surface and its state is not stationary; the premise is posed for the late-time limit state of the outgoing modes near the future horizon, with the carrier read on the ingoing sheet through a late sphere of the horizon, the edge the crossing, and the exterior modes those on the half outside the crossing. There (H$_{E}$) is supported, not implied: in the per-ray model, in which each outgoing ray carries its own field unchanged, a gauge-invariant quasi-free state with the Hadamard form near one Cauchy surface has as its late-time limit a state that is the exterior restriction of a state satisfying (H0) to (H3), given the gauge hypothesis named there (Theorem \claimref{synthesis.hadamard-state-gives-the-late-time-hawking-state-of-a-collapse-hole}(iii-b)); per-ray transport holds for no channel of the free Dirac field (Theorem \claimref{synthesis.scope-of-the-collapse-route-to-r-orientation-rigid-transport-and-coupled-channels}(ii)), and for the field the late-time statement is a double limit, modes first scaled into the crossing and then carried to late Killing time, uniformly in the late ingoing data, which is not proved. So for collapse holes (H$_{E}$) is a premise with a model theorem behind it, and the limit at the level of the field is open. (3) \emph{What it is not.} It is not Premise (N$_{+}$) (\claimref{synthesis.n-plus-null-ground-state}), which states the ground-state clause directly; within the stationary class the two select the same state at the edge (Theorem \claimref{synthesis.local-normality-at-the-edge-gives-the-null-ground-state}). It does not say which of the forms of (H3) the series' state satisfies, and it is not derived from a principle of the series: the result is transport-absent.

\emph{Refutation condition.} The premise is false if any of the following is established: (a) a derivation from the series' premises that the late-time state of the boundary modes is not invariant under the Killing flow, or is not gauge-invariant quasi-free; (b) a derivation that its remainder against the null vacuum at the edge is not square integrable, for instance that the state of the two halves is a product across the edge (as the half-thermal products are) or is thermal on the exterior at a temperature other than $\kappa/2\pi$; (c) for a hole formed by collapse, a proof that the late-time limit of the field's state on horizon-limit modes, from Hadamard data before the collapse, is not the exterior restriction of the null vacuum; (d) an observation of late-time radiation from a horizon whose near-horizon spectrum is not thermal at $\kappa/2\pi$.

## technical
Premise (R) says that each boundary mode of a black hole is thermal at the Hawking temperature. It is a statement about the state of the series' boundary modes, so a theorem that replaces it must rest on some other statement about that state. This entry is that statement, in a form with no temperature in it.

It says three things about the late-time state of the modes on the horizon's light rays. The black hole's time flow acts on each light ray as a dilation about the edge point (the bifurcation surface for a hole that has always existed), and the state does not change under it. The state is of the simplest kind, fixed by its two-point function. And at the edge its two-point function differs from that of the light-ray vacuum by something mild: bounded, or square integrable, or satisfying the microlocal form of the Hadamard condition, or being the restriction of a Hadamard state of the Dirac field. The stored theorem on the eternal hole then gives that the state is the light-ray vacuum, whose restriction to the outside half is thermal for the time flow at the Hawking temperature, with the sign fixed by the direction of time.

Its strength is stated plainly. Seen from the outside half alone, and within stationary states of this kind, the regularity condition and the thermal statement pick out the same single state, so the premise is as strong as (R) there; on the whole light ray it is strictly stronger, since two independent thermal halves fail it. What it changes is the form of the input: a regularity condition that names no period, from which the period comes out.

For a black hole formed by collapse there is no bifurcation surface and the state is not stationary; the premise is then about the late-time limit, read on the ingoing sheet through a late point of the horizon. A stored model theorem supports it there: if each outgoing ray carried its own field unchanged, a Hadamard state before the collapse would have this late-time limit. A real field scatters, and the corresponding statement for the field is an unproved double limit.

## lay
The series used to assume outright that a black hole's horizon modes are thermal at the Hawking temperature. This entry replaces that assumption with one that does not mention temperature: long after the hole has settled, the quantum state on the horizon's light rays stops changing in time and is smooth at the one place where those rays cross. From that, a stored theorem derives the Hawking temperature. The new assumption is not weaker than the old one: seen from outside, smoothness and thermality at that temperature pick out the same state. What is gained is that the temperature is an output of a smoothness condition, as in the standard account of black hole radiation, and no longer an input. For black holes formed by collapse the assumption is supported by a simplified model in which nothing scatters, and the full case is still open.

## one-liner
Premise (H$_{E}$): the late-time state of the boundary modes is the exterior restriction of a state on the generators' continuum that is invariant under the Killing flow acting as the boost, gauge-invariant quasi-free, and regular at the edge (bounded or square-integrable remainder against the null vacuum, the microlocal condition, or the restriction of a Hadamard Dirac state); it names no temperature and no period and states the time orientation; on the exterior half it is equivalent to the continuum form of (R) and on the whole generator strictly stronger; for collapse holes it is supported, not implied, by the per-ray collapse theorem.
