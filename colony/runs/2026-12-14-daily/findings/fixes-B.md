# Fixes B, run 2026-12-14-daily

Entity: synthesis.flag-sector-weights-at-four-modes-linear-and-blind-to-one-form-per-block (E4), version 1
kept, no amendments entry, credit unchanged. Referee verdict: SOUND WITH FIXES (minor). All three fixes
applied; none rebutted.

## Fix 1 (decision, ruled by the orchestrator): (H3) replaced by a pin
- entity.md, `derivations[].uses`: added
  synthesis.flag-sector-frequencies-at-three-modes-are-linear-on-the-even-subalgebra@1.
- entity.md, formal: the paragraph "Hypothesis (H3)" is gone. The definition of a flag-sector weight is now
  stated as Hypothesis (FF_l), "the form for l modes of hypothesis (FF)" of the pinned Theorem (a function of
  the projector, additive within one flag, values in a vector space V over Q), with the sentence that it is a
  hypothesis of every statement about flag-sector weights and is not derived. A new paragraph "The stored
  statement for three modes" matches the definitions as the referee asked: the pinned Theorem's mode w is
  the annihilator a = (u - u')/2 here, a + a^dagger = u, a - a^dagger = -u', n_a = (1 - b)/2, orthogonality
  of modes is the same condition, so flags, atoms and sectors coincide and (FF_3) is its (FF); its clauses
  (ii) and (v) are named as what is used.
- Clause (iv): label now "proved, given (FF_4), with clauses (ii) and (v) of the stored statement for three
  modes"; "assume (H3)" removed.
- Reading: the paragraph "What (H3) is" removed; "given (H3) and that lemma" -> "given that lemma"; Limits
  now say that context-independence and the availability of every rational flag are in hypothesis (FF_4).
- technical, lay, one-liner: (H3) replaced; the one-liner names hypothesis (FF_4) as assumed and says the
  proof is by the stored statement for three modes. The lay level says plainly that the additivity and the
  one-frequency-per-pattern condition are assumed and not derived.
- extraction note: (H3) removed everywhere; the decision "whether (H3) is to be taken from a stored result"
  removed; the hypothesis named is (FF_4).
- proof-main.tex, Step 2: "(H3)(b)" -> clause (v) of \claimref{the pinned id}, with the matching of
  definitions in one parenthesis; "(H3)(a)" -> clause (ii) of that Theorem.
- check.py: premise("synthesis.flag-sector-frequencies-at-three-modes-are-linear-on-the-even-subalgebra")
  added in the two functions that rely on it (the check that a mode cuts a block into two null four-spaces,
  where the pinned statement is applied, and the check that the complement of a mode is similar to three
  modes); the module docstring says where the stored statement is applied.
- coverage.yaml: the `omits` of those two functions now say that the statement for three modes is a pinned
  premise and is not recomputed, and that (FF_4) is a hypothesis and is not checked.
Dependence on E3's own fix: clause (v) of the pinned entity already reads, on disk, with values in a vector
space V over Q, which is what Step 2 needs.

## Fix 2 (nit): the homomorphism of Step 2 without a matrix; outside_ga removed
- proof-main.tex, Step 2: the two-by-two matrix is gone. S is an isometry of (V_3, cQ) onto (W, Q) and
  extends to a homomorphism of Cl(V_3, cQ); the even subalgebras of Cl(V_3, Q) and Cl(V_3, cQ) are
  identified by c^{-k} on blades of grade 2k (one line: c^{-k} c^{-k'} c^{r} = c^{-(k+k'-r)} for r common
  factors), so xy -> xy/c; phi is the composite, phi(xy) = S(x)S(y)/c.
- entity.md: the `outside_ga` declaration removed, as the referee proposed. Not verified by lint here (the
  fixer may not run it); if the central lint asks for the declaration (E609), restore the three lines from
  the previous text.

## Fix 3 (nit, house style)
- entity.md, extraction note: "Kill conditions registered before computing:" -> "Tests fixed before
  computing:". No occurrence of "kill condition", of the labels K1.1 to K3.4, or of agent, run or method
  names in entity.md, proof-main.tex, check.py or coverage.yaml (grep; the credit line "source: run
  2026-12-14-daily" is the credit format RUN.md prescribes and is kept).

## Not changed, for the orchestrator
- Ledger: the text says transport-convenient, the build says absent (referee's table). No ruling for E4 in
  FIXROUND.md, so the text is unchanged; if the two are to agree, change "transport-convenient" to
  "transport-absent" in the technical level and the extraction note (the proof uses no transport result).

## Files changed
store/claims/synthesis.flag-sector-weights-at-four-modes-linear-and-blind-to-one-form-per-block/
entity.md, proof-main.tex, check.py, coverage.yaml.

## Check
flock /tmp/gate-1.lock python3 colony/runcheck.py store/claims/<id>/check.py: 7 of 7 functions PASS; the
new premise is touched by the two functions named above.
check4: pending (orchestrator). lint, checkone, mutants: pending (orchestrator).
