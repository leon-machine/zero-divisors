# fixes-TA: fix round, run 2026-12-20-anomaly-stage (E1, E2; referee report verify/R1.md)

Every referee point applied in place; none rebutted. Ran only colony/runcheck.py on the two check.py files
(E1 5/5 pass, E2 4/4 pass) and tp.lint on the two ids (0 errors, 0 warnings each).
check4: pending (orchestrator). mutants: pending (orchestrator).

E1 = synthesis.curvature-squared-stage-of-the-anomaly-corrected-equation-at-negative-free-coefficient
E2 = synthesis.end-of-the-curvature-squared-stage-for-the-stored-content-and-premise-r

## E1 (status kept `proved`, by the orchestrator's second option)
1. Status / clause (iv). The old clause (iv) (oscillating phase, the three numerical constants, the join) is moved
   out of the numbered clauses into the Reading as "After the stage (argued by first-order averaging, no error
   bound ...)"; the proof text moved with it under "Reading: after the stage (argued)". The number (iv) is kept
   for what is proved: under (A) C is a constant of the state (stored clause (iii)), the radiation term falls by
   exactly e^(-4N) across a stage and no term of the equation feeds it. Clause numbers (v), (vi) unchanged, so
   outside references to them stand. One-liner: "never joins the radiation field" removed as a flat statement;
   it now states the proved part and marks the rest "is argued". Technical and lay follow. Check 4's docstring
   and its coverage entry now say "Reading, after the stage (argued in the entity)". Formal, technical, lay,
   one-liner, extraction note, proof, check docstring, coverage.
2. Free start. Formal (iii): "they are free initial data, which nothing in the series supplies"; Reading: same
   sentence replaces "left open"; technical: "No stored result supplies the start of the stage; it is free
   initial data."; lay: "a starting condition far below the Planck scale, which nothing in the series supplies";
   one-liner: "(its start free data, which nothing in the series supplies)".
3. (ii). "every solution with H >= 0 (the variable w does not represent H < 0)"; added, with proof, the local
   statement for alpha > 0: L_alpha = L - alpha M^2 w^6/(12 Mbar^2) has the same derivative, its potential turns
   over at w^4 = Mbar^2/(2 alpha) (the stored root), stability on the set below it. New exact lines in check 2
   (the identity for L_alpha on series; the stationary point and the value M^2 w^2/12) and in coverage.
4. (iii). Formal and proof: the count 60 to 60.28 is proved at alpha = C = 0 only; with the stored alpha the
   general band gives 60 to 60/(1 - 6 eps) (61.9 at eps = 1/200); the sharp barrier with alpha is not proved.
5. (v), proof: "the kinetic weight a^3 Q depends on T only" replaced by "the weight of the equation in T is
   a^2 Q, which is T^(1+f) up to the slow drift of N0, with a coefficient free of k".
6. Cone. Reading (new paragraph "The postulates in the past cone") and extraction note: the thirty postulates
   enter through whole-entity pins (22 through the trace-anomaly result, 8 more through the criterion); clauses
   (i) to (iv) use none (any alpha >= 0); (v) uses only the form (E) and clause (i) of the criterion; (vi) uses
   the stored content through alpha.

## E2 (status set to `conjectured`, by the orchestrator's ruling)
Status mechanics: lint refuses proof text on a conjecture (E108), so, as the stored conjectured entities do
(for example scrambling.return-delay-scrambling-log-recovered), the derivation keeps its `uses`, drops
`proof:` and carries a note; the `kind: proof` entry of checked_by is removed; proof-main.tex is kept as the
record of the computation. A new formal paragraph "Status of the clauses" says which clauses are exact
arithmetic given the hypotheses ((i), the formula of (ii), the comparison of (v) for every N0 from 50 to 60),
which rest on the two floating-point constants ((iii) and the brackets of N0 used in (ii), (iv), (v)) and which
on the bracket of (DR2) ((vi)). Clause headings relabelled accordingly; technical and one-liner say it.
1. (DR): rho_o redefined as 3 Mbar^2 Hbar^2, Hbar the mean Hubble rate ((4/3) Mbar^2/t^2 when alone, the dust
   density of the mean law; "not the mean of 3 Mbar^2 H^2, which is 2 Mbar^2/t^2"). Proof (iii) and a new exact
   line in check 2 match.
2. Split of hypotheses: new formal paragraph "How the hypotheses are split": (A), (E) during the stage with the
   departures of (DR) neglected there (argued; Gamma/H_k = 5e-13, now pinned between 5e-13 and 6e-13 in check
   1); (DR) after it; in (i) to (v) (A) is for the Weyl fields and vectors only (alpha = 7/(40 pi^2)) and the
   doublets enter only through (DR1) and g; in (vi) the doublets are conformal and the departure is (DR2).
   Clause (ii)'s heading and the one-liner no longer say "given (A), ..., (DR)" flatly.
3. Status as above; formal (DR2) now says the bracket is not derived and spans two mutually inconsistent
   statements of the one source as read (0.0071 and 0.0082 against 0.029) and an estimate from memory (0.008).
4. (v): "Premise (R) bounds T_desc; here T_desc is read as the temperature at which the radiation field begins";
   the cap named as resting on a representative untuned fit under Premise (EW) (claimref to
   standard-model.premise-ew-equal-weight) with the lower heavy scale read as the fit's lightest heavy mass;
   the cap entity cited at version 2 in the note; the stored tree-level xi = 0 cited directly by claimref to
   synthesis.no-single-curvature-coupling-serves-the-sakharov-zero-and-the-kasner-tilt (formal, proof, note at
   version 1; by reference, no uses edge). Reading, technical and one-liner follow.
5. (iii): formal, proof and coverage name the assumption of no entropy release between T_r and today (g_s from
   116 to 43/11) and that g = 116 and Gamma are one tower's (with an equal mirror share g, Gamma, N0 change).
6. Exposure: formal (iv), technical and proof now give both figures together, marked not stored: 3.2 to 3.5
   sigma at face value below 0.9743 +- 0.0034 (Planck, ACT DR6 and DESI, as read on the HTML page of
   arXiv:2511.06640v2) and that source's own "about two" for a direct fit.
7. Lay and technical: the first heat is hotter "if it thermalises at once (argued)"; Reading and proof say
   "argued; thermalisation is not examined". Reading: "(R) had twelve stored results in its future cone before
   this result and the one on a decay through the shared metric were filed".
Also updated: E2's references to E1's old clause (iv) now point to E1's clause (iv) for the proved part and to
its Reading for the oscillating phase and the constant c.

## Not changed
No numbers changed. No existing store file outside the two entities was touched. E3's new id was already in
place in both entities.
