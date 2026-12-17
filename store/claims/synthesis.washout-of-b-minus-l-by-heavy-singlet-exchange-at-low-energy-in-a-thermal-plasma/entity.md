---
id: synthesis.washout-of-b-minus-l-by-heavy-singlet-exchange-at-low-energy-in-a-thermal-plasma
kind: claim
version: 1
title: 'Change of B - L by heavy-singlet exchange at low energy in a thermal plasma'
status: proved
region: synthesis
subject: neutrinos
tags: [matter-asymmetry, seesaw-and-majorana]
proposed_by:
  kind: ai
  session: 2026-12-17-daily
ai_involved: 'yes'
credit:
- name: Leon Butler
  role: idea, direction and review
- name: Claude Fable 5.2
  role: proposal, proof and drafting
  source: run 2026-12-17-daily
review: draft
derivations:
- name: main
  uses:
  - neutrino.seesaw-what-gauge-invariance-proves-what@4
  proof: proof-main.tex
checked_by:
- kind: proof
  derivation: main
- kind: check
  ref: check.py::check_heavy_line_between_vertices_of_one_chirality_and_the_contact_coefficient
- kind: check
  ref: check.py::check_squared_amplitudes_scalar_part_of_the_chiral_product_and_the_doublet_sum
- kind: check
  ref: check.py::check_kinetic_bookkeeping_by_enumeration_of_every_process
- kind: check
  ref: check.py::check_rational_coefficients_of_cross_sections_reaction_densities_and_the_damping_rate
- kind: check
  ref: check.py::check_enclosure_of_the_temperature_and_the_bound_at_the_stored_cap
lineage:
  motivated_by:
  - synthesis.conditional-inheritance-of-b-minus-l-and-the-conversion-coefficient-as-a-gram-ratio
  - neutrino.r-descent-reheats-below-lower-heavy
  - synthesis.untuned-fit-caps-lightest-heavy-neutrino
  - standard-model.majorana-element
  - synthesis.electron-positron-to-muon-pairs-in-the-spacetime-algebra-lsz-tree-cross-section-and-one-loop-unitarity
  - neutrino.leptogenesis-suppressed-alignment-reheating-premise-new
