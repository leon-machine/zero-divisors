---
id: synthesis.r-on-the-eternal-hole-from-boost-stationarity-and-a-local-condition-at-the-edge
kind: claim
version: 2
title: 'Continuum form of (R) on the eternal hole from boost stationarity and an edge condition'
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
- name: Claude Fable 5.2
  role: 'restatement of the carrier unit under hypothesis (d) with a massive field: the restriction of right multiplication by I sigma_3, not left I_4; a check added; no clause changed'
  version: 2
  source: run 2026-12-09-promising
amendments:
- version: 2
  kind: restatement
  defect: 'the carrier was given the unit I_4 while hypothesis (d) feeds it the flux-trace restriction of a gauge-invariant quasi-free Hadamard state of the Dirac field of any mass; for m_0 > 0 the field unit is right multiplication by I sigma_3 and left I_4 is minus it on one chirality half of the classes and plus it on the other, so gauge invariance for I_4 is not what the restricted state has'
  evidence: 'check.py::check_carrier_unit_of_a_massive_field_is_the_right_unit'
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
  - synthesis.hadamard-scaling-limit-premise@9
  - synthesis.null-vacuum-on-a-horizon-generator@1
  - synthesis.ladder-wording-of-r-on-window-modes-of-the-continuum-i-state@1
  - singularity.euclidean-section-period@6
  proof: proof-main.tex
checked_by:
- kind: check
  ref: check.py::check_carrier_unit_of_a_massive_field_is_the_right_unit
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
- kind: check
  ref: check.py::check_homogeneous_kernels_on_a_quadrant_have_equal_dyadic_shells
lineage:
  motivated_by:
  - singularity.r-regularity-fixed-locus
  - synthesis.positive-null-energy-gives-r-premises
  - synthesis.stationary-horizon-state-is-its-own-edge-scaling-limit
  - synthesis.imported-kay-wald-uniqueness-and-no-go
