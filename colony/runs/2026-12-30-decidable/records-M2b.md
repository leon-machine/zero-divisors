# records-M2b.md: corrections to the record text of records-M2.md, and one record that was missed

For the records keeper. Each item is an exact replacement or an exact insertion in store/open_problems.yaml
(or in store/open_problems_settled.yaml if the record has moved there). Ids to write out in full inside
\claimref{...}:
- RUN = synthesis.one-loop-running-of-the-four-curvature-couplings-of-the-linear-rung-field-about-the-conformal-point
- FOUR = synthesis.curvature-couplings-of-the-linear-rung-field-and-the-normal-pair-mixed-with-the-first-order-field

## 1. op.curvature-coupling-across-subjects

### statement: replace
`runs at one loop by a linear system that keeps the conformal point and no other (derived, under three named hypotheses)`
by
`runs at one loop by a linear system that keeps the conformal point whatever the couplings are, and no other point with that property (derived, under three named hypotheses)`
Reason: for particular values of the quartics, gauge couplings and family couplings the matrix of the system
can have a kernel, so other points can be kept at those values; only the conformal point is kept at all of them.

### known, paragraph "(30 December 2026, settled.)": replace
`It is a running and not a value: it keeps the conformal point and determines no coupling at any scale.`
by
`It is a running and not a value: it keeps the conformal point whatever the quartics, the gauge couplings and the family couplings are, and determines no coupling at any scale.`

### known, same paragraph: replace
`The stored heating coefficient $0.5679$, computed at zero couplings, is high by $0.11$ percent`
by
`The stored heating coefficient $0.5679$, computed at zero couplings, is high by $0.11$ percent, and the stored mean energies per event read $7.890\,T$ for a produced scalar and for a copy of the bath's content, in place of $7.873\,T$ and $7.889\,T$`

### known, same paragraph: after the sentence ending "(\claimref{IND}, clause (iii)(a))." insert
Two stored results that used the matching are restated for it: the cut-off of the bound-on-derivatives result
is no longer supplied by the content, and at the conformal point its naturalness hypothesis leaves no
curvature-squared constant, so its bound on that constant is $0$ and not $0.1$
(\claimref{synthesis.bound-on-derivatives-as-a-low-energy-statement-first-order-family-and-its-logarithms},
version 2); and the item of the result on the D-term level that the induced coupling matches $G$ now holds
where the induced coefficient is positive only (\claimref{synthesis.d-term-level-free-at-fixed-n}, version 2).

## 2. op.einstein-from-the-field-theory

### attack, the item "New (9 December 2026). Decide the restated clause ...": replace
`From the tree reading they run with slope $-4\bar{y}\tilde{y}$; at the conformal point,`
by
`From the tree reading the combination $\xi_{8} + I_{4}\xi_{9}$ runs with slope $-4\bar{y}\tilde{y}$ when both family couplings are present; at the conformal point,`
Reason: the running result gives a slope for that one combination, and only with both family couplings; for a
real product of the two family couplings only $\xi_{8}$ is generated.

## 3. op.qft-bosons-and-the-rung-field (missed in records-M2.md; no status change)

### source: append, inside the string, after "the curvature coupling of the doublets an open datum)"
; the one-loop running of the doublets' four curvature couplings and Leon's decision of 30 December 2026 (the conformal point as their stored reading)

### known: after the sentence
`The curvature coupling $\xi_{R}$ of the doublets is an open datum: a renormalisation datum in the covariant scheme, which the store does not fix; the induced Einstein-Hilbert coefficient of the weak-scale content is $8(1 - 6\xi_{R})$ in the Feynman gauge (\claimref{synthesis.krein-quartet-drops-from-the-induced-einstein-hilbert-coefficient-only-under-a-regulator-that-treats-it-alike}).`
insert
(30 December 2026: for the linear field the coupling is four invariant couplings; their running is derived
at one loop under three named hypotheses (\claimref{RUN}), and by Leon's decision of that date their stored
reading is the conformal point, the coupling to the Hermitian norm equal to $\tfrac16$ and the three others
zero (\claimref{FOUR}, version 2). It is a reading adopted by decision, not a derivation: the stored actions
have no curvature term, and no stored result fixes the couplings. At it the induced coefficient of the
weak-scale content is $0$. See op.curvature-coupling-across-subjects, settled.)

### attack: the item
`"The curvature coupling xi_R of the doublets, an open datum: whether anything in the series fixes it, and its running. (9 December 2026: for the linear field it is four invariant couplings; see op.curvature-coupling-across-subjects.)"`
append, inside the string, before the closing quote
` (30 December 2026: its running is derived at one loop under three hypotheses, and its stored reading is the conformal point by decision; see op.curvature-coupling-across-subjects, settled. What remains of this item: whether anything in the series fixes the couplings, which a decision does not answer, and the running beyond one loop.)`
