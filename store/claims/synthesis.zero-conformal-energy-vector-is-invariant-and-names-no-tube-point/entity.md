---
id: synthesis.zero-conformal-energy-vector-is-invariant-and-names-no-tube-point
kind: claim
version: 1
title: 'Zero conformal energy gives full invariance: the vacuum names no tube point'
status: proved
region: synthesis
subject: one-relation
tags: [conformal-model, representation-theory, thermal-premises, no-go]
proposed_by:
  kind: ai
  session: 2026-12-14-domain
ai_involved: 'yes'
credit:
- name: Leon Butler
  role: direction
- name: Claude Fable 5.2
  role: proposal, proof and drafting
  source: run 2026-12-14-domain
review: draft
derivations:
- name: main
  uses:
  - synthesis.positive-conformal-energy-gives-positive-null-translations@7
  - synthesis.positive-structure-and-natural-scale-actions-do-not-select-the-almost-einstein-scale@4
  - synthesis.tube-points-as-splits-central-rotation-adjoint-boundary-and-de-sitter-horizon-algebra@1
  proof: proof-main.tex
checked_by:
- kind: proof
  derivation: main
- kind: check
  ref: check.py::check_central_rotation_is_a_sum_of_two_conjugates_of_the_time_translation
- kind: check
  ref: check.py::check_nilpotent_differences_span_the_boosts_and_generate_every_bivector
- kind: check
  ref: check.py::check_central_rotations_of_the_tube_points_over_the_origin
- kind: check
  ref: check.py::check_no_vector_of_zero_energy_on_a_module_and_controls
lineage:
  motivated_by:
  - synthesis.tube-point-clause-invariant-under-boost-commuting-symmetries
  - synthesis.de-sitter-horizon-translation-is-conformal-null-rotation
  - synthesis.positive-structure-is-twistor-form-at-imaginary-time
  - synthesis.de-sitter-field-fixes-the-observer-tube-point
  - synthesis.attachment-conformal-energy-is-generated-by-z
extraction:
  open_problem: op.which-capacity
  note: >-
    Filed as a scope result against the proposal that the stored state premises are one choice, a point of the
    forward tube, the state being "the vacuum of the tube point's central rotation". The question tested, put before
    computing: is the tube point a datum of such a state? The outcome that would have refuted the statement: a
    vector of zero energy for the central rotation of one tube point that is not of zero energy for another.
    It does not occur: in a
    unitary representation with nonnegative conformal energy a vector fixed by the rotation group of one
    central rotation is fixed by the whole of Spin+(2,4), so it is the zero-energy vector of every central
    rotation of either component. Consequences. (1) The state does not record the scale, the foot or the boost
    frame of a tube point, nor the component of the tube. Which of Z and -Z has a nonnegative generator is a
    property of the representation, and it is not the tube component alone: it is the product of the component
    and the sign by which the Hilbert space's unit is read on the module, an independent sign held by the
    stored reading of the attachment result, clause (iv) (I_4 read as -I_7). So three signs are independent in
    the data of a state: the tube component (equal to the flag bit on a conjugate pair), the family sign of
    the stored result on Witt flags, and the reading of the Hilbert unit; the orientation assumed in (N+) is
    the product of the first and the third, a stored reading of units and not a theorem. The frame's
    convention E = n_0 ^ n_inf is fixed by the point embedding and is not one of them. (2) The central rotation at the tube point which the costed
    clause selects in the de Sitter field of constant Lambda is Z_rho with Lambda rho^2 = 12, and one vector is
    the zero-energy vector of all of them: a derivation of a thermal statement from "the vacuum of that tube
    point" uses the sign of the conformal energy and the conformal vacuum, not the clause's scale. (3) No rule can assign a tube
    point to this state covariantly under the state's symmetries: the dilation fixes the state and moves the
    point. So the argument recorded with the costed clause (a state with the symmetry of the field and a
    covariant rule return a point fixed by the rotations) has no counterpart for a conformally invariant field
    in its vacuum; it needs a state with no more symmetry than the field, as for the massive scalar of the
    imported uniqueness Fact. (4) The invariance clause of the stored de Sitter horizon result, clause (v),
    there supported by the Howe-Moore theorem cited from memory, follows here from zero conformal energy with a
    proof in the stored frame. Where the tube point is a datum it does not label a vacuum: on a module of
    Cl(2,4) a central rotation has no zero vector (clause (iv)), and on the stored oscillator space the
    conformal energy is at least one (synthesis.attachment-conformal-energy-is-generated-by-z, clauses (iii)
    and (iv), cited in the Reading and not used: that result holds given Premises J3 and (Q) of the s-wave
    reduction, and no clause here rests on it). What is not shown: that the oscillator vacua of different tube
    points are different vectors of the helicity-zero module (argued; the classical elementary states of
    twistor theory, from memory). Clause (iii) takes the central rotation of a tube point and its form at the
    de Sitter clause's point from the result filed alongside,
    synthesis.tube-points-as-splits-central-rotation-adjoint-boundary-and-de-sitter-horizon-algebra, clauses
    (ii) and (vii), and adds only what concerns vectors of zero energy; the stored de Sitter tube-point result
    (synthesis.de-sitter-field-fixes-the-observer-tube-point) is lineage, not a premise.
    Searches made before filing, each with no hit in the stored levels and proofs: "zero conformal energy",
    "Mautner", "annihilated by every bivector", "independent of the tube point", "does not depend on the tube
    point"; "Howe-Moore" and "conformally invariant vacuum" each hit only the de Sitter horizon result, clause
    (v). The stored attachment result, clause (iv), states that second quantisation leaves the Fock vacuum
    invariant; the present result is the converse direction for an arbitrary representation. Standard
    analysis used in the proof, from memory, as in the stored positivity proof: the Garding space and the
    essential self-adjointness of generators on it (Garding; Segal; Nelson), the closedness of the square root
    of a nonnegative self-adjoint operator, the Lie product and commutator formulas, and that a connected Lie
    group is generated by the exponentials of its Lie algebra. The statement itself is classical: an invariance
    theorem of Mautner type, and the textbook fact that the vacuum of a conformally covariant field is
    invariant under the conformal group (Mack 1977, from memory; the conformal energy's semiboundedness for
    Wightman conformal theories is the stored imported Fact
    synthesis.imported-luscher-mack-conformal-energy-on-the-einstein-static-field, which does not state the
    invariance); nothing in it is new mathematics. Transport-absent: it is representation theory of Spin+(2,4) written in the frame of the
    ascent; what is new to the store is the proved form and what it says about the tube point as a datum.
    The computed ledger label is inherited from the frame's sources.
