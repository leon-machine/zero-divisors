---
id: synthesis.chiral-couplings-at-first-order-goldstone-couplings-from-the-masses-and-vector-like-massless-fields
kind: claim
version: 1
title: 'Chiral couplings at first order: Goldstone couplings and vector-like massless fields'
status: proved
region: synthesis
subject: quantum-fields
tags: [gauge-fields, chirality, symmetry-breaking, mass-generation]
proposed_by:
  kind: ai
  session: 2026-12-09-promising
ai_involved: 'yes'
credit:
- name: Leon Butler
  role: direction
- name: Claude Fable 5.2
  role: proposal, proof and drafting
  source: run 2026-12-09-promising
review: draft
about:
- obj.field-theory.single-algebra-field
derivations:
- name: main
  uses:
  - synthesis.yang-mills-with-dirac-fermions-gauge-invariance-at-first-order-and-at-second-order-tree-level@1
  - synthesis.field-level-brst-of-the-two-doublets-and-the-thooft-feynman-gauge@1
  - synthesis.anomaly-freedom-forces-slot-content@3
  proof: proof-main.tex
checked_by:
- kind: proof
  derivation: main
- kind: check
  ref: check.py::check_divergence_of_a_chiral_current_off_shell
- kind: check
  ref: check.py::check_residual_at_total_momentum_zero_for_every_mass_pattern
- kind: check
  ref: check.py::check_goldstone_couplings_remove_the_residual_and_massless_fields_must_be_vector_like
- kind: check
  ref: check.py::check_stored_half_has_one_invariant_mass_form_and_eight_dirac_forms_in_doublets
- kind: check
  ref: check.py::check_vector_like_generators_of_a_mass_form_nine_aligned_eight_misaligned
- kind: check
  ref: check.py::check_chiral_dirac_loop_numerator_and_its_contraction_with_the_external_momentum
lineage:
  motivated_by:
  - synthesis.triangle-anomaly-in-the-spacetime-algebra-is-the-pseudoscalar-part-of-the-field-square-and-cancels-per-generation
  - synthesis.krein-form-premise-indefinite-inner-product-for-gauge-fields
  - synthesis.imported-perturbative-gauge-invariance-and-physical-unitarity-of-causal-yang-mills
  - synthesis.quartet-homotopy-makes-gluon-and-massive-vector-physical-states-positive-at-every-number-of-quanta
extraction:
  open_problem: op.qft-non-abelian-gauge-fields
  note: >-
    Filed against op.qft-non-abelian-gauge-fields: the item "chiral couplings" among what the Krein-form premise
    still asserts for the series' matter content, at the first order at which chirality meets the free charge. The
    stored first-order theorem (the pinned Yang-Mills result, clause (i)) is the vector-like case, and its condition,
    that the mass matrix commute with every generator, holds for no nonzero Dirac mass form of the stored generation
    under the whole gauge algebra (clause (iii) here); the imported all-orders theorem of Hurth has the same scope. So
    neither reaches the stored content once a charged component has a mass. What is reached here: the Dirac sector at
    first order with chiral generators, a massive vector with its Goldstone mode in the stored 't Hooft-Feynman
    description, both directions. Not reached: the bosonic sectors with massive vectors (vector, Goldstone and
    ghost couplings among themselves), the coupling of the physical scalars to the Dirac line and every condition of
    second and higher order, the operator form of the first-order identity (the Wick-calculus step, as in the pinned
    result), and every loop statement beyond the integrand identity of clause (iv). The one-loop obstruction for
    chiral couplings, the triangle, is the stored triangle result (its clause (vi)), mentioned and not a premise; the coefficients were
    recomputed for this filing from the stored charges on the five-mode module (every component of the symmetric
    tensor on twelve generators, the traces, four weak doublets) and agree with it. Kill conditions registered before
    computing, none of which fired: a nonzero anomaly coefficient on the stored charges; the axial residual being a
    divergence for a massless gauge field; a Goldstone coupling not fixed by the masses; a gauge-invariant Dirac
    mass form on the stored half, or an aligned form with other than nine annihilating generators; the chiral loop
    numerator not being the vector one up to the stated terms. Prior art, standard: the first-order relations are
    those of M. Duetsch and G. Scharf, Perturbative gauge invariance: the electroweak theory (arXiv:hep-th/9612091),
    Section 5, relations (5.3), for one lepton doublet, with the free variation of their relations (2.7), (2.8),
    looked up for this filing (the full text read through a summarising fetch: section and equation numbers
    confirmed, the published pagination not); the extension to several generations and the third-order conditions
    are in A. Aste, M. Duetsch and G. Scharf, Perturbative gauge invariance: electroweak theory II
    (arXiv:hep-th/9702053; abstract only). That massless gauge fields couple vector-like to massive fermions and
    that a chiral gauge algebra forbids invariant Dirac masses is textbook physics, cited from memory. No novelty is
    claimed; new to the store are the statement in the series' variables with the chirality as the vector of the odd
    extension, the necessity argument at points over the extended scalars, the count on the stored half and the exact
    checks. Decisions for the maintainer: (1) whether the Krein-form premise's list of what is covered takes a line
    for this result; (2) whether to import the Duetsch-Scharf pair as a Fact for the second- and third-order
    conditions of the electroweak sector; (3) whether the pinned vector-like theorem should cite this result for its
    scope. Clauses (i), (ii) and (iv) use no postulate; clause
    (iii) is a statement about the module it defines, and the stored premises enter only through the identification of
    that module with the series' generation. Ledger: transport-absent.
