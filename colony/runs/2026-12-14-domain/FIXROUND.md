# Fix round, run 2026-12-14-domain

The blind referee's report is colony/runs/2026-12-14-domain/verify/R1.md. Verdicts: both entities SOUND WITH
FIXES. Read the whole report for your entity: it gives the exact fixes, with verbatim replacements.

Rules (BRIEF.md, role: fixer; POLICIES.md section 2):
- Apply every fix in place in your own entity folder under store/claims/. Restate at every level (formal,
  technical, lay, one-liner, proof) where a fix touches a statement. Rebut only with a computation.
- Run ONLY `python3 colony/runcheck.py store/claims/<id>/check.py`. Never check4.py, tp.lint, tp.checkone,
  tp.mutants, validate_draft or `tp check`: the orchestrator reruns the gates centrally and returns failures.
- Every pinned premise is cited with \claimref in proof-main.tex where it is used, with a premise() call in
  each check function that relies on it; checks keep exact pinned values.
- No git state changes; no edits to any existing store entity, store/open_problems.yaml or
  store/conventions.md; no assumes edges, imports or postulates; no spawning; no killing processes.
- Write colony/runs/2026-12-14-domain/findings/fixes-<your-name>.md: each fix, what changed and where, any
  rebuttal with its computation, and "check4: pending (orchestrator)".

## The signs (both fixers: the referee's tie-break, binding on both entities' wording)
Three independent signs, computed exactly by the referee: s_0 (the tube component, equal to the flag bit on a
conjugate pair: proved); the family sign s_1 s_2 (proved independent); and the reading of the Hilbert unit,
eps. The orientation assumed in (N+), the sign eta and the component of C_pi equal s_0 times eps. The frame
convention E = n_0 ^ n_inf is fixed by the embedding and is not one of the three. The sign of Rule 2 is not in
this family. The link from the tube component to eta is a stored reading of units, not a theorem. The argued
clause of the stored flags result is settled in part only. No level of either entity may say "one bit".

## TA: entity 1
(synthesis.tube-points-as-splits-central-rotation-adjoint-boundary-and-de-sitter-horizon-algebra)
- clause (iv): the count sentence "one, respectively three, parameters are fixed" is false. One null pair
  leaves four of the eight parameters free; two pairs leave three. Use the referee's replacement;
- the Reading's "component = sign of the conformal energy" holds only under the attachment's reading of the
  unit (I_4 as -I_7), a separate sign: say so, and restate the sign story as above at every level;
- technical and lay levels: say that clauses (i), (ii), (v), (vii) are stored results or the textbook
  statement, with the stored ids;
- lay: "the two open questions are one question" holds for Cl(2,4) only, up to the component; not for the
  mode algebras outside it;
- the Luescher-Mack Fact is stored: cite the stored Fact by id, not "from memory";
- pin synthesis.positive-structure-and-natural-scale-actions-do-not-select-the-almost-einstein-scale@4 for
  clause (vii) at x = 0, cited where used, with its premise() call.

## TB: entity 2
(synthesis.zero-conformal-energy-vector-is-invariant-and-names-no-tube-point)
- its past cone holds four postulates that no hypothesis names (the J3 joint, the quasi-freeness premise (Q),
  indifference, the tube-point clause), entering through the pins of the de Sitter tube-point result and the
  attachment result: name them in the entity as entering through clauses not used here, or, better, drop a
  pin whose only use is a citation and cite it from lineage if the proof does not need it;
- clause (iii) duplicates clauses (ii) and (vii) of entity 1: pin entity 1 at its version 1 for it and cut the
  duplicated statement to a citation (entity 1 does not pin yours, so no cycle);
- the Luescher-Mack Fact is stored: cite the stored Fact by id, not "from memory";
- add the remark that the proof holds for the universal cover as well;
- the sign story as above wherever the entity speaks of orientations.
