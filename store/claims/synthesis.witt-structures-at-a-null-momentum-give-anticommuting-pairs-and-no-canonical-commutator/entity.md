---
id: synthesis.witt-structures-at-a-null-momentum-give-anticommuting-pairs-and-no-canonical-commutator
kind: claim
version: 1
title: 'The photon line as the annihilators of one anticommuting pair of the even algebra'
status: proved
region: synthesis
subject: quantum-fields
tags: [ladder-pairs, car-algebra, null-directions, no-go]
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
- obj.field-theory.single-algebra-field
- obj.transport.obstruction-types
derivations:
- name: main
  uses:
  - singularity.pseudo-inverse-identities-hyperbolic-atom@4
  - one-relation.two-presentations@5
  - field-theory.second-quantisation@6
  - field-theory.fock-space-maxwell-modes@5
  - synthesis.free-first-order-gravitational-curvature-is-the-helicity-two-field-with-one-line-per-null-momentum@1
  - field-theory.no-canonical-commutation-relations-tower@3
  - transport.totality@3
  - synthesis.helicity-one-pair-modes-on-a-null-generator-are-quasi-spins@1
  proof: proof-main.tex
checked_by:
- kind: proof
  derivation: main
- kind: check
  ref: check.py::check_even_algebra_is_one_pair_with_the_photon_line_as_its_annihilators
- kind: check
  ref: check.py::check_helicity_two_maps_have_no_scalar_bracket
- kind: check
  ref: check.py::check_scope_of_the_statement_that_no_commutator_is_a_number
- kind: check
  ref: check.py::check_normalisation_of_the_reciprocal_of_a_null_momentum
lineage:
  motivated_by:
  - synthesis.premise-canonical-pair-on-the-two-null-directions
  - synthesis.premise-tt-reduced-to-free-field-states-of-positive-norm-on-the-free-first-order-curvature
  - rungs.fact-null-momenta-invite-one-rung
  - synthesis.mass-shell-as-the-zero-divisor-locus-of-the-momentum-symbol-types-n-and-p-and-the-powers-of-one-line
