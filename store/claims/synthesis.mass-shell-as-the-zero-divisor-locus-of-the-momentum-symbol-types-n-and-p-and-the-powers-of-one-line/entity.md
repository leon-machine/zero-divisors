---
id: synthesis.mass-shell-as-the-zero-divisor-locus-of-the-momentum-symbol-types-n-and-p-and-the-powers-of-one-line
kind: claim
version: 1
title: 'The mass shell as the zero-divisor locus of the momentum symbol'
status: proved
region: synthesis
subject: quantum-fields
tags: [obstruction-types, null-directions, spinor-modules, recovers-known-physics]
proposed_by:
  kind: ai
  session: 2026-12-14-shell
ai_involved: 'yes'
credit:
- name: Leon Butler
  role: direction
- name: Claude Fable 5.2
  role: proposal, proof and drafting
  source: run 2026-12-14-shell
review: draft
about:
- obj.transport.obstruction-types
- obj.synthesis.gtg-flat-spacetime-gauge-fields
derivations:
- name: main
  uses:
  - transport.exhaustiveness-every-zero-divisor-annihilated-idempotent@4
  - transport.no-go-level-elements@5
  - transport.type-p-self-repairing@2
  - rungs.fact-null-momenta-invite-one-rung@7
  - singularity.pseudo-inverse-identities-hyperbolic-atom@4
  - one-relation.two-presentations@5
  - one-relation.spacetime-manifold-vacuum-lines@6
  - field-theory.second-quantisation@6
  - field-theory.fock-space-maxwell-modes@5
  - synthesis.two-units-on-the-range-of-a-null-projector-and-the-null-vacuum-they-share@1
  - synthesis.massless-frequency-sign-relative-to-i4-is-not-the-chirality@1
  - synthesis.free-first-order-gravitational-curvature-is-the-helicity-two-field-with-one-line-per-null-momentum@1
  - synthesis.locality-of-the-attached-free-fields-fixes-their-statistics@5
  - synthesis.free-krein-form-and-ghost-pair-forced-by-covariance-gauge-exactness-and-photon-energy@1
  - mass.mass-symplectic-area-two-twistor-formula@3
  proof: proof-main.tex
checked_by:
- kind: proof
  derivation: main
- kind: check
  ref: check.py::check_symbols_of_the_four_stored_free_equations
- kind: check
  ref: check.py::check_shell_is_the_zero_divisor_locus_of_type_n_and_type_p
- kind: check
  ref: check.py::check_two_sided_annihilator_and_the_powers_of_the_spinor_line
- kind: check
  ref: check.py::check_vacuum_on_the_incidence_line_is_the_spinor_line_of_a_null_momentum
- kind: check
  ref: check.py::check_massive_shell_as_a_witt_pair_the_bracket_and_the_null_vector_one_generator_up
lineage:
  motivated_by:
  - transport.no-fourth-rule
