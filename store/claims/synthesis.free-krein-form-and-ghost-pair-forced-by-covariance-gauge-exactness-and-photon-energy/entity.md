---
id: synthesis.free-krein-form-and-ghost-pair-forced-by-covariance-gauge-exactness-and-photon-energy
kind: claim
version: 1
title: 'Free Krein form and ghost pair forced by covariance, gauge exactness and photon energy'
status: proved
region: synthesis
subject: quantum-fields
tags: [gauge-fields, car-algebra, representation-theory, recovers-known-physics]
proposed_by:
  kind: ai
  session: 2026-12-04-top-problems
ai_involved: 'yes'
credit:
- name: Leon Butler
  role: direction (the instruction to turn the most built-upon premises into theorems by any sound route, standard physics included)
- name: Claude Fable 5.2
  role: proposal, proof and drafting
  source: run 2026-12-04-top-problems
review: draft
about:
- obj.field-theory.single-algebra-field
derivations:
- name: main
  uses:
  - field-theory.fock-space-maxwell-modes@5
  - synthesis.imported-maxwell-stress-spacetime-algebra@2
  proof: proof-main.tex
checked_by:
- kind: proof
  derivation: main
- kind: check
  ref: check.py::check_null_modes_carry_an_energy_form_equal_to_minus_the_square_of_the_polarisation
- kind: check
  ref: check.py::check_covariant_forms_at_a_null_momentum_are_the_metric_and_the_square_of_the_momentum
- kind: check
  ref: check.py::check_energy_form_fixes_the_multiple_of_the_metric_and_a_shear_removes_the_rest
- kind: check
  ref: check.py::check_gauge_exactness_forces_the_ghost_pair_and_the_charge
- kind: check
  ref: check.py::check_cohomology_is_the_fock_space_of_the_null_modes_with_their_energy_form
- kind: check
  ref: check.py::check_colour_invariant_form_is_unique_for_three_colours
lineage:
  motivated_by:
  - synthesis.krein-form-premise-indefinite-inner-product-for-gauge-fields
  - synthesis.self-adjoint-brst-charge-needs-a-krein-form-and-the-tower-supplies-the-ghosts
  - synthesis.quartet-homotopy-makes-gluon-and-massive-vector-physical-states-positive-at-every-number-of-quanta
  - synthesis.clifford-conjugation-is-the-twistor-adjoint-and-its-trace-form-is-the-one-particle-gupta-bleuler-form
  - synthesis.imported-brst-kugo-ojima-strocchi-and-gribov
extraction:
  open_problem: op.qft-non-abelian-gauge-fields
  note: >-
    Filed against op.qft-non-abelian-gauge-fields, attack item "whether the Krein-form premise can be derived or
    avoided" (recorded under op.qft-loops-and-renormalisation). The premise
    synthesis.krein-form-premise-indefinite-inner-product-for-gauge-fields is not used and no assumes edge is
    drawn: the three hypotheses (C), (E), (G) are named in the statement. The stored results on the free charge
    (the self-adjoint charge at a null momentum and the quartet homotopy) each carry an assumes edge to the
    premise, so they are not pinned either; the two facts needed from them (the image of k-perp under u -> k ^ u,
    the homotopy lemma) are proved again inside the proof, in a few lines each, so that this result's past cone
    holds no premise. Kill conditions registered before computing, none of which fired: the space of forms
    invariant under the stabiliser of a null momentum has dimension other than two; the shear removing the
    part along k fails to commute with the charge; the stress of the mode k eps is not a positive multiple of
    -Q(eps) or depends on the representative; a minimal ghost extension not isomorphic to clause (K2) exists;
    positivity of the physical space fails or needs an input the store lacks. Decisions for the maintainer.
    (1) Whether, given this result, the free clauses of the premise ((K1), (K2) and the free-charge part of
    (K4)) are restated as a definition with this theorem, the premise keeping only (K3) and the interacting
    charge; what becomes a theorem is the abstract triple (space, form, charge) up to a unique isomorphism,
    given (C), (E), (G), not the carrier (palatial polynomials, tower floors), and (G) is then the stated
    convention. (2) Whether the assumes edges from the two stored free-charge results to the premise are then
    dropped or repointed to this result: their clauses are computations in a form that is here forced, and constructed, not assumed; the stored interacting spin-statistics result, whose use of the premise is the free Feynman-gauge form, is a third candidate. (3)
    Whether (C), (E), (G) are recorded as standing conventions of the covariant description (they say what a
    covariant, gauge-exact description of the stored photon is) or as postulates. (4) The lemma of clause (ii)
    overlaps a classification that another proposal of the same session may file with the one-quantum form
    of Strocchi's theorem; if that proposal is accepted, clause (ii) can be replaced by a pin. Not treated:
    zero momentum, covariant gauges whose state space is not a Fock space over a one-quantum form, clause (K3),
    the interacting charge, and anything beyond perturbation theory.
