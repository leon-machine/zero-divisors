---
id: synthesis.current-boson-identification-and-partial-wave-lift-on-a-horizon
kind: claim
version: 1
title: 'Current-boson identification and partial-wave lift on a horizon, as isomorphisms'
status: proved
region: synthesis
subject: thermality
tags: [bosonisation, horizons, mode-counting, schwarzschild]
proposed_by:
  kind: ai
  session: 2026-12-04-known-solutions
ai_involved: 'yes'
credit:
- name: Leon Butler
  role: direction (the request to bring the standard solutions of the open problems into the store, the targets, the kill condition on state and normal ordering)
- name: Claude Fable 5.2
  role: routes and kill conditions
  source: run 2026-12-04-known-solutions
- name: Claude Opus 5.5
  role: proposal, proof and drafting
  source: run 2026-12-04-known-solutions
review: draft
about:
- obj.hawking.continuum-mode-space
derivations:
- name: main
  uses:
  - synthesis.null-vacuum-on-a-horizon-generator@1
  - synthesis.fluctuation-forms-of-the-tower-and-density-wave-bosons-of-the-null-vacuum@1
  - synthesis.imported-schwinger-term-and-mattis-lieb-density-algebra@1
  - field-theory.imported-tower-limit@3
  - synthesis.density-modes-bosonise-only-along-one-null-direction@1
  - synthesis.horizon-channels-of-scalar-dirac-and-maxwell-fields-are-two-dimensional@2
  - hawking.kms-restricts-invariant-subalgebras@3
  - synthesis.spherical-harmonics-of-the-two-sphere-derived-with-their-completeness@1
  - synthesis.hodge-split-of-tangent-fields-on-the-two-sphere-derived@1
  proof: proof-main.tex
checked_by:
- kind: proof
  derivation: main
- kind: check
  ref: check.py::check_schwinger_cocycle_on_the_circle_band_is_i4_over_2pi_times_f_dg
- kind: check
  ref: check.py::check_schwinger_term_does_not_depend_on_a_finite_rank_change_of_the_sea
- kind: check
  ref: check.py::check_connected_current_functions_of_the_null_vacuum_vanish_from_three_points
- kind: check
  ref: check.py::check_connected_correlators_of_bilinears_are_minus_the_cycle_sums_of_contractions
- kind: check
  ref: check.py::check_channel_null_datum_has_the_fermion_current_bracket_and_sugawara_energy
- kind: check
  ref: check.py::check_orthonormal_combinations_of_generator_densities_are_independent_currents
- kind: check
  ref: check.py::check_octahedral_cells_carry_exact_partial_waves_to_degree_one_only
- kind: check
  ref: check.py::check_sphere_harmonics_orthogonal_and_one_form_channels_have_norm_l_l_plus_one
- kind: check
  ref: check.py::check_boost_weight_and_half_line_restriction
lineage:
  motivated_by:
  - hawking.joint-j3-s-wave-reduction
  - singularity.bosonisation-bridge-s-wave-sector
  - synthesis.null-plane-photon-data-and-the-pair-currents-of-the-generators
