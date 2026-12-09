---
id: synthesis.one-loop-gauge-field-self-energy-at-gauge-parameter-one-ghost-loop-and-slavnov-taylor-logarithms
kind: claim
version: 1
title: 'One-loop gauge-field self-energy at gauge parameter one and the Slavnov-Taylor logarithms'
status: proved
region: synthesis
subject: quantum-fields
tags: [gauge-fields, running-and-unification, recovers-known-physics]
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
  - synthesis.field-level-brst-differential-of-the-derived-gauge-fields-is-nilpotent@3
  - synthesis.yang-mills-with-dirac-fermions-gauge-invariance-at-first-order-and-at-second-order-tree-level@1
  - synthesis.ghost-quanta-are-unnecessary-for-free-gauge-fields-and-forced-with-odd-parity-at-second-order@2
  - synthesis.gauge-change-of-the-photon-line-dresses-the-dirac-line-and-shifts-closed-loops@1
  - synthesis.imported-one-loop-integrals-and-pauli-villars-regulators@3
  proof: proof-main.tex
checked_by:
- kind: proof
  derivation: main
- kind: check
  ref: check.py::check_line_identity_of_the_cubic_vertex_and_its_longitudinal_defect
- kind: check
  ref: check.py::check_contracted_two_point_integrand_is_null_exactly_with_the_ghost_loop
- kind: check
  ref: check.py::check_logarithmic_coefficients_of_the_two_point_function
- kind: check
  ref: check.py::check_three_point_logarithms_and_the_slavnov_taylor_relation
- kind: check
  ref: check.py::check_colour_invariants_of_the_stored_gauge_bivectors
lineage:
  motivated_by:
  - synthesis.krein-form-premise-indefinite-inner-product-for-gauge-fields
  - synthesis.one-loop-running-coefficients-from-spacetime-algebra-spin-traces
  - synthesis.imported-perturbative-gauge-invariance-and-physical-unitarity-of-causal-yang-mills
