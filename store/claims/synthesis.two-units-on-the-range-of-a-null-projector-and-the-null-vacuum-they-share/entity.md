---
id: synthesis.two-units-on-the-range-of-a-null-projector-and-the-null-vacuum-they-share
kind: claim
version: 1
title: 'The two units on the range of a null projector, and the null vacuum they share'
status: proved
region: synthesis
subject: quantum-fields
tags: [null-directions, pseudoscalar-and-centre, car-algebra, chirality]
proposed_by:
  kind: ai
  session: 2026-12-09-promising
ai_involved: 'yes'
credit:
- name: Leon Butler
  role: direction (the decision of 4 December 2026 on the unit of the massive Dirac field in the even form, the audit and its attack items)
- name: Claude Fable 5.2
  role: proposal, proof and drafting
  source: run 2026-12-09-promising
review: draft
about:
- obj.hawking.continuum-mode-space
derivations:
- name: main
  uses:
  - synthesis.massless-frequency-sign-relative-to-i4-is-not-the-chirality@1
  - synthesis.canonical-part-of-a-spinor-on-a-null-plane@1
  - synthesis.null-vacuum-on-a-horizon-generator@1
  proof: proof-main.tex
checked_by:
- kind: proof
  derivation: main
- kind: check
  ref: check.py::check_the_two_units_agree_on_one_half_of_a_null_range_and_are_opposite_on_the_other
- kind: check
  ref: check.py::check_left_i4_reverses_the_mass_and_right_i_sigma3_keeps_it
- kind: check
  ref: check.py::check_right_i4_on_the_bispinor_ideal_is_right_i_sigma3_on_the_even_field
- kind: check
  ref: check.py::check_the_null_vacuum_symbols_differ_but_the_covariance_does_not_contain_the_unit
- kind: check
  ref: check.py::check_a_symbol_not_commuting_with_gamma_is_not_gauge_invariant_for_the_other_unit
lineage:
  motivated_by:
  - synthesis.gauge-covariance-of-the-generator-field-and-of-the-hadamard-scaling-limit
  - synthesis.massless-frequency-sign-relative-to-i4-is-not-the-chirality
  - field-theory.second-quantisation
extraction:
  open_problem: op.massive-dirac-unit-audit
  note: >-
    Filed against op.massive-dirac-unit-audit, attack item 2 (the relation of the null vacuum kernel's unit
    to the field's unit on the range of the null projector), because the restatements of the audited results
    need it: the stored chain writes the restricted kernels of the massive Dirac field with the unit I_4 on
    the generator field's values, and the restatement with right multiplication by I sigma_3 keeps the stored
    conclusions only because the null vacuum is the same state for both units (clause (iv)). Clause (i)
    extends to the range of every null projector, and clause (ii) to the massive field, what
    synthesis.massless-frequency-sign-relative-to-i4-is-not-the-chirality (ii) and
    field-theory.second-quantisation (4) hold for massless modes; the mass reversal of clause (ii) is the
    computation recorded in the extraction note of
    synthesis.gauge-covariance-of-the-generator-field-and-of-the-hadamard-scaling-limit and in
    store/conventions.md ("Where the unit stands"), here with an exact check on plane waves. Clause (iii)
    reconciles the rule of 1 November 2026 (on a massive Dirac line the unit is the right unit x -> x I_4,
    a coefficient in front of the product) with the decision of 4 December 2026 (on the even field the unit
    is right multiplication by I sigma_3): under psi -> psi (1 + gamma_0)(1 + sigma_3)/2 they are the same
    map. Kill conditions registered before computing, none fired: (k1) the relation of the two units on the
    range is not a fixed involution (it depends on the null direction, the gauge or the state); (k2) the
    null vacuum built with one unit is not the null vacuum built with the other. What is weaker than a naive
    reading: the classes of gauge-invariant quasi-free states for the two units are different (clause (v)),
    so a stored statement quantified over gauge-invariant states of the massive field is a statement with
    the unit R_{I sigma_3} and is not valid as written with L_{I_4} for states whose symbol does not commute
    with Gamma. What the result does not settle: the reading of any particular stored result (the audit's
    table does that); whether the generator theory's own results that use left multiplication by I_4 on the
    values geometrically (the rotation about the generator as the phase e^{I_4 theta/2}, the continued
    boost) are to be restated for the massive field, where that left multiplication is a helicity phase
    relative to the field's unit and not a scalar (noted already in
    synthesis.h-e-on-the-eternal-hole-from-the-hadamard-condition-in-a-kruskal-gauge). Prior art, cited from
    memory and not premises: D. Hestenes, 1967 and later, for the even form of the Dirac equation and its
    unit; H. Araki, 1971, for quasi-free states of the self-dual CAR algebra and their covariance
    operators, of which clauses (iv) and (v) are elementary instances proved here. No novelty is claimed.
    Decisions for the maintainer: (1) whether conventions.md, "Where the unit stands", cites this result for
    the relation of the rule of 1 November to the decision of 4 December; (2) whether the audited results'
    notes cite it. Ledger: transport-absent.
