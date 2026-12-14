---
id: synthesis.fields-that-can-mix-with-the-first-order-gravitational-field-and-the-null-pole
kind: claim
version: 1
title: 'Which fields can mix with the first-order gravitational field, and the null pole'
status: proved
region: synthesis
subject: einstein
tags: [curvature-and-field-equations, gauge-fields, null-directions]
proposed_by:
  kind: ai
  session: 2026-12-09-three-gaps
ai_involved: 'yes'
credit:
- name: Leon Butler
  role: direction (the request to derive that the pair of gauge fields is the only gravitational variable, or to find the weakest principle that gives it)
- name: Claude Fable 5.2
  role: proposal, proof and drafting
  source: run 2026-12-09-three-gaps
review: draft
about:
- obj.synthesis.gtg-flat-spacetime-gauge-fields
derivations:
- name: main
  uses:
  - synthesis.first-order-gravitational-field-has-two-free-directions-at-null-momentum-and-four-constraints@2
  - synthesis.first-order-field-with-one-scalar-mixing-in-two-frames@1
  - synthesis.source-of-the-gravitational-field-what-the-helicity-two-mode-fixes-and-four-models@1
  - synthesis.rung-field-d-term-action-and-tree-masses-on-the-lift-locus@6
  - synthesis.linear-rung-field-has-a-neutral-normal-pair-in-the-scalon-sum@5
  proof: proof-main.tex
checked_by:
- kind: proof
  derivation: main
- kind: check
  ref: check.py::check_two_rotation_gauge_fields_differ_by_a_covariant_field
- kind: check
  ref: check.py::check_vectors_bivectors_connections_and_spinors_do_not_mix_within_two_derivatives
- kind: check
  ref: check.py::check_second_symmetric_map_mixes_through_a_plane_of_operators
- kind: check
  ref: check.py::check_several_scalars_system_change_of_frame_and_kernel_at_null_momentum
- kind: check
  ref: check.py::check_exchange_and_its_residue_at_null_momentum
- kind: check
  ref: check.py::check_symmetry_directions_do_not_mix_and_the_criterion_on_two_doublets
lineage:
  motivated_by:
  - synthesis.first-order-field-with-one-scalar-mixing-in-two-frames
  - synthesis.source-of-the-gravitational-field-what-the-helicity-two-mode-fixes-and-four-models
  - synthesis.premise-canonical-pair-on-the-two-null-directions
