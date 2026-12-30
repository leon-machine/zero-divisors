---
id: synthesis.one-loop-running-of-the-four-curvature-couplings-of-the-linear-rung-field-about-the-conformal-point
kind: claim
version: 1
title: 'One-loop running of the rung field''s four curvature couplings about the conformal point'
status: proved
region: synthesis
subject: quantum-fields
tags: [running-and-unification, curvature-and-field-equations, gauge-fields, undetermined-input]
proposed_by:
  kind: ai
  session: 2026-12-30-decidable
ai_involved: 'yes'
credit:
- name: Leon Butler
  role: direction
- name: Claude Fable 5.2
  role: proposal, proof and drafting
  source: run 2026-12-30-decidable
review: draft
about:
- obj.field-theory.single-algebra-field
- obj.synthesis.gtg-flat-spacetime-gauge-fields
derivations:
- name: main
  uses:
  - synthesis.curvature-couplings-of-the-linear-rung-field-and-the-normal-pair-mixed-with-the-first-order-field@2
  - synthesis.one-loop-closure-of-the-rung-field-d-term-action-and-the-two-family-couplings@1
  - synthesis.rung-field-d-term-action-and-tree-masses-on-the-lift-locus@6
  - synthesis.linear-rung-field-has-a-neutral-normal-pair-in-the-scalon-sum@5
  - synthesis.attachment-modules-give-sakharov-weights-cancelling-at-three-separate-generations@5
  - synthesis.krein-quartet-drops-from-the-induced-einstein-hilbert-coefficient-only-under-a-regulator-that-treats-it-alike@3
  - synthesis.imported-heat-kernel-coefficients-and-background-field-gauge@2
  - synthesis.one-loop-vacuum-polarisation-extends-without-a-regulator-and-ward-preserving-extensions-differ-only-by-the-renormalisation-constants@5
  - synthesis.imported-general-quartic-running-and-two-doublet-renormalisation-group-equations@1
  - synthesis.rung-field-quartics-run-to-strong-coupling-within-a-few-tev-on-the-transmutation-branch@5
  - synthesis.kasner-approach-coupled-modes-reach-measured-tilt-only-by-a-fitted-curvature-coupling@4
  - synthesis.tree-level-curvature-couplings-stay-blue-at-the-isotropic-kasner-point@5
  proof: proof-main.tex
checked_by:
- kind: proof
  derivation: main
- kind: check
  ref: check.py::check_zero_point_logarithm_of_a_helicity_family_and_the_stored_weights
- kind: check
  ref: check.py::check_gauge_sector_mode_determinant_at_gauge_parameter_one
- kind: check
  ref: check.py::check_static_and_kinetic_logarithms_combine_to_the_conformal_combination
- kind: check
  ref: check.py::check_kinetic_logarithm_at_gauge_parameter_one
- kind: check
  ref: check.py::check_stored_heat_kernel_coefficient_gives_the_same_scalar_and_weyl_logarithms
- kind: check
  ref: check.py::check_stored_heat_kernel_coefficient_gives_the_static_logarithm_of_the_gauge_and_scalar_block
- kind: check
  ref: check.py::check_linear_system_of_the_four_curvature_couplings
- kind: check
  ref: check.py::check_sign_of_the_departure_and_the_tilt_window
lineage:
  motivated_by:
  - synthesis.curvature-couplings-of-the-linear-rung-field-and-the-normal-pair-mixed-with-the-first-order-field
  - synthesis.one-loop-closure-of-the-rung-field-d-term-action-and-the-two-family-couplings
  - synthesis.no-single-curvature-coupling-serves-the-sakharov-zero-and-the-kasner-tilt
