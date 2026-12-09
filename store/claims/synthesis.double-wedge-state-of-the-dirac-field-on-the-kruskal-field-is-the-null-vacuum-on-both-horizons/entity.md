---
id: synthesis.double-wedge-state-of-the-dirac-field-on-the-kruskal-field-is-the-null-vacuum-on-both-horizons
kind: claim
version: 1
title: 'The double-wedge state of the Dirac field on the Kruskal field'
status: proved
region: synthesis
subject: thermality
tags: [thermal-premises, horizons, car-algebra, gauge-fields, hawking-temperature]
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
- obj.synthesis.gtg-flat-spacetime-gauge-fields
- obj.hawking.continuum-mode-space
derivations:
- name: main
  uses:
  - synthesis.h-e-on-the-eternal-hole-from-the-hadamard-condition-in-a-kruskal-gauge@2
  - synthesis.gauge-covariance-of-the-generator-field-and-of-the-hadamard-scaling-limit@1
  - synthesis.r-on-the-eternal-hole-from-boost-stationarity-and-a-local-condition-at-the-edge@2
  - synthesis.null-vacuum-on-a-horizon-generator@1
  - synthesis.imported-dimock-dirac-car-algebra-on-a-gravitational-field@4
  - hawking.imported-quasi-free-states-car-algebra@2
  - hawking.i-state-continuum@5
  - synthesis.imported-gtg-dictionary@2
  - synthesis.imported-powers-stormer-takesaki-disjointness@3
  - synthesis.two-units-on-the-range-of-a-null-projector-and-the-null-vacuum-they-share@1
  proof: proof-main.tex
checked_by:
- kind: proof
  derivation: main
- kind: check
  ref: check.py::check_reflection_of_the_kruskal_chart_is_a_gauge_change_by_the_radial_bivector
- kind: check
  ref: check.py::check_reflection_lift_preserves_the_dirac_equation_the_mass_and_the_density
- kind: check
  ref: check.py::check_fibre_action_of_the_reflection_on_both_horizons
- kind: check
  ref: check.py::check_double_wedge_symbol_is_a_projection_with_the_fermi_block_on_the_wedge
- kind: check
  ref: check.py::check_restriction_to_both_horizons_is_the_null_vacuum_only_at_one_period_and_sign
lineage:
  motivated_by:
  - synthesis.premise-boundary-state-regular-at-the-edge
  - synthesis.h-e-on-the-eternal-hole-from-the-hadamard-condition-in-a-kruskal-gauge
  - synthesis.imported-kay-wald-uniqueness-and-no-go
  - synthesis.imported-gerard-stoskopf-dirac-hadamard-states-exist-on-globally-hyperbolic-fields
  - synthesis.imported-hartle-hawking-israel-state-of-the-klein-gordon-field-is-hadamard