---

## formal
Work in $\Cl(1,3)$, $\gamma_{0}^{2} = 1$, $\gamma_{i}^{2} = -1$, $I_{4} = \gamma_{0}\gamma_{1}\gamma_{2}\gamma_{3}$, $\sigma_{3} = \gamma_{3}\gamma_{0}$, $I\sigma_{3} = I_{4}\sigma_{3} = \gamma_{2}\gamma_{1}$. Spinors are even multivectors $\psi \in \Cl^{+}(1,3)$ (real dimension $8$) with the Euclidean form $(X, Y) = \langle X^{\dagger}Y\rangle_{0}$, $X^{\dagger} = \gamma_{0}\tilde X\gamma_{0}$; $L_{X}\psi = X\psi$, $R_{X}\psi = \psi X$, and $\Gamma\psi = I_{4}\psi I\sigma_{3}$ as in Theorem \claimref{synthesis.massless-frequency-sign-relative-to-i4-is-not-the-chirality}(ii), by which $\Gamma^{2} = 1$ and $L_{I_{4}} = -\Gamma R_{I\sigma_{3}}$. For a null vector $a$ with $a\cdot\gamma_{0} \neq 0$ let $\Lambda(a) = a\gamma_{0}/(2a\cdot\gamma_{0})$ and $V_{\Lambda} = \Lambda(a)\Cl^{+}(1,3)$, the range of the projector of a null direction (the canonical part on a null plane, Theorem \claimref{synthesis.canonical-part-of-a-spinor-on-a-null-plane}(i) to (iii)). The massive Dirac field in the even form is $D\psi\,I\sigma_{3} = m_{0}\psi\gamma_{0}$, $D = g^{\mu}D_{e_{\mu}}$, $D_{a}\psi = a\cdot\nabla\psi + \tfrac12\Omega(a)\psi$, on a gravitational field $(\hb, \Omega)$, $g^{\mu} = \hb^{T}(e^{\mu})$ (on the flat field $D = \nabla$).
\begin{enumerate}
\item[(i)] \emph{(The two halves; proved, computed.)} $\Gamma$ is symmetric for $(\cdot,\cdot)$ and commutes with $R_{I\sigma_{3}}$ and with $L_{X}$ for every even $X$; so every $V_{\Lambda}$ is the orthogonal sum of $V_{\Lambda}^{\pm} = \{\psi \in V_{\Lambda} : \Gamma\psi = \pm\psi\}$, each invariant under both units and of real dimension $2$. On $V_{\Lambda}^{-}$, $L_{I_{4}} = R_{I\sigma_{3}}$; on $V_{\Lambda}^{+}$, $L_{I_{4}} = -R_{I\sigma_{3}}$. The two units are two different complex structures on $V_{\Lambda}$: they agree on one half and are opposite on the other.
\item[(ii)] \emph{(The mass tells them apart; proved.)} If $\psi$ solves the equation of mass $m_{0}$, then $I_{4}\psi = \psi I_{4}$ and $\Gamma\psi$ solve the equation of mass $-m_{0}$, and $\psi I\sigma_{3}$ solves the equation of mass $m_{0}$. For plane waves $\psi_{0}e^{-I\sigma_{3}p\cdot x}$ on the flat field, $Q(p) = m_{0}^{2}$, the amplitudes form the space $\{\psi_{0} : p\psi_{0} = m_{0}\psi_{0}\gamma_{0}\}$ of real dimension $4$, which for $m_{0} > 0$ meets the space of mass $-m_{0}$ in zero. So for $m_{0} > 0$ the unit of the field is $R_{I\sigma_{3}}$, the charge phase is $\psi \mapsto \psi e^{I\sigma_{3}\theta}$, and neither $\psi \mapsto \psi e^{I_{4}\theta}$ nor the projections $\tfrac12(1 \pm \Gamma)$ preserve the solutions; at $m_{0} = 0$ all of them do. The canonical part $\Lambda\psi$ on a null plane is free data for every mass (Theorem \claimref{synthesis.canonical-part-of-a-spinor-on-a-null-plane}(iv)), so on the generators both units and both halves are defined for every mass; what the mass fixes is which unit is carried there by the field.
\item[(iii)] \emph{(The right unit of the bispinor form; proved, computed.)} Let $q = \tfrac12(1 + \sigma_{3})$ and $w = (1 + \gamma_{0})q$. Then $\psi \mapsto \psi w$ is a real-linear bijection of $\Cl^{+}(1,3)$ onto the left ideal $\Cl(1,3)q$ (real dimension $8$) commuting with every left multiplication, with $(\psi I\sigma_{3})w = (\psi w)I_{4}$ and $(\psi\gamma_{0})w = \psi w$. So $D\psi\,I\sigma_{3} = m_{0}\psi\gamma_{0}$ holds if and only if $(R_{I_{4}}D - m_{0})(\psi w) = 0$, the sign of the stored Dirac line $S(k) = (k - m)^{-1}$ and of the stored bulk kernels (with $(1 - \gamma_{0})q$ in place of $w$ the sign of $m_{0}$ is reversed, and the unit is carried in the same way): the right unit $R_{I_{4}}$ on values that are not even, the unit of the stored bispinor kernels and of a massive Dirac line, is $R_{I\sigma_{3}}$ on the even field, for every mass. On the ideal $L_{I_{4}} \neq R_{I_{4}}$: $I_{4}(\psi w) = -((\Gamma\psi)w)I_{4}$.
\item[(iv)] \emph{(One null vacuum; proved.)} Let $V$ be a finite-dimensional real inner product space with two commuting orthogonal complex structures $j_{1}, j_{2}$ (here $V = V_{\Lambda}$, $j_{1} = R_{I\sigma_{3}}$, $j_{2} = L_{I_{4}}$), $\mathfrak{h}_{\R} = L^{2}(\R, du)\otimes L^{2}(\R^{2}, d^{2}y)\otimes V$ as a real Hilbert space, and $\mathfrak{A}$ the algebra generated by real-linear, self-adjoint $B(f)$, $f \in \mathfrak{h}_{\R}$, with $\{B(f), B(g)\} = 2(f, g)$, its numbers read in $\mathrm{span}\{1, I_{4}\}$ (the scalars of an abstract algebra, conventions U1). For $j \in \{j_{1}, j_{2}\}$ put $a_{j}(f) = \tfrac12(B(f) + I_{4}B(jf))$; then $\mathfrak{A}$ is the continuum mode space $\CAR(\mathfrak{h}_{\R}, j)$ of Theorem \claimref{synthesis.null-vacuum-on-a-horizon-generator} with unit $j$, $P_{j} = j\,d/du$, and null vacuum $\omega_{0}^{j}$ of symbol $S_{j} = \chi_{(-\infty,0)}(P_{j})$. Then $S_{j_{2}} = S_{j_{1}}$ on the half where $j_{2} = j_{1}$ and $S_{j_{2}} = 1 - S_{j_{1}}$ on the half where $j_{2} = -j_{1}$, and
\[
\omega_{0}^{j_{1}} = \omega_{0}^{j_{2}}, \qquad \omega_{0}^{j}(B(f)B(g)) = (f, g) + I_{4}\,(f, \mathsf{H}g), \quad \mathsf{H} = \frac{d}{du}\Bigl(-\frac{d^{2}}{du^{2}}\Bigr)^{-1/2}\otimes\id ,
\]
in which no unit of $V$ appears. The null vacuum of a generator is one state of the algebra of the real fields; the two units only name differently which of $a$, $a^{*}$ is the annihilator on the half where they are opposite.
\item[(v)] \emph{(Gauge invariance and symbols; proved, computed.)} A $j_{1}$-gauge-invariant quasi-free state with symbol $S$ has $\omega(B(f)B(g)) = (f, g) - I_{4}(f, Cg)$, $C = j_{1}(1 - 2S)$. It is $j_{2}$-gauge-invariant if and only if $S$ commutes with $j_{1}j_{2}$ (for $V_{\Lambda}$: with $\Gamma$); its $j_{2}$-symbol is then $S$ on the half where the units agree and $1 - S$ on the other. If $S$ does not commute with $j_{1}j_{2}$, the state has nonzero pair functions $\omega(a_{j_{2}}(f)a_{j_{2}}(g))$ and no $j_{2}$-symbol.
\end{enumerate}
\emph{Consequence for the stored chain (argued).} A state of the massive Dirac field invariant under the charge phase restricts to the generators of a null hypersurface as a state gauge-invariant for $R_{I\sigma_{3}}$ on $V_{\Lambda}$; for $m_{0} > 0$ the massive vacuum of the flat field is of this kind, and $\psi \mapsto \psi e^{I_{4}\theta}$ is not a map of its field algebra, since it does not preserve the solutions. A stored statement that such a restriction is $W_{0}\otimes\id_{K}$ plus bounded and smooth kernels, $K = L^{2}(\R^{2}, d^{2}y)\otimes V_{\Lambda}$, is therefore a statement with the unit $R_{I\sigma_{3}}$ on $V_{\Lambda}$; read with $L_{I_{4}}$ it holds only for remainders commuting with $\Gamma$, by (v). Its conclusions that name only the state (the scaling limit is the null vacuum, the local form of (N$_{+}$), the KMS property of the restriction to a half-generator for the dilations, which do not contain the unit) are the same for both units, by (iv). At $m_{0} = 0$ either unit may be used throughout.

