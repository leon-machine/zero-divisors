---
id: synthesis.exact-window-sugawara-splits-as-lie-brackets-and-the-algebra-of-the-sixteen-channels
kind: claim
version: 1
title: 'Exact window Sugawara splits as Lie brackets; the 78-dimensional algebra of the sixteen'
status: proved
region: synthesis
subject: quantum-fields
tags: [bosonisation, representation-theory, classical-theorem, finite-models]
proposed_by:
  kind: ai
  session: 2026-11-30-bit-to-number
ai_involved: 'yes'
credit:
- name: Leon Butler
  role: direction
- name: Claude Fable 5.2
  role: proposal, proof and drafting
  source: run 2026-11-30-bit-to-number
review: draft
about:
- obj.tower.tower
derivations:
- name: main
  uses:
  - synthesis.window-energy-of-one-generation-is-exactly-the-so10-sugawara-energy@1
  - field-theory.imported-tower-limit@3
  - std-algebra.witt-basis-car@1
  - synthesis.spin10-clause-content-is-the-neutral-singlet-choice@2
  - synthesis.slot-module-light-ray-arrays-are-weyl-components@3
  - synthesis.cpt-closure-forces-slot-module-and-chirality@1
  - synthesis.standard-model-currents-of-the-sixteen-channels-levels-and-window-sugawara-split@1
  - standard-model.automorphisms-preserve-slot-pair-split-are@7
  proof: proof-main.tex
checked_by:
- kind: proof
  derivation: main
- kind: check
  ref: check.py::check_bracket_is_a_lie_bracket_exactly_when_the_antisymmetrised_tensor_vanishes
- kind: check
  ref: check.py::check_window_energy_is_the_sum_of_the_sugawara_parts_for_a_passing_family_only
- kind: check
  ref: check.py::check_the_sixteen_bracket_is_the_scalar_part_plus_a_third_of_the_bivector_part
- kind: check
  ref: check.py::check_killing_form_and_dynkin_diagram_of_the_algebra_of_dimension_seventy_eight
- kind: check
  ref: check.py::check_stored_subalgebras_of_the_chain_only_so10_with_the_number_generator_removes_the_remainder
lineage:
  motivated_by:
  - synthesis.window-energy-of-one-generation-is-exactly-the-so10-sugawara-energy
  - synthesis.standard-model-currents-of-the-sixteen-channels-levels-and-window-sugawara-split
