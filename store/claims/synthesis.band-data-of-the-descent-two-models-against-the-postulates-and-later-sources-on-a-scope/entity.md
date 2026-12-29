---
id: synthesis.band-data-of-the-descent-two-models-against-the-postulates-and-later-sources-on-a-scope
kind: claim
version: 4
title: 'Band data of the descent: two models against the 74 postulates; later sources on a scope'
status: proved
region: synthesis
subject: dark-energy
tags: [no-go, undetermined-input, pairing-and-bogoliubov, needs-continuum]
proposed_by:
  kind: ai
  session: 2026-11-30-three-biggest
ai_involved: 'yes'
credit:
- name: Leon Butler
  role: direction (the question, the route by two models, the kill conditions, the instruction that the list of premises checked be explicit and that the scope not be exceeded)
- name: Claude Fable 5.2
  role: proposal, proof and drafting
  source: run 2026-11-30-three-biggest
- name: Claude Opus 5.5
  role: maintainer pass, postulate-table check accepts a listed postulate proved at a newer version
  version: 2
  source: maintainer pass 2026-12-04
- name: Claude Opus 5.5
  role: maintainer pass, postulate-table check reads definitions and accepts a listed postulate re-kinded at a newer version
  version: 3
  source: maintainer pass 2026-12-04
- name: Claude Fable 5.2
  role: 'check updated at the maintainers decision: later retirements of tabled postulates accepted'
  version: 4
  source: 'maintainer pass 2026-12-28 (assumption audit)'
amendments:
- version: 4
  kind: correction
  defect: 'the check of the dated table required every tabled postulate to be in the store, so it would fail on a later retirement, which is a change after the tables date like a later version'
review: draft
about:
- obj.synthesis.gtg-flat-spacetime-gauge-fields
derivations:
- name: main
  uses:
  - synthesis.descent-slice-constraints-and-the-three-readings-of-a-white-deposit@1
  - synthesis.hadamard-condition-leaves-the-deposit-spectrum-free-on-bounded-bands@3
  - synthesis.finite-range-descent-deposit-cannot-seed-cmb@6
  - synthesis.red-tilt-criterion-on-power-law-stages-and-the-index-ledger-of-the-stored-sources@1
  - synthesis.adiabatic-deposit-modulation-is-a-time-shift@5
  - synthesis.imported-planck-2018-lcdm-parameters@3
  proof: proof-main.tex
checked_by:
- kind: proof
  derivation: main
- kind: check
  ref: check.py::check_growing_solution_slice_data_and_projection
- kind: check
  ref: check.py::check_two_members_differ_in_amplitude_and_index_on_the_observed_band
- kind: check
  ref: check.py::check_band_bogoliubov_maps_reach_every_ratio_and_cost_no_energy
- kind: check
  ref: check.py::check_table_of_the_postulates_is_sorted_into_seven_classes
- kind: check
  ref: check.py::check_no_exit_after_the_descent_and_every_row_misses_the_window
- kind: check
  ref: check.py::check_causal_range_bound_before_a_mode_enters
lineage:
  motivated_by:
  - synthesis.hadamard-deposit-premise
  - synthesis.wall-conjugation-invariance-on-a-radiation-type-descent-floors-the-dirac-deposit-and-selects-none
  - synthesis.trace-anomaly-leaves-no-exact-radiation-field-at-a-tame-wall
  - synthesis.pati-salam-chain-defects-cannot-source-spectrum
  - synthesis.quasi-free-deposit-is-vacuum-plus-shot-noise
