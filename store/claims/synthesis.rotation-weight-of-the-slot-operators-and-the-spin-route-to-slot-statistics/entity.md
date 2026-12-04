---
id: synthesis.rotation-weight-of-the-slot-operators-and-the-spin-route-to-slot-statistics
kind: claim
version: 1
title: 'Rotation weight of the slot operators and the spin route to the slot statistics'
status: proved
region: synthesis
subject: standard-model
tags: [hypotheses-s-r-c, no-go, grading-and-parity, rotors-and-stabilisers]
proposed_by:
  kind: ai
  session: 2026-12-04-top-problems
ai_involved: 'yes'
credit:
- name: Leon Butler
  role: direction
- name: Claude Fable 5.2
  role: proposal, proof and drafting
  source: run 2026-12-04-top-problems
review: draft
derivations:
- name: main
  uses:
  - standard-model.imported-tower-commuting-copies-fock-module@6
  - synthesis.even-slots-need-a-spectator-generator@3
  - synthesis.cpt-closure-forces-slot-module-and-chirality@1
  - synthesis.univalence-from-even-stationary-dynamics@5
  - standard-model.imported-anomaly-coefficients@1
  proof: proof-main.tex
checked_by:
- kind: proof
  derivation: main
- kind: check
  ref: check.py::check_floor_slot_operators_commute_with_the_even_base_algebra
- kind: check
  ref: check.py::check_spectator_slot_operators_have_the_weights_of_a_vector
- kind: check
  ref: check.py::check_no_rotor_of_the_base_implements_the_grading_of_the_floor
- kind: check
  ref: check.py::check_univalence_assignments_on_the_composite_space
- kind: check
  ref: check.py::check_one_and_three_doublets_both_pass_every_field_level_condition
lineage:
  motivated_by:
  - standard-model.slot-module-hypothesis
  - standard-model.no-spectator-slots
  - synthesis.fock-slot-module-is-cpt-closed-only-over-one-doublet
  - synthesis.slot-module-light-ray-arrays-are-weyl-components
  - synthesis.wedge-reflections-compose-to-the-two-pi-rotor-so-geometric-modular-conjugations-give-interacting-spin-statistics
