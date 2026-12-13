---
id: synthesis.free-fields-at-every-helicity-locality-the-sign-of-the-form-and-the-soft-source
kind: claim
version: 1
title: 'Free fields at every helicity: locality, the sign of the form and the soft source'
status: proved
region: synthesis
subject: quantum-fields
tags: [quantum-gravity, gauge-fields, recovers-known-physics]
proposed_by:
  kind: ai
  session: 2026-12-13-tt-top-down
ai_involved: 'yes'
credit:
- name: Leon Butler
  role: direction
- name: Claude Fable 5.2
  role: proposal, proof and drafting
  source: run 2026-12-13-tt-top-down
review: draft
derivations:
- name: main
  uses:
  - synthesis.locality-of-the-attached-free-fields-fixes-their-statistics@5
  - synthesis.imported-free-field-spin-statistics-and-guido-longo-theorem@2
  - field-theory.twistor-attachment@6
  - field-theory.fock-space-maxwell-modes@5
  - synthesis.first-order-gravitational-field-has-two-free-directions-at-null-momentum-and-four-constraints@2
  - synthesis.weyl-flat-variations-carry-only-the-stress-trace-and-the-whole-stress-clause-is-the-trace-free-channel@1
  - synthesis.source-of-the-gravitational-field-what-the-helicity-two-mode-fixes-and-four-models@1
  proof: proof-main.tex
checked_by:
- kind: proof
  derivation: main
- kind: check
  ref: check.py::check_derivative_of_the_inverse_square_is_the_harmonic_part
- kind: check
  ref: check.py::check_bracket_vanishes_for_exactly_one_sign_at_every_degree
- kind: check
  ref: check.py::check_degree_four_sample_is_the_sum_over_the_two_free_directions
- kind: check
  ref: check.py::check_soft_source_of_rank_three_has_no_coupling
- kind: check
  ref: check.py::check_sign_of_the_form_is_the_sign_of_the_exchange
lineage:
  motivated_by:
  - synthesis.premise-canonical-pair-on-the-two-null-directions
  - field-theory.imported-standard-field-theory
  - hawking.helicity-lift-joints-itemised
extraction:
  open_problem: op.gravitational-field-at-null-momentum
  note: >-
    Filed against the open item "a derivation of (TT)" of op.gravitational-field-at-null-momentum, as a
    statement of scope for any derivation of Premise (TT) that starts from the conformal storey's modules and
    the stored statistics theorem. It is mostly negative and is meant as such. What it adds to the store: the
    statistics theorem's step "P(d)(1/Q) is not zero at spacelike separation", which that theorem proves for
    the three stored sums of degree 0, 1 and 2, is proved here for every degree with a closed form (the
    harmonic part of the sum); the bracket is written with the two weights kept apart, which shows that
    locality does not see the common sign of the form and that a field with one of the two parts alone is
    never local; the soft-momentum argument of the stored source theorem is run at rank three, where it leaves
    no coupling (given the pole form and the requirement that the coupling be unchanged by the rotors that
    fix the momentum, which at rank three is a hypothesis: the store holds no mode of helicity three from
    which to derive it); and the sign of an exchange through a pair is shown to be the sign of the pair's form, so that
    the positive residue of clause (iv) of the stored first-order theorem fixes that sign only together with a
    self-adjoint generator. What it does NOT do: it derives no states for any field, it does not show that
    helicity 3/2 or 3 is excluded (nothing stored excludes them, and the soft argument only removes a coupling
    of pole form), and it does not treat a source for helicity 3/2. Kill condition registered before
    computing: that the existence of the storey's module and the locality argument apply word for word at
    helicities 3/2 and 3 and that nothing stored selects helicity two. Outcome: it fired for the two steps
    themselves (clauses (i), (ii) hold at every degree and the stored multiplicity formula holds at every
    helicity); what selects helicity two is the stored gauge field whose free part has that helicity (a
    selection by the classical field, which is the content of the premise) and, for modes that matter emits at
    soft momentum, the pole-form source (clause (iii), under its two hypotheses, the pole form and the invariance of the
    coupling under the rotors that fix the momentum). A second registered condition, that some
    stored proved result makes the argument fail at those helicities, did not fire: none was found (searched:
    gravitino, helicity or spin three halves and three, higher helicity, supercurrent, the stored clause of
    Weinberg and Witten). No assumes edge is declared and none is needed: Premise (TT) is named in the Reading
    only, and every clause holds without it. Prior art, not premises: Pauli's free-field argument for every
    spin is the stored Fact's clause (ii); the formula of clause (i) is Hobson's theorem on harmonic
    differentiation in the signature of spacetime (classical, from memory; the proof given here does not use
    it); that massless particles of helicity three and above have no soft coupling is in Weinberg 1964
    (reference Weinberg1964; its abstract was read in an earlier session for the stored source theorem, the
    statement on helicity three is from memory of the body). Decisions for the maintainer: (1) whether the
    stored statistics theorem's formal statement is to cite clause (i) here for every degree, and to add that
    its normalisation of the particle weight to +1 is a choice of sign, so that locality alone does not fix
    the sign of the form (clause (ii)(b) here); this is a clarification of the stored theorem, whose statement
    "c > 0 when the norm is positive" is true as stored, and not a correction; (2) whether the Reading's sentence on what selects helicity two is taken into the open-problem
    record. Ledger: transport-absent.
