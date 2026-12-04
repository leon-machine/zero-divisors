---
id: synthesis.no-exact-ladder-for-r-inside-the-continuum-mode-space
kind: claim
version: 1
title: 'No exact ladder for (R) on a mode space of absolutely continuous spectrum'
status: proved
region: synthesis
subject: thermality
tags: [thermal-premises, no-go, car-algebra, needs-continuum]
proposed_by:
  kind: ai
  session: 2026-12-03-r-theorem
ai_involved: 'yes'
credit:
- name: Leon Butler
  role: direction (the request that (R) be derived as a theorem, the instruction that the gap between its ladder wording and the continuum be closed or stated exactly, and the kill conditions)
- name: Claude Fable 5.2
  role: proposal, proof and drafting
  source: run 2026-12-03-r-theorem
review: draft
about:
- obj.hawking.continuum-mode-space
derivations:
- name: main
  uses:
  - hawking.i-state-continuum@5
  - hawking.imported-quasi-free-states-car-algebra@2
  - synthesis.null-vacuum-on-a-horizon-generator@1
  proof: proof-main.tex
checked_by:
- kind: proof
  derivation: main
- kind: check
  ref: check.py::check_ladder_flow_is_a_phase_and_the_ladder_condition_is_one_scalar_equation
- kind: check
  ref: check.py::check_exact_ladder_wording_is_tuned_to_the_period
- kind: check
  ref: check.py::check_packets_of_other_states_meet_the_ladder_wording_at_the_hawking_period
- kind: check
  ref: check.py::check_half_line_packets_are_never_colder_than_their_state
- kind: check
  ref: check.py::check_odd_element_twisting_every_generator_is_zero
lineage:
  motivated_by:
  - singularity.r-regularity-fixed-locus
  - synthesis.point-spectrum-boost-admits-no-half-sided-translations
  - synthesis.positive-null-energy-gives-r-premises
