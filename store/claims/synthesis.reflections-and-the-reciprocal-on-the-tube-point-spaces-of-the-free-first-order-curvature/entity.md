---
id: synthesis.reflections-and-the-reciprocal-on-the-tube-point-spaces-of-the-free-first-order-curvature
kind: claim
version: 1
title: 'Reflections and the reciprocal on the tube-point spaces of the free first-order curvature'
status: proved
region: synthesis
subject: quantum-fields
tags: [quantum-gravity, curvature-and-field-equations, conformal-spinors]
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
  - synthesis.conformal-action-on-the-free-first-order-curvature-and-the-energy-levels-of-a-tube-point@1
  proof: proof-main.tex
checked_by:
- kind: proof
  derivation: main
- kind: check
  ref: check.py::check_conjugation_table_of_the_two_reflections
- kind: check
  ref: check.py::check_reflections_exchange_the_two_tube_point_spaces_on_levels_zero_to_two
- kind: check
  ref: check.py::check_reciprocal_keeps_each_tube_point_space_on_the_lowest_level
- kind: check
  ref: check.py::check_reciprocal_on_level_one_samples
- kind: check
  ref: check.py::check_forms_under_the_reflections_and_the_compact_generators_on_the_lowest_level
lineage:
  motivated_by:
  - synthesis.storey-helicity-modules-are-simple-and-are-the-tube-point-levels-of-the-free-first-order-curvature
  - synthesis.free-fields-at-every-helicity-locality-the-sign-of-the-form-and-the-soft-source
  - synthesis.premise-tt-reduced-to-free-field-states-of-positive-norm-on-the-free-first-order-curvature
  - synthesis.reciprocal-on-points-acts-on-free-first-order-fields-exactly-at-zero-mass-whatever-the-type-of-the-symbol
  - field-theory.fock-space-maxwell-modes
extraction:
  open_problem: op.gravitational-field-at-null-momentum
  note: >-
    Filed against the open item "a derivation of (TT)" of the problem, on one of the three items that the stored
    result on the storey's helicity modules leaves open beside the existence of states: the ratio of the two
    constants of the invariant form on the two tube-point spaces. Question put before the computation: is there
    a map that exchanges the two spaces and carries one invariant form to the other, so that the ratio is fixed?
    Verdict, fixed for every level: no map commuting with the conformal generators relates the two spaces; the
    two maps that exchange them are the reflection of space and the reflection of all four directions, which
    permute the generators with signs; each carries the invariant form with constant c on one space to the
    form with the same constant c on the other (shown on levels 0 and 1), so the two constants are equal exactly
    when the form is required to be invariant under one of these reflections, and that requirement is a
    hypothesis, not a consequence of invariance under the fifteen generators; the reciprocal of the first paper
    keeps each space on the levels where this is proved (0 to 2) and conjugates every invariant form on levels
    0 and 1, so it puts no condition on the constants. The statements on the reciprocal and on the forms extend
    to every level given generation of the polynomial solutions and uniqueness of the invariant form at every
    level, which the stored result on the storey's helicity modules states and which is not pinned here. What this does not do: it
    does not fix the ratio; it does not touch the existence of states (hypothesis (H5) of the stored results);
    it does not address completeness of the two spaces or the match of the form with the form of hypothesis
    (AF) across momenta; neither (AF) nor Premise (TT) is derived, and neither is an input. Tests fixed before
    computing: (1) a stored map exchanging the two spaces and commuting with the generators (none exists:
    clause (v)); (2) the same statements at helicity one, where the store holds the Maxwell modes with one
    normalisation for both parts (they hold there with weight 2; the reciprocal's constant is +1 there and -1
    at helicity two, a sign that depends on the sign convention of the reflection on values). Comparison, not
    a premise: the stored theorem on free fields at every helicity fixes the modulus of the ratio by locality,
    for a field of the two-part form with one polarisation sum, and ties its sign to the bracket; the stored
    Maxwell field operator has one normalisation for both parts. Inputs: the one pinned theorem (its clauses
    (i), (iii), (iv), (v)). Its past cone is inherited with the pin and contains the imported palatial relation
    and several postulates of other subjects, none of which is used in any step here; Premise (TT) is not in
    it (checked by id at limit 5000). Scalars: the unit is I_4 throughout, acting on values; the reflection of
    space and the reciprocal are antilinear for it, the reflection of all four directions is linear. Ledger:
    transport-absent (the representation theory of the conformal algebra on a classical free equation; no
    result of the transport principle is used).
