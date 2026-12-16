---
id: synthesis.storey-helicity-modules-are-simple-and-are-the-tube-point-levels-of-the-free-first-order-curvature
kind: claim
version: 1
title: 'Storey helicity modules match tube-point spaces: (SQ) reduced to (H5) and three open items'
status: proved
region: synthesis
subject: quantum-fields
tags: [quantum-gravity, curvature-and-field-equations, conformal-spinors]
proposed_by:
  kind: ai
  session: 2026-12-16-daily
ai_involved: 'yes'
credit:
- name: Leon Butler
  role: idea, direction and review
- name: Claude Fable 5.2
  role: proposal, proof and drafting
  source: run 2026-12-16-daily
review: draft
about:
- obj.synthesis.gtg-flat-spacetime-gauge-fields
derivations:
- name: main
  uses:
  - synthesis.conformal-action-on-the-free-first-order-curvature-and-the-energy-levels-of-a-tube-point@1
  - synthesis.attachment-conformal-energy-is-generated-by-z@5
  - synthesis.free-first-order-gravitational-curvature-is-the-helicity-two-field-with-one-line-per-null-momentum@1
  proof: proof-main.tex
checked_by:
- kind: proof
  derivation: main
- kind: check
  ref: check.py::check_helicity_modules_counts_euler_identity_and_kernel_of_the_lowering_operators
- kind: check
  ref: check.py::check_the_same_test_finds_the_submodules_of_reducible_modules
- kind: check
  ref: check.py::check_dictionary_between_the_bivectors_of_the_completion_and_the_field_generators
- kind: check
  ref: check.py::check_lowest_level_of_each_tube_point_space_against_the_two_kinds_of_rotation
- kind: check
  ref: check.py::check_polynomial_solutions_generation_slice_data_and_the_casimir_values
- kind: check
  ref: check.py::check_invariant_form_is_positive_on_level_two
lineage:
  motivated_by:
  - field-theory.twistor-attachment
  - synthesis.number-bracket-on-the-conformal-spinors-reduced-to-a-positive-star-form
  - synthesis.premise-tt-reduced-to-free-field-states-of-positive-norm-on-the-free-first-order-curvature
  - synthesis.premise-canonical-pair-on-the-two-null-directions
  - synthesis.positive-conformal-energy-gives-positive-null-translations
  - hawking.helicity-lift-joints-itemised
  - field-theory.fock-space-maxwell-modes
  - synthesis.massless-frequency-sign-relative-to-i4-is-not-the-chirality
  - field-theory.orientation-relocated
