---
id: synthesis.reciprocal-on-points-acts-on-free-first-order-fields-exactly-at-zero-mass-whatever-the-type-of-the-symbol
kind: claim
version: 1
title: 'Reciprocal on points acts on free first-order fields exactly at zero mass'
status: proved
region: synthesis
subject: quantum-fields
tags: [conformal-model, obstruction-types, quantum-gravity, recovers-known-physics]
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
derivations:
- name: main
  uses:
  - transport.totality@3
  - transport.no-fourth-rule@4
  - synthesis.two-units-on-the-range-of-a-null-projector-and-the-null-vacuum-they-share@1
  - field-theory.fock-space-maxwell-modes@5
  - synthesis.free-first-order-gravitational-curvature-is-the-helicity-two-field-with-one-line-per-null-momentum@1
  - field-theory.imported-standard-field-theory@5
  proof: proof-main.tex
checked_by:
- kind: proof
  derivation: main
- kind: check
  ref: check.py::check_reciprocal_on_points_intertwines_the_vector_derivative
- kind: check
  ref: check.py::check_mass_is_carried_to_minus_m_over_q
- kind: check
  ref: check.py::check_reciprocal_preserves_every_polynomial_maxwell_solution_tested
- kind: check
  ref: check.py::check_reciprocal_preserves_the_free_first_order_curvature_equation
- kind: check
  ref: check.py::check_grade_preserving_inversion_holds_only_in_the_middle_grade_with_one_type_of_symbol
lineage:
  motivated_by:
  - rungs.fact-null-momenta-invite-one-rung
  - synthesis.imported-conformal-covariance-of-massless-fields-and-local-conformal-flatness
  - hawking.imported-penrose-transform
extraction:
  open_problem: op.gravitational-field-at-null-momentum
  note: >-
    Filed as a scope theorem on the sentence "a massless field needs the hyperbolic plane, a massive one needs
    no ascent, and that is why massless fields are the conformally covariant ones", which was put to the test
    with the proposal to read the mass shell as the zero-divisor locus of the momentum symbol. What is proved:
    the reciprocal on points of the first paper acts on every smooth solution of the free first-order equations
    of the store at zero mass, and the maps K and K+ carry a mass m to -m/Q(x); the grade-preserving form of
    the action exists only in the middle grade, although the momentum symbol and its type are the same in every
    grade and dimension, while the one-sided map K acts on the massless solutions of every grade. Verdict on
    the sentence: a reading; the type of the symbol enters no proof (homogeneity does); the sentence is not
    supported as an explanation and not refuted as a correlation. Bearing on the open problem: clause (iv)
    proves for every smooth solution of the free first-order curvature equation what clause (viii) of the
    stored curvature theorem holds for a constant map. With the translations and the rotors these maps generate
    the inversion part of a conformal action on the solutions; that they compose to a representation is
    standard and not proved here (decision for Leon whether the stored comparison should cite this). An
    isomorphism of modules is not constructed, and nothing here gives the free part states; Premise (TT) is
    not used and is not in the past cone. Postulates in the past cone other than the four foundation
    postulates, all entering through the curvature theorem's pin of the stored first-order theorem, by clauses
    of it that are not used here (the steps taken from the pinned results are definitions and algebraic
    clauses): dark-matter.p1-single-frozen-point, dark-matter.p2-indifference,
    dark-matter.p3-nearest-dimension-representatives, dark-matter.p5-boundary-modes-hold-entropy-not,
    hawking.premise-i-interface-identification, scrambling.indifference-structural-premise-series,
    singularity.q-joint-quasi-freeness-s-wave, singularity.rate-models-kinematic-inputs-l-u,
    standard-model.slot-module-hypothesis, synthesis.common-ceiling-coupling-premise,
    synthesis.krein-form-premise-indefinite-inner-product-for-gauge-fields,
    synthesis.premise-boundary-state-regular-at-the-edge, synthesis.premise-window-reading-of-the-atom-ladders.
    Related stored Fact, not a premise: the imported conformal covariance of the massless Dirac and Maxwell
    fields under rescalings of the metric
    (synthesis.imported-conformal-covariance-of-massless-fields-and-local-conformal-flatness); the present
    result is the inversion on flat spacetime, proved in the algebra, and it is not derived from that Fact.
    Literature cited from memory and not used as a premise: the inversion of solutions of the first-order
    equation with the factor x / Q(x)^(n/2) is the Kelvin transform of Clifford analysis (Delanghe, Sommen and
    Soucek 1992; Ryan); the conformal invariance of Maxwell's equations is due to Bateman and Cunningham (1910);
    the weights 2s + 1 are those of the massless free fields of Penrose and Rindler, volume 1. The positive
    clauses (i) to (iv) are that classical inversion restated in the series' algebra. Ledger:
    transport-convenient.