extraction:
  maintainer_pass_2026_12_30:
    by: maintainer-2026-12-30
    date: '2026-12-30'
    note: 'Dated note at the technical level, the formal level and the version kept: the completeness facts cited from memory are now stored theorems. Leon''s decision of 30 December 2026.'
  maintainer_pass_2026_12_04_ks:
    by: maintainer-2026-12-04
    date: '2026-12-04'
    note: 'At Leon''s decision of 4 December 2026 (D4) the two imported Facts this result first pinned (spherical-harmonic decomposition, Hodge decomposition) are retired before merge and the pins, claimrefs and premise() calls are moved to synthesis.spherical-harmonics-of-the-two-sphere-derived-with-their-completeness@1 and synthesis.hodge-split-of-tangent-fields-on-the-two-sphere-derived@1, which derive the same content in geometric algebra; clauses (v) and (vii) now cite those results instead of the Facts and the proof of (vii) cites the Hodge result for the absence of harmonic one-forms and the channel basis. Version kept at 1 (a new result, not yet merged); no statement changed beyond the citations.'
  open_problem: op.helicity-per-boundary-mode
  flow_note: 'phase flow: the boost is the one-parameter group beta_t of the stored null vacuum, acting on the currents with weight 1; the KMS clause is for that flow restricted to the half-generator'
  note: >-
    Filed against op.helicity-per-boundary-mode, for the two clauses of the modelling premise J3
    (hawking.joint-j3-s-wave-reduction v4) that stay premise: the current-boson identification and the
    partial-wave lift. Route: the standard solution (abelian bosonisation of a chiral fermion in two
    dimensions, the Schwinger term of its current, the partial-wave decomposition of the horizon data) carried
    out on the stored continuum field of one generator and its null vacuum, with the completeness facts that
    the stored horizon-channel results cite from memory taken from the two results that derive them in
    geometric algebra: synthesis.spherical-harmonics-of-the-two-sphere-derived-with-their-completeness (the
    standard statement is Axler, Bourdon and Ramey, Harmonic Function Theory, Thm. 5.12, read on 4 December
    2026 at https://sites.math.washington.edu/~morrow/336_12/HFT.pdf) and
    synthesis.hodge-split-of-tangent-fields-on-the-two-sphere-derived (the standard statement is Warner,
    Foundations of Differentiable Manifolds and Lie Groups, 6.8 and 6.11, read on 4 December 2026 at
    https://mathweb.ucsd.edu/~lni/math251B/warner1983.pdf); these were first imported as Facts and the pins
    were moved to the derivations in the maintainer pass of 4 December 2026 (note below). The store was
    searched first: synthesis.imported-ikeda-taniguchi-spectra-of-the-hodge-laplacian-on-spheres already states,
    on S^n, that the one-form eigenspaces split into exact and co-exact parts, with their spectra; it gives
    spectra, not the decomposition theorem. Not imported: the completeness of the spinor
    harmonics on the sphere; no source looked up on 4 December 2026 states it in words (the abstracts of
    R. Camporesi and A. Higuchi, arXiv:gr-qc/9505009, and of J. N. Goldberg et al., J. Math. Phys. 8 (1967)
    2155, were read; neither states completeness), so clause (viii) names it as hypothesis (SH). Kill
    conditions registered before computing: (J1) the identification needs a state or a normal-ordering choice
    the store does not fix; NOT fired: the commutator does not depend on the reference state within the class
    of clause (iii), and the state of the current is the restriction of the fermion state, which the store fixes
    elsewhere (the null vacuum under (N+)). (J2) the identification of a fermion channel's current with a field
    channel cannot be rotation covariant; FIRED for the currents of fermion channels in a basis that is not
    monomial for the cells (clause (vi)); NOT fired for the harmonic components of the cell densities, which are
    rotation covariant where the cells integrate the harmonics exactly (clause (iv)). (J3k) the normalisation
    matching the commutators fails to match the null energy or the boost weight; NOT fired (clause (v)). (J4) the
    cocycle on the circle band differs from (I4/2pi) int f g'; NOT fired. (J5) the connected functions of the
    currents in the null vacuum do not vanish from three points; NOT fired. (J6) orthonormal combinations of
    generator densities fail to be independent currents on the window sea; NOT fired. Decisions for the
    maintainer: (1) whether J3's current-boson clause is restated to the isomorphism of this result, with the
    physical identification (that the field's channel algebra is realised by the boundary-mode densities) kept
    as the premise's only remaining content; (2) whether hypothesis (M) of clause (vii), the null-plane form of
    the Maxwell symplectic flux carried to the Schwarzschild horizon, is to be proved in Gauge Theory Gravity
    in a later result (it is argued here); (3) repointing (C1) for scalar harmonics and (C2) of
    synthesis.horizon-channels-of-scalar-dirac-and-maxwell-fields-are-two-dimensional to the two derived
    results (done as a dated note there, 4 December 2026); (4) the spinor-harmonic completeness (SH) stays cited from memory until a source is read. Prior art,
    not premises, cited from memory and not looked up: J. Schwinger, 1959, for the Schwinger term; D. C. Mattis
    and E. H. Lieb, 1965, for the density algebra (both are the stored imported Fact); S. Coleman, 1975, and
    S. Mandelstam, 1975, for bosonisation; I. B. Frenkel and V. G. Kac, 1980, and A. Pressley and G. Segal,
    1986, for the vertex-operator completion; L.-E. Lundberg, 1976, and A. L. Carey and S. N. M. Ruijsenaars,
    1987, for the second quantisation of one-particle operators with Hilbert-Schmidt off-diagonal parts and its
    cocycle; the partial-wave decomposition of the Klein-Gordon and Maxwell fields on the Schwarzschild horizon
    is the standard one. No novelty is claimed for the bosonisation identities; what is new to the store is
    their statement for the stored generator field and its null vacuum, the state independence within the
    stored class, the harmonic components of the cell densities with the exact condition for their
    orthonormality, the isomorphism with the field channels with the boosts, and the scope statement on fermion
    channels. Link (argued, not used as a premise): the late-time state that the horizon-state results give on
    each generator or channel (synthesis.h-e-on-the-eternal-hole-from-the-hadamard-condition-in-a-kruskal-gauge for
    the eternal hole under its Hadamard and stationarity hypotheses, and the collapse results under the Hadamard
    condition) is the null vacuum, so the state that clauses (ii) and (viii) attach to the currents is that
    late-time state under those hypotheses; the maintainer may use this in the J3 wording. Ledger: transport-absent.
---

## formal
Let $\mathfrak{h} = L^{2}(\R, du)\otimes K$ and $\CAR(\mathfrak{h})$ be the continuum mode space of one horizon generator with its null vacuum $\omega_{0}$ (Theorem \claimref{synthesis.null-vacuum-on-a-horizon-generator}): $P = I_{4}\,d/du$, symbol $P_{-}\otimes\id_{K}$ with $P_{-} = \chi_{(-\infty, 0)}(P)$, $P_{+} = 1 - P_{-}$, $W_{0}(u, v) = \tfrac{I_{4}}{2\pi}(u - v + I_{4}0)^{-1}$, boost $\beta_{t}(\psi(u)) = e^{\kappa t/2}\psi(e^{\kappa t}u)$; numbers are read in $\mathrm{span}\{1, I_{4}\}$, and $\tilde f(q) = \tfrac{1}{2\pi}\int f(u)e^{I_{4}qu}\,du$. For a unit vector $\eta \in K$ and a real Schwartz function $f$, the \emph{current} $j_{\eta}(f)$ is the second quantisation, in the representation of $\omega_{0}$ and on its finite-excitation domain $\mathcal{D}$, of the one-particle operator $M_{f}\otimes|\eta\rangle\langle\eta|$ ($M_{f}$ multiplication by $f$), normal-ordered so that $\omega_{0}(j_{\eta}(f)) = 0$; formally $j_{\eta}(u) = {:}\psi_{\eta}^{*}(u)\psi_{\eta}(u){:}$, point-split against $W_{0}$.
\begin{enumerate}
\item[(i)] \emph{(The current algebra and the Schwinger term; proved.)} For unit vectors $\eta, \eta'$ that are equal or orthogonal, on $\mathcal{D}$,
\[
[j_{\eta}(f), j_{\eta'}(g)] = \langle\eta, \eta'\rangle\,\frac{I_{4}}{2\pi}\int f\,g'\,du = \langle\eta, \eta'\rangle\int_{\R}q\,\tilde f(-q)\,\tilde g(q)\,dq ,
\]
the Schwinger term of coefficient $\tfrac{1}{2\pi}$ per complex chiral component, arising as the cocycle $\operatorname{Tr}(P_{-}M_{f}P_{+}M_{g}P_{-}) - \operatorname{Tr}(P_{-}M_{g}P_{+}M_{f}P_{-})$ although $M_{f}$ and $M_{g}$ commute; its band form is the stored central term $q$ of the density modes (Theorem \claimref{synthesis.fluctuation-forms-of-the-tower-and-density-wave-bosons-of-the-null-vacuum}(vi)).
\item[(ii)] \emph{(The state of the current; proved, except the KMS sentence, whose weak-closure step is argued.)} The restriction of $\omega_{0}$ to the polynomials in the currents of one $\eta$ is quasi-free: $\omega_{0}(j_{\eta}(f)j_{\eta}(g)) = \int_{0}^{\infty}q\,\tilde f(-q)\,\tilde g(q)\,dq$, in position form $\omega_{0}(j_{\eta}(u)j_{\eta}(v)) = -\tfrac{1}{4\pi^{2}}(u - v - I_{4}0)^{-2}$, and every connected function of three or more currents vanishes. Currents of orthogonal $\eta$ are independent: their mixed connected functions vanish. The currents have boost weight $1$, $\beta_{t}(j_{\eta}(f)) = j_{\eta}(f_{t})$ with $f_{t}(u) = f(e^{-\kappa t}u)$, and $\omega_{0}$ is translation and boost invariant on them; on the currents supported in $u > 0$ the restriction of $\omega_{0}$ is KMS at $\beta = 2\pi/\kappa$ for $\beta_{t}$ (with the membership of their Weyl operators in the weak closure of the half-generator algebra argued).
\item[(iii)] \emph{(No choice of state or ordering enters the algebra; proved.)} If the current is normal-ordered against a gauge-invariant quasi-free state whose symbol $P'_{-}$ differs from $P_{-}$ by a trace-class operator, it changes by the number $-\operatorname{Tr}((P'_{-} - P_{-})M_{f}\otimes|\eta\rangle\langle\eta|)$, and the commutator of (i) is unchanged; the state of the current is the restriction of the state of the fermions and adds no choice to it.
\item[(iv)] \emph{(Partial waves of the generator densities; proved.)} Let the horizon sphere, of radius $R$, be divided into $N$ cells of area $s$, one generator $g$ with centre $x_{g}$ and one unit vector $\eta_{g}$ per cell, the $\eta_{g}$ orthonormal, and $j_{g} = j_{\eta_{g}}$. For a real $A \times N$ matrix $c$ put $J_{a}(f) = \sum_{g}c_{ag}\,j_{g}(f)$. Then $[J_{a}(f), J_{b}(g)] = (cc^{T})_{ab}\,\tfrac{I_{4}}{2\pi}\int f\,g'\,du$, and the $J_{a}$ are $A$ independent currents with the commutator and state of (i) and (ii) exactly when the rows of $c$ are orthonormal; hence $A \le N$. For the harmonic rows $c_{\ell m, g} = (s/R^{2})^{1/2}\,Y_{\ell m}(x_{g})$, $Y_{\ell m}$ real harmonics orthonormal on the unit sphere, orthonormality holds exactly when the cell centres, with the weight $s/R^{2}$, integrate every product $Y_{\ell m}Y_{\ell' m'}$ of the chosen harmonics exactly: for the six cells centred at $\pm e_{i}$ (the octahedron) it holds for $\ell \le 1$ and fails at $\ell = 2$. A rotation that permutes the cells, acting on the fermions by $\eta_{g} \mapsto \eta_{Rg}$ up to phases, maps $J_{\ell m}$ to $\sum_{m'}D^{\ell}_{m'm}(R)\,J_{\ell m'}$, the rotation matrix of the degree-$\ell$ harmonics.
\item[(v)] \emph{(The field channel; proved.)} For the massless scalar field on the Schwarzschild exterior let $\phi(V, x)$ be its datum on the whole generators of the future horizon of the Kruskal extension, $V \in \R$ an affine parameter with the bifurcation sphere at $V = 0$ (the exterior's future horizon is $V > 0$), $x$ on the unit sphere, $R = 2M$, with the horizon flux of the Klein-Gordon symplectic current $\sigma_{H}(\phi_{1}, \phi_{2}) = \int dV\,R^{2}d\Omega\,(\phi_{1}\partial_{V}\phi_{2} - \phi_{2}\partial_{V}\phi_{1})$. With $u_{\ell m}(V) = R\int\phi(V, x)Y_{\ell m}(x)\,d\Omega$ (the horizon value of the channel field $u$ of $\phi = r^{-1}u\,Y_{\ell m}$ in Theorem \claimref{synthesis.horizon-channels-of-scalar-dirac-and-maxwell-fields-are-two-dimensional}(1)), $\sigma_{H} = \sum_{\ell \ge 0, m}\int dV\,(u_{1,\ell m}\partial_{V}u_{2,\ell m} - u_{2,\ell m}\partial_{V}u_{1,\ell m})$, the sum over all channels by the completeness of the spherical harmonics (Theorem \claimref{synthesis.spherical-harmonics-of-the-two-sphere-derived-with-their-completeness}(v)). Quantised with the unit $I_{4}$ and the sign fixed by positive null energy, $j^{\phi}_{\ell m} = \pi^{-1/2}\partial_{V}u_{\ell m}$ satisfies $[j^{\phi}_{\ell m}(f), j^{\phi}_{\ell' m'}(g)] = \delta_{\ell\ell'}\delta_{mm'}\tfrac{I_{4}}{2\pi}\int f\,g'\,dV$, the commutator of (i); its null vacuum (the quasi-free state annihilated by the positive-$P$ parts) has the two-point function of (ii); the channel's null energy $\int(\partial_{V}u_{\ell m})^{2}dV$ is $\pi\int j^{\phi\,2}_{\ell m}\,dV$, in modes $\tfrac12\sum_{n}\rho_{-n}\rho_{n}$ (the Sugawara coefficient of one complex chiral fermion); and $\partial_{V}u$ has boost weight $1$.
\item[(vi)] \emph{(The isomorphism; proved.)} For every orthonormal family $\{J_{a}\}$ of (iv) and every injective assignment $a \mapsto (\ell(a), m(a))$ there is a unique unitary $U$ from the closure of the polynomials in the $J_{a}(f)$ applied to the fermion vacuum $\Omega$ onto the closure of the polynomials in the $j^{\phi}_{\ell(a)m(a)}(f)$ applied to the channel vacuum $\Omega_{\phi}$, with $U\Omega = \Omega_{\phi}$ and $U J_{a}(f)U^{*} = j^{\phi}_{\ell(a)m(a)}(f)$ on polynomial vectors; it intertwines the null translations and the boosts, and with the harmonic rows of (iv) it intertwines the rotations that permute the cells. The same holds with a single $j_{\eta}$ for one channel. Within one current family the commutator of (i), the vanishing of the connected functions and the boost weight are what the identification uses; the isomorphism is on the neutral sector (the fermion charge of $\Omega$) only (the charged sectors, which a full bosonisation reaches with the compact zero mode, are not in its domain). \emph{Charge lattice (argued).} A vertex operator $e^{\,q\phi_{a}}$ of the boson of the row $c_{a}$ lies in the fermion algebra of the cells exactly when $q\,c_{a} \in \mathbb{Z}^{N}$; for the octahedral rows of degree $1$, $c_{1m} = \pm 2^{-1/2}$ on one antipodal pair of cells and $0$ elsewhere, the least such charge is $q = \sqrt2$, with charge vector $e_{+i} - e_{-i}$: the flip bilinear between the two antipodal generators, of weight $1$; the degree-$0$ row needs $q = \sqrt6$, the product of all six fermions. By contrast, for an orthonormal basis $\{\eta'_{n}\}$ of $\mathrm{span}\{\eta_{g}\}$ the currents $j_{\eta'_{n}}$ lie in the span of the $j_{g}$ for all $f$ only if each $\eta'_{n}$ is a multiple of one $\eta_{g}$: otherwise $j_{\eta'}$ contains the flip bilinears $\psi_{\eta_{g}}^{*}\psi_{\eta_{h}}$, $g \ne h$, which move a fermion between generators.
\item[(vii)] \emph{(Maxwell channels; proved given hypothesis (M).)} The horizon one-forms on the sphere split orthogonally into exact and co-exact parts with no harmonic part (Theorem \claimref{synthesis.hodge-split-of-tangent-fields-on-the-two-sphere-derived}(iii), (v)), and the fields $(\ell(\ell+1))^{-1/2}\nabla_{S}Y_{\ell m}$ and $(\ell(\ell+1))^{-1/2}\star\nabla_{S}Y_{\ell m}$, $\ell \ge 1$, with $\star a = a \cdot (I_{3}x)$ the quarter turn in the tangent plane, are an orthonormal basis of the square-integrable tangent fields (the same theorem, (vi)); $\int\langle\nabla_{S}Y, \nabla_{S}Y'\rangle\,d\Omega = \ell(\ell+1)\int YY'\,d\Omega$. Under the hypothesis (M) that the Maxwell symplectic flux through the horizon, in the gauge $n \cdot A = 0$, is $\int dV\,R^{2}d\Omega\,\langle\partial_{V}A_{\perp 1}, A_{\perp 2}\rangle - (1 \leftrightarrow 2)$ with the positive transverse inner product (the form of the null-plane photon data, carried to the horizon sphere; argued), the channel functions $e_{\ell m}, b_{\ell m}$ defined by $R A_{\perp} = \sum_{\ell \ge 1, m}(\ell(\ell+1))^{-1/2}(e_{\ell m}\nabla_{S}Y_{\ell m} + b_{\ell m}\star\nabla_{S}Y_{\ell m})$ carry the scalar channel form, so $\pi^{-1/2}\partial_{V}e_{\ell m}$ and $\pi^{-1/2}\partial_{V}b_{\ell m}$ are gauge-invariant chiral currents with the commutator of (i), two per $(\ell, m)$, none at $\ell = 0$; (vi) applies to them.
\item[(viii)] \emph{(Dirac channels; proved given hypothesis (SH).)} Under the hypothesis (SH) that the eigenfields of the sphere operator $\tilde T$ of Theorem \claimref{synthesis.horizon-channels-of-scalar-dirac-and-maxwell-fields-are-two-dimensional} span the square-integrable even fields on the sphere (completeness of the spinor harmonics, cited from memory; it is the spinor half of the fact (C1) of that theorem, under another name), take $K$ to be the transverse space of the horizon Dirac field and $\{\eta_{n}\}$ an orthonormal basis of eigenfields: then $\CAR(\mathfrak{h})$ is generated by the mutually anticommuting channel algebras $\CAR(L^{2}(\R, dV)\otimes\eta_{n})$, and $\omega_{0}$ is their product state, the null vacuum on each channel, since its symbol $P_{-}\otimes\id_{K}$ is diagonal in every orthonormal basis of $K$.
\end{enumerate}
Transport-absent. The result does not prove that a field's channel \emph{is} the current of the boundary modes: (vi) is an isomorphism between two systems with the same algebra, state, translations and boosts, and the identification of the two is the content of the modelling premise J3 (\claimref{hawking.joint-j3-s-wave-reduction}) that this result leaves.

## technical
The stored continuum field of one horizon generator is a chiral fermion on a line with its null vacuum. Its normal-ordered density, defined as the second quantisation of multiplication by a test function, has the Schwinger term: the commutator of two densities is the number $\tfrac{I_{4}}{2\pi}\int f g'$, which arises from the filled sea even though the multiplication operators commute, and which is the continuum form of the stored central term of the band density modes. In the null vacuum the densities form a quasi-free system: their two-point function is $-\tfrac{1}{4\pi^{2}}(u - v - I_{4}0)^{-2}$ and all higher connected functions vanish, by the cycle identity for Cauchy kernels; they have boost weight one, and on half a generator they are thermal at the Hawking period by restriction of the stored fermion statement. Changing the reference state by a trace-class amount shifts the density by a number and leaves the commutator alone, so neither the algebra nor the state of the current adds a choice to what the store fixes for the fermions. Orthonormal combinations of the densities of different generators are again independent currents with the same term; with spherical harmonics as coefficients they are the partial waves of the density, rotation covariant, provided the cells integrate the harmonics exactly (true for the octahedron up to degree one, not two), and there are at most as many as cells. On the other side, the datum of a massless scalar on the whole generators of the Schwarzschild horizon (the Kruskal extension, affine parameter over the whole line, the bifurcation sphere at its origin) splits, by orthonormality and the completeness of the spherical harmonics (derived in the store), into channels whose symplectic form is that of a chiral field, and the derivative of a channel divided by $\sqrt{\pi}$ has exactly the fermion current's commutator, vacuum two-point function, Sugawara energy and boost weight. Hence each orthonormal family of density partial waves is unitarily equivalent, with vacuum, translations, boosts and (for harmonic rows) rotations, to the corresponding scalar channels; Maxwell channels behave the same way, two per $(\ell, m)$ from $\ell = 1$, given the Hodge split of tangent fields on the sphere (derived in the store) and an argued form of the Maxwell flux on the horizon; the Dirac field splits into its spinor-harmonic channels given their completeness. The currents of fermion channels in a basis that is not the cells' are not combinations of the cell densities, so the rotation-covariant identification goes through the density partial waves, not through rotated fermion channels.

(30 December 2026.) The completeness of the spinor harmonics, the hypothesis (SH) that clause (viii) takes as given, is a theorem of the store, clause (v) of \claimref{synthesis.spinor-harmonics-of-the-two-sphere-as-restricted-monogenics-derived-with-completeness}, so the split of the Dirac field into channels no longer rests on a fact cited from memory. For the spin-$2$ channels, which this result does not treat, the completeness of the tensor harmonics is \claimref{synthesis.tensor-harmonics-of-the-two-sphere-derived-with-their-completeness}.

## lay
Near a black hole's horizon, each light ray carries particles of matter, and the way their density ripples along the ray behaves exactly like a separate kind of wave, a boson; this is a textbook fact about one-dimensional matter called bosonisation. Here it is proved for the framework's horizon modes with the exact numbers: how the ripples fail to commute, what state they are in, and how they change under the horizon's stretching. Combining the ripples of many rays with the patterns of spherical harmonics gives ripples that behave like the separate spherical-wave pieces of a field such as light or a massless scalar, and they match those pieces exactly, piece by piece: for a massless scalar outright, for light given an assumed form of its energy flux on the horizon, and for matter particles given that the spinor patterns on the sphere are complete. What remains assumed is that the field's pieces are these ripples, rather than merely behaving identically to them.

## one-liner
On a horizon generator the null-vacuum fermion density has the Schwinger term $\tfrac{I_{4}}{2\pi}\int f g'$, a quasi-free state and boost weight $1$, with no choice of state or ordering; orthonormal (harmonic) combinations of the generator densities are unitarily equivalent, with vacuum, translations, boosts and rotations, to the partial-wave channels of a massless scalar on the Schwarzschild horizon (and of Maxwell given (M), Dirac given (SH)), but not identical to them.