---

## formal
Units and signature of the store; $\Cl(1,3)$ with $I_{4} = \gamma_{0}\gamma_{1}\gamma_{2}\gamma_{3}$; $k \ne 0$ a null vector of the forward cone, $Q(k) = 0$. $V$ is the real space of polarisation vectors (the vectors of $\Cl(1,3)$), $k^{\perp} = \{u \in V : k\cdot u = 0\}$, $M_{k} = \{f \text{ a bivector} : kf = 0\}$ the mode space of Proposition \claimref{field-theory.fock-space-maxwell-modes}(2), $F_{k}(u) = k\wedge u$ the field strength of the polarisation $u$, whose kernel $\mathrm{span}\{k\}$ is the pure-gauge direction, and $T_{f}(a) = -\tfrac12 faf$ the stress of a bivector $f$ (Fact \claimref{synthesis.imported-maxwell-stress-spacetime-algebra}).

\emph{Hypotheses.}
\begin{enumerate}
\item[(C)] \emph{(Covariance.)} The one-quantum form of the potential at each momentum $k$ of the forward null cone is a real bilinear form $W_{k}$ on $V$, with $W_{Rk\tilde R}(Ru\tilde R, Rw\tilde R) = W_{k}(u, w)$ for every Lorentz rotor $R$. Symmetry of $W_{k}$ is not assumed.
\item[(E)] \emph{(Energy.)} On the field strengths the form is the energy form of the stored modes: $W_{k}(\varepsilon, \varepsilon) = N(k\wedge\varepsilon)$ for $\varepsilon \in k^{\perp}$, with $N$ as in (i). This fixes the normalisation of the one-quantum states by the coefficient of $(k\cdot a)k$ in the stress; positivity on one polarisation alone would give only $\alpha < 0$.
\item[(G)] \emph{(Gauge exactness.)} There are a finite-dimensional real space $G$ of odd modes, of the least dimension possible, a nondegenerate symmetric form $\langle\,,\rangle_{K}$ on $V \oplus G$ that restricts to $W_{k}$ on $V$ and has $V \perp G$, and an odd operator $Q_{1}$ (it exchanges $V$ and $G$) with $Q_{1}^{2} = 0$ and $\langle Q_{1}x, y\rangle_{K} = \langle x, Q_{1}y\rangle_{K}$, for which the pure-gauge direction is exact: $k \in Q_{1}G$.
\end{enumerate}
\begin{enumerate}
\item[(i)] \emph{(The energy form of the null modes; proved, no hypothesis.)} $F_{k}$ maps $k^{\perp}$ onto $M_{k}$ with kernel $\mathrm{span}\{k\}$, and for $f = k\wedge\varepsilon = k\varepsilon$, $\varepsilon \in k^{\perp}$,
\[
T_{f}(a) = -Q(\varepsilon)\,(k\cdot a)\,k \quad\text{for every vector } a.
\]
So $N(f) = -Q(\varepsilon)$ is a well-defined, positive definite quadratic form on $M_{k}$ with $T_{f}(a) = N(f)(k\cdot a)k$ and $N(I_{4}f) = N(f)$.
\item[(ii)] \emph{(Covariant forms; proved given (C).)} $W_{k}(u, w) = \alpha\,u\cdot w + \beta\,(k\cdot u)(k\cdot w)$ with real constants $\alpha$, $\beta$, the same at every $k$ of the cone: the bilinear forms on $V$ invariant under the rotors fixing $k$ are a plane, and all are symmetric.
\item[(iii)] \emph{(Clause (K1) is forced; proved given (C), (E).)} $\alpha = -1$: $W_{k}(u, w) = -u\cdot w + \beta(k\cdot u)(k\cdot w)$, of signature $(3, 1)$ for every $\beta$. The shear $\Theta(u) = u - \tfrac{\beta}{2}(k\cdot u)k$ is covariant, fixes $k$, keeps $k\cdot u$ and $k\wedge u$, and is an isometry from $W_{k}$ onto the Gupta-Bleuler form $-u\cdot w$. Without (E): no member of the plane of (ii) with $\alpha \ne 0$ is semi-definite, and the members with $\alpha = 0$ vanish on $u = k\cdot m$, $m$ a bivector, the polarisations that field strengths test.
\item[(iv)] \emph{(The ghost pair of clause (K2) is forced up to isomorphism; proved given (C), (E), (G).)} $\dim G = 2$, and $G$ has exactly one basis $c, \bar c$ with $Q_{1}\bar c = k$, $Q_{1}c = 0$, $\langle c, c\rangle_{K} = \langle\bar c, \bar c\rangle_{K} = 0$, $\langle c, \bar c\rangle_{K} = 1$; then $Q_{1}u = -(k\cdot u)c$. With one odd mode no such $Q_{1}$ exists. $\Theta$, extended by the identity of $G$, commutes with $Q_{1}$, so the triple $(V \oplus G, \langle\,,\rangle_{K}, Q_{1})$ is isomorphic to the one with $\beta = 0$: the Gupta-Bleuler form, a ghost pair whose form is the positive form twisted by the exchange of $c$ and $\bar c$, and the free charge of \claimref{synthesis.self-adjoint-brst-charge-needs-a-krein-form-and-the-tower-supplies-the-ghosts}(ii). That the pair is carried by tower modes, as (K2) words it, is a choice of carrier and is not derived; likewise the polynomial carrier of (K1).
\item[(v)] \emph{(The physical space is the stored photon's; proved given (C), (E), (G).)} One quantum: $\ker Q_{1} = k^{\perp} \oplus \mathrm{span}\{c\}$, so the condition $k\cdot u = 0$ is derived; $\operatorname{im}Q_{1} = \mathrm{span}\{k, c\}$; the cohomology is $k^{\perp}/\mathrm{span}\{k\}$, and $F_{k}$ induces an isometry of it onto $(M_{k}, N)$. Every number of quanta: on the graded-symmetric algebra $S(V \oplus G)$ with the Krein form induced by $\langle\,,\rangle_{K}$ (the positive Fock form in which monomials of an orthonormal basis are orthogonal with squares $\prod n_{i}!$, composed with the second quantisation of the fundamental symmetry), the charge $Q_{B} = d\Gamma(Q_{1})$ (the graded derivation extending $Q_{1}$) is nilpotent and self-adjoint, $\ker Q_{B} = S(V_{\mathrm{ph}}) \oplus \operatorname{im}Q_{B}$ with $V_{\mathrm{ph}} = \{k, \bar k\}^{\perp}$ for a null $\bar k$ with $k\cdot\bar k = 1$, the cohomology sits at ghost number zero, the Krein form on $\ker Q_{B}$ is positive semi-definite with radical $\operatorname{im}Q_{B}$, and the cohomology with its form is the Fock space over $(M_{k}, N)$: the polynomial representation of Proposition \claimref{field-theory.fock-space-maxwell-modes}(1) on two variables indexed by an $N$-orthonormal basis of $M_{k}$.
\item[(vi)] \emph{(Several momenta and colours; proved.)} For a finite set of null momenta and a compact colour algebra with a positive invariant form $\kappa$, the Krein-orthogonal direct sum of copies of the one-quantum space of (iv), one for each momentum and each element of a $\kappa$-orthonormal basis, has the properties of (v) with $V_{\mathrm{ph}}$ the direct sum. On a simple colour algebra the invariant symmetric forms are the multiples of $\kappa$, and positivity of the summed stress of the colour components admits only the positive ones. This is the free charge of the non-abelian field; no term in the coupling is included.
\end{enumerate}
\emph{Exact instances (computed).} For $k = 5\gamma_{0} + 3\gamma_{1} + 4\gamma_{2}$, $\bar k = \tfrac{1}{50}(5\gamma_{0} - 3\gamma_{1} - 4\gamma_{2})$, $\varepsilon_{1} = \gamma_{3}$, $\varepsilon_{2} = 4\gamma_{1} - 3\gamma_{2}$: $N = 1, 25$ on $k\varepsilon_{1}, k\varepsilon_{2}$, the same for $\varepsilon + \lambda k$; the stabiliser of $k$ is three-dimensional and its invariant forms a plane; signature $(3,1)$ at $\beta = 0, 2, -\tfrac73$; with odd Gram matrix $\mathrm{diag}(1, -1)$ the nilpotent charges are the two with $c$ on a null line, with a definite one there is none; on two quanta the ghost-number-zero cohomology has dimension $3$, signature $(3, 0, 4)$ on $\ker Q_{B}$, and $\varepsilon_{1}^{2}, \varepsilon_{1}\varepsilon_{2}, \varepsilon_{2}^{2}$ have Gram matrix $\mathrm{diag}(2, 25, 1250)$.

\emph{Reading.} Clauses (K1) and (K2) of Premise \claimref{synthesis.krein-form-premise-indefinite-inner-product-for-gauge-fields} and the free part of its clause (K4) are not independent choices: a covariant one-quantum form of the potential (C), in which the pure-gauge direction is exact for a self-adjoint nilpotent charge on the fewest odd modes (G), and which gives the stored photon modes their energy (E), is the Gupta-Bleuler form with one ghost pair and the stored free charge, up to a unique isomorphism, and its physical space at every number of quanta is the stored positive photon Fock space with the energy form. The covariant state space is thus a resolution of the stored positive one; for the free field it adds no state and no assumption about nature. The sign of the form is fixed by positive energy, the indefiniteness by covariance, the pairing of the ghosts by self-adjointness, their number by nilpotency. (E) can be weakened to positivity on one polarisation of $k^{\perp}$ outside $\mathrm{span}\{k\}$, which gives $\alpha < 0$ and leaves the normalisation of the field. That the potential needs an indefinite form in general is Strocchi's theorem (Fact \claimref{synthesis.imported-brst-kugo-ojima-strocchi-and-gribov}(iii)), prior art that is not used; the last sentence of (iii) is the corresponding one-quantum statement (it is not Strocchi's theorem, which concerns local fields); Strocchi's theorem is cited from the stored Fact, not looked up. The momentum-independent case of (ii) is \claimref{synthesis.clifford-conjugation-is-the-twistor-adjoint-and-its-trace-form-is-the-one-particle-gupta-bleuler-form}(iv), and the homotopy of (v) is that of \claimref{synthesis.quartet-homotopy-makes-gluon-and-massive-vector-physical-states-positive-at-every-number-of-quanta}; both are proved again here so that no premise enters.

\emph{What it does not give.} (G) is a requirement on the description, not a consequence of (C) and (E): for the free field the subsidiary condition $k\cdot u = 0$ on the polarisations alone, with no odd modes, has the same quotient $k^{\perp}/\mathrm{span}\{k\}$ with the same form, so the ghost pair is forced only once gauge invariance is asked for in the form (G), the form that is used for interacting fields: for the free field the pair is a choice of presentation (\claimref{synthesis.ghost-quanta-are-unnecessary-for-free-gauge-fields-and-forced-with-odd-parity-at-second-order}(i)), and within that presentation its number, pairing and charge are forced. Both statements hold together. That the modes of $G$ are odd is part of (G), not derived here; the one-quantum argument of (iv) is linear algebra and does not use the parity, and given the pair, nilpotency of the Fock-space charge forces odd ghost quanta (\claimref{synthesis.ghost-quanta-are-unnecessary-for-free-gauge-fields-and-forced-with-odd-parity-at-second-order}(ii)). Zero momentum, where no $\bar k$ exists, is excluded. Covariant gauges whose state space is not a Fock space over a one-quantum form are not described; $\beta$ is a parameter of the one-quantum form on the cone and is not identified with the gauge parameter of those gauges. Clause (K3) (regulator fields) is untouched. For the interacting charge nothing is proved: that a nilpotent self-adjoint charge exists to each order in the coupling, that the scattering operator commutes with it, and that covariant propagators inside loops give the amplitudes of the positive description, remain within the premise. Standard physics in the store's language; transport-absent.

## technical
The store quantises the photon on a positive space, and separately takes as a premise that a covariant description of gauge fields carries an indefinite form: minus the metric on the polarisations, a ghost pair with an exchanging twist, and a self-adjoint nilpotent charge whose cohomology is positive. Two stored results compute in that form (nilpotency, self-adjointness, positivity at every number of quanta) and so rest on the premise. This result asks which standard requirements single the form out, and answers for the free field.

Three requirements are named. Covariance: at each null momentum the one-quantum form of the potential is a bilinear form on the polarisation vectors, carried along by the Lorentz rotors. Gauge exactness: the pure-gauge polarisation, the momentum itself, is the image of an odd mode under a self-adjoint nilpotent charge, with as few odd modes as possible. Energy: on polarisations orthogonal to the momentum the form is the energy of the corresponding Maxwell mode.

The energy of a mode is computed first. A null mode is the product of the momentum with a polarisation orthogonal to it, and its stress is minus the square of the polarisation times the momentum flux. So minus the square of the polarisation is a positive form on the two-dimensional mode space, the same for the dual mode, and it does not depend on which polarisation represents the mode.

Covariance leaves a plane of forms at a null momentum: multiples of the metric and of the square of the component along the momentum. The energy requirement fixes the multiple of the metric at minus one. The other term is removed by a shear along the momentum that changes neither the field strength nor the charge. What is left is the Gupta-Bleuler form, of signature (3,1). Without the energy requirement the plane still contains no semi-definite form with a nonzero metric part, and the forms without it vanish on field strengths; this is the one-quantum counterpart of Strocchi's theorem.

Gauge exactness then fixes the odd modes. An odd mode whose image is the momentum pairs, by self-adjointness, with the image of every polarisation not orthogonal to the momentum, so polarisations map to odd modes; nilpotency forces those images into the kernel of the charge on the odd modes, which excludes a single odd mode and, for two, makes the kernel a null line. The basis is then unique: a ghost and an antighost, each null, with pairing one, the charge sending a polarisation to minus its component along the momentum times the ghost and the antighost to the momentum. That is the stored free charge.

The cohomology on one quantum is the polarisations orthogonal to the momentum modulo the momentum, and the field-strength map carries it isometrically to the mode space with its energy form. On the Fock space a contracting homotopy counts the quanta in the quartet (momentum, dual null vector, ghost, antighost), so the cohomology at every number of quanta is the Fock space of the two transverse polarisations at ghost number zero, the form is positive there, and it is the stored polynomial representation on two variables. Direct sums over momenta and colours behave the same way; on a simple colour algebra the invariant form is unique up to scale and positive energy fixes its sign.

What remains of the premise is its interacting part and the regulator clause. Nothing is said here about the charge at nonzero coupling, about loops, or about the theory beyond perturbation theory.

Ledger: transport-absent. This is the Gupta-Bleuler and Kugo-Ojima free theory, with the choices in it shown to be forced.

## lay
Light is described in two ways. In one, only the two real polarisations of a light wave appear, and every state has a positive probability. In the other, which treats space and time alike, the description carries four polarisations and two extra "ghost" modes, and some of its states have negative or zero "probability"; a rule then picks out the physical states, and those are fine. The store has both, and until now it took the second as an assumption: gauge fields come with this strange indefinite bookkeeping.

This result shows that, for free fields, the form of the second description is not a separate assumption: once one asks for a description of that kind, its details are fixed. Ask three ordinary things of it. It should look the same to all observers moving at constant velocity. Changes of the potential that do not change the field should count as nothing, and this should be enforced by an operator that squares to zero and is symmetric for the bookkeeping. And the two real polarisations should carry the energy that a light wave actually carries. Then everything is fixed: the bookkeeping on the four polarisations must be the negative of the spacetime metric, which necessarily has one direction of the wrong sign; there must be exactly two ghost modes, paired with each other in one way. (That there are ghost modes at all is part of what is asked for: a free field can also be described without them. What is fixed is their number and their pairing.) And the operator is the standard one. Nothing else is possible, apart from a relabelling that changes no field.

The physical states that the rule picks out are then exactly the positive states of the first description, with the same probabilities, for any number of photons, and the same holds for the free fields of the strong and weak forces. So the four-polarisation description is a different way of writing the same physics.

This is standard physics (Gupta, Bleuler, Kugo, Ojima, Strocchi), here with the freedom in it accounted for. It covers free fields only. For interacting fields the corresponding statements are still taken as given in the store.

## one-liner
For null $k$: the stress of the mode $f = k\varepsilon$, $\varepsilon \in k^{\perp}$, is $-Q(\varepsilon)(k\cdot a)k$; given (C) covariance of the one-quantum form, (E) its agreement with this energy form and (G) exactness of the pure-gauge direction for a self-adjoint nilpotent charge on the fewest odd modes, the form is $-u\cdot w$ up to a shear along $k$, the odd modes are one pair with $\langle c, \bar c\rangle_{K} = 1$, $Q_{1}u = -(k\cdot u)c$, $Q_{1}\bar c = k$, and the cohomology at every number of quanta is the stored positive photon Fock space with the energy form.
