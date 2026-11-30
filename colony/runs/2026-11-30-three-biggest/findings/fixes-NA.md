# fixes-NA (fix round, run 2026-11-30-three-biggest)

Entity: synthesis.audited-scale-relations-under-the-rescaling-that-moves-n-at-fixed-g. Referee verdict: SOUND
WITH FIXES (coverage overstated). Every fix applied; nothing rebutted. check.py is unchanged, so the mutation
result of the attack round still describes it. Gates (lock 0): tp.lint 0 errors, 0 warnings; tp.checkone 6 of 6.
mutants: pending (orchestrator).

| point | what changed | where |
|---|---|---|
| F1.1 coverage | "with every formula of the listed classes read" replaced by the exact account: unique forms of the table (381), the relations with a sum (244), the record values and the seven of (iv) read one by one; the field equation with a free source (158), Lambda or H alone (503), other uses (127) sorted by heuristic and not read one by one; 13 of 74 postulates read in full, 13 more at every symbol context, the rest by one-liner. Added: the audit missed one joint consequence (the vacuum value as a source), whose statements lie in the heuristic class. | formal (vii), technical, lay, extraction note, proof |
| F1.2 conclusion and one-liner | Conclusion now: "no audited stored formula fixes N or makes it a function of another registered number; the bounds found (clause (v), and the upper bound of the companion result (iii)) rest on hypotheses that are not premises". One-liner: "argued, on an audit of formal-level formulas (not proofs, words, or joint consequences), for the rest; the two bounds found rest on hypotheses that are not premises". No level now says that nothing stored bounds N. | formal conclusion, one-liner, technical, lay, extraction note (kill conditions) |
| F1.3 the rank | Added that the independence of xi and M_R is immediate (each enters one row with a private partner), that their connection to the scales is the relation with a sum, and that the content is the exact family of (i) and (iii), not the rank. | formal (ii), technical, proof (ii), extraction note |
| F1.4 general W | Added: dV*/dQ = W'(N*) Q/N*; one constant serves an interval of norms only if W' vanishes along the vacuum, which forces m_h = M_Z, m_pm = M_W; otherwise the family in H is a family of actions. Proof added (envelope argument and the stored mass formulas of clause (4)). "In the pure D-term branch" added to the proved conclusion and the one-liner. | formal (iii), conclusion, one-liner, technical, lay, proof (iii), extraction note |
| F1.5 closed form once | The displayed closed form and its derivation removed from the formal level and the proof; text reference to clause (iii) of the companion result (no uses edge, since it is unmerged). What (iii) needs is kept with a two-line proof that does not use the closed form: on the boundary V_D is a function of m and the level alone. The check still computes the value in the models. | formal (iii), proof (iii), extraction note |
| F1.6 lay | Added that the toy universes have a Higgs-like particle exactly as heavy as the Z, which observation excludes. | lay |
| referee's caveat on the check | Recorded in the extraction note: most of the 93 evaluations confirm a definition against its restatement; the testing parts are the Cl(3,5) norms, the minima, the vacuum value and the ranks. | extraction note |

Title unchanged (it names the audited relations and makes no claim of freedom). Status proved kept: what the
formal level asserts as proved is clauses (i) to (iii) for the listed relations, each proved in the entity;
(iv), (v) are labelled computed, (vi) stated with its argued part labelled, (vii) and the headline argued.

Left for Leon:
1. The companion entity is cited by text reference only; once both are merged the maintainer may add the uses
   edge for the vacuum value.
2. The audit's residue (788 formulas not read one by one, proofs, relations in words, joint consequences) as an
   attack item on op.the-number-n; the referee's point stands that the one joint consequence found lay there.
3. Counting rules, selection claim, global pair and the restatement of the six claims remain open; the problem
   is partial, not settled.
4. Which rate Premise (N) registers, and whether the constant of the added invariant is a third input.

## Store-level gate (after the second pass)
- E307 (rests on both hypothesis (U) and Premise (EW)): the `uses` list is cut to what the proofs rely on:
  synthesis.rung-field-d-term-action-and-tree-masses-on-the-lift-locus@6, synthesis.rung-field-on-the-lift-locus@5,
  synthesis.imported-einstein-cartan-matter-coupling@1, standard-model.imported-frozen-point-dictionary@9,
  synthesis.trace-anomaly-leaves-no-exact-radiation-field-at-a-tame-wall@1 (clause (v) only). The twenty stored
  results whose formulas are audited in the table and in clause (iv) are cited in the text with no edge; the
  extraction note says so. premise() calls in check.py reduced to the same five (no other change to the checks).
- W215: each of the five is cited with \claimref in proof-main.tex where it is used; the weight relation of
  (iii) is now derived from the frozen-point dictionary, not from an audited result.
- W222: "the Dirac matrices fixed" reworded to "the Dirac mass terms fixed" (they were mass matrices of the
  seesaw, not matrices standing for vectors).
- Result: tp check --layers 1,2,3,5: 0 errors; no warning on this entity (the three warnings left in the run
  are on other entities: two W503, one W501); one info I213 (subject of its neighbours). lint 0 errors, 0
  warnings; checkone 6 of 6. mutants: to be rerun centrally, since the premise() lines changed.