extraction:
  open_problem: op.gravitational-field-at-null-momentum
  note: >-
    Filed against the open item "a derivation of (TT)" of the problem, on the four hypotheses (H1) to (H4) to
    which clause (vii) of the stored theorem on tube-point levels reduced the one-particle part of hypothesis
    (SQ). Verdict: (H1), (H2) and (H4) are proved for every level, and the identification of the units (H3) is
    proved relative to stated conventions (the stored orientation of the pseudoscalar of the completion among
    them), its lowest-level step by an exact computation. What remains of (SQ) is
    (H5), the existence of states, with three items named in clause (vii) that are not shown (completeness of
    the two spaces among the regular solutions, the ratio of the two constants, the match with the form of
    hypothesis (AF) across momenta). (SQ) is not constructed; neither hypothesis (AF) nor Premise (TT) is
    derived, and neither is a premise here. What the proofs rest on: clause (i) uses the number-valued bracket
    of the stored oscillator model (the commutator of the creation and annihilation elements, which is where
    the imported palatial relation enters the storey) and no Hermitian form; clause (v) uses the Fock form of
    that model, positive by construction on polynomials, and not hypothesis (ST) of the stored result on the
    number bracket (states positive for a star that commutes with the conformal algebra). Premises: the stored theorem on
    tube-point levels (the fifteen generators, the maps C_t, the spaces V_t, the uniqueness of the form on the
    lowest level), the stored theorem on the conformal energy of the attachment (the oscillator model, the
    invariant form on the conformal spinors, the central rotation Z and the orientation of the pseudoscalar),
    and the stored curvature theorem (the equation and the space of free curvatures). The stored results on the
    attachment (version 6), the number bracket (version 1), hypothesis (AF) (version 1), Premise (TT), the chart
    of the completion (version 7), the helicity joints (version 8) and the photon modes (version 5) are
    compared with at the versions read and are not premises. A finding for the maintainer: under the stored
    orientation the storey's charge s is minus the helicity in the field theory's convention (clause (iii));
    this is a matter of naming, with no stored statement contradicted, and is listed as a decision. The
    conditions that the build lists for this result come from the past cones of its three premises (the
    hypotheses under which the stored curvature theorem and the stored conformal energy are filed) and are
    not used by any step of the proof. In particular hawking.joint-j3-s-wave-reduction enters only through
    the pin of the stored theorem on the conformal energy (version 5), whose clauses on the helicity lift it
    serves, and is used by no step here; the Krein-form premise for gauge fields is in the cone through the
    pins of the curvature theorem and of the tube-point theorem and is used by no step here. Ledger:
    transport-convenient. The storey is the conformal spinor space of the completion, which adds to spacetime
    one direction that squares to +1 and one that squares to -1, and the dictionary of clause (iii) is written
    with its bivectors; every statement is also standard representation theory of the conformal algebra (the
    ladder representations), reachable without the transport principle. Literature, from memory and not used
    as a premise: Mack and Todorov 1969 on the irreducibility of the ladder representations of U(2,2); Mack
    1977 on the positive-energy representations of the conformal group; Gross 1964 on the invariant norm of the
    massless fields; Jakobsen and Vergne 1977 on wave operators and representations of the conformal group;
    the pairing of polynomials by differentiation (Fischer 1917). None was read in this session. The stored
    mode functions of the attachment (the kernels in the check of the attachment: the zero-rest-mass equation
    checked for 2s = 1, 2 and values at one real point for 2s = 0 to 4) carry no tube point and no label of sign, so the sign of clause (iii) is decided by
    the type of the lowest level and not through them.
---

## formal
\emph{The storey.} The oscillator model of Theorem \claimref{synthesis.attachment-conformal-energy-is-generated-by-z}(iii) (the storey theorem), in its conventions: $\Cl(2,4)$ with $e_{0}^{2} = \nu^{2} = 1$, $e_{1}^{2} = e_{2}^{2} = e_{3}^{2} = e_{-}^{2} = -1$, $\nInf = \nu + e_{-}$, $\nO = \tfrac12(\nu - e_{-})$, $Z = e_{0}\nu$, $I_{6} = e_{0}e_{1}e_{2}e_{3}\,\nu e_{-}$, which acts on $\CS$ as the unit $+I_{7}$; the invariant form $h$ on $\CS$ with positive plane $T_{+}$ (where $Z = -I_{7}$) and negative plane $T_{-}$ (where $Z = +I_{7}$). $\mathfrak{F}$ is the space of polynomials in four variables $a_{1}^{*}, a_{2}^{*}, b_{1}^{*}, b_{2}^{*}$ with coefficients in $\mathrm{span}\{1, I_{7}\}$; $a_{i}$, $b_{j}$ are the derivatives in $a_{i}^{*}$, $b_{j}^{*}$ (the number-valued bracket $[a_{i}, a_{j}^{*}] = [b_{i}, b_{j}^{*}] = \delta_{ij}$ of the model; the $a_{i}$ are the components along $T_{+}$); $N_{a}$, $N_{b}$ are the two degrees, $E = \tfrac12(N_{a} + N_{b}) + 1$, $s = \tfrac12(N_{a} - N_{b})$, and for a bivector $B$ of $\Cl(2,4)$, $Q(B)$ is the quadratic of that theorem, a homomorphism for the commutator $AB - BA$ with $Q(\tfrac12 Z) = -I_{7}E$. Put $L_{ij} = a_{i}b_{j}$ (lowering) and $R_{ij} = a_{i}^{*}b_{j}^{*}$ (raising), $i, j \in \{1, 2\}$. For $2s \in \mathbb{Z}$, $\mathfrak{F}_{s}$ is the span of the monomials with $N_{a} - N_{b} = 2s$, and its level $n$ the span of those with $\min(N_{a}, N_{b}) = n$. No completion is taken: all spaces are spaces of polynomials.

