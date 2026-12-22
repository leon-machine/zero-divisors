---
id: synthesis.mirror-stress-sources-the-shared-connection-with-this-towers-sign-in-both-readings
kind: claim
version: 1
title: 'The mirror sources a shared connection with this tower''s sign in both readings'
status: proved
region: synthesis
subject: dark-matter
tags: [mirror-sector, frozen-point, curvature-and-field-equations, tractors]
proposed_by:
  kind: ai
  session: 2026-12-22-helicity-three-halves
ai_involved: 'yes'
credit:
- name: Leon Butler
  role: direction
- name: Claude Opus 5.6
  role: proposal, proof and drafting
  source: run 2026-12-22-helicity-three-halves
review: draft
about:
- obj.synthesis.gtg-flat-spacetime-gauge-fields
derivations:
- name: main
  uses: []
  proof: proof-main.tex
checked_by:
- kind: proof
  derivation: main
- kind: check
  ref: check.py::check_both_readings_carry_this_towers_covariant_derivative
- kind: check
  ref: check.py::check_the_frozen_point_functional_is_the_same_in_both_readings
- kind: check
  ref: check.py::check_the_reversed_field_has_this_towers_einstein_form
- kind: check
  ref: check.py::check_the_stress_form_of_each_kind_of_matter_is_the_same
- kind: check
  ref: check.py::check_the_scalar_equation_is_the_same
lineage:
  motivated_by:
  - synthesis.frozen-point-unique-for-the-field-space-connection
  - synthesis.decay-through-the-shared-metric-heats-a-mirror-copy-equally-and-the-stage-dilutes-earlier-deposits
  - dark-matter.mirror-tower-copy-one
  - dark-matter.p1-single-frozen-point
extraction:
  open_problem: op.reversal-pair-shared-connection
  note: >-
    Filed against op.reversal-pair-shared-connection, which asks which of the two stored readings of a shared
    connection holds for a tower of reversed signature (the frozen point with its sign changed, or the frame
    reversed), or whether any stored result depends on it, and with what sign and weight the mirror's stress
    is a source and at what rate the mirror is fed. Answer: the readings differ by
    the sign of every vector of the six dimensions, which no connection, functional, metric or stress form
    sees; the time orientation of the frame, on which clause (P1b) may bear, is not examined. The covariant
    derivative, the value of the frozen-point functional, the Einstein form, the stress form of each kind of
    stored matter and the scalar field equation are the same in both and equal to this tower's. Kill
    conditions fixed before the computation: the two readings give different signs (did not fire); a reading in
    which the mirror's radiation and its matter enter with different signs (did not fire: the stress form
    enters whole). That the two towers share one connection stays the hypothesis it was, the metric clause of
    Premise P1, and equal strength of the coupling stays its normalisation clause. The setting is
    self-contained: the two readings are those of the Remark of the stored uniqueness result, restated here
    and checked, not pinned. That general relativity does not see the overall sign of the metric is textbook;
    what is particular to the store is the pair of readings of the frozen point and the use for the mirror.
    Prior art, not premises, all from memory: A. D. Linde 1988 and D. E. Kaplan and R. Sundrum 2005 for a
    second sector of opposite energy that cancels the vacuum term, the third possibility named in the Reading.
    Ledger: transport-absent.
---

