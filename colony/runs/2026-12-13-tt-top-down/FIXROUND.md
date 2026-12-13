# Fix round, run 2026-12-13-tt-top-down

The blind referee's report is colony/runs/2026-12-13-tt-top-down/verify/R1.md. Verdicts: all three entities
SOUND WITH FIXES. Read the whole report for your entities: it gives the exact fixes, with replacement wording.

Rules (BRIEF.md, role: fixer; POLICIES.md section 2):
- Apply every fix in place in your own entity folders under store/claims/. Restate at every level (formal,
  technical, lay, one-liner, proof) where a fix touches a statement. Rebut only with a computation.
- Run ONLY `python3 colony/runcheck.py store/claims/<id>/check.py`. Never check4.py, tp.lint, tp.checkone,
  tp.mutants, validate_draft or `tp check`: the orchestrator reruns the gates centrally and returns failures.
- No git state changes; no edits to any existing store entity, store/open_problems.yaml or
  store/conventions.md; no assumes edges, imports or postulates; no spawning; no killing processes.
- Write colony/runs/2026-12-13-tt-top-down/findings/fixes-<your-name>.md: each fix, what changed and where,
  any rebuttal with its computation, and "check4: pending (orchestrator)".

## TA: entities 1 and 2
Entity 1 (synthesis.free-first-order-gravitational-curvature-is-the-helicity-two-field-with-one-line-per-null-
momentum):
- name that the first-order curvature is a constant-coefficient second-order operator in h (used, not shown);
- narrow "nothing else" to plane waves, or to superpositions whose Fourier transform vanishes near k = 0 (the
  polynomial solutions of clause (vii) sit at k = 0);
- replace "sigma = -1, computed at samples" by the referee's general proof;
- drop the unused premise("hawking.imported-penrose-transform") call from the count check (and the pin, if
  nothing else uses it; if the statement still names the Fact, keep the pin and use the premise where it is
  named).
Entity 2 (synthesis.premise-tt-reduced-to-free-field-states-of-positive-norm-on-the-free-first-order-curvature):
- the lay sentence "everything except the first step" overclaims: use the referee's replacement;
- formal (vii): "(AF) is strictly stronger than (TT) as stored";
- "commutator with constant 1": the 1 is the normalisation already in (AF1); what is forced is the sign eta;
- technical: "once locality, covariance and a cyclic vacuum are required, (TT) contains no choice beyond ...";
- clause (iv): name translation invariance (forms diagonal in momentum);
- the quoted wave-stress formula: add the parametrisation qualifier;
- pin synthesis.free-fields-at-every-helicity-locality-the-sign-of-the-form-and-the-soft-source@1 and cite its
  clause (ii) for the bracket at degree 4 and its clause (iv) for the exchange sign; cut what then only
  duplicates it (keep the degree-4 sum as the product of two photon sums, which is yours);
- formal (vii) or the extraction note: say that the past cone holds seventeen stored postulates that enter
  through clauses not used here (the four foundation postulates, the Krein-form premise, and twelve through
  the burst-ratio clause of the first-order theorem), and that Premise (TT) is in no past cone.

## TB: entity 3
(synthesis.free-fields-at-every-helicity-locality-the-sign-of-the-form-and-the-soft-source)
- lay: "proved for every spin" becomes "for every degree of the sum"; "only spins up to two can be emitted at
  all" becomes the referee's wording (under the pole form, in a collision of two kinds);
- clause (iii): name the hidden hypothesis in the clause heading: the soft factor is invariant under the
  rotors 1 + (1/2)kv;
- reword decision (1) as the referee gives it: the stored statistics theorem fixes the particle weight to +1,
  so its "c > 0 when the norm is positive" is true as stored; yours is a clarification, not a correction.