\emph{The field side.} As in Theorem \claimref{synthesis.conformal-action-on-the-free-first-order-curvature-and-the-energy-levels-of-a-tube-point} (the tube-point theorem): the equation (F) $\nabla W(C) = 0$ of Theorem \claimref{synthesis.free-first-order-gravitational-curvature-is-the-helicity-two-field-with-one-line-per-null-momentum} for fields with values in the space $\shW$ of free curvatures, the pairing $\hp{A}{B}$, $\sigma_{j} = e_{j}e_{0}$, the generators $P_{a}$, $D$, $M_{B}$, $K_{a}$, the polynomial solutions $\mathrm{Pol} = \bigoplus_{n}\mathrm{Pol}_{n}$, the maps $C_{t}$, $t = \pm I_{4}$, the spaces $V_{t} = C_{t}(\mathrm{Pol})$, $H = \tfrac12(P_{e_{0}} - K_{e_{0}})$, the lowering and raising operators $E_{a}^{t}$, $\bar E_{a}^{t}$ and the form $h_{0}$ on $\shW$. $L = \bigoplus_{n}L_{n}$ is the subspace of $\mathrm{Pol}$ generated from the constants by the $K_{a}$.

\emph{The dictionary.} Let $\lambda$ be the real-linear map from the bivectors of $\Cl(2,4)$ to operators on fields with
\[
\lambda(\tfrac12 a\,\nInf) = P_{a}, \qquad \lambda(-a\,\nO) = K_{a}, \qquad \lambda(\tfrac12\nu e_{-}) = D, \qquad \lambda(-\tfrac12 B) = M_{B} \qquad (a \text{ a vector}, B \text{ a bivector of spacetime}),
\]
and put $\omega = e_{1}e_{2}e_{3}e_{-}$.
\begin{enumerate}
\item[(i)] \emph{((H1), for every helicity; proved. The proof uses the number-valued bracket of the model and no Hermitian form.)} (1) Level $n$ of $\mathfrak{F}_{s}$ has dimension $(n + 1)(n + 2|s| + 1)$ and $E = |s| + 1 + n$ on it. (2) $\sum_{i,j}R_{ij}L_{ij} = N_{a}N_{b}$; so a vector of a level $n \ge 1$ annihilated by the four $L_{ij}$ is zero, and the common kernel of the $L_{ij}$ in $\mathfrak{F}_{s}$ is its level $0$. (3) Level $n$ is the span of the products of $n$ raising operators applied to level $0$. (4) Level $0$ is the space of homogeneous polynomials of degree $2|s|$ in $a_{1}^{*}, a_{2}^{*}$ (for $s \ge 0$; in $b_{1}^{*}, b_{2}^{*}$ for $s \le 0$), and it has no proper subspace stable under $a_{1}^{*}a_{2}$ and $a_{2}^{*}a_{1}$ (under $b_{1}^{*}b_{2}$ and $b_{2}^{*}b_{1}$). (5) A real-linear subspace of $\mathfrak{F}_{s}$ stable under the fifteen operators $Q(B)$, $B$ a bivector, is $0$ or $\mathfrak{F}_{s}$. For $s = \pm 2$ the lowest level is five-dimensional at $E = 3$. This is hypothesis (H1) of clause (vii) of the tube-point theorem.
\item[(ii)] \emph{(Uniqueness of a module generated by its lowest level; proved; standard.)} Let $\mathfrak{g} = \mathfrak{g}_{-} \oplus \mathfrak{k} \oplus \mathfrak{g}_{+}$ be a Lie algebra over a field $k$ with $[\mathfrak{k}, \mathfrak{g}_{\pm}] \subseteq \mathfrak{g}_{\pm}$ and $[\mathfrak{g}_{+}, \mathfrak{g}_{-}] \subseteq \mathfrak{k}$, and let $V = \bigoplus_{n \ge 0}V_{n}$, $V' = \bigoplus_{n \ge 0}V'_{n}$ be modules with $\mathfrak{k}V_{n} \subseteq V_{n}$, $\mathfrak{g}_{\pm}V_{n} \subseteq V_{n \pm 1}$ ($V_{-1} = 0$), likewise for $V'$, such that in each (a) level $n$ is spanned by the products of $n$ elements of $\mathfrak{g}_{+}$ applied to level $0$, and (b) a vector of a level $n \ge 1$ annihilated by $\mathfrak{g}_{-}$ is zero. Then every isomorphism $\varphi_{0} : V_{0} \to V'_{0}$ of modules of $\mathfrak{k}$ extends in exactly one way to an isomorphism of modules of $\mathfrak{g}$, and it maps $V_{n}$ onto $V'_{n}$.
\item[(iii)] \emph{(The dictionary, and which module is which space; proved, the identities exact. This is the content of (H3).)} (1) $\lambda$ is a homomorphism for the commutator, $\exp(sP)$ for the bivector $P = \tfrac12 a\nInf$ carries the point $X(x)$ of the stored chart to $X(x + sa)$ as $e^{sP_{a}}$ translates fields by $sa$, $\lambda(\tfrac12 Z) = H$ and $\lambda(e_{j}e_{-}) = P_{e_{j}} + K_{e_{j}}$. (2) $\omega = Z\,I_{6}$, so $\omega = +1$ on $T_{+}$ and $-1$ on $T_{-}$, and $e_{i}e_{j}(1 \mp \omega) = e_{i}e_{j} \pm e_{k}e_{-}$ for $(i, j, k)$ cyclic. Hence the lowest level of $\mathfrak{F}_{s}$ is annihilated by the three $Q(e_{i}e_{j} + e_{k}e_{-})$ when $s > 0$ and by the three $Q(e_{i}e_{j} - e_{k}e_{-})$ when $s < 0$. (3) The lowest level $C_{t}(\shW)$ of $V_{t}$ is annihilated by the three $\lambda(e_{i}e_{j} + e_{k}e_{-})$ for $t = -I_{4}$ and by the three $\lambda(e_{i}e_{j} - e_{k}e_{-})$ for $t = +I_{4}$, and by neither triple otherwise. (4) Consequently there are real-linear bijections
\[
\Phi_{+} : \mathfrak{F}_{2} \to C_{-I_{4}}(L), \qquad \Phi_{-} : \mathfrak{F}_{-2} \to C_{I_{4}}(L), \qquad \Phi_{\pm}\,Q(B) = \lambda(B)\,\Phi_{\pm} \ \text{ for every bivector } B,
\]
each unique up to a nonzero number, carrying level $n$ onto $C_{t}(L_{n})$, with $\Phi_{+}(I_{7}m) = I_{4}\,\Phi_{+}(m)$ and $\Phi_{-}(I_{7}m) = -I_{4}\,\Phi_{-}(m)$; there is no such map from $\mathfrak{F}_{2}$ to $V_{I_{4}}$ or from $\mathfrak{F}_{-2}$ to $V_{-I_{4}}$. The maps $\Phi_{\pm}$ are given by the lemma (ii), not by an explicit formula; no map from the storey's states to the stored mode functions of the attachment is constructed or compared. On both, the unit $-I_{7}$, for which the storey's energy is positive ($Q(\tfrac12 Z) = (-I_{7})E$), goes to $t$: to $+I_{4}$ on $V_{I_{4}}$ and to $-I_{4}$ on $V_{-I_{4}}$, the assignment of clause (v) of the tube-point theorem. \emph{Orientation.} The tube-point theorem names $V_{I_{4}}$ the space of helicity $+2$ in the field theory's convention (positive frequency relative to $I_{4}$; argued there). With that naming, and with the stored orientation $I_{6} = I_{4}\,\nu e_{-}$ acting as $+I_{7}$ on $\CS$, the storey's charge $s = \tfrac12(N_{a} - N_{b})$ is minus the helicity of the field; with the opposite orientation of $I_{6}$ the two planes $T_{\pm}$ exchange their values of $\omega$ and it is plus the helicity. No stored statement fixes this relative sign otherwise: it is the orientation bit that the conventions keep between $I_{4}$ and $I_{6}$ (\claimref{field-theory.orientation-relocated}, clause (3)), and the reversal of the spatial orientation, under which the frequency sign relative to $I_{4}$ changes (\claimref{synthesis.massless-frequency-sign-relative-to-i4-is-not-the-chirality}, clauses (i) and (iv)), exchanges the two assignments (argued: parity is antilinear for $I_{4}$ on the values and reverses $\omega$; not proved here). So the sign is decided here relative to four stated conventions (the naming of $V_{I_{4}}$, the orientation of $I_{6}$, the components along $T_{+}$ annihilating, the dictionary $\lambda$) and not absolutely.
\item[(iv)] \emph{((H2), for every degree; proved.)} (1) By (iii), $L_{n}$ has dimension $(n + 1)(n + 5)$ over $\mathrm{span}\{1, I_{4}\}$ for every $n$. (2) Equation (F) is equivalent to the pair
\[
\partial_{0}W(C) = -\sum_{j}\br{\sigma_{j}\,\partial_{j}W(C)}_{2}, \qquad \sum_{j}\partial_{j}\,\hp{\sigma_{j}}{W(C)} = 0 \qquad \text{for every constant bivector } C ;
\]
a polynomial solution that vanishes on the slice $x^{0} = 0$ is zero, and the restriction of $p \in \mathrm{Pol}_{n}$ to the slice is a homogeneous polynomial of degree $n$ in $x^{1}, x^{2}, x^{3}$ whose matrix $w_{jk} = \hp{\sigma_{j}}{W(\sigma_{k})}$ is symmetric, trace-free and has $\sum_{j}\partial_{j}w_{jk} = 0$. (3) The divergence $w \mapsto (\sum_{j}\partial_{j}w_{jk})_{k}$ maps the symmetric trace-free matrices of homogeneous polynomials of degree $n$ onto the triples of homogeneous polynomials of degree $n - 1$. (4) Hence $\dim\mathrm{Pol}_{n} \le 5\binom{n+2}{2} - 3\binom{n+1}{2} = (n + 1)(n + 5)$, so $\mathrm{Pol}_{n} = L_{n}$ for every $n$: the polynomial solutions are generated from the constants at every degree, $\mathrm{Pol}$ has no proper subspace stable under $I_{4}$ and the fifteen generators, $V_{t} = C_{t}(L)$, and the count $(n + 1)(n + 5)$ of clause (vii) of the curvature theorem (computed there for $n \le 5$) holds for every $n$. This is hypothesis (H2). \emph{An instance of the isomorphism (computed for $n \le 3$).} $\sum_{\mu}Q(e_{\mu})\,K_{e_{\mu}}P_{e_{\mu}} = -2\,n(n + 4)$ on $\mathrm{Pol}_{n}$, as $\sum_{i,j}R_{ij}L_{ij} = n(n + 4)$ on level $n$ of $\mathfrak{F}_{\pm 2}$.
\item[(v)] \emph{((H4), for every level; proved; standard: the unitarity of the ladder representations of $\su(2,2)$, Mack and Todorov 1969, Mack 1977, from memory, not used.)} The Fock form on $\mathfrak{F}$ (the monomials orthogonal, the squared norm of a monomial the product of the factorials of its exponents, sesquilinear for $I_{7}$) is positive definite, and every $Q(B)$ is skew for it. Carried by $\Phi_{\pm}$ to $V_{\mp I_{4}}$ it is a positive definite Hermitian form, sesquilinear for $I_{4}$, for which the fifteen generators are skew. Every Hermitian form on $V_{t}$, sesquilinear for $I_{4}$, for which the fifteen generators are skew is a real multiple of it. So the form of clause (v) of the tube-point theorem with $c > 0$ is positive definite on every level, for $t = I_{4}$ and for $t = -I_{4}$ (computed there on levels $0$ and $1$; here on level $2$: the Gram matrix on the $100$ real generators $K_{\bar a}K_{\bar b}v$, $a \le b$, has signature $(42, 0, 58)$). This is hypothesis (H4).
\item[(vi)] \emph{(Helicity one; proved by the same arguments, with the same instances.)} For bivector fields with $\nabla F = 0$ and the weight $2$ of clause (vi) of the tube-point theorem, (iii) to (v) hold with $\mathfrak{F}_{\pm 1}$, the lowest level of dimension three at $E = 2$, the dimensions $(n + 1)(n + 3)$, the slice data a triple with vanishing divergence, the value $-2\,n(n + 2)$ and the signature $(30, 0, 30)$ on level two: $\mathfrak{F}_{1}$ is $V_{-I_{4}}$ and $\mathfrak{F}_{-1}$ is $V_{I_{4}}$.
\item[(vii)] \emph{(What is left of hypothesis (SQ); a statement about the store on 16 December 2026, with an argued reading.)} Of the four hypotheses to which clause (vii) of the tube-point theorem reduced the one-particle part of (SQ), three are now theorems, (H1) by (i), (H2) by (iv), (H4) by (v), and the fourth, (H3), is statement (iii), proved relative to the stated conventions (its lowest-level step by an exact computation): the two spaces of rational solutions $V_{\mp I_{4}}$ are the storey's modules $\mathfrak{F}_{\pm 2}$, by maps unique up to a number, isometric for the Fock form and the invariant form with one positive constant for each helicity, linear for the units on one and antilinear on the other. Not shown, and named: (a) (H5), that the free part of the first-order gravitational gauge field has states at all, the Fock space over these spaces; nothing here bears on it; (b) that $V_{I_{4}} \oplus V_{-I_{4}}$ exhausts, after completion in the form, the solutions on which the field's states are to live (no completion is taken here); (c) the ratio of the two positive constants, which the conformal algebra leaves free and which the stored theorem on hypothesis (AF) fixes by locality, under (AF); (d) that the form carried from the storey is the form of hypothesis (AF) across momenta (argued in the tube-point theorem, not computed). So hypothesis (SQ) is reduced to (H5), with (b), (c), (d) open; it is not constructed, and neither hypothesis (AF) nor Premise \claimref{synthesis.premise-canonical-pair-on-the-two-null-directions} is derived.
\end{enumerate}