---

## formal
\emph{Setting.} $\Cl(1,3)$ with signature $(+,-,-,-)$, frame $\gamma_{\mu}$ and $I_{4} = \gamma_{0}\gamma_{1}\gamma_{2}\gamma_{3}$; numbers are read in $\mathrm{span}\{1, I_{4}\}$. On the vectors $\xi$ with $Q(\xi) \neq 0$ let $f(\xi) = 1/Q(\xi)$, let $\nabla$ be the vector derivative and $\nabla^{2}$ its square. For a real polynomial function $P$ of a vector $k$, homogeneous of degree $d$, $P(\nabla)$ is the operator with $\nabla$ in place of $k$, so that $(a \cdot k)^{d}$ becomes $(a \cdot \nabla)^{d}$. A \emph{free field of the two-part form} is the one of the proof of Theorem \claimref{synthesis.locality-of-the-attached-free-fields-fixes-their-statistics}: a particle part $\int d\mu\,u(k)\,a(k)\,e^{-I_{4}k \cdot x}$ and an antiparticle part $\int d\mu\,v(k)\,b^{*}(k)\,e^{I_{4}k \cdot x}$ over the forward null cone, with one polarisation sum $P$ for both parts, homogeneous of degree $d$, and brackets $[a(k), a^{*}(k')]_{\eta} = w_{1}\delta$, $[b(k), b^{*}(k')]_{\eta} = w_{2}\delta$, where $[x, y]_{\eta} = xy + \eta\,yx$, $\eta = \pm 1$, and $w_{1} \neq 0$, $w_{2}$ are real. With a vacuum annihilated by $a$ and $b$, $w_{1}$ and $w_{2}$ are the values of the form on one quantum of each part. The stored theorem is the case $w_{1} = 1$, $w_{2} = c$.
\begin{enumerate}
\item[(i)] \emph{(The derivative of $1/Q$ is the harmonic part; proved.)} Every $P$ homogeneous of degree $d$ is in exactly one way $P = H_{P} + Q\,P'$ with $\nabla^{2}H_{P} = 0$ and $P'$ a polynomial, and
\[
H_{P} = \sum_{j \ge 0} \frac{(-1)^{j}\,(d-j)!}{4^{j}\,j!\,d!}\;Q^{j}\,(\nabla^{2})^{j}P .
\]
On $Q(\xi) \neq 0$,
\[
P(\nabla)\,f\,(\xi) = (-2)^{d}\,d!\;\frac{H_{P}(\xi)}{Q(\xi)^{d+1}} .
\]
$H_{P}$ agrees with $P$ on the null cone, and $H_{P} = 0$ if and only if $P$ vanishes on the null cone. So for every degree $d$ and every $P$ that does not vanish identically on the null cone, $P(\nabla)f$ is a nonzero rational function, nonzero on a dense open subset of the spacelike vectors, and $P(\nabla)f(-\xi) = (-1)^{d}P(\nabla)f(\xi)$.
\item[(ii)] \emph{(The bracket at every degree; proved, given the imported two-point function of Fact \claimref{synthesis.imported-free-field-spin-statistics-and-guido-longo-theorem}(i).)} For a free field of the two-part form whose sum $P$ does not vanish identically on the null cone, the bracket of the field with its adjoint at spacelike $\xi$ is
\[
-\frac{I_{4}^{\,d}}{4\pi^{2}}\,\bigl(w_{1} + \eta\,(-1)^{d}\,w_{2}\bigr)\,(-2)^{d}\,d!\;\frac{H_{P}(\xi)}{Q(\xi)^{d+1}} ,
\]
and the field is local (the bracket vanishes at every spacelike $\xi$) if and only if $w_{1} + \eta\,(-1)^{d}\,w_{2} = 0$. Hence, at every degree: (a) if $w_{1}$ and $w_{2}$ have the same sign, the field is local exactly when $w_{2} = w_{1}$ and $\eta = -(-1)^{d}$, the anticommutator at odd $d$ and the commutator at even $d$; (b) this holds for $w_{1} = w_{2} = -1$ as for $w_{1} = w_{2} = 1$, so locality does not fix the common sign of the form; (c) for $w_{2} = 0$, a field with the particle part alone, the field is local for neither bracket; (d) for $w_{2} = -w_{1}$ it is local exactly when $\eta = (-1)^{d}$. For sums of degree $d = 2s$ this is $\eta = -(-1)^{2s}$ in case (a): the anticommutator at helicity $\tfrac32$ and the commutator at helicities $2$ and $3$, as at $\tfrac12$ and at $0$ and $1$ in the stored theorem.
\item[(iii)] \emph{(The soft source at rank three; proved, given the pole form (P$_{3}$) and the requirement that the coupling be unchanged by the rotors fixing $k$, the rank-three form of the condition of clause (ii) of the stored source theorem.)} Let bodies of momenta $p_{n}$ enter ($s_{n} = 1$) and leave ($s_{n} = -1$) a reaction, as in clause (iii) of Theorem \claimref{synthesis.source-of-the-gravitational-field-what-the-helicity-two-mode-fixes-and-four-models}, let $k$ be a nonzero null vector with unit spacelike $m_{1}, m_{2}$ orthogonal to $k$ and to each other, and put $\zeta_{n} = p_{n} \cdot m_{1} + I_{4}\,p_{n} \cdot m_{2}$. Hypothesis (P$_{3}$): the source of a mode of helicity three at a soft null momentum $k$ is of pole form, the symmetric trilinear form $\sum_{n} s_{n}\kappa_{n}\,(a \cdot p_{n})(b \cdot p_{n})(c \cdot p_{n})/(p_{n} \cdot k)$ with a number $\kappa_{n}$ for each body, so that its coupling to the mode is the soft factor $S = \sum_{n} s_{n}\kappa_{n}\,\zeta_{n}^{3}/(p_{n} \cdot k)$. The rotor $R_{v} = 1 + \tfrac12 kv$, $v \cdot k = 0$, of clause (i) of that theorem carries $m_{i}$ to $m_{i} + (v \cdot m_{i})\,k$, hence $\zeta_{n}$ to $\zeta_{n} + \gamma\,p_{n} \cdot k$ with $\gamma = v \cdot m_{1} + I_{4}\,v \cdot m_{2}$ any number of $\mathrm{span}\{1, I_{4}\}$, and
\[
S \;\mapsto\; S + 3\gamma\sum_{n} s_{n}\kappa_{n}\,\zeta_{n}^{2} + 3\gamma^{2}\sum_{n} s_{n}\kappa_{n}\,\zeta_{n}\,(p_{n} \cdot k) + \gamma^{3}\sum_{n} s_{n}\kappa_{n}\,(p_{n} \cdot k)^{2} .
\]
The requirement, called (Inv$_{3}$), is that $S$ be unchanged by every $R_{v}$ at every nonzero null $k$; at rank two the stored theorem obtains the corresponding condition in its clause (ii), from the mode being the line of the curvature and not a map, and at rank three nothing stored supplies it, so it is a hypothesis here. $S$ is unchanged by every $R_{v}$ at every nonzero null $k$ if and only if $\sum_{n} s_{n}\kappa_{n}\,P_{p_{n}} = c\,\id$ for a number $c$, where $P_{p}(a) = (a \cdot p)\,p$. For a reaction $A + B \to A + B$ of two kinds of body with $p_{1} + p_{2} = p_{3} + p_{4}$, $p_{1} \neq p_{3}$, this forces $c = 0$ and $\kappa_{A}\,(p_{1} + p_{3}) = \kappa_{B}\,(p_{2} + p_{4})$, so $\kappa_{A} = \kappa_{B} = 0$ whenever $p_{1} + p_{3}$ and $p_{2} + p_{4}$ are not parallel (every configuration except backward scattering in the frame of the centre of momentum). For comparison, the same reaction leaves the couplings free at rank one (the charges cancel identically) and leaves one common coupling, which may be nonzero, at rank two (the stored clause (iii)).
\item[(iv)] \emph{(The sign of the form is the sign of the exchange; proved.)} For $\sigma = \pm 1$ let $a = \sigma\,\partial/\partial z$ and $a^{*} = z$ act on polynomials in $z$ with coefficients in $\mathrm{span}\{1, I_{4}\}$. Then $[a, a^{*}] = \sigma$, $a^{*}$ is the adjoint of $a$ for the form $\ip{z^{n}}{z^{n'}}_{\sigma} = \sigma^{n}\,n!\,\delta_{nn'}$ (the form of Proposition \claimref{field-theory.fock-space-maxwell-modes}(1) at $\sigma = 1$), and $[\sigma\omega\,a^{*}a, a^{*}] = \omega\,a^{*}$ for both signs. For real $\omega > 0$, $g$ and $\tau$, the generator $H = \sigma\omega\,a^{*}a + g\tau\,(a + a^{*})$ is self-adjoint for the form and
\[
H = \sigma\omega\,b^{*}b - \sigma\,\frac{g^{2}\tau^{2}}{\omega}, \qquad b = a + \sigma\frac{g\tau}{\omega}, \quad [b, b^{*}] = \sigma .
\]
With two sources, $\tau = \tau_{1} + \tau_{2}$, the part of the constant bilinear in the two is $-2\sigma g^{2}\tau_{1}\tau_{2}/\omega$: the exchange through the pair has the sign of the form. A negative constant, the value of the generator lowered when the two sources have the same sign, is read as attraction, and the positive residue of the stored first-order interaction is read as the same attraction; that matching of the two signs is the usual convention, used here and not derived. So the positive residue of clause (iv) of Theorem \claimref{synthesis.first-order-gravitational-field-has-two-free-directions-at-null-momentum-and-four-constraints}, a statement about the bilinear of two classical conserved sources, agrees in sign with an exchange through a pair on the two free directions exactly when $\sigma = 1$, for a generator of this self-adjoint form with a real coupling; with $\sigma = -1$ the same sign needs $g^{2} < 0$, a coupling term that is not self-adjoint for the form.
\end{enumerate}
\emph{Reading (argued).} \emph{What existence and locality select.} The oscillator model of the conformal storey holds a positive-energy module at every helicity $s$, with energies $|s| + 1 + n$ and multiplicity $(n+1)(n+2|s|+1)$ (Proposition \claimref{field-theory.twistor-attachment}): $(n+1)(n+4)$ at $|s| = \tfrac32$ and $(n+1)(n+7)$ at $|s| = 3$, as $(n+1)(n+3)$ for the photon and $(n+1)(n+5)$ at $|s| = 2$. By (ii) locality fixes the bracket at every degree, given that the two parts carry the same sign. Neither statement refers to a helicity. So the existence of the storey's module together with locality does not single out helicity two, and does not say that a module carries states: the two steps apply at helicity $\tfrac32$ and at helicity $3$ on the same terms as at helicity $2$. The store holds no field at those helicities, and no stored result excludes one; the stored clause of Weinberg and Witten (Fact \claimref{field-theory.imported-standard-field-theory}) concerns charges under a conserved covariant current. \emph{What selects helicity two.} First, the stored gauge field: the two directions that the first-order equations of the gravitational gauge field leave free at a null momentum have helicity two (clauses (i) and (vi) of the first-order theorem), as the free part of the Maxwell field has helicity one. This is a selection by the classical field; that its free part carries states is Premise \claimref{synthesis.premise-canonical-pair-on-the-two-null-directions}, or any hypothesis that implies it. Second, a source: under the pole forms, with the coupling unchanged by the rotors that fix the momentum, a mode of helicity three has no coupling at soft momentum, a mode of helicity two has one, and a mode of helicity one has the conserved charges, by (iii) and the stored clause. This selects among modes that matter emits at soft momentum; it does not exclude a free field of helicity three that nothing emits. Helicity $\tfrac32$ is not treated: its soft factor would relate bodies of different statistics, and the store holds no source of that kind. \emph{The sign of the form.} By (ii)(b) locality does not give it. Clause (iv) of the first-order theorem gives it only through a self-adjoint generator that couples the pair to the sources, by (iv) here; such a generator is part of hypothesis (U) of the stored source theorem, which that theorem calls strictly more than the premise. The other place a positive form can come from is the storey's module itself, whose form is positive in the oscillator model; using it assumes that the field's quanta are that module's vectors. \emph{For a derivation of the premise.} A derivation of the canonical pair on the two free directions from the storey's modules and locality therefore needs a hypothesis that the free part of the gravitational gauge field is a free field of the two-part form with states of one sign on both parts. Given that hypothesis the bracket is the commutator by (ii) and both helicities are present with equal weight by (ii)(c); the hypothesis itself posits for this field what Proposition \claimref{field-theory.fock-space-maxwell-modes}(1) posits for the photon, whose pair on polynomials is by its own statement not constructed from the palatial algebra. \emph{Limits.} The two-part form, with one sum on both parts and a bracket that is a number, is assumed throughout (ii); a field whose bracket is not a number is not treated. Locality is asked of the field itself. (P$_{3}$) is a hypothesis, as the pole form (P) of the stored theorem is, and so is (Inv$_{3}$). Clause (iv) is one mode with constant sources, and its comparison with the stored residue uses the convention that a negative constant in the generator is attraction.

\emph{Prior art.} The free-field argument at every spin is Pauli's (the stored Fact's clause (ii)). That massless particles of helicity three and above have no coupling at soft momentum is in \cite{Weinberg1964} (from memory of the body of the paper). The stored statement of \cite{WeinbergWitten1980} is quoted as stored.

