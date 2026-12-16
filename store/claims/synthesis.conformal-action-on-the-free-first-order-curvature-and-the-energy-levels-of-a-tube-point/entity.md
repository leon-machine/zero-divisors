---
id: synthesis.conformal-action-on-the-free-first-order-curvature-and-the-energy-levels-of-a-tube-point
kind: claim
version: 1
title: 'Tube-point energy levels of the free first-order curvature: (SQ) reduced, not constructed'
status: proved
region: synthesis
subject: quantum-fields
tags: [quantum-gravity, curvature-and-field-equations, conformal-spinors]
proposed_by:
  kind: ai
  session: 2026-12-15-daily
ai_involved: 'yes'
credit:
- name: Leon Butler
  role: idea, direction and review
- name: Claude Fable 5.2
  role: proposal, proof and drafting
  source: run 2026-12-15-daily
review: draft
about:
- obj.synthesis.gtg-flat-spacetime-gauge-fields
derivations:
- name: main
  uses:
  - synthesis.free-first-order-gravitational-curvature-is-the-helicity-two-field-with-one-line-per-null-momentum@1
  - synthesis.reciprocal-on-points-acts-on-free-first-order-fields-exactly-at-zero-mass-whatever-the-type-of-the-symbol@1
  proof: proof-main.tex
checked_by:
- kind: proof
  derivation: main
- kind: check
  ref: check.py::check_special_conformal_generator_is_the_reciprocal_conjugate_of_a_translation
- kind: check
  ref: check.py::check_fifteen_generators_close_into_the_conformal_algebra
- kind: check
  ref: check.py::check_polynomial_solutions_are_a_graded_module_generated_by_the_constants
- kind: check
  ref: check.py::check_no_invariant_form_on_the_polynomial_solutions_for_the_real_algebra
- kind: check
  ref: check.py::check_tube_point_energy_on_the_lowest_level_is_the_weight
- kind: check
  ref: check.py::check_tube_point_energy_on_level_one_is_the_weight_plus_one
- kind: check
  ref: check.py::check_lowering_and_raising_operators_of_the_tube_point_energy
- kind: check
  ref: check.py::check_invariant_form_is_positive_on_the_two_lowest_levels_and_degenerate_on_the_relations
lineage:
  motivated_by:
  - field-theory.twistor-attachment
  - synthesis.attachment-conformal-energy-is-generated-by-z
  - synthesis.tube-points-as-splits-central-rotation-adjoint-boundary-and-de-sitter-horizon-algebra
  - synthesis.number-bracket-on-the-conformal-spinors-reduced-to-a-positive-star-form
  - synthesis.premise-tt-reduced-to-free-field-states-of-positive-norm-on-the-free-first-order-curvature
  - synthesis.premise-canonical-pair-on-the-two-null-directions
  - field-theory.fock-space-maxwell-modes
extraction:
  open_problem: op.gravitational-field-at-null-momentum
  note: >-
    Filed against the open item "a derivation of (TT)" of the problem, on hypothesis (SQ) of the stored result on
    the number bracket (the free part of the first-order gravitational gauge field as a Fock space over the
    storey's modules of helicity two). Verdict: the one-particle part of (SQ) is reduced to (H1) to (H4); (H5),
    the existence of states, is the rest of (SQ) and is untouched; (SQ) is not constructed. What is built is the
    field side: the
    fifteen conformal generators on the stored equation, the two spaces of rational solutions on which the
    conformal energy of a tube point is diagonal with the storey's energies and the stored counts, and the
    invariant form on the two lowest levels. What is not built is named in clause (vii). Ledger: the whole
    result is transport-absent; clause (vii) compares the field-side spaces with the storey of the conformal
    spinors and uses no result of the transport principle. Neither Premise (TT) nor
    hypothesis (AF) is derived, and neither is a premise here. Premises: the stored curvature theorem (the
    equation, the space of free curvatures, the counts) and the stored result on the reciprocal (the map K_2
    carries solutions to solutions). The stored results on the attachment (version 6), on its conformal energy
    (version 5), on tube points (version 1), on the number bracket (version 1), on (AF) (version 1) and on the
    photon modes (version 5) are compared with at the versions read and are not premises. The status proved
    refers to clauses (i) to (iv) and (vi) as labelled; clauses (i) to (vi) are standard representation theory,
    carried out here on the stored equation; in (v) the uniqueness is proved and the positivity is computed on
    two levels; the helicity assignment in (iv), wherever a level names the two spaces by their helicities, and
    clause (vii) are argued. Literature, from
    memory and not used as a premise: the classification of the unitary positive-energy representations of
    the conformal group (Mack 1977), in which the massless fields of helicity s have lowest energy s + 1; the
    Cayley transform of the tube onto a bounded domain. Decisions for the maintainer: whether the irreducibility
    of the storey's helicity modules under the sixteen generators is to be stored (it is the one statement about
    the storey that clause (vii) needs and the attachment does not state); and whether the conventions record
    that on the free fields the frequency sign relative to I_4 separates the helicities, so that the unit of the
    one-particle space is I_4 on one helicity and minus I_4 on the other.