---

## formal
\emph{Setting.} The conventions, objects and results of Theorem \claimref{synthesis.conformal-action-on-the-free-first-order-curvature-and-the-energy-levels-of-a-tube-point} (the tube-point theorem) are used as stated there: $\Cl(1,3)$ with $(+,-,-,-)$, $I_{4} = e_{0}e_{1}e_{2}e_{3}$, the space $\shW$ of free curvatures, the free equation (F) $\nabla W(C) = 0$, the fifteen generators $P_{a}$, $D$, $M_{B}$, $K_{a}$, the reciprocal map $K_{2}$, the substitutions $T_{c}$, the maps $C_{t} = T_{t}K_{2}T_{-t/2}$ for $t = \pm I_{4}$, the polynomial solutions $\mathrm{Pol}_{n}$, the spaces $V_{t} = C_{t}(\mathrm{Pol})$, $H = \tfrac12(P_{e_{0}} - K_{e_{0}})$, $X_{a}$, $Y_{a}$, $E_{a}^{t} = X_{a} + tY_{a}$, $\bar E_{a}^{t} = X_{a} - tY_{a}$, the form $h_{0}$ on $\shW$, and $\bar a = e_{0}ae_{0}$. \emph{Level} $n$ of $V_{t}$ is $C_{t}(\mathrm{Pol}_{n})$, on which $H = t(3 + n)$. For a number $z$ of $\mathrm{span}\{1, I_{4}\}$, $\bar z$ is its conjugate. For a field $W$ whose values are maps of the bivectors commuting with $I_{4}$ define
\[
(\Theta W)(x)(C) = W(-x)(C), \qquad (\Pi W)(x)(C) = e_{0}\,W(e_{0}xe_{0})(e_{0}Ce_{0})\,e_{0} ,
\]
the reflection of all four directions and the reflection of the three directions orthogonal to $e_{0}$. On a field $\sum_{\alpha}f_{\alpha}W_{\alpha}$ with constant $W_{\alpha}$ and coefficient functions with values in $\mathrm{span}\{1, I_{4}\}$, $\Theta$ replaces $f_{\alpha}(x)$ by $f_{\alpha}(-x)$, and $\Pi$ replaces $f_{\alpha}(x)$ by $\overline{f_{\alpha}(e_{0}xe_{0})}$ and $W_{\alpha}$ by $C \mapsto e_{0}W_{\alpha}(e_{0}Ce_{0})e_{0}$; in this form they act on the rational fields of the tube-point theorem. An \emph{invariant form} on $V_{t}$ is a Hermitian form, sesquilinear for the unit $I_{4}$, for which the fifteen generators are skew; by clause (v) of the tube-point theorem its levels are orthogonal and on levels $0$ and $1$ it is fixed by one real number $c_{t}$ with $\ip{C_{t}v}{C_{t}w} = c_{t}\,\overline{h_{0}(v, w)}$ for $v, w \in \shW$.
\begin{enumerate}
\item[(i)] \emph{(The two reflections and the generators; proved.)} $\Theta$ and $\Pi$ are involutions that map fields with values in $\shW$ solving (F) to such fields; $\Theta$ is linear and $\Pi$ antilinear for $I_{4}$. For every vector $a$ and bivector $B$,
\[
\Theta P_{a} = -P_{a}\Theta, \quad \Theta K_{a} = -K_{a}\Theta, \quad \Theta D = D\Theta, \quad \Theta M_{B} = M_{B}\Theta; \qquad \Pi P_{a} = P_{\bar a}\Pi, \quad \Pi K_{a} = K_{\bar a}\Pi, \quad \Pi D = D\Pi, \quad \Pi M_{B} = M_{e_{0}Be_{0}}\Pi .
\]
So $\Theta H = -H\Theta$ and $\Pi H = H\Pi$. On the fifteen generators of a frame $e_{\mu}$, $\Theta$ commutes with seven ($D$ and the six $M_{B}$) and anticommutes with eight; $\Pi$ commutes with six ($P_{e_{0}}$, $K_{e_{0}}$, $D$ and the three rotations $M_{e_{i}e_{j}}$) and anticommutes with nine.
\item[(ii)] \emph{(Both reflections exchange the two spaces; proved, with exact instances on levels $0$, $1$, $2$.)} On $\mathrm{Pol}$, $\Theta C_{t} = C_{-t}\Theta$ and $\Pi C_{t} = C_{-t}\Pi$. Hence for $p \in \mathrm{Pol}_{n}$
\[
\Theta\,C_{t}p = (-1)^{n}\,C_{-t}p, \qquad \Pi\,C_{t}p = C_{-t}\,\Pi p ,
\]
and each of $\Theta$, $\Pi$ maps $V_{t}$ onto $V_{-t}$, level $n$ onto level $n$. The map $C_{-t}C_{t}^{-1} : V_{t} \to V_{-t}$ is $(-1)^{n}\Theta$ on level $n$: it is not $\Theta$ times a number, and it is $-\Theta\,e^{\pi H}$, since $e^{\pi H} = (-1)^{n+1}$ on level $n$ of $V_{t}$.
\item[(iii)] \emph{(The reciprocal keeps each space; proved on levels $n \le 2$.)} For $t = \pm I_{4}$ and $p \in \mathrm{Pol}_{n}$ with $n \le 2$,
\[
K_{2}\,C_{t}p = -\,C_{t}\,\Pi p .
\]
So $K_{2}$, which is antilinear and has $K_{2}HK_{2} = -H$, maps each of these levels of $V_{t}$ onto itself, and the field $K_{2}C_{t}p$ is regular on the null cone of the origin. The same holds on every level $n$ for which the fields $K_{a}q$, $q \in \mathrm{Pol}_{n-1}$, span $\mathrm{Pol}_{n}$, given it on level $n - 1$.
\item[(iv)] \emph{(What the three maps do to invariant forms; proved on levels $0$ and $1$.)} Let $\ip{\cdot}{\cdot}_{t}$ and $\ip{\cdot}{\cdot}_{-t}$ be invariant forms on $V_{t}$ and $V_{-t}$ with constants $c_{t} \neq 0$ and $c_{-t}$. For $a, b$ in levels $0$ and $1$ of $V_{t}$,
\[
\ip{\Theta a}{\Theta b}_{-t} = \frac{c_{-t}}{c_{t}}\,\ip{a}{b}_{t}, \qquad \ip{\Pi a}{\Pi b}_{-t} = \frac{c_{-t}}{c_{t}}\,\overline{\ip{a}{b}_{t}}, \qquad \ip{K_{2}a}{K_{2}b}_{t} = \overline{\ip{a}{b}_{t}} .
\]
So on these levels $\Theta$ carries the invariant form with constant $c$ on one space to the invariant form with the same constant $c$ on the other, and so does $\Pi$ with a conjugation; $\Theta$ is an isometry between the two spaces, and $\Pi$ an antilinear isometry, exactly when $c_{I_{4}} = c_{-I_{4}}$; and $K_{2}$ is an antilinear isometry of each space for every value of the constants. The pairing $h_{0}$ satisfies $h_{0}(\Pi v, \Pi w) = \overline{h_{0}(v, w)}$ on $\shW$.
\item[(v)] \emph{(No map commuting with the generators relates the two spaces; proved.)} A real-linear map $\varphi : V_{t} \to V_{-t}$ with $\varphi X = X\varphi$ for each of the fifteen generators $X$ is zero, whether or not it is linear or antilinear for $I_{4}$. So $V_{I_{4}}$ and $V_{-I_{4}}$ are not isomorphic as modules of the real conformal algebra, neither by a linear nor by an antilinear map, and invariance of a form on $V_{I_{4}} \oplus V_{-I_{4}}$ under the fifteen generators imposes no relation between $c_{I_{4}}$ and $c_{-I_{4}}$. Used in the proof and computed: for a unit vector $a$ orthogonal to $e_{0}$ the generator $\tfrac12(P_{a} + K_{a})$ commutes with $H$ and acts on the lowest level by $\tfrac12(P_{a} + K_{a})\,C_{t}v = -t\,C_{t}(M_{a \wedge e_{0}}v)$, not zero; and the maps of $\shW$ that commute with $I_{4}$ and with the three $\rho(e_{i}e_{j})$ are the numbers of $\mathrm{span}\{1, I_{4}\}$.
\end{enumerate}
\emph{Helicity one (computed).} With the bivector field $F$ in place of $W$, the kernel $xFx/Q(x)^{3}$ and the weight $2$ in place of $3$, clauses (i), (ii) on levels $0$, $1$, $2$ and the computed parts of (iv) and (v) hold as stated with $(\Pi F)(x) = e_{0}F(e_{0}xe_{0})e_{0}$, and (iii) holds on levels $0$ and $1$ with $K_{2}C_{t}p = +C_{t}\Pi p$.

