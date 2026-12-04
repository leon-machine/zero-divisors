---
id: synthesis.collapsing-hole-flux-from-ground-state-on-the-ingoing-sheet
kind: claim
version: 7
title: 'Late-time Hawking state from the ground state on the ingoing sheet'
status: proved
region: synthesis
subject: thermality
tags: [horizons, thermal-premises, hawking-temperature, car-algebra, modular-theory, needs-continuum]
proposed_by:
  kind: ai
  session: 2026-10-24-all-open
ai_involved: 'yes'
credit:
- name: Leon Butler
  role: direction
- name: Claude Opus 5.5
  role: proposal and drafting
  source: Co-Authored-By trailer of the commit that added it
- name: Claude Opus 5.5
  role: lemmas (iii) and (iv) split out into synthesis.null-vacuum-singularity-under-reparametrisation-and-dilation, which the proof now cites
  version: 2
  source: maintainer pass 2026-11-07
- name: Claude Opus 5.5
  role: unit conventions per Leon's rulings of 7 November 2026 (R2, R4)
  version: 2
  source: maintainer pass 2026-11-07 (unit rulings)
- name: Claude Opus 5.5
  role: 'GA rewrite (declared outside_ga)'
  version: 2
  source: maintainer pass 2026-11-07 (consistency)
- name: Claude Opus 5.5
  role: 'GTG proof of (ii): the ingoing generator''s velocity hb^{-1}(x'') is D-parallel; (K . D) K = kappa K'
  version: 3
  source: maintainer pass 2026-11-07 (consistency, GTG proofs)
- name: Claude Opus 5.5
  role: 'GTG review (referee F1): control of the GTG check uses the physical velocity'
  version: 3
  source: maintainer pass 2026-11-07 (consistency, GTG review)
- name: Claude Opus 5.5
  role: 'GA rewrite of (ii)''s affine-parameter statement (the ingoing velocity is D-parallel), Gamma^r_rr = 0 kept as the reading; new exact check'
  version: 4
  source: maintainer pass 2026-11-07 (decisions, second round)
- name: Claude Opus 5.5
  role: note on the channel-reduction step, derived for spins 0, 1/2 and 1 and assumed through J3 only for spin 2
  version: 5
  source: maintainer pass of 2026-11-09
- name: Claude Fable 5.2
  role: note on the channel-reduction step updated, derived also for odd-parity spin 2 and assumed through J3 only for even-parity spin 2
  version: 6
  source: maintainer pass of 2026-11-09
- name: Claude Fable 5.2
  role: 'premise edges corrected: the clauses on the null vacuum cited from their premise-free home, synthesis.null-vacuum-on-a-horizon-generator (ii) and (iii), and the naming citation of the sheet labelling turned into a mention'
  version: 7
  source: maintainer pass of 2026-12-04
amendments:
- version: 7
  kind: restatement
  defect: 'two uses edges brought nine postulates into the past cone that no step needs: the proof took from synthesis.positive-null-energy-gives-r-premises only the kernel of the null vacuum and its restriction to a half-generator, clauses that theorem itself cites from the premise-free synthesis.null-vacuum-on-a-horizon-generator, and from synthesis.r-loc-needs-sheet-labelled-modes only a name for the labelling of mode sets by null direction; what the result asserts is unchanged, and the formal level changes only in the theorem its clauses (iii) and (v) cite'
review: draft
about:
- obj.hawking.continuum-mode-space
- obj.synthesis.gtg-flat-spacetime-gauge-fields
derivations:
- name: main
  uses:
  - synthesis.null-vacuum-singularity-under-reparametrisation-and-dilation@1
  - synthesis.null-vacuum-on-a-horizon-generator@1
  - hawking.i-state-continuum@5
  - hawking.imported-quasi-free-kms-reduces-two@2
  - sheaf.gauge-field-cometric@4
  - synthesis.imported-gtg-dictionary@2
  - singularity.euclidean-section-period@6
  assumes:
  - hawking.joint-j3-s-wave-reduction@4
  proof: proof-main.tex
checked_by:
- kind: check
  ref: check.py::check_regular_reparametrisation_keeps_the_ground_state_singularity
- kind: check
  ref: check.py::check_scaling_limit_is_the_ground_state
- kind: check
  ref: check.py::check_kruskal_functions_in_the_painleve_gullstrand_gauge
- kind: check
  ref: check.py::check_ingoing_generator_crosses_the_horizon_regularly
- kind: check
  ref: check.py::check_exterior_half_is_the_i_state_at_the_hawking_temperature
- kind: check
  ref: check.py::check_gtg_ingoing_generator_is_affine_and_horizon_rate
