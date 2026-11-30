# fixes-SB: fix round on synthesis.weight-zero-scalars-against-the-anomaly-weights-count-order-and-no-stored-source

Referee verdict: SOUND WITH FIXES, eight fixes (verify/referee-S.md), plus the orchestrator's two additions
(FIXROUND.md, section SB). All applied in place in the entity's folder (entity.md, proof-main.tex, check.py).
Nothing is rebutted. No other store file touched. Folder id kept as filed.

| Point | What changed |
|---|---|
| 1. n_0 = 0 is the source's own condition | Clause (ii) heading, the Reading, the one-liner, the lay text and the extraction note now say that the need for no elementary scalar is the source's own solution, already recorded in the stored Fact (c); what is new is the arithmetic with the eight stored components (254/7, 37, 1016 = 8 x 127) and the statement for every nonzero n_0. The note's "records the count relation only" is corrected. |
| 2. The missing candidate | The curvature operator (the field strength of the rotation gauge field, a linear map of the six-dimensional space of bivectors) is added to clause (vi) with the same four tests. Verdict below. New exact computation in check (iv), new premise edge to the stored two-condition Einstein result at version 1 with a premise() call. |
| 3. The missing near entry | The stored result on natural scale actions, clause (iii), is cited in the note, the Reading and the proof: it derives (3/2) box^2 sigma = 0 for a scale of weight one, where by clause (iii) here box^2 is not covariant (remainder -8 times a derivative of box sigma; that row is already in the check). "No stored field obeys it" is now "no stored quantum field". |
| 4. "The one weight-zero variable" | Replaced everywhere (clause (viii) heading and text, Reading, technical, lay, note) by "the conformal factor"; clause (viii) now says that log a is not a density of weight zero, since it shifts under a constant rescaling. |
| 5. Where the amplitude belongs | Formal (viii) keeps the identity only, labelled proved. The amplitude 45/w, the hypotheses (S) and (Q), and the fit of b moved to a paragraph of the Reading headed "computed under four hypotheses, two of them held by no stored result", which ends "these numbers are not results of the series". Dropped from the one-liner. Lay text: "under two further assumptions the series does not make" and "the number is not a result of the series". The proof's amplitude paragraph is headed as part of the Reading. |
| 6. Title | Now "Weight-zero scalars against the anomaly weights: the count and the order of the equation" (88 characters). The Reading's heading and the one-liner say that the absence of a stored source is argued, from a search, clause (vi) being the only proved part. |
| 7. Clause (iv) label | "computed on the flat chart, with the form of the operator on tractor-valued fields cited from memory and the sign of the tractor derivative fixed by the prolongation property". |
| 8. McFadden and Skenderis | The comparison is now a separate paragraph of the Reading headed "A comparison of size only": the count is of fields of a three-dimensional theory to which fermions and conformal scalars contribute nothing, the stored counts are of four-dimensional fields, and no conclusion is drawn beyond size. Same in the proof and the note. |
| Wording attributed to Turok and Boyle | Checked against the body of arXiv:2302.00344 by a second fetch asking for verbatim sentences. As extracted: abstract, "Subject to two simple theoretical assumptions"; section on the tilt, "we caution the reader that our result rests on some key theoretical assumptions which we have yet to verify" and "We now make our final, key assumption". The entity now says the authors write that the result rests on theoretical assumptions which they have yet to verify, and gives the abstract's wording beside it; "call unverified" is gone. (The extraction is by a summarising fetch, not read by eye; my first-round findings file quoted "two key theoretical assumptions" from the first fetch, which is the fetch's paraphrase, not the abstract's words.) |

## Verdict on the curvature operator as the source of the thirty-six
Dismissed; it fails all four tests.
- Lorentz scalars: the linear maps of the bivectors of Cl(1,3) that commute with the six Lorentz actions
  B -> (LB - BL)/2 form a space of dimension 2, the identity and the duality B -> I_4 B (computed as a kernel
  on the 36 entries). So two components are invariant: the scalar curvature and the trace against the duality.
- Independence: the cyclic identity is 16 independent conditions, leaving 20 (recomputed; it is the stored
  Theorem (ii) of the two-condition Einstein result). The trace against the duality is a combination of those
  16 conditions (rank stays 16 when it is added), so it vanishes on the twenty; the ordinary trace does not
  (rank 17). One Lorentz scalar survives, the scalar curvature.
- Weight: not zero. The operator on physical bivectors carries two inverse lengths (the stored de Sitter
  value (Lambda/3) B): weight -2. Argued, not checked.
- Equation: no stored fourth-order equation for its components.
Labels in the entity: the two counts proved, the weight argued.

## Gates
`flock /tmp/gate-1.lock python -m tp.lint <id> --store store`: 0 errors, 0 warnings, 6 check functions run.
`flock /tmp/gate-1.lock python -m tp.checkone <id> --store store`: all 6 pass.
tp.mutants not run (the orchestrator runs it). The new helper in check (iv) pins its seven outputs as one
tuple (2, 16, 20, 16, 17, True, False); if the central run reports a weak check there I will tighten it.
Logs: work/SB/lint-fix.log, work/SB/checkone-fix.log.

## Left for Leon
1. The folder id still ends "and-no-stored-source"; the title no longer says it. Rename at merge if wanted.
2. Status stays proved: every clause the formal level labels proved is proved in the entity; clause (i) is
   computed from the stored Fact, clause (iv) is computed with a cited form, the weight of the curvature
   operator and the whole Reading are argued, and the amplitude is in the Reading only.
3. The decisions listed in attack-SB.md stand, with decision 1 of the note reworded by fix 1 (the restatement
   of the stored sentence concerns the count 1016 against 1008, not the need for no elementary scalar).