extraction:
  maintainer_pass:
    by: maintainer-2026-12-28
    date: '2026-12-28'
    note: 'Correction: Leon''s decision of 24 December 2026 (assumption audit), item 23: the two Kasner premises are retired; they remain hypotheses of the Kasner-exit results. The check of the dated table of postulates now accepts a postulate of the table that was retired by tombstone after the tables date (the two Kasner premises and C3, retired 28 December 2026), as it already accepted later versions and later proofs. The statement and the table are unchanged. Version 3 -> 4.'
  maintainer_pass_2026_12_04_version_3:
    by: maintainer-2026-12-04
    date: '2026-12-04'
    note: Version 2 -> 3. Premise (P) was proved at its version 3 and sheaf.tameness re-kinded as a definition (moved to store/objects) on 4 December 2026, so the table's check now reads store/objects as well and accepts a listed postulate proved or defined at a newer version; the table and the statement are unchanged.
  maintainer_pass_r_theorem:
    by: maintainer-2026-12-04
    date: '2026-12-04'
    note: Version 1 -> 2. Premise (R) was proved at its version 5 (4 December 2026), so the table's check now accepts a listed postulate that is proved at a newer version, as its own comment already treated later versions; the table and the statement are unchanged.
  open_problem: op.descent-state-and-spectrum
  note: >-
    Filed against op.descent-state-and-spectrum, on its attack item of 24 November 2026 (a negative settlement by
    two models) and on the negative clause of its success statement. Labels, which the formal level repeats.
    PROVED: the projection and the slice formulas of clause (i); the two pairs of members of clauses (ii) and
    (iii) as first-order descents and as deposits of a free scalar with the stated band data; clause (vii)(a);
    clause (vii)(b) GIVEN the named hypothesis (CS). MECHANICAL: the table of clause (iv) equals the store's
    list of postulates at the time of writing, id by id and version by version (74); the check reads the front
    matter of every entity under store/claims and requires each listed postulate to be a postulate of the store
    at a version not below the listed one, so a wrong id or a version not yet stored makes the check fail, while
    a postulate added later, or a later version of a listed one, is outside the table and is not covered. ARGUED: that
    each of the twenty postulates that bear on the deposit is satisfied by every member, and with it the
    headline that the stored postulates leave the band data free. The reading is on the collar only and the
    postulates are prose: the Hadamard-deposit premise on the first-order perturbed field is argued (existence
    by propagation through an interpolating field); the two Kasner premises are met by a stage, a state and a
    rule constructed for the members; indifference is read on the ensemble, not on a realisation; the tameness
    of the perturbed wall is not examined. CITED: the defect row of (vii)(c). One member holds the record's
    amplitude and index because they were put in by hand: this is an independence model, not a mechanism.
    What is new relative to the store, and what is not. Not new: the freedom of a band ratio under the Hadamard
    condition and the freedom of the slice data are stored theorems, and the absence of exit after the descent
    is stored; the identification of the slice's curvature datum with a field of local delays of the one
    descent is the stored slice result (its clauses (iii) and (iv)) with the stored modulation result, and is
    the standard separate-universe statement (the delta-N reading of the curvature perturbation; cited from
    memory, not read: Salopek and Bond 1990; Sasaki and Stewart 1996; Wands, Malik, Lyth and Liddle 2000). New:
    the explicit members; the explicit variant $(\psi, 0, 0)$ with $\delta_{H} = \psi/(3X^{2})$ and its form
    on the flat slice; the table as a list in place of the pattern searches behind the stored sentences "no
    stored premise fixes the band data" and "no stored premise selects a reading"; the inequality of (vii)(b).
    Kill conditions written before computing: a stored premise ties the band data (not fired at the scope each
    premise declares, on the argued reading; two strong readings of indifference, neither in a stored text,
    would tie them, clause (vi): the dilatation reading to index 0 with the amplitude free, the reading on
    realisations to $\zeta = 0$); the members are not first-order perturbations (not fired); the projection
    disagrees with the stored formula (not fired); the store has no free scalar on the collar (not fired); a
    stored source after the descent matches index and amplitude with no chosen number (not fired); a stored
    structure acting after the descent with no stored index or bound (fired: the vacuum of the pair of Premise
    (TT) at second order, named as not covered). Scope, stated so that it is not exceeded: first order in the
    slice data; two descriptions joined, free test fields on the unperturbed collar for the state and a
    perfect radiation fluid for the first-order source; premises means the 74 postulates at the versions of
    the table; named hypotheses of single results are not premises. The entity does not say that the series
    can never supply the spectrum. Decisions for the maintainer: (1) the problem's record: the status stays
    reformulated; whether its known text records the negative clause on this scope; (2) whether the growing
    amplitude of the descent is to be registered as a free input, which would make the first half a
    registration and not an argued reading of the present list; (3) whether hypothesis (CS) is to be derived
    in the store or kept as named; (4) the id of this entity still carries the wording of its first title
    ("are free", "no stored later source supplies them") and may be renamed at merge; (5) wall-level postulates
    (tameness, the Kasner premises) for perturbed members beyond the collar are not examined. Literature, none
    used as a premise, cited from memory and not read: Fulling, Narcowich and Wald 1981 (existence of Hadamard
    states by deformation); Zel'dovich 1965 and Abbott and Traschen 1986 (spectra of causal sources outside the
    Hubble length). Ledger: transport-absent.
  flags:
  - 'the headline (the stored postulates leave the band data free) is argued: it rests on the reading of clause (iv), on the collar only'
  - 'scope: first order in the slice data; free test fields on the unperturbed collar joined to a perfect radiation fluid at first order'
  - 'one member holds the record''s amplitude and index by hand: an independence model, not a mechanism'
  - 'clause (vii)(b) is conditional on the named hypothesis (CS), not a stored premise'
  - 'not covered: the vacuum of the pair of Premise (TT) at second order; an active source at entry other than the stored defects; a state of the conformal factor; added content; the wall; any later premise'
  - 'the table check reads the store: a listed id that is not a stored postulate, or a listed version above the stored one, makes it fail; postulates added later and later versions are outside the table'