- kind: check
  ref: check.py::check_gtg_affine_velocity_is_the_christoffel_reading
- kind: proof
  derivation: main
lineage:
  motivated_by:
  - synthesis.n-plus-null-ground-state
  - singularity.r-regularity-fixed-locus
  - angle.imported-theorems-deliver-their-hypotheses
  - hawking.greybody-inheritance-under-interface-premise
extraction:
  maintainer_pass_2026_12_04:
    by: maintainer-2026-12-04
    date: '2026-12-04'
    note: 'Version 6 -> 7. The uses edge to synthesis.positive-null-energy-gives-r-premises@9 is repointed to synthesis.null-vacuum-on-a-horizon-generator@1: the proof takes the null vacuum and its kernel (clause (ii) there), its restriction to a half-generator as the continuum I-state at 2 pi/kappa with the past-half form (clause (iii)) and the boost (clause (i)), which assume no premise; the citations in clauses (iii) and (v) of the formal level and in the proof are repointed to those clauses, and the check records the new premise. The uses edge to synthesis.r-loc-needs-sheet-labelled-modes@4 is removed and its citation kept as a mention: one phrase names the labelling of mode sets by null direction and no statement of that proposition is used. The proof still mentions the first theorem once, in (vi), for its case (a), and the formal level names Premise (N+) directly where it named it through that theorem; neither is a use. What the result asserts, its hypothesis J3 and its condition are unchanged; orig-proof-main.tex is kept as it was.'
  maintainer_pass_2026_11_09:
    by: maintainer-2026-11-09
    date: '2026-11-09'
    note: 'Version 4 -> 5. Note added at the formal and technical levels after J3 was narrowed (hawking.joint-j3-s-wave-reduction version 2): the channel-reduction step is derived for spins 0, 1/2 and 1 by synthesis.horizon-channels-of-scalar-dirac-and-maxwell-fields-are-two-dimensional (cited in the text; no uses edge added) and assumed through J3 only for spin 2; the current-boson identification stays J3''s for every field. Statement, premises and checks unchanged; the J3 pin is left for the repin.'
  maintainer_pass_2026_11_09b:
    by: maintainer-2026-11-09
    date: '2026-11-09'
    note: 'Version 5 -> 6. The note on the channel-reduction step at the formal and technical levels now follows hawking.joint-j3-s-wave-reduction version 3: the step is derived for spins 0, 1/2 and 1 and, given its stated hypotheses, for odd-parity spin 2 by synthesis.horizon-channels-of-the-linearised-gravitational-field-are-two-dimensional (cited in the text; no uses edge added), and assumed through J3 only for even-parity spin 2; where the text named J3''s reduction the s-wave reduction it now says the partial-wave reduction, as the premise does. Statement, premises and checks unchanged; the J3 pin is left for the repin.'
  maintainer_pass_decisions_2:
    by: maintainer-2026-11-07
    date: '2026-11-07'
    note: 'Leon''s answers, second round, item 7 (version 3 -> 4): the index expression of (ii) marked as a reading now follows its GA form, the mathematics unchanged. The generators cross H+ with r an affine parameter because their physical velocity k = hb^{-1}(x''), x'' the background tangent with respect to r, is D-parallel, D_{x''} k = 0 (dictionary (iii)); Gamma^r_rr = 0 in the chart (v, r) is kept as the reading. Evidence: new check check_gtg_affine_velocity_is_the_christoffel_reading: with the chart''s coordinate vectors X_v = e_t, X_r = e_r - e_t/(1 + beta) and their physical vectors gamma_0 + beta gamma_1 and (gamma_1 - gamma_0)/(1 + beta), D_{X_a} hb^{-1}(X_b) = Gamma^c_ab hb^{-1}(X_c) for all four radial pairs with the Christoffel symbols of f dv^2 - 2 dv dr, at six PG points of two masses (24 identities); so D_{x''} k = 0 is exactly Gamma^c_rr = 0, Gamma^r_rr = 0 included, and the vv pair gives Gamma^v_vv = M/r^2. The derived line element was already a labelled reading. No outside_ga declaration to narrow. Also, notation only (items from the rename pass of answer 8): the formal''s quotation of the companion synthesis.collapse-in-vacuum-regular-at-future-horizon-selects-hawking-temperature (now version 3, not pinned here) brought up to its renamed radial offset, zeta = r - 2M and U = -zeta e^{zeta/2M}; and r^2 dOmega^2 beside the gauge field Omega written r^2(dtheta^2 + sin^2 theta dvarphi^2) in the formal''s line-element reading and in the proof''s two line elements (theta and varphi otherwise unused).'
  maintainer_pass_pin_review:
    by: maintainer-2026-11-07
    date: '2026-11-07'
    note: 'Pin review (fix round): synthesis.imported-gtg-dictionary repinned 1 -> 2 after reviewing its correction of the component reading in clause (iv) to R(g_mu ^ g_nu) = -R(e_mu ^ e_nu), agreeing with the store''s sign, with GA wording in (ii) and (iv); this result cites clauses (i), (iii) and (vi), unchanged, so the use holds as cited. sheaf.gauge-field-cometric repinned 3 -> 4 after reviewing its correction of the description of the degeneration at r = 0 (beta diverges and beta^-1 hb tends to the rank-one -P); this result uses only the Painleve-Gullstrand field hb = 1 - beta P, invertible on r > 0, unchanged, so the use holds as cited. synthesis.positive-null-energy-gives-r-premises repinned 7 -> 8: only a remark naming the home of (i) and (ii) added (notation).'
  maintainer_pass_gtg_review:
    by: maintainer-2026-11-07
    date: '2026-11-07'
    note: 'Referee F1 fix 4.1 applied (check only): in check_gtg_ingoing_generator_is_affine_and_horizon_rate the control used the background tangent e_t - (1 + beta) e_r as if it were the physical velocity. The fixer computed hb^{-1}(e_t - (1 + beta) e_r) = gamma_0 - gamma_1 (PG, hb^{-1}(e_t) = e_t + beta e_r) and D_{x_t}(gamma_0 - gamma_1) = (1 + beta)(x'' . grad beta) k = (beta/2r)(gamma_0 - gamma_1); the control now uses kt = gamma_0 - gamma_1, asserts hb^{-1}(x_t) = kt and that exact value (nonzero). runcheck passes; mutants caught: the old background-tangent control, and the sign of beta/2r. Proof unchanged (it was right).'
  maintainer_pass_decisions:
    by: maintainer-2026-11-07
    date: '2026-11-07'
    note: 'Item H5 (notation, routine): one parenthesis in the formal level states this entity''s normalisation (rho = r/2M, U = -e^{-kappa t}(s - 1) e^{s^2/2 + s}) and that the companion null-shell result uses rho = r - 2M, U = -rho e^{rho/2M}. No content change; evidence: the companion''s own formal level (checked by reading it).'
  maintainer_pass_gtg_proof:
    by: maintainer-2026-11-07
    date: '2026-11-07'
    note: 'Clause (ii) of the proof rewritten in Gauge Theory Gravity: the ingoing radial null worldline parametrised by r has physical velocity k = hb^{-1}(x'') = (gamma_1 - gamma_0)/(1 + beta), and with the PG rotation-gauge field on the radial plane (Omega(e_t) = (M/r^2) sigma_r, Omega(e_r) = -beta'' sigma_r) D_{x''} k = dk/dr + Omega(x'') x k = 0, so r is affine; the horizon rate is (K . D) K = Omega(e_t) x K = K/(4M) at r = 2M. The Christoffel symbols Gamma^r_rr = 0 and Gamma^v_vv = f''/2 of the chart (v, r) are kept as a labelled reading (the formal level''s parenthesis is unchanged), with their old check. Original proof kept as orig-proof-main.tex. New exact check check_gtg_ingoing_generator_is_affine_and_horizon_rate (two masses, three radii each with rational beta: the engine''s PG field torsion-free, its radial-plane connection, Q(k) = 0, hb^{-1}(x'') = k, D_{x''} k = 0, a non-affine control in the t parametrisation, (K . D) K = K/(4M) on the horizon and its off-horizon value). outside_ga withdrawn: no stand-in remains in the proof''s main line.'
  maintainer_pass_ga_rewrite:
    by: maintainer-2026-11-07
    date: '2026-11-07'
    note: 'Declared outside_ga (other) and left in its language: The affine parametrisation of the horizon generators is computed from the Christoffel symbols of the ingoing chart (Gamma^r_rr) in components, as a labelled reading of (K.D)K beside the GTG statement.'
  maintainer_pass_unit_rulings:
    by: maintainer-2026-11-07
    date: '2026-11-07'
    note: 'Leon''s rulings R1-R4 of 7 November 2026, folded into version 2 of this pass: R2, R4: the generator kernels (I_4/2 pi)(U - U'' + I_4 0)^{-1}, their reparametrised and weight-h forms and the Mellin powers |u|^{-1/2 + I_4 w} written with I_4; no bare i remains, declaration removed'
  maintainer_pass_clause_split:
    by: maintainer-2026-11-07
    date: '2026-11-07'
    note: 'Version 1 -> 2, at Leon''s decision of 7 November 2026: the lemmas (iii) (the null-vacuum singularity is the same in every regular parameter) and (iv) (a bounded remainder scales away under the weight-1/2 dilation), which use no premise, are now the separate result synthesis.null-vacuum-singularity-under-reparametrisation-and-dilation, its (i) and (ii), and the proofs of (iii) and (iv) cite it (here the Killing flow beta_tau is that dilation with epsilon = e^{-kappa tau}; the Boulware example stays here). Statement unchanged; assumes edge to J3 kept; the pin to synthesis.positive-null-energy-gives-r-premises moves from 4 to 6 (statement unchanged there). The checks of (iii) and (iv) are kept and also record the new premise. Notation as the sweep left it.'
  maintainer_pass_ga_units:
    by: maintainer-2026-11-07
    date: '2026-11-07'
    note: 'No unit replaced: the i of the kernels 1/(U - U'' + i0), their powers and the Mellin powers is complex analysis on L^2 of a generator, kept whole. Declared complex-analysis; the wholesale alternative is listed for Leon.'
  open_problem: op.collapsing-hole-state
  flags:
  - 'beyond one flat chart: the collapsing matter is a different gravitational field on the same background, with the Painleve-Gullstrand field outside it (Birkhoff, literature); the late-time statements are made in the Painleve-Gullstrand chart, which covers both sides of the future horizon'
  note: >-
    States the condition the open problem asks for and derives the flux from it on the continuum carrier.
    The condition is the one premise (N+) already in the store, posed on the other sheet: not on the future
    horizon's own generators (which have no past half for a collapse hole) but on the ingoing null generator
    through each point of the horizon, which has an exterior and an interior half, and in its short-distance
    (scaling-limit) form, which the late-time limit of the Killing flow realises exactly because that flow
    dilates the Kruskal parameter at rate kappa. Two lemmas make the condition a sufficient one with a parametrisation-free statement: the
    class of states whose generator kernel is the ground-state singularity plus a remainder bounded near the
    point is the same in every regular parameter (the difference of the weight-1/2 ground-state kernels is a
    Schwarzian times the separation; a weight-h kernel has a continuous Schwarzian remainder for every h at
    most 1), and the scaling limit of every state in the class is the ground state; the same limit is reached
    by every finite-rank change of the symbol, so the class is sufficient, not necessary. The analytic core is the standard one (Hawking 1975;
    Fredenhagen and Haag 1990, who derive the flux from the short-distance behaviour at the horizon;
    the propagation of short-distance regularity from the collapse region, Fulling, Sweeny and Wald 1978;
    all cited from memory and not imported): transport-absent there. New to the store: the form on the
    series' CAR carrier, the identification of the collapse condition as (N+) on the ingoing sheet in its
    local form, the exact Painleve-Gullstrand form of the Kruskal functions with the dilation and the
    sign change across the horizon, and the reading of Hartle-Hawking, Unruh and Boulware as ground-state
    conditions on two sheets, one sheet, and the Killing flow of one half. The identification of the
    outgoing sector near the horizon with one chiral CAR field per light ray, a function of U on the ingoing
    generator, is the stored partial-wave reduction premise (J3), used as a hypothesis and named in the title; the
    passage of the near-horizon state to infinity needs Premise (I) and the stored greybody inheritance, which
    are cited and not redone, so the result is stated for the near-horizon outgoing modes. A companion proposal filed alongside
    (synthesis.collapse-in-vacuum-regular-at-future-horizon-selects-hawking-temperature) supplies what this
    statement leaves as hypothesis: that the in-vacuum of a null-shell collapse is in the short-distance class,
    with the flux computed exactly, and that among late-stationary states only the temperature kappa/2pi is
    regular across the future horizon; the two may be merged at the orchestrator's choice. Lemma (iv) is the
    non-stationary form of the dilation-fixed-point lemma that the proposal
    synthesis.stationary-horizon-state-is-its-own-edge-scaling-limit (filed alongside) states within the stationary
    class at the bifurcation edge of a Killing horizon (a stationary state is its own scaling limit there; a
    remainder bounded near the edge suffices); here the dilation's fixed point is the future horizon itself,
    on the Painleve-Gullstrand chart, and the state is not assumed stationary, only its late-time limit is
    taken. Cross-check from the literature, cited from memory and flagged: the late-time flux kappa^2/(48 pi)
    per complex chiral fermion that the I-state at 2 pi/kappa carries is the two-dimensional anomaly flux of
    Robinson and Wilczek (2005), which a result filed alongside on the residue-0 chirality anomaly
    reaches from the other side.
