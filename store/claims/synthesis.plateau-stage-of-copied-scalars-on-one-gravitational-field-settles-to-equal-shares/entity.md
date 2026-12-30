---
id: synthesis.plateau-stage-of-copied-scalars-on-one-gravitational-field-settles-to-equal-shares
kind: claim
version: 1
title: 'A plateau stage of copied scalars on one gravitational field settles to equal shares'
status: proved
region: synthesis
subject: dark-matter
tags: [mirror-sector, no-go, confronted-with-data]
proposed_by:
  kind: ai
  session: 2026-12-22-copied-doublets
ai_involved: 'yes'
credit:
- name: Leon Butler
  role: direction
- name: Claude Opus 5.6
  role: proposal, proof and drafting
  source: run 2026-12-22-copied-doublets
review: draft
about:
- obj.synthesis.gtg-flat-spacetime-gauge-fields
derivations:
- name: main
  uses:
  - dark-matter.mirror-tower-copy-one@12
  - synthesis.decay-through-the-shared-metric-heats-a-mirror-copy-equally-and-the-stage-dilutes-earlier-deposits@1
  - synthesis.imported-planck-2018-lcdm-parameters@3
  proof: proof-main.tex
checked_by:
- kind: proof
  derivation: main
- kind: check
  ref: check.py::check_equal_fields_are_the_only_minimum_at_fixed_radius
- kind: check
  ref: check.py::check_mass_across_the_ray_of_one_tower_alone
- kind: check
  ref: check.py::check_mass_across_the_ray_of_equal_fields
- kind: check
  ref: check.py::check_growth_rate_and_the_free_number_from_the_stored_amplitude
- kind: check
  ref: check.py::check_opposite_sign_of_the_second_coupling
lineage:
  motivated_by:
  - synthesis.decay-through-the-shared-metric-heats-a-mirror-copy-equally-and-the-stage-dilutes-earlier-deposits
  - synthesis.end-of-the-curvature-squared-stage-for-the-stored-content-and-premise-r
extraction:
  maintainer_pass_2026_12_30:
    by: maintainer-2026-12-30
    date: '2026-12-30'
    note: 'Wording only, version kept: a dated paragraph at the technical level; the formal level, the proof and the checks are untouched. Leon Butler''s decision of 30 December 2026: the stored reading of the rung doublets'' curvature couplings is the conformal point (the four-couplings result, version 2), in place of the tree-level value 0. The Reading''s remark that a large curvature coupling is an assumption, because the stored reading of the doublets'' coupling is zero and the four couplings are open data, is to be read with the adopted value 1/6 in place of zero; the remark stands, since 1/6 is well below the size the result needs.'
  open_problem: op.descent-state-and-spectrum
  note: >-
    Filed against the problem as an obstruction. The stored result on the decay through the shared gauge field
    excludes a stage whose source is no tower's field. The way round it is a stage driven by a tower's own
    scalar, a doublet with a large curvature coupling, which would heat its own tower first. This result shows
    that the copy theorem brings the copy of that scalar into the stage. Hypotheses (Sc), (F) and (V) are named
    hypotheses of this result and none is a stored premise; the common ceiling coupling premise is cited by
    reference and no assumes edge is declared. A large curvature coupling is an assumption: the
    stored reading of the doublets' coupling is zero at tree level, and the four couplings that the linear rung
    field allows are open data. Prior art, from memory and not read for this
    entry: a plateau from one scalar with a large curvature coupling is Higgs inflation (F. L. Bezrukov and
    M. Shaposhnikov 2008), its form with the connection varied independently is F. Bauer and D. A. Demir 2008,
    and valleys and ridges in the angular direction for several scalars with curvature couplings are known from
    the literature on multifield models of that type (D. I. Kaiser and co-workers, from 2010). No novelty is
    claimed for the mechanism; what is new in the store is its application to the copied doublets of the mirror
    tower. Floating-point integrations of the homogeneous equations, run while the result was worked out and not
    part of the check, went from angles of 0.0006, 0.06 and 17 degrees to 45 degrees within ten e-folds at
    xi = 10^4. Not done: the quantum corrections to the potential, the decay of the two scalars after the stage
    in detail, the perturbations of the angular direction as a source of structure, and the term of first order
    in the slow-roll parameter that the curvature of field space adds to the mass across a ray.
---