extraction:
  open_problem: op.einstein-from-the-field-theory
  note: >-
    Filed against op.einstein-from-the-field-theory, on its attack item of 30 November 2026 (second run):
    derive that the pair of gauge fields is the only gravitational variable, equivalently that conserved
    sources exchange no state at null momentum besides the two free directions of Premise (TT), or fix the
    frame by a premise on the curvature coupling of the matter's scalars. The result does not derive the
    clause from a principle of the series. It does three things. First, it gives the gauge principle its
    exact reach (clause (i)): a second field with the law of a rotation or position gauge field is the
    pair together with a covariant field, so the gauge principle classifies a further gravitational
    variable as a covariant field and does not forbid one. Second, it classifies which covariant fields
    can mix with the first-order field under one quadratic form, displacement invariance and at most two
    derivatives (clauses (ii), (iii)): scalars and a second symmetric map, and among the listed maps no
    vector, bivector, connection difference or spinor. Third, for any number of scalars it gives the
    exact criterion for a third state at null momentum between conserved sources (clauses (iv), (v)):
    the mixing vector has a component along a scalar direction without a mass; and it shows that the
    directions of a symmetry never carry the mixing (clause (vi)). For the stored content this turns the
    clause, at first order, into a statement about two stored data, the invariant curvature coupling of
    the rung field and its mass matrix (the Reading's paragraph on the stored content, argued), and no premise on the value of the
    curvature coupling is needed when every non-symmetry direction carrying the mixing has a mass. Kill
    conditions registered before computing and their outcome: that a field of the stored content other
    than a scalar mixes with the first-order field (did not fire on the lists of clause (ii)); that a
    symmetry direction carries a mixing for an invariant coupling (did not fire: clause (vi)); that the
    stored rung field has a direction without a mass along which the mixing does not vanish (not decided
    here: the stored linear-field result has the normal pair without a mass in the pure D-term case, and
    whether an invariant coupling has a gradient along it is the criterion of clause (v); a model of that
    kind is the result
    synthesis.curvature-couplings-of-the-linear-rung-field-and-the-normal-pair-mixed-with-the-first-order-field,
    filed the same day, which is the instance of clauses (iv) and (v) with unit kinetic matrix and diagonal
    masses on the rung field: its coefficient at null momentum, c0^2/(f0 + 6 c0^2) in its notation, is rho
    here, and both are -1/6 of the beta of the stored model A; no edge is declared and it is not a premise); that the
    principle excluding fields outside the stored content is the clause restated (fired: "the fields are
    the stored ones" is the clause for those fields, and hypothesis (L) is the first-order form of the
    bound on derivatives); that the stored models B and D are untouched by any reading of "the pair is the
    only variable" (fired: clause (vii), numbered (viii) when filed). Revised in review: the last sentence of that clause (model C has no state at null momentum and is excluded by (L) or by the content, not by the pole reading; the gauge-law reading excludes none of the four), hypothesis (Ms) defined and named, the scope of the lists stated at every level, the point of the instance in clause (vi) named and the stored family point added, and the step with z the identity in the paragraph on the stored content. By the maintainer's decision of 9 December 2026 that paragraph, filed as an argued clause (vii) of the formal list, was moved into the Reading, so that every clause of the list is proved (clauses (ii) and (iii) for the listed maps); the clause on the four stored models is now (vii). What is proved: clauses (i), (iv) to (vi) and (vii) as stated;
    clauses (ii) and (iii) for the listed maps. What is argued: that the lists of clauses (ii) and (iii)
    are complete (the first fundamental theorem of invariant theory for the orthogonal group, cited from
    memory and not read: every invariant multilinear function of vectors is a polynomial in their products
    and determinants, which gives the lists by counting slots); the identification, in the Reading's paragraph on the stored content, of the
    stored tree masses with the matrix of the first-order system and of the stored content with the kinds
    of field in clause (ii); the identification of the mixing vector with the gradient of the curvature
    coupling (the standard action, from memory, as in the stored two-frame result). Scope: first order
    about the flat field and constant scalar values; mixings of degree at most two in the momentum
    (a field strength squared for the rotation gauge field gives mixings of degree three, outside (L));
    conserved sources that enter through the stored response; nothing beyond first order. Decisions for
    the maintainer: (1) whether the open-problem record restates the clause, at first order, as the
    criterion of clause (v) on the rung field's data (the gradient of the curvature coupling lies in the
    range of the mass matrix), which replaces "a premise on the value of the curvature coupling" by a
    weaker condition; (2) whether invariance of the curvature coupling under the slot mixing, hypothesis
    (Inv), is to be recorded with the open datum (the stored results treat the coupling as one number
    times the norm; the invariant quadratics are four); (3) whether the stored two-frame result is to
    cite clause (iv) here for several scalars; (4) whether the first fundamental theorem is to be imported
    so that the lists of (ii) and (iii) become complete by a stored Fact; (5) that "the pair is the only
    gravitational variable" does not exclude the stored models B and D on any reading, so the record's
    sentence that every route needs that one clause should not be read as saying the clause suffices.
    Prior art, not premises, all from memory and not read: C. Brans and R. H. Dicke, 1961, and R. H.
    Dicke, 1962, for a scalar beside the field and the change of units; the Goldstone theorem (J.
    Goldstone, A. Salam and S. Weinberg, 1962) for the flat directions of a symmetry; H. Weyl, The
    Classical Groups, 1939, for the first fundamental theorem; the spectra of gauge theories of the
    Poincare group with quadratic field strengths (E. Sezgin and P. van Nieuwenhuizen, 1980) for states
    of the rotation gauge field outside hypothesis (L). No novelty is claimed for any clause; what is new
    to the store is the classification in the series' variables, the criterion for several scalars with
    its residue, and the placing of the stored content and the four stored models against it. Ledger:
    transport-absent.