---

## formal
Units and signature of the store. Let $\Cl(2,3) \supset \Cl(1,3)$ be the odd extension of the spacetime algebra by a vector $e$ orthogonal to spacetime with $Q(e) = 1$; $I_{5} = I_{4}e$ is central with $I_{5}^{2} = -1$ (\claimref{std-algebra.complexification-is-the-odd-extension}), and $e = -I_{4}I_{5}$ anticommutes with every spacetime vector. The chirality of Theorem \claimref{synthesis.triangle-anomaly-in-the-spacetime-algebra-is-the-pseudoscalar-part-of-the-field-square-and-cancels-per-generation} ($I_{4}$ inside the product and the unit outside it) is here left multiplication by $e$, the unit being the central $-I_{5}$; $P_{R,L} = \tfrac12(1 \pm e)$. The extended scalars are $\mathrm{span}\{1, I_{5}\}$. Left multiplication by $e$ is left multiplication by $I_{4}$ times the unit, written here as the central $-I_{5}$, on the even field as right multiplication by $I\sigma_{3}$ and on the bispinor ideal as right multiplication by $I_{4}$ (\claimref{synthesis.two-units-on-the-range-of-a-null-projector-and-the-null-vacuum-they-share}, clauses (ii) and (iii)); the axial terms of (i), (ii) and (iv) below, proportional to the sum of the masses, are the statement of that result that this operator reverses the mass, read at first order and in a loop.