---

## formal
\emph{Setting.} $\Cl(1,3)$ with signature $(+,-,-,-)$, frame $\gamma_{\mu}$ with reciprocal frame $\gamma^{\mu}$, $I_{4} = \gamma_{0}\gamma_{1}\gamma_{2}\gamma_{3}$, $\IS = \gamma_{2}\gamma_{1}$, and the vector derivative $\nabla = \sum_{\mu}\gamma^{\mu}\partial_{\mu}$ acting from the left. On the vectors with $Q(x) \neq 0$ the reciprocal is $x^{-1} = x/Q(x)$, the map that Theorem \claimref{transport.totality}(2) extends to the total involution $\iota$ of the quadric of $\Cl(2,4)$. Let $U$ be an open set of vectors with $Q(x) \neq 0$ and $U^{-1}$ its image under the reciprocal. For a smooth field $\psi$ on $U^{-1}$ with values in $\Cl(1,3)$, a smooth bivector field $F$ on $U^{-1}$ and a smooth field $W$ on $U^{-1}$ of real-linear maps of the bivectors, define on $U$
\[
(K\psi)(x) = \frac{x\,\psi(x^{-1})}{Q(x)^{2}}, \qquad (K_{1}F)(x) = \frac{x\,F(x^{-1})\,x}{Q(x)^{3}}, \qquad (K_{2}W)(x)(B) = \frac{x\,W(x^{-1})(xBx)\,x}{Q(x)^{5}} ,
\]
and $K^{+}\psi = (K\psi)\gamma_{0}$, which maps fields with even values to fields with even values. $\shW$ is the space of free curvatures of Theorem \claimref{synthesis.free-first-order-gravitational-curvature-is-the-helicity-two-field-with-one-line-per-null-momentum}(ii) (the stored curvature theorem).
\begin{enumerate}
\item[(i)] \emph{(The reciprocal and the vector derivative; proved.)} $K$, $K^{+}$, $K_{1}$ and $K_{2}$ are involutions (applied on $U^{-1}$ after $U$ they give the field back), and for every $\psi$
\[
\nabla(K\psi)(x) = -\frac{x\,(\nabla\psi)(x^{-1})}{Q(x)^{3}} = -\frac{1}{Q(x)}\,\bigl(K\,\nabla\psi\bigr)(x) .
\]
So $K$ maps the solutions of $\nabla\psi = 0$ on $U^{-1}$ onto the solutions on $U$, in every left ideal of $\Cl(1,3)$, and $K^{+}$ does so on the even fields; on a constant, $K^{+}\psi_{0} = x\psi_{0}\gamma_{0}/Q(x)^{2}$ is the spinor kernel listed in Fact \claimref{field-theory.imported-standard-field-theory}. Among the maps $x\,\psi(x^{-1})/Q(x)^{w}$ only $w = 2$ has this property. In $\Cl(1,n-1)$ the same holds with the exponent $n/2$, for every $n$ on $Q(x) > 0$ (and on $Q(x) \neq 0$ for $n$ even).
\item[(ii)] \emph{(A mass is not preserved; proved.)} Let $\psi$ be an even field on $U^{-1}$ that solves the massive Dirac equation in the stored even form on the flat field, $\nabla\psi\,\IS = m\,\psi\gamma_{0}$ (Theorem \claimref{synthesis.two-units-on-the-range-of-a-null-projector-and-the-null-vacuum-they-share}). Then $\phi = K^{+}\psi$ satisfies
\[
\nabla\phi\,\IS = -\frac{m}{Q(x)}\,\phi\,\gamma_{0} \qquad \text{on } U ,
\]
the same equation with the mass $-m/Q(x)$. If $m \neq 0$ and $\phi$ also solves the equation of mass $m$ on $U$, then $\psi = 0$. The same holds on the left ideal $\Cl(1,3)q$ of clause (iii) of that theorem: $(R_{I_{4}}\nabla - m)\Psi = 0$ gives $(R_{I_{4}}\nabla + m/Q(x))\,K\Psi = 0$. So $K^{+}$ (and $K$ on the ideal) carries solutions of mass $m$ to solutions of mass $m$ exactly when $m = 0$; the statement is about these two maps of weight $2$.
\item[(iii)] \emph{(Every solution of the free Maxwell equation; proved.)} If $\nabla F = 0$ on $U^{-1}$ then $\nabla(K_{1}F) = 0$ on $U$. For a constant $F$ this is the Maxwell kernel $xFx/Q(x)^{3}$ of Fact \claimref{field-theory.imported-standard-field-theory}; the plane waves of the equation at a nonzero null momentum $k$ have amplitudes in the photon's plane $\{f : kf = 0\}$ of Proposition \claimref{field-theory.fock-space-maxwell-modes}(2).
\item[(iv)] \emph{(Every solution of the free first-order curvature equation; proved.)} If $W$ has values in $\shW$ and $\nabla W(B) = 0$ on $U^{-1}$ for every constant bivector $B$ (the equation of clause (iii) of the stored curvature theorem), then $K_{2}W$ has values in $\shW$ and $\nabla\,(K_{2}W)(B) = 0$ on $U$ for every constant $B$. The case of a constant $W$ is clause (viii) of that theorem. The exponents $2$, $3$, $5$ of $K$, $K_{1}$, $K_{2}$ are $2s + 1$ for the helicities $s = \tfrac12, 1, 2$.
\item[(v)] \emph{(The grade-preserving form exists only in the middle grade, the one-sided form in every grade; the type of the symbol is the same throughout; proved.)} In $\Cl(1,n-1)$, $n \ge 2$, let $A \neq 0$ be a constant multivector of grade $r$, $0 < r < n$, and $p$ a real number. On the vectors with $Q(x) > 0$,
\[
\nabla\,\frac{xAx}{Q(x)^{p}} = \frac{(-1)^{r-1}}{Q(x)^{p}}\Bigl[(2n - 2r + 2 - 2p)\,x \cdot A - (2r + 2 - 2p)\,x \wedge A\Bigr] ,
\]
which vanishes identically if and only if $n = 2r$ and $p = r + 1$. So for bivectors the map of (iii) exists in dimension four only, and in $\Cl(1,3)$ no exponent makes $xAx/Q(x)^{p}$ a solution for a constant vector or trivector $A$. The one-sided field $xA/Q(x)^{n/2}$, the map of (i) on a constant, has zero gradient for every constant multivector $A$ of every grade and every $n$; its values are not of grade $r$. In each of these algebras the equation $\nabla A = 0$ at a nonzero null momentum $k$ is $kA = 0$, left multiplication by the same null vector, an obstruction of type N in the sense of Definition \claimref{obj.transport.obstruction-types} with its partner and idempotent, for which Corollary \claimref{transport.no-fourth-rule} prescribes the same ascent by one hyperbolic plane in every signature. So the type of the symbol is the same for every grade $r$ and every dimension $n$, the one-sided map acts on the massless solutions of every grade, and the grade-preserving form exists for $n = 2r$ alone.
\end{enumerate}
\emph{Reading (argued).} The sentence tested is: a massless field needs the hyperbolic plane, a massive one needs no ascent, and that is why massless fields are the conformally covariant ones. \emph{What holds.} The map that the first paper makes total, the reciprocal on points, acts on the solutions of the stored free first-order equations of helicity $\tfrac12$, $1$ and $2$, and the maps $K^{+}$ and $K$ stop carrying solutions to solutions when a mass is present: by (ii) they turn the mass $m$ into $-m/Q(x)$, the factor $1/Q(x)$ being the factor by which the reciprocal rescales lengths. On fields the maps are defined off the null cone of the position $x$; the map of points is total on the quadric of $\Cl(2,4)$ by Theorem \claimref{transport.totality}. In that sense the inversion of a massless field is defined everywhere only on the completion, and the completion in question is that of positions. \emph{What the type does and does not do.} So the sentence is a reading. The type of the symbol enters no proof here: the covariance of (i) to (iv) comes from the homogeneity of the vector derivative and of the reciprocal, and by (v) the type does not fix the grade-preserving form of the action, which exists in the middle grade only. The sentence is therefore not supported as an explanation; it is not refuted as a correlation, since every massless first-order equation here is carried by $K$. None of (i) to (iv) uses a reciprocal of the momentum or the completion of the space of momenta. The link between the null momentum and the reciprocal of positions is homogeneity (the factor $x/Q(x)^{2}$ of $K$ is, up to a constant, the Fourier transform of the reciprocal of the momentum; standard, cited from memory, not used). \emph{Limits.} The results are for smooth fields on flat spacetime off the null cone of the origin; distributions on the cone, the action on the stored module of the attachment, the composition of these maps with translations and rotors into a representation, and any Hermitian form are not treated. Clause (ii) concerns the maps $K^{+}$ and $K$ of weight $2$ only. Nothing here gives a free field states.