extraction:
  open_problem: op.r-premises-external
  note: >-
    Filed against op.r-premises-external (and op.null-positivity-curved-horizons), for the question the pinned
    Kruskal-gauge theorem left open in its clause (v): whether a Killing-stationary gauge-invariant quasi-free
    Hadamard state of the Dirac field exists on the extended Schwarzschild field, without which that clause may
    be vacuous. What is obtained is less than existence of such a Hadamard state and is stated as such: an
    explicit pure, stationary, gauge-invariant quasi-free state of the bulk field whose restriction to each of the
    two horizons is the null vacuum exactly, so that every carrier clause of Premise (H_E) (stationarity and
    regularity at the edge, with remainder zero) holds for the restriction of a state of the bulk field; and the
    proof that among the double-wedge states only this one can be Hadamard near the bifurcation sphere. Its
    Hadamard property is not proved. Kill conditions registered before computing: H1 of the run (existence needs a
    hypothesis the store cannot supply: analyticity beyond what is stored, a wedge reflection the Dirac field
    lacks, an index or zero-mode obstruction): none of the three named obstructions is present (the stored gauge
    is real analytic; the reflection has a lift, clause (i); no zero mode enters the Lorentzian construction), and
    H1 fires only in the form that the residue is one named statement, (HHI-D) below, for which no proof was found
    in print for the Dirac field; HA1 (the reflection's lift is not a symmetry, flips the mass or the sign of the
    conserved form, or does not commute with the Killing flow): not fired; HA2 (the restriction is not the null
    vacuum at the Hawking period for either sign of the cross block): not fired, one sign works, and it is the same
    sign on both horizons although the reflection acts on their fibres with opposite signs; HA3 (profiles of the
    exterior half are not carried into the exterior wedge): not fired. Literature looked up on 9 December 2026:
    C. Gerard, On the Hartle-Hawking-Israel states for spacetimes with static bifurcate Killing horizons,
    arXiv:1608.06739 (abstract page and text read through a summarising fetch: Theorem 7.5, credited there to
    Sanders, the state defined by the Calderon projector of the Wick-rotated operator is a pure Hadamard state and
    the unique extension of the double KMS state with smoothing spacetime covariances, Proposition 7.4; complex
    Klein-Gordon field with mass function bounded below by a positive constant; the text does not mention Dirac
    fields); B. Kay, Quantum field theory in curved spacetime (2nd ed.), arXiv:2308.14517 (first 100000 characters
    read through a summarising fetch: Kay-Wald, Sanders and Gerard are presented for the Klein-Gordon field; for
    the Dirac field it reports only a Hartle-Hawking-Israel-like construction on a Kerr background whose Hadamard
    property is said to be unknown); A. Higuchi and W. Lima, arXiv:2107.10271 (abstract: scalar field); web
    searches for a Dirac version found none. K. Sanders, arXiv:1310.5537, was looked up in the run of 4 December
    (scalar field only). Cited from memory and not looked up: B. Kay, the double-wedge algebra and purification of
    KMS states (1985); J. Bisognano and E. Wichmann (1975, 1976); H. Sahlmann and R. Verch, passivity and the
    microlocal spectrum condition (2000), for the Hadamard property of KMS states where the Killing field is
    timelike; Mellin-Plancherel and Euler's integral, as in the pinned null-vacuum theorem. The unit: the
    one-particle space of the massive even field has the right unit (right multiplication by I sigma_3, Leon's
    decision of 4 December 2026); every map here is a left multiplication or a displacement, and the carrier is
    read with that unit; on the generator fibre left I_4 and right I sigma_3 agree on one chirality half and are
    opposite on the other, and the null vacuum is the same state for either unit (the pinned two-units theorem,
    (i), (iv), (v)), which is why the stored kernels written with I_4 can be compared with it. Unexpected link: the reflection acts on the generator fibres of the two
    horizons with opposite signs (minus one on U = 0, plus one on V = 0) and the future half of one horizon and
    the past half of the other lie in the same wedge; the two reversals cancel, which is why one cross block
    serves both. Decisions for the maintainer: (1) whether clause (v) of the pinned Kruskal-gauge theorem and its
    "What is not obtained (1)" are restated as in clause (vi) here; (2) whether scope (1) of Premise (H_E) names
    this state as the realisation of its carrier clauses and (HHI-D) as the condition for its Hadamard form to be
    non-vacuous; (3) whether (HHI-D) is recorded in the open-problem record as the residue. Ledger:
    transport-absent (the pinned results bring the foundation postulates into the past cone; none is used).
---

