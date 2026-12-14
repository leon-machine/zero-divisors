---
id: synthesis.broken-phase-one-loop-slavnov-taylor-identity-of-the-two-doublets-in-the-thooft-feynman-gauge
kind: claim
version: 1
title: 'Broken-phase one-loop Slavnov-Taylor identity of the two doublets, ''t Hooft-Feynman gauge'
status: proved
region: synthesis
subject: quantum-fields
tags: [gauge-fields, symmetry-breaking, chirality, recovers-known-physics]
proposed_by:
  kind: ai
  session: 2026-12-09-three-gaps
ai_involved: 'yes'
credit:
- name: Leon Butler
  role: direction
- name: Claude Fable 5.2
  role: proposal, proof and drafting
  source: run 2026-12-09-three-gaps
review: draft
about:
- obj.field-theory.single-algebra-field
derivations:
- name: main
  uses:
  - synthesis.field-level-brst-of-the-two-doublets-and-the-thooft-feynman-gauge@1
  - synthesis.one-loop-gauge-field-self-energy-at-gauge-parameter-one-ghost-loop-and-slavnov-taylor-logarithms@1
  - synthesis.chiral-couplings-at-first-order-goldstone-couplings-from-the-masses-and-vector-like-massless-fields@1
  - synthesis.rung-field-d-term-action-and-tree-masses-on-the-lift-locus@6
  - synthesis.linear-rung-field-has-a-neutral-normal-pair-in-the-scalon-sum@5
  proof: proof-main.tex
checked_by:
- kind: proof
  derivation: main
- kind: check
  ref: check.py::check_two_doublets_d_term_valley_and_spectrum
- kind: check
  ref: check.py::check_bosonic_identity_at_a_point_of_the_valley
- kind: check
  ref: check.py::check_vector_mixing_and_scalar_pieces_and_the_ghost_loops
- kind: check
  ref: check.py::check_tadpole_formula_flat_direction_and_family_point
- kind: check
  ref: check.py::check_extended_potential_at_the_family_point
- kind: check
  ref: check.py::check_dirac_loops_of_a_doublet_and_the_free_yukawa_couplings
- kind: check
  ref: check.py::check_axial_defect_cancels_against_the_mixing_and_goldstone_functions
lineage:
  motivated_by:
  - synthesis.krein-form-premise-indefinite-inner-product-for-gauge-fields
  - synthesis.quartet-homotopy-makes-gluon-and-massive-vector-physical-states-positive-at-every-number-of-quanta
extraction:
  open_problem: op.qft-non-abelian-gauge-fields
  note: >-
    Filed against op.qft-non-abelian-gauge-fields and op.qft-loops-and-renormalisation: the one-loop identity of the
    massive vectors that the stored one-loop result for the unbroken directions names as not treated ("for the
    massive vectors in the 't Hooft-Feynman gauge the two-point function is not transverse and the identity involves
    the Goldstone functions"), with the stored two doublets, their D-term potential and chiral Dirac loops. The
    result is a theorem about the one-loop expressions that the covariant rules define, Hypothesis (R), under the
    integration Hypothesis (Sh); it derives neither, and has no assumes edge. The Krein-form premise is in lineage
    only. Kill conditions registered before computing. E1 (the identity needs a scalar-sector coupling that the
    stored rung field does not fix): did not fire for the identity. The Dirac part needs the equivariance (Y) of
    the Yukawa map and nothing of the pattern; the bosonic part holds for every invariant potential, the pure
    D-term included. What the sharpened E1(b) found is a statement beside the identity: for the pure D-term the
    tadpole has a nonzero component along the flat normal direction at every valley point with both doublets
    nonzero, and with both family couplings also at the family point, so the tree point is then not the one-loop
    stationary point and the form of the identity for connected functions (a line of zero mass at zero momentum)
    is not defined; the form stated here, with the tadpole explicit, is. E1' (a nonzero normal-form coefficient
    with the stored ghost coupling and signs): did not fire. E1'' (the bosonic and Dirac parts close only
    together): did not fire, each closes alone. Record of two errors found and corrected before filing, each
    from the rules and not by matching: the external leg was first taken with the scalar part of the opposite
    sign (the direction of the gauge-fixing function carried to a leg of opposite momentum is the gauge
    direction), and a conversion of polynomials to invariants had two exponents interchanged. Prior art, not
    premises, cited from memory and not looked up in this session: G. 't Hooft (1971) and K. Fujikawa, B. W. Lee
    and A. I. Sanda (1972), the gauge; A. A. Slavnov (1972), J. C. Taylor (1971), B. W. Lee and J. Zinn-Justin
    (1972), C. Becchi, A. Rouet and R. Stora (1975), the identities; the one-loop form with the Goldstone
    functions as in the reviews of the electroweak one-loop corrections (M. Boehm, H. Spiesberger and W. Hollik
    1986; A. Denner 1993). No novelty is claimed; new to the store are the statement in the series' variables,
    the normal form with exact coefficients for the stored D-term, the explicit tadpole term, and the statement
    of what the Dirac part needs. Not treated: gauge parameters other than one, the identities with one
    contracted leg, three-point functions, finite parts, the regularisation of chiral loops beyond (Sh)
    (the stored finite counterterms of the dimensional continuation), colour (a spectator here), two loops.
    The postulates of the past cone enter through the pins that define the doublets and the D-term potential and
    are used by no clause; (i) holds for every invariant potential.
    Decisions for the maintainer: whether (KF)'s item on the two doublets cites this result; whether the stored
    one-loop result's scope sentence cites it; whether Hypothesis (R) should be one named hypothesis entity for
    both. Ledger: transport-absent.
