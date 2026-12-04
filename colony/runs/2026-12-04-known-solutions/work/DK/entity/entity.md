---
id: synthesis.yang-mills-with-dirac-fermions-gauge-invariance-at-first-order-and-at-second-order-tree-level
kind: claim
version: 1
title: 'Yang-Mills with Dirac fermions: gauge invariance at first order and at second-order tree'
status: proved
region: synthesis
subject: quantum-fields
tags: [gauge-fields, scattering-amplitudes, representation-theory]
proposed_by:
  kind: ai
  session: 2026-12-04-known-solutions
ai_involved: 'yes'
credit:
- name: Leon Butler
  role: direction
- name: Claude Opus 5.5
  role: proof and drafting
  source: run 2026-12-04-known-solutions
review: draft
about:
- obj.field-theory.single-algebra-field
derivations:
- name: main
  uses:
  - synthesis.field-level-brst-differential-of-the-derived-gauge-fields-is-nilpotent@3
  - synthesis.free-krein-form-and-ghost-pair-forced-by-covariance-gauge-exactness-and-photon-energy@1
  - synthesis.ghost-quanta-are-unnecessary-for-free-gauge-fields-and-forced-with-odd-parity-at-second-order@1
  - synthesis.positive-physical-space-is-a-rank-condition-kept-by-formal-deformations-and-lost-at-rank-drops@1
  proof: proof-main.tex
checked_by:
- kind: proof
  derivation: main
- kind: check
  ref: check.py::check_first_order_gauge_ghost_sector_is_a_divergence_on_shell
- kind: check
  ref: check.py::check_first_order_forces_total_antisymmetry_at_zero_total_momentum
- kind: check
  ref: check.py::check_antighost_ghost_ghost_sector_is_a_divergence
- kind: check
  ref: check.py::check_fermion_current_divergence_is_the_mass_difference
- kind: check
  ref: check.py::check_dirac_line_symmetric_part_is_closed_without_ghost_and_without_contact_term
- kind: check
  ref: check.py::check_dirac_line_antisymmetric_part_is_closed_exactly_at_minus_one_with_ghost_components
- kind: check
  ref: check.py::check_two_quantum_rank_condition_and_closed_dirac_vector_norm
- kind: check
  ref: check.py::check_four_gauge_quanta_ward_identity_fixes_the_quartic_term_and_needs_jacobi
lineage:
  motivated_by:
  - synthesis.imported-perturbative-gauge-invariance-and-physical-unitarity-of-causal-yang-mills
  - synthesis.krein-form-premise-indefinite-inner-product-for-gauge-fields
  - synthesis.tree-tensor-of-a-scalar-line-with-two-gauge-quanta-from-the-stored-density