## technical
The stored statistics theorem shows, for sums of degree $0$, $1$ and $2$, that a free field with a positive norm is local exactly with the bracket sign $-(-1)^{2s}$. Its one computed step is that $P(\nabla)(1/Q)$ does not vanish at spacelike separation. Here that step is proved for every degree: writing $P = H_{P} + Q\,P'$ with $H_{P}$ harmonic, $P(\nabla)(1/Q) = (-2)^{d}\,d!\,H_{P}/Q^{d+1}$, and $H_{P}$ is zero only if $P$ vanishes on the null cone. So, given the imported two-point function, the bracket of a free field of the two-part form with weights $w_{1}$, $w_{2}$ on its two parts is a nonzero multiple of $w_{1} + \eta(-1)^{d}w_{2}$ at every degree. With the same sign on both parts the field is local exactly for equal weights and the bracket $-(-1)^{d}$: the anticommutator at helicity $\tfrac32$, the commutator at helicities $2$ and $3$. The common sign of the two weights drops out, so locality does not say that the form is positive; and a field with one part alone is never local.

The soft-momentum argument of the stored source theorem is run at rank three. Two hypotheses are named: the source has the pole form, and its coupling to the mode is unchanged by the rotors that fix the null momentum (at rank two the stored theorem derives that condition; at rank three it is assumed). Under those rotors the soft factor of a pole-form source changes by three sums, and all vanish at every null momentum only if $\sum s_{n}\kappa_{n}P_{p_{n}}$ is a multiple of the identity; for a reaction of two kinds of body this forces both couplings to vanish, where rank two leaves one common coupling and rank one leaves the charges free.

