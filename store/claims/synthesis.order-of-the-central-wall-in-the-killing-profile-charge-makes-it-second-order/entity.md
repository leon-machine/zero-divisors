---
id: synthesis.order-of-the-central-wall-in-the-killing-profile-charge-makes-it-second-order
kind: claim
version: 1
title: 'Order of the central wall counted in the background radius: two at a charged centre'
status: proved
region: synthesis
subject: walls
tags: [tameness, degenerate-algebras, no-go, forcing-and-uniqueness]
proposed_by:
  kind: ai
  session: 2026-12-04-top-problems
ai_involved: 'yes'
credit:
- name: Leon Butler
  role: direction
- name: Claude Fable 5.2
  role: proposal, proof and drafting
  source: run 2026-12-04-top-problems
review: draft
about:
- obj.synthesis.gtg-flat-spacetime-gauge-fields
derivations:
- name: main
  uses:
  - sheaf.gauge-field-cometric@4
  - sheaf.invariant-form-t3@2
  - synthesis.tameness-splits-regularity-and-order@4
  - synthesis.completion-recovers-the-real-clifford-algebras@2
  proof: proof-main.tex
checked_by:
- kind: proof
  derivation: main
- kind: check
  ref: check.py::check_cometric_of_the_null_gauge_field
- kind: check
  ref: check.py::check_killing_time_covector_diagonalises
- kind: check
  ref: check.py::check_three_cases_of_the_order_table
- kind: check
  ref: check.py::check_charged_centre_is_second_order_in_the_killing_profile
- kind: check
  ref: check.py::check_first_order_at_a_charged_centre_changes_the_type_of_the_wall
- kind: check
  ref: check.py::check_reparametrisation_instance
- kind: check
  ref: check.py::check_counted_in_the_dying_entry_the_same_module_is_first_order
- kind: check
  ref: check.py::check_no_unit_lapse_time_near_a_charged_centre
- kind: check
  ref: check.py::check_exceptional_weights_are_off_the_kasner_variety
lineage:
  motivated_by:
  - sheaf.tameness
  - sheaf.schwarzschild-degeneration-boundary-tame
  - sheaf.weights-are-forced-are-kasner-exponents