---
## formal
Work on flat spacetime with the vectors of $\Cl(1,3)$, gravity the pair of gauge fields $(\hb, \Omega)$ (Definition \claimref{obj.synthesis.gtg-flat-spacetime-gauge-fields}), and take the Schwarzschild field of mass $M$ in the Painlev\'e-Gullstrand gauge of Fact \claimref{sheaf.gauge-field-cometric}, $\hb = 1 - \beta P$, $\beta = \sqrt{2M/r}$, invertible on $r > 0$, with $t$ the background time label of that gauge (derived line element $dt^{2} - (dr + \beta\,dt)^{2} - r^{2}(d\theta^{2} + \sin^{2}\theta\,d\varphi^{2})$, a reading). The background translation $t \mapsto t + \tau$ is a symmetry of the gravitational field, with physical Killing vector $K = \hb^{-1}(e_{t})$ (Fact \claimref{synthesis.imported-gtg-dictionary}(vi)); the future horizon $\mathcal{H}^{+} = \{r = 2M\}$ is its Killing horizon, with surface gravity $\kappa = 1/(4M)$ (Theorem \claimref{singularity.euclidean-section-period}). Write $s = \sqrt{r/2M}$ and $\rho = s^{2}$ (this entity's normalisation, $\rho = r/2M$ and $U$ as in (i); the companion null-shell result filed alongside, synthesis.collapse-in-vacuum-regular-at-future-horizon-selects-hawking-temperature, uses $\zeta = r - 2M$ and $U = -\zeta\,e^{\zeta/2M}$, a different normalisation).
\begin{enumerate}
\item[(i)] \emph{(The Kruskal functions in this gauge.)} On $r > 0$ put
\[
U \;=\; -\,e^{-\kappa t}\,(s - 1)\,e^{s^{2}/2 + s}, \qquad V \;=\; e^{\kappa t}\,(s + 1)\,e^{s^{2}/2 - s}.
\]
Both are smooth on the invertible region; $UV = -(\rho - 1)e^{\rho}$; $U = 0$ exactly on $\mathcal{H}^{+}$, $U < 0$ outside and $U > 0$ inside, with $\partial_{s}U = -s^{2}e^{s^{2}/2 + s}e^{-\kappa t} \ne 0$; $V > 0$ everywhere. With $u = t - \int dr/(1 - \beta)$ and $v = t + \int dr/(1 + \beta)$ the retarded and advanced Eddington-Finkelstein labels of the derived metric, $U = -e^{-\kappa u}$ and $V = e^{\kappa v}$, because $\kappa\int dr/(1 \mp \beta) = s^{2}/2 \pm s + \ln|s \mp 1|$. The symmetry acts as $U \mapsto e^{-\kappa\tau}U$, $V \mapsto e^{\kappa\tau}V$: dilations of the two Kruskal functions at rate $\kappa$, of opposite sense.
\item[(ii)] \emph{(The ingoing sheet.)} The level sets of $V$ are null hypersurfaces whose generators, the radial ingoing free-fall null worldlines $v = \mathrm{const}$, cross $\mathcal{H}^{+}$ with $r$ an affine parameter (their physical velocity $k = \hb^{-1}(x')$, $x'$ the background tangent with respect to $r$, is $D$-parallel, $D_{x'}k = 0$, Fact \claimref{synthesis.imported-gtg-dictionary}(iii); in components $\Gamma^{r}{}_{rr} = 0$ in the chart $(v, r)$ of the derived metric, a reading) and $U$ a regular parameter on them: along $v = \mathrm{const}$, $U = -e^{-\kappa v}(\rho - 1)e^{\rho}$ and $dU/d\rho = -e^{-\kappa v}\rho\,e^{\rho} \ne 0$, equal to $-e^{1 - \kappa v}$ on the horizon. The level sets of $U$ are the null hypersurfaces generated by the outgoing radial free-fall null worldlines, so under the partial-wave reduction premise (J3), Premise \claimref{hawking.joint-j3-s-wave-reduction}, which reduces each channel of a massless field to a two-dimensional boundary mode, the outgoing sector near $\mathcal{H}^{+}$ is one chiral field per light ray constant along them, a function of $U$ and the transverse labels, and its carrier on the ingoing generator through a point $p$ of $\mathcal{H}^{+}$ is the continuum mode space $\CAR(L^{2}(\R, dU)\otimes K)$ of Definition \claimref{obj.hawking.continuum-mode-space}, the sheet of $p$ generated by the ingoing null direction in the sense of Proposition \claimref{synthesis.r-loc-needs-sheet-labelled-modes}. The symmetry acts on it as the boost $\beta_{\tau}(\psi(U)) = e^{-\kappa\tau/2}\,\psi(e^{-\kappa\tau}U)$, future-directed on the exterior half $U < 0$ and the reverse on the interior half $U > 0$. The generator has both halves at the crossing for every hole, collapse included; its interior half ends at $r = 0$, where $U = e^{-\kappa v}$, so the affine parameter runs over a half-line, the exact translation group of (N$_{+}$) does not act on it, and only the local form below can be posed.
\item[(iii)] \emph{(Lemma: the ground-state singularity is the same in every regular parameter.)} (Theorem \claimref{synthesis.null-vacuum-singularity-under-reparametrisation-and-dilation}(i).) For the weight-$\tfrac12$ fields of the carrier and a $C^{3}$ reparametrisation $\xi$ of the generator with $\xi' > 0$, the ground-state kernels of Theorem \claimref{synthesis.null-vacuum-on-a-horizon-generator}(ii) in the two parameters differ by a kernel continuous across the diagonal and vanishing on it:
\[
\frac{\xi'(U)^{1/2}\,\xi'(U')^{1/2}}{\xi(U) - \xi(U') + I_{4}0} \;-\; \frac{1}{U - U' + I_{4}0} \;=\; \frac{S_{\xi}(U)}{12}\,(U - U') + O\bigl((U - U')^{2}\bigr), \qquad S_{\xi} = \frac{\xi'''}{\xi'} - \frac32\Bigl(\frac{\xi''}{\xi'}\Bigr)^{2},
\]
the squared ratio of the two kernels being $1 + \tfrac16 S_{\xi}(U)(U - U')^{2} + O((U - U')^{3})$. The kernel $1/(U - U' + I_{4}0)$ is covariant in this way only with the weight $\tfrac12$ (with weight $0$ or $1$ attached to it the difference is singular on the diagonal unless $\xi' \equiv 1$); a weight-$h$ field with its own kernel $(U - U' + I_{4}0)^{-2h}$ has the continuous remainder $\tfrac{h}{6}S_{\xi}(U)(U - U')^{2 - 2h} + \dots$ for every $h \le 1$, equal to $S_{\xi}/6$ on the diagonal at $h = 1$. Where $\xi'$ vanishes the ratio vanishes. Hence the class of gauge-invariant quasi-free states on the carrier whose two-point kernel is the ground-state kernel plus a remainder bounded near a point of the generator is the same in $U$, in $r$ and in the affine parameter.
\item[(iv)] \emph{(Lemma: the late-time limit is the scaling limit, and it is the ground state.)} (Theorem \claimref{synthesis.null-vacuum-singularity-under-reparametrisation-and-dilation}(ii), with $\varepsilon = e^{-\kappa\tau}$.) Let $\omega$ be a gauge-invariant quasi-free state on $\CAR(L^{2}(\R, dU)\otimes K)$ whose two-point kernel is $W_{0}(U, U') + R(U, U')$, with $W_{0}(U,U') = \tfrac{I_{4}}{2\pi}\tfrac{1}{U - U' + I_{4}0}\otimes\id_{K}$ the kernel of the ground state $\omega_{0}$ for the $U$-translations and $R$ bounded on a neighbourhood of $(0, 0)$. Then for all $f, g \in L^{1}\cap L^{2}$, $\lim_{\tau\to\infty}\omega(\beta_{\tau}(\psi^{*}(f)\psi(g))) = \omega_{0}(\psi^{*}(f)\psi(g))$, and by quasi-freeness (Fact \claimref{hawking.imported-quasi-free-kms-reduces-two}) $\omega\circ\beta_{\tau} \to \omega_{0}$ on the whole carrier: under the weight-$\tfrac12$ dilation by $\varepsilon = e^{-\kappa\tau}$ the singular part is invariant and the remainder's contribution is $\varepsilon\iint \bar f(x')g(x)R(\varepsilon x, \varepsilon x')\,dx\,dx' \to 0$. The condition is sufficient, not necessary: the proof uses only $\varepsilon\iint\bar f g R(\varepsilon x, \varepsilon x') \to 0$, which holds for every bounded $R$ and also for every finite-rank change of the symbol (the dilated test functions tend weakly to zero), so states outside the class can have the same limit. A remainder homogeneous of degree $-1$, as the Boulware-type state (the ground state for the symmetry's own flow on the exterior half) has, is unbounded near the origin and survives the limit unchanged, so that state is not in the class and its limit is not $\omega_{0}$.
\item[(v)] \emph{(The condition and the flux.)} Let the hole be formed by collapse, with the Painlev\'e-Gullstrand field outside the matter, so that at late times the ingoing generator through a point $p$ of $\mathcal{H}^{+}$ lies in that field on both sides of the horizon. Condition (N$_{+}^{\mathrm{coll}}$): the state of the outgoing modes on the ingoing sheet through $p$ is in the class of (iii), that is, its kernel along the generator is the ground-state singularity in a regular parameter plus a remainder bounded near $p$ (short-distance regularity across $\mathcal{H}^{+}$; equivalently, by (iv), its scaling limit at $p$ is the ground state for the ingoing null translations: the premise (N$_{+}$), \claimref{synthesis.n-plus-null-ground-state}, posed on this sheet in its local form). Under (N$_{+}^{\mathrm{coll}}$) the late-time state of the exterior outgoing modes under the symmetry is the restriction of $\omega_{0}$ to $\CAR(L^{2}(\R_{-}, dU)\otimes K)$, which by Theorem \claimref{synthesis.null-vacuum-on-a-horizon-generator}(iii), a statement of CAR algebra on $L^{2}(\R, du)$ that applies to any generator carrying the translations and the weight-$\tfrac12$ dilation, applied to the half on which the boost $\beta_{\tau}$ is future-directed, is the continuum I-state of Theorem \claimref{hawking.i-state-continuum} at $\beta = 2\pi/\kappa = 8\pi M$ for the symmetry's flow: jointly KMS, even, the unique KMS state there, Fermi-Dirac with occupation $(1 + e^{2\pi\varpi/\kappa})^{-1}$ in Killing frequency $\varpi$. This is the late-time state of the near-horizon outgoing modes of the collapse hole at temperature $\kappa/2\pi = 1/(8\pi M)$ on the series' continuum carrier; it is Hawking's flux at infinity under Premise (I), Premise \claimref{hawking.premise-i-interface-identification}, which carries each near-horizon channel's occupancy to the asymptotic channel, with the stored greybody inheritance, neither redone here. The interior half carries the partner modes, KMS at the same $\beta$ for the reversed flow, and $\omega_{0}$ on the whole generator is pure. No past half of $\mathcal{H}^{+}$ enters. Not claimed here, and proved in a companion result filed alongside: that the in-vacuum of a null-shell collapse is in the class, with the flux computed exactly at all times, and that among late-stationary states only the temperature $\kappa/2\pi$ is regular across $\mathcal{H}^{+}$.
\item[(vi)] \emph{(Reading.)} The eternal hole's condition in (N$_{+}$) is a ground state on both sheets at the bifurcation surface, the whole generators of $\mathcal{H}^{+}$ and of the past horizon (Hartle-Hawking type). (N$_{+}^{\mathrm{coll}}$) is a ground state on the ingoing sheet alone, in the scaling limit at $\mathcal{H}^{+}$, the ingoing sector being left to the data of the collapse's past (Unruh type). The ground state for the symmetry's flow on the exterior half alone (Boulware type) is outside the class by (iv). (N$_{+}^{\mathrm{coll}}$) is a sufficient condition of ground-state type: by (iii) and (iv) it holds for every state whose generator kernel is the ground-state singularity plus a bounded remainder, the one-dimensional form of a short-distance (Hadamard-type) condition, and the same late-time state is reached by every finite-rank change of the symbol; which a state regular across $\mathcal{H}^{+}$ has; that the state built from regular data before the collapse stays regular at $\mathcal{H}^{+}$ is the literature's propagation result (argued here; cited from memory, not imported), shown exactly for the collapse of a null shell in a companion result filed alongside.
\end{enumerate}
\emph{Beyond one flat chart.} The Painlev\'e-Gullstrand chart covers both sides of $\mathcal{H}^{+}$, so (i) to (v) are statements on one flat chart with one gravitational field; the collapsing matter is a different gravitational field on the same background, joined to the Painlev\'e-Gullstrand field at the matter's surface (Birkhoff, literature), and only the late-time region outside the matter is used.

\emph{Note (the channel-reduction step).} The step that reduces each $(\omega, \ell, m, s)$ channel of a massless field near the horizon to a two-dimensional mode is now derived for spins $0$, $\tfrac12$ and $1$ by Theorem \claimref{synthesis.horizon-channels-of-scalar-dirac-and-maxwell-fields-are-two-dimensional} and, for the odd-parity channels of spin $2$ with $\ell \geq 2$ (given the hypotheses stated there), by Theorem \claimref{synthesis.horizon-channels-of-the-linearised-gravitational-field-are-two-dimensional}; it is assumed through J3 (\claimref{hawking.joint-j3-s-wave-reduction}, version 3) only for the even-parity channels of spin $2$. The identification of the current boson with these channels is assumed through J3 for every field. The statement and the premises are unchanged.

## technical
The stored premise (N$_{+}$) asks for a ground state for the affine null translations along a horizon's generators, and the stored restriction theorem turns it into the Hawking temperature by cutting the generator at the bifurcation surface. For a hole formed by collapse the future horizon's generators have no past half, and the open problem asked for an Unruh-type condition in its place. The answer is that the same premise is to be posed on the other sheet. Through every point of the future horizon runs the ingoing null generator, which crosses the horizon from the exterior to the interior and so has two halves for every hole. The outgoing modes, the ones that reach infinity, are the field's data along that generator, parametrised by the Kruskal function $U$, and the hole's symmetry dilates $U$ at the surface-gravity rate. In the Painlev\'e-Gullstrand gauge of the store, which covers both sides of the horizon, $U = -e^{-\kappa t}(s - 1)e^{s^{2}/2 + s}$ with $s = \sqrt{r/2M}$, an exact smooth function changing sign on the horizon.

Two lemmas carry the argument. First, for the series' weight-one-half fields the ground-state kernel is the same in every regular parameter up to a continuous remainder vanishing on the diagonal (a Schwarzian times the separation); so the class of short-distance-regular states, kernel plus a bounded remainder, is parametrisation-free. Second, since late Killing time is a dilation of $U$ towards zero, the late-time state of the outgoing modes is exactly the scaling limit of the state at the horizon, and for every state in the class that limit is the ground state. Restricted to the exterior half it is the continuum I-state at $\beta = 2\pi/\kappa$, by the stored theorem: the Hawking flux. The condition is therefore (N$_{+}$) on the ingoing sheet in its local form; it is implied by short-distance regularity across the horizon, and it is sufficient rather than necessary, since finite-rank changes of the symbol reach the same limit. The Boulware-type state, whose remainder is homogeneous of degree $-1$, is outside it. The outgoing sector is taken as one chiral field per light ray (the partial-wave reduction premise), and the state is that of the near-horizon modes; carrying it to infinity is the interface premise and the greybody inheritance. Hartle-Hawking, Unruh and Boulware read as ground-state conditions on two sheets, one sheet, and the Killing flow of one half. The analytic core is standard (Fredenhagen and Haag); the store gains the condition in its own terms, the sheet reading, and the exact gauge form of the Kruskal functions. The channel reduction it takes from J3 is now derived for scalar, Dirac and Maxwell fields and for the odd-parity channels of gravitons, and assumed through J3 only for their even-parity channels.

## lay
A black hole that forms from a collapsing star has no past horizon, so the series' rule for the temperature of an eternal black hole, which looks at both sides of a horizon's light rays, cannot be applied as it stands. This result finds the rule that does apply. Through every point of the horizon there is a second family of light rays, the ones falling in; those cross the horizon from outside to inside and so always have two halves. The radiation that escapes to infinity is carried by the field's values along those infalling rays, measured in a coordinate that the hole's own time flow squeezes towards the horizon. Waiting a long time is the same as looking at ever shorter distances from the horizon, and at short distances any field that is not singular at the horizon looks like its own vacuum. Cutting that vacuum at the horizon, by a result already in the series, gives a thermal state at Hawking's temperature. So the condition for a collapsing hole is the series' existing vacuum condition, applied to the infalling rays and only at short distances; it is enough for the thermal outcome, though not the only condition that gives it. One state that fails it is the one that would make the horizon a place of infinite energy. The result treats each light ray's field as a one-dimensional field, an assumption the series states separately.

## one-liner
For a collapse hole, with the outgoing sector reduced to one chiral CAR field per light ray (J3), the thermal condition is (N$_{+}$) posed on the ingoing sheet through each point of the future horizon, whose generator has both halves, in its local (scaling-limit) form; in the Painlev\'e-Gullstrand gauge $U = -e^{-\kappa t}(s-1)e^{s^{2}/2+s}$ is a regular parameter on that generator dilated at rate $\kappa$ by the symmetry, the late-time state of the near-horizon exterior outgoing modes is exactly the scaling limit and hence the continuum I-state at $\beta = 2\pi/\kappa$ (Hawking's flux at infinity under Premise (I)); the condition is sufficient, holding for every state whose generator kernel is the ground-state singularity plus a bounded remainder, a class the same in every regular parameter for the weight-$\tfrac12$ kernel (Schwarzian difference), and the Boulware-type state is outside it.