extraction:
  open_problem: op.qft-non-abelian-gauge-fields
  note: >-
    Filed on the observation that the stored
    exact identity H = H_so(10) + H_N of one generation's sixteen channels is the symmetric-space theorem of
    Goddard, Nahm and Olive for E6/(Spin(10) x U(1)). WHAT IS STORED AND NOT CLAIMED HERE: the window lemma Phi(C) =
    one-body term minus Q(A_C)/2, the u(n) form, the values K = 45/16, A_so(10) = -3 A_N, lambda = 4 and the
    identity itself, and that u(5) alone fails (the cited theorem, whose extraction note already names the
    symmetric-space criterion and E6 from memory and uses neither); the embedding of the gauge algebra and the
    central value 52/7 of its coset (the cited theorem on the Standard Model currents). WHAT IS ADDED, at its size:
    (1) the equivalence, proved in both directions from the stored lemma, between an exact window split and the
    Jacobi identity of a bracket on dual channels, currents and channels; (2) that the Sugawara denominators 2 +
    lambda are then forced, as the Killing form of that algebra in units of the channel trace, and with them the
    one-body coefficient 1/2, which the cited theorem verifies as a value (a direct computation here, standard in
    substance: see PRIOR ART); that the number current cannot be left out; (3) the bracket of the sixteen in the
    algebra of the five tower planes, scalar part plus one third of the bivector part; (4) the root system of the
    resulting algebra of dimension 78, computed, with the E6 diagram; (5) exact tests of the stored subalgebras of
    the chain. TESTS FIXED BEFORE COMPUTING: that the bracket closes on the stored channels (it does); that the
    relation is more than two true statements side by side (it is an equivalence, checked also on a family that
    fails); that the diagram is that of E6 and not of the two other algebras of dimension 78 and rank six (it is);
    that Pati-Salam and the Standard Model algebra, with every invariant quadratic tensor of their centraliser torus
    allowed, leave a remainder on every multiplet of more than one channel (they do). All held. PRIOR ART, none of
    it a premise: the theorem is in substance that of P. Goddard, W. Nahm and D. Olive, Symmetric spaces, Sugawara's
    energy momentum tensor in two dimensions and free fermions, Phys. Lett. B 160 (1985) 111 (bibliographic data
    read on an index page; the paper itself was not read; its statement was read as quoted in Q-H. Park and H. J.
    Shin, arXiv:hep-th/9703096, section 2, "free fermions possess Sugawara's energy-momentum tensor if free fermions
    transform under G as the generators of the symmetric space K/G do", and as summarised in the memoir of D. Olive
    by E. Corrigan and P. Goddard, arXiv:2009.05849, its authors read on the index page); the case here is the
    complex one, fermions in a module V with conjugate V*, for which the symmetric space is Hermitian and the
    algebra is graded in degrees -1, 0, 1. The construction of such an algebra from a module and a tensor with A = 0
    is the classical construction of Tits, Kantor and Koecher (Jordan pairs; from memory, not read). The Killing
    identity of clause (ii), B = (2 + lambda_i) tr on f_i, is the additivity of the Dynkin index when the adjoint
    module of the large algebra is restricted to f_i (its own adjoint module, the channels, the dual channels and
    trivial summands), standard in the literature on conformal embeddings (from memory, not read); so the forcing of
    the denominators is prior art in substance, and what is added is its proof in the store's finite form. That E6
    contains so(10) + u(1) with 78 = 45 + 1 + 16 + 16 is classical (from memory). The lists of conformal embeddings
    (A. N. Schellekens and N. P. Warner, 1986; F. A. Bais and P. G. Bouwknegt, 1987; R. Arcuri, J. Gomes and D.
    Olive, 1987; from memory) contain so(10) at level 4 in su(16) at level 1. So nothing here is new mathematics.
    What the store gains is the finite form: no normal ordering, no limit, an equivalence of tensor identities valid
    on every window of at least one level, with every step proved from the stored lemma, and the explanation of the
    stored numbers 6, 32, 45/16 and -3. Ledger: clauses (i), (ii) transport-absent (finite CAR algebra and linear
    algebra); (iii) to (v) transport-convenient (the sixteen channels are the series' slot module on the light rays
    of a horizon). The build marks this entity transport-essential, by its rule that a result is essential when each
    of its derivations has an essential premise: three premises are so marked (the theorem on the window energy of
    one generation, the theorem on the light-ray arrays of the slot module and the theorem on the Standard Model
    currents). What they bring from transport is only the reading of the sixteen as the channels of a light ray; the
    window lemma, the tensor values and the central values taken from them are statements about a finite CAR
    algebra, and no step of (i) to (v) uses transport. NOT CLAIMED: that the algebra of dimension 78 is a symmetry
    of anything (the channel modes anticommute, while the channels commute in the bracket: it is the algebra whose
    Jacobi identity encodes the cancellation, and it does not act on the window); any unification or gauge
    statement; any statement about the number of generations (the mod-24 recurrence test is not used, and readings linking
    the number 3 = det of the Cartan matrix to the stored third-turn of one generation's sea were tested and found
    to be the same number only: the central element is the exponential of the number generator, which is the
    identity on every window); that so(10) with the number generator is the only algebra containing the gauge
    algebra with an exact split (the sum of the gl of the six gauge multiplets has one, clause (v)); the statement
    for all subalgebras acting irreducibly on the sixteen would need Cartan's classification of the Hermitian
    symmetric spaces, which is not stored. DECISIONS FOR THE MAINTAINER: whether to import the theorem of Goddard,
    Nahm and Olive and Cartan's list as Facts (then the selection among irreducible subalgebras could be stated);
    whether the ledger should be recorded per clause, since the build's mark for the whole entity (essential)
    differs from the clause labels (absent and convenient); whether the extraction note of the cited theorem should
    point here in place of its remark from memory; whether the split real form matters (the bracket is written over
    the rationals in the algebra of five hyperbolic planes; with the unit J of the channels it is the complex
    algebra, and no real form is singled out by the stored results).
