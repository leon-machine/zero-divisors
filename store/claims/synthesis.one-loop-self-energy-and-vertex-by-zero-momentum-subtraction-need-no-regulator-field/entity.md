---
id: synthesis.one-loop-self-energy-and-vertex-by-zero-momentum-subtraction-need-no-regulator-field
kind: claim
version: 2
title: 'Zero-momentum subtraction of the one-loop self-energy and vertex'
status: proved
region: synthesis
subject: quantum-fields
tags: [recovers-known-physics, scattering-amplitudes]
proposed_by:
  kind: ai
  session: 2026-12-04-known-solutions
ai_involved: 'yes'
credit:
- name: Leon Butler
  role: direction (the request to bring the standard solutions of the open problems into the store, the question of what of the regulator clause is left, the kill conditions)
- name: Claude Fable 5.2
  role: proposal and drafting (the routes, the kill conditions and the gauge-change computations of clause (vi), in a draft check)
  source: run 2026-12-04-known-solutions
- name: Claude Opus 5.5
  role: proposal, proof and drafting (the zero-momentum subtraction, clauses (i) to (vii), the checks)
  source: run 2026-12-04-known-solutions
- name: Claude Opus 5.5
  role: 'restatement after review: convergence off the mass shell, the infrared regulator in (vi), the subtraction terms read under a regularisation, the pins to theorems carrying postulates replaced by inline computation'
  version: 2
  source: run 2026-12-04-known-solutions
amendments:
- version: 2
  kind: restatement
  defect: 'clause (iii) stated absolute convergence at all external momenta, but on the mass shell with a massless photon the vertex integrand grows as t^-4 at zero loop momentum (the infrared logarithm of F_1, and of Z_2 in the derivative of the self-energy); clause (vi) called the dressing divergent in A only, though on the shell it is infrared divergent in A and B; clause (iv) said the divergent subtraction terms change the self-energy by an element of span{1, p}; the pins to one-loop electrodynamics and to the regulator-free vacuum polarisation put the Krein-form premise and four further postulates in the past cone'
  evidence: 'check.py::check_vertex_numerator_between_projectors_has_magnetic_coefficient_b and the freedom count in check.py::check_subtraction_terms_lie_in_the_stored_freedom_space replace the two pins; the restated clauses are in the formal text'
review: draft
about:
- obj.field-theory.single-algebra-field
derivations:
- name: main
  uses:
  - synthesis.imported-one-loop-integrals-and-pauli-villars-regulators@3
  - synthesis.imported-epstein-glaser-extension-theorem-and-ward-preserving-time-ordered-products@2
  proof: proof-main.tex
checked_by:
- kind: proof
  derivation: main
- kind: check
  ref: check.py::check_ward_takahashi_identity_of_the_subtracted_integrands
- kind: check
  ref: check.py::check_subtraction_terms_are_the_taylor_terms_at_zero_momentum
- kind: check
  ref: check.py::check_subtracted_integrands_fall_as_the_fifth_power_and_are_mild_at_zero
- kind: check
  ref: check.py::check_subtraction_terms_lie_in_the_stored_freedom_space
- kind: check
  ref: check.py::check_radial_integrals_of_the_subtracted_parts_converge
- kind: check
  ref: check.py::check_vertex_numerator_between_projectors_has_magnetic_coefficient_b
- kind: check
  ref: check.py::check_magnetic_part_is_untouched_and_its_parameter_integral_is_one
- kind: check
  ref: check.py::check_gauge_parameter_change_leaves_no_magnetic_part
- kind: check
  ref: check.py::check_unit_inside_the_product_leaves_a_remainder_that_is_not_a_polynomial
lineage:
  motivated_by:
  - synthesis.krein-form-premise-indefinite-inner-product-for-gauge-fields
  - synthesis.one-loop-self-energy-and-vertex-extend-with-the-ward-identity-holding-at-a-common-cut-off-length