---

## formal
Work in $\Cl(2,4)$ with the frame of Proposition \claimref{synthesis.positive-conformal-energy-gives-positive-null-translations}: $e_{0}$, $\nu$ (square $+1$), $e_{1}, e_{2}, e_{3}$, $e_{-}$ (square $-1$), $\nInf = \nu + e_{-}$, $\nO = \tfrac12(\nu - e_{-})$, $P_{a} = \tfrac12 a\nInf$, $Z = e_{0}\nu$, with $P = \mathrm{span}(e_{0}, \nu)$ the positive plane of $Z$ and $P^{\perp} = \mathrm{span}(e_{1}, e_{2}, e_{3}, e_{-})$. A \emph{central rotation} is a bivector $gZg^{-1}$ or $-gZg^{-1}$ with $g$ a rotor of $\mathrm{Spin}^{+}(2,4)$. Let $\pi$ be a continuous unitary representation of $\mathrm{Spin}^{+}(2,4)$ on a Hilbert space $\mathcal{K}$ whose scalars are read in $\mathrm{span}\{1, I_{4}\}$, the default scalar field of an abstract complex Hilbert space, with $d\pi(Y)$ the generator of $t \mapsto \pi(\exp tY)$ and $C_{\pi} = \{Y : -I_{4}\,d\pi(Y) \ge 0\}$ as in that Proposition. A vector $\Omega \in \mathcal{K}$ has \emph{zero energy} for a bivector $Y$ if $\pi(\exp tY)\Omega = \Omega$ for all real $t$.
\begin{enumerate}
\item[(i)] \emph{(The central rotation is a sum of two conjugates of the time translation; proved, exact.)} For a unit vector $u \in P$ with quarter turn $u' \in P$, $uu' = Z$, and a unit vector $w \in P^{\perp}$, $Q(w) = -1$, put $N(u, w) = \tfrac12 u(u' + w)$. Then $N(u, w)^{2} = 0$, $N(u, w) + N(u, -w) = Z$, $2N(u, w) - Z = uw$, and $N(u, w) = gP_{e_{0}}g^{-1}$ for a rotor $g$ commuting with $Z$; $N(e_{0}, e_{-}) = P_{e_{0}}$ and $N(e_{0}, -e_{-}) = e_{0}\nO$. The eight bivectors $uw$ with $u \in \{e_{0}, \nu\}$, $w \in \{e_{1}, e_{2}, e_{3}, e_{-}\}$ are linearly independent, their commutators span the seven bivectors commuting with $Z$, and together these span the fifteen bivectors.
\item[(ii)] \emph{(Zero energy for one central rotation is invariance; proved.)} Let $Z \in C_{\pi}$ or $-Z \in C_{\pi}$, and let $\Omega$ have zero energy for one central rotation. Then $\pi(g)\Omega = \Omega$ for every $g \in \mathrm{Spin}^{+}(2,4)$. In particular $\Omega$ has zero energy for every central rotation, for every translation $P_{a}$, for the dilation and the boosts, and for every generator $\tfrac12 n\,(\nInf + \tfrac{\Lambda}{6}\nO)$, $n$ null, $\Lambda$ real; and the state $A \mapsto \ip{\Omega}{A\Omega}$ of the bounded operators on $\mathcal{K}$ is invariant under $\operatorname{Ad}\pi(g)$ for every $g$. The proof uses only the Lie algebra, conjugation invariance of $C_{\pi}$ and connectedness, and holds verbatim for continuous unitary representations of the universal covering group, the class of the imported Fact \claimref{synthesis.imported-luscher-mack-conformal-energy-on-the-einstein-static-field}.
\item[(iii)] \emph{(The tube points over the origin; proved, exact.)} For $\rho > 0$ let $Z_{\rho}$ be the central rotation $Z_{m}$ of the tube point $m = I_{7}\rho e_{0}$ over the origin, in the sense of Theorem \claimref{synthesis.tube-points-as-splits-central-rotation-adjoint-boundary-and-de-sitter-horizon-algebra}(ii): at $x = 0$, $y = \rho e_{0}$ that clause gives $Z_{\rho} = \rho P_{e_{0}} + \rho^{-1}e_{0}\nO$, the unit bivector of the positive plane $\mathrm{span}(\nO + \tfrac{\rho^{2}}{2}\nInf, e_{0})$ (the plane of Theorem \claimref{synthesis.positive-structure-and-natural-scale-actions-do-not-select-the-almost-einstein-scale}(i)), with $-Z_{\rho}$ that of the conjugate point; and clause (vii) of that Theorem at $u = e_{0}$ gives $Z_{\rho} = \tfrac{\rho}{2}\,e_{0}\,(\nInf + \tfrac{\Lambda}{6}\nO)$ exactly when $\Lambda\rho^{2} = 12$, the scale that the clause of Premise \claimref{synthesis.tube-point-clause-invariant-under-boost-commuting-symmetries} selects in the de Sitter field of that $\Lambda$ (foot at the scale's centre, $\rho^{2} = 12/\Lambda$, as that Premise states). Added here: $Z_{\rho} = D_{r}ZD_{r}^{-1}$ with $r^{2} = \rho$ and $D_{r}$ the dilation rotor of the stored Proposition, so every $Z_{\rho}$ is a central rotation in the sense above; $[Z_{\rho}, Z_{\rho'}] = (\rho/\rho' - \rho'/\rho)\,\nu e_{-}$, nonzero for $\rho \neq \rho'$; and, by (ii) under its hypothesis, a vector of zero energy for one $Z_{\rho}$ has zero energy for every $Z_{\rho'}$ and every $-Z_{\rho'}$: the vector determines neither $\rho$, nor $\Lambda$, nor the component of the tube. The dilation $D_{r}$ fixes the vector and carries the tube point of imaginary part $e_{0}$ to that of imaginary part $r^{2}e_{0}$, so no map from such vectors to tube points commutes with the rotors that fix the vector.
\item[(iv)] \emph{(On a module no vector has zero energy; proved, exact.)} In $\Cl(2,4)$, $Y^{2} = -1$ for every central rotation $Y$, so on every module of $\Cl(2,4)$, the conformal spinor module with its positive structures at tube points included, $Yv = 0$ only for $v = 0$: where the tube point is a datum of a positive structure, no vector is annihilated by its central rotation.
\end{enumerate}
\emph{Reading (argued).} A state described as the vacuum of the central rotation at a tube point is, where it is a vacuum (zero energy in a representation of nonnegative conformal energy), given by the same vectors for all tube points, the conformally invariant ones (uniqueness is not claimed). The datum left is which of $Z$, $-Z$ lies in $C_{\pi}$, a property of the representation. That sign is not the component of the tube alone: it is the component times the sign by which the Hilbert space's unit is read on the module, an independent sign held by the stored reading of Theorem \claimref{synthesis.attachment-conformal-energy-is-generated-by-z}(iv) ($I_{4}$ read as $-I_{7}$), so the link from the tube component to the orientation that Premise (N$_{+}$) assumes is a reading of units and not a theorem; with the family sign of the stored result on Witt flags these are three independent signs, and the frame's $E = \nO\wedge\nInf$ is fixed by the point embedding and is not among them. Where the tube point is a datum (the positive structure on a module, the polarisation of the oscillators) the object it labels is an adjoint or, on the oscillator space of that Theorem, clauses (iii) and (iv), a vector of conformal energy $E = \tfrac12(N_{a} + N_{b}) + 1 \ge 1$, not a vacuum; that Theorem is cited here and not used (it holds given Premises J3 and (Q) of the s-wave reduction, on which no clause above rests), and its Fock vacuum over the modules, invariant by its clause (iv), is a vector to which (ii) applies. The result is transport-absent.

## technical
The proposal under test reads a quantum state as a point of the forward tube: the state is the vacuum of the central rotation of that point, the rotation of the positive two-plane spanned by the real and imaginary parts of the point's null vector. This result asks whether the point is then a datum of the state.

It is not. In any unitary representation of the conformal group in which the conformal energy is nonnegative, a vector left fixed by the rotation group of one central rotation is fixed by the whole group. The proof writes the central rotation as a sum of two nilpotent generators, each a conjugate of the time translation by a rotor that commutes with the central rotation and so each with a nonnegative generator; a vector of zero energy for the sum has zero energy for each summand; the differences of these nilpotents from the central rotation are the eight boosts, whose commutators give every remaining bivector. So one vector is the zero-energy vector of every central rotation, of either orientation.

For the tube points over the origin the central rotations are $Z_{\rho} = \rho P_{e_{0}} + \rho^{-1}e_{0}n_{0}$, dilation conjugates of $Z$ that do not commute with one another, and $Z_{\rho}$ is the central rotation at the point which the costed tube-point clause selects in the de Sitter field with $\Lambda\rho^{2} = 12$. The form of these rotations and their place in the de Sitter field are taken from the result filed alongside on tube points as splits; what is added is that a vector of zero energy is the same for all of them: it does not know the scale, the cosmological constant or the component of the tube, and no rule can assign it a tube point compatibly with its own symmetries. What the representation carries is which of $Z$ and $-Z$ has a nonnegative generator; that sign is the tube component times the sign by which the Hilbert space's unit is read on the module, a separate sign fixed by a stored reading and not by a theorem.

On the finite modules, where a tube point does enter as a datum, no vector is annihilated by a central rotation, which squares to $-1$; on the stored oscillator space the conformal energy is at least one (cited as a reading, not used: that stored result rests on two premises of the s-wave reduction). The proof holds verbatim for the universal covering group. The statement is classical (the vacuum of a conformally covariant field is conformally invariant; Mautner-type invariance), proved here in the stored frame, and transport-absent.

## lay
One way to say what a quantum state is, in this framework, would be to name a point of a certain space of complex positions with a future-pointing imaginary part, and to call the state the lowest-energy state of the clock attached to that point. Each such point has its own clock: a rotation in a plane that the point singles out.

This result shows that the lowest-energy state does not remember which point was used. If a state has exactly zero energy for the clock of one such point, and energies are never negative, then it has zero energy for the clock of every such point, and it is unchanged by every symmetry of the conformal geometry: shifts, rotations, boosts and changes of scale. So the point is not a piece of information carried by the state. In particular the scale that an adopted rule ties to the cosmological constant is not something this state knows.

The points do carry information at a lower level, where they fix how sizes of states are measured, but at that level nothing is left unmoved by the point's clock, so there is no state of zero energy there. The mathematics is standard; what is recorded here is its consequence for the proposal.

## one-liner
In a unitary representation of $\mathrm{Spin}^{+}(2,4)$ with $Z = e_{0}\nu$ or $-Z$ of nonnegative generator, a vector of zero energy for one central rotation (one tube point) is fixed by the whole group, because $Z$ is a sum of two nilpotent conjugates of the time translation whose differences from $Z$ are the boosts; so such a vector has zero energy for every $Z_{\rho} = \rho P_{e_{0}} + \rho^{-1}e_{0}n_{0}$, the central rotation at the de Sitter clause's tube point for $\Lambda\rho^{2} = 12$ (the result filed alongside on tube points as splits), a vector of zero energy names no tube point, scale or component (which of $Z$, $-Z$ is nonnegative is the component times the reading of the Hilbert unit, a separate sign), and on a module, where the tube point is a datum, a central rotation squares to $-1$ and annihilates no vector; holds for the universal cover too; classical, transport-absent.