extraction:
  open_problem: op.hypothesis-s
  note: >-
    Filed against op.hypothesis-s as a negative result on one line of attack: deriving the fermionic character
    of the slots from the spin of the slot operators through a spin-statistics theorem. Kill condition
    registered before computing: the route dies if every stored form of the slot operators (elements of the
    complexified floor of the no-spectator premise; the spectator form v g of
    synthesis.even-slots-need-a-spectator-generator(iv)) has integer weight under every bivector of the base.
    It fired: floor slots have weight zero, spectator slots the weights of a vector, and under the adjoint
    action no element of any Clifford algebra has half-integer weight, the rotor of the turn by 2 pi being -1.
    Kill condition for the negative result itself: a stored rotation, boost or helicity generator under which
    a slot operator has half-integer weight, or a stored localisation of slot quanta at spacelike separation;
    a search of the store found neither (a search, not a proof). The statistics clause is not thereby weakened:
    it is already an output of clause (G) (or of the Fock clause) and CPT closure, by
    synthesis.cpt-closure-forces-slot-module-and-chirality(3) and
    synthesis.fock-slot-module-is-cpt-closed-only-over-one-doublet. Hypotheses named in the statement and not
    linked as premises: the slot-module hypothesis (standard-model.slot-module-hypothesis), the no-spectator
    premise (standard-model.no-spectator-slots), and the reading (W) of the composite space as the label space
    of Weyl components, which is how synthesis.slot-module-light-ray-arrays-are-weyl-components reads it.
    Decisions for the maintainer: (1) whether to add to the open-problem record that the spin route is closed
    (proposed text in the run's findings); (2) no new postulate, import or assumes edge is asked for; (3) the
    Reading paragraph is argued, not proved, and is marked so. Numbers are read in span{1, I_4}. The
    Weyl-component result and the wedge-reflection result are cited, not pinned: no proof step uses a
    conclusion of either (the first is cited for the reading (W), which the statement names as a hypothesis;
    the second for the rotor of the turn by 2 pi, proved inline in (ii), and as the stored statement the
    Consequence is about), so they are lineage only. Holds given the foundation postulates only (through the
    tower). "Anomaly-free" means the four conditions of the stored Fact; the counts 4, 0, 4 are unchanged when
    the cubic colour condition is added (checked). Clauses (ii) and (iii) state for the slot operators the
    fact that the same run's result on the univalence of Killing-stationary states states for the boundary
    ladders (the adjoint action of the turn by 2 pi is the identity; the grading is conjugation by a volume
    element); the two should cite each other after acceptance, and clause (ii) is worded to agree with that
    result's hypothesis (Rot). With the stored ghost results (a CAR scalar is local on an indefinite form)
    the slot operators are a further case where statistics is fixed by something other than rotation weight.
    Transport-absent: the tower supplies the floor in which clause (i) is computed, but clauses (ii)
    to (v) are Clifford algebra and representation theory with no use of the completion.
---

## formal
\emph{Setting.} The tower over the conformal base: $\Cl(2,4)$ with generators $\gamma_{0}, \gamma_{1}, \gamma_{2}, \gamma_{3}, e_{+}, e_{-}$, and the composite's floor $F = \Cl(5,5)$ spanned by five rungs with null pairs $v_{k}, w_{k}$, $v_{j}w_{k} + w_{k}v_{j} = \delta_{jk}$ (Fact \claimref{standard-model.imported-tower-commuting-copies-fock-module}), every rung vector orthogonal to the base; $F_{\C} = F \oplus I_{4}F$, $I_{4} = \gamma_{0}\gamma_{1}\gamma_{2}\gamma_{3}$; $P_{F}$ the pseudoscalar of $F$. For a base bivector $D$ the \emph{weight} of an operator $X$ is read from $\operatorname{ad}_{D/2}X = \tfrac12(DX - XD)$, the generator of $X \mapsto RX\tilde R$, and the weight of a value (an element of a left ideal, on which a rotor acts by left multiplication) from $\tfrac12 D\psi$. For the boost $B = \gamma_{3}\gamma_{0}$ ($B^{2} = 1$) weights are eigenvalues; for the rotation $J = \gamma_{1}\gamma_{2}$ ($J^{2} = -1$) a weight $m$ means $(\operatorname{ad}_{J/2})^{2} = -m^{2}$, respectively $(\tfrac12 J)^{2} = -m^{2}$. Values have half-integer weights: $\tfrac12 B\Lambda = \tfrac12\Lambda$ for $\Lambda = \tfrac12(1 + B)$, and $(\tfrac12 J)^{2} = -\tfrac14$. The slot operators are those of Premise \claimref{standard-model.slot-module-hypothesis}, the composite space $V = \Lambda^{\bullet}(\C^{2} \oplus W)$ with slot number $n$ and pair number $k$ (numbers read in $\mathrm{span}\{1, I_{4}\}$), its particle half $V_{+}$ the states with $n + k$ even (Theorem \claimref{synthesis.cpt-closure-forces-slot-module-and-chirality}(4)).
\begin{enumerate}
\item[(i)] \emph{(Floor slots have weight zero; proved.)} Every element of $F$ commutes with every element of the even base algebra $\Cl^{+}(2,4)$, and every element of $F_{\C}$ with every element of $\Cl^{+}(1,3)$. So under the no-spectator premise (\claimref{standard-model.no-spectator-slots}: the slot operators lie in $F_{\C}$) every slot operator, the Klein-twisted ones included, is invariant under every Lorentz rotor: its rotation weight and its boost weight are zero.
\item[(ii)] \emph{(Spectator slots are vectors; no operator acted on by conjugation has half-integer weight; proved.)} A slot operator $s = v_{k}g$ with $g$ a base vector (Theorem \claimref{synthesis.even-slots-need-a-spectator-generator}(iv)) has the weights of $g$: boost weight $+1$, $-1$ for $g = \gamma_{0} \pm \gamma_{3}$ and $0$ for $g \in \{\gamma_{1}, \gamma_{2}, e_{+}, e_{-}\}$; rotation weight $1$ for $g \in \{\gamma_{1}, \gamma_{2}\}$ and $0$ for $g \in \{\gamma_{0}, \gamma_{3}, e_{+}, e_{-}\}$. In general the rotor of the turn by $2\pi$ is $J^{2} = -1$, so its adjoint action is the identity on every element of every algebra containing the base: an operator on which the rotors act by conjugation has integer weights. Half-integer weights occur for values, and for operators only where the rotation is implemented by an automorphism that is not conjugation by the base's rotor (the mode operators of a field whose values are rotated from one side); the store gives the slot operators no such action.
\item[(iii)] \emph{(The floor's grading is not a rotation of the base; proved.)} Among the $2^{16}$ basis blades of the algebra generated by the base and the floor, exactly $64$ anticommute with all ten generators of $F$: the $32$ odd blades of the base and the $32$ products of $P_{F}$ with an even blade of the base. None lies in $\Cl^{+}(2,4)$, so no rotor of the base implements the grading of $F$. Inside $F$ the grading is $\operatorname{Ad}(P_{F})$, the product of the five mode parities (the half turn in every mode plane of Theorem \claimref{synthesis.univalence-from-even-stationary-dynamics}(1)), which negates all ten generators, with $P_{F}^{2} = 1$; the turn by $2\pi$ fixes them.
\item[(iv)] \emph{(Univalence on the composite space; proved.)} Let $u$ be an involution of $V$ that commutes or anticommutes with each of the ten creation and annihilation operators, with sign $\sigma_{s}$ for the slot operators and $\sigma_{p}$ for the pair operators. Then $u = \pm\sigma_{s}^{n}\sigma_{p}^{k}$, and on $(V_{+}, V_{-})$ its eigenvalue multiplicities are: $(16|0, 16|0)$ for $(\sigma_{s}, \sigma_{p}) = (+,+)$; $(8|8, 8|8)$ for $(-,+)$ and for $(+,-)$; $(16|0, 0|16)$ for $(-,-)$. Under the reading (W), that each of the thirty-two states labels one Weyl component of a spinor field, whose values a rotor multiplies from the left (the reading of Theorem \claimref{synthesis.slot-module-light-ray-arrays-are-weyl-components}), the turn by $2\pi$ is $-1$ on every component, so $u$ is constant and $\sigma_{s} = \sigma_{p} = +1$: slot and pair creation commute with the turn by $2\pi$ and have integer rotation weight in every realisation of $V$, not only in the tower's. A slot operator of half-integer weight would make eight of the sixteen components of the particle half fields of integer spin, or all sixteen of the conjugate half.
\item[(v)] \emph{(Field-level conditions do not see the slot statistics; proved.)} The slot modules $F^{(b)} = \Lambda^{0}\C^{2} \oplus b\,\Lambda^{1}\C^{2} \oplus \Lambda^{2}\C^{2}$ with $b = 1$ and $b = 3$ both have a unique vacuum and CPT halvings commuting with the gauge group and with the slot and pair numbers whose particle half is anomaly-free, meaning the four conditions of Fact \claimref{standard-model.imported-anomaly-coefficients} (four each, and the same counts with the cubic colour condition added, counting both signs and both lines of the neutral block; none for $b = 2$); under (W) each labels spinor fields only. $F^{(1)}$ is the exterior algebra of the doublet and $F^{(3)}$, of graded dimension $(1, 6, 1)$, is not. So no condition on the fields that holds for spinor fields valued in an arbitrary anomaly-free, CPT-closed representation, the spin-statistics connection of Theorem \claimref{synthesis.wedge-reflections-compose-to-the-two-pi-rotor-so-geometric-modular-conjugations-give-interacting-spin-statistics}(v) among them, implies that the slot module is fermionic. In a Clifford system every product of two odd generators is even.
\end{enumerate}
\emph{Consequence.} The spin of the slot operators does not give the slot statistics, and under the reading (W) cannot: where the store gives the slot operators an algebraic home their rotation and boost weights are zero (i) or a vector's (ii), in every realisation consistent with (W) they are integers (iv), and the grading for which they are odd is not the turn by $2\pi$ (iii). The identity "turn by $2\pi$ equals the Bose-Fermi grading" of the stored spin-statistics results concerns fields with values in a spinor ideal and their exchange at spacelike separation; applied to the slot operators it would make them even. The fermionic slot module remains what Theorem \claimref{synthesis.cpt-closure-forces-slot-module-and-chirality}(3) makes it, a consequence of clause (G) and CPT closure, and by (v) clause (G) (or the Fock clause of Theorem \claimref{synthesis.fock-slot-module-is-cpt-closed-only-over-one-doublet}) cannot be replaced by a spin-statistics argument for the fields.

\emph{Reading (argued, not proved).} Under (W) the anticommutation relations of the slot and pair operators are relations among operators on the label space of the fields, of the same kind as the relations among the generators of the spacetime algebra acting on a spinor's values; they are not exchange relations of quanta. An operator on the label space acts on the algebra of the sixteen Fermi fields through bilinears in the fields, which are even for the Bose-Fermi grading and have integer weight, so the derived exclusion on the label space and the spin-statistics connection of the fields do not conflict and neither implies the other. Transport-absent.

## technical
The run of ideas tested here is that the slots of a composite might be fermionic because the slot operators carry spin one half, as a spin-statistics theorem would then require. The slot operators have two algebraic homes in the store: the composite's own floor of five rungs (the no-spectator premise), and the floor with one generator borrowed from the conformal base. In the first every slot operator commutes with every rotor of the base, since rung vectors are orthogonal to the base and a bivector commutes with any vector orthogonal to its plane; the unit $I_{4}$ of the complexified floor commutes with the Lorentz bivectors. In the second the slot operator rotates as the borrowed vector does, with weights $0$ and $\pm 1$. More generally, where a rotor acts on operators by conjugation, the rotor of the full turn is $-1$, which conjugation does not see: half-integer weight is a property of values in a one-sided ideal, never of an operator acted on by conjugation. The grading for which the slot and pair operators are odd is conjugation by the floor's pseudoscalar, a half turn in each of the five mode planes, and no rotor of the base implements it.

Independently of the tower, read the thirty-two states as labels of Weyl components. Then the full turn is $-1$ on all of them, and an operator that changes the slot number maps a spinor field's label to a spinor field's label, so it commutes with the full turn. If slot creation were odd under the full turn, half of the particle half (the doublets, or the singlets) would be fields of integer spin; if slot and pair creation both were, the antiparticles would have the opposite univalence to the particles. So the slot operators have integer rotation weight in any realisation. Finally, the conditions that concern the fields (spinor fields are Fermi fields, the particle half is anomaly-free and CPT-closed) hold equally for the slot module with three doublets and one vacuum, which is not an exterior algebra; the statistics of the slot module is fixed by the generation clause (G) or the Fock clause together with CPT closure, as already stored, and not by spin.

## lay
A natural hope is that the "slots" in the series' account of quarks and leptons obey the exclusion principle for the same reason electrons do: because they have spin one half. This result shows that the hope fails, and why. The operations that fill a slot do not turn when space is rotated (or, in a variant construction, they turn the way an arrow does), so they do not have spin one half. In fact no operation that turns one spin-half particle type into another can have spin one half (as long as the slots are labels of particle types, which is how the series reads them); only the particles' own wave values do. The exclusion rule for slots is real, but it is a rule about how the list of particle types is organised, like the rules obeyed by the basic directions of space in the algebra, not a rule about swapping two particles. It follows from other assumptions already recorded (one empty state, one kind of slot quantum, particles matched with antiparticles), and the spin argument can neither replace those assumptions nor contradict them.

## one-liner
Slot operators have rotation and boost weight zero inside the composite's floor and a vector's weights with a spectator generator, the adjoint action of the turn by $2\pi$ is trivial, and the grading they are odd for is the floor's pseudoscalar, not that turn; assuming every state labels a Weyl component (the reading (W)), they have integer weight in any realisation, and one-doublet and three-doublet slot modules pass every field-level condition alike, so spin-statistics does not give the slot statistics, which stays a consequence of clause (G) and CPT closure.