---

## formal
Conventions of Theorem \claimref{synthesis.free-first-order-gravitational-curvature-is-the-helicity-two-field-with-one-line-per-null-momentum} (the curvature theorem): $\Cl(1,3)$ with $(+,-,-,-)$, frame $e_{\mu}$, $I_{4} = e_{0}e_{1}e_{2}e_{3}$, the pairing $\hp{A}{B} = \br{AB}_{0} + \br{AB}_{4}$ of bivectors, the space $\shW$ of free curvatures (symmetric maps of the bivectors that commute with $I_{4}$ and are trace-free over $\mathrm{span}\{1, I_{4}\}$; five dimensions over $\mathrm{span}\{1, I_{4}\}$, with $(I_{4}W)(C) = I_{4}W(C)$), and the equation of its clause (iii) for a field $W$ with values in $\shW$,
\[
\nabla\,W(C) = 0 \qquad \text{for every constant bivector } C . \tag{F}
\]
$K_{2}$ is the map of Theorem \claimref{synthesis.reciprocal-on-points-acts-on-free-first-order-fields-exactly-at-zero-mass-whatever-the-type-of-the-symbol}(iv) (the reciprocal theorem), $(K_{2}W)(x)(C) = x\,W(x^{-1})(xCx)\,x/Q(x)^{5}$. Write $A \times B = \tfrac12(AB - BA)$, and for a bivector $B$ let $\rho(B)$ act on maps of the bivectors by $(\rho(B)W)(C) = B \times W(C) - W(B \times C)$. For a vector $a$ and a bivector $B$ define on smooth fields with values in $\shW$
\[
P_{a} = -a \cdot \nabla, \qquad D = x \cdot \nabla + 3, \qquad M_{B} = -\rho(B) + (B \cdot x) \cdot \nabla, \qquad K_{a} = -Q(x)\,a \cdot \nabla + 2\,(a \cdot x)\,(x \cdot \nabla + 3) - 2\,\rho(x \wedge a) .
\]
$\mathrm{Pol}_{n}$ is the space of solutions of (F) that are homogeneous polynomials of degree $n$ in $x$, and $\mathrm{Pol} = \bigoplus_{n}\mathrm{Pol}_{n}$. Put $\bar a = e_{0}ae_{0}$ and $H = \tfrac12(P_{e_{0}} - K_{e_{0}})$.

