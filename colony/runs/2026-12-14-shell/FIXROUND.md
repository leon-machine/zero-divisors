# Fix round, run 2026-12-14-shell

The blind referee's report is colony/runs/2026-12-14-shell/verify/R1.md. Verdicts: all three entities SOUND WITH
FIXES; the Reading of the third is OVERSTATED. Read the whole report for your entities: it gives the exact
fixes, with replacement wording.

Rules (BRIEF.md, role: fixer; POLICIES.md section 2):
- Apply every fix in place in your own entity folders under store/claims/. Restate at every level (formal,
  technical, lay, one-liner, proof) where a fix touches a statement. Rebut only with a computation.
- Run ONLY `python3 colony/runcheck.py store/claims/<id>/check.py`. Never check4.py, tp.lint, tp.checkone,
  tp.mutants, validate_draft or `tp check`: the orchestrator reruns the gates centrally and returns failures.
- Every pinned premise stays cited with \claimref in proof-main.tex where it is used; a pin that a cut leaves
  unused is removed with its premise() call. Checks keep exact pinned values.
- No git state changes; no edits to any existing store entity, store/open_problems.yaml or
  store/conventions.md; no assumes edges, imports or postulates; no spawning; no killing processes.
- Write colony/runs/2026-12-14-shell/findings/fixes-<your-name>.md: each fix, what changed and where, any
  rebuttal with its computation, and "check4: pending (orchestrator)".

## TA: entities 1 and 2
Entity 1 (synthesis.mass-shell-as-the-zero-divisor-locus-of-the-momentum-symbol-types-n-and-p-and-the-powers-of-
one-line):
- state in clause (iii), the one-liner, the lay and the technical levels that the type depends on the
  presentation (type P for k - m in Cl(1,3); type N for k + m e_- in Cl(1,4)), and that the invariant is the
  stabiliser; it is now only in (vii) and the Reading;
- rename the clashing symbols (L_k for both the curvature line and the incidence line; L_X also left
  multiplication; I_5 reused in (vii) for I_4 e_- with square +1);
- technical: "identifying that unit with +-I_4" becomes "ideals on which I_5 acts as -+I_4" (two units are
  never identified);
- lay: the spinor line is one vacuum on a point's incidence line, not "the same object";
- move the dictionary sentences of (vi) to the Reading;
- clause (iv): cite rungs.fact-null-momenta-invite-one-rung, and cite as stored (not new) the curvature line
  as the square of the photon line and the no-go for null momenta;
- name the thirteen postulates that enter the past cone through the curvature theorem's pin of the first-order
  theorem, as entering through clauses not used here.
Entity 2 (synthesis.witt-structures-at-a-null-momentum-give-anticommuting-pairs-and-no-canonical-commutator):
the referee finds that its clauses (i), (iv), (v), (vi) repeat entity 1, the stored
field-theory.no-canonical-commutation-relations-tower, the stored totality and rungs Facts and the stored
quasi-spin theorem, and that only (ii) and (iii) are new. Orchestrator's decision: keep it as a separate, short
entity that holds only what is new.
- keep clauses (ii) and (iii) as the theorem; reduce (i), (iv), (v), (vi) each to one sentence that cites the
  stored result or entity 1 for it (no restated proof, no duplicated check; keep a check only where it tests
  (ii), (iii) or the stated scope); renumber only if the result reads badly otherwise, and say so in your
  fixes file;
- the "no number-valued commutator" statement at its true scope: an identity of elements, for real values in
  every Cl(p,q), for span{1, I_4} values on even elements only, with the qualifier
  [e_0, e_1e_2e_3] = 2I_4 for odd elements; helicity two is shown for the specific w, w* only: say so;
- cite the stored quasi-spin theorem's clause (ii): helicity-zero normal pair modes are canonical on edge-clean
  vectors, so the statement stands next to the one canonical case the store holds;
- state the normalisation n_0 . n_inf = +1 behind Y(k) = n_inf/2 - k, and that the stored texts write the same
  point as [k + n_inf/2] in the other normalisation;
- lay: say this is standard; name the fifteen postulates in the past cone as entering through unused clauses;
- title and one-liner to match the reduced content (title at most 90 characters; the id stays).

## TB: entity 3
(synthesis.reciprocal-on-points-acts-on-free-first-order-fields-exactly-at-zero-mass-whatever-the-type-of-the-
symbol)
- the Reading is OVERSTATED. The referee checked that the one-sided map K sends massless solutions of every
  grade to solutions (a constant vector field among them), so clause (v) shows only that the type does not
  fix the grade-preserving form. Replace the conclusion about the sentence of the run's clause (E) by the
  referee's wording, at every level and in the title if the title implies more: "a reading; the type enters
  no proof (homogeneity does); not supported as an explanation, not refuted as a correlation";
- clause (ii): "exactly when m = 0" holds for K^+ and K only: say so;
- the note's claim of a "conformal-algebra action that the stored comparison lacked" is overstated: reword to
  what is proved (the inversion acts on every smooth solution, where the stored clause held it for constants);
- technical level: name the Kelvin transform and Bateman-Cunningham as the classical prior art (from memory,
  flagged), and label the positive clause as the classical inversion restated;
- "extends clause (viii) of the stored curvature theorem" is a decision for the maintainer: say it in your
  fixes file, not as a claim about the stored entity.
Also add to your fixes file, as a proposed maintainer edit and not in the store, the trace identity
h tr(NM) = tr(W[M,N]) with its hypotheses, as a clause for the stored quasi-spin result.
