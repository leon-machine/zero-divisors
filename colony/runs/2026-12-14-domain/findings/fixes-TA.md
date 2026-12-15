# Fix round, TA: synthesis.tube-points-as-splits-central-rotation-adjoint-boundary-and-de-sitter-horizon-algebra

Referee R1: SOUND WITH FIXES. Every fix applied in place; none rebutted. Version stays 1 and the clause
numbering (i) to (viii) is unchanged; clauses (ii) and (vii), which the other entity pins, keep their
statements ((vii) gained only a parenthetical citation of the stored x = 0 case).

| fix | what changed | where |
| F1, clause (iv) count | the false sentence "one, respectively three, parameters are fixed among eight" replaced by the referee's text (one null pair leaves four of eight free, the foot fixed at the origin and y free; two pairs leave three); the preceding sentence now says "three further free parameters ...: four in all" | entity.md formal (iv) |
| F2, the Reading | "component = sign of the conformal energy" now holds "with the stored reading of the Hilbert space's unit I_4 as -I_7 on the module", named as a further sign and not a consequence; the attachment result is cited by id in words (no claimref, no pin, so its premises J3 and (Q) do not enter the cone) | entity.md formal Reading |
| the signs, every level | three independent signs stated: the component s_0 (= flag bit on a conjugate pair, proved), the family sign s_1 s_2 (proved independent, stored), the reading of the Hilbert unit; the (N+) orientation, eta and Z against -Z in C_pi are the component times the reading, a stored reading of units and not a theorem; E = n_0 ^ n_inf fixed by the embedding, not one of the three; Rule 2 not in the family; the flags result's argued clause settled in part only. No level says "one bit" (grep: no hit) | formal (v) and Reading; technical (both paragraphs); lay; proof (v); extraction note |
| F3, technical | the referee's two insertions verbatim, plus a clause-by-clause sentence with the stored ids: (i) is positive-structure-is-twistor-form (iii) in classical form; (ii) stored over the origin (positivity result (i), natural-scale result (i), the imported Luescher-Mack Fact); (v) restates the flags result (ii) to (iv); (vii) at the origin is the natural-scale result (i) | entity.md technical |
| F4, lay | "one question" now "for the six-direction algebra of conformal geometry (not for the mode algebras ...)"; "The geometry of this correspondence is classical"; the temperature sentence replaced by the referee's; a sentence listing the stored parts with their ids and what is new | entity.md lay |
| F5, Luescher-Mack | cited as the stored imported Fact by id, not "from memory"; the type IV domain stays prior art from memory | entity.md extraction note, technical |
| F6, new pin | synthesis.positive-structure-and-natural-scale-actions-do-not-select-the-almost-einstein-scale@4 added to uses; cited with \claimref in formal (vii) and in the proof of (vii) at the step it covers (x = 0, y along e_0); premise() call added to check_de_sitter_central_rotation_is_the_compact_generator_of_the_horizon_algebra with two new exact lines (Re X at I_7 3 e_0 equals n_0 + (9/2) n_inf = (9/2) I_Lambda at Lambda = 4/3 = 12/9; Im X = 3 e_0); "the standard lemma for the covering group of SL(2,R)" added to formal (viii), technical, proof (viii) and the note | entity.md, proof-main.tex, check.py |

Correction to my own findings (attack-TA.md, section 6 (C) and K3): I wrote one chain "component = ... = the
(N+) orientation = eta" with the last link "argued". The referee's tie-break is binding: the last link is not
an argued equality but a separate sign, the reading of the Hilbert unit (the attachment result's choice of
quantisation), so there are three independent signs, not two. The premise (T2) of my section 8 should read:
the component AND the reading of the unit are two data. The ledger count is unchanged.

runcheck: `python3 colony/runcheck.py store/claims/<id>/check.py`: 8 of 8 PASS.
check4: pending (orchestrator). tp.lint, tp.checkone, tp.mutants: not rerun (orchestrator).
Note for the orchestrator: the new pin's holds-given is empty (checked in the attack round), so the cone stays
free of non-foundation postulates. The lay level now contains entity ids in parentheses, as the fix list asked;
if lint objects to ids in the lay level, move that sentence to the technical level.
