# Fixes A, run 2026-12-16-daily

Fixer for E1, E2, E3. Every fix of R1.md (E1, E2) and R2.md (E3) is applied; none is rebutted. Entities stay at
version 1. Only `colony/runcheck.py` was run on the entities (gate lock 0). check4: pending (orchestrator).
lint, checkone, mutants: pending (orchestrator).

## E1. synthesis.storey-helicity-modules-are-simple-and-are-the-tube-point-levels-of-the-free-first-order-curvature
Files changed: entity.md, proof-main.tex, check.py, coverage.yaml. The id stays.
- F1 applied. Title: "Storey helicity modules match tube-point spaces: (SQ) reduced to (H5) and three open
  items" (90 characters).
- F2 applied. (H3) is now "proved relative to stated conventions, its lowest-level step by an exact
  computation" in the extraction note, clause (vii), the technical level, the lay level ("fixes the fourth
  relative to stated conventions") and the one-liner ("the units are fixed relative to stated conventions").
- F3 applied. After "exchanges the two assignments": "(argued: parity is antilinear for I_4 on the values and
  reverses omega; not proved here)"; one sentence added to the proof saying the same.
- F4 applied. Clause (v) carries "standard: the unitarity of the ladder representations of su(2,2), Mack and
  Todorov 1969, Mack 1977, from memory, not used"; technical and lay each have one sentence that (i), (ii),
  (iv), (v) are standard representation theory recorded in the series' algebra.
- F5 applied. (iii)(4): "The maps Phi are given by the lemma (ii), not by an explicit formula; no map from the
  storey's states to the stored mode functions of the attachment is constructed or compared."
- F6 applied. Extraction: "the zero-rest-mass equation checked for 2s = 1, 2 and values at one real point for
  2s = 0 to 4".
- F7 applied. Lay sentence replaced as worded.
- F8 applied. (vii)(c): "fixes by locality, under (AF)".
- F9 applied. Extraction names hawking.joint-j3-s-wave-reduction as entering only through the pin of the
  conformal-energy theorem (version 5) and used by no step, and says the Krein-form premise is in the cone
  through the curvature and tube-point pins and used by no step. All three pins kept (ruling).
- F10 applied. check.py: the lowest-level check now ties the operator on rational fields to the lambda of the
  homomorphism check (for nine bivectors and one polynomial field at each weight, lambda(B)(q W) with
  q = Q(x - I4 e0) computed by both codings agrees and is not zero), and computes the rotation part and the
  translation part once for both signs: 1.4 s alone (was 4.9 s). coverage.yaml updated.
- Optional label: lemma (ii) is now "proved; standard".
- Ruling on the orientation finding: the lay sentence "it is a choice of sign to record" is replaced by
  "whether to record that sign or to change the stored orientation is left as a decision"; no sentence reads
  as a convention adopted.
runcheck: 6 of 6 pass, exit 0.

## E2. synthesis.dirac-line-one-loop-logarithms-at-gauge-parameter-one-and-the-contracted-vertex-identity
Files changed: entity.md only.
- F1 applied. (RD) has a paragraph "Where the unit stands": no imaginary unit is written; the factors of the
  field theory's unit are one coefficient collected in front of each product (on a massive Dirac line the right
  unit of the conventions, not a factor inside the Clifford product), fixed by the tree normalisation; left
  multiplication by I_4 is never used.
- F2 applied. Extraction: the agreement at C = 0 is by the normalisation of (RD); the comparison is of the
  values 1 and 4 with the stored xi and 3 + xi.
- F3 applied. "equivalently (argued in the proof), the part bilinear ...".
- F4 applied. One-liner: "for every matter module with a scalar Casimir value and every mass".
- F5 applied. (iv): "a third reading of the stored value, not a new derivation of b (it uses the stored G_2)".
- F6 applied. One-liner: "a term that vanishes between on-shell projectors"; the same wording in the Reading
  and the technical level ("between the projectors of an on-shell line").