For a pair with $[a, a^{*}] = \sigma$ and the form $\sigma^{n}n!$, the generator $\sigma\omega a^{*}a + g\tau(a + a^{*})$ equals $\sigma\omega b^{*}b - \sigma g^{2}\tau^{2}/\omega$: the exchange between two sources through the pair has the sign of the form. With the usual convention that a negative constant is attraction (used, not derived), the positive residue of the stored first-order interaction therefore fixes the sign of the form only through a self-adjoint generator that couples the pair to its sources.

Reading (argued): the storey's module exists at every helicity by the stored multiplicity formula, and locality fixes the bracket at every degree, so the two together single out no helicity and give no module states. What selects helicity two is the stored gauge field, whose free part has that helicity, and, for modes that matter emits at soft momentum, the pole-form source with a coupling unchanged by the rotors that fix the momentum. A derivation of Premise (TT) from the storey and locality needs the hypothesis that the free part of the gravitational gauge field is a free field of the two-part form with states of one sign; given it, the commutator and the presence of both helicities follow.

Ledger: transport-absent. The argument is Pauli's and Weinberg's in the series' variables.

## lay
The series holds a rule that ties the spin of a free particle to whether its quanta exclude one another, proved for spins $0$, $\tfrac12$ and $1$ from one requirement: measurements too far apart for light to connect must not disturb each other. Here the rule's key step is proved for polarisation sums of every degree; a particle of spin $s$ has a sum of degree $2s$ in every case the series holds (spins $0$, $\tfrac12$, $1$ and the spin-two wave of gravity).

