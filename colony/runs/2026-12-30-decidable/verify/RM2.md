# Referee RM2: decisions D3 and D4 (the conformal reading)

Verdicts formed from the store (`git diff 86523db`); maintainer-M2.md and records-M2.md read for the list of entities.
My scripts: `verify/RM2/recompute.py` (exact), `stage.py` (floats), `mut.py` (perturbed checks). `tp.checkone` passes on
the seven version-raised entities and on the running result. All 12 perturbations of the new four-couplings check and
all 3 of the new capacity line fail as they should. (A first pass showed two false survivors, a stale bytecode cache;
rerun with a fresh cache per mutant.) No store edit made.

## Verdicts
| Entity | Verdict |
|---|---|
| four-couplings v2 | SOUND WITH FIXES (F1, F2) |
| attachment-modules v5 | SOUND |
| no-single-curvature-coupling v2 | SOUND |
| capacity-and-sakharov v3 | SOUND WITH FIXES (F3) |
| heating-coefficients v2 | SOUND WITH FIXES (F4) |
| end-of-stage v2 (conjectured) | OVERSTATED in one sentence; fixes F5, F6, F7 |
| de-sitter-rate v3 | SOUND WITH FIXES (F8) |
| d-term-level-free v1 | WRONG in one item of clause (iii) at the stored reading, still inside a `proved` formal level (F9) |
| bound-on-derivatives v1 | OVERSTATED: the dated note misses what (Nat) does at 1/6 (F10) |
| dark-matter.seeding-gravity-floor v6 | WRONG in one sentence of the dated note (F11) |
| dark-matter.coefficients-floors v7 | SOUND WITH FIXES (F12) |
| running result, stage theorem, trace-anomaly theorem and its note, plateau, pair production, tree-level tilt, Krein quartet, series-content | SOUND (notes only) |
| record op.curvature-coupling-across-subjects | SOUND WITH FIXES (F13) |
| records op.einstein, op.qft-structural-inputs, op.descent | SOUND |
| MISSED: decay-through-the-shared-metric; op.qft-bosons-and-the-rung-field; first-order-field-with-one-scalar (technical) | F14, F15, F16 |

## Decisive points
1. **B: confirmed.** From the a_1 coefficients: scalar 1 - 6 xi, Weyl 1, vector alpha - 5. Gauge parameter one
   (either cut-off): 16 n_g - 40 at the tree reading, 16 (n_g - 3) at the conformal point; 8 becomes 0 at three. Landau,
   heat kernel: -4 becomes -12, no integer zero. xi_m, xi_8, xi_9 do not enter (tested at nonzero values).
2. **Three generations: not overstated.** Every level says decision, gauge parameter one, and that nothing stored asks
   B = 0. The zero follows from the chosen coupling: it sits at n_g = 3 - (1 - 6 xi)/2, so xi = 0 gives 5/2, xi = 1/3
   gives 7/2.
3. **Matching: all uses found (series-content (iv), bound-on-derivatives (b), d-term (iii)), not all repaired.** F9, F10.
4. **End of stage: recomputed with my own transfer integration.** c_R = 1.1063. xi = 0: N_0 = 53.873, T_r = 7.03e9 GeV,
   9.64 caps. Conformal, s = 0.0070 / 0.029: N_0 = 52.71 / 52.94, T_r = 2.15 / 4.35e8 GeV, 0.295 / 0.596 caps,
   n_s = 0.9621 / 0.9622. All inside the stated brackets. The underived bracket is named at the formal, technical and
   lay levels and in the records, not in the one-liner (F6).
5. **Counter-model:** said to be removed by decision, at one loop only, independence statement intact. Correct.
6. **Adopted reading as a decision:** stated as such wherever it appears.
7. **Heating: confirmed.** c/pi^3 = 4552621/248832000, c = 0.56729, lower by exactly 5120/4557741; floor lower by 0.028 %.
   Also confirmed: Euler weights 1008 and 1016, 7/40 and 127/720; f_0 - 1 = -1.70e-33.

## Fixes
- **F1 (four-couplings, "What the reading does").** "where from the tree reading both are" is too strong. The running
  result (vi) gives a slope for the one combination xi_8 + I_4 xi_9 (-4z), and only with both family couplings; for real
  z only xi_8 is generated. Replace by: "where from the tree reading the combination $\xi_{8} + I_{4}\xi_{9}$ is, when
  both family couplings are present".
- **F2 (four-couplings, check and proof of (vii)).** The sample lambda = 3 has f_0 = -1/2 and violates (V). Add to the
  proof's last sentence: "(at $\lambda = 3$, $f_{0} = -\tfrac12$ lies outside (V); there the check is algebra only)", or
  replace the sample.
- **F3 (capacity, proof-main.tex).** The new formula of (iv) has no line in the proof, which still calls 0 "the stored
  tree-level value" and the coupling "an open datum". Add after "at $n_{g} = 3$ it is the stored $8$": "At
  $\alpha = 1$, $\xi_{R} = \tfrac16$ (the reading adopted 30 December 2026), $B = 16n_{g} - 48$, zero at $n_{g} = 3$
  only." Change "the stored tree-level value" to "the tree-level value, the stored reading until 30 December 2026", and
  "as an open datum" to "as an open datum until that date".
