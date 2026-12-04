---
id: synthesis.gauge-change-of-the-photon-line-dresses-the-dirac-line-and-shifts-closed-loops
kind: claim
version: 1
title: 'A gauge change of the photon line dresses the Dirac line and shifts closed loops'
status: proved
region: synthesis
subject: quantum-fields
tags: [gauge-fields, scattering-amplitudes, recovers-known-physics]
proposed_by:
  kind: ai
  session: 2026-12-04-known-solutions
ai_involved: 'yes'
credit:
- name: Leon Butler
  role: direction
- name: Claude Fable 5.2
  role: proposal and drafting (the first draft of the checks)
  source: run 2026-12-04-known-solutions
- name: Claude Opus 5.5
  role: proposal, proof and drafting (statement, proof, the three-point clause, corrected checks)
  source: run 2026-12-04-known-solutions
review: draft
about:
- obj.field-theory.single-algebra-field
derivations:
- name: main
  uses:
  - synthesis.imported-one-loop-integrals-and-pauli-villars-regulators@3
  - field-theory.elementary-photon-ga@5
  - field-theory.coupled-system-tree-level@4
  - synthesis.imported-lsz-reduction-ward-identity-and-the-second-qed-beta-coefficient@1
  - synthesis.imported-dimensional-regularisation-and-the-bmhv-gamma5@3
  proof: proof-main.tex
checked_by:
- kind: proof
  derivation: main
- kind: check
  ref: check.py::check_covariant_family_and_coulomb_line_are_related_along_the_momentum
- kind: check
  ref: check.py::check_line_identity_and_telescoping_of_a_chain
- kind: check
  ref: check.py::check_gauge_part_of_the_self_energy_integrand_is_a_dressing_of_the_line
- kind: check
  ref: check.py::check_on_shell_vertex_integrand_changes_by_the_inverse_dressing
- kind: check
  ref: check.py::check_three_point_function_changes_by_a_dressing_of_its_legs
- kind: check
  ref: check.py::check_closed_loop_insertion_is_a_shift_and_the_polarisation_remainder_is_a_boundary_term
lineage:
  motivated_by:
  - synthesis.krein-form-premise-indefinite-inner-product-for-gauge-fields
  - synthesis.one-loop-qed-in-the-spacetime-algebra
  - synthesis.two-loop-qed-in-the-spacetime-algebra-continued-in-dimension-gives-the-second-beta-coefficient
