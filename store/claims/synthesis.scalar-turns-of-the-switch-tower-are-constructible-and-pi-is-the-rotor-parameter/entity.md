---
id: synthesis.scalar-turns-of-the-switch-tower-are-constructible-and-pi-is-the-rotor-parameter
kind: claim
version: 1
title: Scalar turns of the switch tower are constructible; pi is the rotor parameter
status: proved
region: synthesis
subject: tower
tags: [rotors-and-stabilisers, limits, needs-continuum]
proposed_by:
  kind: ai
  session: 2026-12-04-continuum-switch
ai_involved: 'yes'
credit:
- name: Leon Butler
  role: 'idea and direction (whether pi, expressible as an infinite series, is reached by the switch tower)'
- name: Claude Opus 5.5
  role: 'proposal, mathematics and drafting'
  source: run 2026-12-04-continuum-switch
- name: Claude Opus 5.5
  role: 'independent review (the rotor of order fourteen without scalar components, clause (ii), which corrected the first draft)'
  source: run 2026-12-04-continuum-switch
review: draft
lineage:
  motivated_by:
  - synthesis.unital-fields-of-the-switch-tower-have-two-power-degree
  - note.synthesis.the-tower-classifies-the-continuum-and-does-not-create-it
derivations:
- name: main
  uses:
  - synthesis.size-of-an-element-of-the-switch-tower@1
  - synthesis.unital-fields-of-the-switch-tower-have-two-power-degree@1
  proof: proof-main.tex
checked_by:
- kind: check
  ref: check.py::check_third_and_fifth_turn_rotors_with_scalar_components
- kind: check
  ref: check.py::check_a_seventh_turn_exists_without_scalar_components
- kind: check
  ref: check.py::check_gauss_condition_on_the_turns_up_to_sixty_four
- kind: proof
  derivation: main
extraction:
  note: >-
    From run 2026-12-04-continuum-switch (Run B), on Leon's question whether pi, which can be written as an infinite
    series, is reached. Fractions of a turn whose rotor has scalar components (in a unital subfield of the tower)
    are exactly the constructible ones (Gauss and Wantzel); every finite turn exists as an element without that
    requirement; and over the reals the parameter of a one-parameter rotor group counted in turns has a
    transcendental generator square, so pi enters as the comparison of the rotor group's parameter with the
    algebra's unit. That the same mismatch accounts for pi in ball volumes, zeta values and loop measures was
    argued in the run and is not claimed. The run's survey of the 619 entities containing pi (prediction H_B,
    killed) is recorded in its findings, not here. Literature cited from memory: Gauss and Wantzel on constructible
    polygons (phi(2n) a power of 2), Lindemann on the transcendence of pi, Niven's theorem, Eisenstein's criterion.
    Ledger: transport-absent.
---

## formal
Let $T = \bigcup_{k}\Cl_{\Q}(k,k)$ be the switch tower of Theorem \claimref{synthesis.size-of-an-element-of-the-switch-tower}. For $n \ge 2$, a \emph{rotor of a $1/n$ turn} in $T$ is $R = a + bB$ with $B^{2} = -1$, $a$, $b$ and $B$ commuting pairwise, $a^{2} + b^{2} = 1$, $R^{n} = -1$ and $R^{m} \ne \pm 1$ for $0 < m < n$ (so $R$ rotates what it sandwiches by $1/n$ of a turn). It has \emph{scalar components} if $a$ and $b$ lie in one unital subfield of $T$.
\begin{enumerate}
\item[(i)] \emph{(Scalar turns are the constructible ones.)} A rotor of a $1/n$ turn with scalar components exists in $T$ exactly when $\varphi(2n)$ is a power of $2$, that is when $n = 2^{a}p_{1}\cdots p_{r}$ with $p_{1}, \ldots, p_{r}$ distinct Fermat primes ($3, 5, 17, 257, 65537$). So the third, fifth and eighth turns have such rotors, and the seventh and ninth do not.
\item[(ii)] \emph{(Every turn without that requirement.)} For every $n \ge 2$ there is $R \in T$ with $R^{n} = -1$ and $R^{m} \ne \pm 1$ for $0 < m < n$; for $n = 7$ one lies in $\Cl_{\Q}(3,3)$.
\item[(iii)] \emph{(Over the reals, the turn as a parameter.)} In a real algebra, let $B^{2} = -1$ and let $t \mapsto R(t)$ be a continuous homomorphism from $(\R, +)$ onto the group $\{\alpha + \beta B : \alpha, \beta \in \R,\ \alpha^{2} + \beta^{2} = 1\}$. Then $R(t) = \exp(tX)$ with $X = cB$. If $t$ counts turns of what $R$ rotates ($R(1) = -1$, $R(t) \ne -1$ for $0 < t < 1$), then $X^{2} = -\pi^{2}$; if it counts turns of $R$ itself ($R(1) = 1$, first return), then $X^{2} = -4\pi^{2}$. Either way $X^{2}$ is transcendental. A rotor $\alpha + \beta B$ with $\alpha, \beta$ rational has finite order only if it is $\pm 1$ or $\pm B$.
\end{enumerate}

## technical
A rotor turns things by a fraction of a full turn. Inside the rational switch tower, a rotor whose cosine and sine parts are ordinary numbers of one field of the tower exists exactly for the fractions of a turn that ruler and compass can construct: a third, a fifth, an eighth, a seventeenth, but not a seventh or a ninth. This follows from the two-power degree of the tower's unital fields and Gauss's criterion. Without asking for ordinary-number components every fraction of a turn is performed by some element, block by block. What the tower never supplies is the turn as a continuous parameter: over the reals the generator of a one-parameter rotor group, with its parameter counting turns, squares to $-\pi^{2}$ or $-4\pi^{2}$, a transcendental number, and a rotor with rational parts has finite order only in the trivial cases. So $\pi$ enters as the comparison of the rotor group's own parameter with the algebra's own unit; the fractions of a turn themselves are algebraic.

## lay
The tower can turn things by any fraction of a full circle, but it can do so with ordinary-number parts only for the fractions that ruler and compass can draw. The number pi only appears when turning is treated as continuous, as the ratio between counting turns and the algebra's own unit.

## one-liner
A $1/n$-turn rotor with scalar components exists in the switch tower exactly when $\varphi(2n)$ is a power of $2$ (the constructible polygons), every finite turn exists without that requirement, and over the reals a one-parameter rotor group whose parameter counts turns has generator square $-\pi^{2}$ or $-4\pi^{2}$: $\pi$ is the rotor parameter, not a fraction of a turn.