extraction:
  open_problem: op.gravitational-field-at-null-momentum
  note: >-
    Filed against the open item "a derivation of (TT)" of the problem, as the statement that puts the stored free
    equations of helicity one half, one and two under one description: the momentum symbol and its annihilator. It
    derives nothing about states: no clause uses Premise (TT) and it is not in the past cone. The store already
    applied the transport to null momenta (the stored Fact on null momenta and one rung, pinned); what is added is the symbol
    of each stored equation, its type in the stored taxonomy on each shell, the closed form k R(B) = -Ric(B . k) for
    the first-order curvature, the stored photon line as the bilinear square of the stored spinor line with the
    unit named, and the identification of a vacuum on a point's incidence line with the spinor line of a null
    momentum. Prior art, cited from memory and not used as a premise: the content of clauses (ii), (v) and (vii)
    is textbook physics in other notation. The projector (m + k)/2m is Dirac's energy projector. Clause (v) is the
    two-component spinor description of null fields: a null momentum as the product of a spinor with its
    conjugate, a null bivector as the square of its principal spinor and a null free curvature as its fourth power
    (Penrose 1960; Penrose and Rindler, volume 1; the fourth power is Petrov type N, a name that is a coincidence
    with the taxonomy's type N), the same content as the spinor-helicity formalism of scattering amplitudes; in the
    spacetime algebra the bilinears psi X rev(psi) are Hestenes' and the two-spinor calculus is Lasenby, Doran and
    Gull (1993). Clause (iv) is Wigner's classification by the rotors that fix the momentum (1939): a compact
    group at timelike momentum, a group with null rotations at null momentum, and the remark that a helicity-one
    polarisation is defined only up to the momentum (Weinberg 1964). Clause (vii) is the description of a massive
    momentum by two spinors (Penrose, Perjes, Hughston, 1970s) and the reading of the mass as a fifth, null
    completing, component. Clause (vi) is the celestial sphere of a point as the projective line of two-component
    spinors (Penrose; from memory). What is not found in the store before this result, and may be new only as an identification: the typing
    of the two shells in the stored taxonomy with the stored rules read as the two kinds of stabiliser, the stored
    projector Lambda(k) as the complement k k* of the type-N idempotent, the place of type C, and clause (i)(d).
    Already stored and only cited here, not new: the curvature line as the square of the photon line (the
    curvature theorem, clause (iv)), and the absence of an equivariant element-level inverse of null momenta
    (rungs.fact-null-momenta-invite-one-rung, first sentence). The type is a property of the element in its
    algebra: type P is said of k - m in Cl(1,3), and one generator up the same shell is of type N.
    The past cone holds, besides the foundation, thirteen postulates through the curvature theorem's pin of
    the first-order theorem (synthesis.first-order-gravitational-field-has-two-free-directions-at-null-momentum-and-four-constraints);
    no step here uses them: dark-matter.p1-single-frozen-point, dark-matter.p2-indifference,
    dark-matter.p3-nearest-dimension-representatives, dark-matter.p5-boundary-modes-hold-entropy-not,
    hawking.premise-i-interface-identification, scrambling.indifference-structural-premise-series,
    singularity.q-joint-quasi-freeness-s-wave, singularity.rate-models-kinematic-inputs-l-u,
    standard-model.slot-module-hypothesis, synthesis.common-ceiling-coupling-premise,
    synthesis.krein-form-premise-indefinite-inner-product-for-gauge-fields,
    synthesis.premise-boundary-state-regular-at-the-edge, synthesis.premise-window-reading-of-the-atom-ladders.
    Decisions for the maintainer: whether the open-problem record names this description; whether the
    sentence that a massless field needs the hyperbolic plane is recorded as a reading (the Reading says why;
    the sentence is examined in synthesis.reciprocal-on-points-acts-on-free-first-order-fields-exactly-at-zero-mass-whatever-the-type-of-the-symbol);
    and why the first-order linear-algebra theorem carries dark-matter and horizon premises in its cone.
---

## formal
Work in $\Cl(1,3)$ with signature $(+,-,-,-)$, frame $e_{a}$ and reciprocal frame $e^{a}$, $I_{4} = e_{0}e_{1}e_{2}e_{3}$, $\sigma_{j} = e_{j}e_{0}$, $\IS = I_{4}\sigma_{3}$, $q_{\pm} = \tfrac12(1 \pm \sigma_{3})$, $w = (1 + e_{0})q_{+}$, and write $\mu_{X}$, $\mu'_{X}$ for left and right multiplication by $X$ (the letter $L$ is kept for the stored curvature line), $\Cl^{\pm}$ for the even and odd parts, $X^{\dagger} = e_{0}\rev{X}e_{0}$. For a vector $k$ and a real $m \ge 0$ the \emph{symbol} is the element $k - m$; the \emph{shell} is $Q(k) = m^{2}$, $k \neq 0$. For null $k$ with $k \cdot e_{0} \neq 0$ put $k^{*} = e_{0}ke_{0}/(4(k \cdot e_{0})^{2})$ and $\Lambda(k) = ke_{0}/(2\,k \cdot e_{0})$, the projector of Proposition \claimref{field-theory.second-quantisation}(1); $S_{k} = \{\psi \in \Cl^{+} : k\psi = 0\}$; $P_{k}$ is the set of bivectors $f$ with $kf = 0$, the photon line of Proposition \claimref{field-theory.fock-space-maxwell-modes}(2). The first-order curvature $\mathcal{R}_{k}[h](B) = -\tfrac12\,k \wedge h(B \cdot k)$ of a symmetric map $h$ of the vectors, its Ricci map $\mathrm{Ric}(b) = \sum_{a} e^{a} \cdot \mathcal{R}_{k}[h](e_{a} \wedge b)$, the space $\shW$ of free curvatures, the pairing $\hp{A}{B} = \br{AB}_{0} + \br{AB}_{4}$ and the curvature line $L_{k}$ are those of Theorem \claimref{synthesis.free-first-order-gravitational-curvature-is-the-helicity-two-field-with-one-line-per-null-momentum} (the curvature theorem); the gravitational gauge field is that of Definition \claimref{obj.synthesis.gtg-flat-spacetime-gauge-fields} at first order on flat spacetime. Types N, P, C are those of Definition \claimref{obj.transport.obstruction-types}. For a field $\Phi = \cos(k \cdot x)\,\Phi_{1} + \sin(k \cdot x)\,\Phi_{2}$ with constant $\Phi_{1}, \Phi_{2}$, $\nabla\Phi = \cos(k \cdot x)\,k\Phi_{2} - \sin(k \cdot x)\,k\Phi_{1}$.
\begin{enumerate}
\item[(i)] \emph{(The symbol of each stored free equation; proved.)}
(a) The massless spinor field is an even $\psi$ with $\nabla\psi = 0$; at momentum $k$ the amplitudes satisfy $k\psi_{0} = 0$: the symbol is $\mu_{k} : \Cl^{+} \to \Cl^{-}$.
(b) The massive Dirac field in the even form fixed by the conventions, $\nabla\psi\,\IS = m\psi e_{0}$, has plane waves $\psi_{0}e^{-\IS\,k \cdot x}$ with $k\psi_{0} = m\psi_{0}e_{0}$ (Theorem \claimref{synthesis.two-units-on-the-range-of-a-null-projector-and-the-null-vacuum-they-share}(ii)). On the even field the symbol is $\mu_{k} - m\mu'_{e_{0}}$, a map $\Cl^{+} \to \Cl^{-}$ that is not multiplication by an element. The bijection $\psi \mapsto \psi w$ of that theorem's clause (iii) onto the left ideal $\Cl(1,3)q_{+}$ carries it to $\mu_{k - m}$: $k\psi_{0} = m\psi_{0}e_{0}$ if and only if $(k - m)(\psi_{0}w) = 0$. The unit of the field is right multiplication by $\IS$ on the even field, which is right multiplication by $I_{4}$ on the ideal.
(c) For a bivector field with $\nabla F = J$, $J$ a vector field, the amplitudes satisfy $kF_{2} = J_{1}$, $kF_{1} = -J_{2}$: the symbol is $\mu_{k}$ on bivectors.
(d) For every symmetric map $h$, every vector $k$ and every bivector $B$,
\[
k\,\mathcal{R}_{k}[h](B) = -\,\mathrm{Ric}(B \cdot k) ,
\]
the wedge part being zero by clause (i)(c) of the curvature theorem. The free equation of that theorem's clause (iii), $k\,W(B) = 0$ on $W \in \shW$, is its restriction to $\shW$, where $\mathrm{Ric} = 0$; the homogeneous equation $k\,\mathcal{R}_{k}[h](B) = 0$ alone admits one further direction (clause (ii)).
\item[(ii)] \emph{(Off the shell the symbol is invertible, on it a zero divisor; proved.)} $(k - m)(k + m) = Q(k) - m^{2}$. If $Q(k) \neq m^{2}$ then $(k - m)^{-1} = (k + m)/(Q(k) - m^{2})$, the amplitude is fixed by the source, and in (c) and (d): $F_{2} = kJ_{1}/Q(k)$, a bivector exactly when $k \cdot J_{1} = 0$, and $\mathcal{R}_{k}[h](B) = -\,k\,\mathrm{Ric}(B \cdot k)/Q(k)$, so that the first-order curvature is fixed by its Ricci map, which the first-order field equation equates to a linear function of the source. If $Q(k) = m^{2}$, $k \neq 0$, then $k - m$ is a zero divisor and $\ker \mu_{k - m} = (k + m)\Cl(1,3)$, of real dimension $8$; on the stored modules the kernel has real dimension $4$ on $\Cl^{+}$ (for $m = 0$; it is $S_{k} = \Lambda(k)\Cl^{+}$), $4$ on $\Cl(1,3)q_{+}$, $2$ on the bivectors (for $m = 0$; it is $P_{k}$) and $2$ on $\shW$ (for $m = 0$; it is $L_{k}$, by the curvature theorem). At $Q(k) = 0$ the symmetric maps $h$ with $k\,\mathcal{R}_{k}[h](B) = 0$ for every $B$ are those with $\mathrm{Ric}(b) = \lambda\,(b \cdot k)\,k$ for a real $\lambda$; those with $\lambda = 0$ have curvature in $L_{k}$, and the identity map has $\lambda = 1$ and a nonzero curvature outside $\shW$.
\item[(iii)] \emph{(The types; proved.)} Let $Q(k) = 0$, $k \neq 0$. Then $k$ is of type N: $k^{*}$ is a null vector with $kk^{*} + k^{*}k = 1$, $e = k^{*}k$ is an idempotent with $k(1 - e) = 0$, and the stored projector is its complement, $\Lambda(k) = kk^{*} = 1 - e$. Let $Q(k) = m^{2}$, $m > 0$. Then, in $\Cl(1,3)$, $k - m = -2m(1 - e_{m})$ with $e_{m} = \tfrac12(1 + k/m)$ an idempotent that is not central, $(k - m)e_{m} = 0$ and $\ker \mu_{k - m} = e_{m}\Cl(1,3)$: in $\Cl(1,3)$ the symbol is a multiple of a type-P idempotent in the prototype form of the definition. It is not of type N there: no nonzero even and no nonzero odd element is annihilated by $k - m$, so no annihilating idempotent has the form $wv$ of a hyperbolic pair, which is the criterion of Theorem \claimref{transport.exhaustiveness-every-zero-divisor-annihilated-idempotent}(2). Type C does not occur in $\Cl(1,3)$, in its complexification $\Cl(2,3)$ or in the completion $\Cl(2,4)$ (the centre is the scalars in $\Cl(1,3)$ and $\Cl(2,4)$, and the scalars with a unit $I_{5}$ of square $-1$ in $\Cl(2,3)$). It occurs in the complexified even algebra $\Cl^{+}(1,3) \oplus \Cl^{+}(1,3)I_{5}$ inside $\Cl(2,3)$, where $\tfrac12(1 \pm I_{4}I_{5})$ are central idempotents exchanged by every vector $k$, and in $\Cl(1,4)$ (clause (vii)). The type is a property of the element and of the algebra it is written in, not of the shell: in $\Cl(1,3)$ the massive symbol $k - m$ is of type P, and in $\Cl(1,4)$ the same shell is the null cone of $k + me_{-}$, of type N (clause (vii)); what does not depend on the presentation is the stabiliser of $k$ (clause (iv)).
\item[(iv)] \emph{(The rule of each type on its shell; proved.)} On the massive shell $(k - m)/(4m^{2})$ is a pseudo-inverse of $k - m$ in both von Neumann senses, and $R\,\bigl((k - m)/(4m^{2})\bigr)\rev{R}$ is the pseudo-inverse attached to $Rk\rev{R}$ for every rotor $R$: the identity repair of Proposition \claimref{transport.type-p-self-repairing}, applied to $1 - e_{m}$. On the massless shell every partner is a pseudo-inverse, $kk^{*}k = k$ (Proposition \claimref{singularity.pseudo-inverse-identities-hyperbolic-atom}), and none is equivariant, by Theorem \claimref{transport.no-go-level-elements} (for null momenta this is already stored: Fact \claimref{rungs.fact-null-momenta-invite-one-rung}, first sentence): for $v$ orthogonal to $k$ and $k^{*}$ the rotor $R_{v} = 1 + \tfrac12 kv$ fixes $k$ and
\[
R_{v}\,k^{*}\,\rev{R_{v}} = k^{*} - \tfrac12 v - \tfrac14 Q(v)\,k ,
\]
while $R_{v}\psi = \psi$ for $\psi \in S_{k}$, $R_{v}f\rev{R_{v}} = f$ for $f \in P_{k}$, and $R_{v}\epsilon\rev{R_{v}} = \epsilon + (v \cdot \epsilon)\,k$ for a vector $\epsilon$ orthogonal to $k$: the shear of the partner is not seen by the annihilators, and it moves a polarisation by a multiple of the momentum.
\item[(v)] \emph{(One line and its powers; proved.)} Let $Q(k) = 0$, $k = \omega(e_{0} + n)$ with $\omega \neq 0$, $n \cdot e_{0} = 0$, $Q(n) = -1$, and let $m_{1}, m_{2}$ be orthogonal unit spacelike vectors orthogonal to $k$ and $e_{0}$.
(a) $\ker \mu_{k} \cap \ker \mu'_{k} = k\,\Cl(1,3)\,k = \mathrm{span}\{k\} \oplus P_{k} \oplus \mathrm{span}\{I_{4}k\}$, of real dimension $4$, and $kBk = 2\,k \wedge (B \cdot k)$ for a bivector $B$.
(b) For $\psi, \phi \in S_{k}$ and any $X$, $\psi X\rev{\phi} \in k\,\Cl(1,3)\,k$; the products with $X$ even span $P_{k}$, those with $X$ odd span $\mathrm{span}\{k, I_{4}k\}$.
(c) $\ell_{k}^{\pm} = S_{k}q_{\pm}$ are real planes with $S_{k} = \ell_{k}^{+} \oplus \ell_{k}^{-}$, each stable under left multiplication by $I_{4}$ (one line over $\mathrm{span}\{1, I_{4}\}$), and on $\ell_{k}^{\pm}$, $I_{4}\psi = \pm\psi\,\IS$. On each, $\beta(\psi, \phi) = \psi\sigma_{1}\rev{\phi}$ is symmetric, bilinear over $\mathrm{span}\{1, I_{4}\}$ for left multiplication, and maps onto $P_{k}$, with $\br{\beta(\psi,\psi)^{\dagger}\beta(\psi,\psi)}_{0} = 2\br{\psi^{\dagger}\psi}_{0}^{2}$; and $\psi e_{0}\rev{\psi}$ is a null vector with $e_{0}$-component $\br{\psi^{\dagger}\psi}_{0}$, a multiple of $k$. So the momentum is the square of a chiral line taken with the vector $e_{0}$, the stored photon line its square taken with the bivector $\sigma_{1}$, and the stored curvature line $L_{k}$, generated by $\hp{f}{\,\cdot\,}f$ with $f \in P_{k}$, its fourth power (that $L_{k}$ is the square of the photon line is stored, clause (iv) of the curvature theorem; what is added is the step from the spinor line to the photon line). "Line" means one of $\ell_{k}^{\pm}$: $S_{k}$ itself has two dimensions over $\mathrm{span}\{1, I_{4}\}$, its symmetric square three, and by (b) the products from $\ell_{k}^{+} \times \ell_{k}^{+}$, $\ell_{k}^{-} \times \ell_{k}^{-}$ and $\ell_{k}^{+} \times \ell_{k}^{-}$ all lie in the one line $P_{k}$. The two chiral lines have the same square; the two helicities of the stored photon are the two signs of frequency on $P_{k}$ (Proposition \claimref{field-theory.fock-space-maxwell-modes}(3)), not the squares of the two chiral lines.
(d) The rotors $R_{v}$ of (iv) act as the identity on $S_{k}$, $P_{k}$ and $L_{k}$. The rotation $R_{\theta} = \exp(\tfrac{\theta}{2}I_{4}e_{0}n)$ fixes $k$ and acts on $S_{k}$ as $e^{-I_{4}\theta/2}$ (Theorem \claimref{synthesis.massless-frequency-sign-relative-to-i4-is-not-the-chirality}(i)), on $P_{k}$ as $e^{-I_{4}\theta}$ and on $L_{k}$ as $e^{-2I_{4}\theta}$: weights $\tfrac12$, $1$, $2$, one sign for both chiral lines.
(e) For bivectors $A, B$: $\sum_{\epsilon = m_{1}, m_{2}}\br{A(k \wedge \epsilon)}_{0}\br{B(k \wedge \epsilon)}_{0} = -\tfrac12\br{AkBk}_{0}$, which on the cone is the stored quadratic of Theorem \claimref{synthesis.locality-of-the-attached-free-fields-fixes-their-statistics}(1); the stored spinor sum is $ke_{0} = 2(k \cdot e_{0})\,kk^{*}$; and with $w_{1} = \hp{f_{1}}{\,\cdot\,}f_{1}$, $f_{1} = k \wedge m_{1}$, $w_{2} = I_{4}w_{1}$, $p(A, B) = -\tfrac12\br{AkBk}_{0}$,
\[
\sum_{j = 1, 2}\br{A\,w_{j}(B)}_{0}\br{C\,w_{j}(D)}_{0} = p(A, C)\,p(B, D) - p(I_{4}A, C)\,p(I_{4}B, D) .
\]
The sums are sandwiches by the symbol, of degree $1$, $2$, $4$ in $k$.
(f) On the vectors orthogonal to $k$ the map $\epsilon \mapsto k\epsilon = k \wedge \epsilon$ has kernel $\mathrm{span}\{k\}$ and image $P_{k}$: the grade-one part of the annihilator of the symbol is the pure-gauge polarisation of Theorem \claimref{synthesis.free-krein-form-and-ghost-pair-forced-by-covariance-gauge-exactness-and-photon-energy}, and that theorem's field-strength map is $\mu_{k}$ on the polarisations orthogonal to $k$.
\item[(vi)] \emph{(The kernel of a null momentum on the incidence line of a point; proved.)} In the completion $\Cl(2,4)$, the added plane spanned by $e_{+}, e_{-}$ with $e_{+}^{2} = 1$, $e_{-}^{2} = -1$, put $\nO = \tfrac12(e_{+} + e_{-})$, $\nInf = e_{+} - e_{-}$, $X(y) = \nO + y - \tfrac12 Q(y)\nInf$, and let $\mathcal{L}_{y}$ (written $L_{x}$ in the stored theorem) be the kernel of $X(y)$ on the conformal spinors $\CS = \Cl^{+}(2,4)P$, $P = \tfrac14(1 + e_{+}e_{-})(1 + e_{0}e_{1})$, the incidence line of Theorem \claimref{one-relation.spacetime-manifold-vacuum-lines}(2), of real dimension $4$. For every nonzero $u \in \mathcal{L}_{0}$ the real vectors of spacetime that annihilate $u$ form one null ray $\R k_{u}$, and $[u] \mapsto \R k_{u}$ is a bijection from the lines of $\mathcal{L}_{0}$ over $\mathrm{span}\{1, I_{4}\}$ to the null rays. For null $k \neq 0$ the kernel of $k$ on $\mathcal{L}_{0}$ is $\mathcal{L}_{0} \cap \mathcal{L}_{k}$, one line over $\mathrm{span}\{1, I_{4}\}$, and for each $u_{0} = q_{+}u_{0} \neq 0$ in $\mathcal{L}_{0}$ the map $x \mapsto xu_{0}$ is an isomorphism of left modules of $\Cl^{+}(1,3)$ from $\Cl^{+}q_{+}$ onto $\mathcal{L}_{0}$ that carries $\ell_{k}^{+}$ onto that line for every null $k$; for $Q(k) \neq 0$, $\mathcal{L}_{0} \cap \mathcal{L}_{k} = 0$. The conformal spinors' unit, right multiplication by $I_{6} = I_{4}e_{+}e_{-}$, is minus left multiplication by $I_{4}$ on $\mathcal{L}_{0}$ and plus it on $\mathcal{L}_{\infty} = \ker\nInf$. For every $k$, on any shell or none, $X(k)$ is null and $\mathcal{L}_{k}$ has real dimension $4$.
\item[(vii)] \emph{(The massive shell; proved.)} Let $Q(k) = m^{2}$, $m > 0$. For every null $k_{1}$ with $k \cdot k_{1} = \tfrac12 m^{2}$, $k_{2} = k - k_{1}$ is null and $a = k_{1}/m$, $a^{*} = k_{2}/m$ satisfy $aa^{*} + a^{*}a = 1$ (a Witt pair in the sense of Proposition \claimref{one-relation.two-presentations}); the symbol is $m(a + a^{*} - 1)$ and $e_{m} = \tfrac12(1 + a + a^{*})$. For $\psi_{1}, \psi_{2} \in \Cl^{+}q_{+}$ with $k_{i} = \psi_{i}e_{0}\rev{\psi_{i}}$ there is a unique $z \in \mathrm{span}\{1, I_{4}\}$ with $\rev{\psi_{1}}\psi_{2} = z\,\sigma_{1}q_{+}$; it is antisymmetric in $(\psi_{1}, \psi_{2})$, and
\[
Q(k_{1} + k_{2}) = 2\,k_{1} \cdot k_{2} = |z|^{2} ,
\]
the two-spinor formula of Proposition \claimref{mass.mass-symplectic-area-two-twistor-formula} in the spacetime algebra (the factor $2$ there is the normalisation of the map from spinors to vectors). In $\Cl(1,4)$, with $e_{-}$ adjoined, $K = k + me_{-}$ has $Q(K) = Q(k) - m^{2}$; on the shell $v = K/2m$, $w = (k - me_{-})/2m$ is a hyperbolic pair with $vw = \tfrac12(1 + e_{-}k/m)$, so there the massive shell is of type N; $u_{5} = I_{4}e_{-}$ is central of square $+1$ (it is not a unit, and not the $I_{5}$ of clause (iii)), the central idempotents $\tfrac12(1 \pm u_{5})$ are of type C, and in the ideal of $\tfrac12(1 - u_{5})$ the vector $K$ acts as $k + mI_{4}$, a square-zero element of $\Cl(1,3)$ with $(1 - I_{4})(k - m) = (k + mI_{4})(1 + I_{4})$.
\end{enumerate}
\emph{Reading (argued).} Each stored first-order free equation says that the momentum symbol annihilates the amplitude; the free field at $k$ is the annihilator of a zero divisor, of type N on the massless shell and of type P on the massive one, and the stored mode lines of helicity one half, one and two are the first, second and fourth powers of one chiral line, taken with left multiplication by $I_{4}$, which is available at $m = 0$ only (at $m > 0$ the field's unit is the right one and the kernel of $k - m$ is not stable under left $I_{4}$). The type is a statement about the element $k - m$ of $\Cl(1,3)$: one generator up the massive shell is a null cone (clause (vii)), so the type is not an invariant of the shell. What does not depend on the presentation is the stabiliser, and the two stored rules appear as the two kinds of stabiliser: at timelike momentum the idempotent, and with it a pseudo-inverse, is carried along by every rotor; at null momentum every partner is sheared by the null rotations, and the freedom this leaves is the momentum itself, the pure-gauge direction, which the annihilators do not see. The no-go half of the type-N rule is stored for null momenta already (the Fact cited in (iv)); the repair half, the ascent by a hyperbolic plane, is used by no clause: everything in (i) to (v) and in the first half of (vii) lies in $\Cl(1,3)$, and (vi) shows that in the completion every momentum is null, so the completion does not tell the shells apart. Read as a dictionary (argued): by (vi) a vacuum on a point's incidence line and the massless spinor line of a null momentum are one object, and the null direction that clause (3) of the stored theorem says a choice of vacuum supplies is the ray of that momentum; this reading uses the momentum vector $k$ as a point of the completion and an isomorphism that depends on the choice of $u_{0}$. Nothing here gives states or mode operators, and nothing selects helicity two: the $2s$-fold power of the line exists with weight $s$ for every $s$, as the Reading of the curvature theorem already says of the powers of the photon line. Ledger: transport-absent for (i) to (v) and (vii), which are standard physics restated in the spacetime algebra and typed in the stored taxonomy; transport-convenient for (vi), which identifies two stored objects.

## technical
The store writes its free fields with the vector derivative. At momentum $k$ each equation says that left multiplication by the symbol, $k$ for a massless field and $k - m$ for the Dirac field, annihilates the amplitude. This holds for the massless spinor on the even algebra, for the Maxwell bivector, and for the first-order gravitational curvature, where the full statement is $k\,\mathcal{R}_{k}[h](B) = -\mathrm{Ric}(B \cdot k)$ at every momentum. For the Dirac field in the even form fixed by the conventions the symbol is a left multiplication by $k$ minus a right multiplication by $e_{0}$ and is not an element of the algebra; the stored bijection onto the left ideal $\Cl(1,3)q_{+}$ turns it into multiplication by $k - m$, with the unit acting on the right.

Since $(k - m)(k + m) = Q(k) - m^{2}$, the symbol is invertible off the shell, with the reciprocal as inverse, and the field is fixed by its source there: $F = kJ/Q(k)$, and $\mathcal{R}_{k}[h](B) = -k\,\mathrm{Ric}(B \cdot k)/Q(k)$. On the shell it is a zero divisor whose annihilator is half of each module: the stored spinor space, the stored photon line, the stored curvature line.

In the stored taxonomy the massless shell is type N: the time-reflected momentum, suitably scaled, is a hyperbolic partner $k^{*}$, and the stored projector onto the solutions is $kk^{*}$, the complement of the annihilating idempotent $k^{*}k$. The massive shell is type P in $\Cl(1,3)$: $k - m$ is $-2m$ times the complement of the idempotent $\tfrac12(1 + k/m)$, and it is not type N there because nothing of pure parity is annihilated by it. The type depends on the presentation: one generator up, in $\Cl(1,4)$, $k + me_{-}$ is a null vector on the same shell, of type N. The invariant is the stabiliser of the momentum, which contains null rotations at a null momentum and none at a timelike one. Type C occurs in none of the algebras the fields live in; it appears when the even algebra is complexified with a second unit $I_{5}$, as the two ideals on which $I_{5}$ acts as $-I_{4}$ and as $+I_{4}$ (related with a sign, never identified), and one generator up, in $\Cl(1,4)$, as the sign of the mass.

The stored rules of the two types are visible on the shells. At $m > 0$ the pseudo-inverse $(k - m)/4m^{2}$ is a polynomial in $k$ and so is carried along by every rotor: no ascent is needed. At $m = 0$ the stored no-go applies to the cone of momenta: a null rotation $1 + \tfrac12 kv$ fixes $k$ and moves every partner, by $-\tfrac12 v - \tfrac14 Q(v)k$, while acting as the identity on the spinor space and on the photon line.

At a null momentum the two-sided annihilator is $k\,\Cl(1,3)\,k$, four-dimensional: the momentum, the photon line and the dual of the momentum. Products $\psi X\rev{\phi}$ of two massless spinor amplitudes fill it: the photon line for even $X$, the momentum and its dual for odd $X$. On each of the two chiral lines the map $\psi\sigma_{1}\rev{\phi}$ is symmetric and bilinear for left multiplication by $I_{4}$, so the photon line is the square of the spinor line with the field theory's unit and with no identification of units; relative to the right unit $\IS$ the sign is plus on one chiral line and minus on the other. The stabiliser acts through one rotation with weights $\tfrac12$, $1$, $2$ on the spinor, photon and curvature lines, and the null rotations act trivially. The stored polarisation sums are sandwiches by $k$: $ke_{0}$, $-\tfrac12\br{AkBk}_{0}$, and a quartic that factorises into two of the latter.

In the completion, each vacuum on the incidence line of a point is annihilated by exactly one null ray of spacetime vectors, and the kernel of a null $k$ on that line is one line over $\mathrm{span}\{1, I_{4}\}$. Read as a dictionary (argued), the massless spinor line of a null momentum is one vacuum on the stored line of vacua of a point, and that line of vacua is the family of the spinor lines of all null momenta. The conformal spinors' unit is minus $I_{4}$ there. Every momentum, massive or not, is a null point of the completion.

A massive momentum is $m(a + a^{*})$ for a Witt pair of null momenta; the squared mass is the squared modulus of the antisymmetric bracket of the two spinors, which is the stored two-spinor formula; the type-P idempotent depends on the sum only. With one generator adjoined, $k + me_{-}$ is a null vector on the shell, which is why the type is not an invariant of the shell.

Not shown: anything about states, mode operators or interacting fields; an action of the conformal algebra on momenta; anything at higher than first order. Ledger: transport-absent, except the dictionary with the line of vacua, which is transport-convenient. The content is textbook (Dirac's projectors, the two-component spinor description of null fields, Wigner's stabilisers); what the series adds is the identification with its own taxonomy and its own stored lines.

## lay
The series began with a classification of the ways division can fail in the algebra it uses. This result applies that classification to a place where physics divides all the time: a free field of a given momentum is found by dividing by the momentum, or by the momentum minus the mass.

For almost every momentum the division is possible, and then the field is completely fixed by whatever produces it. The exceptions are the momenta a free particle can have. There the division fails, and the free wave is exactly the set of things that the momentum multiplies to zero.

The failure is of two different kinds. For light, and for every massless field, the momentum is a direction of zero length: the first kind in the series' list. For a particle with mass it is the second kind, a projection that keeps half of a space, in the four-dimensional algebra; with one more dimension the massive momentum becomes a direction of zero length too, so the kind is a statement about how the momentum is written. The series already had a rule for each: the second kind repairs itself, the first cannot be repaired in a way that looks the same to every observer. On the massless side this is the familiar fact that a light wave's polarisation is only defined up to adding the direction of travel.

The massless waves of spin one half, spin one and spin two that the series stores turn out to be the first, second and fourth powers of a single line (one for each handedness of the spin-half wave, with the same square), and each such line is one of the vacua on the line of vacua that the series uses to describe a point of spacetime: the vacua of a point are the massless spinor lines of all null directions.

None of this is new physics. It is known material, written in the series' language and matched to the series' own list. It says nothing about quantum states.

## one-liner
At momentum $k$ each stored first-order free equation (massless spinor, Dirac field on the left ideal $\Cl(1,3)q_{+}$, Maxwell bivector, first-order curvature with $k\,\mathcal{R}_{k}[h](B) = -\mathrm{Ric}(B \cdot k)$) says the symbol $k - m$ annihilates the amplitude; off the shell its inverse is $(k + m)/(Q(k) - m^{2})$, on the massless shell it is of type N with the stored projector equal to $kk^{*}$, on the massive shell, in $\Cl(1,3)$, of type P with idempotent $\tfrac12(1 + k/m)$ and not of type N (one generator up, in $\Cl(1,4)$, $k + me_{-}$ is null: the type depends on the presentation, the invariant being the stabiliser), type C occurring in neither; the stored photon and curvature lines are the second and fourth powers of the spinor line for left $I_{4}$, with weights $\tfrac12, 1, 2$, and that line is a vacuum on a point's incidence line; standard physics (Dirac's projector, two-component spinors of null fields, Wigner's stabilisers) restated, transport-absent apart from that last identification, with no claim about states.