extraction:
  open_problem: op.qft-non-abelian-gauge-fields
  note: >-
    Filed against op.qft-non-abelian-gauge-fields, in answer to the question whether the imported Fact
    synthesis.imported-perturbative-gauge-invariance-and-physical-unitarity-of-causal-yang-mills (Hurth 1995) can be
    derived in geometric algebra rather than imported. The all-orders theorem cannot; this entity derives its content
    at the orders the store uses at tree level, and says what stays imported. What the store uses of the Fact (grep of
    the pins on 4 December 2026): no stored entity pins it; its intended use is the interacting part of clause (K4) of
    the Krein-form premise; the store's non-abelian results enter at second order on tree level (clause (iv) of the
    ghost-quanta result, a scalar line under its Hypothesis (T), which the scalar tree-tensor result derives) and at
    one loop (the background-gauge determinants with ghost loops: the running coefficients, the quartic running, the
    gauge parts of the slot-module coefficients, the Krein quartet of the induced coefficient). Reached here: the
    Fact's clause (ii) at n = 1 in symbol form (clause (i) here, both directions); its clause (ii) at n = 2 on tree
    level in matrix-element form in two channels (clauses (ii) and (iv) here), which fixes the self-coupling, the
    absence of a Dirac contact term, the quartic coupling and the Jacobi identity; its clause (iii) at the lowest
    order in the two-gauge-quantum sector of the Dirac channel (clause (iii) here, with the rank rule). Not reached,
    so still imported for any use that needs them: n = 2 beyond tree level and every n >= 3 (the inductive step and
    the splitting of distributions, Sec. 6 of the source), normalisability, physical unitarity at all orders, the
    passage from the symbol identity to the operator identity [Q, T_1] = I_4 div T_{1/1} (the source's Wick-calculus
    step, argued in the Reading and not reproved), and every one-loop use (the stored one-loop non-abelian results).
    Kill conditions registered before computing, none of which fired: (DK1) no current makes s_0 L_1 a divergence
    on shell with the stored couplings; (DK2) no lambda closes the antisymmetric Dirac tensor with ghost components,
    or the ghost-corrected Krein norm differs from the transverse sum; (DK3) the Ward identity on transverse legs
    fails at the standard quartic coefficient for su(2), or holds for a non-Jacobi bracket. The scope condition (DK0:
    loops not reached) fired as expected. Conventions: the field-level differential and density of the pinned
    field-level result with orthonormal kappa, density normalised as one half of kappa times the scalar part of FF
    plus s Psi (s-invariant for any normalisation), the auxiliary field at its value on solutions at xi = 1; the
    one-quantum charge and Krein form of the free Krein-form result; the closure criterion and norm identity of
    clause (iii) of the ghost-quanta result. The identification of the forced values (lambda = -1, no Dirac contact
    term, mu = 1) with the tree rules of the stored density is argued (it is the standard Feynman-rule computation,
    cited from memory; for the scalar line it is derived in
    synthesis.tree-tensor-of-a-scalar-line-with-two-gauge-quanta-from-the-stored-density); the theorem proves that
    the second-order condition forces them. Dirac data: the Dirac line is handled through the projector form
    (p' + m')X(p + m) in Cl(1,3), no spinor components and no unit; physical amplitudes are real-linear functionals
    of it, so every statement is made for every such functional. Prior art, not premises, cited from memory and not
    looked up in this session: M. Duetsch, T. Hurth, F. Krahe and G. Scharf (1993 to 1994), the causal construction
    of Yang-Mills and its first- and second-order gauge invariance; A. Aste and G. Scharf (1999), the derivation of
    the Yang-Mills structure (antisymmetry at first order, Jacobi and the quartic term at second order) from
    perturbative operator gauge invariance; G. Scharf, Quantum Gauge Theories: A True Ghost Story (2001). The
    stored Hurth Fact (verified in this run by another session, see its note) is in lineage, not a premise. No
    novelty is claimed for any clause; new to the store are the statements in the series' variables, the projector
    form of the Dirac channel, the rank count of the two-quantum sector and the exact checks. Decisions for the
    maintainer: (1) whether the Hurth Fact's restated clause (ii) should say that its n = 1 and n = 2 tree content
    is proved here; (2) whether the open-problem record takes the text proposed with this filing; (3) whether the
    operator transfer at n = 1 (Wick calculus for the free charge on the algebraic Fock space) is worth a stored
    lemma. Ledger: transport-absent.
---

