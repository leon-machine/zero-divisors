---
id: synthesis.r-on-the-eternal-hole-from-boost-stationarity-and-a-local-condition-at-the-edge
kind: claim
version: 1
title: '(R) on the eternal hole from boost stationarity and a local condition at the edge'
status: proved
region: synthesis
subject: thermality
tags: [thermal-premises, hawking-temperature, horizons, needs-continuum]
proposed_by:
  kind: ai
  session: 2026-12-03-r-theorem
ai_involved: 'yes'
credit:
- name: Leon Butler
  role: direction (the request that Premise (R) be derived as a theorem from premises that carry no temperature, not necessarily from the transport, and the instruction to assemble the eternal case from the stored results and to say whether its premises are thermal in disguise)
- name: Claude Fable 5.2
  role: proposal, proof and drafting
  source: run 2026-12-03-r-theorem
review: draft
about:
- obj.hawking.continuum-mode-space
- obj.synthesis.gtg-flat-spacetime-gauge-fields
derivations:
- name: main
  uses:
  - synthesis.stationary-generator-states-and-the-edge-scaling@2
  - synthesis.local-normality-at-the-edge-gives-the-null-ground-state@4
  - synthesis.microlocal-condition-on-a-generator-gives-the-local-null-ground-state@6
  - synthesis.hadamard-scaling-limit-premise@8
  - synthesis.null-vacuum-on-a-horizon-generator@1
  - synthesis.ladder-wording-of-r-on-window-modes-of-the-continuum-i-state@1
  - singularity.euclidean-section-period@6
  proof: proof-main.tex
checked_by:
- kind: proof
  derivation: main
- kind: check
  ref: check.py::check_boost_dilates_the_generators_and_weight_one_half_keeps_the_anticommutator
- kind: check
  ref: check.py::check_homogeneous_remainder_bounded_at_the_edge_vanishes
- kind: check
  ref: check.py::check_surface_gravity_and_killing_period
- kind: check
  ref: check.py::check_exterior_half_carries_the_ladder_wording_at_rapidity_period_two_pi
lineage:
  motivated_by:
  - singularity.r-regularity-fixed-locus
  - synthesis.positive-null-energy-gives-r-premises
  - synthesis.stationary-horizon-state-is-its-own-edge-scaling-limit
  - synthesis.imported-kay-wald-uniqueness-and-no-go
extraction:
  open_problem: op.r-premises-external
  note: >-
    Filed against op.r-premises-external, for the request of 3 December 2026 that Premise (R) be derived as
    a theorem from premises that carry no temperature and no period, standard physics being acceptable as
    premise. This entity is an assembly: every step is a clause of a stored result, and no new mathematics
    is claimed. What the store already said: that within stationary gauge-invariant quasi-free states the
    premise (N+) is equivalent to a temperature-free local condition at the edge (the edge-scaling,
    local-normality and microlocal results), and that under (N+) the continuum restatement of (R) follows
    (synthesis.positive-null-energy-gives-r-premises, which assumes (N+)). What the assembly adds: the chain
    is run from the local condition to (R) without passing through the premise, on results whose past cones
    hold no postulate (the null-vacuum and edge-scaling results split out on 7 November for this purpose);
    the bulk form (E2d), by the theorem (HS), which was proved after those results were written; the ladder
    wording, by the window theorem filed alongside; and the statement of what is and is not a renaming.
    Past cone: no postulate; neither (R) nor (N+) is in it; both are named in lineage only, and
    synthesis.positive-null-energy-gives-r-premises and
    synthesis.stationary-horizon-state-is-its-own-edge-scaling-limit, whose cones hold (N+), are not used
    (the identification of the Killing flow with the boost of the carrier, which those results compute, is
    therefore placed in hypothesis (E1) and discussed in the Reading as argued). Kill conditions registered
    before assembling: (D-own-2) a step has (R), (N+), a KMS condition or a period in its past cone: did not
    fire. (D3, registered by the run) within stationary gauge-invariant quasi-free states the premise is
    equivalent to (R): did not fire on the algebra of the whole generators (clause (iv), the stored product
    state at c = 1), and holds trivially on the algebra of one half, where (R) on the continuum is already
    the whole state. Decisions for the maintainer: (1) whether, for the eternal hole, the dependants of (R)
    are to be repinned on this theorem, with (E1), (E2) and the window reading as their named hypotheses,
    (R) keeping postulate status for holes formed by collapse unless the results filed alongside cover them;
    (2) whether "gauge-invariant quasi-free" is to be kept as a hypothesis or adopted (it is a hypothesis of
    (N+) already); (3) whether (E2d) is to be restated once a gravitational field covering the bifurcation
    surface (a Kruskal gauge) is stored: at present the chart containing the edge is taken from the
    literature; (4) the existence of a state satisfying (E1) and (E2d) for the Dirac field on the eternal
    hole (the Hartle-Hawking state) is literature and is not used: the theorem is a uniqueness statement,
    and on the generator algebra the null vacuum satisfies (E1) and (E2a) to (E2c). Literature, prior art
    and not premises, cited from memory unless stored: Kay and Wald 1991 (stored as an imported Fact, for
    the scalar field, not used here); Haag, Narnhofer and Stein 1984 (stored as an imported Fact, not used);
    Hartle and Hawking 1976; Israel 1976; Kruskal 1960; for the Dirac field on a bifurcate Killing horizon,
    Sanders, "On the construction of Hartle-Hawking-Israel states across a static bifurcate Killing
    horizon" (2015), from memory and not read. Ledger: transport-absent; the result is recovery of the
    Kay-Wald mechanism on the generator algebra and is not evidence for the programme.