\emph{Setting.} As in Theorem \claimref{synthesis.yang-mills-with-dirac-fermions-gauge-invariance-at-first-order-and-at-second-order-tree-level}, with symbols: a Dirac multiplet $\psi_{i}$ in a basis diagonalising the masses, $M = \mathrm{diag}(m_{i})$, $m_{i} \ge 0$; a bilinear with incoming quantum $(i, p)$, outgoing quantum $(j, p')$ and insertion $X \in \Cl(2,3)$ has symbol $\Pi_{ji}(X) = (p' + m_{j})X(p + m_{i})$, and the free Dirac equation is $Q(p) = m_{i}^{2}$, $Q(p') = m_{j}^{2}$. Gauge directions $a$ with vector masses $\mu_{a} \ge 0$; for $\mu_{a} > 0$ the direction has a Goldstone mode $\phi^{a}$, and the free differential is the part without interaction of the differential of Theorem \claimref{synthesis.field-level-brst-of-the-two-doublets-and-the-thooft-feynman-gauge} at $\xi = 1$, the masses counted at order zero:
\[
s_{0}A^{a} = \nabla c^{a}, \qquad s_{0}\phi^{a} = -\mu_{a}c^{a}, \qquad s_{0}c^{a} = 0, \qquad s_{0}\psi = 0,
\]
with $Q(k) = \mu_{a}^{2}$ on the legs of $A^{a}$, $\phi^{a}$ and $c^{a}$ (one mass for the three, clause (v) of that theorem). The Dirac sector of the first-order coupling is
\[
L_{1}^{D} = j_{a}\cdot A^{a} + \phi^{a}y_{a},
\]
$j_{a}\cdot u$ the bilinear with insertion $u(V_{a} + A_{a}e) = u(T^{R}_{a}P_{R} + T^{L}_{a}P_{L})$ and $y_{a}$ the bilinear with insertion $S_{a} + P_{a}e$, where $V_{a}$, $A_{a}$, $S_{a}$, $P_{a}$ are matrices on the multiplet with entries in the extended scalars and $T^{R,L}_{a} = V_{a} \pm A_{a}$ (for $\mu_{a} = 0$ there is no $\phi^{a}$ and $y_{a} = 0$).
\begin{enumerate}
\item[(i)] \emph{(The divergence of a chiral current; proved.)} For all vectors $p$, $p'$, all masses and all numbers $V$, $A$,
\[
\Pi\bigl((p - p')(V + Ae)\bigr) = (m - m')V\,\Pi(1) - (m + m')A\,\Pi(e) + (Q(p) - m^{2})(p' + m')(V - Ae) - (Q(p') - m'^{2})(V + Ae)(p + m),
\]
$\Pi(X) = (p' + m')X(p + m)$: on free solutions the vector part of the current has divergence proportional to the difference of the masses and the axial part to their sum.
\item[(ii)] \emph{(First order; proved.)} $s_{0}L_{1}^{D} = \nabla\cdot T$ modulo the free field equations, for some local vector $T$, if and only if for every direction $a$
\[
\mu_{a}S_{a} = [M, V_{a}], \qquad \mu_{a}P_{a} = \{M, A_{a}\},
\]
and then $T = j_{a}c^{a}$. Equivalently $\mu_{a}(S_{a} + P_{a}) = MT^{R}_{a} - T^{L}_{a}M$ and $\mu_{a}(S_{a} - P_{a}) = MT^{L}_{a} - T^{R}_{a}M$. So for a massive vector the coupling of its Goldstone mode to the Dirac line exists, is unique and is fixed by the masses and the two chiral generators; for a massless gauge field ($\mu_{a} = 0$) the condition is $MT^{L}_{a} = T^{R}_{a}M$ and $MT^{R}_{a} = T^{L}_{a}M$: the generator is vector-like on the massive fields, $(m_{i} - m_{j})(V_{a})_{ji} = 0$ and $(m_{i} + m_{j})(A_{a})_{ji} = 0$, so its axial part joins only massless fields. The case $A_{a} = 0$, $\mu_{a} = 0$ is clause (i) of the stored theorem. At total momentum zero the symbol of $s_{0}L_{1}^{D}$ on a ghost leg and a Dirac line is
\[
-\bigl[(m_{i} - m_{j})V_{ji} + \mu S_{ji}\bigr]\Pi_{ji}(1) + \bigl[(m_{i} + m_{j})A_{ji} - \mu P_{ji}\bigr]\Pi_{ji}(e),
\]
and for every $(m_{i}, m_{j}, \mu) \ne (0, 0, 0)$ there are points of the mass shell over the extended scalars at which $\Pi_{ji}(1)$ and $\Pi_{ji}(e)$ are linearly independent over them (real points with $k \ne 0$ exist only when $(m_{j}^{2} - m_{i}^{2} - \mu^{2})^{2} \ge 4m_{i}^{2}\mu^{2}$; for a massless gauge field and $m_{i} = m_{j} > 0$ the only real point is $k = 0$, where $\Pi_{ji}(e) = 0$).
\item[(iii)] \emph{(The stored generation; proved, the counts computed.)} Let $V_{+}$ be the particle half of the five-mode module of Theorem \claimref{synthesis.anomaly-freedom-forces-slot-content} ($m = 1$): occupation states of two slot modes and three pair modes with $n + k$ even, $Y = (3n - 2k)/6$, the sixteen left-handed components, with the gauge algebra $\mathfrak{g} = \su(3) \oplus \su(2) \oplus \uu(1)$ acting by the number-conserving bilinears, $\rho$. A mass form is a symmetric bilinear form $\mu$ on $V_{+}$; $\mathfrak{g}$ acts by $(T\cdot\mu)(x, y) = -\mu(\rho(T)x, y) - \mu(x, \rho(T)y)$; a Dirac form pairs the components of slot number one (the left-handed parts) with those of even slot number (whose conjugates are the right-handed parts). For a Dirac form with matrix $M$, $T^{L} = \rho(T)$ on slot number one and $T^{R} = -\rho(T)^{\mathsf T}$ on even slot number, $T\cdot\mu$ has matrix $T^{R}M - MT^{L}$; so the direction $T$ may stay massless in (ii) exactly when $T\cdot\mu = 0$, and otherwise the part of its Goldstone coupling between right-handed outgoing and left-handed incoming fields is $S - P = -(T\cdot\mu)/\mu_{T}$. Then:
(a) the only $\mathfrak{g}$-invariant mass form is the square of the neutral singlet $(1,1)_{0}$, which is not a Dirac form; no nonzero Dirac form is invariant.
(b) The Dirac forms invariant under $\su(3)$ form a space of dimension $8$: the pairings of $(2,3)_{1/6}$ with $(1,\bar 3)_{-2/3}$ and of $(2,1)_{-1/2}$ with $(1,1)_{0}$, two weak doublets of hypercharge $+\tfrac12$, and of $(2,3)_{1/6}$ with $(1,\bar 3)_{1/3}$ and of $(2,1)_{-1/2}$ with $(1,1)_{1}$, two weak doublets of hypercharge $-\tfrac12$.
(c) For a nonzero $\su(3)$-invariant Dirac form the generators annihilating it are $\su(3)$ and at most one more: dimension $9$ if its doublet components are aligned (in the occupation basis: annihilated by $T_{3} + Y$, whose values on $V_{+}$ are $0, \pm\tfrac13, \pm\tfrac23, \pm1$), dimension $8$ otherwise. So with any Dirac mass on the stored generation at least three gauge fields must be massive and must carry Goldstone couplings to the Dirac lines, $-(T_{a}\cdot\mu)/\mu_{a}$, which for an aligned form span a space of dimension $3$; with all twelve gauge fields massless every component other than the neutral singlet is massless.
\item[(iv)] \emph{(The Dirac loop with chiral insertions; the identity proved, the reading argued.)} For one field of mass $m$ with insertions $u(v + ae)$ and $w(v + ae)$, $v$, $a$ real, loop momenta $\ell$ and $\ell' = \ell - k$, $D = Q(\ell) - m^{2}$, $D' = Q(\ell') - m^{2}$, and $N_{V}(u, w) = 4\langle u(\ell + m)w(\ell' + m)\rangle_{0}$,
\[
4\bigl\langle u(v + ae)(\ell + m)\,w(v + ae)(\ell' + m)\bigr\rangle_{0,5} = (v^{2} + a^{2})N_{V}(u, w) - 8a^{2}m^{2}\,u\cdot w - 8va\,\lambda\,I_{5}, \qquad u\wedge\ell\wedge w\wedge\ell' = \lambda I_{4},
\]
the part in the extended scalars ($\langle\cdot\rangle_{0,5}$: grades $0$ and $5$); $\lambda$ is antisymmetric in $u$, $w$ and odd under the reflection $\ell \mapsto k - \ell$ about the centre of the loop; and
\[
(v^{2} + a^{2})N_{V}(k, w) - 8a^{2}m^{2}\,k\cdot w = 4(v^{2} + a^{2})\bigl(D\,w\cdot\ell' - D'\,w\cdot\ell\bigr) - 8a^{2}m^{2}\,k\cdot w .
\]
Divided by $DD'$, the first term is a difference of two one-line terms shifted by $k$. \emph{Reading (argued).} Under an integration invariant under shifts and under that reflection, the Dirac loop contracted with its external momentum is $-8a^{2}m^{2}(k\cdot w)\int 1/(DD')$: it is transverse exactly when $am = 0$, the condition of (ii) for a massless gauge field on one massive field, and for $am \ne 0$ no gauge or ghost loop removes the defect, which belongs to the Goldstone sector. The unbroken directions with vector-coupled Dirac loops ($a = 0$) are the scope of \claimref{synthesis.one-loop-gauge-field-self-energy-at-gauge-parameter-one-ghost-loop-and-slavnov-taylor-logarithms}.
\end{enumerate}
\emph{Not claimed.} The bosonic sectors with massive vectors, the couplings of the physical scalars, second and higher orders, the operator form of (ii), and the existence of the interacting charge for chiral couplings: the premise \claimref{synthesis.krein-form-premise-indefinite-inner-product-for-gauge-fields} still asserts these.

## technical
The stored first-order theorem for Yang-Mills with Dirac fermions asks that the mass matrix commute with every generator. That is the vector-like case. The series' matter content is chiral: left-handed and right-handed parts of a field carry different generators. This result does the Dirac sector of the first-order condition for chiral generators, with the chirality written as the fifth vector $e$ of the odd extension of the spacetime algebra, which anticommutes with the spacetime vectors and squares to one.

The current with insertion $u(V + Ae)$, contracted with the momentum it absorbs, gives on free solutions the difference of the masses times the vector part and the sum of the masses times the axial part. The free differential turns a gauge field into the gradient of its ghost, so the Dirac sector of the first-order condition is that divergence; for a massive vector the differential also turns the Goldstone mode into the ghost times the vector mass, and a coupling of the Goldstone mode to the Dirac line contributes a scalar and a pseudoscalar term. The two must cancel. They do exactly when the scalar Goldstone coupling is the commutator of the mass matrix with the vector part, and the pseudoscalar one the anticommutator with the axial part, each divided by the vector mass. For a massless gauge field there is no Goldstone mode, so the generator must be vector-like on every massive field. The converse direction needs points of total momentum zero on the mass shell; for a massless gauge field and equal masses there are none with real momenta, so the argument is made at points with coefficients in the extended scalars, where the symbol identity still holds.

On the stored generation, read from the stored charges, the only mass form invariant under the whole gauge algebra is the neutral singlet's own, the colour-invariant Dirac forms are four weak doublets of hypercharge plus or minus one half, and a nonzero one is annihilated by colour and at most one further generator, the electric charge when the doublets are aligned. So any Dirac mass forces at least three massive vectors with Goldstone couplings fixed by the masses: the count nine massless and three massive of the stored quartet result, reached from the fermion side. The same condition appears at one loop: the Dirac loop with chiral insertions fails to be transverse by a term proportional to the square of the axial coupling times the mass.

These are standard results (Duetsch and Scharf for the electroweak theory at first order). Ledger: transport-absent.

## lay
In the theories of the weak and strong forces a bookkeeping rule separates real particles from fictitious helper particles. An earlier result in this collection checked the first step of that rule for matter whose left-handed and right-handed halves feel a force equally, and found that all members of a multiplet (a set of particles the force turns into one another) must then have the same mass. Real matter is not like that: the weak force acts differently on the two halves.

This result redoes the first step for such matter. A force carrier without mass must treat the two halves of every massive particle alike. A force carrier with mass comes with a companion particle, and the rule holds exactly when that companion couples to matter with a strength fixed by the particle masses. For the particle content of the series this means that as soon as any charged particle has mass, at least three force carriers must be massive, and at most nine can stay massless: the eight of the strong force and the photon.

This is textbook physics written in the series' algebra. Later steps of the rule are not done here.

## one-liner
Standard, in the series' variables: for a Dirac line with chiral generators $V_{a} + A_{a}e$ ($e$ the vector of the odd extension) and masses $M$, $s_{0}(j_{a}\cdot A^{a} + \phi^{a}y_{a})$ is a divergence on free solutions exactly when the Goldstone couplings are $\mu_{a}S_{a} = [M, V_{a}]$, $\mu_{a}P_{a} = \{M, A_{a}\}$, so massless gauge fields are vector-like on massive fields; on the stored generation no Dirac mass form is gauge invariant and a nonzero one is annihilated by at most nine generators.
