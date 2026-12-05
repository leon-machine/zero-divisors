---
id: synthesis.unital-fields-of-the-switch-tower-have-two-power-degree
kind: claim
version: 1
title: Unital fields of the switch tower have two-power degree
status: proved
region: synthesis
subject: tower
tags: [idempotents, ladder-pairs, needs-continuum]
proposed_by:
  kind: ai
  session: 2026-12-04-continuum-switch
ai_involved: 'yes'
credit:
- name: Leon Butler
  role: 'idea and direction (the bit as a fermionic switch, a new switch at each level of transport, and whether this leads to the continuum)'
- name: Claude Opus 5.5
  role: 'proposal, mathematics and drafting'
  source: run 2026-12-04-continuum-switch
- name: Claude Opus 5.5
  role: independent review (corrected the first draft's claim that the unital subfields are exactly the fields of two-power degree)
  source: run 2026-12-04-continuum-switch
review: draft
lineage:
  motivated_by:
  - synthesis.size-of-an-element-of-the-switch-tower
  - note.synthesis.the-tower-classifies-the-continuum-and-does-not-create-it
derivations:
- name: main
  uses:
  - synthesis.size-of-an-element-of-the-switch-tower@1
  proof: proof-main.tex
checked_by:
- kind: check
  ref: check.py::check_a_non_constructible_quartic_field_sits_unitally_in_rung_two
- kind: check
  ref: check.py::check_a_cube_root_of_two_sits_in_a_corner_of_size_three_quarters
- kind: proof
  derivation: main
extraction:
  note: >-
    From run 2026-12-04-continuum-switch (Run A), on Leon's question of 4 December 2026 whether a fermionic switch
    per level of transport leads from the integers to the continuum. The numbers a finite rung of the switch tower
    holds unitally are confined to fields of degree a power of two; odd degree appears only in corners, and the
    completion (synthesis.completing-the-switch-tower-adds-every-number-field-and-no-central-scalar) removes the
    confinement. Pre-registered (preregistration_continuum_switch.md, kill conditions KA1 to KA3, none triggered);
    the first draft's "the unital subfields of T are exactly the number fields of two-power degree" was false as
    worded (infinite-degree subfields such as the union of nested square roots exist) and is not claimed.
    Literature: the regular representation and the degree count are standard; Galois group S4 of x^4 - x - 1 by its
    resolvent cubic and discriminant (standard). Ledger: transport-absent; any endless family of independent switches
    would do.
---

## formal
Let $T = \bigcup_{k}A_{k}$, $A_{k} = \Cl_{\Q}(k,k)$, with switches and size $N$ as in Theorem \claimref{synthesis.size-of-an-element-of-the-switch-tower}. A \emph{unital subfield} of $A_{k}$ is a subring containing $1$ that is a field.
\begin{enumerate}
\item[(i)] \emph{(Two-power degree.)} If $L \subseteq A_{k}$ is a unital subfield, then $[L:\Q]$ divides $2^{k}$. Hence every finitely generated unital subfield of $T$ has degree a power of $2$ over $\Q$; in particular no unital subfield of $T$ contains an element $c$ with $c^{3} = 2$, and none contains a field of odd degree $d > 1$.
\item[(ii)] \emph{(Every two-power field occurs.)} Every number field of degree $2^{m}$ embeds as a unital subfield of $A_{m}$. This includes fields that no tower of square roots reaches: $A_{2}$ contains an element $\alpha$ with $\alpha^{4} = \alpha + 1$ and $\Q[\alpha]$ a field of degree $4$, the polynomial $t^{4} - t - 1$ having Galois group $S_{4}$.
\item[(iii)] \emph{(Odd degree in corners.)} Every number field of degree $d \le 2^{k}$ embeds in a corner $eA_{k}e$, $e$ an idempotent with $N(e) = d/2^{k}$, with $e$ as its unit. In $A_{2}$ there are an idempotent $e$ with $N(e) = \tfrac34$ and $c \in eA_{2}e$ with $c^{3} = 2e$.
\end{enumerate}

## technical
The rational switch tower is the union of the algebras of $k$ switches, each isomorphic to all rational $2^{k} \times 2^{k}$ matrices. A field that sits inside the $k$-th rung with the same unit acts on the $2^{k}$-dimensional space of the rung's bit configurations and makes it a vector space over itself, so its degree over the rationals divides $2^{k}$. So at every finite rung the numbers a switch adds unitally are of two-power degree: square roots, fourth roots, but no cube root of $2$. Every field of degree $2^{m}$ does occur, by its regular representation, including quartic fields with no quadratic subfield, which no sequence of square roots reaches. Fields of odd degree occur only in corners, with an idempotent of size $d/2^{k}$ as their unit, never with the tower's own unit. Completing the tower lifts this restriction (filed alongside).

## lay
Each switch in the tower doubles the number of configurations, so at any finite stage the numbers that fit cleanly into the tower come in sizes that are powers of two: square roots and fourth roots fit, a cube root of two does not. Numbers of other kinds fit only into a corner of the tower, not into the whole.

## one-liner
A unital subfield of the $k$-th rung of the switch tower has degree dividing $2^{k}$, every field of degree $2^{m}$ occurs in rung $m$ (including a non-constructible quartic), and fields of odd degree occur only in corners, with an idempotent of size $d/2^{k}$ as unit.