extraction:
  open_problem: op.matter-asymmetry-origin
  note: >-
    Filed against the attack items (b) and (W) of op.matter-asymmetry-origin: the rate at which exchange of a
    virtual heavy neutral singlet changes B - L, against the expansion rate. Verdict, fixed for every level:
    the rate of change of the total lepton number is derived here at tree level and low energy, for classical
    statistics, with flavour potentials and no asymmetry in the rung doublet (the equations flavour by flavour
    are given too; no single flavour is damped at its own rate); it is slow below a temperature T_W between 1.48 and 2.14 x 10^13 GeV
    for the stated masses; at a reheating temperature below 7.3 x 10^8 GeV, B - L changes by less than one part
    in 19999 when the asymmetry is in the lepton doublets (hypothesis (D) of clause (v)). The result is conditional on the hypotheses named in the formal
    level (a thermal plasma, the radiation expansion law, the number of plasma degrees of freedom, low energy,
    classical statistics, the masses) and it does not prove the inheritance of B - L: it bears on hypothesis
    (W) of the stored inheritance theorem for the exchange of virtual singlets only, and says nothing of
    singlets on the mass shell, of non-thermal injection, or of that theorem's hypotheses (T) and (Gr). The
    smallness at low reheating temperature follows from the bound on the reheating temperature, which the
    stored cap supplies under Premise (R), Premise (EW) and a representative untuned fit; it does not follow
    from Premise (R) alone, which on the stored tuned rows allows reheating temperatures within a factor of
    about five to twenty-five of T_W at m_3 = 49.4 meV, and of about two and a half to twelve with the cap's
    running allowance. Whether (W) is then struck from the list of hypotheses of the stored
    theorem is the maintainer's decision. Premise: the stored block inversion of the seesaw (version 4,
    clause (3)), used to identify the coefficient of the contact term with the stored light block; through
    it the result holds given that theorem's Premise (M). Compared with and not premises: the stored
    inheritance theorem (version 2), Premise (R) (version 1), the stored cap (version 2), the stored Majorana
    element (version 7; the contact term changes B - L by two as that element does), the stored tree
    cross-section in the spacetime algebra (version 4; its conventions for traces and for the unit are
    followed), the stored quantities v = 246.22 GeV (quantity.fermi-scale, version 1), M_P = 1.220890 x 10^19
    GeV (quantity.planck-mass, version 1, the non-reduced mass), g_* = 106.75
    (quantity.sm-relativistic-degrees-of-freedom, version 1) and m_3 = 0.050 eV
    (quantity.heaviest-neutrino-mass, version 1), restated as explicit numbers. Tests fixed before the
    computation: (1) T_W within a factor of ten of the stored cap (it is more than 20000 times the cap);
    (2) an input the store does not hold (the flavour sum needs only the sum of the squares of the light
    masses, bounded by stored numbers; the convention of v and the choice of the non-reduced Planck mass are
    stated; the expansion law is not a stored claim and is a named hypothesis); (3) quantum statistics (not
    bounded here: the result is for classical statistics, and clause (v) holds for any rate up to ten times
    larger); (4) disagreement with the published rate. On (4): the published low-temperature washout term
    (Buchmuller, Di Bari and Plumacher, Leptogenesis for pedestrians, arXiv:hep-ph/0401240, its equations (3),
    (130) and (131) as transcribed by a reading tool in the sessions that produced this result, the page read
    in part, its derivation and its statistics not read; equations (130) and (131) were read again in a
    second session and match the form quoted, with the paper's v_0 = 174 GeV) is, in the stored conventions, a rate
    3 T^3 mbar^2/(pi^3 v^4) with mbar^2 the sum of the squares of the light masses and two internal states of
    a lepton doublet; the rate derived here has the weight 3 T^3 (m m~)_aa/(pi^3 v^4) on the lepton number of flavour a in
    the change of the total, which is at most the published one and equal to it when the light block has rank one along that flavour.
    The two agree with that stated difference; nothing is imported. Ledger: transport-absent (tree-level
    field theory and kinetic theory; the transport principle enters only through the stored seesaw).
---

## formal
\emph{Setting and hypotheses.} $\Cl(1,3)$ with signature $(+,-,-,-)$, units $\hbar = c = k_{B} = 1$, the Clifford product in place of the matrix product and traces $4\br{\cdot}_{0}$, as in Theorem \claimref{synthesis.electron-positron-to-muon-pairs-in-the-spacetime-algebra-lsz-tree-cross-section-and-one-loop-unitarity} (named for its conventions). Numbers are read in $\mathrm{span}\{1, I_{4}\}$ with the field theory's unit a coefficient in front of the product (rule U1); the chirality element $\Gamma_{5}$ is the pseudoscalar $I_{4}$ inside the product times that unit in front, so $\Gamma_{5}^{2} = 1$ and $\Gamma_{5}a = -a\Gamma_{5}$ for vectors, and $P_{\pm} = \tfrac12(1 \pm \Gamma_{5})$. For a matrix $A$ of such numbers $\tilde A$ is its conjugate transpose.

\emph{(F), the fields.} Three lepton doublets $\ell_{\alpha}^{a}$ (flavour $\alpha$, component $a \in \{1, 2\}$), massless, of one chirality; the rung doublet $H^{b}$, a scalar doublet, massless at the temperatures considered; heavy neutral singlets $N_{i}$ with a symmetric invertible Majorana mass matrix $M_{R}$, taken diagonal with entries $M_{i} > 0$; the Dirac term $Y_{\alpha i}\,(\ell_{\alpha}\epsilon H)\,N_{i}$ with $(\ell_{\alpha}\epsilon H) = \sum_{a,b}\epsilon_{ab}\ell_{\alpha}^{a}H^{b}$, $\epsilon$ the antisymmetric symbol, and its conjugate. With $v$ the Fermi scale in the store's convention ($v = 246.22$ GeV, the rung doublet's value being $v/\sqrt2$), the Dirac mass matrix is $m_{D} = Y v/\sqrt2$ and the light block of Theorem \claimref{neutrino.seesaw-what-gauge-invariance-proves-what}(3) is $m = -m_{D}M_{R}^{-1}m_{D}^{\mathsf{T}}$. Put $\kappa = Y M_{R}^{-1}Y^{\mathsf{T}}$ and $\bar m^{2} = \sum_{\alpha\beta}|m_{\alpha\beta}|^{2}$, the sum of the squares of the light masses.

