---
id: synthesis.rotation-gauge-residue-at-a-charged-centre-and-its-relations-with-the-maxwell-stress
kind: claim
version: 1
title: 'Rotation-gauge residue at a charged centre and its relations with the Maxwell stress'
status: proved
region: synthesis
subject: walls
tags: [limits, curvature-and-field-equations, forcing-and-uniqueness, kasner]
proposed_by:
  kind: ai
  session: 2026-12-09-promising
ai_involved: 'yes'
credit:
- name: Leon Butler
  role: direction
- name: Claude Fable 5.2
  role: proposal, proof and drafting
  source: run 2026-12-09-promising
review: draft
about:
- obj.synthesis.gtg-flat-spacetime-gauge-fields
derivations:
- name: main
  uses:
  - synthesis.order-of-the-central-wall-in-the-killing-profile-charge-makes-it-second-order@1
  - synthesis.imported-maxwell-stress-spacetime-algebra@2
  - singularity.imported-equivalence-einstein-equations@3
  proof: proof-main.tex
checked_by:
- kind: proof
  derivation: main
- kind: check
  ref: check.py::check_static_gauge_has_the_stored_cometric
- kind: check
  ref: check.py::check_maxwell_stress_is_the_source_of_the_charged_field
- kind: check
  ref: check.py::check_rotation_gauge_field_in_the_killing_frame
- kind: check
  ref: check.py::check_weighted_limit_and_the_square_of_the_residue
- kind: check
  ref: check.py::check_curvature_of_power_law_fields_with_a_spacelike_normal
- kind: check
  ref: check.py::check_maxwell_relations_pin_the_exponents
- kind: check
  ref: check.py::check_other_alignments_and_the_timelike_normal_give_no_residue
lineage:
  motivated_by:
  - sheaf.weighted-limit
  - sheaf.weights-are-forced-are-kasner-exponents
  - synthesis.kasner-wall-matter-maxwell-bounces-stiff-moves-residue
extraction:
  open_problem: op.charged-centre
  note: >-
    Filed for the first attack item of op.charged-centre: the weighted limit of the rotation-gauge field at a
    charged centre and its residue relations with the Maxwell stress as source. Kill condition registered
    before computing: the weighted limit does not exist, or the relations with the Maxwell stress leave a
    family of exponents or depend on the mass, the charge or the cosmological constant. It did not fire: the
    limit exists and the relations pin one point. What was already stored and is not claimed: the exponents
    (-1/2, 1/2, 1/2) in proper distance and their sums 1/2 and 3/4 (clause (vi) of the stored result on the
    order of the central wall, where they are read off the weights of the nondegenerate limit and the charge is
    a parameter of the field with no electromagnetic field); the form of the residue at a neutral centre
    (sheaf.weighted-limit); that an aligned Maxwell field at a Kasner wall with a timelike normal reflects the
    weights and supplies no residue (synthesis.kasner-wall-matter-maxwell-bounces-stiff-moves-residue; clause
    (v)(b) here is the same fact found from the residue relations, cited for comparison and not used). What is
    added: the electromagnetic field whose stress is the source of the stored field; the rotation-gauge field
    in the Killing-adapted frame and its limit normalised by the radial proper distance, with the orders of
    the corrections; the relations of the exponents for power-law fields with a spacelike normal, and the
    statement that with a normal-aligned Maxwell stress of positive energy density they have exactly one
    solution. The limit is a statement in the static rotation gauge, whose frame is parallel along the radial
    lines; in the null gauge of the stored result the frame is boosted against it by a rapidity that diverges
    at the centre, and no claim is made there. Units: G = 1 as in clause (f) of the Definition, vacuum
    permittivity one as in the stored Maxwell stress. Literature, prior art and not premises, from memory and
    not looked up: that the static field with f = 1 - 2M/r + Q^2/r^2 solves the Einstein and Maxwell equations
    (Reissner 1916, Nordstrom 1918) and that its centre is approached with these power laws; the Kasner
    relations (Kasner 1921) and the treatment of an electromagnetic field near a Kasner epoch (Belinskii and
    Khalatnikov). The Einstein and Maxwell equations of the field are verified here from the gauge fields, so
    nothing rests on these. The last paragraph of the proof is a remark, argued and not computed, on the scale
    slot of tractor transport along radial null directions; it is no clause of the statement, and the two
    results it cites are not premises. Decisions for the maintainer: (1) whether the scope sentence of the open-problem
    record (the charge is a parameter of the field; no electromagnetic field is treated) is replaced by a
    pointer to this result; (2) whether the stored result on the order of the central wall should say that its
    parameter q is 4 pi times the square of the field strength coefficient. Ledger: transport-absent; the
    result is classical field theory in Gauge Theory Gravity.
