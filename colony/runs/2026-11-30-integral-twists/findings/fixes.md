# Fix round: synthesis.integral-twists-of-a-window-array-and-the-exact-entropy-at-twist-one-third

Referee verdict: SOUND WITH FIXES (verify/referee.md). All six fixes applied in the entity folder only
(entity.md, proof-main.tex). check.py NOT changed, so mutants was not rerun. Nothing rebutted.

- F1. Proof (ii): the large-r step now names the prefactor difference (pi/r)(B_2(1/2) - B_2(delta)) -> 0.
  Clause (ii) is restated for 0 <= delta < 1, with the zero-mode sentence in the formal level and the two
  ends at delta = 0 worked in the proof (W is the two outer sums of the sandwich; the first end gains the
  constant ln 2).
- F2. Formal (i) and the proof: "the factor of a pair of modes" replaced by "the factor of the n-th term of
  the product in x = e^{-pi r} (the inverted channel, not the array's own modes)"; the proof adds that no
  pairing of modes is meant.
- F3. Formal (i), proof and note: the invariances at twists 1/2 and 1/3 are stored (the antiperiodic-array
  result (i), verified to state f(r) = f(1/r); the parent (ii)); that at twist 1/4 is said to be proved here.
- F4. Formal (iv), technical, lay, one-liner: the value is classical and not new (Weber's class invariant
  at discriminant -24, Ramanujan's g_6^12 = (1 + sqrt2)^2, c = k_6); what is done is the identification with
  the stored array and a proof from the stored Fact. Weber's argument is written tau = I_4 sqrt6 (unit
  principle). Extraction note: what was confirmed against MathWorld in review, and what stays cited from
  memory (Weber 1908, Legendre, the Borweins, unverified); the vague Kronecker remark is dropped.
- F5. Lay: "Why only these pass is not explained; the two lists simply agree."
- F6. Technical: "at the Hawking temperature, each at its own self-dual ratio".
- Caution added to the Reading: B_2 < 0 is only that the conic has a point, so (iii) is the agreement of two
  three-element lists under a definition chosen after the lists were known, thin evidence for any reading.

Gates after the fixes (under flock /tmp/gate-0.lock):
- tp.lint: 0 errors, 0 warnings, 7 info.
- tp.checkone: all 7 checks passed.
- tp check layers 1,2,3,5: "0 error(s), 3 warning(s)" (the baseline's three), no line naming the entity.
- tp.mutants: not rerun (check.py unchanged; last result exit 0, no W413).

Addition to "Decisions for Leon": whether to add reference entries for Weber (1908) and Ramanujan's class
invariants once read; none was added to store/references.yaml.