## technical
The first paper's reciprocal, $x \mapsto x/Q(x)$, is a map of points. This result asks what it does to the free first-order fields of the store, and uses the answer to test a proposed sentence: that massless fields are conformally covariant because their momentum symbol is a null vector, an obstruction of type N whose rule is the ascent by a hyperbolic plane.

The reciprocal acts on a multivector field by $(K\psi)(x) = x\,\psi(x^{-1})/Q(x)^{2}$. This map is an involution, and the vector derivative of $K\psi$ is $-1/Q(x)$ times $K$ applied to the vector derivative of $\psi$. So solutions of the massless first-order equation go to solutions, whatever the grades of their values. A mass does not survive this map: a solution of the stored Dirac equation of mass $m$ goes to a solution of the same equation with $m$ replaced by $-m/Q(x)$, which is no solution of mass $m$ unless the field vanishes. This is a statement about $K$ and $K^{+}$, the maps of weight $2$.

For bivector fields the two-sided map $xF(x^{-1})x/Q(x)^{3}$ carries every solution of the free Maxwell equation to a solution, and for fields of free curvatures the map $xW(x^{-1})(xBx)x/Q(x)^{5}$ carries every solution of the free first-order curvature equation to a solution. For constant fields these are the stored kernels. The exponents are $2s + 1$. These positive statements are the classical inversion restated in the series' algebra (the Kelvin transform of Clifford analysis and the Bateman-Cunningham inversion of Maxwell's equations; cited from memory).