---

## formal
Units $\hbar = c = 1$. \emph{What is proved, what is mechanical, what is argued.} Proved: clauses (i), (ii), (iii), (vii)(a), and (vii)(b) given its named hypothesis (CS). Mechanical: the table of clause (iv) is the store's list of postulates. Argued: that every postulate of the table is satisfied by every member (clause (iv), on the collar only), clause (v), and therefore the closing statement that the stored postulates leave the band data free. One member holds the record's amplitude and index because they are put in by hand: the members are independence models, not a mechanism.

\emph{Setting and scope.} (S1) A Cauchy collar of the descent on which the descended gravitational field on flat spacetime (Definition \claimref{obj.synthesis.gtg-flat-spacetime-gauge-fields}) is the radiation field, $\hb(b) = b/a$ with $a = a'\eta$, $\eta = x\cdot\gamma_{0}$ the conformal time, together with a first-order scalar perturbation in the form of Proposition \claimref{synthesis.descent-slice-constraints-and-the-three-readings-of-a-white-deposit}, the matter responding at first order as a perfect fluid with $p = \rho/3$ (the hypothesis of its clause (iii)). Nothing is assumed at the wall, and no statement below is about the wall. (S2) The quantum fields are free test fields on the unperturbed collar, as in the stored results on the deposit. (S1) and (S2) are two descriptions joined, not one model: the state is specified at zeroth order, and its first-order stress is taken to be the fluid's. (S3) A \emph{premise} is an entity of status postulate: the $74$ of the table of the proof, at the versions listed there. Named hypotheses of single results, (UE), (LC), (FR), (FM), (QP), (CW), (RD), (DF), (A), (E), (F), are not premises. (S4) The descent temperature is at most $10^{12}$ GeV. The \emph{observed band} is $B = \{k : 2^{-8}k_{*} \le k \le 2^{5}k_{*}\}$, $k_{*} = 0.05\ \mathrm{Mpc}^{-1}$ the pivot, which holds the present Hubble scale ($k_{*}/a_{0}H_{0}$ lies between $222$ and $223$); the \emph{band data} of a descent are the amplitude and the index of $\Delta^{2}_{\zeta}(k)$ on $B$, $\zeta_{\infty}$ being the conserved amplitude of the cited Proposition; the record has $A_{s} = 2.1 \times 10^{-9}$ and $N_{\mathrm{obs}} = n_{s} - 1 = -0.0351 \pm 0.0042$ (Fact \claimref{synthesis.imported-planck-2018-lcdm-parameters}). Write $x = k\eta/\sqrt3$, $g(x) = 3(\sin x - x\cos x)/x^{3}$, $d(x) = (\cos x + x\sin x)/x^{3}$, $X = a_{d}H_{d}/k$, $x_{d} = 1/(\sqrt3X)$.
\begin{enumerate}
\item[(i)] \emph{(The growing family; proved.)} For each wave vector the field with potential $\Psi = A_{0}\,g(x)\cos kx^{1}$ in the zero-shear slicing solves the first-order field equations of the cited clause (iii), is an even power series in $\eta$ with no singular term at $\eta = 0$, and has $\zeta_{\infty} = -\tfrac32A_{0}$: the stored projection $-[\mathcal{R}(\cos x + x\sin x) + \tfrac14\delta_{c}\cos x]$ returns $-\tfrac32A_{0}$ on $g$ and $0$ on $d$. On its comoving slice at the descent its slice data are $u = 0$, $\psi = (\tfrac32 - \tfrac14x_{d}^{2} + \dots)A_{0}$ and $\delta = -2x_{d}^{2}g(x_{d})A_{0} = (\tfrac43x_{d}^{2} - \tfrac{2}{15}x_{d}^{4} + \dots)\zeta_{\infty}$. \emph{Variant.} A deposit uniform and at rest on the descent slice, $(\psi, \delta, u) = (\psi, 0, 0)$, has $\zeta_{\infty} = -\psi(\cos x_{d} + x_{d}\sin x_{d})$, expansion datum $\delta_{H} = \psi/(3X^{2})$, and a decaying part $D = -A_{0}\,g(x_{d})/d(x_{d})$. On the flat slice through the same events (relabelling of time with $\mathcal{H}\xi = \psi$) the variant has $(\psi, \delta, u) = (0, -4\psi, \psi)$: it is the time-shift direction $(1, 3, 0)$ of Proposition \claimref{synthesis.adiabatic-deposit-modulation-is-a-time-shift}(i), a field of local delays of the one descent, with $\zeta = \delta\ln T_{d} = -\psi$ and no entropy mode. That the slice's curvature datum is a field of local delays is the content of the two cited Propositions together and is the standard separate-universe statement; what is added here is the explicit variant.
\item[(ii)] \emph{(Channel G, two first-order descents that differ in the band data; proved as a construction on the scope.)} Let the first-order field be a centred Gaussian ensemble of growing solutions of (i), homogeneous, isotropic and independent of the deposit's own noise, with $\Delta^{2}_{\zeta}(k) = A_{j}(k/k_{*})^{N_{j}}$ on $B$, continued to zero within one octave on each side: $(A_{1}, N_{1}) = (2.1 \times 10^{-9}, -0.0351)$, the record's values, put in by hand, and $(A_{2}, N_{2}) = (2.1 \times 10^{-10}, 0)$. Let the state of the fields be, in both members, the stored thermal deposit, homogeneous and at rest on each member's comoving slice up to relative order $x_{d}^{2}$: locally the same state in both members, displaced in time from place to place by the member's delay, and the same state as a whole only at zeroth order (on a flat slice the temperature varies, $\delta\ln T_{d} = -\psi$). Then: each realisation is band-limited, hence an entire function of the point; the variance of $\zeta$ is below $4 \times 10^{-8}$, so both are first-order perturbations; the ratio of the two spectra lies between $8.8$ and $12.2$ on $B$ ($10 \cdot 2^{-0.1755}$ and $10 \cdot 2^{0.2808}$ at the ends); member $2$ is between $8$ and $9$ standard deviations from the measured index; the deposit's own thermal noise, taken up by the slice's expansion, adds less than $1.3 \times 10^{-39}$ on $B$ (the stored flat-slice term, below $4 \times 10^{-41}$ at the pivot with index $+1$ for a descent temperature up to $10^{12}$ GeV, (S4)); and on $B$ the matter contrast of a member on its comoving slice is below $2 \times 10^{-8}$ of $\zeta$.
\item[(iii)] \emph{(Channel M, occupation numbers; proved.)} On the collar the scalar of the field strength vanishes, so every free massless real scalar field obeys $\chi'' + k^{2}\chi = 0$ ($\chi = a\phi$) whatever its curvature coupling. Let $\omega$ be a homogeneous isotropic quasi-free state of such a field with data bounded on a shell $k_{1} \le k \le k_{2}$, $k_{1} > 0$, and $t$ a continuous positive function equal to $1$ off the shell. The Bogoliubov map with $\alpha = \tfrac12(t + 1/t)$, $\beta = \tfrac12(t - 1/t)$ and the phase of clause (i) of Theorem \claimref{synthesis.hadamard-condition-leaves-the-deposit-spectrum-free-on-bounded-bands} gives a state $\omega_{t}$ that is homogeneous, isotropic, quasi-free and even, whose two-point function differs from that of $\omega$ by a smooth bisolution (so $\omega_{t}$ is Hadamard exactly when $\omega$ is), whose slice spectrum is $t^{2}$ times that of $\omega$, also when $\omega$ is mixed, and whose occupation over the reference is $N + (2N + 1)\beta^{2}$ where $\omega$ has $N$ and no pair term; the maps compose, $t_{1}$ then $t_{2}$ being $t_{1}t_{2}$. Two members, on the shell $\tfrac18 \le k/k_{*} \le 8$: $t^{2} = 4(k/k_{*})^{-2}$ and $t^{2} = 9(k/k_{*})^{2}$ on $\tfrac14 \le k/k_{*} \le 4$, with $t$ returning monotonically to $1$ within the octave on each side, applied alike to every real component of a multiplet: amplitudes $4$ and $9$, exponents $-2$ and $+2$ of the ratio where the laws hold, added occupations below $36(2N + 1)$ over a reference of occupation $N$ (below $36$ over a pure reference), and, built on the thermal deposit ($N < a_{d}T_{d}/k$), an energy below $2 \times 10^{-74}$ of that of one thermal degree of freedom (below $2.4 \times 10^{-98}$ over a pure reference), since $k_{*}/(a_{d}T_{d}) < 2 \times 10^{-26}$.
\item[(iv)] \emph{(The audit: the table mechanical, the reading argued, on the collar only.)} The store holds $74$ entities of status postulate, and the table of the proof lists them with the version read (the check compares the table with the store). They are sorted into seven classes: A, the foundation and positivity of values ($5$); B, numbers of the laws and relations among them ($12$); C, structure, identifications and rules ($15$); M, model specifications of the simulations ($6$); O, the recording premises ($3$); H, states of horizon and boundary-mode systems other than the fields on the collar ($13$); D, those that name the descent, its deposit, its wall, the gravitational field on the collar, or a class of states that includes the fields on the collar ($20$). \emph{Reading (argued; the postulates are prose with no formal semantics).} The $54$ postulates of classes A to H name no state of a field on the collar, no datum of the descent slice and no value of a two-point function on a band. For the $20$ of class D the proof gives one test each, with these limits. Premise \claimref{synthesis.hadamard-deposit-premise} (HD): proved for channel M and for channel G at zeroth order, argued on the first-order perturbed field. The two Kasner premises: met by a stage, a state before the descent and a rule that are constructed for the members; the premises fix none of the three, and whether a rule that is ``part of the laws'' may be so chosen is not decided here. The two indifference premises: read on the ensemble, which is homogeneous and isotropic; a single realisation singles out places (clause (vi)). Tameness: the scope is the collar, the tameness of the perturbed wall is not examined, and the test records only that the solutions of (i) have no singular term at $\eta = 0$ in the prescribed radiation field. The remaining fifteen are satisfied by the members to the extent that they are satisfied by the stored thermal deposit on the unperturbed collar (argued). On that reading, and on the scope (S1) to (S4), no stored postulate ties the amplitude or the index on the observed band.
\item[(v)] \emph{(Proved stored results that speak of the deposit; by reading, argued.)} None excludes a member. The finite-range bound does not apply to band-limited members, and member $1$ has the range it requires. The shot-noise bound and the white-noise and exchangeable-deposit results have as hypothesis a homogeneous quasi-free deposit; the members of channel G are homogeneous only on their comoving slices and at zeroth order, so these results do not apply to their first-order part (their matter second moments are not ``unchanged'': on a flat slice the temperature carries the delay), and at zeroth order they hold as for the stored deposit. The modulation result's adiabatic direction is (i), and its hypothesis (LC) is a choice of slice. The infrared clause of the cited Theorem concerns bands reaching $k = 0$. The frozen-point and conversion results need hypothesis (F) and the stabiliser-invariant state.
\item[(vi)] \emph{(Strong readings, none adopted by a stored text; computed.)} (a) Indifference read on each realisation, as forbidding any placement of hotter and colder regions that nothing determines, would force $\zeta = 0$: it would tie the band data, to no spectrum at all, against the record. (b) Indifference read as forbidding any scale in the slice datum far outside the descent's Hubble length would make the datum's correlator homogeneous of degree zero under the dilatation of the slice: index $0$ exactly, between $8$ and $9$ standard deviations from the measured value, amplitude free. (c) If the rule of the second Kasner premise were continuity of $\zeta$ and the state before the descent the adiabatic vacuum of the stored Kasner results, the index would lie in $[2, 3]$. The list is of the readings examined and is not claimed complete.
\item[(vii)] \emph{(Sources acting after the descent, on a scope.)} (a) (Proved.) On a power-law stage $a \propto t^{p}$, $\tfrac{d}{dt}(aH) = p(p - 1)t^{p - 2} < 0$ for the stored stages $p = \tfrac12$ and $p = \tfrac23$: no mode leaves the Hubble length; their rows of the stored ledger are index $2$ and index $0$, with $D - 9q^{2} = 12p - 8 = -2, 0$. With the frozen point's constant, $(aH)^{2}/H_{0}^{2} = \Omega_{m}/a + \Omega_{\Lambda}a^{2}$ has least value between $0.878^{2}$ and $0.879^{2}$, so the pivot stays inside by more than $222$. (b) (Proved given (CS).) Hypothesis (CS), \emph{causal range}, a named hypothesis and not a stored premise or a stored result: the curvature perturbation generated by a source acting after the descent on a field with $\zeta = 0$ there has, at conformal time $\eta$, no correlation beyond the comoving separation $2\eta$. Then, by Proposition \claimref{synthesis.finite-range-descent-deposit-cannot-seed-cmb}(i), while the field is the radiation field, $\Delta^{2}_{\zeta}(k) \le \tfrac{16}{3\pi}\,\sigma^{2}X^{-3}$ with $\sigma^{2}$ the variance of that $\zeta$ and $X = aH/k$: an amplitude of at least $2.0 \times 10^{-9}$ needs $X < 947$ for $\sigma^{2} \le 1$, $X < 10$ for $\sigma^{2} \le 10^{-6}$ and $X < 4$ for $\sigma^{2} \le 4 \times 10^{-8}$; and at one time the bound is a multiple of $k^{3}$, falling by $2^{39}$ down the $13$ octaves of $B$. (c) (Cited.) After a mode has entered, the one active source the store holds, the defects of the stored chain, supplies less than $4.3 \times 10^{-17}$ of the temperature power at $\ell = 10$ under Premise (R) (Proposition \claimref{synthesis.pati-salam-chain-defects-cannot-source-spectrum}). So on the scope (a) the stored stages, (b) sources obeying (CS) before a mode enters, (c) the stored defects after it, no stored source acting after the descent supplies the measured band data. \emph{Not covered:} an active source at entry other than those defects (a pattern search of the stored statements finds none; argued); the vacuum of the pair of Premise \claimref{synthesis.premise-canonical-pair-on-the-two-null-directions} acting at second order; a state of the conformal factor of the gravitational field, which no stored premise grants; added content, weight-zero scalars with an equation of fourth order among them; a source that violates (CS), which is a datum of the descent in the sense of (ii); and (CS) itself, which is not derived.
\end{enumerate}
\emph{Consequently (argued, since it rests on the reading of (iv)).} On the stated scope the stored postulates, as read, leave free both the deposited occupation numbers on a band (iii) and the amplitude and index of the curvature perturbation on the observed band (ii), the latter as the growing amplitude of the descent, a field of local delays of the one descent; and (proved given (CS), with the gaps named) no stored source acting after the descent supplies them. The statement is about the $74$ postulates at the versions of the table and the results named; it does not say what a premise adopted later could fix, and it is not a mechanism for the spectrum. \emph{Reading (argued).} The two channels are not on a par. In channel G the datum is conserved outside the Hubble length (Fact \claimref{synthesis.imported-superhorizon-zeta-conservation}) and member $1$ is the record's spectrum, put in by hand. In channel M the datum is the occupation of a free field; in an interacting plasma a soft mode of a scalar relaxes in much less than a Hubble time, so channel M shows that the postulates do not fix occupation numbers and is not a candidate carrier. The scalar part of the first-order gravitational field is fixed by its source at non-null momentum; the datum of channel G is therefore the deposit's own growing amplitude (its local delay), not a variable of the gravitational field, and Premise (TT) does not bear on it. Transport-absent.