\emph{Reading (argued).} \emph{Verdict.} The ratio $c_{-I_{4}}/c_{I_{4}}$ is not fixed by anything here. Invariance under the fifteen generators cannot fix it, by (v). The maps that exchange the two spaces are reflections of spacetime directions; read in the conformal group of the completion they lie outside the component of the identity (this sentence is standard and is not proved here). Requiring the one-particle form to be invariant under $\Theta$, or under $\Pi$ as an antilinear map, is equivalent to $c_{I_{4}} = c_{-I_{4}}$ on the two lowest levels, by (iv), and on every level if an invariant form is determined by its lowest level, as the stored result on the storey's helicity modules states. That requirement is a hypothesis; no stored symmetry of the free curvature supplies it (the stored locality theorem fixes the modulus of the ratio for a quantum field of the two-part form, a different hypothesis, not used here). The reciprocal does not help: it is the element that reverses the conformal energy and the unit together, so it keeps each space on the levels where (iii) is proved (levels $0$ to $2$; on every level given the stored generation of the polynomial solutions at every degree, which is not pinned here), and on levels $0$ and $1$ every invariant form is compatible with it. \emph{Comparison.} The stored theorem on free fields at every helicity obtains the modulus of the ratio from locality of a field of the two-part form, and the sign from the bracket; this result neither uses nor reproduces that. \emph{What remains.} The existence of states is untouched; completeness of the two spaces is not addressed; the match of the invariant form with a form of constant weights across momenta is not addressed.

