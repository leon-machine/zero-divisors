---
id: synthesis.scope-of-the-collapse-route-to-r-orientation-rigid-transport-and-coupled-channels
kind: claim
version: 1
title: 'Scope of the collapse route to (R): orientation, rigid transport, coupled channels'
status: proved
region: synthesis
subject: thermality
tags: [thermal-premises, hawking-temperature, car-algebra, horizons]
proposed_by:
  kind: ai
  session: 2026-12-03-r-theorem
ai_involved: 'yes'
credit:
- name: Leon Butler
  role: direction (the request that Premise (R) be derived as a theorem by any sound route, and the questions put to this entry, the remaining thermal input, counter-models, the partial-wave reduction and the orientation datum)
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
  - synthesis.transverse-bivector-is-the-complex-unit-of-the-radial-atom@1
  - synthesis.horizon-channels-of-scalar-dirac-and-maxwell-fields-are-two-dimensional@2
  - hawking.imported-quasi-free-kms-reduces-two@2
  proof: proof-main.tex
checked_by:
- kind: proof
  derivation: main
- kind: check
  ref: check.py::check_one_mode_relation_of_r_is_even_in_the_unit_and_odd_in_the_radial_plane
- kind: check
  ref: check.py::check_no_rigidly_transported_outgoing_mover_in_a_coupled_dirac_channel
- kind: check
  ref: check.py::check_coupled_channels_spoil_the_fermi_dirac_marginal_unless_decoupled
lineage:
  motivated_by:
  - singularity.r-regularity-fixed-locus
  - synthesis.collapse-in-vacuum-regular-at-future-horizon-selects-hawking-temperature
  - synthesis.collapsing-hole-flux-from-ground-state-on-the-ingoing-sheet
