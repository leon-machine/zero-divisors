---
id: synthesis.quadratic-invariants-of-the-frozen-point-field-strength-with-the-frame-metric
kind: claim
version: 1
title: 'Quadratic invariants of the frozen-point field strength with the frame''s metric'
status: proved
region: synthesis
subject: einstein
tags: [frozen-point, tractors, curvature-and-field-equations, forcing-and-uniqueness]
proposed_by:
  kind: ai
  session: 2026-11-30-einstein-routes
ai_involved: 'yes'
credit:
- name: Leon Butler
  role: direction
- name: Claude Fable 5.2
  role: proposal, proof and drafting
  source: run 2026-11-30-einstein-routes
review: draft
about:
- obj.synthesis.gtg-flat-spacetime-gauge-fields
derivations:
- name: main
  uses:
  - synthesis.curvature-only-tractor-actions-are-macdowell-mansouri@3
  - synthesis.macdowell-mansouri-principle-fixes-the-trace-free-part@5
  - synthesis.frozen-point-field-space-is-the-gtg-pair-and-its-omega-equation-is-the-torsion-equation@3
  - dark-energy.frozen-point-makes-stelle-west-vector@7
  - synthesis.field-equation-linear-in-the-curvature-with-a-conserved-source-is-einsteins@1
  - synthesis.source-of-the-gravitational-field-what-the-helicity-two-mode-fixes-and-four-models@1
  proof: proof-main.tex
checked_by:
- kind: proof
  derivation: main
- kind: check
  ref: check.py::check_fifteen_invariant_forms_ten_on_the_lorentz_block_five_on_the_translation_block
- kind: check
  ref: check.py::check_wedge_only_forms_span_three_of_the_fifteen
- kind: check
  ref: check.py::check_restrictions_of_the_ten_lorentz_block_forms_have_rank_four
- kind: check
  ref: check.py::check_torsion_free_curvatures_carry_four_forms_and_the_macdowell_mansouri_one_is_y_plus_ricci
- kind: check
  ref: check.py::check_both_densities_are_weyl_square_ricci_square_and_scalar_square_with_one_sign_changed
- kind: check
  ref: check.py::check_fourth_order_symbol_has_rank_two_with_kernel_the_wedge_only_forms
- kind: check
  ref: check.py::check_first_order_scalar_is_the_trace_against_q_id_minus_k_k
- kind: check
  ref: check.py::check_wedge_only_class_has_frame_equations_affine_in_the_curvature
- kind: check
  ref: check.py::check_fields_with_the_frozen_einstein_equation_are_double_zeros_of_the_fourth_order_forms
lineage:
  motivated_by:
  - synthesis.curvature-only-tractor-actions-are-macdowell-mansouri
  - synthesis.field-space-premise-parallel-frozen-point
  - synthesis.source-of-the-gravitational-field-what-the-helicity-two-mode-fixes-and-four-models
  - synthesis.frozen-point-reduces-the-connection-only-when-infinitely-stiff
  - synthesis.frozen-point-integrand-gives-einstein-only-with-the-symmetric-slot-frozen
  - synthesis.macdowell-mansouri-is-the-frozen-point-reduction-of-five-dimensional-chern-simons
  - synthesis.frozen-point-action-is-bf-transport-broken-by-the-blade-i-wedge-x
