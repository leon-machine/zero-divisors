---
id: synthesis.h-e-on-the-eternal-hole-from-the-hadamard-condition-in-a-kruskal-gauge
kind: claim
version: 2
title: '(H$_{E}$) given a stationary Hadamard state: the eternal hole in a Kruskal gauge'
status: proved
region: synthesis
subject: thermality
tags: [thermal-premises, horizons, car-algebra, gauge-fields, hawking-temperature]
proposed_by:
  kind: ai
  session: 2026-12-04-known-solutions
ai_involved: 'yes'
credit:
- name: Leon Butler
  role: direction
- name: Claude Fable 5.2
  role: route (the Kruskal-type gauge and the order of the assembly)
  source: run 2026-12-04-known-solutions
- name: Claude Opus 5.5
  role: proposal, proof and drafting
  source: run 2026-12-04-known-solutions
- name: Claude Fable 5.2
  role: 'restatement of the carrier unit in clause (iv) for a field of mass m_0 > 0: the restriction of right multiplication by I sigma_3, with gauge invariance meant for it (audit of op.massive-dirac-unit-audit); the wording of clause (v) on its realisation by the double-wedge state and the residue (HHI-D)'
  version: 2
  source: run 2026-12-09-promising
- name: Claude Opus 5.5
  role: 'maintainer pass: the unit restatement of clause (iv) and the realisation sentences of clause (v) merged into one version 2'
  version: 2
  source: maintainer pass 2026-12-09
amendments:
- version: 2
  kind: restatement
  defect: 'version 1 said in clause (v) and in what is not obtained that the clause may be vacuous for want of a stationary Hadamard Dirac state, while its conclusion is realised by an explicit state of the bulk field (the double-wedge state), the open point being only whether that state is Hadamard ((HHI-D)); and clause (iv) said that the flux-trace restriction of a state of the field is a state of the carrier of the continuum mode space (unit I_4), gauge-invariant and quasi-free when the state is, while (Had-K) admits the massive field; a state invariant under the charge phase is gauge-invariant for left I_4 on the classes only if its symbol commutes with the chirality Gamma'
  evidence: synthesis.two-units-on-the-range-of-a-null-projector-and-the-null-vacuum-they-share::check.py::check_left_i4_reverses_the_mass_and_right_i_sigma3_keeps_it
review: draft
about:
- obj.synthesis.gtg-flat-spacetime-gauge-fields
- obj.hawking.continuum-mode-space
derivations:
- name: main
  uses:
  - synthesis.gauge-covariance-of-the-generator-field-and-of-the-hadamard-scaling-limit@1
  - synthesis.r-on-the-eternal-hole-from-boost-stationarity-and-a-local-condition-at-the-edge@2
  - synthesis.hadamard-scaling-limit-premise@9
  - synthesis.collapse-hole-dirac-modes-near-the-horizon-are-carried-between-ingoing-sheets@3
  - synthesis.null-vacuum-on-a-horizon-generator@1
  - synthesis.imported-gtg-dictionary@2
  - synthesis.imported-dimock-dirac-car-algebra-on-a-gravitational-field@4
  - synthesis.imported-microlocal-hadamard-condition@2
  - hawking.imported-quasi-free-states-car-algebra@2
  - synthesis.dirac-states-restrict-to-null-hypersurfaces-through-the-flux-contraction-and-are-thin-layer-limits-under-the-generator-car@5
  - synthesis.two-units-on-the-range-of-a-null-projector-and-the-null-vacuum-they-share@1
  proof: proof-main.tex
checked_by:
- kind: proof
  derivation: main
- kind: check
  ref: check.py::check_kruskal_metric_identity_and_monotone_radius
- kind: check
  ref: check.py::check_kruskal_field_has_the_kruskal_metric_and_is_invertible
- kind: check
  ref: check.py::check_killing_flow_is_a_displacement_and_a_radial_boost_gauge_change
- kind: check
  ref: check.py::check_killing_flow_acts_on_the_horizon_generator_field_as_the_boost