extraction:
  unit_audit_2026_12_09:
    by: run 2026-12-09-promising
    date: '2026-12-09'
    note: 'Version 1 -> 2 (op.massive-dirac-unit-audit, kind (a)). One parenthesis in the formal statement and one paragraph at the head of the proof say which unit the carrier has when its modes are the restriction of a massive Dirac field (hypothesis (d)): the restriction of right multiplication by I sigma_3. Clauses (i) to (iv) use only a unit of square -1 commuting with the translations, the boost and the operators on K, so every clause and number is unchanged.'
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
    Past cone: no thermal postulate; neither (R) nor (N+) is in it; forms (E2a) to (E2c) have no postulate
    in their cone; form (E2d) inherits the four foundational premises and the imported Facts of Theorem
    (HS), among them the imported Kay-Wald Fact, which no step of the proof cites. (R) and (N+) are named
    in lineage only, and
    synthesis.positive-null-energy-gives-r-premises and
    synthesis.stationary-horizon-state-is-its-own-edge-scaling-limit, whose cones hold (N+), are not used
    (the identification of the Killing flow with the boost of the carrier, which those results compute, is
    therefore the named hypothesis (E0) of the statement). Kill conditions registered
    before assembling: (D-own-2) a step has (R), (N+), a KMS condition or a period in its past cone: did not
    fire. (D3) within stationary gauge-invariant quasi-free states the premise is
    equivalent to (R): did not fire on the algebra of the whole generators (clause (iv)(b), the stored
    product state at c = 1); fired on the exterior half, where the equivalence holds trivially, each side
    singling out one state of the class (clause (iv)(a)). This entry is the home of that analysis; the
    one-sided condition and its dyadic-shell proof were written for the result on ladders filed alongside
    and moved here. Decisions for the maintainer: (1) whether, for the eternal hole, the dependants of (R)
    are to be repinned on this theorem, with (E0), (E1), (E2) and the window reading of the atom's ladders
    as their named hypotheses,
    (R) keeping postulate status for holes formed by collapse unless the results filed alongside cover them;
    (2) whether "gauge-invariant quasi-free" is to be kept as a hypothesis or adopted (it is a hypothesis of
    (N+) already); (3) form (E2d) is worded locally: it needs a gravitational field on a neighbourhood of an edge
    point only, and no such field is stored; whether one field covers the whole bifurcation surface (a
    Kruskal gauge) in Gauge Theory Gravity is in doubt (Lasenby, Doran and Gull 1998 argue, from memory and
    not read, that the full Kruskal extension is not a global solution there), so only the local wording is
    used and the question is flagged; (5) whether the clause of
    synthesis.positive-null-energy-gives-r-premises that computes (E0) is to be split out premise-free so
    that (E0) can be pinned; (4) the existence of a state satisfying (E1) and (E2d) for the Dirac field on the eternal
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
Units $\hbar = c = 1$. Take the continuum mode space $\CAR(L^{2}(\R, du)\otimes K)$ of Definition \claimref{obj.hawking.continuum-mode-space} on the generators of a horizon with an edge: $u \in \R$ the affine parameter of a generator with $u = 0$ at its edge point, $K$ the transverse and internal labels, $\{\psi(u), \psi^{*}(v)\} = \delta(u - v)\otimes\id_{K}$, the unit $I_{4}$ (the unit of the abstract carrier; where the carrier's modes are the flux-trace restriction of a Dirac field of mass $m_{0} > 0$, as in (d) below, the carrier's unit is the restriction of that field's unit, right multiplication by $I\sigma_{3} = \gamma_{2}\gamma_{1}$ on the even-form field (conventions, the massive Dirac field in the even form): it acts on the classes modulo the kernel of the null tangent and commutes with the translations along the generators, with the boost and with every left multiplication, gauge invariance of $\omega$ is meant for it, and $I_{4}$ in the kernels below is read as it. On those classes left multiplication by $I_{4}$ is minus the right unit on one chirality half and plus it on the other, so a state is gauge-invariant for both readings exactly when its symbol commutes with the chirality $\Gamma$, that is, does not correlate the two halves (\claimref{synthesis.two-units-on-the-range-of-a-null-projector-and-the-null-vacuum-they-share}(v)); at $m_{0} = 0$ either unit may be chosen as the carrier's, for $m_{0} > 0$ only the right unit), and the boost $\beta_{t}(\psi(u)) = e^{\kappa t/2}\psi(e^{\kappa t}u)$ with $\kappa > 0$ (Theorem \claimref{synthesis.stationary-generator-states-and-the-edge-scaling}). For the eternal hole of mass $M$ (the Schwarzschild gravitational field with its extension through the bifurcation surface) the generators are those of the Killing horizon, the edge is the bifurcation surface and $\kappa = 1/(4M)$. Let $\omega$ be a gauge-invariant quasi-free state on this algebra, $W_{\omega}(u, v) = \omega(\psi^{*}(v)\psi(u))$, $\omega_{0}$ the null vacuum, $W_{0}(u, v) = \tfrac{I_{4}}{2\pi}(u - v + I_{4}0)^{-1}\otimes\id_{K}$, and $R = W_{\omega} - W_{0}$. Hypotheses, none of which names a temperature, a period or a KMS condition:
\begin{itemize}
\item[(E0)] \emph{(the Killing flow is the carrier's boost; a hypothesis, argued and not proved here)} the Killing flow of the eternal hole, $t$ the Killing time, acts on the generator field as $\beta_{t}$, mapping each generator to itself and acting trivially on $K$ (computed in Theorem \claimref{synthesis.positive-null-energy-gives-r-premises}(iii)(a), a clause that does not use that theorem's premise; not pinned here, because that theorem's past cone holds (N$_{+}$)). Clauses (i) to (iv) are statements about the carrier and $\beta_{t}$ and do not use (E0); it is what makes them statements about the eternal hole;
\item[(E1)] \emph{(boost stationarity)} $\omega\circ\beta_{t} = \omega$ for all $t$;
\item[(E2)] \emph{(a local condition at the edge)} one of: (a) the local Hilbert-Schmidt condition on an interval containing the edge: $R$ is square integrable there, in each $K$-component (in particular if $\omega$ is locally normal to $\omega_{0}$ there); (b) the microlocal spectrum condition of Theorem \claimref{synthesis.microlocal-condition-on-a-generator-gives-the-local-null-ground-state} on an interval containing the edge; (c) $R$ is a bounded function on a neighbourhood of $(0, 0)$, in each $K$-component; (d) $\omega$ is the restriction to the generators, through the flux trace, of a gauge-invariant quasi-free Hadamard state of the free Dirac field (of any mass) on a gravitational field, given on a neighbourhood of the edge points concerned, whose derived metric is smooth and globally hyperbolic there, in the sense and scope of Theorem \claimref{synthesis.hadamard-scaling-limit-premise} (only a neighbourhood of an edge point is needed; no such field for the Schwarzschild solution is stored).
\end{itemize}
Then:
\begin{enumerate}
\item[(i)] \emph{(The state; proved, an assembly of stored clauses.)} $\omega = \omega_{0}$: under (E1) the remainder $R$ is homogeneous of degree $-1$, and each form of (E2) forces a homogeneous remainder to vanish. In case (d) the conclusion holds in the $K$-components of transverse profiles supported in the piece of the horizon that the region covers.
\item[(ii)] \emph{(The continuum form of (R); proved.)} The restriction of $\omega$ to the algebra $\CAR(L^{2}(\R_{+}, du)\otimes K)$ of the future half of the generators is the continuum I-state at $\beta = 2\pi/\kappa$ for the boost: jointly KMS, even, and the unique KMS state at that $\beta$, with Fermi symbol $(1 + e^{-2\pi w})^{-1}$ on $u^{-1/2 + I_{4}w}$ (Theorem \claimref{synthesis.null-vacuum-on-a-horizon-generator}(iii)); likewise on the past half for $\beta_{-t}$. For the eternal hole the period is $8\pi M$ of Killing time, which is also the period at which the Euclidean section is regular at its tip (Proposition \claimref{singularity.euclidean-section-period}); the sign of the period is positive.
\item[(iii)] \emph{(The window-ladder wording; proved.)} On every family of window modes of the future half (unit vectors with pairwise disjoint spectral supports for the boost generator) the restriction of $\omega$ is the Gibbs product state at $\beta = 2\pi/\kappa$ of a phase flow whose weights lie in the windows: on each such ladder $\{v, v^{*}\}$ the gluing relation of Premise (R), $F_{a,b}(t + I_{4}p) = \omega(\alpha_{t}(b)a)$ with $p = 2\pi/\kappa$, holds exactly, the phase flow agreeing with the Killing flow on the mode to within $|t|$ times the window's width (Theorem \claimref{synthesis.ladder-wording-of-r-on-window-modes-of-the-continuum-i-state}(i) to (iii)). The weights are the effective weights of that theorem, defined from the occupations, and the ladders are window ladders of the continuum, with unit $I_{4}$; they are not the ladders of the radial atom, with unit $J = e_{2}e_{3}$, on which Premise (R) is worded, and the identification of the two (the window reading of the atom's ladders) is not supplied by this result.
\item[(iv)] \emph{(What is and is not equivalent; proved.)} Within stationary gauge-invariant quasi-free states, with $K$ one-dimensional or symbols acting as the identity on $K$, consider: (E), on the whole generator, the local Hilbert-Schmidt condition on an interval containing the edge (form (E2a)); (E$_{+}$), on the half-generator algebra $\CAR(L^{2}(\R_{+}, du))$, that $W_{\omega} - W_{0}$ be square integrable on $(0, \epsilon)^{2}$ for some $\epsilon > 0$; (R$_{c}$), on the half-generator algebra, that the state be KMS for the future-directed boost at rapidity period $2\pi$, the continuum form of (R). Then: (a) on the half-generator algebra, (E$_{+}$), (R$_{c}$), ``the state is the restriction of $\omega_{0}$'' and ``the state is the restriction of a state on the whole generator satisfying (E)'' are equivalent; the equivalence holds trivially, by uniqueness on both sides: each condition singles out one state within the class. (b) On the whole generator (E) implies (R$_{c}$) on both halves and the converse fails: the product $\omega_{1}^{\times}$ of the two half I-states at rapidity period $2\pi$ is stationary, gauge-invariant and quasi-free, satisfies (R$_{c}$) on both halves and not (E), its cross-edge block being zero where that of $\omega_{0}$ is $\tfrac{I_{4}}{2\pi}(u - v)^{-1}$; the half-thermal products at any other period satisfy (E1) and fail (E) and (R$_{c}$). In sum: on the whole generator (E1) with (E2) is strictly stronger than the thermal statement on the two halves (the excess is the cross-edge block, witness $\omega_{1}^{\times}$); on the exterior half its content, posed one-sidedly as (E$_{+}$), is equivalent to the continuum form of (R). The theorem is a uniqueness (characterisation) statement: the hypothesis names no period, and the $2\pi$ comes from the Mellin symbol of the null vacuum.
\end{enumerate}
\emph{Reading (argued).} This is the mechanism of Kay and Wald on the generator algebra, for the Dirac field: a stationary state regular across the bifurcation surface is unique and thermal on each side at $\kappa/2\pi$. The period is produced by the dilation structure of the null vacuum and is not in the hypotheses; in that sense the continuum form of (R) is, for the eternal hole, a theorem given (E0), (E1) and (E2), and by (iv) it is a characterisation: seen from the exterior half the hypothesis is not weaker than the conclusion. What the hypotheses cost: (E1) is an invariance of the state, which a hole formed by collapse does not have; (E2) is posed at the bifurcation surface, which a hole formed by collapse does not have either, and which lies off the charts of the store's Schwarzschild fields (the Painlev\'e-Gullstrand and static gauges). In form (d) it is the Hadamard condition on a neighbourhood of the bifurcation surface, which is the hypothesis of Kay and Wald; the store has no gravitational field on a neighbourhood of that surface, so (d) is a conditional, stated locally in the scope of Theorem \claimref{synthesis.hadamard-scaling-limit-premise}; that one field covers the whole bifurcation surface is not needed and not asserted. (E0), with the affine parameter $u = e^{\kappa s}/\kappa$ in Killing time $s$, is the stored computation named there; (E1) is posed for $\beta_{t}$. Gauge invariance and quasi-freeness are hypotheses. One orientation is in the hypotheses: every form of (E2) compares $\omega$ with $\omega_{0}$, the ground state of the affine translations towards increasing $u$, the future direction of the generators (in form (d), the future-directed covectors of the Hadamard condition); with the opposite orientation the same argument gives the reflected symbol and the period $-2\pi/\kappa$. It is the time orientation and carries no magnitude. The result is transport-absent: it uses nothing of the transport, the completion or the conformal spinors, and it is recovery of standard physics, not evidence for the programme; its use is that, for the eternal hole, the results that rest on (R) can rest instead on (E0), (E1), (E2) and the window reading of the atom's ladders, none of which names a temperature. A second dictionary between ladders and the continuum is stored, the spectral fibres of Theorem \claimref{synthesis.light-ray-continuum-is-the-twist-integral-of-arrays-and-window-values-are-twist-averages}(i), on which the Killing flow is a phase flow exactly and the weights are prescribed; it is not used here (its past cone holds (R)).

\emph{Beyond one flat chart.} The bifurcation surface, the whole generator through it and the extension of the Schwarzschild field are global and are not carried by a single gravitational field $(\hb, \Omega)$ on flat spacetime; the statements (i) to (iv) are on the algebra of the generators, in any regular parameter through the edge point for (E2a) to (E2c).

## technical
For a black hole that has always existed, the horizon has a bifurcation surface, and the black hole's time flow acts on each light ray of the horizon as a dilation about the point where the ray crosses that surface. A state invariant under the flow has a two-point function that is scale invariant about that point. The vacuum of the light ray has the same scale invariance, so the difference of the two is scale invariant of degree minus one, and any mild regularity of the difference at the bifurcation point (boundedness, square integrability, the microlocal form of the Hadamard condition, or being the restriction of a Hadamard state of the Dirac field) forces it to vanish. The state on the horizon's light rays is then the light-ray vacuum, and the stored computation gives the rest: restricted to the part of each ray outside the bifurcation surface, the vacuum is thermal for the dilation at rapidity period $2\pi$, that is at the Hawking temperature, with the sign fixed.

All of this was in the store in pieces, most of it stated on the way to the premise (N$_{+}$). This entry runs the chain from the regularity condition to the thermal statement without the premise, adds the form of the condition that is the ordinary Hadamard condition (by the stored scaling-limit theorem), and adds the mode-by-mode wording on window ladders of the continuum, at effective weights, by the window theorem; the ladders of (R) itself belong to the radial atom, and reading them as window ladders is a separate step. It also records what is and is not equivalent. On the whole light rays the hypotheses are strictly stronger than the thermal statement on the two sides: the product of two independent thermal half-states at the Hawking temperature is stationary and thermal on each side, and fails the regularity condition at the bifurcation surface. On the outside half alone the hypothesis, posed one-sidedly, is equivalent to the thermal statement, trivially, because each singles out one state. So the theorem is a uniqueness (characterisation) statement: the hypothesis names no period, and the $2\pi$ comes from the vacuum's own scaling behaviour.

The hypotheses are those of Kay and Wald's theorem. They hold only for the eternal hole.

## lay
For a black hole that has existed forever, the statement that it has the Hawking temperature can be proved rather than assumed: if the quantum state near the horizon does not change in time and is smooth at the one place where the horizon's light rays cross, it must be the vacuum of those light rays, and that vacuum looks thermal at exactly the Hawking temperature to anyone staying outside. Smoothness and time-independence say nothing about temperature; the temperature comes out. Seen only from outside, though, the smoothness condition and the thermal statement pick out the same single state, so this characterises that state and does not derive it from something weaker. This is a known result of standard physics, assembled here from pieces the collection already had. It is stated for the continuum of modes along the horizon's light rays, not for the separate modes in which the series' assumption (R) is worded, and it does not cover black holes formed by collapse.

## one-liner
For the eternal hole, a boost-stationary gauge-invariant quasi-free state of the generators' modes that is regular at the edge is the null vacuum (the Kay-Wald mechanism for the Dirac field on the generator algebra, assembled from stored results), so the continuum form of (R) holds at $2\pi/\kappa$ and its window-ladder wording at effective weights; on the exterior half the hypothesis is equivalent to the conclusion.