extraction:
  open_problem: op.r-premises-external
  note: >-
    Filed against op.r-premises-external, as the adversarial side of the question whether Premise (R)
    (singularity.r-regularity-fixed-locus, version 4) can be repinned to a theorem stated on the continuum of the
    generators. The stored note in (R) and clause (iv) of synthesis.positive-null-energy-gives-r-premises say
    that the ladder wording is recovered only for modes of vanishing Mellin width; this result says what
    cannot be recovered. Kill conditions registered before computing, none of which fired: (K1) a normalisable
    continuum mode exists on which the Killing flow acts by a phase (clause (i) excludes it for every element
    of the algebra, not only for quasi-free maps); (K2) an open family of packets, chosen without reference to
    the period, meets the ladder wording exactly (clause (iii) excludes it); (K3) an exact instance on positive
    frequencies with occupation at or below the Fermi-Dirac value at the mean. Read against the two results
    filed alongside by the constructive side (the ladder wording on window modes of the continuum I-state, and
    (R) on the eternal hole): clauses on signs, on bounds in the width and on the effective weight were dropped
    from this entity as duplicates of the first, and the comparison of the eternal hole's edge condition with
    the continuum statement, first written here, was moved to clause (iv) of the second, which is its home. No
    contradiction with either was found; clause (iii) here proves what clause (v)(c) of the first remarks (that
    exact agreement at prescribed weights uses the period). Version 1 as first filed stated clause (iv) under
    (A) alone; review found it false on the half line (every occupation is below one half there), and it is
    now stated under (A') with the true weaker statement under (A''). The title was given the hypothesis, the
    stored definition admitting point spectrum. What is NOT shown: no bound on the size of the departure in
    terms of the width is given here (the window-mode result gives one); the packets of clause (iv) are not
    shown to form an orthonormal family, so the clause concerns single modes; (R)'s own weights, which the
    premise takes from the mode set, are not derived or criticised; identifications of the atom's ladders with
    continuum modes other than as subalgebras with the restricted flow are not excluded; nothing is said about
    a hole formed by collapse. Duplicates and near entries. Clause (ii) is the one-mode case of
    hawking.gibbs-states-are-kms-conversely-finite and is clause (i) of the window-mode result; it is kept as
    the definition the other clauses use. The one-particle half of clause (i) is stored:
    synthesis.light-ray-continuum-is-the-twist-integral-of-arrays-and-window-values-are-twist-averages (i) (no
    closed subspace invariant under h has point spectrum; an array is a fibre of the continuum and not a
    Killing-invariant subsystem of it) and synthesis.positive-null-energy-gives-r-premises (iv) (the boost has
    no eigenvectors on the continuum). What is new to the store in clause (i) is exactly the statement for
    every element of the algebra, quasi-free or not. synthesis.point-spectrum-boost-admits-no-half-sided-translations
    is the converse direction (no Borchers mechanism on point spectrum). Imported and not stored as a Fact:
    the centre of the CAR algebra is the scalars (simplicity of the CAR algebra; O. Bratteli and D. W.
    Robinson, Operator Algebras and Quantum Statistical Mechanics 2, Theorem 5.2.5, cited from memory and not
    read for this entity); clause (i) is proved given it. Prior art, not premises, from memory: that a
    quasi-free dynamics with absolutely continuous one-particle spectrum is asymptotically abelian in the
    graded sense is standard in the theory of the ideal Fermi gas (same book). Premises: the symbol calculus
    of gauge-invariant quasi-free states is hawking.imported-quasi-free-states-car-algebra@2; of
    hawking.i-state-continuum@5 only the identification of the state with symbol (1 + e^(beta h))^-1 as the
    continuum I-state is used (its uniqueness clause is not); of
    synthesis.null-vacuum-on-a-horizon-generator@1 only clause (iii), the Mellin form of the boost on a
    half-generator. No novelty is claimed for the mathematics. Decisions for the maintainer: (1) whether the
    note in (R) is to cite clauses (i) and (iii); (2) whether the simplicity of the CAR algebra is to be
    imported as a Fact and pinned here; (3) whether hypothesis (A) is to be added to the stored definition of
    the continuum mode space for the generator case; (4) whether the id of this entity is to follow its new
    title (the id was left unchanged in the fix round because the results filed alongside refer to it);
    (5) pinned links to the two results filed alongside, which are cited in words. Ledger: transport-absent.
---

## formal
Let $\CAR(\mathfrak{h})$ with the dynamics $\tau_{t}(a^{*}(f)) = a^{*}(e^{I_{4}th}f)$ be the continuum mode space of Definition \claimref{obj.hawking.continuum-mode-space} (the unit of $\mathfrak{h}$ is $I_{4}$, numbers read in $\mathrm{span}\{1, I_{4}\}$). That Definition admits every self-adjoint $h$, the pure point case included, where exact ladders exist; the clauses below are under the hypotheses

\emph{(A)} the spectrum of $h$ is absolutely continuous: every vector's spectral measure has a density (clauses (i) to (iii));

\emph{(A$'$)} $h$ has Lebesgue spectrum on the whole line: it is multiplication by the variable on $L^{2}(\R, dx)$, with any multiplicity. This is the half-generator of a horizon, $h = \mp\kappa w$ in the Mellin variable $w$ of $u^{-1/2 + I_{4}w}$ (Theorem \claimref{synthesis.null-vacuum-on-a-horizon-generator}(iii)) (clause (iv), first part);

\emph{(A$''$)} $h$ has Lebesgue spectrum on the half line $[0, \infty)$: the s-wave sector, multiplication by the frequency on $L^{2}(\R_{+})$ (clause (iv), second part).

Each of (A$'$), (A$''$) implies (A). For a Borel function $0 \le s \le 1$ let $\omega_{s}$ be the gauge-invariant quasi-free state with symbol $s(h)$ (Fact \claimref{hawking.imported-quasi-free-states-car-algebra}), and $m_{\beta}(x) = (1 + e^{\beta x})^{-1}$, so that $\omega_{m_{\beta}}$ is the continuum I-state of Theorem \claimref{hawking.i-state-continuum} at period $\beta$, which is any positive number here. A \emph{packet} is a unit vector $f$ whose spectral measure $\mu_{f}$ has compact support; its occupation in $\omega_{s}$ is $n_{f}(s) = \omega_{s}(a^{*}(f)a(f)) = \int s\,d\mu_{f}$ and its mean frequency is $\bar\varpi_{f} = \int x\,d\mu_{f}(x)$. The \emph{ladder wording} is that of Premise \claimref{singularity.r-regularity-fixed-locus}: for a pair $v, v^{*}$ with $v^{2} = 0$, $vv^{*} + v^{*}v = 1$, a weight $\varpi$ and the phase flow $\alpha_{t} = \operatorname{Ad}(e^{Ut\varpi K})$, $K = v^{*}v - \tfrac12$, the relation $F_{a,b}(t + Up) = \omega(\alpha_{t}(b)a)$ for $a, b \in \{v, v^{*}\}$, $F_{a,b}(t) = \omega(a\,\alpha_{t}(b))$, where $U$ is the unit of the algebra that carries the ladder: $J = e_{2}e_{3}$ on the ladders of the radial atom, as in the premise, and $I_{4}$ on a ladder $a(f), a^{*}(f)$ of the continuum mode space. The two units are not identified by this result. No clause below rests on (R) or on Premise (N$_{+}$).
\begin{enumerate}
\item[(i)] \emph{(No ladder with a phase-acting Killing flow; proved, given that the centre of the CAR algebra is the scalars.)} Under (A), if $x \in \CAR(\mathfrak{h})$ satisfies $\tau_{t}(x) = (\cos\varpi t + I_{4}\sin\varpi t)\,x$ for all $t$ and some real $\varpi$, then $x$ is a scalar, and $x = 0$ if $\varpi \neq 0$. Hence $\CAR(\mathfrak{h})$ contains no pair $v, v^{*}$ with $v^{2} = 0$, $vv^{*} + v^{*}v = 1$ on which the Killing flow acts by a phase, with any weight, zero included; and a bounded map $V$ from a one-particle space with a diagonal phase flow $e^{I_{4}tD}$ to $\mathfrak{h}$ with $Ve^{I_{4}tD} = e^{I_{4}th}V$ is zero. For every packet and every $s$, $\omega_{s}(a^{*}(f)\tau_{t}(a(f))) \to 0$ as $|t| \to \infty$, while a phase flow keeps its modulus. (That the centre of the CAR algebra is the scalars is the simplicity of that algebra, a standard fact used as imported and not stored as a Fact. The one-particle statement, that $h$ has no eigenvectors and no invariant subspace with point spectrum, is stored; see the Reading. What this clause adds is the statement for every element of the algebra.)
\item[(ii)] \emph{(The ladder wording is one scalar equation; proved, elementary.)} For a state $\omega$ on the algebra of one ladder, with $n = \omega(v^{*}v)$, the ladder wording at weight $\varpi$ and period $p$ holds if and only if $n = (1 + e^{p\varpi})^{-1}$, whichever unit $U$ the ladder carries. So a pair (mode with $0 < n < 1$, weight $\varpi \neq 0$) meets it at exactly one real $p$, namely $p = \varpi^{-1}\ln\frac{1 - n}{n}$, which may be negative or zero; and at $\varpi = 0$ it holds for every $p$ or for none, according as $n = \tfrac12$ or not. Say that the pair $(f, \varpi)$ of a packet and a weight \emph{meets the ladder wording at period $p$ in $\omega_{s}$} if $n_{f}(s) = (1 + e^{p\varpi})^{-1}$: this is the wording for the ladder $a(f), a^{*}(f)$ with the Killing flow replaced by the phase flow of weight $\varpi$, which by (i) is a replacement and never a restriction.
\item[(iii)] \emph{(Exact agreement is tuned to the period; proved.)} Under (A), for a packet $f$ and a real weight $\varpi$ let $Z(f, \varpi) = \{\beta > 0 : n_{f}(m_{\beta}) = m_{\beta}(\varpi)\}$. Then $Z(f, \varpi) = (0, \infty)$ if and only if $\varpi = 0$ and $\mu_{f}$ is symmetric about $0$ (then $n_{f} = \tfrac12$ and the wording names no period); otherwise $Z(f, \varpi)$ has no accumulation point in $[0, \infty)$. So no packet with a weight chosen without reference to the period meets the ladder wording on an interval of periods, and a family of packets on which a continuum I-state meets the ladder wording exactly, at nonzero weights, is a family adapted to that state's period.
\item[(iv)] \emph{(One packet does not see the state's period; proved.)} \emph{On the whole line.} Under (A$'$), let $s$ be $m_{\beta'}$ for some $\beta' > 0$, or the symbol $\chi_{(-\infty, 0)}$ of the ground state of the flow. For every real $\varpi$ and every $n^{*} \in (0, 1)$ there is a packet $f$ with smooth spectral density, $\bar\varpi_{f} = \varpi$ and $n_{f}(s) = n^{*}$. Hence for every $\varpi \neq 0$ and every real $p$ some packet of mean frequency $\varpi$ meets the ladder wording at period $p$ in $\omega_{s}$, with its weight, the mean, inside the convex hull of its spectral support: in particular at $p = \beta$ in the I-state at every other period and in the ground state, and at every $p \neq \beta$ in the I-state at period $\beta$. \emph{On the half line.} Under (A$''$), for $\varpi > 0$ and $\beta' > 0$ the occupations $n_{f}(m_{\beta'})$ of the packets of mean frequency $\varpi$ fill exactly the open interval $(m_{\beta'}(\varpi), \tfrac12)$. So the periods $p$ at which some packet of mean frequency $\varpi$ meets the ladder wording in the I-state at period $\beta'$ are exactly those with $0 < p < \beta'$: at the period $\beta$ in the I-state at every longer period $\beta' > \beta$, and at no period $p \ge \beta'$; no packet there has negative mean frequency, and the ground state of the flow has every occupation zero.
\item[(v)] \emph{(Against the continuum statement; proved.)} On a half-generator of a horizon, (A$'$) with $h = \mp\kappa w$, let (R$_{c}$) be: the state on the half-generator algebra is KMS for the future-directed boost at rapidity period $2\pi$, that is, the continuum I-state at $\beta = 2\pi/\kappa$. The ladder wording at period $\beta$ on a packet, at its mean frequency, does not give (R$_{c}$): by (iv) the I-state at any other period, which is not (R$_{c}$), has such packets. In the other direction (R$_{c}$) does not give the ladder wording at the mean frequency on any packet of frequencies of one sign: this is the strict convexity of $m_{\beta}$ there, clause (iv)(a) of the result filed alongside on window modes of the continuum I-state, with its clause (v)(a) for strictness.
\end{enumerate}
\emph{Reading.} A theorem that delivers the continuum statement (the I-state at rapidity period $2\pi$ on the generators) does not deliver the stored ladder wording of (R) on any subsystem of the continuum: by (i) the phase-acting flow is absent there, and by (ii) to (iv) what a packet inherits is one number, which equals the Fermi-Dirac value at a weight prescribed in advance only for a weight or a packet fitted to the period. The result excludes ladders that are subalgebras with the restricted flow; it does not exclude other identifications, such as the window reading of the atom's ladders, in which the weight is the one defined by the mode's occupation. The bounds in the spectral width, the signs of the departure and the statement for all modes of a window together are the subject of the result filed alongside on window modes; the clauses here are the obstructions that result does not state: (i) for every element of the algebra, (iii) the necessity of the tuning, (iv) the failure for single modes. The one-particle half of (i) is stored: no closed subspace invariant under $h$ has point spectrum, an array being a fibre of the continuum and not a Killing-invariant subsystem of it (Theorem \claimref{synthesis.light-ray-continuum-is-the-twist-integral-of-arrays-and-window-values-are-twist-averages}(i)), and the boost has no eigenvectors on the continuum (Theorem \claimref{synthesis.positive-null-energy-gives-r-premises}(iv)); neither is used. Clause (i) is the converse of Theorem \claimref{synthesis.point-spectrum-boost-admits-no-half-sided-translations}, which shows that the mechanism producing $2\pi$ is absent on point spectrum. Whether the premise of the eternal hole (stationary, and regular at the edge) restates (R) is treated in clause (iv) of the result filed alongside on the eternal hole, not here. Transport-absent.

## technical
Premise (R) is worded on ladders: each mode carries a pair $v, v^{*}$ and the Killing flow acts on it by a phase with a weight. Every route to (R) as a theorem works instead on the continuum of a horizon's generators, where the boost has continuous spectrum, and ends with the continuum I-state at rapidity period $2\pi$. This result fixes what cannot pass from the one to the other. It is stated for mode spaces of absolutely continuous spectrum; the stored definition of the continuum mode space also allows point spectrum, where ladders exist.

First, nothing passes exactly as a subsystem. Under absolutely continuous spectrum the dynamics is asymptotically abelian in the graded sense, so the only elements of the algebra that the flow multiplies by a phase are scalars: there is no ladder in the mode space on which the Killing flow is the phase flow of the premise, whether built from one-particle vectors or not. The one-particle case is already stored; the statement for the whole algebra is what is added. A wave-packet's own correlation function decays in time.

Second, once the phase flow is put in by hand, the ladder wording is a single equation between the mode's occupation, its weight and the period. In the I-state a packet's occupation is the average of the Fermi-Dirac function over the packet's spectral measure. Exact agreement with the Fermi-Dirac value at a nonzero weight prescribed in advance can occur, but for a given packet and weight only on a discrete set of periods, so a family that agrees exactly has been fitted to the period: the proof compares odd moments. In the other direction, on the generators, where frequencies of both signs occur, the state at any other period, and the ground state of the boost, have packets that meet the ladder wording at the Hawking period exactly, with the weight at the packet's mean frequency. Where only positive frequencies occur (the s-wave sector) this holds in a weaker form: a packet of a given mean frequency can look as hot as one likes but never colder than its state, so only states colder than the Hawking temperature have packets that meet the wording at the Hawking period. The ladder wording on one packet therefore carries the state's period only together with a control of the width, which is what the companion result on window modes quantifies.

Imported or stored and used: the quasi-free symbol calculus; the continuum I-state; the Mellin form of the boost on a half-generator; the simplicity of the CAR algebra (standard, not stored). Transport-absent.

## lay
The series assumes that each quantum mode at a black hole's horizon, taken alone, is thermal at the Hawking temperature. The assumption is written for a list of separate modes, each ticking at its own fixed rate. The known ways of proving such a statement work instead with modes spread continuously along the horizon's light rays. This result shows that the two pictures do not fit together as part and whole. The continuous picture contains no mode that ticks at one fixed rate, so the assumption as written cannot hold on any subsystem of the continuous picture. What a realistic mode, a wave-packet, inherits is one number, how full it is. Compared with the Hawking value at a frequency fixed in advance, such as the packet's average frequency, that number matches only approximately, with the mismatch going away as the packet's spread of frequencies shrinks. (If the frequency is instead read off from how full the mode is, the match is exact by construction; the two statements are one fact with two choices of frequency.) A packet can be built to match exactly at a frequency fixed in advance, but only by fitting it to the temperature, and packets can equally be built (on the horizon's light rays, where frequencies of both signs occur) that match the Hawking temperature in a state that is at a different temperature altogether.

## one-liner
On a mode space of absolutely continuous spectrum no element but a scalar is multiplied by a phase under the Killing flow, so no ladder of (R) is a subsystem there; a wave-packet inherits one number, which equals the Fermi-Dirac value at a weight prescribed in advance only on a discrete set of periods, and where the spectrum is the whole line (a horizon's half-generator) single packets of states at other periods, and of the ground state, meet the wording at the Hawking period, while on the half line only packets of states at longer periods do.
