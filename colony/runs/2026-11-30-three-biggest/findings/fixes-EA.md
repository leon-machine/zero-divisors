# Fixes, EA: synthesis.closure-of-the-first-order-gravitational-constraints-with-matter-at-second-order

Referee verdict: SOUND WITH FIXES (verify/referee-E.md, entity 2). All eight fixes applied, at every level they
touch. Nothing rebutted. Status stays proved; the new clause is labelled computed.

| # | Referee point | What changed |
|---|---|---|
| 1 | Without matter closure does not select the normal form | New clause (viii)(f) (computed): rank 29 in 38 constants, kinetic direction and potential with its transport terms close independently, C_0 = R - lambda K + mu U for all lambda, mu. Reading (Premise (TT) paragraph) replaced with the referee's wording. Technical, lay ("given moving matter and at most two derivatives"; "without matter ... a whole family") and one-liner say it. Extraction note credits the reviewer. New check function `check_without_matter_closure_does_not_tie_the_kinetic_term_to_the_potential` reproduces the referee's numbers (29 of 38, null space 9) on my engine. Proof paragraph (viii)(f) added. |
| 2 | Check asserted alpha beta = -g | New `energy_bracket_condition(alpha, beta)` computes the matter part of {C_0, C_0} from `lf_EE()` (the matter's bracket of two energy densities) against alpha(-beta)P[N dM - M dN]. Used in three checks: matter alone (not met at alpha = beta = 0, met at (-1, 1) and (1/2, -2), not at (1, 1)); normal form (the solution meets it; the other sign of the kinetic term solves the linear system and fails it); the vacuum check. A sign flip of {E, E} = P now fails three functions. |
| 3 | Scope of the ansatz | (LOC2) now says: no coupling of pi to the matter's densities, no derivative coupling to the matter. Extraction note records the referee's wider computation (54 unknowns, rank 44, the extra direction identically zero) as the reviewer's, not in the check. |
| 4 | (vii), matter side of the momentum components | Proved for the scalar field in the proof (varpi = d d_0 phi, so d hb^{-1}(e_a).T(e_0) = varpi d_a phi exactly); statement now says both identifications are proved for the scalar field and argued for other matter, Maxwell included. |
| 5 | c = -1 | (vi): "a kind of negative energy density", with r = s/2; "the same weight or not at all". Lay: "or not at all". Technical likewise. |
| 6 | Lay: classical | Added: the calculation is classical; the quantum form with its extra constant terms is not treated. |
| 7 | (ix) | Added: a normalisation identity, not independent evidence for the constant (the form's constant was fixed by (N)). |
| 8 | Literature | Prior-art paragraph and note: Teitelboim 1973 and Hojman, Kuchar, Teitelboim 1976 carry the mechanism, cited from memory, not read; abstracts searched for on 30 November and not obtained. Listed as decision (6): to be read before acceptance. |
| Point 6 | Fit with the sibling entity | New Reading paragraph "Beside the result on the source of the field", by title only, no uses edge: (CON) supplies the first-order source clause (assumed, not derived); (CAN) with closure plays the part of the one-generator hypothesis and derives the response; (vi) excludes the unequal-couplings model (and c = -1 here is not that model at c = -1); (LOC2) excludes the two higher-derivative models; neither result derives the source clause or the derivative bound. |

Gates (flock /tmp/gate-0.lock): tp.lint 0 errors 0 warnings; tp.checkone 13 of 13 pass.
check4/mutants: pending (orchestrator).

Left for Leon: (a) the two mechanism papers are unread; (b) whether (CAN), stronger than (TT), is to be a
premise; (c) import of Farkas and Martinec / Hojman, Kuchar, Teitelboim for higher orders; (d) the record
text of referee point 7 (status stays open) supersedes my proposed text where they differ.