extraction:
  open_problem: op.gravitational-field-at-null-momentum
  note: >-
    A short result holding two identities and their scope. The question behind it was whether a structure at a
    null momentum (the Witt pair of the momentum and a partner, the plane adjoined by the completion, the
    transported reciprocal on the cone) gives a commuting pair on the photon line or on the curvature line. What
    is proved here is clauses (ii) and (iii): the stored pairing of bivectors is their anticommutator, the photon
    line is the line of annihilators of one pair with anticommutator one whose number element is the type-N
    idempotent k* k, and for the generator of the stored curvature line and its partner neither bracket is a
    number. Clauses (i), (iv), (v) and (vi) are citations of results already stored (the Witt pair and the stored
    projector; the trace argument against a canonical pair in a floor; the transported reciprocal of a null
    momentum; the quasi-spin of pair modes), kept as one sentence each so that the two identities stand next to
    them; the scope of (iv) is stated and checked. Premise (TT) is not used and is not in the past cone; the
    hypothesis (AF) of the stored reduction is named in the Reading only and stays a hypothesis. Nothing here is
    new physics: clause (ii) is the statement that the even subalgebra of the spacetime algebra is the algebra of
    2 x 2 matrices over span{1, I_4}, with the bivectors as its trace-free part and a null bivector as a
    nilpotent (the Pauli algebra over the pseudoscalar; the root decomposition of the Lorentz algebra at a null
    direction), and the trace argument and the pairing quasi-spin (Anderson's pseudospin) are textbook; all
    cited from memory. What is added to the store is the reading of stored objects. Not covered: the central
    term of pair modes with general channel matrices, and even powers of commuting spinor variables.
    The past cone holds, besides the foundation, fifteen postulates, none used by a step here. Thirteen enter
    through the curvature theorem's pin of the first-order theorem
    (synthesis.first-order-gravitational-field-has-two-free-directions-at-null-momentum-and-four-constraints):
    dark-matter.p1-single-frozen-point, dark-matter.p2-indifference,
    dark-matter.p3-nearest-dimension-representatives, dark-matter.p5-boundary-modes-hold-entropy-not,
    hawking.premise-i-interface-identification, scrambling.indifference-structural-premise-series,
    singularity.q-joint-quasi-freeness-s-wave, singularity.rate-models-kinematic-inputs-l-u,
    standard-model.slot-module-hypothesis, synthesis.common-ceiling-coupling-premise,
    synthesis.krein-form-premise-indefinite-inner-product-for-gauge-fields,
    synthesis.premise-boundary-state-regular-at-the-edge, synthesis.premise-window-reading-of-the-atom-ladders.
    Two enter through the quasi-spin theorem's pin of the light-ray good-part result:
    synthesis.premise-univalence-outside-the-edge-premise, synthesis.r-lambda-regularity-cosmological-horizon.
---

## formal
Work in $\Cl(1,3)$ with signature $(+,-,-,-)$, $I_{4} = e_{0}e_{1}e_{2}e_{3}$, and for bivectors $\hp{A}{B} = \br{AB}_{0} + \br{AB}_{4}$, a number of $\mathrm{span}\{1, I_{4}\}$, the pairing of Theorem \claimref{synthesis.free-first-order-gravitational-curvature-is-the-helicity-two-field-with-one-line-per-null-momentum} (the curvature theorem). Let $k$ be a nonzero null vector, $k^{*} = e_{0}ke_{0}/(4(k \cdot e_{0})^{2})$, $B = kk^{*} - k^{*}k$, let $m_{1}, m_{2}$ be orthogonal unit spacelike vectors orthogonal to $k$ and $e_{0}$, and put $f_{j} = km_{j}$, $g_{j} = k^{*}m_{j}$. $P_{k}$ is the photon line of Proposition \claimref{field-theory.fock-space-maxwell-modes}(2), the bivectors $f$ with $kf = 0$; $\Lambda(k) = ke_{0}/(2\,k \cdot e_{0})$ is the projector of Proposition \claimref{field-theory.second-quantisation}(1). A \emph{number} is a real multiple of $1$, or an element of $\mathrm{span}\{1, I_{4}\}$ where the elements concerned are even. Clauses (ii) and (iii) are what is proved here; (i), (iv), (v) and (vi) cite stored results, one sentence each, with the scope of (iv) made exact.
\begin{enumerate}
\item[(i)] \emph{(Cited.)} $k^{*}$ is a hyperbolic partner of $k$, $kk^{*} + k^{*}k = 1$ with $kk^{*} = \Lambda(k)$ and $k^{*}k$ the annihilating idempotent of $k$ (Proposition \claimref{singularity.pseudo-inverse-identities-hyperbolic-atom}; clause (iii) of Theorem \claimref{synthesis.mass-shell-as-the-zero-divisor-locus-of-the-momentum-symbol-types-n-and-p-and-the-powers-of-one-line}); this pair acts on amplitudes and is not a mode pair.
\item[(ii)] \emph{(The even algebra is one pair, and the photon line is its line of annihilators; proved.)} For all bivectors $A$, $B'$: $AB' + B'A = 2\hp{A}{B'}$. The bivectors $f_{j} \in P_{k}$ and $g_{j} \in P_{k^{*}}$ satisfy $ff' = 0$ for $f, f' \in P_{k}$, $gg' = 0$ for $g, g' \in P_{k^{*}}$, and
\[
f_{1}g_{1} + g_{1}f_{1} = 1, \qquad f_{1}g_{1} - g_{1}f_{1} = B, \qquad g_{1}f_{1} = k^{*}k, \qquad f_{1}g_{1} = kk^{*} = \Lambda(k) ,
\]
with $B = 2\,k \wedge k^{*}$ a bivector, $B^{2} = 1$, $f_{2} = \sigma I_{4}f_{1}$, $\sigma = \pm 1$, and $f_{2}g_{1} + g_{1}f_{2} = \sigma I_{4}$. The bivectors are $P_{k} \oplus P_{k^{*}} \oplus \mathrm{span}\{B, I_{4}B\}$, with $[B, f] = 2f$ on $P_{k}$ and $[B, g] = -2g$ on $P_{k^{*}}$. So $\Cl^{+}(1,3)$ is generated over $\mathrm{span}\{1, I_{4}\}$ by one pair with anticommutator one; the photon line is its line of annihilators, the number element $g_{1}f_{1}$ is the annihilating idempotent $k^{*}k$ of the null momentum, and the commutator of the pair is the bivector $B$, not a number.
\item[(iii)] \emph{(Helicity two, for one pair of maps: neither bracket is a number; proved.)} Let $w = \hp{f_{1}}{\,\cdot\,}f_{1}$, the generator of the curvature line of the curvature theorem, and $w^{*} = \hp{g_{1}}{\,\cdot\,}g_{1}$, as maps of the bivectors. Then $w \circ w = 0$, $ww^{*} + w^{*}w$ is $\tfrac14$ on $\mathrm{span}\{f_{1}, f_{2}, g_{1}, g_{2}\}$ and $0$ on $\mathrm{span}\{B, I_{4}B\}$, and $ww^{*} - w^{*}w$ is $\tfrac14$ on $P_{k}$, $-\tfrac14$ on $P_{k^{*}}$ and $0$ on $\mathrm{span}\{B, I_{4}B\}$. This is shown for these two maps only, not for every pair of maps of the bivectors.
\item[(iv)] \emph{(Cited, with its scope.)} As an identity of elements no commutator is a nonzero number: for real values in every $\Cl(p,q)$, by the symmetry of the scalar part of a product, the argument of Proposition \claimref{field-theory.no-canonical-commutation-relations-tower}; for values in $\mathrm{span}\{1, I_{4}\}$ on even elements of $\Cl(1,3)$ only. For odd elements the commutator can be a nonzero multiple of $I_{4}$, for example $[e_{0}, e_{1}e_{2}e_{3}] = 2I_{4}$; there the field theory's unit is the right one and this is no number.
\item[(v)] \emph{(Cited.)} In the completion, in the normalisation $\nO \cdot \nInf = 1$ with $\nO = \tfrac12(e_{+} + e_{-})$, $\nInf = e_{+} - e_{-}$ and $X(k) = \nO + k$ for null $k$, the reciprocal of Theorem \claimref{transport.totality} sends the point of a null momentum to $Y(k) = e_{+}X(k)e_{+} = \tfrac12\nInf - k$, a null vector with $X(k)Y(k) + Y(k)X(k) = 1$: one more anticommuting pair, and a partner of the point, not of the vector $k$ (the normalisation $\nO \cdot \nInf = -1$ of the first paper writes the same ideal point $[k + \tfrac12\nInf]$, clause (3) of that theorem; for null momenta it is stored as Fact \claimref{rungs.fact-null-momenta-invite-one-rung}). It is carried along by the rotors of $\Cl(1,3)$ because they commute with $e_{\pm}$; no covariance under translations is claimed.
\item[(vi)] \emph{(Cited.)} For pair modes of tower planes on a window the commutator is not a number as an element; on the edge-clean vectors those of helicity zero with a normal channel matrix are canonical, those of helicity one are quasi-spins (Theorem \claimref{synthesis.helicity-one-pair-modes-on-a-null-generator-are-quasi-spins}(ii) to (iv)).
\end{enumerate}
\emph{Reading (argued).} Each of the structures considered here (the Witt pair $(k, k^{*})$, the pair $(f, g)$ of the even algebra, the plane of the completion and the tower planes) gives anticommutators. The pair of (ii) is the new one: the stored photon modes at $k$ are its annihilators, and it anticommutes. A commutator is a number in none of them, as an identity of elements: it is the bivector $B$ for the pairs of (i) and (ii), and a map with values $\pm\tfrac14$ and $0$ for the two maps of (iii). On the edge-clean vectors of a window, pair modes of helicity zero with a normal channel matrix are canonical (Theorem \claimref{synthesis.helicity-one-pair-modes-on-a-null-generator-are-quasi-spins}(ii)), those of helicity one are not (its (iii)), and nothing here bears on helicity zero. So the canonical pair on polynomials of the stored photon modes (Proposition \claimref{field-theory.fock-space-maxwell-modes}(1)) and of Premise \claimref{synthesis.premise-canonical-pair-on-the-two-null-directions} is supplied by no structure considered here, and the hypothesis (AF) of Theorem \claimref{synthesis.premise-tt-reduced-to-free-field-states-of-positive-norm-on-the-free-first-order-curvature} stays a hypothesis. Not covered: commutators of pair modes with general channel matrices, and powers of commuting spinor variables. Ledger: transport-absent for (ii) and (iii), which are the algebra of $2 \times 2$ matrices over $\mathrm{span}\{1, I_{4}\}$ read on stored objects; the cited clause (v) is the only place where the completion appears.