extraction:
  open_problem: op.qft-non-abelian-gauge-fields
  note: >-
    Filed against op.qft-non-abelian-gauge-fields and op.qft-loops-and-renormalisation: the one-loop non-abelian
    step that the Krein-form premise (KF) names as not covered ("the non-abelian loops, where contracting the cubic
    vertex with its momentum leaves a term the abelian telescoping does not remove"). The result is a theorem about
    the one-loop expressions that the covariant rules define, Hypothesis (R) of the statement; it does not derive
    (R), which is the part of clause (K4) of (KF) that stays premised, and it has no assumes edge. (KF), the stored
    running coefficients and the stored one-loop electrodynamics are in lineage or cited by mention only, so that
    (KF) is not in the past cone: the comparison with the stored coefficients is made against literal values.
    Kill conditions registered before computing: (K1 of the run) transversality or the identity needs a ghost datum
    the store does not carry: did not fire, the ghost coupling and its oddness are the stored ones, and the sign of
    the ghost loop is the oddness; (a) the contracted integrand keeps a two-line term that is not a difference
    under the symmetries of the integration: did not fire, the one such term is odd under the exchange of the two
    lines; (b) the averages are not the known ones or the gauge loop alone is transverse: did not fire; (c) the
    invariants of the stored bivectors are not 2, 3, 0: did not fire; (d), (e) the ordinary-gauge route does not
    reproduce the stored coefficient, or the three-point logarithm is not minus two thirds: did not fire. Record of
    two errors of bookkeeping found and corrected before filing, each from the rules and not by matching: the
    quartic-cubic term first lacked the overall factor one half of the second-variation trace (it read -9/2), and
    the Dirac triangle first had the momenta of its lines in the wrong cyclic order (it read -1/3 at index 1/2).
    Prior art, not premises, cited from memory and not looked up in this session: L. D. Faddeev and V. N. Popov
    (1967); A. A. Slavnov (1972) and J. C. Taylor (1971), the identities; D. J. Gross and F. Wilczek (1973) and
    H. D. Politzer (1973), the coefficient; the per-diagram values 19/12, 11/6, 1/12, 1/6, 13/8, 9/4, 1/24, 1/2 as
    in the textbooks of Peskin and Schroeder (ch. 16), Pascual and Tarrach, and Muta. No novelty is claimed; new
    to the store are the integrand identity in the series' variables, the exact averages on a design, and the
    statement of which stored results need which identity. Not treated: gauge parameters other than one, the
    Dirac line's own self-energy and vertex with a gauge quantum, chiral couplings, scalar matter, mass terms in the
    logarithms, finite parts, two loops. Decisions for the maintainer: whether (KF)'s sentence on the non-abelian
    loops cites this result; whether the running-coefficients result cites it as the ordinary-gauge route; whether
    Hypothesis (R) should be an imported Fact (the standard one-loop formula) instead of a named hypothesis.
    Ledger: transport-absent.
---

## formal
Units and signature of the store; all quantities real. A gauge algebra with basis $T_{a}$, $[T_{a}, T_{b}] = f_{abc}T_{c}$, $f$ totally antisymmetric (the basis orthonormal for a positive ad-invariant form $h$), and on a simple ideal $-\mathrm{tr}(\mathrm{ad}_{a}\mathrm{ad}_{b}) = C\,h_{ab}$. A Dirac multiplet with values in a real module $W$ with generators $X_{a}$, $[X_{a}, X_{b}] = f_{abc}X_{c}$, of index $T$: $-\tfrac12\mathrm{tr}_{W}(X_{a}X_{b}) = T\,h_{ab}$. For three gauge quanta with polarisation vectors $u_{j}$ and incoming momenta $k_{j}$, $k_{1} + k_{2} + k_{3} = 0$, the cubic vertex of the stored first-order coupling (Theorem \claimref{synthesis.yang-mills-with-dirac-fermions-gauge-invariance-at-first-order-and-at-second-order-tree-level}) is
\[
V(1, 2, 3) = (u_{1}\cdot u_{2})\,(k_{1} - k_{2})\cdot u_{3} + (u_{2}\cdot u_{3})\,(k_{2} - k_{3})\cdot u_{1} + (u_{3}\cdot u_{1})\,(k_{3} - k_{1})\cdot u_{2} .
\]
\emph{Hypothesis (R), the covariant loop rules at gauge parameter one.} The one-loop functions of the gauge field are the terms of second and third order in a background $B$ of
\[
\tfrac12\mathrm{Tr}\ln K[B] - \mathrm{Tr}\ln M[B] - \mathrm{Tr}\ln D[B],
\]
$K[B]$ the second variation of the stored density $\tfrac12\langle F^{a}F^{a}\rangle_{0} + s\Psi$ of Theorem \claimref{synthesis.field-level-brst-differential-of-the-derived-gauge-fields-is-nilpotent}(v) at $\xi = 1$ (the auxiliary field at its value on solutions), $M[B]$ its Faddeev-Popov operator $\nabla\cdot(\nabla + g[B, \cdot\,])$, entering with the sign of odd quanta (Theorem \claimref{synthesis.ghost-quanta-are-unnecessary-for-free-gauge-fields-and-forced-with-odd-parity-at-second-order}(ii)), and $D[B]$ the Dirac operator of the multiplet; equivalently, the sums over contractions with the line $-u\cdot w/Q(k)$ for gauge quanta at every internal line, a ghost loop and a Dirac loop each with a minus sign. Functions with external ghosts are the corresponding sums of contractions. Integrands are written in the form after the Wick rotation of Fact \claimref{synthesis.imported-one-loop-integrals-and-pauli-villars-regulators}(ii), in which the tree form of the gauge field is $Q(k)\,u\cdot w$; identities (i) and (ii) are polynomial identities in scalar products and hold in every signature. Write $\ell$ for the loop momentum, $q = -(\ell + k)$, and $e_{c}$, $e^{c}$ for a frame and its reciprocal.
\begin{enumerate}
\item[(i)] \emph{(Line identity; proved.)} For $k + p + q = 0$ and any vectors $b$, $c$,
\[
V\bigl((k, k), (b, p), (c, q)\bigr) = \bigl(Q(q) - Q(p)\bigr)\,b\cdot c + (p\cdot b)(p\cdot c) - (q\cdot b)(q\cdot c) .
\]
The first term is the difference of the inverse lines of the other two legs at gauge parameter one, the pattern of the abelian line identity; the second is the difference of two products of ghost-vertex factors (the stored ghost coupling $f_{abc}(\nabla\bar c^{a}\cdot A^{b})c^{c}$ has vertex factor $p\cdot u$, $p$ the antighost's momentum). On null legs with $p\cdot b = q\cdot c = 0$ the right side vanishes.
\item[(ii)] \emph{(The contracted two-point integrand; proved.)} Under (R) the integrand of the two-point function of the gauge field, in units of $g^{2}C$, is
\[
\pi(u, w; \ell) = -\frac{\tfrac12\sum_{c, d}V\bigl((u, k), (e_{c}, \ell), (e_{d}, q)\bigr)\,V\bigl((w, k), (e^{c}, \ell), (e^{d}, q)\bigr)}{Q(\ell)\,Q(\ell + k)} + \frac{3\,u\cdot w}{Q(\ell)} + \rho\,\frac{((\ell + k)\cdot u)(\ell\cdot w)}{Q(\ell)\,Q(\ell + k)}, \qquad \rho = 1,
\]
the gauge loop, the quartic term and the ghost loop. Then, exactly,
\[
\pi(k, b; \ell) = h(\ell + k) - h(\ell) + w(\ell) - w(-\ell - k), \qquad h(\ell) = \frac{2\ell\cdot b - \tfrac54 k\cdot b}{Q(\ell)}, \quad w(\ell) = \frac{Q(k)\,(2\ell + k)\cdot b}{8\,Q(\ell)\,Q(\ell + k)},
\]
and $\pi(b, k; \ell) = \pi(k, b; -\ell - k) + 3(b\cdot k)\bigl(1/Q(\ell) - 1/Q(\ell + k)\bigr)$. For a general coefficient $\rho$ of the ghost loop the right side gains $(\rho - 1)\,((\ell + k)\cdot k)(\ell\cdot b)/(Q(\ell)Q(\ell + k))$, whose average in (iii) is $-\tfrac14(\rho - 1)Q(k)\,k\cdot b$. So under Hypothesis (Sh), that the integration is a linear functional invariant under translations and under the reflection $\ell \mapsto -\ell$ and defined on each term (the hypothesis of Theorem \claimref{synthesis.gauge-change-of-the-photon-line-dresses-the-dirac-line-and-shifts-closed-loops}(vi), with the reflection added), the two-point function of the gauge field is annihilated by its momentum on either slot, and the ghost loop with its stored coupling and sign is exactly what makes it so. On (Sh): $h$ is of degree $-1$ in $\ell$, so no integration with a cut-off in four dimensions has (Sh) on these terms; the stored scheme that has it is dimensional continuation (Fact \claimref{synthesis.imported-dimensional-regularisation-and-the-bmhv-gamma5}(iv)), and the stored subtraction at zero momentum is not available for massless lines. The Dirac loop, for a multiplet coupled through a vector current with one mass, is a shift difference by itself: with $S(p) = (p + m)/(Q(p) - m^{2})$ in $\Cl(1,3)$, $\langle b\,S(\ell + k)\,k\,S(\ell)\rangle_{0} = \langle b\,S(\ell)\rangle_{0} - \langle b\,S(\ell + k)\rangle_{0}$.
\item[(iii)] \emph{(Logarithmic coefficients of the two-point function; proved, the averages computed exactly.)} Let $\mathcal{A}$ be the average over the directions of $\ell$ of $Q(\ell)^{2}$ times the part of an integrand homogeneous of degree $-4$ in $\ell$ (symmetric integration, Fact \claimref{synthesis.imported-one-loop-integrals-and-pauli-villars-regulators}(ii)). Then
\[
\mathcal{A}(\text{gauge loop and quartic term}) = -\tfrac{19}{12}Q(k)\,u\cdot w + \tfrac{11}{6}(k\cdot u)(k\cdot w), \qquad \mathcal{A}(\text{ghost loop}) = -\tfrac{1}{12}Q(k)\,u\cdot w - \tfrac16(k\cdot u)(k\cdot w),
\]
neither annihilated by $k$, with sum $-\tfrac53\bigl(Q(k)\,u\cdot w - (k\cdot u)(k\cdot w)\bigr)$; the massless Dirac loop $4\langle\ell\,w\,(\ell + k)\,u\rangle_{0}/(Q(\ell)Q(\ell + k))$, in units of $g^{2}T$, has $\mathcal{A} = +\tfrac43\bigl(Q(k)\,u\cdot w - (k\cdot u)(k\cdot w)\bigr)$. With the cut-off integral of that Fact, the logarithmic part of the two-point function is
\[
\frac{g^{2}}{16\pi^{2}}\Bigl(-\tfrac53 C + \tfrac43 T\Bigr)\bigl(Q(k)\,u\cdot w - (k\cdot u)(k\cdot w)\bigr)\ln L ,
\]
$L$ the squared cut-off: $G_{2} = -\tfrac53C + \tfrac43T$ in the units used below. At $C = 0$ this is the coefficient $e^{2}/(12\pi^{2})$ per Dirac field of the stored one-loop electrodynamics (\claimref{synthesis.one-loop-qed-in-the-spacetime-algebra}, clause (2)).
\item[(iv)] \emph{(Three quanta, the ghost functions and the Slavnov-Taylor relation of the logarithms; proved, the averages computed exactly; the symmetric colour part of the Dirac triangle by the orientation argument.)} Under (R), in the same units and relative to the tree functions, the logarithmic parts are: for three gauge quanta, a multiple of the tree vertex $f_{abc}V$, with coefficient $V_{3} = \bigl(\tfrac{13}{8} - \tfrac94 - \tfrac{1}{24}\bigr)C + \tfrac43T = -\tfrac23C + \tfrac43T$ (triangle of gauge lines, the three terms with one quartic and one cubic vertex, ghost triangles; Dirac triangles); for the ghost two-point function $Gh_{2} = -\tfrac12C$; for the ghost vertex $GhV = \bigl(\tfrac18 + \tfrac38\bigr)C = \tfrac12C$ (the term with three ghost vertices and the term with the cubic vertex). Hence
\[
V_{3} - G_{2} = GhV - Gh_{2} = C :
\]
the coupling read from three gauge quanta and the coupling read from the ghost vertex have the same logarithm (the one-loop Slavnov-Taylor relation $Z_{1}/Z_{3} = \tilde Z_{1}/\tilde Z_{3}$ of the renormalisation constants), where the abelian relation $Z_{1} = Z_{2}$ would give zero on both sides. The Dirac parts cancel on the left.
\item[(v)] \emph{(The running coefficient; computed, its reading argued.)} The coupling at scale $\mu$ read from the ghost vertex, $g\,(1 + (GhV - Gh_{2} - \tfrac12G_{2})\tfrac{g^{2}}{16\pi^{2}}\ln(L/\mu^{2}))$, gives $\mu\,dg/d\mu = b\,g^{3}/(16\pi^{2})$ with
\[
b = -2\bigl(GhV - Gh_{2} - \tfrac12G_{2}\bigr) = -\tfrac{11}{3}C + \tfrac43T ,
\]
and the three-quantum vertex gives the same by (iv). These are the weights $-\tfrac{10}{3} - \tfrac13$ per unit of $C$ and $\tfrac43$ per unit index for a Dirac field that Theorem \claimref{synthesis.one-loop-running-coefficients-from-spacetime-algebra-spin-traces}(2) obtains in the background Feynman gauge from the imported heat-kernel coefficient; here the two-point function alone gives $-\tfrac53C$, and the remaining $-2C$ is the ghost sector.
\item[(vi)] \emph{(The stored algebra; computed.)} For the twelve bivectors of Theorem \claimref{synthesis.field-level-brst-differential-of-the-derived-gauge-fields-is-nilpotent}(i), with $\kappa_{ab} = -\langle T_{a}T_{b}\rangle_{0}$: on the weak block $-\mathrm{tr}(\mathrm{ad}\,\mathrm{ad}) = 2h$ and the doublet (the even elements of the algebra of $e_{0}, e_{1}, e_{2}$ under left multiplication) has $T = \tfrac12$, with $h = 4\kappa$; on the colour block $-\mathrm{tr}(\mathrm{ad}\,\mathrm{ad}) = 3h$ and the triplet (the vectors $e_{3}, \dots, e_{8}$ under the commutator) has $T = \tfrac12$, with $h = 8\kappa$; on the centre it is zero. So $C = 2, 3, 0$ and the gauge parts of (v) are $-\tfrac{22}{3}$, $-11$, $0$. In any basis $\mathrm{tr}(\mathrm{ad}_{a}\mathrm{ad}_{b}\mathrm{ad}_{c}) = \tfrac12 f_{bc}{}^{e}\,\mathrm{tr}(\mathrm{ad}_{a}\mathrm{ad}_{e})$, the identity that makes every colour factor of (iv) a multiple of $C f_{abc}$.
\end{enumerate}
\emph{Reading (argued): which stored results need which identity.} (1) The abelian line identity (the Ward-Takahashi identity of \claimref{synthesis.one-loop-qed-in-the-spacetime-algebra}, clause (4)) serves every closed Dirac loop with gauge quanta attached, here too: the Dirac loop of (ii). (2) The stored non-abelian one-loop numbers (the running coefficients, the gauge terms of the rung-field quartics, the gauge parts of the slot-module coefficients, the quartet in the induced coefficient) are determinants or zero-point sums in the background Feynman gauge; what they need is the gauge invariance of the background functional, an identity of abelian type under which the two-point function alone fixes the coupling, and the count of ghost modes; none needs the Slavnov-Taylor relation. (3) The Slavnov-Taylor relation (iv), with (i) and (ii), is what an ordinary covariant gauge needs, the setting of clause (K4) of Premise \claimref{synthesis.krein-form-premise-indefinite-inner-product-for-gauge-fields} and of the imported causal construction (Fact \claimref{synthesis.imported-perturbative-gauge-invariance-and-physical-unitarity-of-causal-yang-mills}): there the two-point function is not enough, and (v) shows the two routes agree. What this does not give: (R) itself, which stays the premised part of (K4); gauge parameters other than one; the Dirac line's self-energy and vertex with a gauge quantum; finite parts. \emph{Scope against the series' content.} The Dirac loop here is coupled through a vector current with one mass. For massless chiral fields the logarithm is half the Dirac one per Weyl field with its own index (\claimref{synthesis.one-loop-qed-in-the-spacetime-algebra}, clause (2)), and in dimensional continuation, the scheme that realises (Sh), a chiral loop is transverse only after the stored finite counterterms (\claimref{synthesis.chiral-abelian-loops-with-i4-as-the-bmhv-gamma5-need-finite-symmetry-restoring-counterterms}); with masses that do not commute with the generators the Dirac loop is not transverse (not proved here; the defect is quantified in the first-order result on chiral couplings filed with this one, its clause (iv)). The identities are those of the unbroken directions: for the massive vectors in the 't Hooft-Feynman gauge the two-point function is not transverse and the identity involves the Goldstone functions, which are not treated, nor is any scalar matter. Transport-absent.

## technical
The Krein-form premise names the non-abelian loops as the place where the abelian Ward argument stops: contracting the cubic vertex of three gauge quanta with its own momentum does not give a difference of inverse lines only. This result does the one-loop step in the ordinary covariant gauge at gauge parameter one, for the expressions that the covariant rules define (second-variation determinants of the stored density, with the ghost determinant entering with the sign of odd quanta).

The contraction of the cubic vertex is the abelian difference plus a longitudinal defect, and the defect is a difference of products of ghost-vertex factors. In the two-point function, contracting the integrand of the gauge loop, the quartic term and the ghost loop with the external momentum gives exactly a shift difference plus a term odd under the exchange of the two lines, so it integrates to zero under any translation- and reflection-invariant integration; with any other coefficient of the ghost loop a term remains whose logarithm is not zero. The logarithmic coefficients are exact averages over directions, computed on the 24 roots of $D_{4}$ (a design of strength five): the gauge loop alone and the ghost loop alone are not transverse, their sum is, with coefficient $-5/3$ per unit of the adjoint invariant, and a Dirac field coupled through a vector current adds $+4/3$ per unit index; the identities are those of the unbroken directions.

For three gauge quanta the logarithm is $-2/3$ of the tree vertex, for the ghost two-point function $-1/2$, for the ghost vertex $+1/2$; so the coupling read from three gauge quanta and from the ghost vertex agree, the one-loop Slavnov-Taylor relation of the renormalisation constants, and the running coefficient is $-11/3$ per unit of the adjoint invariant plus $4/3$ per Dirac field, the stored background-gauge value. On the stored bivector algebra the adjoint invariants are 2, 3 and 0. The stored non-abelian one-loop numbers are background-gauge determinants and need only the background identity; the Slavnov-Taylor relation is what the ordinary covariant gauge of the premise needs. The loop rules themselves stay premised. Ledger: transport-absent.

## lay
In the theory of the strong and weak forces the force carriers interact with each other, and calculations add fictitious particles called ghosts. For light, a simple identity guarantees that quantum corrections keep the photon massless and the charge well defined. For the strong and weak forces that identity fails at a precise place.

This result works out the first quantum correction to a force carrier's propagation. The carriers' own loop breaks the required property; the ghost loop repairs it exactly, provided the loop integrals are defined in a way that respects shifts of the loop momentum, as dimensional continuation does, and only with the coupling and sign the series already stores. It then shows that two different ways of measuring the strength of the force, from three force carriers meeting or from a ghost emitting a carrier, change with energy in the same way. That agreement is the replacement for the simple identity of light.

The resulting rate of change of the force's strength with energy is the known one, which makes the strong force weaker at high energy, and agrees with the value the series had obtained by a different method. The rules for computing with loops are assumed, not derived.

## one-liner
Under the covariant one-loop rules at gauge parameter one (hypothesis), the gauge-field two-point integrand contracted with its momentum is $h(\ell + k) - h(\ell) + w(\ell) - w(-\ell - k)$ exactly with the stored ghost loop (not without it), zero under a shift- and reflection-invariant integration (hypothesis); the logarithms are (massless gauge fields, Dirac fields coupled through a vector current) $-\tfrac53C + \tfrac43T$ (transverse), $V_{3} = -\tfrac23C + \tfrac43T$, $Gh_{2} = -\tfrac12C$, $GhV = \tfrac12C$, so $V_{3} - G_{2} = GhV - Gh_{2}$ and $b = -\tfrac{11}{3}C + \tfrac43T$.