---

## formal
Units $\hbar = c = 1$ and $8\pi G = 1$; $\Cl(1,3)$ with frame $e_{0}, \dots, e_{3}$, $Q(e_{0}) = 1$, $Q(e_{j}) = -1$, pseudoscalar $I_{4}$; a gravitational field $(\hb, \Omega)$ on flat spacetime (Definition \claimref{obj.synthesis.gtg-flat-spacetime-gauge-fields}), at first order in clauses (ii) to (vii), in the conventions of Theorem \claimref{synthesis.first-order-gravitational-field-has-two-free-directions-at-null-momentum-and-four-constraints} and of Theorem \claimref{synthesis.first-order-field-with-one-scalar-mixing-in-two-frames} (the two-frame theorem): a symmetric linear map $h$ of the vectors, $\ip{h_{1}}{h_{2}} = \sum_{a} h_{1}(e_{a}) \cdot h_{2}(e^{a})$, the stored first-order curvature at a momentum $p$ with scalar $\mathcal{R}_{p}[h]$ and Einstein map $\mathcal{G}_{p}[h]$, the displacements $\Delta_{p}[\xi](a) = (a \cdot p)\,\xi + (a \cdot \xi)\,p$, $P_{x}(a) = (a \cdot x)\,x$, $C_{p} = Q(p)\,\id - P_{p}$; a conserved source at $p$ is a symmetric map $T$ with $T(p) = 0$; $B(T_{1}, T_{2}) = \ip{T_{1}}{T_{2}} - \tfrac12\tr T_{1}\tr T_{2}$; at a nonzero null $k$, with unit spacelike $m_{1}, m_{2}$ orthogonal to $k$ and to each other, $N_{k}$ is the span of $\epsilon_{+} = P_{m_{1}} - P_{m_{2}}$ and $\epsilon_{\times}(a) = (a \cdot m_{1})m_{2} + (a \cdot m_{2})m_{1}$, the two free directions.

\emph{Hypotheses, none a premise of the store.} Beside $h$ there are further fields $X$ with sources. (S) \emph{One form}: the first-order equations are $M_{p}(h, X) = (T, j)$ for a linear map $M_{p}$ that is symmetric for a pairing whose part on $h$ is $\ip{h_{1}}{h_{2}}$. (D) $M_{p}$ vanishes on $(\Delta_{p}[\xi], 0)$ for every $\xi$. (L) The blocks of $M_{p}$ are covariant under the rotors and of degree at most two in $p$; the block from $h$ to maps is $f_{0}\,\mathcal{G}_{p}$ with a number $f_{0} \neq 0$ (assumed, as in the two-frame theorem). A \emph{mixing} of $X$ is the block $L_{p}$ of $M_{p}$ from $X$ to symmetric maps; by (S) and (D) its values are conserved, $L_{p}[X](p) = 0$ at every $p$. For scalars: $\chi \in \R^{n}$ with the pairing $2\,\chi_{1} \cdot \chi_{2}$, and (N) $\zeta_{00}$ below is invertible. For the rung field in the Reading's paragraph on the stored content: (Inv) the mixing vector $c$ is a multiple of the gradient at the vacuum of a function invariant under the slot mixing; (Ms) every direction of the rung field outside the gauge orbit along which $c$ has a component has a nonzero mass (it holds for the neutral mode and the charged pair with their stored masses; it fails for the normal pair in the pure D-term case at tree level).