## formal
Units and signature of the store; $\Cl(1,3)$, all quantities real. Fields: gauge fields $A^{a}$ (vectors), ghosts $c^{a}$ and antighosts $\bar c^{a}$ (odd), and a Dirac multiplet with values in a real module $W$ on which the gauge algebra acts by generators $X_{a}$, with a mass matrix $M$ on $W$; $j_{a}$ is the Dirac current with $X_{a}$. A coefficient tensor $f_{abc}$ (real) is used in both bosonic couplings, with the orthonormal invariant form of Theorem \claimref{synthesis.field-level-brst-differential-of-the-derived-gauge-fields-is-nilpotent}. The free differential is the part of order zero of the stored one, with the auxiliary field at its value on solutions at $\xi = 1$:
\[
s_{0}A^{a} = \nabla c^{a}, \qquad s_{0}c^{a} = 0, \qquad s_{0}\bar c^{a} = -\nabla\cdot A^{a}, \qquad s_{0}\psi = 0,
\]
and the first-order coupling (the part of order $g$, at $g = 1$, of $\tfrac12\langle F^{a}F^{a}\rangle_{0} + s\Psi$ with a Dirac term) is
\[
L_{1} = -f_{abc}\bigl((A^{b}\cdot\nabla)A^{a}\bigr)\cdot A^{c} + f_{abc}(\nabla\bar c^{a}\cdot A^{b})\,c^{c} + j_{a}\cdot A^{a} .
\]
``Modulo the free field equations'' means modulo $\nabla^{2}A^{a}$, $\nabla^{2}c^{a}$, $\nabla^{2}\bar c^{a}$ and the free Dirac equation; on a Dirac line with incoming momentum $p$ (mass $m$) and outgoing $p'$ (mass $m'$) a bilinear with insertion $X$ is represented by $\Pi(X) = (p' + m')X(p + m)$, the free Dirac equation being $(p - m)(p + m) = Q(p) - m^{2} = 0$.
\begin{enumerate}
\item[(i)] \emph{(First order; proved.)} $s_{0}L_{1} = \nabla\cdot T_{1/1}$ modulo the free field equations, for some local vector $T_{1/1}$, exactly when $f$ is totally antisymmetric and $M$ commutes with every $X_{a}$. Then
\[
T_{1/1} = f_{abc}\,c^{c}A^{a}\cdot(\nabla\wedge A^{b}) - \tfrac12 f_{abc}(\nabla\bar c^{a})\,c^{b}c^{c} + j_{a}c^{a},
\]
with $\nabla$ in the first term acting on $A^{b}$ only. The Jacobi identity is not needed at this order. For unequal masses the residual of the Dirac sector is $-(m_{i} - m_{j})(X_{a})_{ji}$ times $\Pi(1)$ times the ghost; at configurations with total momentum zero it is nonzero and no current removes it.
\item[(ii)] \emph{(Second order, Dirac line; proved.)} Let $p = p' + k_{1} + k_{2}$ with $Q(p) = Q(p') = m^{2}$, $k_{1}, k_{2}$ null, $q^{2} = 2k_{1}\cdot k_{2} \neq 0$, and, for polarisations $u$ at $k_{1}$ (colour $a$) and $w$ at $k_{2}$ (colour $b$), with the generators representing the bracket, $[X_{a}, X_{b}] = f_{abc}X_{c}$ (hypothesis; the gauge-exchange term has colour factor $f_{abc}X_{c}$, written below as the commutator),
\[
\Gamma_{1}(u, w) = \frac{w(p - k_{1} + m)u}{-2p\cdot k_{1}}, \qquad \Gamma_{2}(u, w) = \frac{u(p - k_{2} + m)w}{-2p\cdot k_{2}}, \qquad V(u, w) = (u\cdot w)(k_{1} - k_{2}) + (u\cdot(k_{1} + 2k_{2}))\,w - (w\cdot(2k_{1} + k_{2}))\,u .
\]
The two-quantum tensor of the Dirac line is $X_{b}X_{a}\Gamma_{1} + X_{a}X_{b}\Gamma_{2} - \nu\{X_{a}, X_{b}\}(u\cdot w) + \lambda[X_{a}, X_{b}]V/q^{2} = \{X_{a}, X_{b}\}\Gamma_{S} + [X_{a}, X_{b}]\Gamma_{A}$, with $\Gamma_{S} = \tfrac12(\Gamma_{1} + \Gamma_{2}) - \nu(u\cdot w)$ and $\Gamma_{A} = \tfrac12(\Gamma_{2} - \Gamma_{1}) + \lambda V/q^{2}$; for every real-linear functional $\varphi$ on $\Cl(1,3)$, $\varphi\circ\Pi\circ\Gamma$ is a real bilinear form to which the closure criterion of Theorem \claimref{synthesis.ghost-quanta-are-unnecessary-for-free-gauge-fields-and-forced-with-odd-parity-at-second-order}(iii) applies. Then $\Pi(\Gamma_{S}(k_{1}, w)) = -\nu(k_{1}\cdot w)\Pi(1)$, $\Pi(\Gamma_{S}(u, k_{2})) = -\nu(k_{2}\cdot u)\Pi(1)$, and
\[
\Pi(\Gamma_{A}(k_{1}, w)) = (1 + \lambda)\Pi(w) - \lambda\frac{k_{2}\cdot w}{q^{2}}\Pi(k_{1}), \qquad \Pi(\Gamma_{A}(u, k_{2})) = -(1 + \lambda)\Pi(u) + \lambda\frac{k_{1}\cdot u}{q^{2}}\Pi(k_{2}),
\]
with $\Pi(k_{1} + k_{2}) = 0$ (the current is conserved). So, wherever $\Pi(1) \ne 0$ and $\Pi(w) \ne 0$ for some $w$ with $k_{2}\cdot w = 0$ (as at the instance): the symmetric part is closed for every functional exactly when $\nu = 0$, with no ghost (a Dirac line has no contact term, unlike the scalar line); the antisymmetric part is closed exactly when $\lambda = -1$, and then only with the ghost components $\hat\alpha = \Pi(k_{2})/q^{2}$ at $c_{1}\bar c_{2}$ and $\hat\beta = \Pi(k_{1})/q^{2} = -\hat\alpha$ at $\bar c_{1}c_{2}$, in each the current contracted with the antighost's momentum over $q^{2}$; its Krein norm is the transverse sum, $\varphi(\Pi\Gamma_{A})\cdot\varphi(\Pi\Gamma_{A}) - 2\varphi(\hat\alpha)^{2} = \sum_{i,j}\varphi(\Pi\Gamma_{A}(e_{i}, e_{j}))^{2}$, $e_{1}, e_{2}$ orthonormal in $\{k_{1}, k_{2}\}^{\perp}$.
\item[(iii)] \emph{(Positivity at this order; proved.)} On the two-quantum space of ghost number zero at $(k_{1}, k_{2})$, one quantum at each, the Krein form has signature $(11, 7)$, the free charge of Theorem \claimref{synthesis.free-krein-form-and-ghost-pair-forced-by-covariance-gauge-exactness-and-photon-energy}(v), (vi) maps ghost number $-1$ into it with rank $7$, and by the rank rule of Theorem \claimref{synthesis.positive-physical-space-is-a-rank-condition-kept-by-formal-deformations-and-lost-at-rank-drops}(i) the physical space has signature $(4, 0)$. Every component $\varphi\circ\Pi$ of the closed vector of (ii) lies in the kernel of the free charge, so its Krein norm is that of its class, the transverse sum, and is not negative.
\item[(iv)] \emph{(Second order, four gauge quanta; proved.)} For null $k_{1}, \dots, k_{4}$ with $\sum k_{j} = 0$ and nonzero pair sums, let $V(i, j) = (e_{i}\cdot e_{j})(k_{i} - k_{j}) + (e_{i}\cdot(k_{i} + 2k_{j}))\,e_{j} - (e_{j}\cdot(2k_{i} + k_{j}))\,e_{i}$, $c_{s} = f_{12e}f_{34e}$, $c_{t} = f_{13e}f_{24e}$, $c_{u} = f_{14e}f_{23e}$ (colours of the legs, summed over $e$), and
\[
\mathcal{A}_{\mu} = \sum_{\text{channels}}c_{x}\frac{V(i, j)\cdot V(l, n)}{2k_{i}\cdot k_{j}} + \mu\bigl(c_{s}((e_{1}\cdot e_{3})(e_{2}\cdot e_{4}) - (e_{1}\cdot e_{4})(e_{2}\cdot e_{3})) + c_{t}((e_{1}\cdot e_{2})(e_{3}\cdot e_{4}) - (e_{1}\cdot e_{4})(e_{2}\cdot e_{3})) + c_{u}((e_{1}\cdot e_{2})(e_{3}\cdot e_{4}) - (e_{1}\cdot e_{3})(e_{2}\cdot e_{4}))\bigr),
\]
the channels being $(12|34)$, $(13|24)$, $(14|23)$. If $e_{1} = k_{1}$ and $k_{j}\cdot e_{j} = 0$ for $j = 2, 3, 4$, then $\mathcal{A}_{\mu} = (c_{s} - c_{t} + c_{u})R(2, 3, 4) + (\mu - 1)C$, with $R(2, 3, 4) = (e_{3}\cdot e_{4})((k_{3} - k_{4})\cdot e_{2}) + (e_{4}\cdot e_{2})((k_{4} - k_{2})\cdot e_{3}) + (e_{2}\cdot e_{3})((k_{2} - k_{3})\cdot e_{4})$ and $C$ the contact bracket at $e_{1} = k_{1}$. For totally antisymmetric $f$, $c_{s} - c_{t} + c_{u}$ is the Jacobi combination. So the matrix-element form of the second-order condition on such legs holds for every colour assignment exactly when the bracket satisfies the Jacobi identity and, for $f \ne 0$, $\mu = 1$ (at $e_{1} = k_{1}$ the contact structures satisfy $C_{s} - C_{t} + C_{u} = 0$ and $R$ is not a combination of them; at the instance: $R = 12$, $C = 12$ for $c_{s}$ alone at one triple; $\su(2)$ gives zero at $\mu = 1$ on all $81$ colour assignments and $468$ nonzero values at $\mu = 2$; the antisymmetric five-generator bracket $e_{012} + e_{234}$, not a Lie bracket, fails at every colour assignment with nonzero Jacobi combination).
\end{enumerate}
\emph{Exact instances.} First order: null momenta such as $5\gamma_{0} + 3\gamma_{1} + 4\gamma_{2}$, $13\gamma_{0} + 5\gamma_{1} + 12\gamma_{3}$, $3\gamma_{0} - 2\gamma_{1} - 2\gamma_{2} + \gamma_{3}$ with non-transverse polarisations, $\su(2)$ and the non-Lie bracket. Dirac line: $p = 5\gamma_{0} + \gamma_{1} + 2\gamma_{2} + 2\gamma_{3}$, $p' = -5\gamma_{0} + \gamma_{1} + 2\gamma_{2} + 2\gamma_{3}$, $m = 4$, $k_{1} = 5\gamma_{0} + 3\gamma_{1} + 4\gamma_{2}$, $k_{2} = 5\gamma_{0} - 3\gamma_{1} - 4\gamma_{2}$: the scalar part of $\hat\alpha$ is $\tfrac{22}{25}$, and the transverse sums over the sixteen blade components total $\tfrac{3472579}{99225}$.