## technical
For bivectors the stored pairing is the anticommutator, $AB + BA = 2\hp{A}{B}$, so the even algebra is generated by the bivectors with the Clifford relation for $\hp{\cdot}{\cdot}$ (it is the algebra of $2 \times 2$ matrices over $\mathrm{span}\{1, I_{4}\}$, the quotient of the Clifford algebra of the three bivector directions by $\sigma_{1}\sigma_{2}\sigma_{3} = I_{4}$), and the photon line $P_{k}$ at a null momentum is a null line for that relation. With $k^{*}$ the stored partner of $k$, $f = km_{1}$ and $g = k^{*}m_{1}$: $f^{2} = g^{2} = 0$, $fg + gf = 1$, $[f, g] = B = kk^{*} - k^{*}k$, $gf = k^{*}k$ and $fg = kk^{*}$, the stored projector. The even algebra is the algebra of one pair with anticommutator one; the photon line is its line of annihilators; the bivectors split into the photon line, the line of the partner and the plane of $B$, with weights $2$, $-2$, $0$ under $B$.

At helicity two the generator $w$ of the stored curvature line and its partner $w^{*}$ have neither bracket equal to a number: the anticommutator is $\tfrac14$ on four of the six dimensions and zero on two, the commutator is $\pm\tfrac14$ and zero. This is a statement about these two maps.