extraction:
  open_problem: op.curvature-coupling-across-subjects
  maintainer_pass_2026_12_30:
    by: maintainer-2026-12-30
    date: '2026-12-30'
    note: 'Wording only, version kept (formal level, proof and checks untouched). Leon Butler''s decisions of 30 December 2026 on this result: the open problem is settled by its last exit, at one loop and under (L), (A), (Z); and the stored reading of the four couplings is the conformal point, in place of the tree reading, which answers decision (1) of the note below (the tree reading is not given a scale; it is replaced). The adopted reading is stated in the four-couplings result, version 2. A dated paragraph at the technical level, a closing paragraph at the lay level and a closing sentence of the one-liner say so and say how the clauses read at the adopted reading. Where the formal level says "the stored tree reading" it means the reading stored from 9 November to 30 December 2026.'
  note: >-
    Filed against op.curvature-coupling-across-subjects, on the last exit of its success clause (a derivation of
    the curvature coupling of the rung field's doublets beyond tree level) and on its third attack item, which
    records the one-loop form, a multiple of the departure from the conformal value, as cited from memory and
    not derived, and the running of xi_8 + I_4 xi_9 through the family form as argued and not computed. Both are
    derived here, for the four invariant couplings of the stored four-couplings result. Route: constant values
    of the rung field on the Einstein static field, where the fluctuation operators have explicit spectra built
    on the stored ones (the attachment's helicity families; the quartet at gauge parameter one), so the
    logarithm of the regulated zero-point sum is an exact rational function of the masses; the logarithm of the
    kinetic term from the flat field by the stored extension rule. New to the store: the mode determinant of
    the time component, exact part and scalars at gauge parameter one; the static logarithm with its term
    linear in the curvature scalar; the kinetic coefficient 2 at gauge parameter one (the stored formula has
    the Landau value 3); the identity that puts the two together; the linear system and its closed form; the
    cone criterion. Kill conditions registered before computing, and their outcome. (a) The store lacks a loop
    rule the computation needs: fired in part, and what was missing is named as hypotheses (A) and (Z); the
    massive spectra and the kinetic coefficient at gauge parameter one are derived in the proof, not assumed.
    (b) The conformal point is not fixed at one loop: did not fire; it is fixed for the scalar, Weyl and gauge
    loops together, and the gauge and Weyl loops are conformal only when the static and the kinetic logarithm
    are both taken (clause (iv)). (c) The flat limit at gauge parameter one does not reproduce the stored
    formula: did not fire; it reproduces it exactly, the kinetic 2 and the mixing term adding to the Landau 3.
    (d) The map does not close on the four invariants: did not fire. (e) The sign criterion fails at the stored
    inputs: did not fire (the criterion's quantity is about 0.01 against a bound of 1 along the numerically
    integrated flow; with the couplings frozen it is below 0.07, exactly). (f) The stored form
    Y_2 is not tr M_F M_F^dag: did not fire. What is assumed and named: (L), the stored one-loop formula on the
    flat field, used for the Weyl loop's kinetic logarithm Y_2 and as the comparison in clause (iv); (A), the
    gauge-fixed action at gauge parameter one whose loops are computed; (Z), that the one-loop logarithm is a
    local covariant term of dimension four read on the Einstein static field from the regulated zero-point sum,
    as the stored induced-gravity results read their coefficients (for each fluctuation operator of Laplace
    type this locality is the stored heat-kernel Fact, pinned; the Fact is imported and partly from memory).
    The Krein premise enters as in the stored results pinned here (the sign of the time component's zero-point
    energy, clause (K1); gauge parameter one as the stored convention) and no assumes edge is declared. What is
    NOT shown: anything beyond one loop (the conformal value is not expected to stay fixed at higher loops in
    every scheme; from memory); loops of the gravitational field itself; the running of the gauge and family
    couplings and of the quartics used in clause (viii), which are the stored one-loop ones, with the smaller
    family coupling set proportional to the larger; error control for the numerical integration of clause
    (viii) (a Runge-Kutta integration in floating point, reproducible from Step 9 of the proof, not a
    certified enclosure). Candour on clause (viii): along the same one-loop flow the quartics k_1 = k_2 turn
    negative above about 6.6 TeV (both doublets carry the top-strength coupling in the covariant completion), so
    the quartic is not bounded below there; the linear system for the curvature couplings is still defined and
    the couplings stay small (the largest of 8|k_1|, 4|k_3|, 4|k_10| is below 0.3), but the flow from the D-term
    point is not a statement that the stored action is stable up to the ceiling. Prior art, not premises: the
    statement that at one loop the departure from the conformal coupling renormalises multiplicatively, as a
    mass term does, in gauge theories with scalars and fermions, is standard (Buchbinder, Odintsov and Shapiro,
    Effective Action in Quantum Gravity, 1992; from memory, not read); its one-doublet form
    16 pi^2 beta_xi = (xi - 1/6)(12 lambda + 6 y_t^2 - (3/2) g'^2 - (9/2) g^2) for V = (lambda/4) phi^4 was
    looked up on 30 December 2026 (T. Markkanen, Vacuum stability in the early universe and the backreaction of
    classical gravity, arXiv:1707.03415, equation (3.5), read through a fetched copy of the text; the same form
    is equation (7) of M. Herranen, T. Markkanen, S. Nurmi and A. Rajantie, arXiv:1407.3141, confirmed in review
    through a fetched copy, not read by the author), and the one-doublet limit of clause (v) agrees with it
    term by term (the check's one-doublet instance: k_1 = lambda/4, the family coupling on c only with
    y = y_t/sqrt 2, acting on the form A of one doublet, factor 12 lambda + 6 y_t^2 - (9/2) g^2 - (3/2) g'^2).
    The two-doublet mass-matrix running that clause (v) reproduces (48 k_1 = 6 lambda_1, 16 k_3 + 8 k_10 =
    4 lambda_3 + 2 lambda_4, 8 k_3 + 16 k_10 + 24 k_8 = 2 lambda_3 + 4 lambda_4 + 6 lambda_5) is from memory. No
    novelty is claimed beyond the statement for the series' field and the exact checks. Decisions for the
    maintainer: (1) whether the stored reading "all four couplings zero" is to carry the scale at which it is
    imposed, since it is not preserved by the running (clause (vi)); (2) whether the record's sentence that the
    couplings to Re Q and Im Q vanish only by tuning is to cite the slope -4z computed here; (3) whether
    hypotheses (A) and (Z) are to be recorded as conventions of the description beside the gauge-parameter
    convention of 4 December 2026; (4) whether Markkanen's equation is to be imported as a Fact (it is used
    here as a comparison only); (5) no assumes edge is declared; (6) the ledger. The argument is transport-absent (it uses no transport
    structure). The ledger the store computes is essential, because that ledger is a function of the pins alone
    (essential when every derivation pins a result that is itself essential) and the results that define the
    rung field, its D-term action, the family coupling and the stored spectra are all computed essential; the
    stored one-loop closure result, whose text also says transport-absent, computes essential for the same
    reason. The pins cannot be dropped without unpinning the object the statement is about, and a declared
    ledger class is a maintainer's field. Whether to declare one here and on the closure result is the
    maintainer's decision.
---

## formal
Units $\hbar = c = 1$. \emph{Setting.} The linear rung field $c$ of \claimref{synthesis.linear-rung-field-has-a-neutral-normal-pair-in-the-scalon-sum} with its eight real components $\varphi$ of kinetic coefficient one, the ten-invariant quartic $V$ with coefficients $k_{1}, \dots, k_{10}$, the gauge couplings $g$, $g'$ of the slot generators $t_{A} \in \{T_{1}, T_{2}, T_{3}, Y\}$ (real antisymmetric maps of the components, $g_{A} = g, g, g, g'$) and one family coupled covariantly with $y$ on $c$ and $\tilde{y}$ on $c^{*}$, all as in \claimref{synthesis.one-loop-closure-of-the-rung-field-d-term-action-and-the-two-family-couplings}: $S = |y|^{2} + |\tilde{y}|^{2}$, $z = \bar{y}\tilde{y} = z_{1} + I_{4}z_{2}$, $M_{F}(\varphi)$ the mass matrix of the Weyl fields, $Y_{2}$ the symmetric map with $\varphi\cdot Y_{2}\varphi = \tr M_{F}M_{F}^{\dagger} = 12S\mathsf{N} + 24\operatorname{Re}(z\bar{Q})$. Write $M_{V}^{2}(\varphi)$ for the $4 \times 4$ form $g_{A}g_{B}\,(t_{A}\varphi)\cdot(t_{B}\varphi)$ and $G(\varphi) = \sum_{A}g_{A}^{2}\,(t_{A}\varphi)(t_{A}\varphi)^{\mathsf T}$, so $\tr G = \tr M_{V}^{2}$. A \emph{curvature coupling} is an invariant quadratic form $F(\varphi) = \varphi\cdot\hat\xi\varphi = 2(\xi_{N}\mathsf{N} + \xi_{m}m + \xi_{8}\operatorname{Re}Q + \xi_{9}\operatorname{Im}Q)$ (\claimref{synthesis.curvature-couplings-of-the-linear-rung-field-and-the-normal-pair-mixed-with-the-first-order-field}(i)); it enters through $U = V + \tfrac12R_{s}F$, where $R_{s}$ is the curvature scalar of the gravitational field $(\hb, \Omega)$ (Definition \claimref{obj.synthesis.gtg-flat-spacetime-gauge-fields}) with the sign for which $R_{s} = 6/a^{2}$ on the Einstein static field of radius $a$: the scalar fluctuations at a constant value on that field of unit radius have squared frequencies $k^{2} - 1$ plus the eigenvalues of $V'' + 6\hat\xi$, so $\hat\xi = \tfrac16$ is the coupling whose spectrum is the stored one, energies $k$ with multiplicity $k^{2}$ (\claimref{synthesis.attachment-modules-give-sakharov-weights-cancelling-at-three-separate-generations}). The \emph{departure} is $\hat{X} = \hat\xi - \tfrac16$, with components $X = (X_{N}, X_{m}, X_{8}, X_{9}) = (\xi_{N} - \tfrac16, \xi_{m}, \xi_{8}, \xi_{9})$; the stored tree reading is $X = (-\tfrac16, 0, 0, 0)$. A dot is $16\pi^{2}\,d/d\ln\mu$.

\emph{Hypotheses, none a premise of the store beyond the pinned results.} (L) The stored one-loop formula on the flat field, $16\pi^{2}\beta_{V} = \tfrac12[\tr V''^{2} + 3\tr M_{V}^{4} - 2\tr(M_{F}M_{F}^{\dagger})^{2}] + \varphi\cdot\gamma_{0}\nabla V$, $\gamma_{0} = Y_{2} + 3\sum_{A}g_{A}^{2}t_{A}t_{A}$ (hypothesis (L) of the closure result; its gauge terms in Landau gauge). (A) \emph{The action whose loops are computed}: the kinetic term $\tfrac12|\nabla\varphi - \sum_{A}g_{A}A^{A}\,t_{A}\varphi|^{2}$, the term $U$, the family coupling, and the gauge vectors fixed covariantly at gauge parameter one with their ghosts, the stored convention (clause (K1) of the Krein premise gives the time component's zero-point energy the sign of the others). (Z) \emph{The scheme on a gravitational field}: the one-loop logarithm is a local covariant term of dimension four (for each fluctuation operator of Laplace type it is the coefficient $a_{4}$ of Fact \claimref{synthesis.imported-heat-kernel-coefficients-and-background-field-gauge}(i), (ii)), so on constant values it is a quadratic polynomial in $R_{s}$ fixed by the flat field and one other field; on the Einstein static field it is read from the regulated zero-point sum $\tfrac12\sum_{\mathrm{bosons}}\omega - \tfrac12\sum_{\mathrm{fermions}}\omega$ with a smooth cut-off at $\omega = L$, as the stored induced coefficients are. For the gauge and scalar block the two readings agree: the coefficient $a_{4}$ of the Fact, with the mixing read as a connection, gives the same static logarithm as the zero-point sum (clause (iii)). Standard one-loop rules are used and not derived: the second-order term of the effective action with free contractions, and the one-loop energy as half the frequency integral of the logarithm of the determinant. (Z) concerns the logarithm only: the terms that grow as powers of $L$ depend on the regulator (\claimref{synthesis.krein-quartet-drops-from-the-induced-einstein-hilbert-coefficient-only-under-a-regulator-that-treats-it-alike}) and are not used. If the energy density's logarithm is $-\tfrac{1}{32\pi^{2}}\mathfrak{B}\ln L$ and the logarithm of the kinetic term is $\tfrac{1}{16\pi^{2}}\nabla\varphi\cdot\gamma\nabla\varphi$ per unit of $\ln\mu$, the running is $16\pi^{2}\beta_{U} = \tfrac12\mathfrak{B} + \varphi\cdot\gamma\nabla U$, the form of (L).
\begin{enumerate}
\item[(i)] \emph{(Logarithm of a helicity family; proved.)} For modes of squared frequency $k^{2} + \mu$ with multiplicity $k^{2} - s^{2}$,
\[
(k^{2} - s^{2})\sqrt{k^{2} + \mu} = k^{3} + (\tfrac12\mu - s^{2})\,k - \frac{\mu^{2} + 4s^{2}\mu}{8k} + O(k^{-3}),
\]
so the regulated sum $\tfrac12\sum\omega f(\omega/L)$ has the logarithm $-\tfrac{1}{16}(\mu^{2} + 4s^{2}\mu)\ln L$ per state for every smooth $f$ with $f(0) = 1$, and for $f(1) = 0$ the term $-\tfrac12(\tfrac12\mu + s^{2})L^{2}\int_{0}^{1}xf$, which gives the stored weights $1 - 6\xi$, $1$ and $-4$.
\item[(ii)] \emph{(The modes at a constant value, gauge parameter one; proved given (A).)} On the Einstein static field of unit radius the Weyl fields have $s = \tfrac12$ and $\mu$ the eigenvalues of $M_{F}M_{F}^{\dagger}$; the coexact parts of the vectors have $s = 1$ and $\mu$ the eigenvalues of $M_{V}^{2}$; the ghosts are unchanged; and on each scalar harmonic the four time components, the four exact parts and the eight scalars form a block whose determinant, with $p^{2}$ the squared Euclidean frequency plus $k^{2} - 1$ and $\mathcal{S} = V'' + R_{s}\hat\xi$, is
\[
\det(p^{2} + M_{V}^{2})\,\det(p^{4} + p^{2}\mathcal{S} + G\mathcal{S})\,p^{-8},
\]
a function of $p^{2}$ alone (on the lowest harmonic, which has no exact part, the first factor is absent). Its roots $p^{2} = -\mu_{j}$ have $\sum_{j}\mu_{j} = \tr M_{V}^{2} + \tr\mathcal{S}$ and $\sum_{j}\mu_{j}^{2} = \tr M_{V}^{4} + \tr\mathcal{S}^{2} - 2\tr(G\mathcal{S})$.
\item[(iii)] \emph{(The static logarithm; proved given (A), (Z).)} On the Einstein static field of radius $a$, $R_{s} = 6/a^{2}$, the regulated zero-point energy per unit volume has the logarithm $-\tfrac{1}{32\pi^{2}}\mathfrak{B}\ln L$ with
\[
\mathfrak{B} = \tr(V'' + R_{s}\hat{X})^{2} + 3\tr M_{V}^{4} + R_{s}\tr M_{V}^{2} - 2\tr\bigl(G(V'' + R_{s}\hat\xi)\bigr) - 2\tr\bigl[(M_{F}M_{F}^{\dagger})^{2} + \tfrac16R_{s}M_{F}M_{F}^{\dagger}\bigr] .
\]
The gauge and scalar part is also half the integrand of $a_{4}$ of the Fact for the block of the four vectors and the eight scalars, the mixing read as a connection $\omega$: $E = -\Ric - \tfrac34M_{V}^{2}$ on the vectors, $E = -\mathcal{S} + G$ on the scalars, $\sum\tr[\omega_{\mu}, \omega_{\nu}]^{2} = -\tfrac32\tr M_{V}^{4}$, and $\tfrac12\tr E^{2} + \tfrac16R_{s}\tr E + \tfrac{1}{12}\tr\Omega^{2}$ equals $\tfrac12[\tr(V'' + R_{s}\hat{X})^{2} + 3\tr M_{V}^{4} + R_{s}\tr M_{V}^{2} - 2\tr(G\mathcal{S})]$ up to terms independent of $\varphi$, on the flat field and on the Einstein static field (computed exactly, a second route that uses no zero-point sum).
\item[(iv)] \emph{(The kinetic logarithm and the conformal combination; proved given (A), (Z); the Weyl part of $\gamma_{1}$ given (L).)} At gauge parameter one the logarithm of the kinetic term is $\gamma_{1} = Y_{2} + 2\sum_{A}g_{A}^{2}t_{A}t_{A}$, and for every $\varphi$, every invariant $\hat\xi$ and every $R_{s}$
\[
\tfrac12\mathfrak{B} + \varphi\cdot\gamma_{1}\nabla U = 16\pi^{2}\beta_{V} + \tfrac12R_{s}\bigl[2\tr(V''\hat{X}) + 2\,\varphi\cdot\gamma_{0}\hat{X}\varphi\bigr] + \tfrac12R_{s}^{2}\tr\hat{X}^{2},
\]
with $\beta_{V}$ the stored formula of (L): the flat part is (L) itself, the kinetic $2$ and the mixing term $-2\tr(GV'')$ adding to the Landau $3$. Neither logarithm of the gauge loop is a multiple of $\hat{X}$ alone: at $\hat{X} = 0$ the static one is $+\tfrac13R_{s}\tr M_{V}^{2}$ and the kinetic one $-\tfrac13R_{s}\tr M_{V}^{2}$; for the Weyl loop they are $\mp\tfrac16R_{s}\tr M_{F}M_{F}^{\dagger}$.
\item[(v)] \emph{(The linear system; proved given (L), (A), (Z).)} $\beta_{F}(\varphi) = \tfrac{1}{16\pi^{2}}[2\tr(V''(\varphi)\hat{X}) + 2\varphi\cdot\gamma_{0}\hat{X}\varphi]$ is again an invariant quadratic form, and $\dot{X} = \mathbf{L}X$ with the symmetric matrix, on $(\mathsf{N}, m, \operatorname{Re}Q, \operatorname{Im}Q)$,
\[
\mathbf{L} = d_{0} + \begin{pmatrix} 24(k_{1} + k_{2}) + 16k_{3} + 8k_{10} & 24(k_{1} - k_{2}) & 12(k_{4} + k_{6}) + 24z_{1} & 12(k_{5} + k_{7}) + 24z_{2}\\ 24(k_{1} - k_{2}) & 24(k_{1} + k_{2}) - 16k_{3} - 8k_{10} & 12(k_{4} - k_{6}) & 12(k_{5} - k_{7})\\ 12(k_{4} + k_{6}) + 24z_{1} & 12(k_{4} - k_{6}) & 8k_{3} + 16k_{10} + 24k_{8} & 24k_{9}\\ 12(k_{5} + k_{7}) + 24z_{2} & 12(k_{5} - k_{7}) & 24k_{9} & 8k_{3} + 16k_{10} - 24k_{8} \end{pmatrix},
\]
$d_{0} = 12S - \tfrac92g^{2} - \tfrac32g'^{2}$. So the conformal point $X = 0$ is fixed at one loop, for the scalar, Weyl and gauge loops together, and the departure runs as a mass form would. In (L) the components are renormalised by the symmetric map $\gamma$, so the kinetic form stays the unit one: $\hat{X}$ is the curvature form less one sixth of the kinetic form.
\item[(vi)] \emph{(The D-term point and the tree reading; proved given (v).)} At the D-term point the scalar and gauge loops are diagonal, $-(3g^{2} + g'^{2})$ on $\mathsf{N}$, $-3g^{2} + g'^{2}$ on $m$, $-(6g^{2} + 2g'^{2})$ on $\operatorname{Re}Q$, $\operatorname{Im}Q$; the family adds $12S$ to each and the mixing $24z$ between $\mathsf{N}$ and $Q$. From the tree reading $\dot\xi_{N} = -\tfrac16\mathbf{L}_{NN}$, $\dot\xi_{m} = -4(k_{1} - k_{2})$ and $\dot\xi_{8} + I_{4}\dot\xi_{9} = -4z - 2(k_{4} + k_{6}) - 2I_{4}(k_{5} + k_{7})$: no one of the four stays zero unless its slope vanishes. The plane $X_{8} = X_{9} = 0$ is invariant exactly when $k_{4} = k_{6} = -z_{1}$ and $k_{5} = k_{7} = -z_{2}$; on the stored branch $k_{4} = \dots = k_{7} = 0$ that is $z = 0$, one family coupling only.
\item[(vii)] \emph{(The sign of the departure; proved.)} Let the couplings be continuous on $[t_{0}, t_{1}]$, $t = \ln\mu$, and write $\mathbf{L} = \bigl(\begin{smallmatrix}a & b^{\mathsf T}\\ b & D\end{smallmatrix}\bigr)$, $u = (X_{m}, X_{8}, X_{9})$, $\delta$ the largest eigenvalue of $D - a$, $\delta^{+} = \max(\delta, 0)$. Then $\tfrac{d}{dt}(X_{N}^{2} - |u|^{2}) = \tfrac{1}{8\pi^{2}}[a(X_{N}^{2} - |u|^{2}) - u\cdot(D - a)u]$. If $X(t_{0}) = (X_{N}^{0}, 0, 0, 0)$ with $X_{N}^{0} < 0$ and $\Theta(t) = \tfrac{1}{16\pi^{2}}\int_{t_{0}}^{t}|b(s)|\exp\bigl(\tfrac{1}{16\pi^{2}}\int_{s}^{t}\delta^{+}\bigr)ds < 1$ on the interval, then $|u(t)| \le \Theta(t)\,|X_{N}(t)|$ and $X_{N}(t) < 0$ there: the form $\hat{X}$ stays negative definite and $\xi_{N}(t) < \tfrac16$. If $\delta \le 0$ throughout, the same holds with no condition on $b$. For decreasing $t$ the same holds with the largest eigenvalue of $a - D$ in place of $\delta$.
\item[(viii)] \emph{(The tilt window; computed, on one branch.)} Take the branch on which the quartics sit at the D-term point at $m_{t}$ and run from there at one loop (inputs at $m_{t}$ and gauge coefficients of \claimref{synthesis.rung-field-quartics-run-to-strong-coupling-within-a-few-tev-on-the-transmutation-branch}, $|y| = 2.75/246$). On this branch the quartics stay small but $k_{1} = k_{2}$ are negative above about $6.6$ TeV, so the flow is a one-loop computation and not a statement that the action is stable; on the stored transmutation branch the quartics reach strong coupling within a few TeV and no one-loop flow reaches the ceiling. From $173$ GeV to the stored ceiling $6 \times 10^{14}$ GeV, $\Theta \le 0.0101$ upward and $\Theta \le 0.0082$ downward; with the tree reading imposed at $m_{t}$, $X_{N}$ stays in $[-0.180, -0.149]$, so $\xi_{N}$ in $[-0.014, 0.018]$, and $X_{8}$ reaches $-1.0 \times 10^{-3}$; imposed at the ceiling and followed down, $X_{N}$ stays in $[-0.202, -\tfrac16]$, so $\xi_{N}$ in $[-0.035, 0]$, with $\xi_{N} = -0.020$ and $\xi_{8} = 6.7 \times 10^{-4}$ at $m_{t}$. The window $\xi \in [1.5225, 1.5481]$ of \claimref{synthesis.kasner-approach-coupled-modes-reach-measured-tilt-only-by-a-fitted-curvature-coupling} needs $X_{N}$ between $+1.356$ and $+1.381$, of the opposite sign and $8.1$ times the size: it is not reached at any scale of the range on this branch. The conclusion is computed: it follows from the proved criterion of (vii) once $\Theta < 1$ along the flow, and $\Theta$ is known from the numerical integration, with a margin of a hundred; the exact check covers the couplings frozen at their values at $m_{t}$ only.
\end{enumerate}

\emph{Reading (argued).} The rung doublets' coupling beyond tree level is a flow about the conformal point and not a number: the stored tree reading, all four zero, can hold at one scale only, and between the weak scale and the ceiling it moves $\xi_{N}$ by $0.02$ to $0.035$ (computed, on the branch of (viii)). The induced coefficient of the content, $8(1 - 6\xi_{N}) = -48X_{N}$ at gauge parameter one, keeps its sign with $X_{N}$ and, on the branch of (viii), stays between $7.1$ and $9.7$ over the range (computed; either end as the scale of the tree reading). With both family couplings the couplings to $\operatorname{Re}Q$ and $\operatorname{Im}Q$ are generated with slope $-4z$ from the tree reading, so $\xi_{8} = \xi_{9} = 0$, one of the conditions that remove the stored counter-model of \claimref{synthesis.curvature-couplings-of-the-linear-rung-field-and-the-normal-pair-mixed-with-the-first-order-field}, is not kept by the running unless the field is at the conformal point or one family coupling vanishes. This is a statement about the four numbers in the components in which the kinetic form is the unit one; with both family couplings the stored vacuum itself moves at one loop (closure result, clause (iv)(a)), and which directions then mix with the first-order field at the conformal point is not decided here. On the branch of (viii), with the tree reading imposed at $m_{t}$ or at the ceiling, the doublets do not reach the coupling of the tilt fit at any scale of the range (computed), as they do not at tree level (\claimref{synthesis.tree-level-curvature-couplings-stay-blue-at-the-isotropic-kasner-point}); on the stored transmutation branch nothing is concluded above a few TeV; the range lies below the descent, while the fit's own stage lies before it and rests on hypothesis (P1) of that result, retired as a premise on 28 December 2026, so this is a statement on the range where the stored content is defined and not about that stage. The argument is transport-absent: standard renormalisation of a scalar multiplet on a gravitational field. Its object, the rung field with its generators, forms and family coupling, is the series' own, and the result pins the stored results that define it. The ledger the store computes from the pins is essential, because the results that define the rung field are; that describes the object, not the argument.

## technical
The store carried the curvature coupling of the rung field's two doublets at tree level only, as four numbers all read as zero, and recorded the one-loop statement (the coupling runs in proportion to its distance from the conformal value $\tfrac16$) as recalled and not derived. This result derives it on the stored content and decides three questions about it.

The derivation works where the store already computes induced coefficients: on the Einstein static field, with zero-point sums; for the gauge and scalar loops the stored heat-kernel coefficient gives the same logarithm by a second route. For a constant value of the rung field every fluctuation has an explicit spectrum built on the stored ones. A family of modes with squared frequency $k^{2} + \mu$ and multiplicity $k^{2} - s^{2}$ contributes the logarithm $-(\mu^{2} + 4s^{2}\mu)/16$ per state, an exact rational function of its squared mass $\mu$. Scalars and Weyl fields are immediate. The gauge vectors at gauge parameter one need one new computation: the time component, the exact part and the scalars mix, and the determinant of their block depends on the frequency and the harmonic only through one combination, with roots whose power sums are read off. The logarithm of the kinetic term is computed on the flat field by the stored extension rule: at gauge parameter one its gauge part has the coefficient $2$, where the stored formula, in Landau gauge, has $3$.

Putting the two together gives one identity. Its flat part is the stored running of the potential, exactly: the $2$ and a mixing term add to the Landau $3$. Its part linear in the curvature scalar is a multiple of the departure from the conformal coupling, for all three kinds of loop together. Taken separately, the gauge loop's static and kinetic logarithms are each not conformal, by equal and opposite amounts, and the same holds for the Weyl loop; the conformal form appears only when both are computed.

The departure therefore obeys a linear system $\dot{X} = \mathbf{L}X$ with a symmetric matrix linear in the quartics, the squared gauge couplings and the family couplings; it is the running of a mass matrix of two doublets. Three consequences. The conformal point is fixed at one loop. The tree reading is not: from it the coupling to $\mathsf{N}$ moves, and with both family couplings the couplings to $\operatorname{Re}Q$ and $\operatorname{Im}Q$ are generated with slope $-4\bar{y}\tilde{y}$. And the sign of the departure of the coupling to $\mathsf{N}$ is kept under a criterion that is proved; that its hypothesis holds along the flow is known only from a numerical integration, where it holds with a margin of a hundred. That integration is on one branch, the one where the quartics sit at the D-term point at the top mass: there, with the tree reading imposed at either end of the range, over the whole range from the weak scale to the ceiling, the coupling to $\mathsf{N}$ stays within about $0.035$ of zero and the window near $1.5$ that the tilt fit needs is not reached. On the stored transmutation branch the quartics become strong within a few TeV and nothing is concluded above that.

The hypotheses are named: the stored flat one-loop formula, the gauge-fixed action at gauge parameter one, and the reading of the logarithm as a local term seen on the Einstein static field through the zero-point sum. Nothing beyond one loop is claimed, and the numbers of the last clause are a floating-point integration of the stored one-loop flow, not a certified enclosure.

(30 December 2026.) By Leon Butler's decision of that date the stored reading of the four couplings is the conformal point, in place of the tree reading; the reading and what kind of statement it is are stated in the four-couplings result (\claimref{synthesis.curvature-couplings-of-the-linear-rung-field-and-the-normal-pair-mixed-with-the-first-order-field}, version 2). Where the formal level above says "the stored tree reading" it means the reading stored from 9 November to 30 December 2026. The decision rests on clause (v) of this result: the conformal point is the one point the flow keeps whatever the quartics, gauge couplings and family couplings are. It is a reading adopted by decision. This result does not derive the value of the couplings at any scale, and it holds at one loop under (L), (A), (Z). At the adopted reading the clauses read as follows. The departure is zero at every scale where the one-loop flow is defined, so the couplings to $\operatorname{Re}Q$ and $\operatorname{Im}Q$ are not generated, the induced coefficient $8(1 - 6\xi_{N})$ of the content is zero at every such scale, and the tilt window, which needs a departure near $+1.37$, is not reached; this needs neither the criterion of (vii) nor the numerical integration of (viii), and it is not restricted to one branch of the quartics. The figures that start from the tree reading (the slope $-4\bar{y}\tilde{y}$, $\xi_{N}$ within $0.035$ of zero, the induced coefficient between $7.1$ and $9.7$) describe a reading the store no longer holds; they stay as statements of what the flow does to that reading.

## lay
How strongly a field feels the gravitational field's curvature is set by a number, and for the series' Higgs-type field there are four such numbers. The series had read all four as zero, at the simplest level of approximation, and had only recalled from the textbooks what the next level does. This result works that next level out for the series' own field.

There is one special setting of the four numbers, called the conformal one, at which the next level changes nothing. Away from it, the distance from that special setting grows or shrinks slowly with the energy at which the field is probed, and the four numbers feed into one another. So "all four are zero" can be true at one energy only; at other energies the numbers are small but not zero. Two of them, which the series had noted would let this field take a small share of gravity's work, are switched on by the same couplings that give both the top and the bottom quark their masses.

An earlier result had asked whether this field could be the one needed to explain a measured feature of the early universe, which would take one of the four numbers to be about one and a half. The answer was no at the simplest level. It is still no here, by a numerical calculation and under two assumptions: that the four numbers are all zero at one energy, and that the field's self-couplings start from one particular simple set of values. Then that number stays within about four hundredths of zero over the whole range. For the other starting values the series has considered, the self-couplings become strong within a few TeV and this calculation does not apply.

The method is ordinary quantum field theory, checked with exact arithmetic apart from that numerical step; it uses none of the series' special structure.

After this result the series changed its reading of the four numbers (a decision of 30 December 2026): it now takes them at the special conformal setting, the one that stays put. With that reading the two numbers mentioned above stay switched off, and the number that would have to be about one and a half stays at one sixth. This is a choice supported by the calculation at this one level of approximation, not something the calculation proves about nature.

## one-liner
Given the stored flat one-loop formula, the gauge-fixed action at gauge parameter one and the zero-point reading of the logarithm on the Einstein static field: the departure $X = (\xi_{N} - \tfrac16, \xi_{m}, \xi_{8}, \xi_{9})$ of the linear rung field's four curvature couplings obeys $16\pi^{2}\,dX/d\ln\mu = \mathbf{L}X$ with $\mathbf{L}$ symmetric and linear in the quartics, $g^{2}$, $g'^{2}$ and the family couplings (the running of a two-doublet mass matrix), so the conformal point is fixed at one loop, for the gauge and Weyl loops only when the static and kinetic logarithms are both taken; from the tree reading $\xi_{8} + I_{4}\xi_{9}$ runs with $-4\bar{y}\tilde{y}$; a sign criterion for the departure of $\xi_{N}$ is proved, and on the branch with the quartics at the D-term point at $m_{t}$ a numerical integration (not certified) from the tree reading imposed at $m_{t}$ or at the ceiling finds it met with a margin of a hundred, $\xi_{N}$ within $0.035$ of zero up to $6 \times 10^{14}$ GeV, so the tilt window near $1.5$ is not reached there; on the transmutation branch nothing is concluded above a few TeV. By decision of 30 December 2026 the conformal point is the stored reading of the four couplings (a reading, not a derivation); at it the departure is zero at every scale at one loop.