\emph{Scope.} These are identities of $\Cl(1,3)$ and of the algebra of one generator; they assume no premise. Not shown: anything about a particular stored result, each of which is to be read against (i) to (v) separately. Transport-absent.

## technical
The store's field theory uses the pseudoscalar $I_{4}$ as its unit, and Hestenes' form of the massive Dirac field, an even multivector field with $D\psi\,I\sigma_{3} = m_{0}\psi\gamma_{0}$, has the right factor $I\sigma_{3}$ as its unit. Since 4 December 2026 the conventions record that for $m_{0} > 0$ only the second is a unit of the field. This result states how the two are related where the stored horizon results use them, on the four real dimensions that a spinor contributes to a null hypersurface.

On even spinors the two units commute, and their product, up to sign the chirality $\Gamma$, splits the range of the projector of every null direction into two halves of two real dimensions. On one half left multiplication by $I_{4}$ equals right multiplication by $I\sigma_{3}$; on the other they are opposite. Multiplication by $I_{4}$, and $\Gamma$, turn a solution of mass $m_{0}$ into one of mass $-m_{0}$, so for a massive field neither the $I_{4}$ phase nor the split is kept by the equation, while right multiplication by $I\sigma_{3}$ is. A bispinor form of the field, with values in a left ideal that are not even, is related to the even form by a fixed right factor, and under it the right unit $x \mapsto xI_{4}$ of the stored bispinor kernels is exactly Hestenes' unit: the stored rule for a massive Dirac line and the decision of 4 December say the same thing.