extraction:
  open_problem: op.qft-loops-and-renormalisation
  note: >-
    Filed against op.qft-loops-and-renormalisation, whose record says that F_2(0) and the on-shell conditions
    are stored only with regulator fields, so that the Pauli-Villars clause (K3) of the Krein-form premise is
    not retired, and that the stored Ward-obeying pair of the one-loop self-energy and vertex lives on the
    Euclidean section only. Question asked: what of (K3) is left once the standard solution is brought in.
    Reading of the store, before computing (grep of every entity that names the premise): (K3), Pauli-Villars
    fields as negative-norm states, is used by clauses (2) to (5) of one-loop electrodynamics (fermion
    regulators for (2) and (5), a photon regulator for (3) and (4); its proof already notes that clause (3) is
    finite), and through it by the self-energy and vertex parts of clause (iii) of the regulator-free
    vacuum-polarisation result; the other entities that name the premise (the Krein quartet in the induced
    Einstein-Hilbert coefficient and the comparison built on it, the Sakharov weights, the slot-module gauge
    parts, the running coefficients, the quartic running, the charge renormalisation of the annihilation
    result) use the free form, covariant propagators or a cut-off on zero-point sums, and no Pauli-Villars
    field. Clause (2) is already covered by the regulator-free vacuum polarisation. Route: the standard one,
    subtraction of the Taylor terms at zero external momentum at the level of the integrand (Bogoliubov,
    Parasiuk, Hepp and Zimmermann; at one loop with one divergent subgraph there is no forest to organise),
    with the subtraction terms read against the stored freedom space. Kill conditions registered before
    computing, none of which fired: (a) the subtracted pair violates the Ward-Takahashi identity at the level
    of the integrand; (b) a component of the subtracted integrands falls more slowly than the fifth inverse
    power along a ray; (c) after symmetric integration a subtraction term leaves span{1, p} or the span of the
    vertex vector, for example an I_4 part; (d) the zero-momentum integrands are worse than the inverse square
    at zero loop momentum (an infrared divergence of the subtraction with a massless photon); (e) the remainder
    of the unit placed inside the product becomes a polynomial without Pauli-Villars fields. What was weaker
    than a first reading: the self-energy term alone is linearly divergent, so evaluating it by shifting its
    loop momentum separately adds a finite surface term along p; the subtracted pair is defined at the level
    of the integrand, where no shift is made, and no value of the self-energy is stated; the on-shell
    normalisation of F_1 and Z_2 is infrared divergent with a massless photon (standard, cited from memory:
    Peskin and Schroeder, section 6.3), so the on-shell conditions for those two need an infrared photon mass,
    which is a positive-norm massive vector and not a regulator field of negative weight; the mass shift needs
    none. What the result does NOT settle: the covariant photon line inside the loop, hypothesis (Cov), is
    clause (K4) of the premise and stays a hypothesis here (its discharge for the abelian results is the
    gauge-change question of op.qft-non-abelian-gauge-fields, not attempted here beyond clause (vi), which
    stays inside the covariant family); higher loops, where overlapping divergences need Zimmermann's forest
    formula, are not treated; that the momentum-space pair is an extension of distributions in the sense of
    the imported extension Fact is argued in the Remark, not proved. Near entries, none a duplicate: the
    Euclidean Ward-obeying pair (synthesis.one-loop-self-energy-and-vertex-extend-with-the-ward-identity-
    holding-at-a-common-cut-off-length) uses a ball and a cylinder of one length on the Euclidean section; the
    pair here is in signature (1, 3), with the loop momentum rotated by the imported Fact, and needs no
    cut-off. Version 2 (after review): the pins to synthesis.one-loop-qed-in-the-spacetime-algebra and to the
    regulator-free vacuum-polarisation result are removed, since each carries an assumes edge to the Krein-form
    premise and through them the past cone held that premise and four further postulates
    (synthesis.continuum-completion-premise, synthesis.premise-minimal-non-commutativity,
    synthesis.premise-superposition-over-the-integers, synthesis.premise-the-bit); the facts taken from them are
    recomputed in the check (the vertex numerator between projectors, b = 2mz(1-z) and c = -2m(z-2)(x-y), at four
    points of the simplex and two on-shell pairs; the unit-inside identity; the joint freedom counts 4, 2, 2, 1,
    2, 4) and both are cited by mention. The transverse extension used in (vii) is taken from the imported
    extension Fact, clause (iii), now pinned. A restatement of one-loop electrodynamics that cites this entry
    may then pin it without a cycle. Clause (iii) is restricted to external momenta off the mass shell with every
    parametrised Delta positive (Fact (ii) gives the Wick-rotated integrals for Delta > 0 only); on the shell the
    vertex integrand is O(t^-4) at zero loop momentum. Clause (vi) needs a fixed infrared regulator on the shell,
    where the dressing is infrared divergent in A and B. Overlap, not duplicate: clause (vi) is the covariant
    case of the gauge change of the photon line along its momentum (the dressing of the Dirac line by
    S^{-1}Y + Y~S^{-1}), which is not stored; neither should pin the other. Decisions for the maintainer: (1) whether clauses (3), (4) and (5) of
    synthesis.one-loop-qed-in-the-spacetime-algebra are to be restated (a version + 1 by the maintainer) to say
    that they hold with no regulator field by this result, after which, with the regulator-free vacuum
    polarisation for clause (2), no stored statement uses (K3); (2) whether (K3) is then retired from the
    premise (a premise decision, Leon's); (3) whether the record's sentence on F_2(0) and the on-shell
    conditions is replaced by the text proposed in the findings of the run, which keeps the infrared remark;
    (4) whether hypothesis (Cov) is to carry an assumes edge to the premise (none is declared here). Prior
    art, not premises: W. Zimmermann, Convergence of Bogoliubov's method of renormalization in momentum space,
    Commun. Math. Phys. 15 (1969), 208--234 (reference Zimmermann1969, appended; title, journal, pages and the
    abstract, which states that the renormalised Feynman integrand converges by the power-counting theorem,
    confirmed on the publisher's page on 4 December 2026, the text not read); cited from memory and not read:
    N. N. Bogoliubov and O. S. Parasiuk (1957) and K. Hepp (1966) for the subtraction; J. Schwinger (1948) for
    F_2(0); the identification of zero-momentum subtraction with Epstein and Glaser's extension at a point
    (the central solution of G. Scharf's book) for the Remark. No novelty is claimed for any clause; what is
    new to the store is the subtraction in the series' variables, its comparison with the stored freedom
    space, the regulator-free form of the unit-placement clause and the exact checks. Ledger:
    transport-absent.
---

## formal
Units $\hbar = c = 1$, $\Cl(1,3)$ with frame $\gamma_{0}, \ldots, \gamma_{3}$, $Q(\gamma_{0}) = 1$, $Q(\gamma_{i}) = -1$, reciprocal frame $\gamma^{\mu}$. The Feynman rules, the vertex $\gamma^{\mu}$, the Dirac line $S(p) = (p - m)^{-1} = (p + m)/(Q(p) - m^{2})$ and the units are those of the stored one-loop electrodynamics (\claimref{synthesis.one-loop-qed-in-the-spacetime-algebra}, cited by mention and not pinned: every fact taken from it is recomputed here): the units of the rules and of the Wick rotation are the field theory's $I_{4}$ acting as the right unit, coefficients collected in front of the Clifford product, and numbers are read in $\mathrm{span}\{1, I_{4}\}$. Feynman parametrisation, the Wick rotation of the loop momentum and symmetric integration are those of Fact \claimref{synthesis.imported-one-loop-integrals-and-pauli-villars-regulators}(i), (ii); its clause (iii), the Pauli-Villars fields, is not used anywhere. The extension Fact \claimref{synthesis.imported-epstein-glaser-extension-theorem-and-ward-preserving-time-ordered-products}(iii) is used in clause (vii) only.

\emph{Hypothesis (Cov).} On the internal photon line of momentum $\ell$ stands the covariant line of gauge parameter $\xi$, which puts on a Dirac product $X$ the multivector
\[
P_{\xi}(\ell)[X] = -\frac{1}{Q(\ell)}\sum_{\nu}\gamma^{\nu}X\gamma_{\nu} + \frac{1 - \xi}{Q(\ell)^{2}}\,\ell X\ell
\]
(the map $a \mapsto -(a - (1 - \xi)(a\cdot\ell)\ell/Q(\ell))/Q(\ell)$; Feynman gauge $\xi = 1$ for the numbers). This is the use of covariant propagators inside loops of clause (K4) of Premise \claimref{synthesis.krein-form-premise-indefinite-inner-product-for-gauge-fields}, named here as a hypothesis.

\emph{Integrands.} With the loop momentum $\ell$ on the photon line,
\[
\sigma(p; \ell) = P_{\xi}(\ell)[S(p - \ell)], \qquad h\cdot\lambda(p', p; \ell) = P_{\xi}(\ell)[S(p' - \ell)\,h\,S(p - \ell)],
\]
($h\cdot\lambda = \sum_{\mu}h_{\mu}\lambda^{\mu}$), and the subtracted integrands
\[
\sigma_{R}(p; \ell) = \sigma(p; \ell) - \sigma(0; \ell) + p\cdot\lambda(0, 0; \ell), \qquad \lambda_{R}^{\mu}(p', p; \ell) = \lambda^{\mu}(p', p; \ell) - \lambda^{\mu}(0, 0; \ell).
\]

\emph{Theorem (zero-momentum subtraction, given (Cov); no regulator field).}
\begin{enumerate}
\item[(i)] \emph{(Ward pair of the integrands.)} For every $\xi$, every loop momentum and all external momenta at which the lines are defined, $\sigma(p + h; \ell) - \sigma(p; \ell) = -h\cdot\lambda(p + h, p; \ell)$ and $\sigma_{R}(p + h; \ell) - \sigma_{R}(p; \ell) = -h\cdot\lambda_{R}(p + h, p; \ell)$.
\item[(ii)] \emph{(Taylor terms.)} $\sigma(0; \ell)$ and $-p\cdot\lambda(0, 0; \ell)$ are the terms of order zero and one of $\sigma(sp; \ell)$ in $s$; so $\sigma_{R}$ is the Taylor remainder of order two in $p$ and $\lambda_{R}$ that of order one in $(p', p)$.
\item[(iii)] \emph{(Convergence.)} Along every ray $\ell = tu$ with $Q(u) \neq 0$, $\sigma$ and $\lambda$ fall as $t^{-3}$ and $t^{-4}$, and $\sigma_{R}$, $\lambda_{R}$ as $t^{-5}$; at $t \to 0$ the zero-momentum integrands grow as $t^{-2}$ only. At external momenta off the mass shell at which every Feynman-parametrised $\Delta$ is positive (in particular $Q(p), Q(p') < m^{2}$ and $Q(q) \le 0$), after the Wick rotation the subtracted integrals
\[
\Sigma_{R}(p) = \int\frac{d^{4}\ell}{(2\pi)^{4}}\,\sigma_{R}(p; \ell), \qquad \Lambda_{R}^{\mu}(p', p) = \int\frac{d^{4}\ell}{(2\pi)^{4}}\,\lambda_{R}^{\mu}(p', p; \ell)
\]
(with the units of the rules in front) converge absolutely, with no regulator field and no cut-off, and $\Sigma_{R}(p + h) - \Sigma_{R}(p) = -h\cdot\Lambda_{R}(p + h, p)$; at $h \to 0$, $\partial_{h}\Sigma_{R}(p) = -h\cdot\Lambda_{R}(p, p)$, so $Z_{1} = Z_{2}$ for the pair. On the mass shell with a massless photon the vertex integrand grows as $t^{-4}$ at zero loop momentum and $\Lambda_{R}$ has the infrared logarithm of $F_{1}$ (and $\partial\Sigma_{R}$ that of $Z_{2}$); the magnetic part of (v) stays finite.
\item[(iv)] \emph{(The subtraction terms are in the stored freedom space.)} The parts of $\sigma(0; \ell)$ and $\lambda(0, 0; \ell)$ that survive $\ell \mapsto -\ell$ are, at $\xi = 1$ and after the rule $\ell X\ell \to \tfrac14 Q(\ell)\sum_{a}\gamma^{a}X\gamma_{a}$, the scalar $4m\,d(\ell)$ and $(Q(\ell) - 2m^{2})\,d'(\ell)\,\gamma^{\mu}$, with $d = -1/(Q(\ell)(Q(\ell) - m^{2}))$ and $d' = -1/(Q(\ell)(Q(\ell) - m^{2})^{2})$: so, read under any Lorentz-invariant regularisation (not used in the Theorem), the subtraction terms lie in $\mathrm{span}\{1, p\}$ and along $\gamma^{\mu}$, with no $I_{4}$ part. Any other pair obtained from the same integrands by subtracting polynomials of these degrees and keeping the Ward-Takahashi identity and the reflection differs from $(\Sigma_{R}, \Lambda_{R})$ by $\delta m$ and $Z_{2} = Z_{1}$ only: the Lorentz-covariant self-energy maps of degree at most one form a space of dimension $4$ ($2$ under the reflection $v \mapsto \gamma_{0}v\gamma_{0}$), the vertex maps of degree zero dimension $2$ ($1$), and the joint space with the Ward-Takahashi identity dimension $2$ under the reflection ($4$ without), recomputed here; these are the counts of clause (iii) of the regulator-free vacuum-polarisation result (\claimref{synthesis.one-loop-vacuum-polarisation-extends-without-a-regulator-and-ward-preserving-extensions-differ-only-by-the-renormalisation-constants}, cited by mention and not pinned).
\item[(v)] \emph{(The magnetic form factor.)} Between the on-shell projectors $(p' + m)$, $(p + m)$ the $\ell$-free part of the vertex numerator $\sum_{\nu}\gamma^{\nu}(k' + m)\gamma^{\mu}(k + m)\gamma_{\nu}$, $k = -yq + zp$, $k' = (1 - y)q + zp$ (Feynman parameters $x$, $y$, $z$, the last on the photon), is $a\gamma^{\mu} + b(p + p')^{\mu} + cq^{\mu}$ with $b = 2mz(1 - z)$ and $c = -2m(z - 2)(x - y)$ (recomputed here; the values of clause (3) of the stored one-loop electrodynamics). With $\Gamma^{\mu} = \gamma^{\mu}F_{1} + (q\wedge\gamma^{\mu})F_{2}/(2m)$, $F_{2}(q^{2})$ is the absolutely convergent integral of the part $b(p + p')^{\mu}$, $b = 2mz(1 - z)$, of the vertex numerator, and $F_{2}(0) = e^{2}/(8\pi^{2}) = \alpha/(2\pi)$, the parameter integral being exactly $1$; it is finite at $q = 0$ with a massless photon.
\item[(vi)] \emph{(Gauge parameter.)} Between on-shell projectors a change of $\xi$ changes the vertex integrand by $-(\gamma^{\mu}Y(p) + \widetilde{Y}(p')\gamma^{\mu})$, $Y(p) = S(p - \ell)c$, $c = (1 - \xi)\ell/(2Q(\ell)^{2})$; after Feynman parametrisation and symmetric integration, at a fixed infrared regulator that keeps the change along the momentum (a photon mass $\lambda$ in the Stueckelberg form, $c = (1 - \xi)\ell/(2(Q(\ell) - \lambda^{2})(Q(\ell) - \xi\lambda^{2}))$), the dressing is $A + Bp$ with scalars $A$, $B$, and $A + Bp$ changes the on-shell vertex by $2(A + Bm)\gamma^{\mu}$. So $F_{2}$ does not depend on $\xi$ within the covariant family; $Z_{1} = Z_{2}$ holds for every $\xi$ by (i).
\item[(vii)] \emph{(The unit inside the product, with no regulator.)} If the unit is placed as $I_{4}$ inside the product, the polarisation numerator is $-N + 8m^{2}\,\mathrm{id}$, $N$ the numerator with the unit outside, since $I_{4}(k + m)\gamma^{\nu}I_{4} = -(k - m)\gamma^{\nu}$ (recomputed here; clause (5) of the stored one-loop electrodynamics). Extend the $-N$ part transversely (a Ward-preserving normalisation, which implies transversality of the vacuum polarisation, Fact \claimref{synthesis.imported-epstein-glaser-extension-theorem-and-ward-preserving-time-ordered-products}(iii); the regulator-free vacuum-polarisation result shows the same in the store) and the $8m^{2}$ part by subtraction at $q = 0$: the remainder is $8m^{2}f(Q(q))\,a$ times the unit's constant, $f(s) = \int_{0}^{1}\ln\frac{m^{2}}{m^{2} - x(1 - x)s}\,dx = \sum_{n \ge 1}\frac{B_{n}}{n\,m^{2n}}s^{n}$ with $B_{n} = \int_{0}^{1}(x(1 - x))^{n}dx = \frac{(n!)^{2}}{(2n + 1)!} > 0$. Since $f$ is not a polynomial and a local term applied to $q$ gives $(\alpha + (\beta + \gamma)Q(q))q$, no extension of that kernel is transverse.
\end{enumerate}
\emph{Consequence.} Clauses (3), (4) and (5) of the stored one-loop electrodynamics hold with no regulator field: $F_{2}(0) = \alpha/(2\pi)$, $Z_{1} = Z_{2}$ (off the mass shell, by (iii)) and the placement of the unit outside the product on massive lines. The arguments here use no Pauli-Villars field, and the only premise of the series they use is the named hypothesis (Cov); the two pinned entries are imported Facts. With clause (ii) of the regulator-free vacuum polarisation for its clause (2), no clause of that theorem needs clause (K3) of the premise; the hypothesis (Cov) is still used.

## technical
Clause (K3) of the Krein-form premise asserts that Pauli-Villars regulator fields of negative weight are states of negative norm. In the store it was used by one-loop electrodynamics: fermion regulators on the vacuum-polarisation loop, a photon regulator on the internal line of the self-energy and vertex, and the regulator sums in the argument for where the unit stands. The vacuum polarisation was already shown to need no regulator. This entry does the same for the self-energy and vertex by the standard method: subtract from the integrand its Taylor terms at zero external momentum, to first order for the self-energy and to zeroth order for the vertex.

The subtraction keeps the Ward-Takahashi identity exactly, at the level of the integrand, because the first-order Taylor term of the self-energy is minus the vertex at zero momenta. The subtracted integrands fall as the fifth inverse power of the loop momentum, so after the Wick rotation the integrals converge with no regulator field and no cut-off at external momenta off the mass shell, and the zero-momentum terms are harmless at small loop momentum even with a massless photon. On the mass shell with a massless photon the charge form factor and the wave-function constant keep their infrared logarithm, as in every scheme; the magnetic form factor does not. Read under any Lorentz-invariant regularisation, the subtraction terms are a constant and a multiple of p for the self-energy and a multiple of the vertex vector for the vertex, the directions the store's freedom computation allows, so the pair differs from any other Ward-preserving pair that respects the reflection v -> gamma_0 v gamma_0 by the mass shift and the common wave-function constant only. The magnetic form factor is the convergent part of the vertex and is untouched: Schwinger's alpha/(2 pi), now with no regulator. Changing the covariant gauge parameter changes the on-shell vertex by a multiple of the vertex (at a fixed infrared photon mass, since the change is infrared divergent on the shell), so the magnetic form factor does not depend on it. Finally the argument that the unit must stand outside the product on a massive line survives without regulators: with the unit inside, the leftover non-transverse term is a non-polynomial function of the momentum, which no local counterterm removes.

So no clause of one-loop electrodynamics needs (K3). What remains of the premise there is the covariant photon line inside the loop. Not covered: the on-shell normalisation of the charge form factor and of the wave-function constant, which is infrared divergent with a massless photon and needs a photon mass (a positive-norm massive vector, not a regulator field); higher loops; a proof that the momentum-space pair is an extension of distributions in the sense of the imported extension theorem (argued). The facts taken from the stored one-loop electrodynamics and the stored freedom count are recomputed here, so the entry's only premises are two imported Facts and the named hypothesis. Ledger: transport-absent.

## lay
Quantum corrections to the electron's motion in electromagnetism come out infinite when computed naively, and one standard way to tame them adds fictitious heavy particles that count negatively. The series used such particles for its one-loop electron corrections, which is one of the things its premise on gauge fields had to assume. Here the same corrections are computed without them: from each infinite expression one subtracts its value and slope at zero momentum, which leaves a finite answer for an electron off its mass shell (on the shell one part, the charge correction, still needs a tiny photon mass, as in every method, while the magnetism does not). This subtraction keeps the identity that guarantees the electron's charge is not changed by the correction, gives the electron's extra magnetism, Schwinger's famous alpha over two pi, unchanged, and leaves only the two adjustable constants that any such scheme has. With this, none of the series' one-loop electron results needs the negatively counting particles; what they still assume is the space-and-time-symmetric form of the photon inside the loop.

## one-liner
Standard (Bogoliubov-Parasiuk-Hepp-Zimmermann subtraction; Schwinger 1948), now in the store: given the covariant photon line inside the loop, subtracting the Taylor terms at zero external momentum from the one-loop self-energy and vertex integrands keeps the Ward-Takahashi identity exactly, makes them fall as the fifth inverse power so the integrals converge with no regulator field and no cut-off off the mass shell (on it the charge form factor keeps its infrared logarithm, $F_{2}$ does not), differs from any other Ward-preserving pair that respects the reflection $v \mapsto \gamma_{0}v\gamma_{0}$ only by $\delta m$ and $Z_{2} = Z_{1}$, and leaves $F_{2}(0) = \alpha/(2\pi)$, which does not depend on the covariant gauge parameter; the unit-placement clause holds without regulators, so no clause of one-loop electrodynamics needs the Pauli-Villars clause (K3); transport-absent.