\begin{enumerate}
\item[(i)] \emph{(The reach of the gauge principle; proved.)} For a rotor field $U$ and a multivector field $M \mapsto UM\tilde U$, the derivative $D_{a}M = a \cdot \nabla M + \Omega(a) \times M$ goes to $U(D_{a}M)\tilde U$ with the stored law $\Omega(a) \mapsto U\Omega(a)\tilde U - 2(a \cdot \nabla U)\tilde U$ and with no other coefficient of the second term. If $\Omega_{1}$ and $\Omega_{2}$ both make the derivative covariant, then $K = \Omega_{2} - \Omega_{1}$ is a covariant field of linear maps from vectors to bivectors, $K(a) \mapsto UK(a)\tilde U$, with the displacement law of a covariant field. If $\hb_{1}$ and $\hb_{2}$ both have the stored laws of clause (e) of the Definition, then on the invertible region $\hb_{2} = \hb_{1} \circ m$ with $m$ a covariant field of linear maps of the vectors, $m \mapsto U\,m(\tilde U\,\cdot\,U)\,\tilde U$. So a further field with the law of either gauge field is the pair together with a covariant field: at first order a map $K$ of vectors to bivectors, a symmetric map $q$ and a bivector. The gauge principle sorts a further gravitational variable among the covariant fields; it does not exclude one.
\item[(ii)] \emph{(Fields that do not mix; proved for the listed maps, the completeness of the lists argued.)} (a) \emph{A vector $A$.} The symmetric maps linear in $A$ and of degree at most two in $p$ formed with the product are $(p \cdot A)\,\id$ and $\Delta_{p}[A]$, of degree one. No combination of them is conserved at every $p$. Of degree three, $(p \cdot A)\,C_{p}$ is conserved; it is the scalar $p \cdot A$ of (iv) and it is not unchanged by $A \mapsto A + \lambda p$. (b) \emph{A bivector $B$} (a field strength, or a two-form field). The maps are $\Delta_{p}[p \cdot B]$ and $\Delta_{p}[p \cdot (I_{4}B)]$, of degree two; none is conserved, $\Delta_{p}[p \cdot B](p) = Q(p)\,p \cdot B$. (c) \emph{A linear map $K$ from vectors to bivectors} (the difference of two rotation gauge fields of (i)). With $\kappa(x; y, z) = \langle K(x)\,(y \wedge z)\rangle_{0}$ and $t(y) = \sum_{c} \kappa(e_{c}; e^{c}, y)$, the maps of degree one are those with $a \cdot S_{1}(b) = \kappa(a; b, p) + \kappa(b; a, p)$, $S_{3} = t(p)\,\id$, $S_{4} = \Delta_{p}[t]$, and the same three for $I_{4}K$; no combination of the six is conserved. (d) \emph{A spinor $\psi$}, a field with $\psi \mapsto U\psi$: no linear covariant map to symmetric maps exists at any degree, the rotor $-1$ fixing every vector and reversing $\psi$. Hence under (S), (D), (L) none of these fields mixes with $h$ among the listed maps. The kinds of field are themselves a list (scalar, vector, bivector, the map $K$, spinor, and the symmetric map of (iii); a trivector and a pseudoscalar reduce to a vector and a scalar under the rotors); fields of higher rank are not treated, and the title is to be read with that scope.
\item[(iii)] \emph{(A second symmetric map; proved for the listed maps.)} For a symmetric map $q$ the listed maps of degree at most two are $q$, $\tr q\,\id$, $Q(p)\,q$, $Q(p)\tr q\,\id$, $\tr q\,P_{p}$, $(p \cdot q(p))\,\id$ and $\Delta_{p}[q(p)]$. Those conserved at every $p$ form a plane, spanned by $E_{p}[q] = Q(p)\,q + (p \cdot q(p))\,\id - \Delta_{p}[q(p)]$ and $\tr q\,C_{p}$, and $\mathcal{G}_{p}[q] = \tfrac12\,(E_{p}[q] - \tr q\,C_{p})$. So a second position gauge field can mix with $h$, through its symmetric part, in two ways.
\item[(iv)] \emph{(Several scalars; proved.)} Under (S), (D), (L) with $X = \chi \in \R^{n}$ there are a vector $c \in \R^{n}$ and symmetric matrices $z$, $\mu$ with
\[
M_{p}(h, \chi) = \bigl(f_{0}\,\mathcal{G}_{p}[h] + 2\,(c \cdot \chi)\,C_{p},\ \ (Q(p)\,z - \mu)\,\chi + c\,\mathcal{R}_{p}[h]\bigr) .
\]
With $h = h' + (2/f_{0})(c \cdot \chi)\,\id$ the system is $f_{0}\,\mathcal{G}_{p}[h'] = T$ and $K_{p}\,\chi = j + (c/f_{0})\tr T$, where $K_{p} = Q(p)\,\zeta - \mu$ and $\zeta = z + 6\,c\,c^{\mathsf T}/f_{0}$. Off the cone, where $K_{p}$ is invertible, the kernel of $M_{p}$ is the displacements. At a nonzero null $k$ the kernel is the sum of the displacements, $N_{k}$ and the elements $\bigl((2/f_{0})(c \cdot \nu)\,\id,\ \nu\bigr)$, $\nu \in \ker\mu$, of dimension $6 + d_{0}$, $d_{0} = \dim\ker\mu$; the part in $h$ of such an element is a displacement plus an element of $N_{k}$ exactly when $c \cdot \nu = 0$.
\item[(v)] \emph{(The exchange and its residue at null momentum; proved.)} For $j = 0$, off the cone and where $K_{p}$ is invertible, the exchange between conserved sources is
\[
\tfrac12\ip{T_{1}}{h} = \frac{B(T_{1}, T) + \beta_{p}\tr T_{1}\tr T}{f_{0}\,Q(p)}, \qquad \beta_{p} = \frac{Q(p)}{f_{0}}\;c \cdot K_{p}^{-1}c .
\]
Let $c_{0}$ and $\zeta_{00}$ be the orthogonal projection of $c$ on $\ker\mu$ and the compression of $\zeta$ to $\ker\mu$. Then $Q\,c \cdot (Q\zeta - \mu)^{-1}c$ is regular at $Q = 0$ with value $c_{0} \cdot \zeta_{00}^{-1}c_{0}$, so $Q(p)$ times the exchange has at $Q(p) = 0$ the value
\[
\frac{B(T_{1}, T) + \rho\,\tr T_{1}\tr T}{f_{0}}, \qquad \rho = \frac{c_{0} \cdot \zeta_{00}^{-1}c_{0}}{f_{0}} .
\]
On the six-dimensional space of conserved sources at a nonzero null $k$ the form $B + \rho\tr\tr$ has rank $2$ when $\rho = 0$, its range then being paired with $N_{k}$ alone, and rank $3$ otherwise, the third direction $P_{m_{1}} + P_{m_{2}}$ having the value $4\rho$. If $f_{0} > 0$ and $z$ is positive definite then $\rho \ge 0$, with $\rho = 0$ exactly when $c \perp \ker\mu$, that is when $c$ lies in the range of $\mu$. So, under (S), (D), (L) with scalars of positive energy: \emph{conserved sources exchange no state at null momentum besides the two free directions if and only if the mixing vector has no component along a scalar direction without a mass}. For one scalar without a mass $\rho = c^{2}/(f_{0}\zeta)$, the value of the two-frame theorem.
\item[(vi)] \emph{(Symmetry directions carry no mixing; proved.)} Let a Lie algebra of matrices $t$, antisymmetric for the product of $\R^{n}$, act on the scalars, let $F$ and $V$ be functions on $\R^{n}$ invariant under it, $v$ a point with $\nabla V(v) = 0$, $\mu$ the matrix of second derivatives of $V$ at $v$ and $c$ a multiple of $\nabla F(v)$. Then for every $t$: $\mu\,(t v) = 0$ and $c \cdot (t v) = 0$. So the directions $t v$ are without a mass and are never exchanged between conserved sources. \emph{Instance (computed).} On two doublets $\alpha, \beta$ over $\mathrm{span}\{1, I_{4}\}$, eight real components, with the four generators of the slot mixing of Theorem \claimref{synthesis.rung-field-d-term-action-and-tree-masses-on-the-lift-locus} and the quadratic invariants $I_{1} = |\alpha|^{2}$, $I_{2} = |\beta|^{2}$ and the two parts $I_{3}, I_{4}'$ of $\alpha^{\mathsf T}\beta$ over $\mathrm{span}\{1, I_{4}\}$: at the charge-preserving point $\alpha = (3, 0)$, $\beta = (2, 0)$ (where $\alpha^{\mathsf T}\beta = 6$; it is not the stored family point), at a generic point and at the stored family point in the form $\alpha = 0$, $\beta = (-2, 0)$ (orbits of dimension $3$, $4$, $3$) the directions $t v$ lie in $\ker\mu$ and are orthogonal to the gradient of each invariant, for $V = \tfrac12\sum_{i} w_{i}(I_{i} - I_{i}(v))^{2}$; and $c = \sum_{i} f_{i}\nabla I_{i}(v)$ lies in the range of $\mu$ when the coupling uses only invariants that $V$ holds with nonzero weight, while for a coupling through an invariant that $V$ omits it does so only where that invariant's gradient at $v$ lies in the span of the others' (with $V$ a function of $I_{1}, I_{2}$: at the point $\alpha = (3, 0)$, $\beta = (2, 0)$ so for $I_{3}$, not for $I_{4}'$; at the generic point for neither; at the stored family point, where $\nabla I_{1} = 0$, for neither, which is the case of the counter-model on the rung field filed the same day).
\item[(vii)] \emph{(The four stored models; proved from (iv), (v) and the cited clauses.)} Of the models of Theorem \claimref{synthesis.source-of-the-gravitational-field-what-the-helicity-two-mode-fixes-and-four-models}: model A is the case $\rho \neq 0$ of (v), a scalar direction without a mass that carries the mixing. Model C is the auxiliary case $z = 0$ of the two-frame theorem; a scalar with a kinetic term gives its operator form with a smaller strength and no state at null momentum. Model B holds no field beside $h$ and no further state; it fails (S), the block from the second matter to the equation of $h$ not being the adjoint of that matter's response unless $c = 1$. Model D holds no field beside the pair and no state beside the two free directions; it is of second order, and nothing in (i) to (vi) bears on it. So the statement that the pair is the only gravitational variable excludes model A in its pole reading (no further state between conserved sources at null momentum), and on the gauge-law reading excludes none of the four, by (i). Model C has no state at null momentum; it is excluded here only by hypothesis (L) in its fourth-order form, or in its auxiliary form by the stored content having no scalar without a kinetic term ($z$ positive definite). B fails (S); D is of second order.
\end{enumerate}