- kind: check
  ref: check.py::check_dilations_are_unitary_move_profiles_into_the_edge_and_fix_the_null_vacuum
lineage:
  motivated_by:
  - synthesis.premise-boundary-state-regular-at-the-edge
  - synthesis.r-on-the-eternal-hole-from-boost-stationarity-and-a-local-condition-at-the-edge
  - synthesis.imported-kay-wald-uniqueness-and-no-go
  - synthesis.positive-null-energy-gives-r-premises
extraction:
  maintainer_pass_2026_12_09:
    by: maintainer-2026-12-09
    date: '2026-12-09'
    note: 'Version 2 merges two drafts of the same day: the unit restatement of clause (iv) and the sentences of clause (v), what is not obtained (1), the technical, lay and one-liner levels saying that the conclusion of (v) is realised by the double-wedge state and that its Hadamard property (HHI-D) is open; the double-wedge theorem is cited in text and not pinned, since it pins this theorem; proof and check.py unchanged apart from the premise() call of the unit restatement.'
  unit_audit_2026_12_09:
    by: run 2026-12-09-promising
    date: '2026-12-09'
    note: 'Audit of op.massive-dirac-unit-audit (Leon''s decision of 4 December 2026). Kind (a), found in review: clause (iv) fed the carrier of unit I_4 with restrictions of states of a Dirac field of any mass and called them gauge-invariant when the state is. Restated with right multiplication by I sigma_3 (not a restriction to m_0 = 0): clause (iv) now says that the carrier''s unit is the restriction of the field''s right unit and that gauge invariance is meant for it, in the wording of the restated synthesis.r-on-the-eternal-hole-from-boost-stationarity-and-a-local-condition-at-the-edge. The stored conclusion ((H_E), the null vacuum on the horizon, KMS at 8 pi M on the exterior half) survives unchanged: the clauses use only a unit of square -1 commuting with the translations, the boost and the operators on K, and the null vacuum of a generator is the same state for both units (synthesis.two-units-on-the-range-of-a-null-projector-and-the-null-vacuum-they-share, clauses (iv), (v)). No number or verdict changes; check.py gains one premise() call for the new pin.'
  open_problem: op.r-premises-external
  note: >-
    Filed against op.r-premises-external, for the standard solution of the eternal-hole case of (H_E): physical
    states are Hadamard, and a stationary quasi-free Hadamard state at a bifurcate Killing horizon is the
    Hartle-Hawking-Israel-type state, KMS at kappa/2pi on the exterior (B. Kay and R. Wald 1991, stored for the
    scalar field as synthesis.imported-kay-wald-uniqueness-and-no-go, not used here). Three gaps stood between
    the store and that statement for the Dirac field: no gravitational field on a neighbourhood of the
    bifurcation surface was stored (scope (1) of (H_E) version 2 and form (E2)(d) of the eternal-hole theorem say
    so), (H0) was an argued hypothesis whose stored computation sits in a result with (N+) in its past cone, and
    the restriction of a bulk state to the whole horizon was not shown to be a state of the carrier (the flux
    trace is stored as a contraction, an isometry only on light cones near the vertex and on flat null planes).
    Route: a Kruskal gauge on one flat chart; the Killing flow there is a displacement composed with a radial
    boost of the rotation gauge, which acts on the class generator field of the companion gauge-covariance
    theorem as the carrier's boost exactly; the local canonical anticommutation relations at the edge,
    transported by the Killing flow, give them on the whole horizon. Kill conditions registered before computing:
    KE (no gauge of the Schwarzschild field on one flat chart is smooth and invertible near the bifurcation
    sphere, or the Killing flow does not act on a generator as the weight-1/2 dilation with trivial action on the
    fibre): not fired, and more than asked holds, the whole region r > 0 of the Kruskal extension lies on one
    chart; KV (no Killing-invariant Hadamard state of the Dirac field on the extended field is known): fired in
    part, see below; H1 of the run (the standard results need a hypothesis the store cannot supply, such as a
    global Kruskal extension): not fired for the geometry, which is now stored; the residue is the state
    hypothesis, stated exactly as (Had-K) and (Stat). What is weaker than a naive reading, stated plainly: this
    is not a derivation of the series' state. It proves that (H_E) on the eternal hole holds for the restriction
    of every stationary gauge-invariant quasi-free Hadamard state of the Dirac field near the bifurcation
    sphere, so that for the eternal hole the premise is traded for the two standard hypotheses; whether such a
    state exists for the Dirac field is not settled here. Literature looked up for KV on 4 December 2026 (arXiv
    abstract pages read through a summarising fetch; the texts not read): K. Sanders, On the construction of
    Hartle-Hawking-Israel states across a static bifurcate Killing horizon, arXiv:1310.5537, Lett. Math. Phys.
    (2015), DOI 10.1007/s11005-015-0745-2, existence of a pure quasi-free Hadamard state invariant under the
    Killing flow and double KMS at the Hawking temperature, for the linear scalar field only; C. Gerard,
    D. Hafner and M. Wrochna, The Unruh state for massless fermions on Kerr spacetime and its Hadamard property,
    arXiv:2008.10995, the Unruh state of the massless Dirac field on slowly rotating Kerr, Hadamard on the union of
    the exterior and the interior, which does not contain the bifurcation sphere and is not invariant in the
    sense of (Stat) across it; N. Pinamonti, K. Sanders and R. Verch, arXiv:1806.02124, KMS states for a Killing
    flow fail a microlocal condition where the Killing field is spacelike (in the Kruskal field, in the regions
    beyond the horizons; the stationary states here are not KMS on the whole region, only their exterior
    restrictions are). No existence result for a Killing-invariant Hadamard state of the Dirac field across the
    bifurcation sphere was found; none is imported. Cited from memory and not looked up: M. Kruskal, 1960, and
    G. Szekeres, 1960, for the extension; global hyperbolicity of the region r > 0 (S. Hawking and G. Ellis,
    1973, Sec. 5.5). Unexpected link: clause (iv) gives the isometry of the flux trace on the eternal horizon by a
    symmetry argument; on the ingoing sheets of a collapse hole no such symmetry is available. Decisions for the
    maintainer: (1) whether (H_E) version 3 records, in scope (1), that for the eternal hole it holds for the
    restriction of any state with (Had-K) and (Stat) (this entry), so that its content there is those two
    hypotheses on the series' state, and deletes the sentence that the whole generator lies beyond one flat
    chart; (2) whether hypothesis (E0) of the eternal-hole theorem is marked as discharged for the eternal hole by
    clause (iii) here (the theorem's clauses (i) to (iv) are unchanged), and its form (E2)(d) note that no such
    field is stored is removed; (3) whether the Kruskal field of clause (i) is stored as an object; (4) whether
    the collapse statement of clause (vi) replaces the (G)-dependent wording in scope (2) of (H_E). Ledger:
    transport-absent (the pinned results bring the foundation postulates into the past cone; none is used).
---

## formal
Units $\hbar = c = 1$; $M > 0$, $\kappa = 1/(4M)$. \emph{The Kruskal field.} On flat spacetime use the labels $t$, $\rho > 0$ and two angles, $x = te_{t} + \rho e_{\rho}$ with $e_{\rho}$ the radial unit vector and $e_{\theta}, e_{\varphi}$ the angular ones; for a label displacement $a$ write $a_{\perp}$ for its part orthogonal to $e_{t}$ and $e_{\rho}$. Fix $\rho_{0} > 0$ and put $T = t$, $X = \rho_{0}\ln(\rho/\rho_{0})$, $U = T - X$, $V = T + X$. Let $G(r) = (r/2M - 1)e^{r/2M}$, increasing from $(0, \infty)$ onto $(-1, \infty)$, $r = G^{-1}(X^{2} - T^{2})$ on the region $\mathcal{K} = \{X^{2} - T^{2} > -1\}$, and $F = (32M^{3}/r)e^{-r/2M}$. The Kruskal field is $(\hb, \Omega)$ with
\[
\hb^{-1}(a) = F^{1/2}(a\cdot e_{t})e_{t} - F^{1/2}\tfrac{\rho_{0}}{\rho}(a\cdot e_{\rho})e_{\rho} + \tfrac{r}{\rho}\,a_{\perp},
\]
and $\Omega$ its torsion-free rotation-gauge field (Definition \claimref{obj.synthesis.gtg-flat-spacetime-gauge-fields}(f)). The horizon $N = \{U = 0\}$; its generators are the curves of fixed angles, parametrised by $V$; the edge is the bifurcation sphere $U = V = 0$. $\psi$ is the free Dirac field of mass $m_{0} \ge 0$ on it (Fact \claimref{synthesis.imported-dimock-dirac-car-algebra-on-a-gravitational-field}) and $\psi_{N}$ the class generator field of $N$ (Theorem \claimref{synthesis.gauge-covariance-of-the-generator-field-and-of-the-hadamard-scaling-limit}(i)). Hypotheses on a state $\omega$ of the field, none of which names a temperature, a period or a KMS condition:
\begin{itemize}
\item[(Had-K)] $\omega$ is a gauge-invariant (for the charge phase of the field, Theorem \claimref{synthesis.gauge-covariance-of-the-generator-field-and-of-the-hadamard-scaling-limit}, Setting and (vii)) quasi-free state whose two-point functions have the Hadamard form on a neighbourhood of the bifurcation sphere (Fact \claimref{synthesis.imported-microlocal-hadamard-condition}(b));
\item[(Stat)] $\omega\circ\alpha_{t} = \omega$ for all $t$, with $\alpha_{t}$ the Killing flow of the field of clause (ii).
\end{itemize}
\begin{enumerate}
\item[(i)] \emph{(The field; proved, computed.)} $\hb$ is smooth and invertible on the image of $\mathcal{K}$ times the sphere, an open set of flat spacetime off the worldline $\rho = 0$; its derived metric is $F\,(dT^{2} - dX^{2}) - r^{2}d\Omega^{2} = F\,dU\,dV - r^{2}d\Omega^{2}$, the Kruskal form of the Schwarzschild metric of mass $M$ on the whole region $r > 0$ of its extension. On the exterior $X > |T|$, with $U = -e^{-\kappa(t_{s} - r_{*})}$, $V = e^{\kappa(t_{s} + r_{*})}$, $r_{*} = r + 2M\ln(r/2M - 1)$, it is $(1 - 2M/r)\,du\,dv - r^{2}d\Omega^{2}$ ($F\kappa^{2}G(r) = 1 - 2M/r$), and the field is gauge-equivalent there to the static gauge of the Schwarzschild field. The whole horizon $N$, each generator for all $V \in \R$, lies in this one chart.
\item[(ii)] \emph{(The Killing flow is a displacement and a radial boost; proved, computed.)} For $t \in \R$ let $f_{t}$ fix the angles and act on $(T, X)$ as the boost of rapidity $\kappa t$, so $V \mapsto e^{\kappa t}V$, $U \mapsto e^{-\kappa t}U$, and let $U_{t} = \exp(\tfrac12\kappa t\,e_{\rho}e_{t})$ up to the sign fixed by $U_{t}(e_{t} + e_{\rho})\tilde U_{t} = e^{\kappa t}(e_{t} + e_{\rho})$. Then $f_{t}$ maps the region to itself and $\hb^{-1}(\underline{f}_{t}(a); f_{t}(x)) = U_{t}(x)\,\hb^{-1}(a; x)\,\tilde U_{t}(x)$: the displaced field is the rotation gauge change of the field by $U_{t}$, so $(f_{t}, \tilde U_{t})$ is a symmetry of $(\hb, \Omega)$, $U_{t}U_{s} = U_{t+s}$, and $\alpha_{t}\psi(x) = \tilde U_{t}(x)\psi(f_{t}(x))$ is a one-parameter group of automorphisms of the field algebra, unitarily implemented on the one-particle space. On the exterior it is the time translation $t_{s} \mapsto t_{s} + t$; it is future-directed there.
\item[(iii)] \emph{((H0), with no premise; proved, computed.)} On each generator of $N$ the physical tangent of $V$ is $k = \tfrac12 F_{H}^{1/2}(e_{t} + e_{\rho})$, $F_{H} = 16M^{2}/e$, constant along it, $V$ is affine, $r = 2M$ and the area density is that of the sphere of radius $2M$. $\tilde U_{t}k U_{t} = e^{-\kappa t}k$, and $\tilde U_{t}$ acts on the fibre $E_{k}$ as multiplication by $e^{\kappa t/2}$. Hence
\[
\alpha_{t}(\psi_{N}(V, y)) = e^{\kappa t/2}\,\psi_{N}(e^{\kappa t}V, y) = \beta_{t}(\psi_{N}(V, y)),
\]
exactly, on every mode: the Killing flow maps each generator to itself, acts trivially on the transverse and internal labels $K$, and acts on the generator field as the carrier's boost. This is (H0) of Premise \claimref{synthesis.premise-boundary-state-regular-at-the-edge} and (E0) of Theorem \claimref{synthesis.r-on-the-eternal-hole-from-boost-stationarity-and-a-local-condition-at-the-edge}, for the eternal hole. (A rotation by $\theta$ about $k$, by contrast, acts on $E_{k}$ as left multiplication by $e^{I_{4}\theta/2}$; relative to the right unit it is a phase of opposite sign on the two helicity halves, not a scalar.)
\item[(iv)] \emph{(The whole horizon carries the carrier; proved.)} The flux trace of $N$ is isometric on $L^{2}(\R, dV)\otimes K$: $\{\psi_{N}(F), \psi_{N}(G)^{*}\} = \langle G, F\rangle$ for all profiles. So for every state $\omega$ of the field, $\omega_{N} = \omega\circ\psi_{N}$ is a state of the carrier $\CAR(L^{2}(\R, dV)\otimes K)$ (Definition \claimref{obj.hawking.continuum-mode-space}), gauge-invariant and quasi-free when $\omega$ is. Here the carrier's unit is the restriction of the field's unit, right multiplication by $I\sigma_{3} = \gamma_{2}\gamma_{1}$ on the even-form field, for every $m_{0} \ge 0$: it acts on the classes modulo the kernel of the null tangent and commutes with the translations along the generators, with the boost and with every left multiplication; gauge invariance of $\omega$ and of $\omega_{N}$ is meant for it, and $I_{4}$ in the kernels of the carrier is read as it. On those classes left multiplication by $I_{4}$ is minus the right unit on one chirality half and plus it on the other, so a state is gauge-invariant for both readings exactly when its symbol commutes with the chirality $\Gamma$, that is, does not correlate the two halves (Theorem \claimref{synthesis.two-units-on-the-range-of-a-null-projector-and-the-null-vacuum-they-share}(v)); at $m_{0} = 0$ either unit may be chosen as the carrier's, for $m_{0} > 0$ only the right unit. The null vacuum is the same state for both (its (iv)).
\item[(v)] \emph{((H$_{E}$) on the eternal hole; proved, given (Had-K) and (Stat).)} If $\omega$ satisfies (Had-K) and (Stat), then $\omega_{N}$ satisfies (H0) (clause (iii)), (H2) $\omega_{N}\circ\beta_{t} = \omega_{N}$, and (H3) in form (d), hence in form (c): its remainder against the null vacuum is bounded near the edge in each $K$-component; (H1) holds. So Premise (H$_{E}$) holds for the boundary-mode state $\omega_{N}$ restricted to the exterior half $V > 0$, and by Theorem \claimref{synthesis.r-on-the-eternal-hole-from-boost-stationarity-and-a-local-condition-at-the-edge}(i), (ii): $\omega_{N}$ is the null vacuum $\omega_{0}$ on every generator, and its restriction to $V > 0$ is the continuum I-state at $\beta = 2\pi/\kappa = 8\pi M$ for the Killing flow, jointly KMS, even, and the unique KMS state at that $\beta$. All states with (Had-K) and (Stat) have the same restriction to $N$. The conclusion is realised by a state of the bulk field: the double-wedge state $\omega_{*}$ of Theorem \claimref{synthesis.double-wedge-state-of-the-dirac-field-on-the-kruskal-field-is-the-null-vacuum-on-both-horizons} ((iii) to (v)) is gauge-invariant, quasi-free, pure, satisfies (Stat), and $\omega_{*}\circ\psi_{N} = \omega_{0}$ exactly, so every carrier clause of Premise (H$_{E}$) holds for its restriction; within the double-wedge states it is the only one that can satisfy (Had-K) (that theorem, (vi)). Whether $\omega_{*}$ satisfies (Had-K) is statement (HHI-D) of that theorem, proved in the literature for the Klein-Gordon field only (Fact \claimref{synthesis.imported-hartle-hawking-israel-state-of-the-klein-gordon-field-is-hadamard}).
\item[(vi)] \emph{(Collapse holes; proved, an assembly.)} For a hole formed by collapse, in the setting of Theorem \claimref{synthesis.collapse-hole-dirac-modes-near-the-horizon-are-carried-between-ingoing-sheets}, its clauses (v) and (vi) hold with hypothesis (G) deleted (Theorem \claimref{synthesis.gauge-covariance-of-the-generator-field-and-of-the-hadamard-scaling-limit}, Consequence). So (H$_{E}$) in the reading of its scope (2), for the free Dirac field and finitely many channels, on modes scaled into the crossing, holds given (Had), (S) and (A) alone. (For all channels, and with (S) and (A) established for a named smooth collapse field, see Theorem \claimref{synthesis.collapse-hole-transport-bound-over-all-channels-and-a-smooth-collapse-field}, which with the companion gauge-covariance theorem supersedes this clause there.)
\end{enumerate}
\emph{What is not obtained.} (1) That a state with (Had-K) and (Stat) exists for the Dirac field: this holds if (HHI-D) holds, and no proof for the Dirac field was found in the literature (for the Klein-Gordon field the existence is the theorem of K. Sanders (2015) and C. G\'erard (2016), Fact \claimref{synthesis.imported-hartle-hawking-israel-state-of-the-klein-gordon-field-is-hadamard}). A stationary state satisfying every carrier clause of (H$_{E}$) does exist ($\omega_{*}$, above), so the conclusion of clause (v) is not vacuous even if its hypothesis were. (2) That the series' state is such a state: for the eternal hole, (H$_{E}$) is traded for (Had-K) and (Stat), the two standard hypotheses, and is not derived from a principle of the series. (3) The ladder wording of (R), which needs the window reading as before. (4) For collapse holes, (S) and (A), and anything at a fixed distance from the horizon. Transport-absent.

## technical
The proof has five steps. (i) is a computation: the derived metric is $Q(\hb^{-1}(dx))$, $dX = (\rho_{0}/\rho)\,d\rho$ and $|dx_{\perp}|^{2} = \rho^{2}d\Omega^{2}$; $G' = re^{r/2M}/(4M^{2}) > 0$ so $r$ is a smooth function of $X^{2} - T^{2}$; on the exterior $UV = -e^{2\kappa r_{*}} = -G(r)$, and the exponential cancels from $F\kappa^{2}G(r)$. Two fields with the same derived metric on a simply connected region differ by a smooth rotor field (their frames differ pointwise by a proper orthochronous Lorentz transformation, continuous, which lifts). (ii) The differential of $f_{t}$, read in the components $(dT, dX)$ on $(e_{t}, e_{\rho})$, is the boost; the label radius at the image point cancels between the radial factor $\rho_{0}/\rho$ and the angular factor $r/\rho$, and $F$, $r$ are functions of $UV$; so the displaced physical vectors are the old ones boosted, which is a rotation gauge change; the torsion-free $\Omega$ follows $\hb$, so the pair returns to itself, and Theorem \claimref{synthesis.gauge-covariance-of-the-generator-field-and-of-the-hadamard-scaling-limit}(vii) makes $\alpha_{t}$ a symmetry of the Dirac field. (iii) $e_{t} + e_{\rho}$ is an eigenvector of the radial boost; $\tilde U_{t}$ lies in the even algebra of the radial plane, commutes with $\Lambda_{k}$, and on its range $e_{\rho}e_{t}$ is a number, so $\tilde U_{t}$ is the number $e^{\kappa t/2}$ there; the generator is mapped to itself with $V \mapsto e^{\kappa t}V$. (iv) The local anticommutation relations hold on a neighbourhood of the bifurcation sphere by the scaling-limit theorem in this gauge (the gauge-covariance theorem (iv)); the anticommutator of two smeared generator fields is a number invariant under $\alpha_{t}$, and by (iii) $\alpha_{t}$ acts on profiles as the unitary dilation, which moves any compactly supported pair of profiles into that neighbourhood. (v) Restriction intertwines $\alpha_{t}$ with $\beta_{t}$ by (iii); form (d) holds by (Had-K), and the scaling-limit theorem in this gauge gives the bounded remainder; then the stored eternal-hole theorem.

The checks verify (i) at five radii and two masses with the exponential carried as a free positive number, the derived metric and the inverse at three points, (ii) with $e^{\kappa t} = 4$ and $9/4$ at three points, two values of the field, two label radii and two image radii, and the group law, (iii) at three rapidities, and the dilations of (iv) on step profiles, all in exact arithmetic.

A stationary state with the conclusion of (v) exists, the double-wedge state of the Dirac field on the Kruskal field, whose restriction to the horizon is the null vacuum exactly; that it is Hadamard at the bifurcation sphere, and so satisfies the hypothesis of (v), is not shown (for the Klein-Gordon field the corresponding statement is a theorem).

## lay
A black hole that has always existed has, in its full mathematical description, a sphere where the light rays of its horizon cross, and a second outside region beyond it. The standard result of quantum field theory near black holes says: if the quantum state is physically reasonable at short distances and does not change in time, then it is the one state that looks thermal at the Hawking temperature from outside. The store had this as an assumption about its own description of the horizon, with three missing pieces: it had no description of the gravitational field near the crossing sphere, it had not shown from first principles that the hole's time flow acts on the horizon as a simple stretching, and it had not shown that its horizon description works along the whole horizon rather than near one point.

This entry supplies all three. The whole extended black hole fits in one coordinate chart of the store's flat-background formulation of gravity, the time flow there is a shift of coordinates combined with a boost of the local frames, and that boost acts on the horizon modes exactly as the stretching the earlier theorem needs. The thermal state of the horizon modes then follows from the two standard assumptions alone. An unchanging state of electron-type fields whose horizon modes have exactly this thermal form is known (built separately in the store); what is not shown is that it is physically reasonable at short distances at the crossing sphere, which in the literature found has been proved only for the simplest kind of field, or that it is the state of the world.

## one-liner
In a Kruskal gauge that puts the whole extended Schwarzschild field on one flat chart, the Killing flow is a displacement composed with a radial boost of the rotation gauge and acts on the horizon's class generator field exactly as the carrier's boost, and the local anticommutation relations at the bifurcation sphere spread along the whole horizon; so (H$_{E}$) holds for the eternal hole for every stationary gauge-invariant quasi-free Hadamard state of the Dirac field, which is therefore the null vacuum on the horizon and KMS at $8\pi M$ on the exterior half of the horizon, and for collapse holes (finitely many channels) it holds given (Had), (S), (A) without (G); a stationary state with the conclusion exists (the double-wedge state); that it is Hadamard at the bifurcation sphere is not shown.