---

## formal
Notation of Theorem \claimref{synthesis.window-energy-of-one-generation-is-exactly-the-so10-sugawara-energy}: a window of $L \ge 1$ levels with $n \ge 2$ channels, tower modes $c_{x,k}$ (Fact \claimref{field-theory.imported-tower-limit}), pair currents $j^{xy}_{m}$, $H = \sum_{x,k}(k + \tfrac12)n_{x,k}$, and for a tensor $C_{xy,zu} = C_{zu,xy}$ the window operator $\Phi(C)$ with $(K_{C})_{xu} = \sum_{y}C_{xy,yu}$, $A_{C}(a,b,c,d) = C_{ac,bd} - C_{ad,bc}$ and the quartic $Q(A)$; by clause (i) there, $\Phi(C) = \sum_{x,u}(K_{C})_{xu}\sum_{l}(2l + 1)c^{*}_{x,l}c_{u,l} - \tfrac12Q(A_{C})$ on every window. Let $k$ be the field of scalars of the channels ($\mathrm{span}\{1, J\}$ in the stored reading; the statements hold over every field of characteristic zero, and on the sixteen channels all structure constants below are rational). Write $V = k^{n}$ for the columns (the channels) and $V^{*}$ for the rows (the dual channels). Let $\mathfrak{f} \subseteq \gl(n)$ be a Lie algebra of channel matrices and $C = \sum c^{AB}M_{A}\otimes M_{B} \in \mathfrak{f}\otimes\mathfrak{f}$ a symmetric tensor invariant under $\mathfrak{f}$, with entries $C_{xy,zu} = \sum c^{AB}(M_{A})_{xy}(M_{B})_{zu}$. On $\mathfrak{g}_{C} = V^{*} \oplus \mathfrak{f} \oplus V$ define the antisymmetric bilinear bracket
\[
[X, Y] = XY - YX, \quad [X, s] = Xs, \quad [X, t^{*}] = -t^{*}X, \quad [s, t^{*}] = D_{C}(s, t^{*}) := \sum c^{AB}(t^{*}M_{A}s)\,M_{B}, \quad [V, V] = [V^{*}, V^{*}] = 0
\]
($X, Y \in \mathfrak{f}$, $s \in V$, $t^{*} \in V^{*}$), of degrees $-1, 0, 1$ on $V^{*}, \mathfrak{f}, V$.
\begin{enumerate}
\item[(i)] \emph{(The Jacobi identity is the vanishing of the remainder; proved.)} The following are equivalent: (a) $\mathfrak{g}_{C}$ is a Lie algebra; (b) $A_{C} = 0$; (c) on one window, $\Phi(C)$ is a one-body operator (a combination of the $c^{*}_{\alpha}c_{\beta}$); (d) on every window, $\Phi(C) = \sum_{x,u}(K_{C})_{xu}\sum_{l}(2l + 1)c^{*}_{x,l}c_{u,l}$. Conditions (b), (c), (d) are equivalent for every symmetric $C$; the invariance of $C$ is used only for (a). Given the invariance of $C$, the only Jacobi identities that are not automatic are those of two channels with a dual channel and of a channel with two dual channels, and each of them is $A_{C} = 0$:
\[
[[s, u], t^{*}] + [[u, t^{*}], s] + [[t^{*}, s], u] = \sum_{a,b,c,d}t_{a}\,u_{c}\,s_{d}\,A_{C}(a, b, c, d)\,e_{b} .
\]
\item[(ii)] \emph{(The Sugawara coefficients are forced; proved.)} Let $\mathfrak{f} = \mathfrak{f}_{1} \oplus \dots \oplus \mathfrak{f}_{r}$ with the $\mathfrak{f}_{i}$ nonzero, mutually commuting and trace-orthogonal, the channel trace nondegenerate on each, $\sum_{A}[M^{A}, [M_{A}, X]] = \lambda_{i}X$ on $\mathfrak{f}_{i}$ for the trace-dual bases, $2 + \lambda_{i} \ne 0$, and $\mathfrak{f}_{r} = k\,1$ the number generator ($\lambda_{r} = 0$; so the other $\mathfrak{f}_{i}$ are traceless). Let $C_{i} = \sum_{A}M^{A}\otimes M_{A}$ be the Casimir tensor of $\mathfrak{f}_{i}$ and $C_{\kappa} = \sum_{i}\kappa_{i}C_{i}$. If $\mathfrak{g}_{C_{\kappa}}$ is a Lie algebra, its Killing form $B$ satisfies
\[
B(X, Y) = (2 + \lambda_{i})\operatorname{tr}(XY) \ \ (X, Y \in \mathfrak{f}_{i}), \qquad B(s, t^{*}) = 2\,t^{*}K_{C_{\kappa}}s, \qquad B(\mathfrak{f}_{i}, \mathfrak{f}_{j}) = 0 \ \ (i \ne j),
\]
and its invariance gives $K_{C_{\kappa}} = \kappa_{r}1$ and $\kappa_{i}(2 + \lambda_{i}) = 2\kappa_{r}$ for every $i$. Hence every $\kappa$ with $A_{C_{\kappa}} = 0$ is a multiple of the Sugawara vector $\sigma = (1/(2 + \lambda_{i}))_{i}$, and the following are equivalent: (a) $\mathfrak{g}_{C_{\sigma}}$ is a Lie algebra; (b) $\sum_{i}A_{C_{i}}/(2 + \lambda_{i}) = 0$; (c) on one window, $H = \sum_{i}H_{\mathfrak{f}_{i}}$ with $H_{\mathfrak{f}_{i}} = \Phi(C_{i})/(2 + \lambda_{i})$; (d) $H = \sum_{i}H_{\mathfrak{f}_{i}}$ on every window and every vector. When they hold, $\sum_{i}K_{C_{i}}/(2 + \lambda_{i}) = \tfrac12$ (so the central values $2\dim\mathfrak{f}_{i}/(2 + \lambda_{i})$ add up to $n$), $B(s, t^{*}) = t^{*}s$, and the denominator $2 + \lambda_{i}$ of the Sugawara energy of $\mathfrak{f}_{i}$ is the Killing form of $\mathfrak{g}_{C_{\sigma}}$ on $\mathfrak{f}_{i}$ in units of the channel trace. A solution $\kappa \ne 0$ has $\kappa_{r} \ne 0$: the number current cannot be left out of an exact split by traceless ideals.
\item[(iii)] \emph{(The sixteen channels; proved from the stored tensor values, and recomputed.)} Let $\Cl(5,5)$ be generated by five tower planes $e_{j}, f_{j}$ ($Q(e_{j}) = 1$, $Q(f_{j}) = -1$), with $v_{j} = \tfrac12(e_{j} + f_{j})$, $w_{j} = \tfrac12(e_{j} - f_{j})$ (a Witt basis, Proposition \claimref{std-algebra.witt-basis-car}, $v_{j}$ creating), $P = \prod_{j}w_{j}v_{j}$, and let $S_{+} = \Cl^{+}(5,5)P$ and $S_{+}^{*} = P\,\Cl^{+}(5,5)$, with bases $\psi_{S} = v_{S}P$ and $\varphi_{S}$, $\varphi_{S}\psi_{T} = \delta_{ST}P$, over the even subsets $S$ of the five modes. $S_{+}$ is the even half of the five-mode module, the sixteen channels of a light ray of one generation (Theorems \claimref{synthesis.slot-module-light-ray-arrays-are-weyl-components}(ii), \claimref{synthesis.cpt-closure-forces-slot-module-and-chirality}), and the $45$ bivectors of $\Cl(5,5)$, acting by left multiplication, are the $\so(10)$ of all bilinears of the five modes (Theorem \claimref{synthesis.spin10-clause-content-is-the-neutral-singlet-choice}; over $\mathrm{span}\{1, I\}$ the ten Majorana generators of square one are $e_{j}$ and $-If_{j}$). Take $\mathfrak{f} = \Lambda^{2} \oplus k$, the scalar $1$ acting on $S_{+}$ as the number generator. Then $\sigma = (\tfrac16, \tfrac12)$, condition (b) of (ii) is the stored identity $A_{\so(10)} = -3A_{N}$, and the bracket of (ii) is
\[
[\psi, \varphi] = \br{\psi\varphi}_{0} + \tfrac13\br{\psi\varphi}_{2} \qquad (\psi \in S_{+},\ \varphi \in S_{+}^{*}),
\]
the scalar part and one third of the bivector part of the product in $\Cl(5,5)$, acting on $S_{+}$ by left multiplication and on $S_{+}^{*}$ by minus right multiplication. Its Jacobi identity is, for $\psi, \chi \in S_{+}$ and $\varphi \in S_{+}^{*}$,
\[
\bigl(3\br{\psi\varphi}_{0} + \br{\psi\varphi}_{2}\bigr)\chi = \bigl(3\br{\chi\varphi}_{0} + \br{\chi\varphi}_{2}\bigr)\psi .
\]
So the stored identity $H = H_{\so(10)} + H_{N}$, exact on every window, is equivalent to the statement that $\mathfrak{g} = S_{+}^{*} \oplus (k \oplus \Lambda^{2}) \oplus S_{+}$, of dimension $16 + 1 + 45 + 16 = 78$, is a Lie algebra under this bracket. In it the stored denominators are the Killing form: $B = 6\operatorname{tr}_{16}$ on the bivector generators ($6 = 2 + \lambda_{\so(10)}$) and $B(1, 1) = 32 = 2\cdot 16$; and the stored $K = \tfrac{45}{16}$ satisfies $\tfrac{45}{16}\cdot\tfrac16 + \tfrac{1}{16}\cdot\tfrac12 = \tfrac12$ by (ii). The $\uu(1)$ of the algebra is the fermion number of the channels, with the same charge $1$ on all sixteen, $0$ on the currents and $-1$ on the dual channels; hypercharge, $B - L$ and $X = 5(B - L) - 4Y$ lie among the bivectors.
\item[(iv)] \emph{(Its root system; computed.)} With the Cartan subalgebra spanned by $v_{j}w_{j} - \tfrac12$ and $1$, $\mathfrak{g}$ has $72$ roots ($40$ of the bivectors, the $16$ weights of $S_{+}$ and their negatives), all of square $\tfrac{1}{12}$ in the form dual to $B$; a system of positive roots has $6$ simple roots, and their Cartan matrix is symmetric with off-diagonal entries $0, -1$, its graph a tree with one node of degree three and arms of lengths $1, 2, 2$ (the Dynkin diagram $E_{6}$), with determinant $3$. $B$ is nondegenerate.
\item[(v)] \emph{(The stored subalgebras; computed.)} For a subalgebra acting on the sixteen without multiplicity, with multiplet projectors $P_{j}$, allow every invariant symmetric tensor of the subalgebra enlarged by its centraliser torus, $\sum\kappa_{i}C_{i} + \sum_{j \le l}\kappa_{jl}(P_{j}\otimes P_{l} + P_{l}\otimes P_{j})$: the Casimir tensors of its simple ideals and every symmetric tensor on its centraliser torus (so hypercharge, $B - L$ and the number generator enter with arbitrary coefficients). The solutions of $A_{C} = 0$ are: for $\so(10)$ (one projector) the line of (iii); for the Pati-Salam algebra $\su(4) \oplus \su(2)_{L} \oplus \su(2)_{R}$ of Theorem \claimref{standard-model.automorphisms-preserve-slot-pair-split-are} (two projectors) and for $\su(3) \oplus \su(2)_{L} \oplus \su(2)_{R}$ (four projectors), none; for $\su(5)$ (projectors of dimensions $1, 10, 5$) and for the gauge algebra $\su(3) \oplus \su(2) \oplus \uu(1)_{Y}$, whose centraliser torus is spanned by its six multiplet projectors ($23$ unknowns: two Casimir tensors and the $21$ symmetric tensors on the torus), only the tensors $P_{j}\otimes P_{j}$ of the one-dimensional multiplets, where $A$ vanishes because there is one channel. So among these five algebras only $\so(10)$ with the number generator carries the energy of a multiplet of more than one channel with no remainder; for the gauge algebra the necessary condition of (ii) fails by the stored amount, $\tfrac{32}{7} + 2 + 1 + 1 = \tfrac{60}{7} = 16 - \tfrac{52}{7}$ (Theorem \claimref{synthesis.standard-model-currents-of-the-sixteen-channels-levels-and-window-sugawara-split}(iv)). It is not singled out among all algebras containing the gauge algebra: $\gl(16)$ has an exact split (clause (ii) of the first cited theorem), and so has the sum of the $\gl$ of the six gauge multiplets.
\end{enumerate}
\emph{Reading (argued).} The stored exact identity for one generation is the finite-window form of the symmetric-space theorem of Goddard, Nahm and Olive in its complex case: the sixteen channels and their duals are the parts of degree $1$ and $-1$ of an algebra whose degree-zero part is the algebra of the currents that carry the energy, and the cancellation of the quartic term is its Jacobi identity. The algebra is a record of that cancellation. It is not a symmetry of the window: the channel modes anticommute, while $[V, V] = 0$.