## technical
The problem of the primordial spectrum has a negative clause in its success statement: show that the series cannot fix the deposited occupation numbers and that no source acting after the descent supplies the spectrum. The store already held the two freedoms as theorems, a band ratio of a scalar is free under the Hadamard condition and the slice data of the descent are free, but the sentence that no stored premise removes them rested on searches by pattern. This entry lists the postulates, exhibits models, and says which of its steps are proved and which are argued.

Proved: two pairs of models. In the first, the first-order field is a growing solution of the stored first-order equations, which outside the Hubble length is a field of local delays of the one descent, equivalently the curvature of the descent slice (the stored slice and modulation results together, the standard separate-universe statement); the state is the stored thermal deposit on each member's comoving slice, the same in both members only locally and at zeroth order. Its amplitude as a function of wavenumber is the conserved curvature perturbation, so one member is given the record's amplitude and index on the observed band, by hand, and the other a tenth of the amplitude and no tilt. Both are small perturbations and both are adiabatic. In the second pair the state of a free scalar is changed by Bogoliubov maps on a shell of momenta, which change the two-point function by a smooth kernel and form a group acting on band ratios; the energy involved is below $2 \times 10^{-74}$ of one thermal degree of freedom.

Mechanical: the table of the $74$ postulates, which the check compares with the store. Argued: that each postulate is satisfied by each member. Fifty-four name no state of a field on the collar and no datum of the slice. Twenty do, or might, and each has a test with stated limits: the Hadamard-deposit premise is proved at zeroth order and argued for the perturbed field; the Kasner premises are met by a stage, a state and a rule constructed for the purpose; indifference is read on the ensemble (read on a realisation it would forbid every ripple); the tameness of the perturbed wall is not examined, the scope being the collar. The headline, that the present postulates leave the band data free, is therefore an argued reading supported by proved models, not a theorem.