\emph{Substitution of a tube point.} For a number $c$ of $\mathrm{span}\{1, I_{4}\}$ and a field $\sum_{\alpha}f_{\alpha}(x)\,W_{\alpha}$ with polynomial or rational $f_{\alpha}$ and constant $W_{\alpha} \in \shW$, $T_{c}$ replaces each $f_{\alpha}(x)$ by $f_{\alpha}(x - c\,e_{0})$, a number of $\mathrm{span}\{1, I_{4}\}$ that multiplies $W_{\alpha}$. For real $c$ it is the translation by $c\,e_{0}$. Only this action on coefficient functions is used. It does not depend on how the field is written, since substitution is a homomorphism of the coefficient functions that is linear over $\mathrm{span}\{1, I_{4}\}$. In the conventions of the store the point $x - c\,e_{0}$ with $c$ not real is a tube point, written with the unit of the odd extension; on the values, which are maps of even elements, that unit acts as $\pm I_{4}$, and $I_{4}$ is the unit of every statement below. For $t = \pm I_{4}$ and $p \in \mathrm{Pol}$ define
\[
C_{t}\,p = T_{t}\,K_{2}\,T_{-t/2}\,p , \qquad V_{t} = C_{t}(\mathrm{Pol}) .
\]
\begin{enumerate}
\item[(i)] \emph{(The fifteen generators; proved; standard: the conformal covariance of the free massless field of helicity two, with weight $3$.)} Off the null cone of the origin $K_{a} = K_{2}P_{a}K_{2}$. Each of $P_{a}$, $M_{B}$, $D$, $K_{a}$ commutes with $I_{4}$ and maps solutions of (F) with values in $\shW$ on an open set to such solutions on the same set. They satisfy
\[
[D, P_{a}] = -P_{a}, \quad [D, K_{a}] = K_{a}, \quad [K_{a}, P_{b}] = 2\,(a \cdot b)\,D - 2\,M_{a \wedge b}, \quad [P_{a}, P_{b}] = [K_{a}, K_{b}] = 0, \quad [P_{b}, M_{B}] = P_{B \cdot b} ,
\]
and $M_{B}$ is the generator of the rotor action $(R \cdot W)(x)(C) = R\,W(\rev{R}xR)(\rev{R}CR)\,\rev{R}$, under which $P_{a}$ and $K_{a}$ turn as the vector $a$ and $D$ is fixed. They preserve polynomial fields: $P_{a}$ lowers the degree by one, $K_{a}$ raises it by one, $M_{B}$ keeps it, and $D = n + 3$ on degree $n$. So $\mathrm{Pol}$ is a graded module of the conformal algebra of flat spacetime, with the dilation weight $3$.
\item[(ii)] \emph{(No invariant form on the polynomial solutions; proved.)} A real-bilinear form $\beta$ on $\mathrm{Pol}$ with $\beta(Dp, q) + \beta(p, Dq) = 0$ is zero. So $\mathrm{Pol}$, as a module of the real conformal algebra of (i), carries no nonzero invariant form of any kind (symmetric, antisymmetric, or Hermitian for the unit $I_{4}$ or $-I_{4}$): with the real algebra acting, the polynomial solutions are not a module with a positive form, whatever the multiplicities.
\item[(iii)] \emph{(The polynomial solutions from the constants; proved, with the generation computed for $n \le 2$.)} A nonzero subspace of $\mathrm{Pol}$ stable under $I_{4}$ and the fifteen generators contains $\mathrm{Pol}_{0} = \shW$. So the subspace $L$ generated from the constants by the $K_{a}$ is the smallest such subspace and has no proper one. For $n = 0, 1$ the fields $K_{a}p$, $p \in \mathrm{Pol}_{n}$, span $\mathrm{Pol}_{n+1}$, so $L_{n} = \mathrm{Pol}_{n}$ for $n \le 2$ (computed; real dimensions $10, 24, 42$, the stored counts $(n+1)(n+5)$ over $\mathrm{span}\{1, I_{4}\}$).
\item[(iv)] \emph{(The energy of a tube point; proved, with exact instances on levels $0$ and $1$.)} Let $t = \pm I_{4}$. (1) For $p \in \mathrm{Pol}$, $C_{t}p$ is a field with rational coefficients and values in $\shW$ whose denominators are powers of $Q(x - t\,e_{0}) = Q(x) - 1 - 2t\,(x \cdot e_{0})$, which has no zero at a real $x$; it solves (F) on the whole of spacetime. On a constant, $C_{t}W_{0}$ is the stored kernel $x\,W_{0}(xCx)\,x/Q(x)^{5}$ with $x - t\,e_{0}$ substituted for $x$. (2) $C_{t}$ is real-linear, injective and antilinear for the unit, $C_{t}(I_{4}p) = -I_{4}\,C_{t}p$. (3) $C_{t}\,D = -t\,H\,C_{t}$, so
\[
H\,C_{t}p = t\,(n + 3)\,C_{t}p \qquad (p \in \mathrm{Pol}_{n}) .
\]
(4) $C_{t}P_{a} = E_{a}^{t}\,C_{t}$ and $C_{t}K_{\bar a} = \tfrac14\,\bar E_{a}^{t}\,C_{t}$ with
\[
E_{a}^{t} = X_{a} + t\,Y_{a}, \qquad \bar E_{a}^{t} = X_{a} - t\,Y_{a}, \qquad X_{a} = K_{a} + P_{\bar a}, \qquad Y_{a} = 2\,M_{a \wedge e_{0}} - 2\,(a \cdot e_{0})\,D ,
\]
so $E_{a}^{t}$ annihilates $C_{t}(\mathrm{Pol}_{0})$, $[H, E_{a}^{t}] = -t\,E_{a}^{t}$ and $[H, \bar E_{a}^{t}] = t\,\bar E_{a}^{t}$. (5) $V_{t}$ is stable under the fifteen real generators and under $I_{4}$; on it $H$ is diagonal over $\mathrm{span}\{1, I_{4}\}$ with eigenvalues $t\,(3 + n)$, $n = 0, 1, 2, \dots$, the eigenspace being $C_{t}(\mathrm{Pol}_{n})$, of dimension $(n+1)(n+5)$ over $\mathrm{span}\{1, I_{4}\}$ wherever $\mathrm{Pol}_{n}$ has that dimension (the curvature theorem, clause (vii): computed for $n \le 5$, argued for all $n$; recomputed here for $n \le 2$); and $V_{I_{4}} \cap V_{-I_{4}} = 0$. (6) $C_{t}$ is not the action of an element of the real conformal group: it carries the dilation to $-t$ times the generator $H$, which is not in the real span of the fifteen generators. \emph{Helicity (argued).} $C_{I_{4}}p$ continues to $x - I_{4}y$ for every $y$ with $e_{0} + y$ future timelike, as the waves $e^{-I_{4}k \cdot x}w_{k}$ with $k$ future-pointing do, and those have helicity $+2$ in the stored convention (the curvature theorem, clause (vi)); so $V_{I_{4}}$ is the space of helicity $+2$ and $V_{-I_{4}}$ that of helicity $-2$.
\item[(v)] \emph{(The invariant form and its sign; uniqueness proved on levels $0$ and $1$, positivity computed there.)} Let $\ip{\cdot}{\cdot}$ be a Hermitian form on $V_{t}$, sesquilinear for the unit $I_{4}$, for which the fifteen real generators are skew. Then $(E_{a}^{t})^{*} = -\bar E_{a}^{t}$, the levels are orthogonal, and with $\sigma_{j} = e_{j}e_{0}$ and $h_{0}(V, W) = \sum_{i,j}\overline{\hp{\sigma_{i}}{V(\sigma_{j})}}\,\hp{\sigma_{i}}{W(\sigma_{j})}$ on $\shW$ there is one real number $c$ with
\[
\ip{C_{t}v}{C_{t}w} = c\,\overline{h_{0}(v, w)}, \qquad \ip{C_{t}K_{\bar a}v}{C_{t}K_{\bar b}w} = -\tfrac14\,\ip{C_{t}v}{C_{t}P_{a}K_{\bar b}w} \qquad (v, w \in \shW) .
\]
For $c = 1$ the real part of the form on the forty real generators $(a, v)$ of level one has signature $(24, 0, 16)$, its null space being exactly the relations among the $K_{\bar a}v$: the form is positive definite on levels $0$ and $1$ for $c > 0$ and negative definite for $c < 0$, for $t = I_{4}$ and for $t = -I_{4}$ alike. So invariance leaves one real constant for each helicity and does not fix its sign. With $c > 0$ on both and the one unit $I_{4}$, the self-adjoint operator $-I_{4}H$ is $3 + n$ on $V_{I_{4}}$ and $-(3 + n)$ on $V_{-I_{4}}$: a positive form and a positive energy hold together for both helicities only with the unit $+I_{4}$ on helicity $+2$ and $-I_{4}$ on helicity $-2$, that is with the unit $H/|H|$. This is the assignment of the stored photon modes (Proposition \claimref{field-theory.fock-space-maxwell-modes}(4): helicity $+1$ annihilated, helicity $-1$ created) and of clause (v) of Theorem \claimref{synthesis.premise-tt-reduced-to-free-field-states-of-positive-norm-on-the-free-first-order-curvature}.
\item[(vi)] \emph{(Helicity one; proved, same instances.)} For bivector fields with $\nabla F = 0$, with $D = x \cdot \nabla + 2$, $\rho(B)F = B \times F$, $K_{a} = -Q(x)\,a \cdot \nabla + 2(a \cdot x)(x \cdot \nabla + 2) - 2\rho(x \wedge a)$ and the map $K_{1}$ of the reciprocal theorem, clauses (i) to (v) hold with $3$ replaced by $2$, the exponent $5$ by $3$, the dimensions by $(n+1)(n+3)$ (real $6, 16, 30$ for $n \le 2$) and the signature by $(16, 0, 8)$. The sign structure is that of the stored photon modes; nothing here contradicts them.
\item[(vii)] \emph{(Verdict on (SQ): its one-particle part reduced to (H1) to (H4), its Fock part (H5) untouched, nothing constructed; a statement about the store on 15 December 2026, with an argued reading.)} Hypothesis (SQ) of Theorem \claimref{synthesis.number-bracket-on-the-conformal-spinors-reduced-to-a-positive-star-form} asks that the free part of the first-order gravitational gauge field be a Fock space over the storey's two modules of helicity two. The polynomial solutions with the real conformal algebra are not those modules, by (ii). The spaces $V_{I_{4}}$ and $V_{-I_{4}}$ of (iv) have the storey's energies $|s| + 1 + n = 3 + n$ and, for $n \le 5$, its multiplicities (Theorem \claimref{synthesis.attachment-conformal-energy-is-generated-by-z}(iii)), with lowest level the five-dimensional space $\shW$ annihilated by the lowering operators. They are identified with the storey's modules, as modules of the complexified conformal algebra, by the uniqueness of a module generated by its lowest level with no proper submodule, under these hypotheses, none of which is a stored result: (H1) each of the storey's two modules of helicity two has no proper submodule under the sixteen generators and its lowest level is the five-dimensional space at energy $3$ (the energies and multiplicities are stored, the absence of a submodule is not); (H2) $\mathrm{Pol}_{n}$ is generated from the constants for every $n$ (computed for $n \le 2$); (H3) the identification of the units, which by (v) cannot be one identification of $I_{4}$ with right multiplication by $I_{6}$ on both helicities: the storey's energy is $-I_{7}E$ on both modules, the field's is $+I_{4}(3+n)$ on one helicity and $-I_{4}(3+n)$ on the other, so the map is linear on one helicity and antilinear on the other; (H4) positivity of the invariant form on every level (computed on levels $0$ and $1$; for all levels it is the standard unitarity of the massless representations, cited from memory and not imported). Apart from these four stands (H5): that the free part of the gravitational field has states at all, the Fock space over these one-particle spaces. (H5) is the rest of (SQ); no construction on fields supplies it, and nothing here bears on it. Under (H1) to (H4) the positive form of the storey carried to $V_{\pm I_{4}}$ is the form of (v) with $c > 0$; that it is the form of hypothesis (AF) (one constant for the whole field across momenta, clause (iv) of the theorem on (AF)) is argued and not computed here. So the one-particle part of (SQ) is reduced to (H1) to (H4), and (H5), the rest of (SQ), is untouched; (SQ) is not constructed; Premise \claimref{synthesis.premise-canonical-pair-on-the-two-null-directions} and hypothesis (AF) are not derived.
\end{enumerate}

