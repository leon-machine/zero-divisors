---
id: note.synthesis.unit-ball-fit-to-the-primordial-tilt
kind: note
version: 1
title: 'A fit found by search: the primordial tilt and the ratio of the unit 4-ball to the 5-ball'
status: remark
subject: dark-matter
proposed_by:
  kind: ai
  session: 2026-12-22-copied-doublets
ai_involved: 'yes'
credit:
- name: Leon Butler
  role: 'direction; the question whether unit balls could give the tilt, and the decision to keep the fit as an observation'
- name: Claude Opus 5.6
  role: search, tests and drafting
  source: run 2026-12-22-copied-doublets
comments_on:
- dark-matter.unit-ball-rule
- synthesis.imported-planck-2018-lcdm-parameters
extraction:
  open_problem: op.descent-state-and-spectrum
  note: >-
    Recorded at Leon's decision of 22 December 2026 to keep the fit as an observation. It is a numerical
    coincidence found by a search made after the measured value was known. It is not a result, a prediction or a
    mechanism, no entity may rest on it, and the position of the open problem is unchanged: by the rule stated
    there an index match alone carries no evidential weight. A note carries no check; the search is defined in
    the text completely enough to be repeated, and its counts were reproduced by a second program. The two
    limits on oscillations are from arXiv:2606.28310 and arXiv:2610.10530, read on the arXiv and not stored
    references; each is for a sinusoidal modulation, and the staircase was not itself fitted to data. The value
    0.9743 +- 0.0034 is not a stored measurement; it is quoted as in the result cited. Ledger: transport-absent.
---

## formal
\emph{The observation.} With $V_{n}$ the volume of the unit ball in $n$ dimensions, $V_{4} = \pi^{2}/2$ and $V_{5} = 8\pi^{2}/15$, so $V_{4}/V_{5} = 15/16$. If the variance of the primordial curvature perturbation falls by this ratio each time the length falls by the factor $2\pi$, the index is
\[
n_{s} = 1 + \frac{\ln(15/16)}{\ln 2\pi} = 0.96488 ,
\]
against the stored $0.9649 \pm 0.0042$ (\claimref{synthesis.imported-planck-2018-lcdm-parameters}), a difference below $0.01$ standard deviations.

\emph{The search.} The pair was found by search after the measured value was known. The search took $n_{s} = 1 + q\ln(V_{a}/V_{b})/\ln\ell$ over the $56$ ordered pairs of different dimensions $a, b$ from $1$ to $8$, the eight length factors $\ell = 2, e, 3, \pi, 4, 2\pi, 8, 10$, and $q = 1$ or $2$ (the ratio as a variance or as an amplitude): $896$ combinations. Of these $36$ lie within three standard deviations of the measured value and $12$ within one, from six pairs of dimensions. A match somewhere in the list was therefore to be expected. With $15/16$ held fixed every length factor between $5.2$ and $8.0$ is within one standard deviation, so the data do not single out $2\pi$. A second expression found the same way, $1 - \ln(2\pi/5)/(2\pi) = 0.9636$, is also within one.

\emph{What the series does not supply} (searched and argued; none of it a no-go theorem). Three inputs are needed: the dimensions four and five, the ratio acting on the variance, and $2\pi$ as the ratio of successive lengths.
\begin{itemize}
\item[(1)] The unit-ball rule (\claimref{dark-matter.unit-ball-rule}) uses balls in the space dimensions two, three and four and compares mean masses at one length. A ball in five space dimensions belongs to the tower at residue four, which the premise \claimref{dark-matter.single-ideal-at-residues-zero-and-four} takes as empty; that is a premise and not a result. Reading the dimensions as those of spacetime avoids the premise and is a different rule.
\item[(2)] No rational power gives the pair: $(2\pi)^{a/b} = 16/15$ with $a, b$ nonzero integers would make $\pi$ algebraic. A weight or degree that is a rational number cannot be the exponent.
\item[(3)] The length $2\pi\rho$ occurs in the series as the thermal length at distance $\rho$ from a horizon (\claimref{synthesis.local-boost-temperature-is-local-regularity}), and the added plane of each step contains a circle of circumference $2\pi$ times the invariant radius. Neither compounds: carried through several steps the construction returns the same radius, and finished cycles laid end to end are one longer boost, whose scaling symmetry gives $n_{s} = 1$.
\end{itemize}

\emph{What a staircase would show} (conditional, computed). If the variance were flat within a step and fell by $15/16$ at each factor $2\pi$, $\ln$ of the spectrum would be a sawtooth about its power law with jump $\ln(16/15)$, and its harmonics would have amplitudes $\ln(16/15)/(\pi m) = 2.05\%, 1.03\%, 0.68\%$ at frequencies $2\pi m/\ln 2\pi = 3.42m$ in $\ln k$. Published limits on such oscillations are near $2.2\%$ and $3.5\%$ at such frequencies, so the staircase is neither excluded nor seen. A smoother step gives less.

\emph{Exposure.} The match is with the stored Planck value. It lies $2.8$ standard deviations below the higher value $0.9743 \pm 0.0034$ quoted in \claimref{synthesis.end-of-the-curvature-squared-stage-for-the-stored-content-and-premise-r}, which is not a stored measurement.

\emph{What would change its standing.} A derivation, made without the measured index, of the three inputs, which also gives a second number (the amplitude, the running or the size of the oscillation) with nothing further chosen. It ends if the index moves away from $0.965$, or, for the staircase, if the limit on oscillations at frequency $3.42$ falls below $2\%$.

## technical
The volume of the unit ball in four dimensions divided by that in five is exactly $15/16$. If the strength of the primordial fluctuations dropped by that factor for every factor of $2\pi$ in length, the spectral index would be $0.96488$, where the Planck satellite measured $0.9649 \pm 0.0042$. This was found by trying $896$ combinations of dimensions, length factors and readings after the answer was known, and twelve of them fit within one standard deviation, so the match is what a search of this size gives and is not evidence. Attempts to derive it from the series' structures did not succeed: the existing unit-ball rule uses other dimensions and concerns something else, no rational exponent can connect the two numbers, and the places where $2\pi$ appears as a length do not repeat from one step to the next. The fit is kept as an observation because it is exact, simple and testable: a strict staircase of this kind would leave ripples of about two per cent in the spectrum, just under present limits.

## lay
The afterglow of the early universe shows that ripples in the young cosmos were very slightly weaker on small scales than on large ones. The amount has been measured. There is a neat combination of numbers that gives the measured amount: the size of a four-dimensional ball divided by that of a five-dimensional ball, taken once for every step of about six in scale. It is tempting, but it was found by trying nearly nine hundred combinations with the answer already in hand, and when you try that many, a few will fit by luck. Nobody has found a reason why nature would use these numbers, and attempts to find one inside this framework have failed so far. So it is written down as a curiosity, with a full account of how it was found, and nothing else is built on it.

## one-liner
$n_{s} = 1 + \ln(V_{4}/V_{5})/\ln 2\pi = 0.96488$ with $V_{4}/V_{5} = 15/16$ matches the stored $0.9649 \pm 0.0042$; it is one of $12$ of $896$ searched combinations within one standard deviation, has no derivation in the series, and is recorded as a fit and not as evidence.