## technical
The stored result on tube-point levels left four hypotheses between the storey's modules of helicity two and the regular rational solutions of the free first-order curvature equation. Three of them are proved here, and the fourth, the correspondence of the units, is proved relative to stated conventions, its lowest-level step by an exact computation. Clauses (i), (ii), (iv) and (v) are standard representation theory of the conformal algebra (the ladder representations), recorded here in the series' algebra.

The storey's module of charge $s$ is a space of polynomials in four variables. The four lowering operators are products of one derivative of each kind and the four raising operators products of one variable of each kind, so Euler's identity gives $\sum R_{ij}L_{ij} = N_{a}N_{b}$: nothing above the lowest level is annihilated by the lowering operators, every level is generated from the lowest, and the lowest level has no proper stable subspace. Hence the module has no proper submodule, for every helicity, with no form used. A short lemma then says that two graded modules with these two properties are isomorphic as soon as their lowest levels are.

The dictionary between the bivectors of $\Cl(2,4)$ and the fifteen field generators is fixed by translations and rotations. The rotations of the four directions $e_{1}, e_{2}, e_{3}, e_{-}$ split into two commuting triples, $e_{i}e_{j} \pm e_{k}e_{-}$, and the pseudoscalar of those four directions is $Z I_{6}$; so one triple vanishes on the positive plane of the invariant form and the other on the negative plane. On the field side one triple annihilates the lowest level of $V_{-I_{4}}$ and the other that of $V_{I_{4}}$, by an exact computation. This matches the storey's charge $+2$ with $V_{-I_{4}}$ and $-2$ with $V_{I_{4}}$, and fixes how the units correspond.