## technical
For an invariant symmetric tensor $C$ of current coefficients, the quartic remainder of the stored window lemma is governed by $A_{C}(a,b,c,d) = C_{ac,bd} - C_{ad,bc}$. The same tensor is the only obstruction to the Jacobi identity of the bracket on dual channels, currents and channels in which a channel and a dual channel bracket to the current $D_{C}(s, t^{*})$: so $\Phi(C)$ is a one-body operator on a window exactly when that bracket is a Lie bracket. When the currents split into trace-orthogonal ideals including the number generator, invariance of the Killing form of the resulting algebra fixes the coefficients up to scale: $\kappa_{i}(2 + \lambda_{i})$ is constant and the one-body coefficient is half of it. So an exact split of the energy into Sugawara parts exists exactly when the bracket with coefficients $1/(2 + \lambda_{i})$ is a Lie bracket, the denominators are that algebra's Killing form in units of the channel trace, the central values add up to the number of channels, and the number current is always needed.

For one generation's sixteen channels, realised as the even half $S_{+}$ of the spinor ideal of five tower planes, the currents are the scalars and bivectors of $\Cl(5,5)$ and the bracket of a channel with a dual channel is the scalar part plus one third of the bivector part of their Clifford product. Its Jacobi identity is the stored $A_{\so(10)} = -3A_{N}$, and the resulting algebra of dimension $78$ has Killing form $6\operatorname{tr}_{16}$ on the bivectors and $32$ on the number generator, $72$ roots of one length and the Dynkin diagram $E_{6}$ (computed). Among the stored algebras of the chain with all invariant quadratic tensors of their centraliser tori, Pati-Salam and its left-right subalgebra admit no exact split, and $\su(5)$ and the gauge algebra only on their singlets. The sum of the $\gl$ of the gauge multiplets has one, so the selection of $\so(10)$ is among the algebras of the chain, not among all algebras.