## technical
The fifteen generators of the conformal algebra act on the stored free equation $\nabla W(C) = 0$ as first-order differential operators with polynomial coefficients: translations, the rotor generators with the spin term $\rho$, the dilation with weight $3$ and the special conformal maps $K_{a} = K_{2}P_{a}K_{2}$, whose closed form follows from a first-order expansion of the stored reciprocal map. They preserve the polynomial solutions, graded by degree. On degree $n$ the dilation is the real number $n + 3$, so no invariant form of any kind exists on the polynomial solutions for the real algebra.

The compact generator $H = \tfrac12(P_{e_{0}} - K_{e_{0}})$ is diagonal on a different space. Substituting the tube point $x \mp I_{4}e_{0}$ into the coefficient functions is defined on polynomials and commutes with the equation, because left multiplication by a vector conjugates the numbers of $\mathrm{span}\{1, I_{4}\}$. The map $C_{t} = T_{t}K_{2}T_{-t/2}$, $t = \pm I_{4}$, carries polynomial solutions to rational solutions regular on the whole of spacetime and carries the dilation to $-tH$. So $H = t(n+3)$ on $C_{t}(\mathrm{Pol}_{n})$: the energies $3 + n$ of the storey's helicity-two modules with the stored counts $(n+1)(n+5)$, once for each sign of $t$, which are the two helicities (argued). The map is antilinear and is not an element of the real conformal group; it plays the part of the Cayley transform.