That has a cost for an argument one might hope to make about gravity. The series' algebra holds a slot for a massless particle of every spin, and the rule's key step works at every degree. So the two facts together cannot explain why there should be quanta of spin two, the quanta of gravitational waves, and none of spin three: they say the same about both. What picks out spin two is that the series has a gravitational field whose waves have that spin, and that, if matter's coupling to a slow wave has the standard pole form, a spin-three wave cannot be emitted in a collision of two kinds of body, where a spin-two wave can.

Two smaller points are settled on the way. The requirement of no disturbance at a distance does not say that probabilities are positive: it is equally satisfied if all of them are negative. And the fact that gravity attracts fixes that sign only once one assumes that the wave quanta and matter evolve by one common law.

## one-liner
For every degree $d$, $P(\nabla)(1/Q) = (-2)^{d}d!\,H_{P}/Q^{d+1}$ with $H_{P}$ the harmonic part of $P$, so, given the imported two-point function, a free field of the two-part form with weights $w_{1}, w_{2}$ is local exactly when $w_{1} + \eta(-1)^{d}w_{2} = 0$ at every helicity (never with one part alone, and for either common sign of the form); given a pole-form source whose coupling is unchanged by the rotors that fix the null momentum, a mode of helicity three has no soft coupling in a reaction of two kinds of body where helicity two keeps one; and the exchange through a pair has the sign of its form: existence of the storey's module and locality single out no helicity and give no states.