extraction:
  open_problem: op.qft-non-abelian-gauge-fields
  note: >-
    Filed against op.qft-non-abelian-gauge-fields, for its attack item "the abelian covariant propagator inside
    loops as a theorem" (the Coulomb-gauge and covariant propagators differ by terms along the momentum, which drop
    by the Ward identity), and bearing on op.qft-loops-and-renormalisation, whose record says that a stored proof of
    this would remove the covariant-propagator part of the Krein-form premise
    (synthesis.krein-form-premise-indefinite-inner-product-for-gauge-fields, clause (K4), interacting part) from
    the electrodynamics results. Route: the textbook Ward-identity argument, made exact integrand by integrand in
    the spacetime algebra, with the open Dirac line treated by dressing (the change of the photon line changes the
    two- and three-point functions by factors on their legs, which the reduction formula normalises away) and
    closed loops by a shift of the loop momentum. Pins: only premises with no postulate in their past cone (the
    one-loop Fact, the stored photon, the tree-level coupled system, the reduction-formula and
    dimensional-regularisation Facts); the stored loop results are cited by mention, not pinned, since they carry
    the Krein premise. Kill conditions registered before computing: (a) the Coulomb or covariant line differs from
    the Feynman line by something not along the momentum (did not fire, clause (i)); (b) the on-shell change of the
    vertex is not of dressing form for a non-covariant c (did not fire, clause (iv)); (c) the closed-loop sum is
    not an exact shift difference (did not fire, clause (vi)); (d) a stored abelian clause states a gauge-dependent
    number as physical (did not fire: the stored one-loop clauses state the mass shift, F_2(0) and Z_1 = Z_2,
    the two-loop clause a transverse polarisation; Z_2 and the off-shell self-energy are not stated as physical);
    (e) the link from the stored Coulomb-gauge Hamiltonian to loop rules with the Coulomb line is not stored
    (fired, as expected: it is hypothesis (C) of the Reading, the standard rules of Coulomb-gauge electrodynamics,
    Weinberg 1995 sec. 8.5 and Bjorken and Drell 1965, cited from memory and not read). Further limits found while
    checking: the dressing Y(p) is infrared divergent at the pole for a massless photon (its integrand is of order
    |k|^{-4} at k -> 0 with a leading term even in k), so the residue statement of clause (v) needs an infrared
    regulator; the closed-loop statement needs a scheme invariant under shifts (the sharp cut-off is the
    counter-model of clause (vi)); everything is abelian and at one internal photon line. Prior art, cited from
    memory: J. C. Ward (1950) and Y. Takahashi (1957); L. D. Landau and I. M. Khalatnikov (1956) and E. S. Fradkin
    (1955) for the gauge dependence of the electron propagator as a dressing to all orders; the equivalence of
    Coulomb and covariant gauges for the S-matrix in the textbooks above. No novelty is claimed. Fact synthesis.imported-one-loop-integrals-and-pauli-villars-regulators@3 (iv) already imports
    that on-shell amplitudes between physical external states are independent of the gauge parameter by the Ward
    identity; the covariant-family part of this result restates that import exactly in the spacetime algebra, and the
    new content is the comparison with the stored Coulomb line and the closed-loop shift. Overlap: clause (vi) of
    synthesis.one-loop-self-energy-and-vertex-by-zero-momentum-subtraction-need-no-regulator-field computes the
    covariant-c case of clause (iv) and Reading (b); neither pins the other, to keep the cones apart. Decisions for the
    maintainer: (1) the Reading names (C); whether it should be an imported Fact (Leon's choice; not looked up in
    this session, so not imported); (2) the stored one-loop and two-loop electrodynamics results may cite this
    result for their covariant internal line (see the Reading for exactly which clauses), which would leave them
    resting on (K3) only (the one-loop result) or on nothing from the premise (the two-loop result, given (C));
    an assumes edge is not declared. Ledger: transport-absent.
---

