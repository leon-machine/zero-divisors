---
id: synthesis.mirror-conversion-stationarity-deposit-sensitivity-and-the-charge-term
kind: claim
version: 1
title: 'The mirror''s conversion: stationarity, deposit sensitivity and the charge term'
status: proved
region: synthesis
subject: dark-matter
tags: [mirror-sector, matter-asymmetry, hypercharge-and-anomalies]
proposed_by:
  kind: ai
  session: 2026-12-30-decidable
ai_involved: 'yes'
credit:
- name: Leon Butler
  role: direction (the audit item, the decision to record the premise first and derive its scope later, the instruction to rederive the quoted coefficients from the store)
- name: Claude Fable 5.2
  role: proposal, proof and drafting
  source: run 2026-12-30-decidable
review: draft
derivations:
- name: main
  uses:
  - synthesis.conditional-inheritance-of-b-minus-l-and-the-conversion-coefficient-as-a-gram-ratio@2
  - synthesis.imported-equilibrium-baryon-number-as-a-fraction-of-b-minus-l@1
  - synthesis.abelian-charges-of-the-sixteen-and-the-terms-that-break-them@2
  - dark-tower-matter.mirrors-composition@6
  proof: proof-main.tex
checked_by:
- kind: proof
  derivation: main
- kind: check
  ref: check.py::check_full_equilibrium_is_stationary_under_every_subset_of_pairings
- kind: check
  ref: check.py::check_sensitivity_of_the_mirror_share_to_the_deposit
- kind: check
  ref: check.py::check_condensate_form_reproduces_the_imported_relation_and_the_charge_term
- kind: check
  ref: check.py::check_conditional_threshold_for_the_unbroken_phase
lineage:
  motivated_by:
  - dark-matter.premise-mirror-deposit-thermal-in-conserved-charges
  - dark-matter.mirror-share-assembled
  - dark-matter.seeding-gravity-floor-dark-towers-temperature
extraction:
  open_problem: op.matter-asymmetry-origin
  note: >-
    Filed against item (l) of op.matter-asymmetry-origin (added 28 December 2026), which asks for the
    calculation behind the scope of the premise on the mirror's deposit to be stored. Proved here, by exact
    linear algebra on the stored susceptibility form: the stationarity of the full-equilibrium state, the
    two sensitivity coefficients (the unstored 7821/6734 and 1221/922 are confirmed, for lepton flavours
    conserved separately; with the flavours equilibrated among themselves they are 869/994 and 407/406),
    the interpolating form that reproduces the imported relation for every expectation value, and from it
    the charge term of the doublet's potential (the unstored -(48/6241)(N^2/6)(v/T)^2 T^4 is confirmed as
    the first order of an expression that is exact within linear response with the massless form; mass
    corrections to the susceptibilities, also of first order in (v/T)^2, are outside that form and are not
    included). The two slopes hold for lepton flavours conserved separately, with the departure of the
    right-handed electron number measured from its full-equilibrium value at the deposit's own flavour
    charges; the quoted equilibrium values -3/79 and -7/111 are those of a deposit with equal flavours.
    None of the postulates in the past cone of the pins, the premise on the mirror's deposit among them, is
    used in the argument: the entry computes what that premise's scope rests on and does not assume it. Conditional and proved: the criterion for a phase of unbroken
    weak symmetry under three named hypotheses. NOT proved and not part of the statement: the numerical
    value of the lowest temperature ratio. It needs inputs the store does not hold (the thermal mass
    coefficient of the doublet with its gauge, top and quartic couplings, the entropy count of this tower's
    plasma) and it lies outside linear response (the potential of B - L is 1.7 temperatures at the
    threshold). With those inputs from the literature, cited from memory, the criterion gives 1.78 to 1.83
    times 10^-3 for the lowest ratio with an unbroken phase, in agreement with the unstored 1.8 to 1.9
    times 10^-3; for the lowest ratio at which the anomalous weak process acts at all it gives 1.3 to 1.5
    times 10^-3 with the exact charge term, where the unstored 1.7 times 10^-3 is what the first-order
    charge term gives when it is used at v/T of 1.2 to 1.5, outside its range. Both figures are argued, not
    computed to the standard of a stored number. Decided on 30 December 2026 (Leon Butler): the store's
    convention for the two sensitivities is separately conserved lepton flavours (7821/6734 and 1221/922),
    with 869/994 and 407/406 kept as the equilibrated-flavour values; the convention is adopted and not
    derived (whether the mirror's lepton flavours equilibrate among themselves before its freeze-out is
    not shown). And below the scope of the premise on the mirror's deposit the series makes no claim about
    the mirror's conversion or share. Transport-absent: equilibrium thermodynamics of the
    Standard Model plasma on the stored charges.