## technical
The stored theorem on tube-point levels gives two spaces of regular rational solutions of the free first-order curvature equation, $V_{I_{4}}$ and $V_{-I_{4}}$, on which the conformal energy is $\pm I_{4}(3 + n)$, each with an invariant form fixed up to one real constant. Three maps are examined here. The reflection of all four directions, $W(x) \mapsto W(-x)$, is linear for $I_{4}$, reverses the translations and the special conformal generators and fixes the others; the reflection of space is antilinear and replaces each vector label $a$ by $e_{0}ae_{0}$. Both commute with the reciprocal map and conjugate the substitution of the tube point, so $\Theta C_{t} = C_{-t}\Theta$ and $\Pi C_{t} = C_{-t}\Pi$: both exchange the two spaces level by level. The reciprocal map itself satisfies $K_{2}C_{t} = -C_{t}\Pi$ on the three lowest levels and keeps each space there.

On the two lowest levels each reflection carries the invariant form of constant $c$ on one space to the invariant form of the same constant on the other, so the constants agree exactly when the form is invariant under the reflection; on the same two levels the reciprocal conjugates every invariant form and gives no condition. No real-linear map between the two spaces commutes with the fifteen generators: it would preserve levels, be antilinear, and after composition with $\Pi$ act on the lowest level as a number that anticommutes with the compact generators $\tfrac12(P_{a} + K_{a})$, which do not vanish there. So equality of the two constants is equivalent to a reflection being an isometry, which is a hypothesis. The existence of states, completeness and the match with a form of constant weights are not addressed.

## lay
A free gravitational wave can turn one way or the other as it travels: these are its two helicities. Earlier results in this collection built, for each helicity, a space of wave solutions with a natural measure of size, and each measure was fixed only up to one overall number. This result asks whether anything forces those two numbers to be equal. The symmetries that the two spaces already have cannot do it, because none of them carries one space to the other. Mirror reflection does carry one to the other, and so does reversing all four directions of space and time. If one demands that such a reflection preserve size, the two numbers are equal; without that demand they are independent. This comparison of sizes is worked out on the two simplest families of solutions in each space (levels 0 and 1). Inversion of positions, a third candidate, turns out to keep each helicity where it is on the levels checked (0 to 2) and says nothing about the two numbers. So the equality of the two numbers needs an extra assumption about reflections, or another argument such as locality. Nothing here shows that the waves have quantum states.

## one-liner
On the tube-point spaces $V_{\pm I_{4}}$ of the free first-order curvature no map commuting with the fifteen generators relates the two spaces; the reflections of space and of all four directions exchange them level by level and carry the invariant form of constant $c$ on one to that of constant $c$ on the other (levels $0$ and $1$), and the reciprocal keeps each space (levels $n \le 2$); so the two constants are equal exactly when a reflection is taken as an isometry, a hypothesis: the ratio is not fixed, states and completeness are untouched, and neither (AF) nor (TT) is derived or used.