## lay
One generation of matter supplies sixteen fermion channels on a light ray, and it is stored that their energy is exactly a sum of squares of forty-five currents plus the square of the fermion number, with nothing left over, on any finite stretch of the ray. This result says what that exactness is. Take the sixteen channels, their sixteen mirror partners and the forty-six currents as one list of seventy-eight things, and define a product in which a channel and a mirror channel give a current. The energy formula has nothing left over exactly when this product obeys the rule (the Jacobi identity) that makes it a Lie algebra, and the weights in the energy formula are then fixed by that algebra. For the sixteen channels its computed root diagram is that of the exceptional algebra called E6. The same test fails when the forty-five currents are replaced by the smaller sets of currents in the series' chain, including the Standard Model's own. This is a known theorem of the 1980s, proved here in the exact finite form the series uses; the seventy-eight-dimensional algebra is a way of recording a cancellation, not a symmetry of the channels, a new force or a unification.

## one-liner
For invariant current tensors $C$ the window remainder $-\tfrac12Q(A_{C})$ vanishes exactly when $V^{*} \oplus \mathfrak{f} \oplus V$ with $[s, t^{*}] = D_{C}(s, t^{*})$ is a Lie algebra; Killing invariance then forces the Sugawara coefficients $1/(2 + \lambda_{i})$, $K = \tfrac12$ and the number current; for the sixteen channels $[\psi, \varphi] = \br{\psi\varphi}_{0} + \tfrac13\br{\psi\varphi}_{2}$ in $\Cl(5,5)$, the algebra has dimension $78$ and the $E_{6}$ diagram (computed), and Pati-Salam and the gauge algebra fail the test.