## formal
Units $\hbar = c = 1$; $M > 0$, $\kappa = 1/(4M)$. Take the Kruskal field $(\hb, \Omega)$ of Theorem \claimref{synthesis.h-e-on-the-eternal-hole-from-the-hadamard-condition-in-a-kruskal-gauge}, with its labels $t$, $\rho$, $T = t$, $X = \rho_{0}\ln(\rho/\rho_{0})$, $U = T - X$, $V = T + X$, its region $\mathcal{K}$, its Killing flow $\alpha_{t}\psi(x) = \tilde U_{t}(x)\psi(f_{t}(x))$, and the free Dirac field $\psi$ of mass $m_{0} \ge 0$, $D\psi\,I\sigma_{3} = m_{0}\psi e_{0}$ (Fact \claimref{synthesis.imported-dimock-dirac-car-algebra-on-a-gravitational-field}). $\mathfrak{K}$ is its one-particle space, the completion of the solutions in the flux inner product of that Fact, clause (b); its unit $\mathcal{I}$ is right multiplication by $I\sigma_{3}$, and numbers are read in $\mathrm{span}\{1, \mathcal{I}\}$. $\Sigma = \{T = 0\}$ is a Cauchy surface, $S = \{T = X = 0\}$ the bifurcation sphere, $\Sigma_{\pm} = \Sigma\cap\{\pm X > 0\}$, and $\mathfrak{K}_{\pm}$ the closed subspaces of solutions whose data on $\Sigma$ vanish off $\Sigma_{\pm}$. The horizons are $N = \{U = 0\}$, with affine parameter $V$, and $N' = \{V = 0\}$, with affine parameter $U$; $\psi_{N}$, $\psi_{N'}$ are their class generator fields (Theorem \claimref{synthesis.gauge-covariance-of-the-generator-field-and-of-the-hadamard-scaling-limit}(i)), on the carriers $\CAR(L^{2}(\R)\otimes K)$ (Definition \claimref{obj.hawking.continuum-mode-space}) read here with the unit $\mathcal{I}$; on the fibre left $I_{4}$ and right $I\sigma_{3}$ agree on one half and are opposite on the other, and the null vacuum is the same state for either unit (Theorem \claimref{synthesis.two-units-on-the-range-of-a-null-projector-and-the-null-vacuum-they-share}(i), (iv), (v)). Conventions of Theorem \claimref{hawking.i-state-continuum}: a gauge-invariant quasi-free state has symbol $A$, $\omega(a^{*}(f)a(g)) = \ip{g}{Af}$, and a flow is written $a(f) \mapsto a(e^{\mathcal{I}th}f)$. Let $\sigma = e_{\rho}e_{t}$ be the radial bivector, $\sigma^{2} = 1$, $\sigma\tilde\sigma = -1$.
\begin{enumerate}
\item[(i)] \emph{(The reflection and its lift; proved, computed.)} The map $\varrho$: $(T, X) \mapsto (-T, -X)$ at fixed angles (on labels $t \mapsto -t$, $\rho \mapsto \rho_{0}^{2}/\rho$) maps the region to itself, fixes $S$, exchanges $\Sigma_{+}$ and $\Sigma_{-}$, maps each generator of $N$ and of $N'$ to itself reversing its affine parameter, and commutes with $f_{t}$. The displaced field is the gauge change of the field by $\sigma$: $\hb^{-1}(\underline{\varrho}(a); \varrho(x)) = \sigma\,\hb^{-1}(a; x)\,\sigma$. Hence $(W\psi)(x) = \sigma(x)\,\psi(\varrho(x))$ maps solutions of mass $m_{0}$ to solutions of the same mass, preserves the flux through $\Sigma$ (the current goes to $-\sigma J\sigma$ at the reflected point: density and radial flux kept, angular flux reversed), is linear over $\mathcal{I}$, and defines a unitary $W$ on $\mathfrak{K}$ with $W^{2} = 1$, $W\mathfrak{K}_{\pm} = \mathfrak{K}_{\mp}$ and $Wu_{t} = u_{t}W$, where $u_{t} = e^{\mathcal{I}th}$ is the one-particle group of $\alpha_{t}$. ($\sigma$ is not a rotor; the covariance of the Dirac operator uses only $\sigma^{-1}$, and the current, which uses $\tilde\sigma = -\sigma^{-1}$, changes by the sign that the reversal of time restores.)
\item[(ii)] \emph{(The wedge splitting; proved.)} $\mathfrak{K} = \mathfrak{K}_{+}\oplus\mathfrak{K}_{-}$, because $S$ has measure zero in $\Sigma$ and the one-particle space is the space of square-integrable data: the algebra of the field on the Kruskal field is $\CAR(\mathfrak{K}_{+}\oplus\mathfrak{K}_{-})$, with no condition on the data at $S$. $u_{t}$ maps each of $\mathfrak{K}_{\pm}$ to itself; write $h_{+}$ for the restriction of $h$ to $\mathfrak{K}_{+}$.
\item[(iii)] \emph{(The double-wedge states; proved.)} For $\beta > 0$ and a sign $\epsilon = \pm 1$ put $c_{\beta} = (1 + e^{\beta h_{+}})^{-1}$, $s_{\beta} = (2\cosh\tfrac12\beta h_{+})^{-1}$ (so $s_{\beta}^{2} = c_{\beta}(1 - c_{\beta})$) and, in the blocks $\mathfrak{K}_{+}\oplus\mathfrak{K}_{-}$,
\[
C_{\beta,\epsilon} = \begin{pmatrix} c_{\beta} & -\epsilon\,\mathcal{I}\,s_{\beta}W \\ \epsilon\,\mathcal{I}\,Ws_{\beta} & 1 - Wc_{\beta}W \end{pmatrix}.
\]
$C_{\beta,\epsilon}$ is a self-adjoint projection commuting with $u_{t}$. The gauge-invariant quasi-free state $\omega_{\beta,\epsilon}$ with this symbol (Fact \claimref{hawking.imported-quasi-free-states-car-algebra}) is therefore a pure state of the field on the whole Kruskal field, invariant under the Killing flow (hypothesis (Stat) of the pinned theorem), and its restriction to $\CAR(\mathfrak{K}_{+})$, the algebra of the exterior wedge $X > |T|$, is the continuum I-state at $\beta$ for the Killing flow, KMS at $\beta$ (Theorem \claimref{hawking.i-state-continuum}); likewise on the other wedge for the reversed flow. This holds for every $\beta$ and both signs. These are not all such states: for every unitary $Y$ on $\mathfrak{K}_{+}$ commuting with $h_{+}$ and with $\mathcal{I}$, replacing $-\epsilon\,\mathcal{I}$ by $Y$ (and $\epsilon\,\mathcal{I}$ by $Y^{*}$) gives a self-adjoint projection commuting with $u_{t}$ with the same blocks on the two wedges, and every gauge-invariant quasi-free pure state with these wedge restrictions is of this form; the double-wedge states are the subfamily $Y = -\epsilon\,\mathcal{I}$. (At $m_{0} = 0$ the chirality $\Gamma$ commutes with $h_{+}$, Theorem \claimref{synthesis.two-units-on-the-range-of-a-null-projector-and-the-null-vacuum-they-share}(ii), so the family then contains a different phase on each chirality half.) The sign $\epsilon$ is relative to the lift by $\sigma = e_{\rho}e_{t}$: the lift by $-\sigma$ replaces $W$ by $-W$ and exchanges the two signs; the states are the same.
\item[(iv)] \emph{(Restriction to the horizons; proved, computed.)} Let $j$, $j'$ be the isometries of profiles into $\mathfrak{K}$ with $\psi_{N}(F) = \psi(jF)$, $\psi_{N'}(F) = \psi(j'F)$ (the pinned theorem, clause (iv), and the same argument on $N'$). Then $j$ maps profiles supported in $V > 0$ into $\mathfrak{K}_{+}$ and those in $V < 0$ into $\mathfrak{K}_{-}$; $j'$ maps profiles in $U < 0$ into $\mathfrak{K}_{+}$ and those in $U > 0$ into $\mathfrak{K}_{-}$; $u_{t}j = jb_{t}$ and $u_{t}j' = j'b'_{-t}$ with $b_{t}$, $b'_{t}$ the one-particle boosts of the two carriers; and, since $k\sigma = -k$ for the tangent $k$ of $N$ and $k'\sigma = +k'$ for the tangent $k'$ of $N'$, the reflection acts on the fibres $E_{k}$, $E_{k'}$ as $-1$ and $+1$: $Wj = -jR$, $Wj' = +j'R$, $R$ the reflection of the affine parameter. In the blocks (future half, past half) of either carrier, with $w$ the Mellin label of Theorem \claimref{synthesis.null-vacuum-on-a-horizon-generator}(iii), the null vacuum's symbol is $\bigl(\begin{smallmatrix} c & \mathcal{I}s \\ -\mathcal{I}s & 1 - c\end{smallmatrix}\bigr)$, $c = (1 + e^{-2\pi w})^{-1}$, $s = (2\cosh\pi w)^{-1}$, and the symbols of $\omega_{\beta,\epsilon}\circ\psi_{N}$ and of $\omega_{\beta,\epsilon}\circ\psi_{N'}$ are both $\bigl(\begin{smallmatrix} c_{x} & \epsilon\,\mathcal{I}s_{x} \\ -\epsilon\,\mathcal{I}s_{x} & 1 - c_{x}\end{smallmatrix}\bigr)$, $c_{x} = (1 + e^{-2\pi xw})^{-1}$, $s_{x} = (2\cosh\pi xw)^{-1}$, $x = \beta\kappa/2\pi$. So
\[
\omega_{\beta,\epsilon}\circ\psi_{N} = \omega_{0}\ \text{ and }\ \omega_{\beta,\epsilon}\circ\psi_{N'} = \omega_{0}\quad\Longleftrightarrow\quad \beta = 2\pi/\kappa = 8\pi M\ \text{ and }\ \epsilon = +1,
\]
and each of the two equalities alone already forces both values within the double-wedge states. In the family of (iii), $\omega\circ\psi_{N} = \omega_{0}$ forces $\beta = 8\pi M$ and $Y = -\mathcal{I}$ on the range of $j$ restricted to $V > 0$ only, and the two equalities together force $Y = -\mathcal{I}$ on the closed span of the ranges of $j$ on $V > 0$ and of $j'$ on $U < 0$; whether that span is $\mathfrak{K}_{+}$ is not shown. Write $\omega_{*} = \omega_{8\pi M,+}$, the \emph{double-wedge state}. In each Mellin fibre its symbol on either horizon is the projection on $(1, -\mathcal{I}e^{-\pi w})$, the two halves of the boundary value $(u + \mathcal{I}0)^{-1/2 + \mathcal{I}w}$.
\item[(v)] \emph{(The carrier clauses of Premise (H$_{E}$) hold for the restriction of a state of the bulk field; proved.)} $\omega_{*}$ is a pure, gauge-invariant, quasi-free state of the Dirac field on the Kruskal field with (Stat), and its carrier state $\omega_{*}\circ\psi_{N}$ satisfies (H0), (H1), (H2) and (H3) of Premise \claimref{synthesis.premise-boundary-state-regular-at-the-edge} in forms (a) and (c) with remainder $R = 0$: it is the null vacuum on every generator, and its restriction to the exterior half is the continuum I-state at $8\pi M$; moreover $\omega_{*}$ is KMS at $8\pi M$ for the Killing flow on the whole algebra of the exterior wedge, not only on the horizon modes. The same holds on $N'$. So the conclusion of clause (v) of the pinned theorem, and every carrier clause of (H$_{E}$) for the eternal hole, hold for the restriction of an explicit state of the bulk field; this uses no Hadamard condition.
\item[(vi)] \emph{(Which double-wedge states can be Hadamard; proved.)} If $(\beta, \epsilon) \ne (8\pi M, +)$ then $\omega_{\beta,\epsilon}$ does not satisfy (Had-K): by clause (v) of the pinned theorem a state with (Had-K) and (Stat) restricts to $\omega_{0}$ on $N$. In particular $\omega_{8\pi M,-}$ is pure, stationary and KMS at the Hawking temperature on both wedges, and is not Hadamard at $S$: its remainder on $N$ is minus twice the cross-edge block of $\omega_{0}$. Hence: among the double-wedge states, one with (Had-K) exists if and only if $\omega_{*}$ has (Had-K); and if
\begin{itemize}
\item[(HHI-D)] the two-point functions of $\omega_{*}$ have the Hadamard form on a neighbourhood of $S$ (Fact \claimref{synthesis.imported-microlocal-hadamard-condition}(b), read on the bispinor form of the field through the map of Theorem \claimref{synthesis.two-units-on-the-range-of-a-null-projector-and-the-null-vacuum-they-share}(iii), which carries right $I\sigma_{3}$ to the right unit of the stored kernels)
\end{itemize}
holds, then a state with (Had-K) and (Stat) exists and clause (v) of the pinned theorem is not vacuous.
\end{enumerate}
\emph{What is not obtained.} (1) (HHI-D) itself. For the Klein-Gordon field with mass bounded below the corresponding statement is a theorem of K. Sanders (2015) and C. G\'erard (2016) (Fact \claimref{synthesis.imported-hartle-hawking-israel-state-of-the-klein-gordon-field-is-hadamard}), by Wick rotation and the Calder\'on projector of the rotated operator; no proof for the Dirac field was found in print, and none is given here. The structural inputs of that proof are present for the Dirac field on this gauge (argued, not used above): the field is real analytic in the stored labels, the reflection has the lift of clause (i), and the fibre factor of the Killing flow continued to the full period is $-1$, the sign a Fermi field needs, so the rotated spinor field is single-valued on the disc only at $\beta = 8\pi M$. What is missing is the microlocal step: that the Calder\'on projector of the rotated Dirac operator on $\Sigma$ is a Hadamard projector (the Dirac counterpart of the scalar theorem). (2) That a state with (Had-K) and (Stat), if one exists, is $\omega_{*}$ on the whole algebra: the stored clause (v) fixes only its restriction to $N$. (3) That the series' state is $\omega_{*}$. (4) Whether a state of the family of (iii) with $Y \ne -\mathcal{I}$ off the horizon modes can satisfy (Had-K). Transport-absent.

## technical
The construction is the purification of a wedge KMS state by a wedge reflection, done on the one-particle space. Three things make it short for the Dirac field. First, the one-particle space is the space of square-integrable Cauchy data, in which the bifurcation sphere is a null set, so the algebra of the whole Kruskal field is the algebra of the two wedges; for the Klein-Gordon field this fails and is where the scalar proofs begin. Second, the reflection $(T, X) \mapsto (-T, -X)$ is, in the stored gauge, a displacement followed by the gauge change by the radial bivector $\sigma = e_{\rho}e_{t}$, which is not a rotor ($\sigma\tilde\sigma = -1$) but has $\sigma^{-1} = \sigma$; left multiplication by it keeps the Dirac equation with the same mass and commutes with the right unit, so no charge conjugation enters at the one-particle level. Third, the stored flux trace carries the one-particle Killing group to the carrier's boost and the reflection to minus (on $N$) or plus (on $N'$) the reflection of the affine parameter, so the symbol restricted to a horizon is read off in the Mellin fibres, where the null vacuum is the rank-one projection on the boundary value $(u + \mathcal{I}0)^{-1/2 + \mathcal{I}w}$, with components $1$ and $-\mathcal{I}e^{-\pi w}$ on the two halves.