extraction:
  open_problem: op.einstein-from-the-field-theory
  note: >-
    Filed against op.einstein-from-the-field-theory, on the question whether the frozen point selects the
    two-derivative term, that is, whether the field space of Premise (FS)
    (synthesis.field-space-premise-parallel-frozen-point) with its gauge group bounds the derivatives of the
    field equation (the clause (Q') of the four-models result). The stored classification
    (synthesis.curvature-only-tractor-actions-are-macdowell-mansouri) lists the densities formed with wedge
    products only, its hypothesis (P). This entry lists the quadratic densities when the metric of the frame
    is allowed on the form indices, reduces them on torsion-free fields, and separates those of fourth order
    by their symbols. Outcome, registered beforehand as the expected one: the frozen point with its gauge
    group does not bound the derivatives; hypothesis (P) with (T) does, and inside it the frame equation is
    affine in the curvature, so it is the clause in variational form. Decisions for the maintainer: (1) this
    entry states its field space (connections preserving the frozen point) in its formal statement and has
    no assumes edge to Premise (FS); whether it should carry one, as the two action results with matter do,
    is the maintainer's; (2) whether hypothesis (P) with (T), applied to the density as well as to the
    connection, should be named in the open problem's record as the form the derivative clause takes on
    this route; it would be a hypothesis, not a postulate, unless decided otherwise; (3) whether a
    reference entry for Baekler, Hehl and Nester (arXiv:1009.5112) should be added to store/references.yaml
    (it is named below without a key). Prior art, not premises. The count of (i) is the known count of
    quadratic invariants of Poincare gauge theory: P. Baekler, F. W. Hehl and J. M. Nester,
    arXiv:1009.5112, list six even and four odd quadratic terms in the rotational curvature and three even
    and two odd in the torsion (the abstract, read on 30 November 2026 through a summarising fetch, says
    only that the parity-violating terms are nearly as many as the parity-conserving ones; the counts are
    from the body, which was not read in full). On torsion-free fields the quadratic part of
    eps(I, V, F, F) is minus a quarter of the Euler density, which is MacDowell and Mansouri's own
    observation that their action is Einstein-Hilbert plus a cosmological term plus the Gauss-Bonnet term
    (from memory), so its symbol vanishes for the standard reason, as does that of the Pontryagin density. Read
    on 30 November 2026 through a summarising fetch of the abstract page, bodies not read: K. S. Stelle and
    P. C. West, 1980 (reference StelleWest1980), whose abstract describes gravity as a gauge theory of the
    de Sitter group broken to the Lorentz group by a Goldstone field, with the vierbein and spin connection
    obtained from the original gauge fields; D. K. Wise, 2010 (arXiv:gr-qc/0611154, reference Wise2010), whose abstract describes the MacDowell-Mansouri formulation through Cartan geometry
    and its form as a broken topological theory; A. R. Gover, P. Somberg and V. Soucek (arXiv:math/0606401),
    whose abstract states that two conformal operator sequences built with the tractor connection are
    complexes exactly when the Bach tensor vanishes. Cited from memory and not read: S. W. MacDowell and
    F. Mansouri, 1977 (reference MacDowellMansouri1977; used only through the stored imported Fact); K. S.
    Stelle, 1978 (reference Stelle1978), for the statement that an action with squares of the curvature
    has fourth-order equations with a massive mode of helicity two and a massive scalar besides the massless
    mode (the publisher's page could not be fetched); the standard statement that the Yang-Mills functional
    of the de Sitter connection is a curvature-squared gravity with propagating torsion when the rotation
    gauge field is varied on its own. That the square of the full curvature of the de Sitter connection,
    with the Hodge dual, is a fourth-order gravity is standard and no novelty is claimed for it; what is
    new to the store is the complete list on the frozen-point field space with exact counts, the identity
    between the two densities in the frozen-point variables (the decomposition of the Euler density), and the placing of the stored hypothesis (P) against the clause (Q').
    Ledger: transport-absent.
---

## formal
Work in $\Cl(2,4)$ with $\nO = \tfrac12(e_{4} + e_{5})$, $\nInf = e_{4} - e_{5}$, $\Lambda \neq 0$, frozen point $I = \nInf + \tfrac{\Lambda}{6}\nO$, canonical tractor $X = \nO$, Stelle-West vector $V = X - \tfrac{3}{\Lambda}I$ and $W = \{I, V\}^{\perp}$, the spacetime vectors, with frame $e_{0}, \dots, e_{3}$ and reciprocal frame $e^{a}$, as in Theorem \claimref{synthesis.curvature-only-tractor-actions-are-macdowell-mansouri}. Let $(\hb, \Omega)$ be a gravitational field on flat spacetime (Definition \claimref{obj.synthesis.gtg-flat-spacetime-gauge-fields}; its field equations are not used) and $A(a) = \Omega(a) + \hb^{-1}(a) \wedge V/Q(V)$ the connection preserving $I$ in the gauge where $V$ is constant; these are all the connections preserving $I$ (Theorem \claimref{synthesis.frozen-point-field-space-is-the-gtg-pair-and-its-omega-equation-is-the-torsion-equation}(ii)). Its field strength, with the inverse frame applied to both arguments, is a linear map $F : \Lambda^{2}W \to \Lambda^{2}(I^{\perp}) = \Lambda^{2}W \oplus W \wedge V$: the \emph{Lorentz block} is $F_{W}(B) = \mathcal{R}(B) - \tfrac{\Lambda}{3}B$, with $\mathcal{R}$ the curvature operator on physical bivectors (Theorem \claimref{synthesis.macdowell-mansouri-principle-fixes-the-trace-free-part}, whose notation $\Ric$, $\mathcal{R}$ for the Ricci map and the scalar is used), and the \emph{translation block} is the torsion wedged with $V/Q(V)$. So $F$ is a point of $U = \Lambda^{2}(I^{\perp}) \otimes \Lambda^{2}W$, of dimension $60 = 36 + 24$, on which the Lorentz algebra $\Lambda^{2}W$, the stabiliser of $I$ and $V$, acts on both factors by the commutator product.

\emph{The class.} A \emph{quadratic density with the frame's metric} is $L_{B} = B(F, F)\,\det(\hb)^{-1}$ with $B$ a symmetric bilinear form on $U$ invariant under that action. It is a local function of $A$, $I$, $V$ and $DV$, invariant under the rotation gauge and covariant under displacements, and it extends uniquely to a density invariant under the connected stabiliser of $I$ acting on $(A, V)$ (proof). The densities of the cited classification, formed with wedge products only (its hypothesis (P), no inverse frame), are the members $B = B_{0} \otimes \varepsilon$: a form $B_{0}$ on the values, with the two pairs of arguments contracted by the alternating symbol, that is, the value of the four-form $B_{0}(F \wedge F)$ on $e_{0} \wedge e_{1} \wedge e_{2} \wedge e_{3}$. For maps $F, G$ of the Lorentz block write
\[
Y(F, G) = \sum_{c < d}\,\bigl\langle F(e_{c} \wedge e_{d})\,G(e^{c} \wedge e^{d})\bigr\rangle_{0}, \qquad M_{w} = M \otimes \varepsilon, \qquad H_{w} = K \otimes \varepsilon ,
\]
with $K(u, v) = \langle uv\rangle_{0}$ and $M(u, v) = \epsilon(I, V, u, v)$ the forms of the cited classification; $Y$ is the Yang-Mills form of the field strength (values paired by the scalar part of the product, arguments by the frame's metric), and $M_{w}(F, F)$ is the frozen-point MacDowell-Mansouri integrand. Put $\Ric[F](b) = \partial_{a} \cdot F(a \wedge b)$, $\mathcal{S}[F] = \partial_{b} \cdot \Ric[F](b)$ and $\Ric^{\circ}[F] = \Ric[F] - \tfrac14\mathcal{S}[F]\,\id$; for $F_{W} = \mathcal{R} - \tfrac{\Lambda}{3}\id$ these are $\Ric - \Lambda\,\id$, $\mathcal{R} - 4\Lambda$ and the trace-free Ricci map $\Ric^{\circ}$.
\begin{enumerate}
\item[(i)] \emph{(The list; proved by exact computation.)} The invariant symmetric bilinear forms on $U$ form a space of dimension $15$: ten on the Lorentz block, five on the translation block, none pairing the two. Under the reflection in a vector of $W$ acting on values and arguments together (the combined parity of the cited classification) nine are even ($6 + 3$) and six odd ($4 + 2$). The invariant linear functionals are two, both on the Lorentz block (the Einstein-Hilbert and Holst terms of the cited classification, clause (vi)). The wedge-only forms $K \otimes \varepsilon$, $H \otimes \varepsilon$, $M \otimes \varepsilon$ span three of the fifteen, and two of the ten on the Lorentz block, where $K$ and $H$ agree. So allowing the frame's metric adds twelve quadratic densities.
\item[(ii)] \emph{(Torsion-free fields; proved by exact computation.)} The maps of the Lorentz block obeying the cyclic identity (the twenty-dimensional space $\mathcal{K}$ of Theorem \claimref{synthesis.field-equation-linear-in-the-curvature-with-a-conserved-source-is-einsteins}(ii)) form an invariant subspace carrying exactly four invariant quadratic forms, the restrictions of the ten: $Y$, $\tr(\Ric^{\circ}[F]\,\Ric^{\circ}[G])$, $\mathcal{S}[F]\,\mathcal{S}[G]$ and $H_{w}$, the first three even and the last odd. On $\mathcal{K}$,
\[
M_{w}(F, G) = Y(F, G) + \tr\bigl(\Ric^{\circ}[F]\,\Ric^{\circ}[G]\bigr) .
\]
With $\mathcal{W}$ the Weyl part of $\mathcal{R}$ (the part with vanishing Ricci map), for every torsion-free field
\[
Y(F_{W}, F_{W}) = Y(\mathcal{W}, \mathcal{W}) - \tfrac12\tr\bigl((\Ric^{\circ})^{2}\bigr) - \tfrac{1}{24}(\mathcal{R} - 4\Lambda)^{2}, \qquad
M_{w}(F_{W}, F_{W}) = Y(\mathcal{W}, \mathcal{W}) + \tfrac12\tr\bigl((\Ric^{\circ})^{2}\bigr) - \tfrac{1}{24}(\mathcal{R} - 4\Lambda)^{2},
\]
and $Y(F_{W}, F_{W}) = Y(\mathcal{R}, \mathcal{R}) + \tfrac{\Lambda}{3}\mathcal{S}[\mathcal{R}] - \tfrac23\Lambda^{2}$ ($\mathcal{S}[\mathcal{R}]$ the scalar of the curvature operator $\mathcal{R}$, written $\mathcal{R}$ where no operator stands beside it), the same expansion holding for $M_{w}$. So the Yang-Mills density and the MacDowell-Mansouri density of the frozen-point connection are the same three squares, of the Weyl part, of the trace-free Ricci map and of $\mathcal{R} - 4\Lambda$, and differ only in the sign of the second: $Y(F_{W}, F_{W}) - M_{w}(F_{W}, F_{W}) = -\tr((\Ric^{\circ})^{2})$, with every term of lower order included. In the Yang-Mills density the terms linear in the curvature and constant come in the fixed ratio of $(\mathcal{R} - 4\Lambda)^{2}$, with the frozen point's constant.
\item[(iii)] \emph{(Fourth-order symbols; proved by exact computation.)} For a symmetric map $h$ of the vectors and a vector $k$ let $\mathcal{R}_{k}[h](B) = \tfrac12\,k \wedge h(k \cdot B)$, the first-order curvature at momentum $k$ in the stored conventions; it lies in $\mathcal{K}$. The \emph{symbol} of a form $B$ on $\mathcal{K}$ is the function $(k, h) \mapsto B(\mathcal{R}_{k}[h], \mathcal{R}_{k}[h])$, quartic in $k$ and quadratic in $h$. The symbol map on the four-dimensional space of (ii) has rank $2$, and its kernel is spanned by the two wedge-only forms $M_{w}$ and $H_{w}$. The symbols of $\tr((\Ric^{\circ})^{2})$ and $\mathcal{S}^{2}$ are independent: on a transverse trace-free $h$ ($h(k) = 0$, $\tr h = 0$) the first is $\tfrac14 Q(k)^{2}\tr(h^{2})$ and the second vanishes; on $h = \id$ they are $\tfrac34 Q(k)^{2}$ and $9\,Q(k)^{2}$. The symbol of $Y$ is minus that of $\tr((\Ric^{\circ})^{2})$. At null $k$ every symbol vanishes on the two free directions of the first-order field.
\item[(iv)] \emph{(Fourth-order equations; proved.)} Let $B$ be an invariant form whose restriction to $\mathcal{K}$ is not in the span of $M_{w}$ and $H_{w}$. Then the frame equation of $\int L_{B}$ on torsion-free fields is not an affine function of the curvature operator: expanded about the identity frame, its part linear in the first-order field contains a differential operator of fourth order whose symbol is twice the symbol of $B$, which is not zero. So the clause (Q$'$) of Theorem \claimref{synthesis.source-of-the-gravitational-field-what-the-helicity-two-mode-fixes-and-four-models} fails for it. Every torsion-free field with $\Ric = \Lambda\,\id$ (Einstein's vacuum equation with the frozen point's constant) is a stationary point of $\int L_{B}$ for each of the four forms of (ii). The first-order scalar is $\mathcal{S}[\mathcal{R}_{k}[h]] = \tr\bigl((Q(k)\,\id - P_{k})\,h\bigr)$ with $P_{k}(a) = (a \cdot k)\,k$; that the first-order equation of the scalar square is the fourth-order term of the stored model with a massive mode is clause (iv) of Theorem \claimref{synthesis.bound-on-derivatives-as-a-low-energy-statement-first-order-family-and-its-logarithms}, where the first-order family is treated.
\item[(v)] \emph{(What removes them; proved.)} Inside the wedge-only class the frame equation on torsion-free fields is affine in the curvature: for $M$ the frame map is affine with linear part of rank $10$ on $\mathcal{K}$, independent of $\Lambda$, and a constant part proportional to $\Lambda$ (it is $2(\mathcal{G}(a) + \Lambda a)$ times the pseudoscalar, Theorem \claimref{synthesis.macdowell-mansouri-principle-fixes-the-trace-free-part}(i)), and $K$ and $H$ contribute nothing on $\mathcal{K}$. So the stored hypothesis (P), no inverse frame, applied to the density with the field strength, $I$, $V$ and the soldering as the only ingredients (the premise (T) of the cited classification, clause (vi)), removes exactly the forms of fourth order among the four of (ii), and what it leaves has a frame equation $\alpha\,\mathcal{G} + \lambda\,\id$. Conversely each such expression is the frame equation of a wedge-only density (Einstein-Hilbert and volume terms). Invariance under the stabiliser of $I$ and the combined parity remove none of the forms of fourth order: $Y$, $\tr((\Ric^{\circ})^{2})$ and $\mathcal{S}^{2}$ are invariant and even.
\end{enumerate}
\emph{Reading (argued).} \emph{The frozen point does not bound the derivatives.} The field space of Premise (FS) (\claimref{synthesis.field-space-premise-parallel-frozen-point}) with its gauge group admits, at quadratic order in the field strength and on torsion-free fields, a two-parameter family of densities of fourth order beside the MacDowell-Mansouri one: in the notation of (ii), $\kappa\,M_{w} + \beta\,\tr((\Ric^{\circ})^{2}) + \gamma\,(\mathcal{R} - 4\Lambda)^{2}$ plus the odd form. Every member has the Einstein fields with the frozen constant among its stationary points and none of the four stored constructions examined here fixes $\beta$ or $\gamma$: the five-dimensional Chern-Simons reduction gives $M_{w}$ only because its parent is formed with wedge products, which is (P) one dimension up (Theorem \claimref{synthesis.macdowell-mansouri-is-the-frozen-point-reduction-of-five-dimensional-chern-simons}); the form as a topological theory with a breaking term quadratic in the auxiliary field gives $Y$ as readily as $M_{w}$ once that term is formed with the frame's metric (Theorem \claimref{synthesis.frozen-point-action-is-bf-transport-broken-by-the-blade-i-wedge-x}); finite stiffness of the frozen point adds the Weyl square (Theorem \claimref{synthesis.frozen-point-reduces-the-connection-only-when-infinitely-stiff}), which by (ii) is $\tfrac12(Y + M_{w})(F_{W}, F_{W}) + \tfrac{1}{24}(\mathcal{R} - 4\Lambda)^{2}$, a point of this family; and the rows of the slot lattice with the trace or the trace-free part of the special-conformal slot varied leave remainders with the square of the scalar and of the Ricci map (Theorem \claimref{synthesis.frozen-point-integrand-gives-einstein-only-with-the-symmetric-slot-frozen}), the same two directions, reached there inside (P) by a further field. \emph{What bounds them.} Hypothesis (P) with (T), which the store uses for the connection in reading (R1) of Premise (FS), bounds the derivatives when it is applied to the density too; by (v) it is then the clause (Q$'$) in variational form on torsion-free fields without matter, so adopting it for the density adopts the clause and saves no premise. It also excludes the series' own transport (the cited inverse-frame-free theorem, clause (iii)), and it is not satisfied by the usual densities of a scalar or a Maxwell field, which use the frame's metric. \emph{What the Yang-Mills density is.} By (ii) it has no term of second order with a free coefficient: about the de Sitter field, where $F_{W} = 0$, its quadratic part is a square of first-order quantities and its operator is of fourth order throughout, while for $M_{w}$ the same square is of second order because the symbol vanishes. That a general member of the family has, besides the massless mode, a massive mode of helicity two and a massive scalar is the standard statement for actions with squares of the curvature (\cite{Stelle1978}, from memory), and at first order about the flat field, with the signs, it is clauses (iii) and (iv) of Theorem \claimref{synthesis.bound-on-derivatives-as-a-low-energy-statement-first-order-family-and-its-logarithms}; here only the symbols are computed. \emph{Prior art.} The count of (i) is the known count of quadratic invariants of Poincar\'e gauge theory (Baekler, Hehl and Nester, arXiv:1009.5112: six even and four odd quadratic terms in the rotational curvature, three even and two odd in the torsion; the body not read here); on torsion-free fields the quadratic part of $M_{w}$ is minus a quarter of the Euler density (the square of the full curvature, minus four times that of the Ricci map, plus that of the scalar), so its symbol vanishes for the standard reason, and the identity of (ii) is the decomposition of the Euler density in the frozen-point variables. \emph{Limits.} Quadratic order in the field strength only; forms of higher degree in $F$, and densities containing derivatives of $F$, are further members that (P) also removes and are not listed. Clauses (ii) to (v) are on torsion-free fields, the setting of the cited field-equation theorem; with $\Omega$ varied on its own the equation of $\Omega$ for $Y$ contains the derivative of the field strength and the torsion propagates (standard, not computed here). The translation block's five forms are counted and not reduced. Nothing here bears on the source clause. Ledger: transport-absent; the frozen point, the canonical tractor and the chart are the series' objects, and no step uses the completion of the algebra.

## technical
The open problem's derivative clause says the field equation contains the curvature and no derivative of it. The store's gravitational action is the MacDowell-Mansouri integrand on the connections that preserve the frozen point, and the stored classification shows that, among densities formed with wedge products only, parity leaves that integrand alone. This result asks what happens without the wedge-only hypothesis, when the metric of the frame may contract the form indices, as it does in a Yang-Mills density.

The field strength of a connection preserving the frozen point, referred to the frame, is a point of a sixty-dimensional space on which the Lorentz algebra acts. Its invariant quadratic forms are counted by exact elimination: fifteen, ten on the Lorentz block and five on the translation block, of which three are the wedge-only ones. On torsion-free fields four survive: the Yang-Mills form, the square of the trace-free Ricci map, the square of the scalar, and the odd wedge-only form. The MacDowell-Mansouri integrand is the Yang-Mills form plus the trace-free Ricci square. In terms of the curvature both are the Weyl square, the trace-free Ricci square and $(\mathcal{R} - 4\Lambda)^{2}/24$, with the Ricci square entering with opposite signs.

Which of the four give fourth-order equations is read from the symbol: the form evaluated on the first-order curvature of a plane wave. The symbol map has rank two and its kernel is exactly the two wedge-only forms. So the trace-free Ricci square and the scalar square are of fourth order, and so is the Yang-Mills form; at the level of symbols the Weyl square, $2\tr((\Ric^{\circ})^{2}) - \tfrac16\mathcal{S}^{2}$, acts on the transverse trace-free modes only and $\mathcal{S}^{2}$ on the trace only. The first-order family these terms belong to is treated in Theorem \claimref{synthesis.bound-on-derivatives-as-a-low-energy-statement-first-order-family-and-its-logarithms}.

Consequences for the route. The frozen point and its gauge group do not exclude these densities, and none of the four stored constructions examined (the five-dimensional Chern-Simons reduction, the BF form, finite stiffness, the slot lattice) fixes their coefficients (argued). The wedge-only hypothesis does exclude them, and inside it the frame equation is the Einstein map plus a constant, so that hypothesis is the derivative clause written for the action. Every member of the family keeps the Einstein fields with the frozen point's constant as stationary points.

Ledger: transport-absent. Curvature-squared gravity on the de Sitter connection is standard; the store gains the list, the identity between the two densities in the frozen-point variables and the placing of hypothesis (P).

## lay
Einstein's equations involve the curvature of the gravitational field but not how the curvature changes from place to place. The series does not derive that restriction; it is one of two clauses still assumed. One hope was that the series' frozen point, the object that fixes the cosmological constant, would also enforce the restriction, because the action the series uses is built from it.

This result tests that hope by listing every action of the simplest kind, quadratic in the field strength, that the frozen point and its symmetries allow. If one is permitted to measure lengths with the gravitational field itself while building the action, as one does for light, there are fifteen such building blocks. On ordinary fields without torsion four remain. Two of them give Einstein's equations or nothing at all. The other two give equations in which the curvature's rate of change appears, the kind of theory with extra, massive gravitational waves.

So the frozen point does not do the job. What does exclude the two unwanted blocks is a rule the series already uses elsewhere: build everything without ever inverting the gravitational field. But applied to the action, that rule turns out to be the missing restriction in other words, so nothing is gained by adopting it. A by-product: the action the series uses and the action a particle physicist would write for the same field differ by exactly one term, the square of the trace-free part of the Ricci curvature, one part of what matter sources.

## one-liner
On connections preserving the frozen point, the invariant quadratic forms of the field strength with the frame's metric allowed number $15$ ($10 + 5$), four on torsion-free curvatures, where $\epsilon(I, V, F, F) = Y(F, F) + \tr((\Ric^{\circ})^{2})$ and the fourth-order symbol map has rank $2$ with kernel the two wedge-only forms; so the frozen point admits fourth-order equations; the stored no-inverse-frame hypothesis removes them, and applied to the density it is the derivative clause in variational form.