extraction:
  open_problem: op.r-premises-external
  note: >-
    Filed against op.r-premises-external, as the adversarial companion of the derivation of the content of
    Premise (R) (singularity.r-regularity-fixed-locus) for a hole formed by collapse from a state that is
    gauge-invariant, quasi-free and Hadamard before the collapse, filed alongside
    (synthesis.hadamard-state-gives-the-late-time-hawking-state-of-a-collapse-hole, not a premise here). It
    bounds that derivation and is not itself the derivation. Kill conditions registered before computing.
    (C3a) A state of the short-distance class before collapse whose late-time single-mode marginal, in the
    exactly decoupled per-ray model, is not thermal at the Hawking period: did not fire (the strongest
    candidate, a heat bath at any temperature before the collapse, is in the class and gives the Hawking
    period; that statement is clause (iv) of the result filed alongside and is not repeated here). (C3b)
    Such a state exists once the outgoing channel is coupled to an ingoing one: fired, clause (iii); the
    late-time marginal of a mode at finite distance is then a mixture that depends on the late ingoing data,
    which the Hadamard condition does not fix. (K-sign) The conversion between the atom's unit J and the
    continuum's unit I_4 reverses the period of (R): did not fire in the form registered; clause (i) shows
    instead that the stored wording of (R) does not depend on the sign of J. What is weaker than a naive
    reading: clause (ii) is a statement about the stored channel equation in the static gauge, for the
    rescaled channel field of that theorem; that the rigidly transported mover of clause (ii) is what the
    per-ray transport hypothesis (T) of the result filed alongside asserts of the canonical generator field on an
    ingoing sheet is argued in the Reading (the two normalisations differ by a function of the radius, and
    the boost-weight rescaling of the stored theorem is itself argued there). Clause (iii) is the algebra of
    a two-channel coupling; no reflection coefficient of a Dirac channel is computed. What the result does
    NOT settle: it does not prove the late-time theorem for the four-dimensional field without the
    per-ray transport hypothesis (the double limit of the Reading is argued, and no bound on the correction
    is given); it does not derive the discretisation from the continuum to the ladders; it does not derive
    the current-boson identification of J3; it does not decide which geometric unit realises the abstract
    unit of the continuum mode space on spinor values. Near entries, none a duplicate: the result filed
    alongside states the late-time theorem under the per-ray transport hypothesis (T) and records, as not
    claimed, that the exact Dirac channels have potentials at the horizon; clause (ii) here proves that the
    hypothesis holds for no nonzero solution of a coupled channel, and clause (iii) what replaces the
    conclusion. The frequency-sign result
    (synthesis.massless-frequency-sign-relative-to-i4-is-not-the-chirality) treats the orientation datum of
    (N+) on massless spinor modes, not the wording of (R) on the atom. Decisions for the maintainer: (1)
    whether the collapse theorem's hypothesis is to be restated as a horizon limit (a double limit in the
    distance of the mode from the horizon and in Killing time), since by clause (ii) its per-ray
    transport hypothesis is satisfied by no nonzero solution of the Dirac field's channels; (2) whether the 7 November
    paragraph of the open-problem record is to add that on the one-mode wording of (R) the sign of the
    temperature depends on which way time runs and not on the sign chosen for the unit J, and that the
    orientation question recorded as open is not removed by this but becomes the question of which of the
    mode's two ladder elements is the nearly empty one; (3) whether the late ingoing data are to be named in Premise (I)
    (hawking.premise-i-interface-identification), which the Reading shows is independent of the Hadamard
    condition; (4) whether the thermal states of the flat field are to be imported as Hadamard states, (cited from memory in
    the Reading, not used in a clause); (5) whether the argued remark of Reading (a), that no
    radius-dependent rescaling of the outgoing mover is rigidly transported, is to be written out as a
    clause (it needs the classical existence theorem for linear hyperbolic systems in two dimensions, not
    in the store). Stored results that clause (i) partly repeats: the occupancy statement and the failure
    at the reversed period for the unit J are clause (vi) of the pinned theorem on the atom; the radial
    reversal is an instance of singularity.rate-rigidity-temperature-not-algebra-intrinsic (2); new is the
    reversal of the unit alone. Clause (iii) is the textbook greybody mixture, next to
    hawking.greybody-inheritance-under-interface-premise. Prior art, not premises, all cited from memory and not read for
    this entry: S. W. Hawking, 1975, for the collapse derivation and the greybody mixture; K. Fredenhagen and
    R. Haag, 1990, for the late-time state from the short-distance behaviour at the horizon, where the
    scattering by the potential is controlled by estimates and not assumed away. No novelty is claimed for
    any clause; what is new to the store is the invariance of the wording of (R) under reversal of its unit,
    the exact statement that rigid transport fails in every coupled channel, the statement of what the
    Hadamard hypothesis leaves free, and the exact checks. Ledger: transport-absent.