extraction:
  note: >-
    Filed as a test of Definition sheaf.tameness on the degenerations nearest to the one for which the store
    proves it (the Schwarzschild centre): the centres of the static spherical fields with charge and with a
    cosmological constant. The protocol is the stored one of sheaf.weights-are-forced-are-kasner-exponents
    (diagonal rescalings of the static coordinate coframe by powers of the background radial coordinate, the
    Killing-time covector named as the dying direction), run in the null (Kerr-Schild) gauge because the
    Painleve-Gullstrand gauge of the stored Schwarzschild theorem does not exist near a charged centre (clause
    (v)). Kill conditions registered before computing: (K1) at nonzero charge the unweighted Killing-time entry
    vanishes at first order with a finite nonzero radial entry; it did not fire, the order is exactly two.
    (K2) the weights that restore first order give the Schwarzschild type, quotient (1,2) and far side (2,2);
    it did not fire, they give (0,3) and (0,4). What was weaker than a naive reading, the second point found
    in review: a charged centre is NOT outside tameness. The module with the unbounded generator r^{-1/2} dt_S
    is boundary-tame counted in r (clause (iii)); and the unweighted module itself, on the frame with the unit
    radial covector, has the Gram diag(-1, x, -1, -1) with x = r^2 / N the dying entry: boundary-tame counted
    in x, of type (0,3) and (0,4) (clause (iv')). What fails is tameness with the background radius as the
    counting function. Clause (iv) is a statement about frames whose angular generators are a pure power of
    the collar coordinate, and about nothing wider. The order of a boundary degeneration is relative to the
    function in which it is counted, and the store counts in r at the Schwarzschild centre; which function
    counts is a convention the store has to fix (decision (2)). What the result does NOT settle: whether any stored consumer of tameness holds at a charged centre
    in the module of clause (iii) (none is applied there in the store: no stored result uses a tameness
    dependant at a charged centre, so no stored result loses support); the Kerr ring; time-dependent charged
    fields; the weighted limit of the rotation-gauge field at a charged centre, which is not computed. The row
    n = 1 overlaps any result on the Painleve-Gullstrand family with a cosmological constant filed alongside
    this one: it is kept here because the comparison needs it in the same gauge, and it is not the point of
    this entry. No clause assumes tameness: Definition sheaf.tameness is the definition being tested, cited in
    the text and in lineage, so the result carries no assumes edge; sheaf.schwarzschild-degeneration-boundary-
    tame and sheaf.weights-are-forced-are-kasner-exponents are cited for comparison only and are not premises
    (the second rests on tameness, this result does not). The doubling result filed alongside
    (synthesis.boundary-tame-degenerations-double-to-tame-walls-and-the-painleve-gullstrand-class) is cited in
    clauses (ii), (iii) and (iv') for the words boundary-tame and tame on the double; it is not a premise, and
    the far-side signatures stated here are those of the rational continuation, computed directly. The
    parameter q enters only through H; no electromagnetic field appears in the entity. Literature, prior art and not premises, all from
    memory and not looked up: that the derived metric with f = 1 - 2M/r + Q^2/r^2 - Lambda r^2/3 is the static
    field of a charged mass with a cosmological constant (Reissner 1916, Nordstrom 1918, Kottler 1918), and
    that its centre is a timelike singularity that repels neutral free fall. Neither is used: the theorem is
    about the gauge field defined by H. Decisions for the maintainer: (1) whether the weight profile of clause
    (iii), with its unbounded generator, is admitted as a weighted module of the series or the charged centre
    is recorded as outside the class of walls the series treats; (2), the main one: which function counts the order of a boundary degeneration (the background radius,
    the dying entry itself, or any function in which some frame of the module has a smooth Gram), and
    whether the stored Schwarzschild theorem and the forcing theorem are to say that their first order is
    counted in the background radial coordinate; with the first rule a charged centre is of order two, with
    the other two it is boundary-tame of type (0,3) and (0,4); (3)
    whether an open-problem record for the charged centre is wanted (none exists). Ledger: transport-absent;
    the statement is about a symmetric form on a module of covectors.
---

## formal
Let $M$, $\Lambda$ be real and $q \geq 0$ (the square of the charge), and put
\[
F(r) = 2Mr - q + \tfrac{\Lambda}{3}r^{4}, \qquad N(r) = r^{2} - F(r) = q - 2Mr + r^{2} - \tfrac{\Lambda}{3}r^{4} .
\]
On flat spacetime, with $e_{t}$ and the unit radial vector $e_{r}$ of the background ($e_{t}^{2} = 1$, $e_{r}^{2} = -1$) and the null vector $k = e_{t} - e_{r}$, take the gauge field (Definition \claimref{obj.synthesis.gtg-flat-spacetime-gauge-fields})
\[
\hb(a) = a + H\,(a \cdot k)\,k, \qquad 2H = F/r^{2},
\]
defined at every $r > 0$, and its derived cometric $G(a,b) = \hb^{T}(a) \cdot \hb^{T}(b)$ on covectors, read as background vectors through the reciprocal frame as in Theorem \claimref{sheaf.schwarzschild-degeneration-boundary-tame}. Write $f = 1 - 2H = N/r^{2}$, $\mu_{1}, \mu_{2}$ for the unit angular covectors, and $E$ for the centre $r = 0$ blown up, with defining function the background radial coordinate $r$, as in that theorem. (A labelled reading, not used: in components the derived metric is $f\,d t_{\mathrm S}^{2} - f^{-1}dr^{2} - r^{2}(d\theta^{2} + \sin^{2}\theta\,d\varphi^{2})$, the static field of mass $M$, charge of square $q$ and cosmological constant $\Lambda$.) Let $n \in \{0, 1, 2\}$ be the order of vanishing of $N$ at $r = 0$: $n = 0$ if $q \neq 0$ (a charged centre), $n = 1$ if $q = 0 \neq M$ (a neutral massive centre), $n = 2$ if $q = 0 = M$ (an empty centre); and $N = r^{n}N_{n}$ with $N_{0}(0) = q$, $N_{1}(0) = -2M$, $N_{2}(0) = 1$.
\begin{enumerate}
\item[(i)] \emph{(The cometric.)} $\hb$ is symmetric and $G(a,b) = a \cdot b + 2H\,(a \cdot k)(b \cdot k)$. On $(dt, dr)$ its Gram is $\begin{psmallmatrix} 1 + 2H & -2H \\ -2H & -1 + 2H \end{psmallmatrix}$, of determinant $-1$: on $(dt, dr, \mu_{1}, \mu_{2})$ the cometric has determinant $-1$ at every $r > 0$, whatever $M$, $q$, $\Lambda$. The Killing-time covector $\dtS := dt - (2H/f)\,dr$, closed, defined where $f \neq 0$, is $G$-orthogonal to $dr$, and on $(dr, \dtS, \mu_{1}, \mu_{2})$ the Gram is $\operatorname{diag}(-f, 1/f, -1, -1)$. For $q = 0 = \Lambda$ this is the cometric of the Painlev\'e-Gullstrand field of Fact \claimref{sheaf.gauge-field-cometric} with the time label shifted by a function of $r$.
\item[(ii)] \emph{(The order of the wall.)} On the rescaled frame $(r^{a_{r}}dr,\ r^{a_{t}}\dtS,\ \mu_{1},\ \mu_{2})$ the Gram is
\[
\operatorname{diag}\bigl(-r^{2a_{r} - 2 + n}N_{n},\ \ r^{2a_{t} + 2 - n}/N_{n},\ \ -1,\ \ -1\bigr).
\]
The radial entry has a finite nonzero limit at $E$ if and only if $a_{r} = 1 - \tfrac{n}{2}$. With that radial weight and the Killing-time covector unweighted ($a_{t} = 0$, the profile of Theorem \claimref{sheaf.weights-are-forced-are-kasner-exponents}(1)) the Gram is $\operatorname{diag}(-N_{n}, r^{2-n}/N_{n}, -1, -1)$, smooth in $r$ on a two-sided neighbourhood of $r = 0$, with determinant $-r^{2-n}$: the Killing-time entry vanishes at $E$ to order exactly $2 - n$. Hence:
\begin{itemize}
\item[(a)] \emph{neutral massive centre, $n = 1$:} the determinant is $-r$ for every $M \neq 0$ and every $\Lambda$, and the degeneration is boundary-tame, and tame on the double (its rational continuation to $r < 0$ is a tame corank-one degeneration, Definition \claimref{sheaf.tameness}; the words are those of Theorem \claimref{synthesis.boundary-tame-degenerations-double-to-tame-walls-and-the-painleve-gullstrand-class}), with radical spanned by $\dtS$. For $M > 0$ the complement $\langle r^{1/2}dr, \mu_{1}, \mu_{2}\rangle$ carries $\operatorname{diag}(2M, -1, -1)$ at $E$, of signature $(1,2)$, and the far side $r < 0$ has signature $(2,2)$; for $M < 0$ they are $(0,3)$ and $(0,4)$.
\item[(b)] \emph{charged centre, $n = 0$:} the Gram is $\operatorname{diag}(-N, r^{2}/N, -1, -1)$, of determinant $-r^{2}$. (T1) and (T2) hold, with radical spanned by $\dtS$, and (T3) fails for the defining function $r$: the transversality datum of Lemma \claimref{sheaf.invariant-form-t3} is $\delta(\dtS \otimes \dtS) = d(r^{2}/N)|_{E} = 0$. The signature is $(1,3)$ on both sides of $r = 0$ in this continuation. The order two is an order in $r$; clause (iv') counts the same entry in another function.
\item[(c)] \emph{empty centre, $n = 2$:} the Gram is $\operatorname{diag}(-N_{2}, 1/N_{2}, -1, -1)$, nondegenerate at $E$; there is no wall.
\end{itemize}
\item[(iii)] \emph{(First order in $r$ at a charged centre: the weight $-\tfrac12$, and another type.)} Let $q \neq 0$ and $a_{r} = 1$. The Killing-time entry $r^{2a_{t} + 2}/N$ vanishes to first order in $r$ if and only if $a_{t} = -\tfrac12$, and has a finite nonzero limit if and only if $a_{t} = -1$. For $a_{t} = -\tfrac12$ the Gram is $\operatorname{diag}(-N, r/N, -1, -1)$, of determinant $-r$: on the module spanned by $(r\,dr,\ r^{-1/2}\dtS,\ \mu_{1},\ \mu_{2})$, whose second generator is unbounded at $E$ as a covector, the degeneration is boundary-tame, and tame on the double. Its dying entry is positive on the physical side: the complement carries $\operatorname{diag}(-q, -1, -1)$, of signature $(0,3)$, and the far side has signature $(0,4)$, against $(1,2)$ and $(2,2)$ at a neutral centre of positive mass.
\item[(iv)] \emph{(No collar coordinate with pure-power angular weights repairs the unweighted profile when $Mq \neq 0$.)} Let $Mq \neq 0$. There are no continuous increasing change of collar coordinate $r = r(x)$, $r(0) = 0$, and angular weight $c$ such that, on a frame containing $\dtS$, $x^{c}d\theta$ and $x^{c}\sin\theta\,d\varphi$, the Gram is smooth in $x$ up to $x = 0$ with nonzero angular entries there and a Killing-time entry vanishing to first order in $x$. For $M = 0 \neq q$ there are: with $x = r^{2}$ the Gram on $(dx, \dtS, x^{1/2}d\theta, x^{1/2}\sin\theta\,d\varphi)$ is $\operatorname{diag}(-4P, x/P, -1, -1)$, $P = q + x - \tfrac{\Lambda}{3}x^{2}$, of determinant $-4x$. The restriction to angular generators $x^{c}d\theta$ with $c$ constant is essential: clause (iv').
\item[(iv')] \emph{(Counted in the dying entry, the unweighted module is first order.)} Let $q \neq 0$, any $M$ and $\Lambda$, and put $x := r^{2}/N(r) = G(\dtS, \dtS)$, an increasing function of $r$ near $r = 0$ ($dx/dr = r\,(2q - 2Mr + \tfrac{2\Lambda}{3}r^{4})/N^{2}$). On the frame $(r\,dr/\sqrt{N},\ \dtS,\ \mu_{1},\ \mu_{2})$, the unit radial covector, the Killing-time covector unweighted and the unit angular covectors, the Gram is
\[
\operatorname{diag}(-1,\ x,\ -1,\ -1), \qquad \text{of determinant } -x,
\]
smooth and of first order in $x$. The transition from the frame $(r\,dr, \dtS, \mu_{1}, \mu_{2})$ of (ii)(b) is $\operatorname{diag}(N^{-1/2}, 1, 1, 1)$, smooth and invertible in $r$ near $r = 0$, so this is a frame of the same module; and $y = r/\sqrt{N}$ is a smooth coordinate equivalent to $r$, with $x = y^{2}$. So in the reading in which the stored Schwarzschild centre is tame (coefficients smooth in $u = \sqrt{r}$, Gram smooth and of first order in $r = u^{2}$), with $y$ for $u$ and $x$ for $r$, the charged centre in the unweighted Killing profile is boundary-tame, and tame on the double (Setting (B), hypothesis (X) and boundary-tameness of Theorem \claimref{synthesis.boundary-tame-degenerations-double-to-tame-walls-and-the-painleve-gullstrand-class} hold with $s = x$), with radical $\dtS$, quotient signature $(0,3)$ and far side $(0,4)$. Clause (iv) is not contradicted: here $r\,d\theta = x^{1/2}\sqrt{N}\,d\theta$, a pure power of $x$ times a unit smooth in $x^{1/2}$ and, when $M \neq 0$, not in $x$.
\item[(v)] \emph{(No unit-lapse time near a charged centre.)} For a time label $T = t_{\mathrm S} + \Psi(r)$, $G(dT, dT) = 1/f - f\,\Psi'^{2}$, which equals $1$ if and only if $\Psi'^{2} = 2H/f^{2}$. If $q \neq 0$ then $2H < 0$ on $0 < r < r_{0}$, with $r_{0}$ the least positive zero of $F$ (or $+\infty$), and no such label exists there. The time label of the Painlev\'e-Gullstrand gauge is such a label ($G(dt, dt) = 1$ in the Gram of Theorem \claimref{sheaf.schwarzschild-degeneration-boundary-tame}, with $\beta^{2} = 2H$), so that gauge does not exist near a charged centre.
\item[(vi)] \emph{(The exceptional weights are off the Kasner variety.)} At a charged centre the weights of the nondegenerate limit are $(a_{r}, a_{t}, a_{\theta}) = (1, -1, 1)$. The unit radial covector is $r\,dr/\sqrt{N}$, so the radial proper distance is $s = r^{2}/(2\sqrt{q})\,(1 + O(r))$, and in $s$ the weights are the exponents $(p_{1}, p_{2}, p_{3}) = (-\tfrac12, \tfrac12, \tfrac12)$, with $\sum p_{i} = \tfrac12$ and $\sum p_{i}^{2} = \tfrac34$, against $\sum p_{i} = \sum p_{i}^{2} = 1$ for the exponents $(-\tfrac13, \tfrac23, \tfrac23)$ of a neutral centre; and the variable transverse to the wall is spacelike ($G(dr, dr) = -f < 0$ near $E$), where at a neutral centre of positive mass it is timelike.
\end{enumerate}
All seven clauses are proved; each displayed identity is verified in exact arithmetic from the gauge field at rational sample points.

## technical
Take the static spherical gravitational fields on flat spacetime in the null gauge, $\hb(a) = a + H\,(a \cdot k)\,k$ with $k = e_{t} - e_{r}$ null and $2H = (2Mr - q + \tfrac{\Lambda}{3}r^{4})/r^{2}$; $M$ is the mass, $q$ the parameter that the classical reading calls the square of the charge, $\Lambda$ the cosmological constant. The derived cometric is $a \cdot b + 2H\,(a \cdot k)(b \cdot k)$, of determinant $-1$ on the coordinate coframe at every $r > 0$, and on the frame of $dr$, the Killing-time covector $\dtS$ and the unit angular covectors it is $\operatorname{diag}(-f, 1/f, -1, -1)$ with $f = N/r^{2}$, $N = q - 2Mr + r^{2} - \tfrac{\Lambda}{3}r^{4}$. Run the stored forcing protocol at the centre: rescale $dr$ and $\dtS$ by powers of the background radial coordinate $r$ and ask for a finite limit with the Killing-time entry dying at first order, the order being counted in $r$.

Counted in $r$, everything is decided by the order $n$ of $N$ at $r = 0$, which is $0$ at a charged centre, $1$ at a neutral massive one and $2$ at an empty one. The radial weight is forced to be $1 - n/2$, and with the Killing-time covector unweighted its entry vanishes to order exactly $2 - n$ in $r$, the determinant being $-r^{2-n}$. A neutral massive centre is boundary-tame, and tame on the double, for every $\Lambda$ and either sign of the mass, with the Schwarzschild type (quotient form of signature $(1,2)$, far side $(2,2)$) for positive mass. A charged centre has corank one with radical the Killing-time covector, and its unweighted Killing-time entry is of order two in the background radial coordinate $r$ (determinant $-r^{2}$, signature $(1,3)$ on both sides in $r$). An empty centre does not degenerate. Counted in $r$, the Killing-time entry at a charged centre is of first order for the weight $-\tfrac12$ on the Killing-time covector, an unbounded rescaling.

Counted in $x = r^{2}/N$, the entry itself, the same unweighted module has the Gram $\operatorname{diag}(-1, x, -1, -1)$ on the frame with the unit radial covector: first order, boundary-tame and tame on the double, with quotient signature $(0,3)$ and far side $(0,4)$, where a neutral centre of positive mass has $(1,2)$ and $(2,2)$. Within frames whose angular generators are $x^{c}d\theta$ no coordinate does this when $Mq \neq 0$, because $N$ contains the odd term $-2Mr$; for $M = 0 \neq q$ the coordinate $r^{2}$ does. So the order of the wall is relative to the function in which it is counted, and what the two first-order readings (the weight $-1/2$ counted in $r$, and the unweighted module counted in $x$) have in common is the type of the wall, quotient $(0,3)$ and far side $(0,4)$; in every reading the dying entry is positive on the physical side, that is the dying direction is timelike there. No static time label of unit lapse exists near a charged centre, so the Painlev\'e-Gullstrand gauge of the stored Schwarzschild theorem does not exist there. The weights of the nondegenerate limit are $(1, -1, 1)$, in proper distance the exponents $(-\tfrac12, \tfrac12, \tfrac12)$, which satisfy neither Kasner relation, and the wall is timelike.

## lay
At the centre of a black hole without charge, one direction of the geometry loses its length in the gentlest possible way, at a linear rate. The series calls such a place a tame wall, and many of its results are proved for tame walls. That was established for the simplest black hole only. This result asks what happens at the centre when the field has the form of a charged hole (charge enters here only as a number in the field; no electric field is treated) or sits in a universe with a cosmological constant.

A cosmological constant changes nothing: the centre is still a tame wall, of the same kind. With charge the answer depends on what the rate is measured against. Measured against the radial coordinate the series uses, the rate is quadratic. Measured against the dying length itself it is a tame wall of a different kind: the direction that dies is a time direction where before it was a space direction, and what lies formally beyond the wall has four space directions and no time.

Two further signs that the charged centre is a different object: without a cosmological constant, nothing in free fall with the energy of a body at rest far away can reach it, so the falling observers used to describe the uncharged centre do not exist there; and the rates at which its directions stretch and shrink do not obey the two rules that hold at an uncharged centre.

No result of the series is applied at a charged centre, so nothing already stored is affected. The result shows that the series needs one rule for what the rate of a wall is measured against.

## one-liner
For the static spherical gauge field $\hb(a) = a + H\,(a \cdot k)\,k$, $2H = (2Mr - q + \tfrac{\Lambda}{3}r^{4})/r^{2}$, the unweighted Killing-time entry of the cometric vanishes at the centre to order exactly $2 - n$ in the background radial coordinate $r$, $n$ the order of $N = q - 2Mr + r^{2} - \tfrac{\Lambda}{3}r^{4}$ at $r = 0$: a neutral massive centre is boundary-tame for every $\Lambda$; a charged centre has corank one and its unweighted Killing-time entry is of order two in $r$ (determinant $-r^{2}$, signature $(1,3)$ on both sides in $r$). Counted in $x = r^{2}/N$, the entry itself, the same module has the Gram $\operatorname{diag}(-1, x, -1, -1)$: first order, with quotient signature $(0,3)$ and far side $(0,4)$, where a neutral centre of positive mass has $(1,2)$ and $(2,2)$. Within frames whose angular generators are $x^{c}d\theta$ no coordinate does this when $Mq \neq 0$.