With the isomorphism the dimension of the part of the polynomial solutions generated from the constants is $(n+1)(n+5)$ at every degree. The same number bounds all polynomial solutions from above: a solution is fixed by its restriction to a time slice, the restriction is trace-free symmetric with vanishing divergence, and the divergence is onto. So the constants generate every polynomial solution. The Fock form, carried over, is a positive invariant form on every level, and the invariant form is unique up to a real factor.

What remains of hypothesis (SQ) is the existence of states, (H5), with three named items not shown. Nothing here derives hypothesis (AF) or Premise (TT). Ledger: transport-convenient.

## lay
An earlier result compared two things: the family of spin-two states that the series holds in its conformal storey, and a family of smooth solutions of the wave equation obeyed by the free part of the series' weak gravitational field. The energy levels and the counts matched, and four conditions stood between a match of numbers and a true identification.

This result settles three of the conditions and fixes the fourth relative to stated conventions. The mathematics of the three is standard, the known theory of these families of states; what is recorded is that it holds in the series' own terms. The storey's family cannot be split into smaller families, and the reason is a one-line identity about polynomials. Every polynomial solution of the wave equation can be built from the constant ones, at every size, not only the three sizes checked before. The natural measure of size on the solutions is positive at every level. And the two handednesses of the wave are matched to the two halves of the storey's family in a definite way, which fixes how the complex unit of the field corresponds to the complex unit of the storey on each: the same on one handedness, opposite on the other.