For sources after the descent: the stored stages have no exit (proved); a source of causal range, a named hypothesis that is not derived here, is bounded by the stored finite-range inequality, which forces it to act within a factor $947$ of a mode's entry even with variance one and within a factor of a few for a variance of the size of the measured power, and bounds it by the cube of the wavenumber at any one time; and after entry the one stored active source, the chain's defects, is negligible. Outside the scope: another active source at entry (none stored), the vacuum of the (TT) pair at second order, a state of the conformal factor, added content, and anything a later premise adds. The result is negative, conditional as stated, and transport-absent.

## lay
The series has no account of the faint ripples seen in the early universe, and it was an open question whether what it already assumes could ever fix them. This entry gives part of an answer. It builds two versions of the universe's first moment that differ in their ripples: one has exactly the observed ripples, the other has ripples ten times weaker with no tilt. Each of the series' seventy-four assumptions is then argued, one at a time, to be obeyed by both versions; that step is an argument about what each assumption says, not a calculation, and it looks only at a thin layer just after the start, not at the starting surface itself. The observed ripples were put in by hand: this shows that the assumptions allow them, not that they explain them. The difference between the two versions lies in tiny local delays of the starting event from place to place, a quantity that none of the assumptions is read as fixing. The entry also shows that none of the later causes the series holds can make the ripples, if no cause links regions farther apart than light could have travelled: the universe after the start never stretches fast enough, such a cause would have to act at just the moment each ripple becomes visible and would have the wrong pattern, and the one such cause the series contains is far too weak. One quantum effect of gravitational waves, and kinds of matter the series does not contain, are not examined. So, as the series stands and as its assumptions are read here, the ripples are a free starting condition. A new assumption could change that.

## one-liner
On a stated scope (first order, a radiation-type collar and not the wall, the $74$ stored postulates at listed versions), two explicit first-order descents with locally the same stored thermal deposit and different growing amplitudes, one with the record's $A_{s}$ and index put in by hand (an independence model, not a mechanism) and one with a tenth of the amplitude and no tilt, and two deposits of a free scalar that differ by a Bogoliubov map on a shell, are constructed (proved); that every postulate is satisfied by every member is argued, one postulate at a time, over a list that the check compares with the store, so the conclusion that the present postulates leave the band data free is argued; and, given the named hypothesis (CS) of causal range, a source acting after the descent is bounded by $\tfrac{16}{3\pi}\sigma^{2}X^{-3}$, the stored stages have no exit and the stored defects are below $4.3 \times 10^{-17}$ of the power, with the vacuum of the (TT) pair at second order, a state of the conformal factor, added content and unstored active sources not covered.