---

## formal
\emph{Setting.} As in Theorem \claimref{synthesis.conditional-inheritance-of-b-minus-l-and-the-conversion-coefficient-as-a-gram-ratio}, clauses (iv) to (vi): the fermions of the plasma are $N_{f} = 3$ families of the fifteen with the charges $n_{B}$, $n_{L}$, $B - L$, $Y$, $T_{3}$, $Q_{\mathrm{em}} = T_{3} + Y$ of \claimref{synthesis.abelian-charges-of-the-sixteen-and-the-terms-that-break-them}; the bosons are the two components of $N_{H} = 1$ doublet of hypercharge $\tfrac12$ and the weak boson of charge one with two helicities; the susceptibility form is $\chi(X, X') = \sum_{\text{fermion states}}XX' + 2\sum_{\text{boson states}}XX'$, and densities respond linearly, $n_{X} = \tfrac{T^{2}}{6}\chi(X, \mu)$, for a state $\mu$ (an assignment of potentials that is a combination of the charges the equilibrated reactions conserve). The neutral gauge charges are $Y$ and $T_{3}$ in the unbroken phase and $Q_{\mathrm{em}}$ in the broken phase. Write $D_{f} = \tfrac13 n_{B} - L_{f}$ for the three lepton flavours, $n_{e}$ for the right-handed electron number of the first flavour (minus the number of $e^{c}$), and $c_{\mathrm{sym}} = \tfrac{28}{79}$, $c_{\mathrm{br}} = \tfrac{12}{37}$ for the stored ratios.

\emph{Hypotheses, each named.} (L) Linear response with the massless form, part of hypothesis (T) of the cited Theorem. (F) The lepton flavours are conserved separately, as in clause (vi) of the cited Theorem. (C) A condensate of the doublet's neutral component $\varphi_{0}$ with expectation value $v$, $|\varphi_{0}|^{2} = v^{2}/2$, contributes $-\tfrac12v^{2}\mu(\varphi_{0})^{2}$ to the grand potential density, that is $6x\,X(\varphi_{0})X'(\varphi_{0})$ to $\chi$ with $x = (v/T)^{2}$, with $Y$ and $T_{3}$ both neutral. (M) Without charge the doublet's potential is $V_{0} = \tfrac{\gamma}{2}(T^{2} - T_{0}^{2})v^{2} + \tfrac{\lambda}{4}v^{4}$ with constants $\gamma, \lambda > 0$ and $T_{0}^{2} > 0$ (a mean-field form; $\gamma$, $\lambda$ and $T_{0}$ are not stored), and $N = 6\,n_{B-L}/T^{3}$ is constant in time. Clauses (i) and (ii) use (L), and (ii) states where it uses (F); (iii) uses (L) and (C); (iv) uses (L), (C) and (M). None of the postulates in the past cone of the cited results, the premise on the mirror's deposit (\claimref{dark-matter.premise-mirror-deposit-thermal-in-conserved-charges}) among them, is used in the argument.
\begin{enumerate}
\item[(i)] \emph{(Stationarity.)} Let $\mathcal{C} \subseteq \mathcal{C}'$ be the spaces of charges conserved by a reaction network and by a part of it, and let $\mu_{0} \in \mathcal{C}$ be the equilibrium state of the whole network at given values of its charges. Then $\mu_{0}$ is the only state in $\mathcal{C}'$ with $\chi(X, \mu) = \chi(X, \mu_{0})$ for every $X \in \mathcal{C}'$. So the full-equilibrium state is the equilibrium state of every part of the network at its own values of the further conserved charges: within one phase, a deposit that is thermal in its conserved charges keeps $n_{B} = c\,n_{B-L}$ whichever pairings are out of equilibrium. Between the phases it is not stationary, $c_{\mathrm{sym}} - c_{\mathrm{br}} = \tfrac{88}{2923}$.
\item[(ii)] \emph{(Sensitivity to a deposit that is not thermal.)} Under (F), with the first flavour's charged-lepton pairing out of equilibrium, so that $n_{e}$ is conserved as well,
\[
n_{B} = \tfrac{6}{13}D_{1} + \tfrac{12}{37}(D_{2} + D_{3}) + \tfrac{198}{481}\,n_{e}\ \ \text{(unbroken)},\qquad n_{B} = \tfrac{206}{461}D_{1} + \tfrac{140}{461}(D_{2} + D_{3}) + \tfrac{198}{461}\,n_{e}\ \ \text{(broken)} .
\]
The full-equilibrium value of $n_{e}$ at given flavour charges is $n_{e}^{\mathrm{eq}} = (-185D_{1} + 52D_{2} + 52D_{3})/711$ (unbroken) and $(-95D_{1} + 16D_{2} + 16D_{3})/333$ (broken); at equal flavours, $D_{f} = \tfrac13n_{B-L}$, these are $-\tfrac{3}{79}\,n_{B-L}$ and $-\tfrac{7}{111}\,n_{B-L}$. For a deposit with $n_{e} = n_{e}^{\mathrm{eq}} + y_{e}\,n_{B-L}$, the departure being measured from the full-equilibrium value at the deposit's own flavour charges, the mirror share relative to equal conversion is
\[
f_{2} = 1 + \tfrac{7821}{6734}\,y_{e}\ \ \text{(unbroken)},\qquad f_{2} = 1 + \tfrac{1221}{922}\,y_{e}\ \ \text{(broken)} .
\]
These two slopes need (F), the lepton flavours conserved separately; they hold for every distribution of the deposit over the flavours when $y_{e}$ is measured as stated, and with $y_{e}$ measured from the equal-flavour values $-\tfrac{3}{79}$ and $-\tfrac{7}{111}$ they hold exactly for deposits with $D_{1} = n_{B-L}/3$, equal flavours among them. If instead the lepton flavours are equilibrated among themselves, so that $B - L$ and $n_{e}$ are the only conserved numbers, the two slopes are $\tfrac{869}{994}$ and $\tfrac{407}{406}$. Which of the two conventions applies to the mirror is not decided here. With no conversion at all the share is the deposit's ratio of baryon number to $B - L$ divided by $c$, between $0$ and $\tfrac{79}{28}$ or $\tfrac{37}{12}$ for a deposit whose baryon number lies between zero and its $B - L$.
\item[(iii)] \emph{(One form for both phases, and the charge term.)} Under (C), with $Y$ and $T_{3}$ neutral for every $x \ge 0$,
\[
\frac{n_{B}}{n_{B-L}} = \frac{4\,(77 + 27x)}{869 + 333x},\qquad \chi_{\mathrm{eff}}(x) := \frac{6\,n_{B-L}}{T^{2}\mu_{B-L}} = \frac{869 + 333x}{121 + 33x} .
\]
The first is the imported relation (Fact \claimref{synthesis.imported-equilibrium-baryon-number-as-a-fraction-of-b-minus-l}, clause (a), at $n_{f} = 3$, $n_{s} = 1$ and $m_{W}^{2}/m_{D}^{2} = \tfrac{3}{22}x$) for every $x$; at $x = 0$ the two are $\tfrac{28}{79}$ and $\tfrac{79}{11}$, and as $x \to \infty$ they tend to $\tfrac{12}{37}$ and $\tfrac{111}{11}$, the values of the broken phase with $Q_{\mathrm{em}}$ alone neutral. The free energy density of holding $n_{B-L} = N\,T^{3}/6$ is $N^{2}T^{4}/(12\,\chi_{\mathrm{eff}})$, so the charge contributes to the doublet's potential
\[
\Delta V(v) = -\frac{88}{79}\,\frac{x}{869 + 333x}\,N^{2}T^{4} = -\frac{8}{6241}\,N^{2}\,T^{2}v^{2} + O(v^{4}) ,
\]
negative and decreasing in $v$: at fixed $B - L$ the charge favours the broken phase. The expression is exact within (L) and (C): the massless form leaves out the mass corrections to the susceptibilities, which are also of first order in $x$ and are not computed here.
\item[(iv)] \emph{(When the mirror has a phase of unbroken weak symmetry; conditional on (L), (C), (M).)} The coefficient of $v^{2}$ in $V_{0} + \Delta V$ at $v = 0$ is $\tfrac12\gamma(T^{2} - T_{0}^{2}) - \tfrac{8}{6241}N^{2}T^{2}$, so $v = 0$ is a local minimum when $16N^{2} < 6241\,\gamma\,(1 - T_{0}^{2}/T^{2})$ and a local maximum when $16N^{2}$ exceeds that. Hence for $N \ge \tfrac{79}{4}\sqrt{\gamma}$ it is a local maximum at every temperature, and for smaller $N$ it is a local minimum at every temperature above $T_{0}\,(1 - 16N^{2}/(6241\gamma))^{-1/2}$ and a local maximum below it. For $T \gg T_{0}$ a broken minimum at $x = (v/T)^{2} > 0$ satisfies $N^{2} = \tfrac{79}{88 \cdot 869}\,\tfrac12(\gamma + \lambda x)(869 + 333x)^{2}$, which exceeds the value $\tfrac{6241}{16}(\gamma + \lambda x)$ that the first-order term of (iii) would give.
\end{enumerate}
\emph{Reading for the mirror (argued; the inputs are not stored).} In the mirror $N = 6\,n_{B-L}/T'^{3}$ grows as $\xi^{-3}$ at the inherited $B - L$. By (iv) the mirror has a phase of unbroken weak symmetry only for $N < \tfrac{79}{4}\sqrt{\gamma}$, and by clause (f) of the imported Fact the anomalous weak process acts only while $v/T$ is below about $1.2$ to $1.5$. With $\gamma$ between $0.38$ and $0.40$ and $\lambda$ about $0.13$ (mean field, literature values cited from memory), and this tower's entropy count of about $107$, the first condition is $\xi$ above $1.78$ to $1.83 \times 10^{-3}$ and the second $\xi$ above $1.3$ to $1.5 \times 10^{-3}$. At these values the potential of $B - L$ is about $1.7$ temperatures or more, so hypothesis (L) fails there and the figures are estimates of the place, not results; they are not asserted by this entry.

## technical
The mirror tower inherits the same $B - L$ as this one but is colder, and the mirror share of one needs it to convert $B - L$ to baryon number with this tower's coefficient. Premise \claimref{dark-matter.premise-mirror-deposit-thermal-in-conserved-charges} carries that as a statement about the state of the mirror's deposit, with a scope in the temperature ratio; the calculation behind it was quoted and not stored. This entry stores the part of it that is exact.

First, stationarity. The equilibrium state of the full reaction network is a combination of the charges every reaction conserves; switching reactions off enlarges that space, and the same state is still the unique state with its own charge values, because the susceptibility form is positive definite. So a deposit that is thermal in its conserved charges converts with the stored coefficient whichever pairings have decoupled, within one phase. Second, sensitivity. If the right-handed electron number departs from its full-equilibrium value by $y_{e}$ per unit $B - L$ while its pairing is out of equilibrium, the share is $1 + \tfrac{7821}{6734}y_{e}$ in the unbroken phase and $1 + \tfrac{1221}{922}y_{e}$ in the broken one, the quoted values, for lepton flavours conserved separately and the departure measured from the full-equilibrium value at the deposit's own flavour charges (for a deposit with equal flavours that value is $-\tfrac{3}{79}$ or $-\tfrac{7}{111}$ of $B - L$); the slopes are $\tfrac{869}{994}$ and $\tfrac{407}{406}$ if the flavours are equilibrated among themselves. The convention matters; the first is that of the cited theorem's flavour clause and, by decision of 30 December 2026, the store's convention for these sensitivities, adopted and not derived.

Third, the two phases are the two ends of one form. Adding to the stored form the charge carried by a condensate of the doublet's neutral component gives the imported interpolation of the ratio exactly, for every value of $v/T$, and gives the susceptibility of $B - L$ as $(869 + 333x)/(121 + 33x)$. Holding a fixed $B - L$ then costs less free energy in the broken phase, which lowers the doublet's potential by $\tfrac{88}{79}N^{2}T^{4}x/(869 + 333x)$; its first order is the quoted $-\tfrac{8}{6241}N^{2}T^{2}v^{2}$. This is exact within linear response with the massless form; mass corrections to the susceptibilities are of the same order in $v/T$ and are left out. With a mean-field potential for the doublet, the unbroken phase exists only if $N$ is below $\tfrac{79}{4}\sqrt{\gamma}$. Turning that into a lowest temperature ratio needs the thermal mass coefficient and the entropy count, which the store does not hold, and takes the plasma outside linear response; the resulting figures, about $1.8 \times 10^{-3}$ for the unbroken phase and $1.3$ to $1.5 \times 10^{-3}$ for any conversion, are argued, and below the scope of the premise the series makes no claim. The stored floor of a dark tower's temperature ratio from gravitational seeding (\claimref{dark-matter.seeding-gravity-floor-dark-towers-temperature}), $1.2 \times 10^{-3}$ at its reference values, lies just below both; none of the three figures is certified. None of the stored postulates behind the cited results, the premise on the deposit included, is used in the derivation.

\emph{Decisions of 30 December 2026.} The store's convention for the two sensitivities is the first pair, for separately conserved lepton flavours, hypothesis (F); the second pair is kept as the equilibrated-flavour values. The convention is adopted and not derived: this entry does not decide it, as its formal level says, and whether the mirror's lepton flavours equilibrate among themselves before its freeze-out is not shown. Below the scope of Premise \claimref{dark-matter.premise-mirror-deposit-thermal-in-conserved-charges}, a temperature ratio above about $2 \times 10^{-3}$, the series makes no claim about the mirror's conversion or its share; the two argued figures say only where an estimate places the loss of the unbroken phase and the end of the conversion.

## lay
Our world and its mirror start with the same excess of matter over antimatter, counted in a particular combination. A hot plasma shares that excess out and fixes what fraction ends up as ordinary nuclear matter. This entry stores three exact facts about that sharing in a mirror world that is colder than ours. If the excess was handed out the way heat would spread it, the fraction comes out the same no matter which slow reactions never caught up. If it was not, the fraction shifts by a definite amount, a little more than one for one with the misplaced share of one kind of electron. And the excess itself pushes the mirror plasma towards the state in which the conversion stops, by a definite amount that grows as the mirror gets colder. Below roughly two thousandths of our temperature the mirror has no phase of unbroken weak symmetry, and somewhat colder still, near one and a half thousandths, the conversion stops; both figures are estimates, because they need numbers this collection does not hold and stretch the approximation used.

## one-liner
On the stored susceptibility form, the full-equilibrium state is stationary under every subset of decoupled pairings within a phase; a right-handed electron number off its equilibrium value by $y_{e}$ per unit $B - L$ moves the mirror share to $1 + \tfrac{7821}{6734}y_{e}$ (unbroken) or $1 + \tfrac{1221}{922}y_{e}$ (broken) for separately conserved lepton flavours (the store's convention) and $y_{e}$ measured from the equilibrium value at the deposit's flavour charges ($-\tfrac{3}{79}$, $-\tfrac{7}{111}$ at equal flavours), and by slopes $\tfrac{869}{994}$, $\tfrac{407}{406}$ if the flavours equilibrate among themselves; and, if a condensate carries charge $v^{2}\mu$ (C) and the doublet has a mean-field potential (M), the charge lowers that potential by $\tfrac{88}{79}N^{2}T^{4}x/(869 + 333x)$ within linear response with the massless form (L), and an unbroken phase exists only for $N < \tfrac{79}{4}\sqrt{\gamma}$.