- F7 applied. Lay: "whatever Dirac multiplet is used, coupled through its vector current, and whatever its
  mass"; the sentence on textbook values added to lay and technical.
runcheck: 4 of 4 pass, exit 0.

## E3. renamed to synthesis.stored-contact-term-with-the-unit-against-the-unseen-form-at-four-modes
Folder renamed with `git mv` (the one permitted git command); `id:` changed; no other self-reference existed;
`__pycache__` removed. Files changed: entity.md, proof-main.tex, check.py, coverage.yaml.
- F1 applied. Title: "Stored contact term with the unit against the unseen form at four modes, under (W) and
  (D)" (90 characters). New id as ruled.
- F2 applied. One-liner: "at the first configuration of the stored check"; "dimension 127 there, all
  anti-self-adjoint even elements with equal traces on the two parity blocks (with the phase flows alone: 26
  of the 36 that commute with the two charges)"; ending "the functionals tau_c, |c| > 1, are excluded, and
  (argued, by standard Lie theory over the real numbers) positivity on the rational even subalgebra of four
  modes is reduced to (W) and (D); it is not derived".
- F3 applied. (i): "a quarter of s^2, s = Q(k_1 + k_2) ..., at every configuration that proposition tests; it
  does not vanish at those". Limits: m, the trace 7/4 I_4 and the slope 4/5 are values at the first
  configuration. The optional sentence is added, after a rerun of a copy of verify/R2/r2_configs.py pointed at
  the renamed folder (work/A/r2_configs_copy.py, log work/A/r2_configs_rerun.log): dim g1 = 26 and
  dim g2 = 127 at all six configurations of the stored check.
- F4 applied. (i) Scalars and the extraction note: H has coefficients in span{1, I_4} (m is not rational) and
  is self-adjoint, so it is not itself the generator of a unitary; T and its rotations are rational but are
  obtained from I_4 H only with the unit.
- F5 applied. Reading: Pi = g Pi_+ g^-1 with g = e_1 (I_4 f_2), with the consequence as worded. check.py:
  the identity Pi = g Pi_+ g^dagger (g unitary, Pi_+ idempotent) added to the second check; it holds.
- F6 applied, with the ruling: the conclusion is "non-negative on every x x^dagger, and its restriction to the
  rational even subalgebra satisfies the positivity clause of Premise (P)", labelled argued in the Reading,
  the technical level, the extraction note and the one-liner.
- F7 applied. Lay: both sentences replaced as worded.
- F8 applied. (W) in the wording of FIXROUND.md, followed by "It is applied here to the maps x -> u x u^dagger
  of the whole of a system and its record, u an even unitary of E (coefficients in span{1, I_4}), and to
  functionals linear over the numbers."
- F9 applied. Proof (ii): the derivation with the signs eta, eta' written out; the check fixes eta eta' = -1.
- F10 applied. The \claimref to the ladder-pair result is dropped from the proof (the relations are derived
  from the generators in one line). The rank checks now work on the two parity blocks of the module (8 by 8)
  in place of 16 by 16 matrices: the 127 check takes 2.5 s alone with another computation running, the 26
  check 0.5 s.
- From the referee's point (17), added as a strength: one sentence in the Reading and in the extraction note
  that no record precedes the map, so the value read is not interference across a record.
runcheck: 4 of 4 pass, exit 0.

## Not done, and why
- Nothing rebutted. No new computation changed a stored number.
- B changes the reference to E3 in E4 (ruling); I did not touch E4.
- The findings file attack-A.md still names E3 by its old id and E1 by its old title; it is a working record of
  the attack round and was left as it was.

## Decisions for Leon (unchanged by the fixes; restated where a fix touched one)
- The orientation finding of E1 (the storey's charge is minus the field's helicity under the stored
  orientation) is a finding relative to stated conventions; record it or change the orientation.
- Whether to name (RD) beside (R), and (D) and (W) beside the other hypotheses about records.