\emph{Reading (argued).} \emph{The stored content (argued, from (ii), (iv), (v), (vi) and the stored masses; not one of the proved clauses).} Take the fields of the stored content, Weyl fields, gauge vectors and the rung field with its eight real components (Theorem \claimref{synthesis.linear-rung-field-has-a-neutral-normal-pair-in-the-scalon-sum}), under (S), (D), (L), with (Inv): the mixing vector is a multiple of the gradient at the vacuum of a function invariant under the slot mixing (a curvature coupling of the rung field, of any invariant form and any strength). Then only the rung field mixes with $h$; the three directions that the gauge vectors absorb carry no mixing; and under (Ms), every other direction along which the mixing vector has a component has a mass (the neutral mode, the charged pair and the normal pair of the stored theorems, with their stored masses nonzero), the exchange between conserved sources has at null momentum the pole of the two free directions and no other. The formula of (v) is for scalars alone; with the gauge vectors present the absorbed directions also mix with the vectors, and they drop out of $c \cdot K_{p}^{-1}c$ because $c$ is orthogonal to them and, with $z$ the identity (the stored kinetic term), $\zeta$ has no entries between them and the rest; with another kinetic matrix this step needs $z$ to have none either. No value of the curvature coupling is assumed. Where (Ms) fails, for instance for the normal pair in the pure D-term case, in which the stored linear-field theorem has it without a mass, (v) decides: a third state is exchanged exactly when the gradient of the coupling has a component along that pair. \emph{What the clause becomes.} The open problem records one clause under every tested route: the pair $(\hb, \Omega)$ is the only gravitational variable, or the frame is fixed by a premise on the curvature coupling of the matter's scalars. By (i) the first form is not a consequence of the gauge principle: a second gauge field is a covariant field in disguise, and a covariant field is what the series calls matter. By (ii) and (iii), among the listed maps, the covariant fields that can enter the first-order exchange between conserved sources by mixing, within two derivatives, are scalars and a second symmetric map; the stored content has scalars only, the rung field. By (iv) to (vi) the clause in its pole form then holds on the stored content, at first order, exactly when the gradient of the rung field's curvature coupling at the vacuum lies in the range of its mass matrix, and the three absorbed directions never count. This is weaker than a premise on the value of the coupling: with every other direction massive, any invariant coupling of any strength leaves the pole of the two free directions alone. What the coupling then changes is the constant ($f_{0}$) and a term of the range of the inverse mass, the operator form of model C at a smaller strength, as the two-frame theorem states. \emph{What is still assumed.} (a) That the fields are those of the stored content. For a field outside it this is the clause restated; the series' account of its content is what stands behind it. (b) (L), at most two derivatives in the mixings and the stored block for $h$: the first-order form of the bound on derivatives. A rotation gauge field with a term quadratic in its field strength has mixings of degree three and states of its own, which (L) excludes and (ii)(c) does not. (c) (S), one form for field and matter, which is what excludes model B. (d) (Ms) and (Inv), statements about the rung field's free data. (Ms) is a tree-level statement where it fails: the normal pair is a flat direction of the pure D-term and not a symmetry direction, so (vi) does not keep it without a mass, and a one-loop computation filed the same day gives it a mass away from one tuned scale (leading logarithm; cited by mention, not a premise here). Clauses (iv) and (v) allow a kinetic matrix that is not the unit one, which is the case when both family couplings of the rung field are present. \emph{What is not reached.} Model D and everything beyond first order; the source clause away from the pole; the six dynamical equations. \emph{Weakest principle found.} For the pole form at first order: (S), (D), (L), the stored content, (Inv) and (Ms). Each of (S), (L) and the content is, on the part of the clause it carries, that part restated in other words; (Inv) and (Ms) are new and are conditions on stored data. No principle of the series (the gauge principle, the frozen point, the tower) was found to imply the clause without them.