\emph{Reading.} Against the imported Fact \claimref{synthesis.imported-perturbative-gauge-invariance-and-physical-unitarity-of-causal-yang-mills}: (1) Its clause (ii) at $n = 1$ is (i) here in symbol form. The operator statement $[Q, T_{1}] = I_{4}\nabla\cdot T_{1/1}$, with the unit $I_{4}$, follows because the free charge is a derivation of the Fock space and acts on each free-field factor of a Wick monomial by $s_{0}$; that Wick-calculus step is the source's and is argued here, not reproved (on the algebraic Fock space of finitely many modes it is the derivation property of Theorem \claimref{synthesis.free-krein-form-and-ghost-pair-forced-by-covariance-gauge-exactness-and-photon-energy}(v); the field operators involve all modes). (2) Its clause (ii) at $n = 2$ on tree level is reached in its matrix-element form, in which the free charge annihilates the second-order vector made from a physical state, in two channels: the Dirac channel (ii) and the four-gauge-quantum channel (iv). The second-order condition determines the Yang-Mills structure there: the self-coupling relative to the matter coupling ($\lambda = -1$, with $[X_{a}, X_{b}] = f_{abc}X_{c}$), no contact term for a Dirac line, the quartic coupling ($\mu = 1$) and the Jacobi identity; that these are the values given by the tree rules of the stored density is argued (the scalar case is derived in \claimref{synthesis.tree-tensor-of-a-scalar-line-with-two-gauge-quanta-from-the-stored-density}). (3) In the causal construction the charge is the free charge at every order, so nilpotency at every order is the free one, stored; Theorem \claimref{synthesis.positive-physical-space-is-a-rank-condition-kept-by-formal-deformations-and-lost-at-rank-drops}(iii) applied to the constant family then adds nothing, and the content is that the scattering operator maps closed vectors to closed vectors; (iii) here checks this and its consequence, positivity, in the sector the Dirac channel reaches. The norm identity of (ii) is the integrand of the two-gauge-quantum cut of the forward Dirac amplitude at order $g^{4}$: the overcount $2\varphi(\hat\alpha)^{2}$ of the sum over all polarisations is what the ghost loop subtracts there (argued; this is the count \claimref{synthesis.ghost-quanta-are-unnecessary-for-free-gauge-fields-and-forced-with-odd-parity-at-second-order} notes for the stored one-loop coefficients). (4) What stays imported: $n = 2$ beyond tree level and every $n \ge 3$ (the inductive step and the splitting of distributions), normalisability, physical unitarity to all orders, and so every use at one loop: the stored non-abelian one-loop results use ghost loops and covariant lines inside loops, which this entity does not reach. For the Krein-form premise (KF, \claimref{synthesis.krein-form-premise-indefinite-inner-product-for-gauge-fields}), clause (K4) interacting part: at first order and on tree level at second order, for Yang-Mills with Dirac fermions, the charge exists (the free one) and commutes with the scattering operator in the sense above; beyond that the premise (or the imported Fact) is still needed. Scalar matter, chiral couplings and gravitational backgrounds are not treated. All quantities are real; no imaginary unit occurs in the statements. Transport-absent.