\emph{(LE), low energy.} Every invariant of the momenta is far below every $M_{i}^{2}$. \emph{(T), a thermal plasma with classical statistics.} Each species has the distribution $e^{-(E - \mu)/T}$; the lepton doublets of flavour $\alpha$ have potential $\mu_{\alpha}$ and their conjugates $-\mu_{\alpha}$, $|\mu_{\alpha}| \ll T$; the rung doublet has none. \emph{(X), the expansion law of a radiation plasma.} $H^{2} = \dfrac{8\pi^{3}g_{*}}{90}\,\dfrac{T^{4}}{M_{P}^{2}}$ with $M_{P}$ the non-reduced Planck mass ($M_{P}^{2} = 8\pi\bar M_{P}^{2}$), $g_{*}$ constant, and $T$ inversely proportional to the scale factor, so $dt = -dT/(HT)$. \emph{(N), numbers.} $g_{*} = 427/4$, $M_{P} = 1.220890 \times 10^{19}$ GeV, $v = 246.22$ GeV, $(0.050\ \mathrm{eV})^{2} \le \bar m^{2} \le (0.060\ \mathrm{eV})^{2}$. Lepton number $L_{\alpha}$ is the density of doublets of flavour $\alpha$ minus that of their conjugates.
\begin{enumerate}
\item[(i)] \emph{(The exchange at low energy is one contact term; proved at tree level.)} $(k - M)(k + M) = Q(k) - M^{2}$, so the heavy line is $(k + M)/(Q(k) - M^{2})$. Between two vertices of one chirality only its scalar part survives: $P_{-}(k + M)P_{-} = M P_{-}$ and $P_{-}kP_{-} = 0$. So the exchange of the singlets between two Dirac vertices has the coefficient $\kappa(q) = \sum_{i}Y_{\alpha i}Y_{\beta i}\,M_{i}/(M_{i}^{2} - q)$ at invariant $q = Q(k)$, with $\kappa(0) = \kappa$ and $|\kappa(q) - \kappa|_{\alpha\beta} \le \max_{i}\tfrac{|q|}{M_{i}^{2} - |q|}\sum_{i}|Y_{\alpha i}Y_{\beta i}|/M_{i}$. Under (LE) the exchange is the contact term $\tfrac12\sum\kappa_{\alpha\beta}(\ell_{\alpha}\epsilon H)(\ell_{\beta}\epsilon H)$ and its conjugate, and
\[
\kappa = -\frac{2}{v^{2}}\,m, \qquad \sum_{\alpha\beta}|\kappa_{\alpha\beta}|^{2} = \frac{4\,\bar m^{2}}{v^{4}} .
\]
The contact term changes lepton number by two and leaves baryon number unchanged.
\item[(ii)] \emph{(The two classes of processes; proved.)} For two lepton doublets to two conjugate rung doublets, $\ell_{\alpha}^{a}(p_{1})\,\ell_{\beta}^{c}(p_{2}) \to \bar H^{b}\bar H^{d}$, and for a lepton doublet and a rung doublet to their conjugates, $\ell_{\alpha}^{a}(p_{1})\,H^{b}(p_{2}) \to \bar\ell_{\beta}^{c}(p_{3})\,\bar H^{d}(p_{4})$, the squared amplitudes are
\[
|\mathcal{M}_{A}|^{2} = |\kappa_{\alpha\beta}|^{2}\,(\epsilon_{ab}\epsilon_{cd} + \epsilon_{ad}\epsilon_{cb})^{2}\;4\br{P_{-}p_{1}p_{2}}_{0}, \qquad |\mathcal{M}_{B}|^{2} = |\kappa_{\alpha\beta}|^{2}\,(\epsilon_{ab}\epsilon_{cd} + \epsilon_{ad}\epsilon_{cb})^{2}\;4\br{P_{-}p_{1}p_{3}}_{0} ,
\]
with $4\br{P_{-}p_{1}p_{2}}_{0} = 2\,p_{1} \cdot p_{2}$ (the term with $I_{4}$ has no scalar part) and $\sum_{abcd}(\epsilon_{ab}\epsilon_{cd} + \epsilon_{ad}\epsilon_{cb})^{2} = 12$. The reverse processes and the conjugate ones have the same squares.
\item[(iii)] \emph{(Cross-sections; proved.)} Summed over the doublet components, with the factor $\tfrac12$ for two identical particles in the final state, each class has $\sum\sigma = \dfrac{3\,|\kappa_{\alpha\beta}|^{2}}{8\pi} = \dfrac{3\,|m_{\alpha\beta}|^{2}}{2\pi v^{4}}$, independent of the energy; summed over flavours, $\dfrac{3\,\bar m^{2}}{2\pi v^{4}}$.
\item[(iv)] \emph{(The rate; proved under (T).)} The reaction densities at vanishing potentials are $\gamma_{A} = \tfrac{3}{16}\,\dfrac{T^{6}}{\pi^{5}}\sum|\kappa_{\alpha\beta}|^{2}$ and $\gamma_{B} = \tfrac{3}{8}\,\dfrac{T^{6}}{\pi^{5}}\sum|\kappa_{\alpha\beta}|^{2}$, and to first order in the potentials
\[
\frac{dL}{dt}\Big|_{\text{exchange}} = -\sum_{\alpha}\Gamma_{\alpha}L_{\alpha}, \qquad \Gamma_{\alpha} = \frac{3}{4\pi^{3}}\,(\kappa\tilde\kappa)_{\alpha\alpha}\,T^{3} = \frac{3}{\pi^{3}}\,\frac{(m\tilde m)_{\alpha\alpha}}{v^{4}}\,T^{3}, \qquad L = \sum_{\alpha}L_{\alpha} ,
\]
with $(m\tilde m)_{\alpha\alpha} \le \bar m^{2}$, and equality for one flavour exactly when $m$ is a multiple of the matrix unit at $(\alpha, \alpha)$. Flavour by flavour,
\[
\frac{dL_{\alpha}}{dt}\Big|_{\text{exchange}} = -\frac{3\,T^{3}}{2\pi^{3}v^{4}}\sum_{\beta}|m_{\alpha\beta}|^{2}\,(L_{\alpha} + L_{\beta}) ,
\]
which sums to the equation for $L$; it is not $-\Gamma_{\alpha}L_{\alpha}$, and $\Gamma_{\alpha}$ is the weight of $L_{\alpha}$ in the change of the total, not the damping rate of $L_{\alpha}$. Baryon number is unchanged, so $B - L$ changes at the rate $\sum_{\alpha}\Gamma_{\alpha}L_{\alpha}$, at most $\Gamma_{\max}\sum_{\alpha}|L_{\alpha}|$ in size, with $\Gamma_{\max} = 3\bar m^{2}T^{3}/(\pi^{3}v^{4})$.
\item[(v)] \emph{(Against the expansion; proved under (X) and (N).)} $\Gamma_{\max}/H = T/T_{W}$ with
\[
T_{W}^{2} = \frac{4\pi^{9}g_{*}\,v^{8}}{405\,M_{P}^{2}\,\bar m^{4}}, \qquad 1.48 \times 10^{13}\ \mathrm{GeV} < T_{W} < 2.14 \times 10^{13}\ \mathrm{GeV} .
\]
After a reheating at temperature $T_{R}$ within (LE), $\int\Gamma_{\max}\,dt = T_{R}/T_{W}$. So if the rate of change of $B - L$ is at most $c\,\Gamma_{\max}\sum_{\alpha}|L_{\alpha}|$ in size, for a number $c \ge 1$, the change of $B - L$ from the exchange after the reheating is at most $c\,(T_{R}/T_{W})\,\Lambda$, with $\Lambda$ the largest value of $\sum_{\alpha}|L_{\alpha}|$ after the reheating. \emph{(D)}: if moreover $\sum_{\alpha}|L_{\alpha}| \le |B - L|$ throughout (as when the $L_{\alpha}$ have one sign, the lepton asymmetry is in the doublets, and $B$ is zero or of the sign opposite to $L$), the relative change of $B - L$ is at most $e^{cT_{R}/T_{W}} - 1$. For $T_{R} \le 7.3 \times 10^{8}$ GeV, $T_{R}/T_{W} < 1/20000$ and that is below $c/(20000 - c)$: below $1/19999$ for $c = 1$ and below $1/1999$ for $c = 10$.
\end{enumerate}