## technical
The store's routes to Einstein's equation all need one clause that none supplies: that the pair of gauge fields is the only gravitational variable, or equivalently that conserved sources exchange nothing at null momentum but the two free directions of the first-order field. This result asks what a principle of the series can say about that clause, and how much of it is already decided by the stored content.

The gauge principle. In Gauge Theory Gravity the two fields are defined by their laws under local rotations and displacements. Two fields with the law of the rotation gauge field differ by a field with no inhomogeneous term, and two fields with the law of the position gauge field differ by a covariant field of linear maps. So "a second gravitational gauge field" is the pair together with a covariant field, and the gauge principle cannot exclude it: it reclassifies it as matter.

Which covariant fields matter. Under one quadratic form for field and matter, displacement invariance and at most two derivatives, a field can mix with the first-order field only through a conserved symmetric map built linearly from it. Among the maps listed (that the lists are complete is argued from the first fundamental theorem of invariant theory, cited from memory): a vector has none, a bivector has none, the difference of two rotation gauge fields has none, a spinor has none at any order (the rotor $-1$ reverses it and fixes every map). A scalar has one (the stored result), and a second symmetric map has a plane of them, the Einstein map among them. The stored content has no second symmetric map, so its only candidates are the scalars of the rung field.

Several scalars. With $n$ scalars the mixing is a vector $c$ and the scalars have a kinetic matrix $z$ and a mass matrix $\mu$. A change of frame removes the mixing as for one scalar. The exchange between conserved sources is the stored one plus a term in the two traces, and its residue at null momentum is $B + \rho\tr\tr$ over $f_{0}$ with $\rho$ built from the projection of $c$ on the kernel of $\mu$. On conserved sources at a null momentum that form has rank two exactly when $\rho = 0$. With positive energy this is: the mixing vector lies in the range of the mass matrix. Directions generated by a symmetry of the potential and of the coupling have no mass and are orthogonal to the mixing vector, so they never count.