One point of naming came out: with the orientation the series has stored, the storey's label for handedness is the opposite of the field's label. Nothing breaks; whether to record that sign or to change the stored orientation is left as a decision.

What is still not shown is the main thing: that the gravitational wave has quantum states at all. If it does, in the way assumed, its single-quantum states are the storey's family, up to three named points that remain open: completeness, the relative size of the two handednesses, and the match with the assumed form. The result does not derive the premise that such states exist.

## one-liner
In the stored oscillator model each helicity module $\mathfrak{F}_{s}$ of the storey has no proper submodule (Euler's identity $\sum R_{ij}L_{ij} = N_{a}N_{b}$; no form used), a module generated by its lowest level with that property is unique, and under the dictionary fixed by translations $\mathfrak{F}_{\pm 2}$ are the tube-point spaces $V_{\mp I_{4}}$ of the free first-order curvature, with the unit of positive energy $-I_{7}$ going to $\pm I_{4}$ on $V_{\pm I_{4}}$; the polynomial solutions are generated from the constants at every degree and the invariant form is positive on every level, so of the hypotheses (H1) to (H4) three are proved and the units are fixed relative to stated conventions, and hypothesis (SQ) is reduced to (H5), the existence of states, with completeness, the ratio of the two constants and the match with the form of (AF) not shown; (SQ) is not constructed and neither (AF) nor (TT) is derived.