For the states on a generator the result is that the difference is one of names. The null vacuum built with either unit is the same state of the algebra of the real fields; its two-point function is the inner product plus the Hilbert transform along the generator, with no unit of the spinor values in it. On the half where the units are opposite, the annihilation operator of one description is the creation operator of the other. The classes of gauge-invariant quasi-free states do differ: a state invariant under the charge phase is invariant under the $I_{4}$ phase only if its symbol commutes with $\Gamma$, and then its symbol in the second description is $S$ on one half and $1 - S$ on the other.

So a stored statement about the restriction of charge-invariant states of the massive field to a null hypersurface is a statement with Hestenes' unit on the spinor values, and its conclusions that name only the limit state are unchanged. The algebra of clauses (i) and (ii) restates, for the range of a null projector and for a massive field, what the store holds for massless modes; clauses (iii) to (v) are elementary and standard (the uniqueness of a Fock state, the particle-hole exchange of a symbol), and no novelty is claimed.

Ledger: transport-absent.

## lay
Quantum fields need an imaginary unit, something that squares to minus one. In geometric algebra there is more than one candidate. The series uses the volume element of spacetime. Hestenes' way of writing the electron's equation uses instead a rotation plane, applied on the other side of the field. For a particle without mass either choice works. For a particle with mass only the second does: the first one turns an electron of mass $m$ into a solution with mass $-m$.

Many stored results describe an electron field near a horizon by what it deposits on the light rays that make up the horizon, and there they write the unit as the volume element. This result works out exactly how the two units compare on the light rays. The part of the field that crosses a light ray has four real components. On two of them the two units are the same; on the other two they are opposite.

The main finding is that the state those results care about, the emptiest state seen along a light ray, does not depend on which unit is used. The two descriptions disagree only about a name: on the half where the units are opposite, what one calls a particle the other calls a hole. Statements about that state, such as the temperature an accelerated observer sees, are untouched. What does depend on the choice is which other states count as charge-symmetric, and for a massive field the right choice is Hestenes'.

## one-liner
On the range of the projector of a null direction left $I_{4}$ and right $I\sigma_{3}$ agree on one two-dimensional half and are opposite on the other; $I_{4}$ and $\Gamma$ reverse the mass, so for $m_{0} > 0$ the unit is $R_{I\sigma_{3}}$, which is the right unit $R_{I_{4}}$ of the bispinor form; the null vacuum of a generator is the same state for both units, while a charge-invariant symbol $S$ is $I_{4}$-invariant only if it commutes with $\Gamma$, and then reads $S$ on one half and $1 - S$ on the other.