---

## formal
Units $\hbar = c = 1$. Take the continuum mode space $\CAR(L^{2}(\R, du)\otimes K)$ of Definition \claimref{obj.hawking.continuum-mode-space} on the generators of a horizon with an edge: $u \in \R$ the affine parameter of a generator with $u = 0$ at its edge point, $K$ the transverse and internal labels, $\{\psi(u), \psi^{*}(v)\} = \delta(u - v)\otimes\id_{K}$, the unit $I_{4}$, and the boost $\beta_{t}(\psi(u)) = e^{\kappa t/2}\psi(e^{\kappa t}u)$ with $\kappa > 0$ (Theorem \claimref{synthesis.stationary-generator-states-and-the-edge-scaling}). For the eternal hole of mass $M$ (the Schwarzschild gravitational field with its extension through the bifurcation surface) the generators are those of the Killing horizon, the edge is the bifurcation surface, $\beta_{t}$ is the action of the Killing flow with $t$ the Killing time, and $\kappa = 1/(4M)$. Let $\omega$ be a gauge-invariant quasi-free state on this algebra, $W_{\omega}(u, v) = \omega(\psi^{*}(v)\psi(u))$, $\omega_{0}$ the null vacuum, $W_{0}(u, v) = \tfrac{I_{4}}{2\pi}(u - v + I_{4}0)^{-1}\otimes\id_{K}$, and $R = W_{\omega} - W_{0}$. Hypotheses, none of which names a temperature, a period or a KMS condition:
\begin{itemize}
\item[(E1)] \emph{(boost stationarity)} $\omega\circ\beta_{t} = \omega$ for all $t$;
\item[(E2)] \emph{(a local condition at the edge)} one of: (a) the local Hilbert-Schmidt condition on an interval containing the edge: $R$ is square integrable there, in each $K$-component (in particular if $\omega$ is locally normal to $\omega_{0}$ there); (b) the microlocal spectrum condition of Theorem \claimref{synthesis.microlocal-condition-on-a-generator-gives-the-local-null-ground-state} on an interval containing the edge; (c) $R$ is a bounded function on a neighbourhood of $(0, 0)$, in each $K$-component; (d) $\omega$ is the restriction to the generators, through the flux trace, of a gauge-invariant quasi-free Hadamard state of the free Dirac field (of any mass) on a gravitational field whose derived metric is smooth and globally hyperbolic on a region containing the edge points concerned, in the sense and scope of Theorem \claimref{synthesis.hadamard-scaling-limit-premise}.
\end{itemize}
Then:
\begin{enumerate}
\item[(i)] \emph{(The state; proved, an assembly of stored clauses.)} $\omega = \omega_{0}$: under (E1) the remainder $R$ is homogeneous of degree $-1$, and each form of (E2) forces a homogeneous remainder to vanish. In case (d) the conclusion holds in the $K$-components of transverse profiles supported in the piece of the horizon that the region covers.
\item[(ii)] \emph{(The continuum statement of (R); proved.)} The restriction of $\omega$ to the algebra $\CAR(L^{2}(\R_{+}, du)\otimes K)$ of the future half of the generators is the continuum I-state at $\beta = 2\pi/\kappa$ for the boost: jointly KMS, even, and the unique KMS state at that $\beta$, with Fermi symbol $(1 + e^{-2\pi w})^{-1}$ on $u^{-1/2 + I_{4}w}$ (Theorem \claimref{synthesis.null-vacuum-on-a-horizon-generator}(iii)); likewise on the past half for $\beta_{-t}$. For the eternal hole the period is $8\pi M$ of Killing time, which is also the period at which the Euclidean section is regular at its tip (Proposition \claimref{singularity.euclidean-section-period}); the sign of the period is positive.
\item[(iii)] \emph{(The ladder wording of (R); proved.)} On every family of window modes of the future half (unit vectors with pairwise disjoint spectral supports for the boost generator) the restriction of $\omega$ is the Gibbs product state at $\beta = 2\pi/\kappa$ of a phase flow whose weights lie in the windows: on each such ladder $\{v, v^{*}\}$ the gluing relation of Premise (R), $F_{a,b}(t + I_{4}p) = \omega(\alpha_{t}(b)a)$ with $p = 2\pi/\kappa$, holds exactly, the phase flow agreeing with the Killing flow on the mode to within $|t|$ times the window's width (Theorem \claimref{synthesis.ladder-wording-of-r-on-window-modes-of-the-continuum-i-state}(i) to (iii)).
\item[(iv)] \emph{(Not a renaming of (R); proved, stored.)} On the algebra of the whole generators, (E1) with (E2) is strictly stronger than the conclusion (ii): the product $\omega_{1}^{\times}$ of the two half I-states at rapidity period $2\pi$ is stationary, gauge-invariant and quasi-free, satisfies (ii) on both halves, and fails every form of (E2), its cross-edge block being zero where that of $\omega_{0}$ is $\tfrac{I_{4}}{2\pi}(u - v)^{-1}$. The half-thermal products at any other period satisfy (E1) and fail (E2) and (ii). On the algebra of the future half alone, (ii) is the whole state. So the hypotheses do not restate the conclusion: they are a condition across the edge, which the modes of one half do not see.
\end{enumerate}
\emph{Reading (argued).} This is the mechanism of Kay and Wald on the generator algebra, for the Dirac field: a stationary state regular across the bifurcation surface is unique and thermal on each side at $\kappa/2\pi$. The period is produced by the dilation structure of the null vacuum and is not in the hypotheses; in that sense (R) is, for the eternal hole, a theorem given (E1) and (E2). What the hypotheses cost: (E1) is an invariance of the state, which a hole formed by collapse does not have; (E2) is posed at the bifurcation surface, which a hole formed by collapse does not have either, and which lies off the charts of the store's Schwarzschild fields (the Painlev\'e-Gullstrand and static gauges). In form (d) it is the Hadamard condition on a neighbourhood of the bifurcation surface, which is the hypothesis of Kay and Wald; the store has no gravitational field covering that surface, so (d) is stated in the scope of Theorem \claimref{synthesis.hadamard-scaling-limit-premise} on a chart containing the edge points, whose existence (the Kruskal extension) is taken from the literature. That the Killing flow of the eternal hole acts on the generator field as $\beta_{t}$, with the affine parameter $u = e^{\kappa s}/\kappa$ in Killing time $s$, is computed in Theorem \claimref{synthesis.positive-null-energy-gives-r-premises}(iii)(a) (a clause that does not use that theorem's premise); here it is part of the setting, and (E1) is posed for $\beta_{t}$. Gauge invariance and quasi-freeness are hypotheses. One orientation is in the hypotheses: every form of (E2) compares $\omega$ with $\omega_{0}$, the ground state of the affine translations towards increasing $u$, the future direction of the generators (in form (d), the future-directed covectors of the Hadamard condition); with the opposite orientation the same argument gives the reflected symbol and the period $-2\pi/\kappa$. It is the time orientation and carries no magnitude. The result is transport-absent: it uses nothing of the transport, the completion or the conformal spinors, and it is recovery of standard physics, not evidence for the programme; its use is that, for the eternal hole, the results that rest on (R) can rest instead on (E1) and (E2), which carry no temperature.