## formal
Units and signature of the store, $\Cl(1,3)$ with frame $\gamma_{\mu}$ and reciprocal frame $\gamma^{\mu}$. A Dirac line of momentum $p$ and mass $m$ is the multivector $S(p) = (p - m)^{-1} = (p + m)/(Q(p) - m^{2})$, the vertex is $\gamma^{\mu}$, and the units of the Feynman rules are coefficients collected in front of the product, as in Fact \claimref{synthesis.imported-one-loop-integrals-and-pauli-villars-regulators}; they are common to a quantity and its change and are not written. A photon line of momentum $k$ is a symmetric bilinear form $D(a, b)$ on vectors; on a Dirac line it stands as $\sum_{\mu\nu}D(\gamma^{\mu}, \gamma^{\nu})\,\gamma_{\mu}\otimes\gamma_{\nu}$. Two lines are \emph{related along the momentum} when $D'(a, b) - D(a, b) = (k\cdot a)(c\cdot b) + (c\cdot a)(k\cdot b)$ for a vector $c = c(k)$ with $c(-k) = -c(k)$. Write $Y(p) = S(p - k)\,c$ and $\tilde Y(p) = c\,S(p - k)$ (its reverse).
\begin{enumerate}
\item[(i)] \emph{(The lines; proved.)} The covariant line of gauge parameter $\xi$, $D_{\xi}(a, b) = -(a\cdot b - (1 - \xi)(a\cdot k)(b\cdot k)/Q(k))/Q(k)$, is related along the momentum to the Feynman line $D_{1}$ with $c = (1 - \xi)k/(2Q(k)^{2})$. For a unit time vector $n$ and $w = k\cdot n$, the Coulomb line $D_{C}(a, b) = \bigl(-a\cdot b + (w((k\cdot a)(n\cdot b) + (n\cdot a)(k\cdot b)) - (k\cdot a)(k\cdot b))/(w^{2} - Q(k))\bigr)/Q(k)$ is $1/(w^{2} - Q(k))$ on $n$ (the instantaneous Coulomb term), zero between $n$ and space, and the transverse projector over $Q(k)$ on space (the sum of the two time orderings of a transverse quantum, $\tfrac{1}{2E}(\tfrac{1}{w - E} - \tfrac{1}{w + E}) = 1/Q(k)$ at $E^{2} = w^{2} - Q(k)$); it is related along the momentum to $D_{1}$ with $c_{C} = (w\,n - \tfrac12k)/(Q(k)(w^{2} - Q(k)))$. Both $c$ are odd in $k$, and on conserved currents the lines agree (the stored tree-level statement, Proposition \claimref{field-theory.elementary-photon-ga}(4)).
\item[(ii)] \emph{(Insertions telescope; proved.)} $S(q + k)\,k\,S(q) = S(q) - S(q + k) = S(q)\,k\,S(q + k)$. In a chain $S(q_{n})a_{n}\cdots a_{1}S(q_{0})$ with arbitrary multivector vertices $a_{j}$, the sum over the slots of the chain of the insertion of $k$ (all lines after the slot carrying $q_{j} + k$) is the chain with every line shifted by $k$ minus the unshifted chain. The Ward-Takahashi identity of the one-loop self-energy and vertex integrands, $u\,S(p + h - k)\,w - u\,S(p - k)\,w = -u\,S(p + h - k)\,h\,S(p - k)\,w$, holds for any dyad $u\otimes w$ on the photon line, so whatever the line.
\item[(iii)] \emph{(Self-energy; proved.)} At fixed loop momentum $k$ the change of the self-energy integrand is $k\,S(p - k)\,c + c\,S(p - k)\,k = S^{-1}(p)Y(p) + \tilde Y(p)S^{-1}(p) - 2c$, off and on shell, and $S(p)\,\delta\Sigma\,S(p) = Y S + S\tilde Y - 2S c S$: to first order the line is dressed, $S \mapsto (1 + Y)S(1 + \tilde Y)$, up to the term $-2c$. Between the on-shell projectors $p + m$ the change is $-2(p + m)c(p + m)$, whose integral vanishes under any regularisation even in $k$, so the mass shift is unchanged; its derivative along a momentum $h$ is $(p + m)(hY + \tilde Y h)(p + m)$, not zero, so the integrand of the wave-function constant $Z_{2}$ changes (that the integrated $Z_{2}$ depends on the line is standard, cited from memory).
\item[(iv)] \emph{(Vertex; proved.)} At fixed $k$ the change of the vertex integrand is $S^{-1}(p')U + V S^{-1}(p) - \gamma^{\mu}Y(p) - \tilde Y(p')\gamma^{\mu}$ with $U = S(p' - k)\gamma^{\mu}S(p - k)c$, $V = cS(p' - k)\gamma^{\mu}S(p - k)$; between on-shell projectors it is $-(p' + m)(\gamma^{\mu}Y(p) + \tilde Y(p')\gamma^{\mu})(p + m)$. A dressing of the covariant form $A + Bp$ gives $2(A + Bm)$ times the vertex there (no magnetic part); a dressing along a fixed time vector $n$ gives $2n^{\mu}(p' + m)(p + m)$, not a multiple of the vertex.
\item[(v)] \emph{(Three-point function; proved.)} At fixed $k$, with $G_{3} = S(p')\gamma^{\mu}S(p)$, the change of the one-loop three-point function $S(p')\delta\Lambda S(p) + S(p')\delta\Sigma(p')S(p')\gamma^{\mu}S(p) + S(p')\gamma^{\mu}S(p)\delta\Sigma(p)S(p)$ is exactly
\[
Y(p')G_{3} + G_{3}\tilde Y(p) + U S(p) + S(p')V - 2\bigl(S(p')cS(p')\gamma^{\mu}S(p) + S(p')\gamma^{\mu}S(p)cS(p)\bigr),
\]
where $US(p)$ and $S(p')V$ have one pole each. Hence, after integration over $k$ under a regularisation even in $k$ and with an infrared regulator that keeps the change along the momentum and makes the integrated $Y$ finite at $Q(p) = m^{2}$ (Hypothesis (IR); for the covariant family a photon mass $\lambda$ in the Stueckelberg form, $c = (1 - \xi)k/(2(Q(k) - \lambda^{2})(Q(k) - \xi\lambda^{2}))$; for the Coulomb line continuation in dimension), to first order in the change the double-pole residue of $G_{3}$ and the residue of the two-point function are multiplied by the same factors $1 + Y$ on the left and $1 + \tilde Y$ on the right. Without an infrared regulator the integrated $Y$ diverges logarithmically at the pole for a massless photon.
\item[(vi)] \emph{(Closed loops; proved.)} On a closed Dirac loop the insertion of the $k$ end of the change summed over the slots of the loop is $F(l) - F(l + k)$, $F$ the loop with the $c$ end in place; its integral over the loop momentum $l$ vanishes under a regularisation invariant under shifts of $l$ (Hypothesis (Sh); dimensional continuation, Fact \claimref{synthesis.imported-dimensional-regularisation-and-the-bmhv-gamma5}(iv)). Under a sharp Euclidean cut-off it does not, as its one-loop instance shows: the part of the one-loop polarisation numerator proportional to the identity has radial integrand $2\,\tfrac{d}{dt}\bigl(t^{2}/(t + \Delta)\bigr)$, a boundary term $L^{2}/(L + \Delta)$ at squared cut-off $L$, which grows like $L$; with Pauli-Villars weights it tends to $-\sum_{i}c_{i}M_{i}^{2}$ under $\sum_{i}c_{i} = 0$ alone and to zero under both conditions.
\end{enumerate}
\emph{Reading.} For quantities with one internal photon line in electrodynamics: (a) $Z_{1} = Z_{2}$ holds for every line (ii), and the mass shift is the same for every line related along the momentum to the Feynman line (iii); (b) for the covariant family the integrated dressing is covariant, $A + Bp$ (argued here from Lorentz covariance of the regularised integral; the Feynman-parameter computation at a fixed infrared regulator is clause (vi) of \claimref{synthesis.one-loop-self-energy-and-vertex-by-zero-momentum-subtraction-need-no-regulator-field}, cited by mention), so the on-shell vertex changes by a multiple of itself, $F_{2}(0)$ is unchanged and the change of $F_{1}$ is compensated by that of $Z_{2}$ in the reduction formula (Fact \claimref{synthesis.imported-lsz-reduction-ward-identity-and-the-second-qed-beta-coefficient}(i)), under (IR); (c) for the Coulomb line the dressing is not a number on the shell and $Z_{2}$ is not a multiple of $p + m$; by (v) the amplitude defined by the reduction formula with each leg normalised by the residue of the two-point function is unchanged (argued: this uses the reduction formula with the field's one-particle matrix elements in place of the constant $Z^{1/2}$ of the stored Fact, its general form, cited from memory); (d) for a closed loop with one internal photon line, such as the two-loop vacuum polarisation, the change integrates to zero under (Sh). So, given Hypothesis (C), that the loop rules of the stored Coulomb-gauge electrodynamics (Proposition \claimref{field-theory.elementary-photon-ga}(4), Proposition \claimref{field-theory.coupled-system-tree-level}) are those with the line $D_{C}$ on internal photon lines, the covariant line used inside the loops of Theorem \claimref{synthesis.one-loop-qed-in-the-spacetime-algebra}(3), (4) and of Theorem \claimref{synthesis.two-loop-qed-in-the-spacetime-algebra-continued-in-dimension-gives-the-second-beta-coefficient} gives the same mass shift, $Z_{1} = Z_{2}$ and two-loop polarisation (under (Sh)) as the stored photon's own line, and so does $F_{2}(0)$ (under (IR); argued for the Coulomb line): for these the covariant-propagator part of clause (K4) of Premise \claimref{synthesis.krein-form-premise-indefinite-inner-product-for-gauge-fields} is a consequence of (C), not a premise. Not covered: $Z_{2}$ and the off-shell self-energy, which depend on the line and are not physical; more than one internal photon line; non-abelian lines, whose cubic vertex contracted with a momentum does not telescope; the regulator clause (K3). Transport-absent.

## technical
A change of the photon propagator by terms along its momentum, the difference between any two covariant gauges and between the covariant and the Coulomb gauge of the series' photon, is followed through the one-loop electrodynamics of the spacetime algebra with exact identities at fixed loop momentum. On an open Dirac line the change of the self-energy is a dressing of the line by a multivector Y and its reverse, plus a term odd in the loop momentum: the mass shift is unchanged and the wave-function constant changes. The change of the vertex is the inverse dressing plus terms that vanish on shell. Put together in the one-loop three-point function, the change is the same dressing applied to both external legs plus terms with a single pole, so the residues that define scattering amplitudes change by the same factors as the two-point residue and the amplitude is unchanged; for covariant gauges this is the textbook statement that the magnetic moment does not depend on the gauge parameter, and for the Coulomb gauge the amplitude is unchanged (argued), through the reduction formula with a non-scalar residue. On a closed loop the change telescopes to a difference of shifted loops and vanishes in a shift-invariant scheme; a sharp cut-off leaves a boundary term that grows with the cut-off. With the standard Coulomb-gauge loop rules as a named hypothesis, this makes the covariant propagator inside the stored abelian loops with one internal photon a consequence rather than a premise. The infrared divergence of the on-shell dressing for a massless photon needs a regulator that keeps the change along the momentum (a Stueckelberg photon mass for covariant gauges, continuation in dimension for the Coulomb gauge); non-abelian lines and more loops are not treated. Transport-absent.

## lay
The series describes light with a photon that has only its two physical polarisations. Calculations with loops are much easier with a different bookkeeping that treats all four directions of spacetime alike, and the series had adopted that bookkeeping inside loops as a premise. This result shows, for the electrodynamics calculations the series has made with one internal photon, that the switch of bookkeeping changes nothing measurable: the change only reshuffles quantities that are not themselves measurable (how strongly an electron field is normalised) and cancels in the measurable ones (the electron's mass, its magnetic moment, how the charge is screened). Two conditions are needed and stated: the calculation must be done in a way that does not depend on how the loop momentum is labelled, and very soft photons must be handled with care. This is the standard Ward-identity argument of the 1950s, done here exactly in the series' language.

## one-liner
For photon lines differing by $(k\cdot a)(c\cdot b) + (c\cdot a)(k\cdot b)$, $c$ odd in $k$ (any two covariant gauges, or the covariant and the stored Coulomb line), the one-loop self-energy changes by $S^{-1}Y + \tilde YS^{-1} - 2c$, $Y = S(p - k)c$, the on-shell vertex by $-(\gamma Y + \tilde Y\gamma)$, the three-point function by the dressing $Y G_{3} + G_{3}\tilde Y$ plus single-pole terms, and a closed loop by $F(l) - F(l + k)$: mass shift, $Z_{1} = Z_{2}$ and the two-loop polarisation (in a shift-invariant scheme) are line independent, and so is $F_{2}(0)$ (with an infrared regulator; argued for the Coulomb line), given the standard Coulomb loop rules.