## formal
\emph{The two readings (self-contained).} Let $(\hb, \Omega)$ be a torsion-free gravitational field on flat spacetime (Definition \claimref{obj.synthesis.gtg-flat-spacetime-gauge-fields}), $g_{\mu} = \hb^{-1}(e_{\mu})$, $\ip{x}{y}$ the product of $\R^{2,4}$, $\nO$, $\nInf$ null with $\ip{\nO}{\nInf} = 1$, orthogonal to spacetime, $\rho \neq 0$, $\Lambda = 6\rho$, $I = \nInf + \rho\,\nO$, $V = \nO - \tfrac{3}{\Lambda}I$, and $A(a) = \Omega(a) - (\nInf - \rho\,\nO) \wedge \hb^{-1}(a)$, acting on vectors by $D_{a}v = a \cdot \nabla v + A(a) \times v$. The \emph{reversed tower} has the same vectors with the product $\ip{x}{y}' = -\ip{x}{y}$, so its algebra is $\Cl(4,2)$, its spacetime $\Cl(3,1)$ and its derived metric $g' = -g$; its own labels are written with a prime, and its constructions are the ones above made with its own product: a null pair with $\ip{\nO'}{\nInf'}' = 1$, a canonical tractor $X' = \nO'$, $\Lambda' = 6\rho'$, $I' = \nInf' + \rho'\nO'$, $V' = X' - \tfrac{3}{\Lambda'}I'$ and $A'(a) = \Omega'(a) - (\nInf' - \rho'\nO') \wedge \hb'^{-1}(a)$. \emph{Reading 1}: $\nO' = \nO$, $\nInf' = -\nInf$, $\hb'^{-1} = \hb^{-1}$. \emph{Reading 2}: $\nO' = -\nO$, $\nInf' = \nInf$, $\hb'^{-1} = -\hb^{-1}$. In both $\Omega' = -\Omega$ as an element and $\rho' = -\rho$. Reading 1 is the first form of the stored Remark. The second form there keeps the frame, and its covariant derivative is this tower's conjugated by $I_{4}$; Reading 2 absorbs that element by reversing the frame, which changes neither $g'$ nor the functional. Reading 2 is Reading 1 with every vector of the six dimensions multiplied by $-1$, the conjugation by the pseudoscalar $I_{6}$, which fixes every bivector and so every connection. The readings differ in the signs of $X'$, $I'$, $V'$ and the frame, and in nothing else; the reversed frame has the opposite time orientation. For each tower the frozen-point functional is $Q(I)^{-1}\int\epsilon(I, V, F, F)$ with its own $Q$ and field strength $F$, $\epsilon(I, V, F, F)$ being the coefficient of $I \wedge V \wedge F \wedge F$ along one fixed element of grade six.
\begin{enumerate}
\item[(i)] \emph{(One covariant derivative; proved.)} In both readings $A' = -A$ as an element and $A'(a) \times' v = A(a) \times v$ for every vector $v$, the commutator product on each side taken in its own algebra. In Reading 1 $I' = -I$ and $V' = V$; in Reading 2 $I' = I$ and $V' = -V$. In both $I'$ is parallel, $Q'(I') = \Lambda'/3 = -Q(I)$, and $D_{a}V' = \hb'^{-1}(a)$.
\item[(ii)] \emph{(One functional; proved.)} In both readings the frozen-point functional of the reversed tower has, for every connection, the same value as this tower's: $\epsilon(I', V', F', F')$ and $Q'(I')$ both change sign. The fixed element is this tower's. Along the reversed tower's own element $e_{0}' \cdots e_{5}'$ ($e_{4}' = \nO' + \tfrac12\nInf'$, $e_{5}' = \nO' - \tfrac12\nInf'$, the spacetime vectors unchanged), whose orientation is the opposite in both readings, the value is the negative, in both. So (ii) compares the readings with each other; the sign of a source is not read from it.
\item[(iii)] \emph{(One Einstein form; proved.)} The symmetric form $E(a, b) = \hb^{-1}(a) \cdot \mathcal{G}(\hb^{-1}(b))$, made with the product and the torsion-free connection of either tower, is the same, while the scalar $\mathcal{R}$ changes sign; and $\Lambda' g' = \Lambda g$. So the left side of the field equation in the form
\[
E(a, b) + \Lambda\,g(a, b) = -8\pi G\,t(a, b), \qquad t(a, b) = \hb^{-1}(a) \cdot T(\hb^{-1}(b)) ,
\]
which is clause (f) of the Definition, is the same whether it is written in this tower's labels or in the reversed one's.
\item[(iv)] \emph{(One stress form, entering whole; proved for the kinds of matter listed.)} Let the matter be a perfect fluid, a scalar field with a mass, a Maxwell field, or a vacuum term, each written in the usual form of the signature it lives in, with the same field values, the same mass, density and pressure, and energy positive in its own frame. Then the form $t$ is the same for $g$ and for $g' = -g$. So for a tower of reversed signature that shares the connection with this one with the same constant $G$, and whose matter is of these kinds with positive energy, the field equation read by this tower is
\[
E(a, b) + \Lambda\,g(a, b) = -8\pi G\,\bigl(t(a, b) + t'(a, b)\bigr) ,
\]
in both readings, with $t'$ the reversed tower's stress form: sign plus, weight one, for its dust and for its radiation alike. A vacuum energy density of the reversed tower that is positive in its own frame enters with the sign of one of this tower. The sign is not produced by the reversal: it is that of the equation each tower would obey alone, clause (f) with $G > 0$ and energy positive in its own frame, with the two matter functionals added and no cross term. What is proved is that neither reading introduces a sign.
\item[(v)] \emph{(One scalar equation; proved.)} The equation of a scalar field with mass $m$ and curvature coupling $\xi_{R}$ on the shared field is the same equation for the two towers, in both readings.
\end{enumerate}
\emph{Reading (argued).} \emph{What this settles.} The two readings are two ways of labelling one structure, and no stored result can depend on the choice through the connection, the functional, the source or the coupling of a scalar field to the scalar $\mathcal{R}$. That the reading with the frame reversed also reverses the time direction of the frame does not matter for the source, since $t(u, u)$ is even in $u$; its bearing on the orientation clause (P1b) of Premise \claimref{dark-matter.p1-single-frozen-point} is not examined. The unit share of the mirror in the dark total (Theorem \claimref{dark-matter.mirror-tower-copy-one}) keeps the sign it assumes, and hypothesis (G) of Theorem \claimref{synthesis.decay-through-the-shared-metric-heats-a-mirror-copy-equally-and-the-stage-dilutes-earlier-deposits}, that a source of no tower feeds equal towers at equal rates, holds for the decay of a homogeneous oscillation of $\mathcal{R}$ into scalar fields in both readings, given the equal parameters it already assumes: the field equation is one equation, and a rate is a function of its coefficients. So the requirement that a cold mirror puts on the agent of reheating stands as stated on \claimref{pred.no-dark-radiation}, and for decay into scalar fields the reversed signature does not relax it; for gauge fields, through the trace anomaly of the couplings, and for Dirac fields the same is expected and not computed. Clauses (iii) to (v) are the textbook fact that general relativity does not see the overall sign of the metric; what is particular to the series is (i), (ii) and the use for the mirror. \emph{What stays assumed.} That the towers share one connection; that the constants $c_{r}$ of their frozen points are $\pm 1$, which is equal $G$ in this form; that the mirror's energy is positive in its own frame, which is read into its being a copy (the copy theorem fixes content and couplings, not the sign of the energy). Dirac matter is not in (iv): the even algebras of the two signatures are isomorphic and the stress is a form bilinear in even fields, so the same conclusion is expected (Theorem \claimref{dark-tower-matter.mirror-algebra}), but it is not computed here. \emph{The third possibility.} A sign $-1$ in front of the whole matter functional of the reversed tower relative to the gravitational one is not either reading; it would have to be put in. It would make the mirror's dust and radiation both repel, so that the mirror could not count as dark matter with share one, and it would make equal vacuum terms of the two towers cancel. The store cannot have both: a mirror that counts, or a mirror that cancels the vacuum term.

## technical
A tower of reversed signature is the same six-dimensional space with its product negated. An element of its algebra acts on vectors with the opposite sign, so the element $-A$ there is the covariant derivative that $A$ is here. The store had two readings of this sharing. In the first the null vector at infinity changes sign, the frozen point is $-I$ and the vector $V$ is unchanged; in the second the null vector at the origin changes sign, the frozen point is $I$, and $V$ and the frame are reversed. The frozen-point functional has one factor of $I$, one of $V$, two of $F$ and a prefactor $Q(I)^{-1}$: in the first reading $I$ and $Q(I)$ change sign, in the second $V$ and $Q(I)$ do, and, along one fixed element of grade six, the value is the same. The second reading is the first with every vector of the six dimensions reversed, which no connection sees.

The rest is the statement that Einstein's equation, written as an equation between symmetric forms, does not see the overall sign of the metric. The torsion-free connection of $-g$ is that of $g$; the Ricci form is the same, the scalar and the cosmological constant change sign with the metric, and the Einstein form is unchanged. The stress form of a fluid, a massive scalar field, a Maxwell field or a vacuum term with positive energy in its own frame is the same form in the two signatures. So neither reading introduces a sign: a reversed tower that shares the connection, has positive energy in its own frame and the same constant $G$ is a source with the sign of this tower's matter, for its dust, its radiation and its vacuum energy alike, and there is no reading in which its radiation and its matter enter differently. The equation of a scalar field with a curvature coupling is likewise one equation, so a decaying oscillation of the scalar curvature feeds the two at one rate when their parameters are equal.

## lay
The series contains a mirror copy of our tower of particles, whose spacetime has the roles of plus and minus in its geometry exchanged. Both share one gravitational field. The store had two ways of saying how they share it, and had not decided between them; it also had not checked whether, in either, the mirror's matter pulls on ours as ordinary matter does or pushes. This result shows that the two ways are two labellings of the same thing, and that neither of them brings in a change of sign: if the mirror's energy counts as positive, as ours does, and its gravity has the same strength, then its matter, its radiation and any energy of its empty space gravitate exactly as ours do. That is the behaviour the count of dark matter in the series relies on. It also narrows a loophole: for a source that decays through gravity into spinless particles, the exchanged signs cannot be what keeps the mirror cold in the early universe, because it feeds both copies alike when their parameters are equal. One could insist by hand that the mirror gravitates with the opposite sign, and then the energies of empty space in the two copies would cancel, which would be welcome, but its matter would then push instead of pull and could not be the dark matter. The computation covers fluids, light, a vacuum energy and spinless fields; electron-like fields are expected to behave the same way but were not computed.

## one-liner
In both readings of a connection shared with a tower of reversed signature, the functional, the Einstein form and the stress of fluids, scalar and Maxwell fields and vacuum energy are this tower's own, so neither reading introduces a sign, and the mirror gravitates with sign plus and weight one, given equal $G$ and energy positive in its own frame.
