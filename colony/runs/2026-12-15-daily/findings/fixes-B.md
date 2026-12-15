# Fixes B, run 2026-12-15-daily (fix round after the blind referee R1)

Fixer: Claude Fable 5.2. Rulings followed: colony/runs/2026-12-15-daily/FIXROUND.md. Referee report:
colony/runs/2026-12-15-daily/verify/R1.md, sections E2 and E3. Versions stay 1, no amendments entry, ids
unchanged. No fix was rebutted. Only colony/runcheck.py was run (under flock /tmp/gate-1.lock).

## E2. synthesis.delay-maps-across-a-plane-fronted-field-see-the-profile-and-its-fourth-derivatives-only

F1 APPLIED. Formal, Hypothesis (DL): the locality sentence added as worded (dependence on the Taylor expansion
   at b through the homogeneous harmonic parts; no dependence on the front function or the frequency except
   through constants of the theory). Followed through: clause (iv) now says the formula is proved for harmonic
   polynomials and holds for a profile harmonic near b only by the locality clause of (DL), "which is then a
   hypothesis"; the proof of (iv) no longer extends by fiat (it says the extension is the locality clause and
   a hypothesis); the one-liner, the technical level, the extraction note and the Limits name locality.
F2 APPLIED. Formal clause (i): the two sentences added as worded, with "among these displacements" inserted
   before "only a constant remains free" (the clause proves it for the displacements it constructs, not for
   all). Proof of (i): three lines added (X_2 grows linearly behind the front; if f and f + 2g have the same
   logarithmic behaviour up to a constant and a vanishing term, the linear part of g vanishes). Reading: the
   sentence replaced as worded, plus "the reference is another impact parameter, not the flat background".
   Lay paragraph 3: replaced as worded. Technical paragraph 3 and the extraction note conditioned the same way.
F3 APPLIED. Lay paragraph 2 as worded.
F4 APPLIED as ruled. derivations[].uses is now []; the first-order theorem is in lineage.motivated_by; the five
   premise() calls and the import of tp_premise are removed from check.py; the formal Setting is
   self-contained (frame and reciprocal frame, k, m_1, m_2, the two maps, the pairing
   <n, n'> = sum_a n(e_a) . n'(e^a) with the values 2, 2, 0, first-order fields and displacements), with the
   theorem named "for comparison only; no clause below uses it". The proof's preliminaries now compute the
   three values of the pairing directly. No clause labelled proved needs a proved clause of that theorem: (i)
   is an identity for the map Delta defined in the Setting; (ii) rederives the rotation by twice the angle;
   (iii) to (v) use only the definitions. So the pin is not kept, and the past cone of the entity contains no
   postulate and no other entity (to be confirmed by the orchestrator's cone run).
F5 APPLIED. Title: "Rotation-covariant delay maps on the profile of a plane-fronted field" (69 characters).
   Formal (iii) heading: "proved; elementary representation theory of the rotations of a plane".
Verdict wording (orchestrator's ruling) APPLIED at every level: formal Reading (opening "Verdict." sentence,
   and "nothing here excludes model D or any other model" in the paragraph on the requirement), technical,
   lay ("rules out no theory, the series' own alternative model among them"; "uses that against such
   modifications" in place of "to rule such modifications out"), one-liner, extraction note (verdict sentence
   first; "it does not exclude model D or any other model"). No sentence says or implies an exclusion.
The four-dimensional statement of Camanho, Edelstein, Maldacena and Zhiboedov: KEPT, marked. I did read that
   part in the session, but only as a summary produced by the fetch tool of characters 300000 to 400000 of the
   ar5iv page, never the paper's own text. The note now says "read in this session only through summaries ...
   none of it was checked against the papers' own text", attributes the four-dimensional statement to "the
   summary of the four-dimensional part", and adds "this was not verified against the paper and is not used".
   The Reading's sentence is reworded the same way ("read only through summaries, which report a correction
   of this form; that was not verified against the paper and nothing here rests on it"). The Gao and Wald
   sentence is marked "as summarised".
Files changed: entity.md (title, derivations, lineage, note, formal, technical, lay, one-liner),
   proof-main.tex (preliminaries, (i), (iv)), check.py (premise calls and import removed; no check logic
   changed). coverage.yaml unchanged.
runcheck: 5 of 5 PASS, premises touched: [] for each.

## E3. synthesis.unseen-form-at-four-modes-kept-by-copies-and-split-preserving-maps-shown-by-one-reflection

F1 APPLIED. Formal (iii) heading as worded; Reading "it holds for every c, for one c or for none".
F2 APPLIED. Reading "Among the conditions examined here, a sign condition ..."; extraction note "(among those
   examined, a sign condition on an element that is not balanced)".
F3 APPLIED. Reading: the sentence replaced as worded (hypothesis not decided by any stored premise examined
   here; none listed by id and version, so no independence statement; if every self-adjoint rational
   idempotent labels a record, Pi_+- does and |c| > 1 is excluded). Extraction note: "examined here". The
   same phrase in the Reading's paragraph on the scalars ("any stored premise found") changed to "examined
   here" for consistency.
F4 APPLIED. Lay paragraph 3 as worded (one of two particular operations).
F5 NOT APPLIED, as ruled. See "Next steps".
F6 APPLIED. Formal (i) ends with the corollary sentence as worded.
Files changed: entity.md only. proof-main.tex, check.py, coverage.yaml unchanged.
runcheck: 8 of 8 PASS.

## Findings file
attack-B.md, K2.5: the run's verdict for the idea corrected to the referee's wording (my first wording said
"model D excluded under named hypotheses", which the filed entity does not support).

## Next steps
- (E3, the referee's optional F5, not stored.) Over the rationals every map of the generating space that
  commutes with the adjoint preserves the two halves of the split and is a product of reflections in them, so
  clause (iv) would cover every unitary quasi-free map and "no unitary quasi-free map separates the
  functionals from the trace" would follow. The step "every rational orthogonal map is a product of
  reflections" is the Cartan-Dieudonne theorem; the store holds a Witt extension theorem as an import
  (conformal.witt-extension-theorem) but I did not check that it gives this. Either prove it for the two
  definite four-dimensional rational spaces (induction on the dimension, one reflection per basis vector, as
  in the stored proof for every size from four) or import it; then add the sentence to the technical level
  and to clause (iv).
- (E2.) Prove or refute (DL) for the stored first-order theory with a conserved quadratic self-source,
  locality included (the eikonal step, with the delta'(u) term); compute the Einstein cross term in the
  normalisation of the unfiled model D computation; only then is any statement about model D possible.
- (E3.) A list by id and version of the stored premises that speak of values, each evaluated on the family,
  is what an independence statement needs; the table in attack-B.md is a reading of one-liners, not that.

check4: pending (orchestrator)