---

## formal
Let $M$, $\Lambda$ be real, $q > 0$, $N(r) = q - 2Mr + r^{2} - \tfrac{\Lambda}{3}r^{4}$ and $f = N/r^{2}$, and take the static spherical gravitational field of Theorem \claimref{synthesis.order-of-the-central-wall-in-the-killing-profile-charge-makes-it-second-order} on the collar $0 < r < r_{1}$ of its centre on which $N > 0$, in the \emph{static gauge}: on flat spacetime with labels $(t_{\mathrm S}, r, \theta, \varphi)$ and a constant orthonormal physical frame $\gamma_{0}, \gamma_{1}, \gamma_{2}, \gamma_{3}$ ($Q(\gamma_{0}) = 1$, $Q(\gamma_{j}) = -1$),
\[
\hb^{-1}(e_{t}) = \sqrt{f}\,\gamma_{0}, \qquad \hb^{-1}(e_{r}) = \gamma_{1}/\sqrt{f}, \qquad \hb^{-1}(e_{\theta}) = r\,\gamma_{2}, \qquad \hb^{-1}(e_{\varphi}) = r\sin\theta\,\gamma_{3},
\]
with $\Omega$ the torsion-free rotation-gauge field (Definition \claimref{obj.synthesis.gtg-flat-spacetime-gauge-fields}). Its derived cometric on $(dr, \dtS, \mu_{1}, \mu_{2})$ is $\operatorname{diag}(-f, 1/f, -1, -1)$, that of the null-gauge field of that Theorem, clause (i). Write $n = \gamma_{1}$ for the unit normal of the surfaces of constant $r$ ($Q(n) = -1$, $n^{-1} = -\gamma_{1}$), $\sigma = \gamma_{1}\gamma_{0}$, and $s(r) = \int_{0}^{r} r'\,dr'/\sqrt{N(r')}$ for the radial proper distance from the centre. Units: $G = 1$ and vacuum permittivity one.
\begin{enumerate}
\item[(i)] \emph{(The source.)} Let $F = (e + I g)\,\sigma/r^{2}$ with real constants $e$, $g$, $I = \gamma_{0}\gamma_{1}\gamma_{2}\gamma_{3}$, and $T(a) = -\tfrac12 FaF$ its stress (Fact \claimref{synthesis.imported-maxwell-stress-spacetime-algebra}). Then $D \cdot F = 0$ and $D \wedge F = 0$, and
\[
\mathcal{G}(a) + \Lambda a \;=\; \frac{q}{r^{4}}\,\sigma a \sigma \;=\; -8\pi\,T(a) \qquad \text{exactly when} \qquad q = 4\pi\,(e^{2} + g^{2}) .
\]
So the stored field with parameter $q$ is the field of clause (f) of the Definition with the Maxwell stress of a radial field as its only source, and $\sigma a \sigma = -a$ on the plane of $\gamma_{0}, \gamma_{1}$ and $+a$ on the plane of $\gamma_{2}, \gamma_{3}$.
\item[(ii)] \emph{(The rotation-gauge field on the Killing-adapted frame.)} With $H_{t} = (-q + Mr - \tfrac{\Lambda}{3}r^{4})/(r^{2}\sqrt{N})$ and $H_{\theta} = \sqrt{N}/r^{2}$, the rates of $\log\sqrt{f}$ and $\log r$ along the unit radial direction,
\[
\Omega(\hb(\gamma_{0})) = -H_{t}\,n^{-1}\gamma_{0}, \quad \Omega(\hb(\gamma_{1})) = 0, \quad \Omega(\hb(\gamma_{2})) = -H_{\theta}\,n^{-1}\gamma_{2}, \quad \Omega(\hb(\gamma_{3})) = -H_{\theta}\,n^{-1}\gamma_{3} + \frac{\cot\theta}{r}\,\gamma_{2}\gamma_{3} .
\]
In particular the frame is parallel along the radial lines, $(\gamma_{1} \cdot D)\gamma_{a} = 0$.
\item[(iii)] \emph{(The weighted limit.)} $s = \dfrac{r^{2}}{2\sqrt{q}}\bigl(1 + \tfrac{2M}{3q}r + O(r^{2})\bigr)$, and as $r \to 0$
\[
s\,H_{t} = -\tfrac12 - \tfrac{M}{3q}\,r + O(r^{2}), \qquad s\,H_{\theta} = \tfrac12 - \tfrac{M}{6q}\,r + O(r^{2}), \qquad \frac{s}{r} = \frac{r}{2\sqrt{q}} + O(r^{2}) .
\]
Hence the rotation-gauge field on the unit tangential directions, normalised by the proper distance, extends continuously to the centre for every $M$, $\Lambda$ and $q > 0$:
\[
s\,\Omega(\hb(\gamma_{i})) \;\longrightarrow\; -p_{i}\,n^{-1}\gamma_{i} \quad (i = 0, 2, 3), \qquad (p_{t}, p_{\theta}, p_{\varphi}) = (-\tfrac12, \tfrac12, \tfrac12),
\]
with corrections $O(r) = O(s^{1/2})$ if $M \neq 0$ and $O(r^{2}) = O(s)$ if $M = 0$, the rotation coefficient $s\cot\theta/r = O(s^{1/2})$ scaling to zero (locally uniformly away from the poles of the chart). The limit is independent of $M$, $q$ and $\Lambda$. The residue $B_{w} = \sum_{i} p_{i}\,n^{-1}\gamma_{i} = n^{-1}v$, $v = \tfrac12(-\gamma_{0} + \gamma_{2} + \gamma_{3})$, has
\[
B_{w}^{2} = -Q(v)/Q(n) = -\tfrac14 ,
\]
half a unit rotation, where the residue of a neutral centre (normal $\gamma_{0}$, exponents $(-\tfrac13, \tfrac23, \tfrac23)$) is a unit boost, $B_{w}^{2} = 1$.
\item[(iv)] \emph{(Power-law fields with a spacelike normal.)} For real $p = (p_{0}, p_{2}, p_{3})$ let $\hb^{-1}(e_{s}) = \gamma_{1}$ and $\hb^{-1}(e_{i}) = s^{p_{i}}\gamma_{i}$ ($i = 0, 2, 3$) on $s > 0$, with the torsion-free $\Omega$. Then $\Omega(\hb(\gamma_{i})) = -(p_{i}/s)\,n^{-1}\gamma_{i}$, $\Omega(\hb(\gamma_{1})) = 0$, and with $S_{1} = \sum p_{i}$, $S_{2} = \sum p_{i}^{2}$:
\[
\mathcal{R}(\gamma_{1}\gamma_{i}) = -\frac{p_{i}(p_{i} - 1)}{s^{2}}\,\gamma_{1}\gamma_{i}, \qquad \mathcal{R}(\gamma_{i}\gamma_{j}) = -\frac{p_{i}p_{j}}{s^{2}}\,\gamma_{i}\gamma_{j} \ (i \neq j),
\]
\[
\mathcal{R}(\gamma_{1}) = -\frac{S_{2} - S_{1}}{s^{2}}\,\gamma_{1}, \qquad \mathcal{R}(\gamma_{i}) = -\frac{p_{i}(S_{1} - 1)}{s^{2}}\,\gamma_{i}, \qquad \mathcal{R} = -\frac{S_{2} + S_{1}^{2} - 2S_{1}}{s^{2}} .
\]
The field is a vacuum field ($\mathcal{R}(a) = 0$) exactly when $S_{1} = S_{2} = 1$ or $p = 0$; and for any trace-free source, $\mathcal{G}(a) = -8\pi T(a)$ with $T$ trace-free forces $S_{2} + S_{1}^{2} = 2S_{1}$.
\item[(v)] \emph{(The relations with the Maxwell stress.)} (a) Let $F = (E + IB)\,\sigma$ with $E$, $B$ functions of $s$, not both zero (a Maxwell field aligned with the normal), and $\rho = \tfrac12(E^{2} + B^{2})$. Then $\mathcal{G}(a) = -8\pi T(a)$ holds for the field of (iv) if and only if
\[
p_{2} = p_{3} = -p_{0} = \tfrac12 \qquad \text{and} \qquad 8\pi\rho\,s^{2} = \tfrac14 ,
\]
that is
\[
\sum p_{i} = \tfrac12, \qquad \sum p_{i}^{2} = \tfrac34, \qquad p_{0} + p_{2} = p_{0} + p_{3} = 0 ,
\]
the exponents of (iii); Maxwell's equations then hold exactly when $Es$ and $Bs$ are constant. The relations have no free parameter: the charge fixes the scale $s = r^{2}/2\sqrt{q}$ and nothing else. (b) For a Maxwell field aligned with a tangential plane ($\sigma$ replaced by $\gamma_{2}\gamma_{0}$, $\gamma_{3}\gamma_{0}$ or their duals), and for an aligned Maxwell field on a power-law field with a timelike normal ($\hb^{-1}(e_{\tau}) = \gamma_{0}$, $\hb^{-1}(e_{i}) = \tau^{p_{i}}\gamma_{i}$, the Kasner fields, for which the Ricci coefficients of (iv) change sign), the same equations hold only with $8\pi\rho\,s^{2} = -\tfrac14$ (respectively $8\pi\rho\,\tau^{2} = -\tfrac14$): with $\rho > 0$ there is no solution. An aligned Maxwell field supplies a residue only where the normal is spacelike and the field is along it.
\end{enumerate}
All five clauses are proved; the identities are verified in exact arithmetic from the gauge fields at rational points, the expansions of (iii) as exact power series, and the uniqueness in (v) also on a grid of $17^{3} = 4913$ exponent triples.

## technical
The stored static spherical field with a parameter $q > 0$ is taken in the static gauge, whose physical frame is adapted to the Killing field: $\gamma_{0}$ along it, $\gamma_{1}$ radial, $\gamma_{2}, \gamma_{3}$ along the sphere. Computed from the gauge fields, the Einstein map is $\mathcal{G}(a) + \Lambda a = (q/r^{4})\,\sigma a\sigma$ with $\sigma = \gamma_{1}\gamma_{0}$, which is $-8\pi T(a)$ for the Maxwell stress $T(a) = -\tfrac12 FaF$ of the radial field $F = (e + Ig)\sigma/r^{2}$ with $q = 4\pi(e^{2} + g^{2})$, and this $F$ solves Maxwell's equations on the field. So the parameter of the stored result is the square of a charge, with the Maxwell stress as the only source.

On the adapted frame the rotation-gauge field is $\Omega(\hb(\gamma_{i})) = -H_{i}\,n^{-1}\gamma_{i}$ with $n = \gamma_{1}$ the normal and $H_{i}$ the logarithmic rates of the scales $\sqrt{f}$, $r$, $r$ along the unit radial direction, plus the sphere's own rotation term, and it vanishes on the radial direction: the form of the stored synchronous fields with the normal spacelike. Normalised by the radial proper distance $s \approx r^{2}/2\sqrt{q}$, it has the limit $-p_{i}\,n^{-1}\gamma_{i}$ with $(p_{t}, p_{\theta}, p_{\varphi}) = (-\tfrac12, \tfrac12, \tfrac12)$ for every mass, charge and cosmological constant, with corrections of order $s^{1/2}$ (order $s$ when the mass vanishes). The residue $\sum p_{i}n^{-1}\gamma_{i}$ squares to $-\tfrac14$: half a unit rotation, against the unit boost of a neutral centre.

The relations: for a power-law field with a spacelike normal the Ricci map is $-(S_{2} - S_{1})/s^{2}$ on the normal and $-p_{i}(S_{1} - 1)/s^{2}$ on the tangential axes. In vacuum this gives $\sum p = \sum p^{2} = 1$. With the Maxwell stress of a field along the normal as source, of positive energy density, it gives exactly one solution, $p = (-\tfrac12, \tfrac12, \tfrac12)$ with $8\pi\rho s^{2} = \tfrac14$, so $\sum p = \tfrac12$ and $\sum p^{2} = \tfrac34$; both cases satisfy the trace-free relation $\sum p^{2} + (\sum p)^{2} = 2\sum p$. For a tangentially aligned field, and for any aligned field at a timelike normal, the equalities force a negative energy density, so there is no solution: this is why a Maxwell field at a Kasner wall of the cosmological kind bounces the weights and leaves no residue, while at a charged centre it sets the residue.

## lay
Near the centre of an uncharged black hole, space stretches in one direction and shrinks in the other two at rates fixed by two simple rules: the three rates add up to one, and so do their squares. The series uses the limiting pattern of these rates, called the residue, as the fingerprint of the centre. For a charged hole the earlier result had found the three rates, minus one half, one half and one half, and noted that they break both rules, but it treated the charge as a bare number.

This result supplies the missing electric field and shows that its energy is exactly what bends the rules. With the field included, the rates are not merely observed, they are forced: among geometries in which every direction scales as a fixed power of the distance to the centre, there is only one pattern of rates that a radial electric or magnetic field can sustain, and it is the one found, with sum one half and sum of squares three quarters. It does not depend on how much charge or mass the hole has. The fingerprint itself changes character: at an uncharged centre it is a pure boost of unit size, at a charged centre a rotation of half that size.

The same calculation explains a contrast already recorded in the series. Near a cosmological singularity an electric field cannot set the rates in this way, because the rules would then demand negative energy; there it only makes the rates jump. At a charged centre, which is approached through space and not through time, the energy comes out positive.

## one-liner
For the static spherical gravitational field with parameter $q > 0$, in the static gauge: the field solves $\mathcal{G}(a) + \Lambda a = -8\pi T(a)$ with the Maxwell stress of the radial field $F = (e + Ig)\gamma_{1}\gamma_{0}/r^{2}$, $q = 4\pi(e^{2} + g^{2})$; on the Killing-adapted frame $s\,\Omega(\hb(\gamma_{i})) \to -p_{i}\,n^{-1}\gamma_{i}$ with $(p_{t}, p_{\theta}, p_{\varphi}) = (-\tfrac12, \tfrac12, \tfrac12)$ in the radial proper distance $s$, for every $M$, $q$, $\Lambda$, and the residue squares to $-\tfrac14$; and among power-law fields with a spacelike normal and a normal-aligned Maxwell stress of positive energy density these exponents are the only solution, $\sum p = \tfrac12$, $\sum p^{2} = \tfrac34$, $8\pi\rho s^{2} = \tfrac14$, while a timelike normal or a tangential alignment admits none.