\emph{Beyond one flat chart.} The bifurcation surface, the whole generator through it and the extension of the Schwarzschild field are global and are not carried by a single gravitational field $(\hb, \Omega)$ on flat spacetime in the store; the statements (i) to (iv) are on the algebra of the generators, in any regular parameter through the edge point for (E2a) to (E2c).

## technical
For a black hole that has always existed, the horizon has a bifurcation surface, and the black hole's time flow acts on each light ray of the horizon as a dilation about the point where the ray crosses that surface. A state invariant under the flow has a two-point function that is scale invariant about that point. The vacuum of the light ray has the same scale invariance, so the difference of the two is scale invariant of degree minus one, and any mild regularity of the difference at the bifurcation point (boundedness, square integrability, the microlocal form of the Hadamard condition, or being the restriction of a Hadamard state of the Dirac field) forces it to vanish. The state on the horizon's light rays is then the light-ray vacuum, and the stored computation gives the rest: restricted to the part of each ray outside the bifurcation surface, the vacuum is thermal for the dilation at rapidity period $2\pi$, that is at the Hawking temperature, with the sign fixed.

All of this was in the store in pieces, most of it stated on the way to the premise (N$_{+}$). This entry runs the chain from the regularity condition to the thermal statement without the premise, adds the form of the condition that is the ordinary Hadamard condition (by the stored scaling-limit theorem), and adds the mode-by-mode wording of (R) by the window theorem. It also records that the hypotheses are not the conclusion in disguise: the product of two independent thermal half-states at the Hawking temperature is stationary and thermal on each side, and fails the regularity condition at the bifurcation surface.

The hypotheses are those of Kay and Wald's theorem. They hold only for the eternal hole.

## lay
For a black hole that has existed forever, the statement that it has the Hawking temperature can be proved rather than assumed: if the quantum state near the horizon does not change in time and is smooth at the one place where the horizon's light rays cross, it must be the vacuum of those light rays, and that vacuum looks thermal at exactly the Hawking temperature to anyone staying outside. Smoothness and time-independence say nothing about temperature; the temperature comes out. This is a known result of standard physics, assembled here from pieces the collection already had. It does not cover black holes formed by collapse.

## one-liner
For the eternal hole, a boost-stationary gauge-invariant quasi-free state of the generators' modes that is regular at the edge (bounded, square-integrable or Hadamard remainder) is the null vacuum, so (R) holds at $2\pi/\kappa$, on the continuum and on window ladders.