- **F4 (heating, proof-main.tex).** "The stored readings ... $0$ for the doublets" contradicts v2. Replace by "The two
  values compared are $0$ (the doublets' stored reading until 30 December 2026) and $\tfrac16$ (the attachment's
  helicity-zero module, and the doublets since)".
- **F5 (end-of-stage, formal note).** "which the tree-level value imposed at any one scale does not" is not shown: the
  flow from the tree value was integrated from two scales, on one branch, not certified, and nothing is concluded on
  the transmutation branch. Delete the clause, or write: "while from the tree-level value imposed at $m_{t}$ or at the
  ceiling, on the branch where the flow was integrated, $\xi_{N}$ stays within $0.035$ of zero (computed)".
- **F6 (end-of-stage, one-liner).** After "$2.0$ to $4.5 \times 10^{8}$ GeV, below the cap" add "on a rate bracket that
  is not derived".
- **F7 (end-of-stage, clause (v), proof and note; older than this pass, now quoted at the stored reading).** delta between
  0.0171 and 0.0176 is at fixed N_0. With N_0 solved for the lower rate I get delta = 0.0169, outside the bracket; the
  proof's "changes this in the fourth digit" is wrong (0.0173 to 0.0169). Write "at the fixed $N_{0}$ of (iii); about
  $0.0169$ when $N_{0}$ is solved again". Also reword the proof's "that coupling is the stored reading".
- **F8 (de-sitter-rate, proof-main.tex).** "by (Min), the stored tree-level reading" becomes "by (Min), the form of the
  stored actions".
- **F9 (d-term-level-free).** The formal level asserts without condition that the induced coupling "matches $G$ in each
  through its own cut-off"; the entity's own dated note says this holds only for B > 0. A `proved` statement cannot
  carry that. Version 2, clause (iii): "where the induced coefficient $B$ is positive, the induced Newton coupling of
  Theorem [...] matches $G$ in each through its own cut-off (at the stored reading of 30 December 2026 the weak-scale
  content has $B = 0$ and that result asserts no relation)". Same condition in the proof; amendments and credit entries.
  The conclusion (nothing stored fixes xi G) stands and stays proved.
- **F10 (bound-on-derivatives).** The note says c_R "keeps only its free constant" and that the bounds of (b) still hold.
  But (Nat) bounds |c_R^0| by s_R times the logarithm, and s_R = 0 at 1/6, so (Nat) then forces c_R^0 = 0 at this order.
  Under (L) and (Nat) the stored model C is excluded at every finite mass, not only below a third of the reduced Planck
  mass. Add to the note: "At the adopted reading $s_{R} = 0$, so (Nat) as worded allows no $c_{R}^{0}$ at this order: the
  bound on $c_{R}$ is $0$ and not $0.1$, and (b)'s mass bound for models of type C becomes their exclusion under (Nat).
  The formula $5B\Lambda^{2}/(148L)$ for the zero of $a$ needs $B > 0$ and does not apply." If the figures of (b) are to
  stand at the stored reading, a version 2 is needed.
- **F11 (seeding-gravity-floor, dated note).** "No stated figure changes at its stated precision" is false. With the
  doublets' trace sum zero, a scalar's Bose and Fermi parts are 148/225 and 2205/4800, the fermion's ratio, so its mean
  energy is 7.8896 T: the stated 7.873 T becomes 7.890 T, and the copy's 7.889 T becomes 7.890 T. Replace by: "the mean
  energy of a produced scalar becomes $7.890\,T$ in place of $7.873\,T$, that of a copy $7.890\,T$ in place of
  $7.889\,T$; the floor is unchanged at its stated precision". Correct the maintainer note likewise.
- **F12 (coefficients-floors, dated note).** Add that the stated $0.568$ reads $0.567$ and the quoted $7.889\,T$ reads
  $7.890\,T$ at the adopted reading.
- **F13 (record, statement).** "keeps the conformal point and no other" needs its quantifier (for particular couplings
  L can have a kernel): "keeps the conformal point whatever the couplings are, and no other point with that property".
- **F14 (missed: decay-through-the-shared-metric).** Its Reading takes N_0 "between 53.8 and 53.95" from clause (iii) of
  end-of-stage, the tree-level case. Dated note: "at the stored reading of 30 December 2026, $52.4 < N_{0} < 53.2$ (clause
  (vi), on a bracket that is not derived); the comparison with $26$ and $5$ e-folds is unchanged".
- **F15 (missed: op.qft-bosons-and-the-rung-field).** One attack item and one sentence of `known` still call the coupling
  "an open datum" and ask for its running. Append to each: "(30 December 2026: its running is derived at one loop under
  three hypotheses, and its stored reading is the conformal point by decision; see op.curvature-coupling-across-subjects,
  settled.)"
- **F16 (minor: first-order-field-with-one-scalar, technical).** "whose coupling to the curvature is an open datum":
  add "until 30 December 2026". No clause affected.

## Version rule
The seven raised entities follow it (version, amendments, two credit entries). The claim in maintainer-M2.md 2.2 that no
clause of the thirteen note-only entities is false holds for eleven; it fails for d-term-level-free (F9), and
bound-on-derivatives (F10) needs more than its note says.