\emph{Reading (argued).} \emph{For hypothesis (W).} Theorem \claimref{synthesis.conditional-inheritance-of-b-minus-l-and-the-conversion-coefficient-as-a-gram-ratio} takes as hypothesis (W) that the exchange of virtual heavy singlets does not change $B - L$ appreciably after the descent. Clause (v) gives that under (T), (X), (N), (D), a reheating temperature below $7.3 \times 10^{8}$ GeV and (LE) at that temperature (a reheating temperature far below the lightest heavy mass, a margin that neither Premise (R) nor the cap supplies, so it is a condition of clause (v)), which is the cap of Theorem \claimref{synthesis.untuned-fit-caps-lightest-heavy-neutrino} under Premise \claimref{neutrino.r-descent-reheats-below-lower-heavy} (R), Premise (EW) and a representative untuned fit. Premise (R) alone does not give it: it bounds the reheating temperature by the lower heavy scale, which is not bounded below $T_{W}$ by a large factor unless the cap holds, and near that scale (LE) fails. The factor $c$ covers what is not computed: Fermi and Bose statistics in place of classical ones, the redistribution of the asymmetry among species other than the lepton doublets (a potential of the rung doublet enters both classes; exactly: with a potential $\mu_{H}$ every term $\mu_{\alpha} + \mu_{\beta}$ of (iv) becomes $\mu_{\alpha} + \mu_{\beta} + 2\mu_{H}$, in both classes), and corrections of relative order $T^{2}/M_{i}^{2}$. \emph{What is not covered.} Singlets on the mass shell (decays and inverse decays), which (LE) excludes and which need a bound of the kind of Premise (R) with a margin; non-thermal injection; the hypotheses (T) and (Gr) of the stored theorem. \emph{The published rate.} In the stored conventions the published low-temperature rate is $3\bar m^{2}T^{3}/(\pi^{3}v^{4})$, the $\Gamma_{\max}$ of (iv); it is prior art and is not used.