## formal
Units $\hbar = c = \bar{M}_{P} = 1$. Let $(\hb, \Omega)$ be the one gravitational gauge field on flat spacetime that every tower shares (Definition \claimref{obj.synthesis.gtg-flat-spacetime-gauge-fields}; clause (P1a) of Premise \claimref{dark-matter.p1-single-frozen-point}, a stored postulate). Named hypotheses, none of them a stored premise:
\begin{itemize}
\item[(Sc)] \emph{(A tower's scalar and its copy.)} Let $h \ge 0$ be the magnitude of a scalar of this tower and $k \ge 0$ that of its copy in the mirror tower (Theorem \claimref{dark-matter.mirror-tower-copy-one}), both present and homogeneous, coupled to each other only through $(\hb, \Omega)$. They have one quartic coefficient $\lambda > 0$ and one curvature coupling $\xi > 0$; the equality is the common ceiling coupling premise (\claimref{synthesis.common-ceiling-coupling-premise}, a stored postulate) applied to these two parameters. Quadratic terms are neglected at the field values of the stage.
\item[(F)] \emph{(The gravitational term.)} The scalar curvature enters the action density with the factor $F/2$, $F = 1 + \xi(h^{2} + k^{2})$. Write $\sigma = 0$ if $\Omega$ is varied independently of $\hb$, as in the action principle of Gauge Theory Gravity, and $\sigma = 1$ if $\Omega$ is held to its torsion-free value for $\hb$.
\item[(V)] \emph{(Slow roll.)} In the gauge field $\hb' = F^{-1/2}\hb$ the Hubble rate obeys $3H^{2} = U$, with $U$ the potential below.
\end{itemize}
In the gauge field $\hb'$ the curvature term has constant factor $\tfrac12$, the potential and the field-space form are
\[
U = \frac{\lambda(h^{4} + k^{4})}{4F^{2}}, \qquad G = \frac{dh^{2} + dk^{2}}{F} + \frac{3\sigma}{2}\,\frac{dF^{2}}{F^{2}} .
\]
For a unit direction $e$ of $G$ across a straight line of motion let $\mu = (\nabla^{2}U)(e, e)/H^{2}$, the mass squared across the line in units of $H^{2}$, $\nabla$ the derivative compatible with $G$. Put $R^{2} = h^{2} + k^{2}$.
\begin{enumerate}
\item[(i)] \emph{(Equal fields are the only minimum; proved.)} At fixed $R$, $h^{4} + k^{4} = \tfrac12R^{4} + \tfrac12(h^{2} - k^{2})^{2}$, so $U$ is least exactly at $h = k$, where it is half its value for one tower alone.
\item[(ii)] \emph{(One tower alone is unstable; proved.)} The line $k = 0$ is a line of steepest descent of $U$, and on it
\[
\mu = -12\xi\Bigl(1 + \frac{1 + 6\sigma\xi}{F + 6\sigma\xi^{2}h^{2}}\Bigr) < -12\xi .
\]
A small $k$ therefore grows at least as $e^{sN}$ in the number $N$ of e-folds, $s$ the positive root of $s^{2} + 3s = 12\xi$, for as long as $H$ is constant; at $\xi = 10^{4}$, $344 < s < 346$.
\item[(iii)] \emph{(Equal fields are stable; proved.)} The line $h = k$ is a line of steepest descent of $U$, and on it
\[
\mu = \frac{1}{R^{2}}\Bigl(24F + \frac{12}{F + 6\sigma\xi^{2}R^{2}}\Bigr) > 24\xi .
\]
For $\xi > \tfrac{3}{32}$ a small difference $h - k$ oscillates and falls as $e^{-3N/2}$.
\item[(iv)] \emph{(The free number; computed at leading order in $1/(\xi R^{2})$.)} At $N = 54$ and equal fields the stored amplitude $A_{s} = 2.100 \times 10^{-9}$ (\claimref{synthesis.imported-planck-2018-lcdm-parameters}) asks $\xi^{2}/\lambda = N^{2}/(144\pi^{2}A_{s})$, between $9.76 \times 10^{8}$ and $9.78 \times 10^{8}$, for $\sigma = 1$, and $\xi/\lambda = N^{2}/(24\pi^{2}A_{s})$, between $5.86 \times 10^{9}$ and $5.87 \times 10^{9}$, for $\sigma = 0$. The amplitude fixes a free ratio; it is not predicted.
\item[(v)] \emph{(The opposite sign for the copy; proved.)} If instead $F = 1 + \xi(h^{2} - k^{2})$, then on the line $k = 0$
\[
\mu = \frac{12\xi^{2}\bigl(h^{2} + 6\sigma(1 + \xi h^{2})\bigr)}{1 + \xi h^{2} + 6\sigma\xi^{2}h^{2}} > 0 ,
\]
and an empty copy stays empty during the stage.
\end{enumerate}
\emph{Reading (argued).} A stage driven by a doublet of this tower does not keep the mirror cold. With $\xi$ of order one or more the copy joins it within the first few e-folds, from vacuum fluctuations alone if from nothing else, and the stage ends with $h = k$. Each scalar then decays in its own tower. If the two decays are equal, as the copy with common couplings has it, and nothing later heats one tower alone, the towers hold equal energy, and $\Delta\Neff = 7.447$ against the cap $0.3$ (clause (ii) of Theorem \claimref{synthesis.decay-through-the-shared-metric-heats-a-mirror-copy-equally-and-the-stage-dilutes-earlier-deposits}). That theorem covers a source that is no tower's field; this one covers a source that is a tower's scalar with its copy. Three limits. For $\xi$ well below one the growth in (ii) is too slow to settle the split in the length of the stage, and the result says nothing. A curvature coupling of the size in (iv) is put in from outside: the stored reading of the doublets' coupling is $\xi = 0$ at tree level (\claimref{synthesis.no-single-curvature-coupling-serves-the-sakharov-zero-and-the-kasner-tilt}), the linear rung field allows four such couplings and the store fixes none of them (\claimref{synthesis.curvature-couplings-of-the-linear-rung-field-and-the-normal-pair-mixed-with-the-first-order-field}); (Sc) keeps one scalar with one coupling, and the case of several directions within a tower is not treated. And (v) is not an exit by itself: it gives the copy a parameter different from this tower's, against (Sc), and holds during the stage only; after it, when $F$ is near one and the Hubble rate falls, the same coupling can drive the copy (not computed). The reversed signature of the mirror tower does not supply such a sign: in both stored readings of the shared connection a scalar with a given mass and curvature coupling obeys the same equation in the two towers (\claimref{synthesis.mirror-stress-sources-the-shared-connection-with-this-towers-sign-in-both-readings}, clause (v)). The opposite sign would have to be put in. Transport-absent as a mechanism; the copy that makes it an obstruction is the series' own.

## technical
The stored results leave one apparent way to have a slow stage before the radiation field without heating the mirror: let the stage be driven by a scalar that belongs to this tower, a doublet with a large coupling to the scalar curvature, so that its decay feeds this tower only. The copy theorem spoils this. The mirror has the same doublet with the same couplings, and the two feel each other through the one gravitational gauge field, because the factor in front of the curvature contains both. After the gauge field is rescaled to remove that factor, the potential at a fixed total size of the two fields is lowest when they are equal. The state in which only this tower's scalar is large is a ridge: the mass squared across it is below $-12\xi H^{2}$, so any small mirror field grows by a factor $e$ every $1/344$ of an e-fold at $\xi = 10^{4}$. The state of equal fields is a valley with mass squared above $24\xi H^{2}$. The closed forms hold whether the rotation gauge field is varied independently, as Gauge Theory Gravity does, or tied to the displacement gauge field. The stage therefore ends with both scalars equally excited, and with equal decays the towers are equally hot, which the record excludes by a factor of about twenty-five. A coupling of the opposite sign for the copy would hold the copy empty during the stage, but it breaks the equality of the copied parameters, the reversed signature of the mirror tower does not produce it, and it is not shown to survive the end of the stage. The large coupling is an assumption brought in from outside, and the amplitude of the fluctuations only fixes it.

(30 December 2026.) By Leon Butler's decision of 30 December 2026 the stored reading of the rung doublets' curvature couplings is the conformal point, the coupling to the Hermitian norm equal to $\tfrac16$ and the three other invariant couplings zero (\claimref{synthesis.curvature-couplings-of-the-linear-rung-field-and-the-normal-pair-mixed-with-the-first-order-field}, clause (vii) and its paragraph on the stored reading; a reading adopted by decision, not a derivation). The Reading's sentence that the stored reading of the doublets' coupling is zero at tree level and that the store fixes none of the four couplings describes the store before that date. Its point is unchanged: the adopted value $\tfrac16$ is well below one, so a curvature coupling of the size this result needs is still put in from outside.

## lay
The series holds that our world has a twin with the same particles, which touches us only through gravity and which must be cold, or its heat would show in the afterglow of the early universe. One idea for the pattern in that afterglow is a short burst of fast expansion before the hot phase, powered by a field like the Higgs field. If the field is ours, one might hope that its energy ends up in our world only and leaves the twin cold. This result shows that the hope fails. The twin has its own copy of the field, and gravity ties the two together in such a way that having only ours switched on is like a pencil balanced on its tip: the slightest nudge switches the twin's on too, until both are equal. Both worlds then come out equally hot, and that is not what is seen. The mathematics is standard; what is particular to the series is that the twin is an exact copy.

## one-liner
If a tower's scalar with quartic $\lambda$ and curvature coupling $\xi$ drives a plateau stage and its mirror copy with equal parameters shares the one gravitational gauge field (hypotheses (Sc), (F), (V)), the state with an empty mirror scalar has mass squared below $-12\xi H^{2}$ and the state of equal scalars above $24\xi H^{2}$: for $\xi$ of order one or more the stage ends with equal shares, and with equal decays the mirror is as hot as this tower, against the stored cap.