## technical
The imported theorem of Hurth constructs Yang-Mills theory with Dirac fermions order by order, with the free BRST charge commuting with each time-ordered product up to divergences. This result derives in the store's variables what that theorem says at the first two orders on tree level (at first order in the form of the classical density; the passage to the operator identity of the source is argued), and states where the import is still needed.

At first order the coupling is the cubic gauge self-coupling, the ghost coupling and the Dirac current coupling, read off the stored Yang-Mills density with its gauge fixing. The free BRST differential applied to it is a divergence once the free field equations are used, with an explicit current made of three pieces: the ghost times the contraction of one gauge field with the curl of another, minus half the antighost gradient times two ghosts, and the Dirac current times the ghost. This holds exactly when the coefficient tensor is totally antisymmetric and the mass matrix commutes with the generators; the Jacobi identity is not needed yet. The converse is proved by evaluating at configurations of zero total momentum, where any divergence vanishes.

At second order on tree level the condition is that the free charge annihilates the two-quantum vector produced from a physical state. For a Dirac pair producing two gauge quanta, handled through projectors in the spacetime algebra, the part symmetric in the generators is closed exactly when there is no contact term, and the commutator part is closed exactly when the self-coupling has the Yang-Mills coefficient, and then only with ghost-pair components given by the Dirac current contracted with the antighost momentum. On this two-quantum space the free charge has rank seven, equal to the number of negative directions of the Krein form, so the physical space is positive, and the closed vector's norm is the sum over transverse polarisations. For four gauge quanta, with one polarisation replaced by its momentum and the others orthogonal to their momenta, the tree amplitude is the Jacobi combination of the colour factors times a cubic vertex of the other three legs, plus the deviation of the quartic coupling from its Yang-Mills value times the contact term; so the condition forces both the Jacobi identity and the quartic coupling.