The checks verify, in exact arithmetic: the displaced field against the gauge change by $\sigma$ at sample points of the stored field, with the involution and the commutation with the Killing boost; the covariance of the Dirac residual under the lift with the same mass for polynomial fields in the flat instance (and that left multiplication by $I_{4}$ reverses the mass, for contrast), and the behaviour of the current; the fibre values $-1$ and $+1$ and the fibre factors of the Killing rotor on both horizons; that the symbol is a self-adjoint projection of fibre trace one for both signs and three period ratios, and that the product of the wedge states is not; and that the symbol compressed by the two horizon maps (built from the computed fibre values) equals the null vacuum's Mellin fibre, for a cross block with a rational unit number, exactly for the unit $-\mathcal{I}$ and period ratio one, on both horizons.

Whether the double-wedge state is Hadamard at the bifurcation sphere is not shown.

## lay
An eternal black hole has two outside regions joined at a sphere where the horizons cross. The store had shown that any state of an electron-type field that is unchanging in time and well behaved at short distances near that sphere must look, on the horizon, like empty space, and hence thermal at the Hawking temperature from outside. It had not shown that such a state exists.

This entry builds a candidate explicitly. Take the thermal state at some temperature in one outside region and pair each of its modes with its mirror image in the other region. For every temperature this gives a pure state of the whole field that does not change in time. Looking at it on the horizons shows that it is empty space there for exactly one temperature, Hawking's, and one way of pairing. So the conclusion the store wanted holds for an explicit state, and the other states built this way are ruled out; states paired with a different phase away from the horizon are not. What is still not shown is that this one state is well behaved at short distances right at the crossing sphere; for the simplest kind of field mathematicians have proved the corresponding statement, and for electron-type fields no proof was found.

## one-liner
On the Kruskal field the Dirac field has, for every period and either sign of the cross block, a pure Killing-stationary gauge-invariant quasi-free state that is thermal on each wedge, built from the wedge reflection's lift by the radial bivector; its restriction to either horizon is the null vacuum exactly when the period is $8\pi M$ and the sign is one of the two, the same on both horizons, so the carrier clauses of (H$_{E}$) hold for the restriction of an explicit state of the bulk field, and only that state among these can be Hadamard at the bifurcation sphere (pairings with another phase off the horizon modes are not excluded); that it is Hadamard there is not shown.