## technical
At energies far below the heavy masses the exchange of a heavy neutral singlet between two Dirac vertices of one chirality keeps only the scalar part of the heavy line, so it is the contact term with coefficient $\kappa = YM_{R}^{-1}Y^{\mathsf{T}} = -2m/v^{2}$, $m$ the stored light block. Its two classes of processes, two lepton doublets to two conjugate rung doublets and a lepton doublet with a rung doublet to their conjugates, have squared amplitudes $|\kappa_{\alpha\beta}|^{2}$ times a doublet factor summing to $12$ times $2p_{1} \cdot p_{2}$ or $2p_{1} \cdot p_{3}$, the scalar part of a chiral product of the two momenta. The summed cross-sections are $3|m_{\alpha\beta}|^{2}/(2\pi v^{4})$ for each class. In a plasma with classical statistics the total lepton number obeys $dL/dt = -\sum_{\alpha}\Gamma_{\alpha}L_{\alpha}$ with $\Gamma_{\alpha} = 3(m\tilde m)_{\alpha\alpha}T^{3}/(\pi^{3}v^{4}) \le 3\bar m^{2}T^{3}/(\pi^{3}v^{4})$; flavour by flavour $dL_{\alpha}/dt = -\tfrac{3T^{3}}{2\pi^{3}v^{4}}\sum_{\beta}|m_{\alpha\beta}|^{2}(L_{\alpha} + L_{\beta})$, so $\Gamma_{\alpha}$ is not the damping rate of $L_{\alpha}$. Against the radiation expansion law this is $T/T_{W}$ with $T_{W}$ between $1.48$ and $2.14 \times 10^{13}$ GeV for the stated numbers, more than $20000$ times the stored cap on the reheating temperature. So below the cap, and far below the lightest heavy mass (a margin that neither Premise (R) nor the stored cap supplies), with the asymmetry in the lepton doublets (D), the relative change of $B - L$ is below one part in $19999$, and below one in $1999$ if the true rate is ten times larger. The smallness follows from the cap and not from Premise (R) alone. Ledger: transport-absent.

## lay
The matter of the universe carries a small excess that the series takes as given at the start. One way it could be erased afterwards is by collisions in the hot plasma that turn two leptons into two antileptons through a very heavy neutral particle that is never actually produced. This result works out how fast that goes, starting from the stored account of the neutrino masses. The answer depends only on the neutrino masses and the temperature: the process keeps pace with the expansion of the universe only above about $10^{13}$ GeV. The store's own estimate says the plasma after the descent was never hotter than about $10^{9}$ GeV, so the erasure is smaller than one part in ten thousand. This holds for a plasma in thermal equilibrium and for the heavy particle exchanged and not produced; it does not by itself show that the excess survives every other process.

## one-liner
For a thermal plasma with classical statistics and the radiation expansion law, heavy-singlet exchange far below the heavy masses changes lepton number at the rate $\sum_{\alpha}3(m\tilde m)_{\alpha\alpha}L_{\alpha}T^{3}/(\pi^{3}v^{4})$, slower than the expansion below $T_{W} \approx 1.5$ to $2.1 \times 10^{13}$ GeV; so after a reheating below $7.3 \times 10^{8}$ GeV and far below the lightest heavy mass, with the asymmetry in the lepton doublets, $B - L$ changes by under $1/19999$.