An invariant Hermitian form on each of the two spaces is fixed up to one real constant on the two lowest levels and is definite there (Gram matrix of signature $(24, 0, 16)$ on the forty generators of level one, null on the relations). With one unit $I_{4}$ and positive forms, the energy is positive on $V_{I_{4}}$ and negative on $V_{-I_{4}}$, the spaces of helicity $+2$ and $-2$ (argued); positive energy on both needs the unit $-I_{4}$ on $V_{-I_{4}}$, as for the stored photon. The same holds at helicity one with weight $2$.

Not shown: that the storey's helicity modules have no proper submodule; generation and positivity beyond the levels computed; that the two spaces exhaust the regular solutions on which $H$ is diagonal; anything about states. The one-particle part of hypothesis (SQ) is reduced to (H1) to (H4); (H5), the existence of states, is the rest of (SQ) and is untouched. (SQ) is not constructed.

Ledger: the whole result is transport-absent. Clauses (i) to (vi) are the representation theory of the conformal algebra on a massless field of helicity two, carried out in the spacetime algebra on the stored equation; they use the reciprocal on points and a tube point but no element of the completion. Clause (vii) is also transport-absent: it compares the field-side spaces with the storey of the conformal spinors and uses no result of the transport principle.

## lay
An earlier result showed that the free part of the series' weak gravitational field obeys a wave equation like light's, and counted its simplest solutions, the polynomial ones. The counts matched a family of states that the series holds for spin two. The question here is whether the two are the same object, which would be a step towards giving the gravitational wave quantum states by the series' own means.

