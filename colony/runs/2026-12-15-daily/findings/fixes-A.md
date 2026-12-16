# Fixes A, run 2026-12-15-daily

Entity E1: synthesis.conformal-action-on-the-free-first-order-curvature-and-the-energy-levels-of-a-tube-point.
Referee verdict: SOUND WITH FIXES (verify/R1.md, F1 to F5). Rulings: FIXROUND.md. All five fixes applied; none
rebutted. Version stays 1, no amendments entry, id and title unchanged.

## Fixes

F1 (applied). entity.md, formal, heading of clause (i): now "(The fifteen generators; proved; standard: the
conformal covariance of the free massless field of helicity two, with weight 3.)". Also one clause added to the
extraction note: "clauses (i) to (vi) are standard representation theory, carried out here on the stored
equation".

F2 (optional; applied by ruling). entity.md, formal, "Substitution of a tube point", after "Only this action on
coefficient functions is used.": added "It does not depend on how the field is written, since substitution is a
homomorphism of the coefficient functions that is linear over span{1, I_4}."

F3 (applied). The label "argued" now follows the helicity assignment wherever a level states it:
- technical, paragraph 2: "once for each sign of t, which are the two helicities (argued)";
- technical, paragraph 3: "the energy is positive on V_{I_4} and negative on V_{-I_4}, the spaces of helicity +2
  and -2 (argued); positive energy on both needs the unit -I_4 on V_{-I_4}";
- one-liner: "the two helicities (argued)"; "one free real constant for each sign"; "the unit -I_4 on the space of
  the sign -I_4, of helicity -2 (argued)";
- extraction note: "the helicity assignment in (iv), wherever a level names the two spaces by their helicities,
  and clause (vii) are argued".

F4 (applied at every level that counts the hypotheses; the title stays, as ruled). The statement everywhere is:
the one-particle part of (SQ) is reduced to (H1) to (H4); (H5), the existence of states, is the rest of (SQ) and
is untouched; (SQ) is not constructed.
- one-liner: "the one-particle part of hypothesis (SQ) is reduced to four named hypotheses (no proper submodule
  of the storey's modules, generation, the units, positivity on all levels) and its Fock part, the existence of
  states, is left as it was; (SQ) is not constructed, and neither (TT) nor (AF) is derived";
- formal (vii): heading reworded ("its one-particle part reduced to (H1) to (H4), its Fock part (H5) untouched,
  nothing constructed"); (H5) taken out of the list of hypotheses of the identification and stated apart
  ("Apart from these four stands (H5) ... (H5) is the rest of (SQ); no construction on fields supplies it, and
  nothing here bears on it"); last sentence: "So the one-particle part of (SQ) is reduced to (H1) to (H4), and
  (H5), the rest of (SQ), is untouched; (SQ) is not constructed; ...";
- technical, last paragraph before the Ledger: "five named hypotheses" replaced by the same statement;
- lay, last paragraph: the four conditions are now each named in plain words, and the existence of states is
  said to be the other half, not touched;
- extraction note: the verdict sentence replaced by the same statement;
- proof-main.tex, (vii): one sentence added, "(H5) enters none of these arguments: they concern the one-particle
  spaces only, and the existence of states is left as it was."

F5 (applied). The whole result is transport-absent, said once where the ledger is stated:
- technical Ledger: "Ledger: the whole result is transport-absent. Clauses (i) to (vi) are ... Clause (vii) is
  also transport-absent: it compares the field-side spaces with the storey of the conformal spinors and uses no
  result of the transport principle.";
- extraction note: the same sentence in short form.
The word "convenient" no longer occurs in the entity.

## Files changed
store/claims/<id>/entity.md (formal (i), the substitution paragraph, (vii); technical; lay; one-liner;
extraction note) and store/claims/<id>/proof-main.tex (one sentence in (vii)). check.py and coverage.yaml are
unchanged: no fix touched a computation, and the referee's three perturbations were all noticed by the check.

## Runcheck
`flock /tmp/gate-0.lock python3 colony/runcheck.py store/claims/<id>/check.py`: 8 of 8 functions PASS (the file is
unchanged since the filing gates). A style scan of the four files for em dashes, the banned words, run and method
names and the registered-test labels finds nothing.

check4: pending (orchestrator). lint, checkone, mutants: pending (orchestrator).

## Carried into the findings (attack-A.md wording that the fixes supersede)
- attack-A.md says "the comparison clause is transport-convenient": superseded by F5, the whole result is
  transport-absent.
- attack-A.md's proposed text for the `known` field of op.gravitational-field-at-null-momentum says "(SQ) ... is
  reduced, not constructed": to be read as "the one-particle part of (SQ) is reduced to four named hypotheses;
  the existence of states is untouched; (SQ) is not constructed", and "the two signs being the two helicities"
  carries the label argued.