The stored content (argued, in the Reading; not among the proved clauses). The rung field has eight real components; three are absorbed by the gauge vectors and carry no mixing for an invariant curvature coupling; the other five have the stored masses. If the coupling is invariant under the slot mixing (Inv) and those masses are nonzero along the mixing vector (Ms), conserved sources exchange only the two free directions at null momentum, at first order, whatever the form and strength of the coupling. If a direction is without a mass (the stored linear-field result has the normal pair so in the pure D-term case), the criterion decides.

The four stored models. A is a scalar direction without a mass that carries the mixing; C is the auxiliary scalar with no kinetic term. A is excluded by the pole criterion under (Inv) and (Ms); C by (L) or by the content having no auxiliary scalar. B has no further field and fails one quadratic form; D is of second order and has no further field or state. So the clause, on any reading, does not reach B or D.

What this is not: a derivation of the clause from the gauge principle, the frozen point or the tower. The hypotheses carry the clause in parts: the content (no further field), two derivatives (the bound on derivatives at first order), one form (one source for one response). What is gained is that the part about the matter's scalars becomes a condition on stored data that is weaker than fixing the curvature coupling.

Ledger: transport-absent. Standard first-order field theory in the series' variables, with exact checks.

## lay
Einstein's theory has one gravitational field, felt by everything and produced by everything. The series' attempts to derive that theory all stall at the same place: nothing says that gravity has no second ingredient. This result looks at what could play the part of a second ingredient and what in the series already rules it out.