The two-sided map is special to the middle grade. For a constant multivector $A$ of grade $r$ in dimension $n$ the field $xAx/Q(x)^{p}$ has zero gradient only when $n = 2r$ and $p = r + 1$. So the Maxwell map exists in dimension four only, and in four dimensions vector and trivector fields have none. Yet the momentum symbol of all these equations is the same null vector, of the same type, with the same rule. The type of the symbol therefore does not decide the grade-preserving form of the action; the one-sided map $K$ acts on the massless solutions of every grade, changing the grade.

The sentence under test is a reading. The reciprocal of positions acts on the massless free fields, $K$ and $K^{+}$ do not preserve a mass, and that reciprocal is total only on the completion. The type of the momentum symbol enters none of the proofs, which rest on the homogeneity of the vector derivative and of the reciprocal. So the sentence is not supported as an explanation, and it is not refuted as a correlation: every massless first-order equation here is carried by $K$.

Ledger: transport-convenient. The map is the first paper's reciprocal and its domain is completed by the stored totality theorem; the statements themselves are the classical inversion covariance of massless fields (the Kelvin transform of Clifford analysis and the Bateman-Cunningham inversion of Maxwell's equations; cited from memory) and are reachable by standard physics.

## lay
In the series, the first paper studies the operation that turns a vector into its reciprocal, and shows how to make it work everywhere by adding two dimensions. This result asks what that operation does to waves.

The answer is clean. Take any solution of the equations for a massless particle of spin one half, for light, or for a weak gravitational wave, turn every position into its reciprocal, and multiply by a fixed power of the distance. The result is again a solution. If the particle has a mass this fails: the mass comes out multiplied by a factor that changes from place to place.

A proposal under test said that massless waves have this symmetry because of the kind of zero divisor their momentum is. That explanation is not supported: the kind of zero divisor is used nowhere in the proofs, which rest on how lengths rescale under the operation. It is not contradicted as a pattern either, since every massless wave considered here has the symmetry in its basic form. What the kind of zero divisor does not settle is the form of the symmetry that keeps the type of field unchanged: light has it in four dimensions and would not in five, although the momentum is the same kind of zero divisor in both.

This is standard physics, proved here in the series' algebra and tied to the series' own reciprocal.

## one-liner
For the first paper's reciprocal $x^{-1} = x/Q(x)$ on flat spacetime: $(K\psi)(x) = x\psi(x^{-1})/Q(x)^{2}$ is an involution with $\nabla K = -Q^{-1}K\nabla$, so it preserves the solutions of the massless first-order equation and turns a mass $m$ of the stored Dirac equation into $-m/Q(x)$; $xF(x^{-1})x/Q^{3}$ preserves every solution of the free Maxwell equation and $xW(x^{-1})(xBx)x/Q^{5}$ every solution of the free first-order curvature equation (the constant cases are the stored kernels; exponents $2s + 1$); $xAx/Q^{p}$ on grade $r$ in dimension $n$ works only for $n = 2r$, $p = r + 1$, while $xA/Q^{n/2}$ works in every grade and the null momentum symbol has the same type N and the same rule in every grade and dimension: the reciprocal of positions acts on the massless fields, $K$ and $K^{+}$ preserve a mass only when it is zero, and the type of the momentum symbol does not decide the grade-preserving form of the inversion and enters no proof (the sentence that the type explains conformal covariance is a reading: not supported as an explanation, not refuted as a correlation; transport-convenient; the classical inversion, Kelvin and Bateman-Cunningham from memory, in the series' algebra).