---

## formal
Units and signature of the store. \emph{Setting.} A gauge algebra with basis $T_{a}$ orthonormal for the form of the kinetic term, $[T_{a}, T_{b}] = f_{abc}T_{c}$, $f$ totally antisymmetric, couplings absorbed; a real scalar multiplet $\phi$ with inner product $\ip{\cdot}{\cdot}$ and antisymmetric generators $\theta_{a}$, $[\theta_{a}, \theta_{b}] = f_{abc}\theta_{c}$; an invariant polynomial potential $V$ with a stationary point $v$; $\phi = v + h$, $W_{a} = \theta_{a}v$, $M^{2}_{ab} = \ip{W_{a}}{W_{b}}$, $M_{s}^{2} = \mathrm{Hess}\,V(v) + \sum_{a}W_{a}W_{a}^{\mathsf T}$. The density, the differential and the gauge fixing are those of Theorem \claimref{synthesis.field-level-brst-of-the-two-doublets-and-the-thooft-feynman-gauge} at $\xi = 1$ in this normalisation: $\mathcal{L} = \tfrac12\langle F^{a}F^{a}\rangle_{0} + \tfrac12\ip{D\phi}{D\phi} - V - \tfrac12 F_{a}F_{a} + \mathcal{L}_{\mathrm{gh}}$, $D\phi = \nabla h + A^{a}\theta_{a}(v + h)$, $F_{a} = \nabla\cdot A^{a} - \ip{W_{a}}{h}$, ghost operator $\mathsf{M}c = F(\delta_{c})$ with $\delta_{c}A^{a} = \nabla c^{a} + f_{abc}A^{b}c^{c}$, $\delta_{c}h = -c^{a}\theta_{a}(v + h)$. The \emph{stored model}: the two doublets of that theorem, even elements $\phi_{1}, \phi_{2}$ of $\Cl(3,0)$ with the weak bivectors on the left and hypercharge $\tfrac12 e_{12}$ on the right ($\theta_{1,2,3} = g\,T_{j}\,\cdot$, $\theta_{4} = \tfrac12 g'\,\cdot\,e_{12}$), and the D-term potential of Theorem \claimref{synthesis.rung-field-d-term-action-and-tree-masses-on-the-lift-locus} on the linear field of \claimref{synthesis.linear-rung-field-has-a-neutral-normal-pair-in-the-scalon-sum}, with $\phi_{1} = \alpha$, $\phi_{2}$ the conjugate of $\beta$ and the complex structure $J\phi = \phi e_{12}$: $V_{D} = \tfrac12 g^{2}\sum_{j}\mu_{j}^{2} + \tfrac12 g'^{2}(\mu_{Y} - \zeta)^{2}$, $\mu_{j} = \tfrac12\ip{\phi_{1}}{JT_{j}\phi_{1}} - \tfrac12\ip{\phi_{2}}{JT_{j}\phi_{2}}$, $\mu_{Y} = \tfrac14(|\phi_{1}|^{2} - |\phi_{2}|^{2})$, for which $\sum_{j}\mu_{j}^{2} = \tfrac14(\mathsf{N}^{2} - |Q|^{2})$.

\emph{Hypothesis (R), the covariant one-loop rules at gauge parameter one}, as in \claimref{synthesis.one-loop-gauge-field-self-energy-at-gauge-parameter-one-ghost-loop-and-slavnov-taylor-logarithms} with the scalars added: the one-loop functions are the terms of first and second order in a background of
\[
\Gamma_{1} = \tfrac12\Tr\ln K - \Tr\ln\mathsf{M} - \Tr\ln\mathsf{D},
\]
$K$ the second variation of the gauge-fixed bosonic action, $\mathsf{M}$ the ghost operator, $\mathsf{D}$ the Dirac operator. \emph{Hypothesis (Sh)}: the integration over the loop momentum $\ell$ is a linear functional, defined on each term, invariant under translations and under $\ell \mapsto -\ell$. Write $\simeq$ for equality modulo differences $t(\ell + k) - t(\ell)$ and terms odd under $\ell \mapsto -\ell$. Bosonic integrands are written in the rotated form (each derivative on a leg is the leg's incoming momentum; lines $1/(Q(\ell) + m^{2})$; the form after the Wick rotation of Fact \claimref{synthesis.imported-one-loop-integrals-and-pauli-villars-regulators}(ii)), with $s = Q(k)$, $\mathsf{A}(m) = 1/(Q(\ell) + m^{2})$, $\mathsf{B}(m, n) = 1/((Q(\ell) + m^{2})(Q(\ell + k) + n^{2}))$, $m^{2}$, $n^{2}$ running over the eigenvalues of $M^{2}$ and $M_{s}^{2}$ with spectral projectors $P_{m}$, $P^{s}_{m}$. The \emph{gauge-direction leg} of momentum $p$ in the direction $a$ is $g_{a}(p)$: the vector $A^{a}$ with polarisation $p$ together with the scalar $-W_{a}$ (the direction $\delta_{c}$ at the vacuum). $\Pi(X, Y)$ is the second-order term of $\Gamma_{1}$ in two legs (all one-particle-irreducible terms, the whole matrix of scalar functions), $T(Z)$ the first-order term in a constant scalar $Z$ (the tadpole).
\begin{enumerate}
\item[(i)] \emph{(The identity; proved under (R) and (Sh).)} For every pair of gauge directions, the bosonic and ghost loops satisfy
\[
\Pi\bigl(g_{a}(k), g_{b}(-k)\bigr) + T(\theta_{a}\theta_{b}v) \simeq 0 ,
\]
that is $-k^{\mu}k^{\nu}\Pi^{AA}_{\mu\nu,ab} - k^{\mu}\Pi^{Ah}_{\mu a}(W_{b}) + k^{\nu}\Pi^{hA}_{\nu b}(W_{a}) + \Pi^{hh}(W_{a}, W_{b}) + T(\theta_{a}\theta_{b}v) \simeq 0$, the vector function contracted twice, the vector-scalar mixing and the whole scalar matrix on the Goldstone directions, for every invariant $V$ and every stationary $v$, with
\[
T(Z) = \sum_{m}\mathsf{A}(m)\Bigl[\tfrac32\,\tr\bigl(P_{m}\,\partial_{Z}M^{2}\bigr) + \tfrac12\,\tr\bigl(P^{s}_{m}\,V'''(Z)\bigr)\Bigr], \qquad (\partial_{Z}M^{2})_{ab} = \ip{W_{a}}{\theta_{b}Z} + \ip{W_{b}}{\theta_{a}Z} .
\]
The tadpole has no component on a vector; $\theta_{a}\theta_{b}v$ enters only through its part orthogonal to the Goldstone directions when $M_{s}^{2}$ is invertible, and then (i) is the statement that the one-loop two-point function of the gauge-fixing functions $F_{a}$, $F_{b}$ vanishes (connected functions, the tadpole attached through the scalar line at zero momentum).
\item[(ii)] \emph{(The stored model; computed exactly.)} For the pure D-term the stationary neutral points form a valley: $v = (v_{1}, v_{2})$ (the scalar parts of the two doublets) is stationary for $\zeta = (g^{2} + g'^{2})(v_{1}^{2} - v_{2}^{2})/(4g'^{2})$; the vectors have squared masses $0$, $M_{W}^{2} = \tfrac14 g^{2}(v_{1}^{2} + v_{2}^{2})$ (twice), $M_{Z}^{2} = \tfrac14(g^{2} + g'^{2})(v_{1}^{2} + v_{2}^{2})$, and the eight scalars $M_{W}^{2}$ (four: two Goldstone modes and the charged pair), $M_{Z}^{2}$ (two) and $0$ (two: the normal pair, the valley direction $(v_{2}, v_{1})$ and its partner $(Jv_{2}, -Jv_{1})$ (the $J$-partner in the variables $\alpha$, $\beta$)). At $g = \tfrac35$, $g' = \tfrac45$, $v = (1, 2)$ ($M_{W}^{2} = \tfrac{9}{20}$, $M_{Z}^{2} = \tfrac54$), for all ten pairs of the four directions, after the line identities, one shift and the reflection every coefficient of $\mathsf{B}(m, n)$ and the constant vanish identically in $s$, and the one-line remainder is $-T(\theta_{a}\theta_{b}v)$:
\[
\Pi(g_{W}, g_{W}) \simeq -\tfrac{81}{2000}\mathsf{A}(0) + \tfrac{81}{250}\mathsf{A}(M_{W}) + \tfrac{981}{2000}\mathsf{A}(M_{Z}), \qquad \Pi(g_{Z}, g_{Z}) \simeq -\tfrac{9}{80}\mathsf{A}(0) + \tfrac{9}{10}\mathsf{A}(M_{W}) + \tfrac{109}{80}\mathsf{A}(M_{Z}),
\]
equal to $\tfrac14 g^{2}\,T(v)$ and $\tfrac14(g^{2} + g'^{2})\,T(v)$, $T(v) = -\tfrac{9}{20}\mathsf{A}(0) + \tfrac{18}{5}\mathsf{A}(M_{W}) + \tfrac{109}{20}\mathsf{A}(M_{Z})$; the photon pair and the photon-$Z$ pair are $\simeq 0$. The pieces do not vanish separately: for the $Z$ pair the coefficient of $s\,\mathsf{B}(M_{W}, M_{W})$ is $-\tfrac{63}{250}$ from the vector function (with its ghost loop), $+\tfrac{351}{500}$ from the two mixing functions and $-\tfrac{9}{20}$ from the scalar matrix; for the $W$ pair the coefficient of $\mathsf{B}(M_{W}, M_{Z})$ at $s^{0}$ is $-\tfrac{4392}{15625}$, $+\tfrac{8784}{15625}$, $-\tfrac{4392}{15625}$. Without the ghost loops the $Z$ pair keeps $\bigl(\tfrac{81}{800} + \tfrac{81}{500}s + \tfrac{81}{1250}s^{2}\bigr)\mathsf{B}(M_{W}, M_{W})$ and the photon pair $\tfrac{72}{625}s^{2}\,\mathsf{B}(M_{W}, M_{W})$. The same holds for the stored extension $V_{D} + W(\mathsf{N}) + k_{8}\operatorname{Re}Q^{2} + k_{10}|Q|^{2}$ at the family point $v = (0, 2)$ with $W = \tfrac13\mathsf{N} + \tfrac17\mathsf{N}^{2}$, $k_{8} = \tfrac15$, $k_{10} = \tfrac23$ (seven distinct masses, the stored tree formulas).
\item[(iii)] \emph{(Dirac loops; proved.)} In $\Cl(2,3)$ with the chirality vector $e$ and the stored Dirac line $S(\ell) = (\ell - M)^{-1}$ of \claimref{synthesis.chiral-couplings-at-first-order-goldstone-couplings-from-the-masses-and-vector-like-massless-fields} (integrands in the form of that result, $D = Q(\ell) - m^{2}$), let $\mathcal{T}_{a} = V_{a} + A_{a}e$ represent the gauge algebra on a Dirac multiplet, $\rev{\mathcal{T}}_{a} = V_{a} - A_{a}e$, and let the scalars couple through a linear map $\mathsf{Y}$ into insertions $S + Pe$. \emph{Hypothesis (Y), equivariance}: $\mathsf{Y}(\theta_{a}\phi) = \rev{\mathcal{T}}_{a}\mathsf{Y}(\phi) - \mathsf{Y}(\phi)\mathcal{T}_{a}$ and $\mathsf{Y}(v) = M$, a real diagonal mass matrix. Then the vertex of the gauge-direction leg is an inverse-line difference, $G_{a} = k\,\mathcal{T}_{a} + \mathsf{Y}(W_{a}) = S^{-1}(\ell + k)\mathcal{T}_{a} - \rev{\mathcal{T}}_{a}S^{-1}(\ell)$ (the Goldstone couplings of the stored result), and with $\tr$ the part of grades $0$ and $5$ of the trace over the multiplet,
\[
\tr\bigl[G_{a}S(\ell)G_{b}'S(\ell + k)\bigr] + \tr\bigl[S(\ell)\,\mathsf{Y}(\theta_{a}\theta_{b}v)\bigr] = t(\ell + k) - t(\ell) + f_{abc}\,\tr\bigl[k\,\mathcal{T}_{c}S(\ell)\bigr], \qquad t(\ell) = \tr\bigl[(\mathsf{Y}(W_{a}) + k\,\mathcal{T}_{a})\mathcal{T}_{b}S(\ell)\bigr],
\]
exactly, $G_{b}' = -k\,\mathcal{T}_{b} + \mathsf{Y}(W_{b})$; the last term is odd in $\ell$; and $\tr[S(\ell)\mathsf{Y}(W_{a})] = 0$ for every $\ell$. So the Dirac loops satisfy (i) by themselves, and the only couplings that enter are $\mathsf{Y}(W_{a})$ and $\mathsf{Y}(\theta_{a}\theta_{b}v)$, both fixed by $M$ and the generators. On the stored doublets with a quark-like doublet (left doublet, two right singlets, masses $3$ and $\tfrac12$) the maps satisfying the equivariance form a space of dimension $16$ and those with the given masses an affine space of dimension $8$ (computed); the identity holds on all of it, and the free couplings change only the couplings of the other scalars.
\item[(iv)] \emph{(The axial defect; proved.)} For one field of mass $m$ with $\mathcal{T} = v + ae$ (so $\mathsf{Y}(W) = -2am\,e$, $\mathsf{Y}(\theta W) = 4a^{2}m$), with $D' = Q(\ell + k) - m^{2}$ and four times the scalar part as trace, the four pieces of (iii) times $DD'$ are
\[
-2(v^{2} + a^{2})\bigl((D' - D)^{2} - Q(k)(D + D')\bigr) + 8a^{2}m^{2}Q(k), \qquad -8a^{2}m^{2}Q(k)\ \text{(each mixing function)}, \qquad 8a^{2}m^{2}\bigl(Q(k) - D - D'\bigr) :
\]
the two-line term $8a^{2}m^{2}Q(k)/(DD')$ of the vector function, the defect $-8a^{2}m^{2}$ of the stored result contracted on its second slot, is cancelled by the two mixing functions against the Goldstone function, $8 - 8 - 8 + 8 = 0$, and the one-line remainder $-8a^{2}m^{2}(1/D + 1/D')$ by the tadpole $16a^{2}m^{2}/D$.
\item[(v)] \emph{(The expansion point; computed, the reading argued.)} At the instance of (ii) the tadpole along the valley direction $(v_{2}, v_{1})$ is $\tfrac{72}{25}\mathsf{A}(M_{W}) + 4\mathsf{A}(M_{Z}) \ne 0$ and $\theta_{W}\theta_{W}v = -\tfrac14 g^{2}v$ has the component $-\tfrac{9}{25}$ on it; at the family point $v_{1} = 0$ both vanish for the bosonic loops (the reflection $\phi_{1} \mapsto -\phi_{1}$). \emph{Reading.} (i) is an identity at the tree point $v$, which must be named: a point of the valley. For the pure D-term the tree point is not the one-loop stationary point when $v_{1}v_{2} \ne 0$, nor at the family point once the Dirac couplings break the reflection (a doublet with both members massive there needs both family couplings, \claimref{synthesis.one-loop-closure-of-the-rung-field-d-term-action-and-the-two-family-couplings}, clause (i), whose clause (iv)(a) is the logarithmic form of the same slope); the form of the identity for connected functions then has a line of zero mass at zero momentum and is not defined, while (i) holds. The valley is the normal pair of the stored linear field.
\end{enumerate}
\emph{Not claimed.} (R) and (Sh) themselves; the identities with one contracted leg and for three legs; gauge parameters other than one; finite parts and any regularisation of the chiral loops beyond (Sh): for the Dirac part (Sh) is an assumption that the stored dimensional continuation with $I_{4}$ as the chirality element does not meet without its finite symmetry-restoring counterterms (\claimref{synthesis.chiral-abelian-loops-with-i4-as-the-bmhv-gamma5-need-finite-symmetry-restoring-counterterms}); a renormalised form at the pure D-term point, which needs a counterterm outside the D-term form (the closure result just cited); the existence of the interacting charge, which Premise \claimref{synthesis.krein-form-premise-indefinite-inner-product-for-gauge-fields} still asserts. Transport-absent.

## technical
The stored one-loop result for gauge fields treats the unbroken directions, where the two-point function is transverse. For the massive vectors in the 't Hooft-Feynman gauge it is not: the identity joins the vector function contracted twice with its momentum, the mixing of the vector with the scalars, the scalar two-point matrix on the Goldstone directions, and the tadpole. This result states and proves that identity for the expressions the covariant one-loop rules define, under an integration invariant under shifts and reflection of the loop momentum.

The proof for the bosonic and ghost loops is general. Gauge invariance of the action, differentiated once and twice, turns the variation of the one-loop functional along a gauge direction into traces that cancel, up to one term proportional to the first derivative of the action at the background; on a second gauge-direction leg at a stationary point that term vanishes. What remains is the two-point function on two gauge-direction legs plus the tadpole on the second variation of the vacuum. For the stored two doublets with the D-term potential the identity is also computed from the diagrams, in exact arithmetic: every contracted integrand is reduced to two-line terms, one-line terms and a constant; all two-line terms and the constant cancel among the vector, mixing, scalar and ghost loops, and the one-line remainder is the tadpole term. The pieces are separately nonzero and the ghost loops are needed.

For Dirac loops with chiral generators the vertex of the gauge-direction leg is a difference of inverse lines once the Goldstone couplings are those fixed by the masses, so the loop telescopes. The axial defect of the vector function, eight times the squared axial coupling times the squared mass, is cancelled by the mixing functions and the Goldstone function, and the leftover one-line term by the tadpole. Only the equivariance of the Yukawa map enters, not its pattern.

For the pure D-term the neutral stationary points form a valley, the stored normal pair. The tadpole along the valley is not zero, so the tree point is in general not the one-loop stationary point; the identity is stated at the tree point with the tadpole explicit. Standard physics in the series' variables. Ledger: transport-absent.

## lay
When a force carrier has a mass, as the W and Z particles do, the bookkeeping that keeps unphysical parts of the theory out of predictions becomes more involved. For light, a simple rule says that quantum corrections to its propagation vanish when probed along its direction of travel. For the W and Z that rule fails by itself. It is replaced by a balance between four things: the correction to the force carrier, the correction to its companion particle, the correction that turns one into the other, and a shift of the background field.

This result works out that balance at the first level of quantum corrections for the two Higgs-like fields of the series, with the particular energy function the series stores for them, and with matter particles whose left-handed and right-handed halves feel the weak force differently. The balance holds exactly. An earlier result had found a leftover term in the matter contribution; here it is seen to be cancelled by the companion particle's contributions, with nothing left to choose.

One caution comes out. With the stored energy function alone, the background field has a direction along which it can slide at no cost, and quantum corrections push it along that direction. So the starting point of the calculation has to be named, and it is in general not where the corrected theory settles. This is textbook physics written in the series' algebra, and the rules for computing loops are assumed, not derived.

## one-liner
Standard, in the series' variables: under the covariant one-loop rules at gauge parameter one and a shift- and reflection-invariant integration (hypotheses), for every invariant potential and stationary point $\Pi(g_{a}(k), g_{b}(-k)) + T(\theta_{a}\theta_{b}v) \simeq 0$ on gauge-direction legs (vector with polarisation $k$ and scalar $-\theta_{a}v$), computed exactly for the two doublets with the stored D-term; Dirac loops with chiral generators satisfy it alone given an equivariant Yukawa map, the axial defect cancelling as $8 - 8 - 8 + 8$; for the pure D-term the tadpole along the flat valley is nonzero.