What stays imported is everything beyond tree level: the loops at second order, all higher orders, renormalisability and unitarity to all orders. The store's one-loop non-abelian results therefore still need the import or the premise. Ledger: transport-absent.

## lay
The strong force is described by a theory in which the force carriers interact with each other. To calculate with it, physicists add fictitious particles (ghosts) and a bookkeeping rule, a kind of conserved charge, that separates real states from fictitious ones. A 1995 theorem showed that this bookkeeping works at every order of approximation; the series imports that theorem.

This result checks the first step and the part of the second step without loops directly, in the series' own algebra. At the first step, the rule is respected exactly when the interaction constants have the right symmetry and all members of a matter family have the same mass. At the second step, the rule fixes how strongly the force carriers couple to each other and requires the constants to obey the identity that makes them the constants of a symmetry group. It also checks, for a matter particle and antiparticle turning into two force carriers, that probabilities come out positive once the ghosts are counted.

The loop part of the second step and all later steps are not done here and remain imported.

## one-liner
For $L_{1} = -f_{abc}((A^{b}\cdot\nabla)A^{a})\cdot A^{c} + f_{abc}(\nabla\bar c^{a}\cdot A^{b})c^{c} + j_{a}\cdot A^{a}$, $s_{0}L_{1}$ is a divergence on free solutions exactly when $f$ is totally antisymmetric and the mass matrix commutes with the generators; at second order on tree level the free charge closes the Dirac two-quantum vector exactly at self-coupling $-1$ (with $[X_{a}, X_{b}] = f_{abc}X_{c}$) with no contact term (ghost components $\Pi(k_{2})/q^{2}$, norm the transverse sum, physical space positive by the rank rule), and the four-quantum Ward identity holds exactly with the Jacobi identity and the Yang-Mills quartic term; loops stay imported.