First, the rule by which the series defines the gravitational field, by how it must change when observers are rotated or moved from place to place, cannot rule out a second ingredient. Any second field obeying that rule is the first one plus an ordinary field, of the kind matter is made of.

Second, most kinds of ordinary field cannot blend into gravity at all at the simplest level: not the fields of light and the other forces, not the fields of electrons and quarks. Of the forms of blending checked, only two kinds can (that the check covers every form is argued, not proved): a field with a single value at each point, and a second field of the same shape as gravity itself. The series has none of the second kind and exactly one family of the first kind, the field that gives particles their mass.

Third, for that family the answer is a simple test; the test itself is proved, and its application to the series' own field is argued, not proved. Such a field adds a new long-range pull between all bodies only if the part of it that blends into gravity has no mass. The parts that are absorbed into the carriers of the weak force never blend in. The remaining parts have masses in the series' present account, unless a free quantity happens to vanish. So, with those masses and a blending that respects the field's symmetry, gravity at long range is carried by the two kinds of gravitational wave and nothing else, whatever the strength of the blending.

This does not derive Einstein's theory. It assumes the series' list of fields is complete, that the equations are of the simplest order, and that fields and matter obey one law. One of the four known ways of evading Einstein's theory is closed by the test above, a second by the assumption that the series' fields all have ordinary equations of motion; the other two are not touched.

## one-liner
A second rotation or position gauge field is the pair $(\hb, \Omega)$ plus a covariant field, so the gauge principle excludes no further gravitational variable; under one quadratic form (S), displacement invariance (D) and at most two derivatives (L), among the listed maps only scalars and a second symmetric map mix with the first-order field; for $n$ scalars with mixing vector $c$ and mass matrix $\mu$ the exchange between conserved sources has at null momentum the residue $(B + \rho\tr\tr)/f_{0}$, $\rho = c_{0} \cdot \zeta_{00}^{-1}c_{0}/f_{0}$ on $\ker\mu$, of rank $2$ exactly when $\rho = 0$, symmetry directions never contributing; so on the stored content (argued: the identification of its fields and tree masses with the system), under (Inv), the pole clause holds at first order exactly when the rung field's mixing lies in the range of its mass matrix, and the stored models B and D are not reached.