The answer has two halves. First, the polynomial solutions themselves are not that family: the symmetry that rescales space acts on them by plain growth factors, and a family of quantum states cannot behave that way. Second, there is a precise way to turn each polynomial solution into a different solution, one that is smooth everywhere and falls off at large distance, by shifting the position by an imaginary amount in time and inverting. On these new solutions a certain rotation-like symmetry has exactly the energy levels and the counts of the spin-two family, once for each of the two handednesses of the wave.

The match comes with four conditions that are not yet met. One concerns the series' own family (that it cannot be split into smaller pieces). One is that every polynomial solution can be built up from the constant ones, which is checked for the first three sizes only. One concerns the complex unit: the two handednesses need opposite units, as they already do for light in the series. One is that the natural measure of size on these solutions is positive at every level, which is checked on the two lowest. These four conditions concern the single-quantum states only. The other half of the question, whether the gravitational wave has quantum states at all, is not touched: the result shows only that if it does, in the way assumed, the single-quantum states are these. So the single-quantum half is narrowed to four conditions and the rest is left as it was.

## one-liner
The fifteen conformal generators act on the stored free first-order curvature equation with dilation weight $3$ and no invariant form on polynomial solutions; the antilinear maps $C_{\pm I_{4}} = T_{\pm I_{4}}K_{2}T_{\mp I_{4}/2}$ carry polynomial solutions of degree $n$ to regular rational solutions on which $H = \tfrac12(P_{e_{0}} - K_{e_{0}})$ is $\pm I_{4}(3+n)$ with the stored counts $(n+1)(n+5)$, the two helicities (argued); the invariant form is definite on the two lowest levels with one free real constant for each sign, and positive energy for both needs the unit $-I_{4}$ on the space of the sign $-I_{4}$, of helicity $-2$ (argued); the one-particle part of hypothesis (SQ) is reduced to four named hypotheses (no proper submodule of the storey's modules, generation, the units, positivity on all levels) and its Fock part, the existence of states, is left as it was; (SQ) is not constructed, and neither (TT) nor (AF) is derived.