---
## formal
\emph{Setting.} (A) The radial atom of Theorem \claimref{synthesis.transverse-bivector-is-the-complex-unit-of-the-radial-atom}: in $\Cl(1,3)$, $e_{0}^{2} = 1$, $e_{k}^{2} = -1$, $I_{4} = e_{0}e_{1}e_{2}e_{3}$, the pair $v = \tfrac12(e_{0} + e_{1})$, $v^{*} = \tfrac12(e_{0} - e_{1})$, $\sigma = e_{0}e_{1} = v^{*}v - vv^{*}$, $K = \sigma/2$, $P_{+} = v^{*}v$, $P_{-} = vv^{*}$, the unit $J = e_{2}e_{3}$ with $J\sigma = I_{4}$, and the states $\omega(x) = T(\varrho x)$, $\varrho = nP_{+} + (1 - n)P_{-}$, $0 \le n \le 1$, $T(x) = 2\langle x\rangle_{0} - 2J\langle Jx\rangle_{0}$, so $n = \omega(v^{*}v)$. For a unit $J' \in \{J, -J\}$, a frequency $\varpi > 0$ and a real $p$, the \emph{one-mode relation of (R)} written with $J'$ is: for all $a, b \in \{v, v^{*}\}$ and real $t$, with $\alpha_{t} = \operatorname{Ad}(e^{J't\varpi K})$ and $F_{a,b}(t) = \omega(a\,\alpha_{t}(b))$ continued to the field $\mathrm{span}\{1, J'\}$,
\[
F_{a,b}(t + J'p) = \omega\bigl(\alpha_{t}(b)\,a\bigr).
\]
With $J' = J$ and $p = 2\pi/\kappa$ this is the relation of Premise (R) (singularity.r-regularity-fixed-locus, version 4) on one mode. (B) The Dirac channels of the Schwarzschild field in the static gauge, in the notation of Theorem \claimref{synthesis.horizon-channels-of-scalar-dirac-and-maxwell-fields-are-two-dimensional}(2): $f = 1 - 2M/r$, tortoise coordinate $r_{*}$, physical frame $\gamma_{a}$ with reciprocal frame $\gamma^{a}$, $A = \gamma^{0}\partial_{t} + \gamma^{1}\partial_{r_{*}}$, $W = \sqrt{f}/r$, $I\sigma_{3} = \gamma_{2}\gamma_{1}$, and for an even field $\Phi(t, r_{*})$ on an eigenspace of the sphere operator with eigenvalue $\lambda$ the channel equation $(A\Phi + \lambda W\gamma^{0}\gamma^{1}\Phi\gamma_{0})\,I\sigma_{3} = m\sqrt{f}\,\Phi\gamma_{0}$ (derived metric and its coordinates a reading; gravity is the gauge fields of Definition \claimref{obj.synthesis.gtg-flat-spacetime-gauge-fields}). Write $\Phi = \Phi_{+} + \Phi_{-}$, $\gamma^{0}\gamma^{1}\Phi_{\pm} = \pm\Phi_{\pm}$; $\Phi_{+}$ is the outgoing mover (in the decoupled case $\Phi_{+} = \Phi_{+}(t - r_{*})$) and $\Phi_{-}$ the ingoing one. (C) Modes of the continuum mode space of Definition \claimref{obj.hawking.continuum-mode-space}, numbers read in $\mathrm{span}\{1, I_{4}\}$.
\begin{enumerate}
\item[(i)] \emph{(The wording of (R) carries the orientation of the radial plane, not of its unit; proved.)} The one-mode relation of (R) written with $J'$ holds if and only if $n = (1 + e^{p\varpi})^{-1}$, for $J' = J$ and for $J' = -J$ alike, provided the unit of the flow and the unit of the continuation are one and the same. For $J' = J$ this, and the failure at $-p$, are clause (vi) of the pinned theorem on the atom; what is added here is the reversal of the unit alone, a conjugate-linear map. The reason is plain: changing $J$ to $-J$ in both the flow and the continuation is conjugation of the whole relation over $\mathrm{span}\{1, J\}$, and the relation at a real period is invariant under conjugation. If the flow is written with $J$ and the continuation with $-J$ (or the reverse), the period reverses: the relation then holds if and only if $n = (1 + e^{-p\varpi})^{-1}$. With one unit, the continuation multiplies $\omega(v^{*}\alpha_{t}(v))$ by $e^{-J'^{2}p\varpi} = e^{p\varpi}$, and $\alpha_{t + J'p} = \alpha_{t}\circ\operatorname{Ad}(e^{-p\varpi K})$ contains no unit. Reversal of the transverse plane ($e_{2} \mapsto -e_{2}$: $J \mapsto -J$, $I_{4} \mapsto -I_{4}$, $\sigma$, $v$, $v^{*}$ fixed) therefore preserves the relation and its period. Reversal of the radial plane ($e_{0} \mapsto -e_{0}$, or $e_{1} \mapsto -e_{1}$: $\sigma \mapsto -\sigma$, $I_{4} \mapsto -I_{4}$, $J$ fixed, $v$ and $v^{*}$ exchanged up to sign) turns it into the relation at $-p$: the same state satisfies the reversed relation if and only if $n = (1 + e^{-p\varpi})^{-1}$ (an instance of the stored statement that an automorphism reversing the flow sends the state at $\beta$ to the state at $-\beta$, singularity.rate-rigidity-temperature-not-algebra-intrinsic, clause (2), mentioned and not used). So for $p \ne 0$ the sign of the period in (R) is the orientation of $e_{0}\wedge e_{1}$, that is, with $e_{1}$ outward, the direction of time; it is not a function of the sign of $I_{4}$, which changes under both reversals.
\item[(ii)] \emph{(No rigidly transported outgoing mover in a coupled channel; proved.)} The channel equation is equivalent to the pair
\[
\gamma^{0}(\partial_{t} + \partial_{r_{*}})\Phi_{+}\,I\sigma_{3} = \Phi_{-}\gamma_{0}\bigl(\lambda W\,I\sigma_{3} + m\sqrt{f}\bigr), \qquad \gamma^{0}(\partial_{t} - \partial_{r_{*}})\Phi_{-}\,I\sigma_{3} = -\Phi_{+}\gamma_{0}\bigl(\lambda W\,I\sigma_{3} - m\sqrt{f}\bigr),
\]
and the right factors $\lambda W\,I\sigma_{3} \pm m\sqrt{f}$ are invertible wherever $(\lambda, m) \ne (0, 0)$, since $W, \sqrt{f} > 0$ on the exterior. Hence, on an open set of the exterior and for $(\lambda, m) \ne (0, 0)$, a solution whose outgoing mover is rigidly transported along the outgoing rays, $(\partial_{t} + \partial_{r_{*}})\Phi_{+} = 0$, vanishes there: the first equation gives $\Phi_{-} = 0$ and the second then gives $\Phi_{+} = 0$. For $\lambda = m = 0$ every $\Phi_{+}(t - r_{*})$ is a solution. So in every channel with $\lambda \ne 0$, and in every channel of a massive field, exact transport of the outgoing sector along the outgoing radial null worldlines holds for no nonzero solution, on any neighbourhood of the horizon's exterior side. The couplings vanish as $e^{\kappa r_{*}}$ at the horizon (clause (4) of the stored theorem); that rigid transport is recovered in that limit is argued (Reading).
\item[(iii)] \emph{(Occupancy of a mode mixed from two channels; proved. That a Dirac channel at finite distance is such a mode, with a second input the Hadamard condition leaves free, is argued in the Reading.)} Let two modes $a_{1}, a_{2}$ of one frequency $\varpi > 0$ be in a gauge-invariant quasi-free state with $\omega(a_{i}^{*}a_{j}) = n_{i}\delta_{ij}$, and let $b_{1} = \tau a_{1} + \rho a_{2}$ with $\tau, \rho \in \mathrm{span}\{1, I_{4}\}$, $|\tau|^{2} + |\rho|^{2} = 1$, $T := |\tau|^{2}$ (one row of a unitary coupling that commutes with the flow). Then $\omega(b_{1}^{*}b_{1}) = Tn_{1} + (1 - T)n_{2}$, and with $n_{1} = (1 + e^{p\varpi})^{-1}$,
\[
\omega(b_{1}^{*}b_{1}) - n_{1} = (1 - T)(n_{2} - n_{1}),
\]
so the marginal of $b_{1}$ satisfies the two-point relation at the period $p$ (Fact \claimref{hawking.imported-quasi-free-kms-reduces-two}) if and only if $T = 1$ or $n_{2} = n_{1}$. For $n_{2} = (1 + e^{b\varpi})^{-1}$, a heat bath at inverse temperature $b$ on the second mode, this fails for every $b \ne p$ when $T < 1$; for $n_{2} = 0$ (no late ingoing quanta) the marginal is $Tn_{1}$, which for constant $T \in (0, 1)$ satisfies the relation at no period common to $\varpi$ and $2\varpi$. Correlated inputs add a term linear in the correlation. The case $n_{2} = 0$ is the mixture of the stored neighbour hawking.greybody-inheritance-under-interface-premise (under Premise (I); mentioned, not used).
\end{enumerate}
\emph{Reading (argued).} (a) The derivation of the late-time state of a collapse hole from a Hadamard state, filed alongside (synthesis.hadamard-state-gives-the-late-time-hawking-state-of-a-collapse-hole), takes as a hypothesis on the field that near the horizon the outgoing sector is carried unchanged along the outgoing radial null worldlines. Read on the channels, with the canonical generator field of an ingoing sheet matched to $\Phi_{+}$ up to a function of the radius, that is $(\partial_{t} + \partial_{r_{*}})\Phi_{+} = 0$, and by (ii) no nonzero solution of a coupled channel satisfies it. The function of the radius does not rescue the hypothesis (argued remark, not a clause): suppose $(\partial_{t} + \partial_{r_{*}})(g\Phi_{+}) = 0$ for a nowhere-zero $g(r)$ and for all solutions on an open set. Then $(\partial_{t} + \partial_{r_{*}})\Phi_{+} = -(fg'/g)\Phi_{+}$, and the first equation of the pair in (ii) makes $\Phi_{-}$ a pointwise linear function of $\Phi_{+}$. But the pair is a strictly hyperbolic first-order system in $(t, r_{*})$ (each equation solves for the time derivative of one mover), so by the classical existence theorem for linear hyperbolic systems in two dimensions there are solutions with $\Phi_{+} = 0$ and $\Phi_{-} \ne 0$ at a point, a contradiction. So no radius-dependent rescaling of the outgoing mover is rigidly transported in a channel with $(\lambda, m) \ne (0, 0)$. Further, the sphere operator has no zero eigenvalue (its eigenvalues are $\pm(j + \tfrac12)$, as the proof of the stored channel theorem records), so every channel of the Dirac field is coupled. The hypothesis, per-ray transport, is therefore a model and not a property of the field (the exactly decoupled per-ray carrier), and for the field the statement that can hold is a double limit: for modes translated towards the horizon by $s$ in $r_{*}$ and then carried to late Killing time, the state tends to the I-state at $2\pi/\kappa$ as $s \to \infty$, the failure of rigid transport being of order $\sqrt{f}$ at the mode's position, that is $e^{-\kappa s}$, and not decaying with Killing time at a fixed position (not proved here). (b) At a fixed finite distance the outgoing mode is a $b_{1}$ of (iii) with $T < 1$, its second input the ingoing channel at late advanced times. The Hadamard condition constrains that input only at short distances: a heat bath at any temperature before the collapse is admitted (it is in the short-distance class, by clause (iv) of the result filed alongside; thermal states of the flat field are Hadamard, cited from memory), so $n_{2}$ is free, and the limit of the state under the Killing flow on such a mode is not the Fermi-Dirac value unless the late ingoing data happen to be thermal at the Hawking period. Hence the carrying of the horizon's occupancy to the asymptotic channels, Premise (I), is independent of the Hadamard condition: it needs a statement about the late ingoing data. (c) The channel-reduction clause of the partial-wave premise J3 is not needed as a premise for the Dirac field: the short-distance class on the ingoing sheet is a stored theorem for the four-dimensional field (synthesis.hadamard-scaling-limit-premise, clause (b)), and the channels are those of the stored channel theorem. What no theorem about a field can supply is the identification of the series' ladders with those channels, since (R) is worded on the ladders. (d) By (i), a theorem that delivers (R) may name its orientation datum as the direction of time, given that the unit of its wavefront condition and of its two-point relation is one and the same, and that the low-occupancy ladder element is the one whose vector is the future outgoing null vector $e_{0} + e_{1}$. The orientation question recorded as open for (N$_{+}$) is not removed by (i): on the atom it becomes the question of which of the mode's two ladder elements is the nearly empty one. On the window reading of the atom's ladders that question is answered by the continuum state, not by (R). Which geometric unit realises the abstract unit of the continuum mode space on spinor values is a separate question, which (R) does not see.

Transport-absent.

## technical
Three bounds on any derivation of Premise (R) for a hole formed by collapse from a Hadamard state. First, the orientation. On the atom's one-mode algebra the relation of (R) is the statement that the occupancy of $v^{*}v$ is $(1 + e^{p\varpi})^{-1}$; the unit $J$ enters the flow and the direction of the continuation together, and their product $e^{-J^{2}p\varpi}$ is real, so replacing $J$ by $-J$ in both changes nothing (it is conjugation of the relation; with the two units opposite the period reverses). For $J$ itself the occupancy statement is the stored theorem on the atom, clause (vi). Reversing the radial plane exchanges $v$ and $v^{*}$ and reverses the period. Both reversals change the sign of $I_{4} = J\sigma$, so the sign of the period is the orientation of the radial plane, not of $I_{4}$. Second, the transport hypothesis. Split by the left eigenspaces of $\gamma^{0}\gamma^{1}$, the stored Dirac channel equation couples the outgoing mover to the ingoing one through the invertible factor $\lambda W\,I\sigma_{3} \pm m\sqrt{f}$; if the outgoing mover is constant along the outgoing rays the ingoing mover vanishes, and then so does the outgoing one. So per-ray transport, exact transport of the outgoing sector, holds for no nonzero solution of a coupled channel; that it is recovered in the horizon limit is argued. Third, what replaces it at finite distance. If the outgoing mode is a unitary mixture of a horizon mode and an ingoing mode with transmission $T$, its occupancy is $Tn_{1} + (1 - T)n_{2}$, the Fermi-Dirac value only for $T = 1$ or equal inputs. The ingoing input is not fixed by the Hadamard condition, so for modes at finite distance the single-mode statement of (R) does not follow; it follows in the horizon limit or in the exactly decoupled per-ray model. That the Dirac channels have $T < 1$ at finite distance, and the double limit, are argued and not computed. Transport-absent: nothing here uses the transport principle.

## lay
The series assumes that the quantum modes at a black hole's horizon are thermal at the Hawking temperature, and this run asks whether that can be proved instead, for a hole formed by collapse, from the mild assumption that the state before the collapse looks like the vacuum at very short distances. This entry tests the limits of such a proof. It shows three things. On the series' one-mode wording the sign of the temperature depends on which way time runs and not on the sign chosen for the unit J. The orientation question the series records as open is not removed by this; it becomes the question of which of the mode's two ladder elements is the nearly empty one. The simplifying assumption that outgoing waves near the horizon travel outward without scattering is never exactly true for an electron-like field: any wave that did so would have to vanish. And a mode at a finite distance from the horizon therefore carries a part that was scattered in from outside, which remembers whatever radiation was falling in; so the exact thermal statement holds only for modes right at the horizon, or in the simplified model in which nothing scatters (this last step is argued, not computed).

## one-liner
For a hole formed by collapse: the stored wording of (R) is unchanged by reversing its unit $J$ in flow and continuation together and reversed by reversing the radial plane, so its sign is the direction of time once the nearly empty ladder element is named; in every Dirac channel with $\lambda \ne 0$ or $m \ne 0$ a solution whose outgoing mover is rigidly transported along the outgoing rays vanishes, so exact geometric optics holds in no coupled channel (its recovery in the horizon limit is argued); and a mode coupled to an ingoing channel with transmission $T < 1$ has occupancy $Tn_{1} + (1 - T)n_{2}$, thermal at the Hawking period only for equal inputs, so a Hadamard hypothesis delivers (R) on horizon-limit modes or exactly decoupled channels only (the double limit and the coupling at finite distance are argued).