The rest is cited. The Witt pair $(k, k^{*})$ is the projector pair on amplitudes (stored, and the companion result on the mass shell). No commutator is a nonzero number as an element: for real values in any $\Cl(p,q)$ (the stored trace argument), and for $\mathrm{span}\{1, I_{4}\}$ values on even elements only, since $[e_{0}, e_{1}e_{2}e_{3}] = 2I_{4}$. The stored reciprocal gives each null point a partner $e_{+}X(k)e_{+} = \tfrac12\nInf - k$ in the normalisation $\nO \cdot \nInf = 1$, the stored ideal point $[k + \tfrac12\nInf]$ in the other normalisation. Pair modes of tower planes are quasi-spins at helicity one and canonical, on edge-clean vectors only, at helicity zero with a normal channel matrix (stored).

So the structures considered at a null momentum give anticommutators, and no canonical commutator as an identity of elements. The canonical pair of the photon and of Premise (TT) is not supplied; the hypothesis (AF) of the stored reduction stays a hypothesis. Ledger: transport-absent.

## lay
Quantum fields need two kinds of paired operators: pairs that anticommute, for matter, and pairs that commute up to a fixed number, for light and for the gravitational wave. The series' algebra produces pairs of the first kind naturally, from any direction of zero length together with a partner. This result looks at the momentum of a massless particle and finds one more such pair there, one level up: the allowed light waves of that momentum are exactly its removing operators. It is again of the first kind. For the gravitational wave the corresponding pair of operations is of neither kind.

The algebra here is standard: the even algebra is the Pauli algebra over the pseudoscalar, and the trace argument against the canonical relation in finite matrices is textbook. And inside any finite algebra of this type no pair satisfies the second kind's rule exactly (pairs of matter operators can imitate it only on restricted states, and not for light).

So the commuting pair that light and the gravitational wave need has to be assumed, as the series already does; it is not obtained from the structure at the momentum.

## one-liner
For bivectors $AB + BA = 2\hp{A}{B}$, and at a null momentum $k$ with partner $k^{*}$ the bivectors $f = km_{1}$, $g = k^{*}m_{1}$ satisfy $f^{2} = g^{2} = 0$, $fg + gf = 1$, $[f, g] = kk^{*} - k^{*}k$, $gf = k^{*}k$: the even algebra is one anticommuting pair over $\mathrm{span}\{1, I_{4}\}$ whose annihilators are the stored photon line; for the generator of the stored curvature line and its partner neither bracket is a number; with the stored results cited beside them (no commutator is a nonzero number as an element, real values in every $\Cl(p,q)$ and $\mathrm{span}\{1, I_{4}\}$ values on even elements only; quasi-spins for pair modes), the canonical commutator of the photon and of Premise (TT) is not supplied (standard algebra, a negative result, transport-absent).
