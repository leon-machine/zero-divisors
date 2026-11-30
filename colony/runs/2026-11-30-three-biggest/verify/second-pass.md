# Second-pass referee: four entities after the fix round

Read: BRIEF.md (referee role, Standards), verify/referee-N.md, verify/referee-S.md, FIXROUND.md (NA, NB, SA, SB), the four
folders in full (entity.md, proof-main.tex, check.py). Not read: findings/, work/.
Scratch: `verify/second-pass/` (nb.py, energy_thermal.py, curvop.py, t1/ and t2/ perturbed copies of entity 3's check).

Gates (`flock /tmp/gate-0.lock python -m tp.checkone <id> --store store`, one at a time): entity 1 6/6, entity 2 7/7,
entity 3 6/6, entity 4 6/6.

House style, all four: no em dashes, no "honest", no "load-bearing", no agent or method names in the statement levels.
Entity 1's extraction note names a run folder and an agent (fix 1c below).

---

## Entity 1. synthesis.audited-scale-relations-under-the-rescaling-that-moves-n-at-fixed-g

### (a) First-pass fixes
| fix | status | where |
|---|---|---|
| F1.1 clause (vii) coverage | applied | (vii): "with the unique forms of the table ... read one by one; the field equation with a free source (158 formulas), formulas in Λ or H alone (503) and other uses of the letters (127) sorted by heuristic rules and not read one by one; 13 of the 74 postulates read in full ..., 13 more at every symbol context, the rest by one-liner"; the note's (c) gives the same counts, and 788 = 158 + 503 + 127 |
| F1.2 Conclusion | applied | "no audited stored formula fixes N or makes it a function ...; the bounds found (clause (v), and the upper bound of ...(iii)) rest on hypotheses that are not premises" |
| F1.2 one-liner | partly applied | the referee's text is used, but the one-liner still says "that nothing fixes $N$ is proved for the listed relations and argued ... for the rest". "Nothing" reads wider than the audited formulas (fix 1a) |
| F1.3 (ii) is immediate | applied | in (ii), the technical level and the proof (ii): "The rank is exact and adds little: the content of the result is the exact family of (i) and (iii)" |
| F1.4 general W | applied | (iii) and the technical level; the proof derives it by the envelope argument and gives the step W' = 0 on an interval ⇒ W'' = 0 ⇒ m_h = M_Z, m_± = M_W |
| F1.5 closed form once | applied | (iii) and the proof cite clause (iii) of the sibling, as text only (no uses edge); the duplicate derivation is gone; the check still evaluates 54080000/81 in the models, which is a number, not a second derivation |
| F1.6 lay | applied | "(which, like the earlier toy models, have a Higgs-like particle exactly as heavy as the Z, which observation excludes)" |
| ruling: no level says or suggests more than the audited scope | applied except the one-liner word in fix 1a | lay: "that nothing among the audited formulas fixes the number is an argued conclusion with those stated limits" |

### (b) Overclaiming
Nothing labelled proved rests on an argued step. The labels are proved for (i) to (iii), computed for (iv) and (v), argued for (vi) (ln 2) and (vii), and the Conclusion separates proved from argued. The only wording still too wide is the one-liner's "nothing" (fix 1a).

### (c) New items, recomputed
- dV*/dQ = W'(N*)Q/N*. Analytically, V(m;Q) = V_D(m) + W(√(m² + Q²)) with ∂V/∂m = 0 at m*. The envelope theorem gives dV*/dQ = ∂V/∂Q = W'·Q/N. Correct.
- The vacuum condition in the proof is g²m/4 + g'²(m − ξ)/4 + W'm/N = 0. I rederived it from V_D on the boundary, and it is correct.
- W = κ𝖭²: dV*/dQ = 2κQ, and κ(63⁴ − 48⁴)/5 = 2088909. Exact.
- Pure D-term value: g²g'²ξ²/(8(g²+g'²)) at g = 2/3, g' = 1/2, ξ = 52000/9 gives 54080000/81, as the proof states (nb.py).

### (d) Cross-consistency with entity 2
The two entities agree on when the two rates agree:
- κ = 0: one constant serves every norm, or none does.
- κ ≠ 0: at most one norm.
- An interval of norms: only with the excluded tree spectrum.

The closed form of the vacuum value is stated once, in entity 2 (iii). Entity 1's phrase "upper bound ... under sign conditions on the added invariant" is consistent with entity 2: m_± ≥ M_W is W' ≥ 0, so it too is a sign condition. Entity 2 also needs a positive norm, which is implicit here.

### Verdict: ACCEPT WITH SMALL FIXES
- **1a.** entity.md, one-liner.
  - Old: `that nothing fixes $N$ is proved for the listed relations and argued, on an audit of formal-level formulas (not proofs, words, or joint consequences), for the rest`
  - New: `that no stored formula fixes $N$ is proved for the listed relations and argued for the other audited formal-level formulas (proofs, statements in words and joint consequences not covered)`
- **1b.** entity.md, formal (iii). Old: `filed in the same run, and is not repeated here` New: `filed alongside, and is not repeated here`
- **1c.** entity.md, extraction note (house style: run folder and agent name).
  - Old: `scripts and outputs in colony/runs/2026-11-30-three-biggest/work/NA/ (symbols.py,` New: `scripts and outputs kept with the proposal's working files (symbols.py,`
  - Old: `(the entities created in this run are excluded)` New: `(the entities filed alongside are excluded)`
  - Old: `filed alongside this one in the same run)` New: `filed alongside this one)`
  - The maintainer may prefer to keep the path for reproducibility. If so, leave this fix out.

---

## Entity 2. synthesis.de-sitter-rate-and-frozen-point-norm-differ-by-the-vacuum-value-of-the-rung-potential

### (a) First-pass fixes
| fix | status | where |
|---|---|---|
| F2.1 one-liner | applied | the referee's wording, verbatim |
| F2.1 (v)(b) | applied | the κ = 0 sentence and the general-W sentence are appended, with W twice continuously differentiable |
| F2.1 Reading (b) | applied | the referee's wording, verbatim |
| F2.1 decision (2) | applied | "only when the vacuum value depends on the norm (clause (v)(b))" |
| F2.1 technical | applied | added, with the wording in fix 2a |
| F2.2 condition m_± ≥ M_W | applied | formal (iii), technical, lay ("at least the fourth power of about 83 GeV, and of about 120 GeV if the charged scalar ... is no lighter than the W boson") and one-liner, each with the unconditional floor beside it |
| F2.3 note | applied | "the value of the stored D-term part of the rung potential at the stored vacuum, which is positive, the full value depending on the free added invariant W" |
| F2.4 pins | applied | (F) and (Min) are pinned in uses: einstein-cartan@1, vacuum-region-registration-condition@8 and tree-level-curvature-couplings@4, the current store versions; the checks that rely on them call premise(FRAME_ID), premise(SIGN_ID) and premise(MIN_ID); both are still named in the formal level |
| F2.4 argued label | applied | formal (ii) heading ("the attachment of the record's rate argued"), the sentence in (ii), the proof ("Argued, not a proof step"), the technical level and the one-liner. The lay level does not label it (optional fix 2c) |

### (b) Overclaiming
None found:
- (i) and (vi) are "proved given (F), (Min)".
- (iii) is proved; the record numbers are computed with brackets.
- The bound carries all three of its conditions at every level.
- The Reading is argued.
- The extraction note says what is not shown.

### (c) New items, recomputed (nb.py, exact Fractions)
- **Unconditional floor.** It is ⅛g²m*² = (v²M_W²/8)(1 − H_I⁴/𝖭*²), using M_W² = ½g²𝖭*, v² = 2𝖭* and m*² = 𝖭*² − H_I⁴. Correct.
- **The number 48944137.**
  - It is ⌊v²M_W²/8⌋ at v = 246.21, the lower end of a ±0.01 bracket the author put on v. The store's quantity.fermi-scale gives v = 246.22 with no uncertainty.
  - At the stored central values it is 48948113. With M_W also at its lower 1σ end (80.3559) it is 48927939.
  - All three lie between 83⁴ = 47458321 and 84⁴ = 49787136. The proof says "v ≥ 246.21", so the text is accurate and the bracket is conservative.
  - "About (83 GeV)⁴" understates the value slightly: it is (83.6 GeV)⁴. The formal level's "between (83 GeV)⁴ and (84 GeV)⁴" is exact.
- **Conditional floor.** v²X/8 = 219274444 (v = 246.21), 219292256 (central), 218983088 (M_W − 1σ), all above 121⁴ = 214358881.
- **Bound.** N_dS² < 1.209 × 10⁶⁷, so N_dS < 3.48 × 10³³. The side condition holds by a factor of 1.23 × 10³³.
- **Closed form in the tree masses.** I rederived it from the vacuum condition. The step in the proof from H_dS² > (8πG/3)V_D to the display handles the factor 1 − H_I⁴/𝖭*² correctly, by monotonicity of f(q) on 0 < q ≤ 𝖭*. The side condition is stronger than that step needs (2πG/3 would do), which is harmless.
- **κ = 0 case.** V* = g²g'²ξ²/(8(g²+g'²)) + w₀ contains no norm. The check has both stored frames as vacua at the level 52000/9 with V_D = 54080000/81, which I reproduced.

### (d) Consistency with entity 1: consistent (see above).

### Verdict: ACCEPT WITH SMALL FIXES
- **2a.** entity.md, technical (the general statement is proved only for W = w₀ + κ𝖭²).
  - Old: `agree at one norm at most when $W$ has a quadratic term, at every norm`
  - New: `agree at one norm at most when $W = w_{0} + \kappa\mathsf{N}^{2}$ with $\kappa \neq 0$, at every norm`
- **2b** (optional). In the technical level and the one-liner, "about $(83\ \mathrm{GeV})^{4}$" could become "above $(83\ \mathrm{GeV})^{4}$". The value is (83.6 GeV)⁴.
- **2c** (optional). In the lay level, after "So the measured acceleration is set by the frozen point's length plus this resting energy, not by the length alone", add "(an argument: the two cannot be told apart in the equation)".

---

## Entity 3. synthesis.band-data-of-the-descent-are-free-on-the-stored-postulates-and-no-stored-later-source-supplies-them

### (a) First-pass fixes and rulings
| fix | status | where |
|---|---|---|
| restate, keep proved only for what is proved | applied | the formal level opens with "Proved: (i), (ii), (iii), (vii)(a), (vii)(b) given (CS). Mechanical: the table. Argued: (iv), (v), and therefore the closing statement"; the note and the flags say the same |
| (iv) argued, collar only, tameness not examined, Kasner by construction, (HD) argued on the perturbed field | applied | (iv) "Reading (argued ...)"; the proof's tests of class D |
| title | applied | "Band data of the descent: two models against the 74 postulates; later sources on a scope" (88 characters; no "free", no "no source"); decision (4) notes that the id keeps the old wording |
| (ii) same state | applied | "homogeneous and at rest on each member's comoving slice up to relative order x_d²: locally the same state ... the same state as a whole only at zeroth order (on a flat slice ... δ ln T_d = −ψ)"; (S4) T_d ≤ 10¹² GeV added |
| (v) "do not apply" | applied | "these results do not apply to their first-order part (their matter second moments are not 'unchanged' ...)" |
| (vi) realisation reading | applied | (vi)(a): it would force ζ = 0; "none adopted by a stored text"; "the list ... is not claimed complete" |
| (iii) shell and energy | applied as ruled | the shell is k_*/8 to 8k_* with t returning within an octave; 36·(1.6 × 10⁻²⁵)⁴ = 2.36 × 10⁻⁹⁸ < 2.4 × 10⁻⁹⁸. But see the new finding in (c) |
| table check | applied | store_postulates() reads every store/claims/*/entity.md front matter (details in (c)) |
| lay and one-liner: by hand, (CS), second-order gap | applied | lay: "The observed ripples were put in by hand ...", "if no cause links regions farther apart than light could have travelled", "One quantum effect of gravitational waves ... not examined"; one-liner: "put in by hand (an independence model, not a mechanism)", "given the named hypothesis (CS)", "(TT) pair at second order ... not covered" |
| novelty | applied | (i) "the standard separate-universe statement; what is added here is the explicit variant"; the note cites δN prior art, flagged as from memory |
| not-covered list | applied | (vii) and the one-liner: "a state of the conformal factor ...; added content, weight-zero scalars with an equation of fourth order among them" |

### (b) Overclaiming
- The headline is argued at every level. The title is scoped. The lay level says "argued, one at a time" and "as its assumptions are read here".
- One inaccuracy: flag 6, "the table check reads the store: a change in the list of postulates or in a version makes it fail". The one-sided check does not fail on an added postulate or a raised version (fix 3a).

### (c) New items
**Table check and its description.**
- I compared the store independently: 74 postulates against 74 listed, the same ids and versions.
- Perturbation t1 (an id renamed): the check fails.
- Perturbation t2 (Hadamard premise version 4 → 5): the check fails.
- The first-pass P1f (4 → 3) still passes, by design.
- If the store root is unset the check raises, so it fails closed.

The descriptions match the code in three places:
- the extraction note: "a wrong id or a version not yet stored makes the check fail, while a postulate added later, or a later version of a listed one, is outside the table and is not covered";
- the proof: "How the table was made";
- the comment in the code.

The formal (iv) "(the check compares the table with the store)" and the technical and one-liner wording are vague but not wrong. Flag 6 is wrong (fix 3a).

**Energy share "below 2.4e-98": NEW FINDING (energy_thermal.py, exact).**
- The bound n_max(k₂/aT)⁴ with n_max < 36 counts only the quanta β² of a pure reference, N = 0.
- The members M1 and M2 are built on O, the stored thermal deposit (proof, tests of class D: "M1, M2 differ from O by smooth bisolutions"). The stored deposit has thermal occupations, N ≈ a_dT_d/k ≈ 10²⁶ on the shell.
- The entity's own clause (iii) gives the occupation after the map as N + (2N+1)β², so the added occupation is about 2Nβ², not β².
- The added energy share is then between 2.6 × 10⁻⁷⁶ and 1.9 × 10⁻⁷⁴. The upper bound is (540/π⁴)(⅔y³ + ¼y⁴) with y < 1.6 × 10⁻²⁵ and π > 3. So "below 2.4 × 10⁻⁹⁸" is false for the members as built, and so is "occupations below 36".
- The conclusion, that the maps cost negligible energy, stands. The first pass checked the same number under the same tacit N = 0.

**Other numbers.**
- 10·2^{−0.1755} = 8.85 and 10·2^{0.2808} = 12.15.
- 0.0351/0.0042 = 8.36σ.
- 20449/576 < 36.

### (d) Scope against entity 4: consistent
- Entity 3 lists as not covered a state of the conformal factor and added content. Entity 4 bounds weight-zero scalars on the elementary-doublet branch and treats the conformal factor only under its (S) and (Q), which no stored result holds.
- Both read the published mechanism as a datum that is not of finite range, so it violates (CS) and falls in channel G.
- Both give index 0 for the dilatation reading.
- Entity 3's (TT) reading matches entity 4's (Q). No contradiction.

### Verdict: ACCEPT WITH SMALL FIXES
- **3a.** entity.md, flags.
  - Old: `'the table check reads the store: a change in the list of postulates or in a version makes it fail'`
  - New: `'the table check reads the store: a listed id that is not a stored postulate, or a listed version above the stored one, makes it fail; postulates added later and later versions are outside the table'`
- **3b.** entity.md, formal (iii).
  - Old: `occupations below $36$, and an energy below $2.4 \times 10^{-98}$ of that of one thermal degree of freedom, since`
  - New: `added occupations below $36(2N + 1)$ over a reference of occupation $N$ (below $36$ over a pure reference), and, built on the thermal deposit ($N < a_{d}T_{d}/k$), an energy below $2 \times 10^{-74}$ of that of one thermal degree of freedom (below $2.4 \times 10^{-98}$ over a pure reference), since`
- **3c.** entity.md, technical.
  - Old: `energy involved is below $2.4 \times 10^{-98}$ of one thermal degree of freedom.`
  - New: `energy involved is below $2 \times 10^{-74}$ of one thermal degree of freedom.`
- **3d.** proof-main.tex, (iii). After `this is below $36\,(1.6 \times 10^{-25})^{4} < 2.4 \times 10^{-98}$.` add: `That counts the quanta $\beta^{2}$ over a pure reference. Over the thermal deposit, of occupation $N < aT/k$ on the shell, the added occupation is $(2N + 1)\beta^{2}$, the added energy density at most $36(\tfrac23 aT k_{2}^{3} + \tfrac14 k_{2}^{4})/(2\pi^{2}a^{4})$, and the share below $\tfrac{540}{\pi^{4}}(\tfrac23 y^{3} + \tfrac14 y^{4}) < 2 \times 10^{-74}$, $y = k_{2}/(a_{d}T_{d}) < 1.6 \times 10^{-25}$.`
- **3e.** proof-main.tex, test (12). Old: `by less than $10^{-98}$ in energy in channel M` New: `by less than $10^{-73}$ in energy in channel M`
- **3f.** check.py, check_band_bogoliubov_maps_reach_every_ratio_and_cost_no_energy. Before `return True`, add:
  ```
  y2 = 8 * F(2, 10 ** 26)
  share_th = F(540, 3 ** 4) * (F(2, 3) * y2 ** 3 + y2 ** 4 / 4)
  GA.check("over the thermal deposit (N < aT/k) the added energy share is below 2e-74", share_th < F(2, 10 ** 74))
  ```

---

## Entity 4. synthesis.weight-zero-scalars-against-the-anomaly-weights-count-order-and-no-stored-source

### (a) First-pass fixes
| fix | status | where |
|---|---|---|
| 1 Fact (c) already has n₀ = 0 | applied | (ii) heading: "That the cancellation needs n₀ = 0 is the source's own condition and is already recorded in the stored Fact (c); what is added here is the arithmetic ..."; the note and the Reading say the same |
| 2 curvature operator | applied | (vi), "The curvature operator (the two counts proved, the weight argued)"; check curvature_operator_counts() == (2, 16, 20, ...) |
| 3 fourth-order near entry | applied in Reading and note | the Reading cites positive-structure ...(iii), "(3/2)□²σ = 0 on a scale of weight one, where by (iii) here □² is not covariant". But the note's (K-R) still calls the conformal factor "the one variable of the stored content whose equation ... is of this fourth-order kind", which that same near entry contradicts (fix 4a) |
| 4 "the conformal factor" | applied in formal (viii), the Reading and lay | (viii) "s = ln a is not a density of weight zero: under a constant rescaling it shifts"; lay "the logarithm of the size of the universe, which shifts by a fixed amount" |
| 5 amplitude placement | applied | 45/w only in the Reading, under "computed under four hypotheses, two of them held by no stored result"; not in the one-liner; lay: "under two further assumptions the series does not make" |
| 6 title / argued | applied | the new title; the one-liner ends "That the store holds no source ... is argued, from a search"; Reading heading |
| 7 (iv) label | applied | "computed on the flat chart, with the form of the operator on tractor-valued fields cited from memory and the sign ... fixed by the prolongation property" |
| 8 McFadden-Skenderis | applied | "A comparison of size only ... three-dimensional theory ... to which fermions and conformally coupled scalars contribute nothing" |

### (b) Overclaiming
- The Reading says the route "is closed for the series as stored, at two places". The first place, the count, is proved given the stored elementary doublets. The second is labelled argued. Acceptable.
- The (K-R) wording above is the only inaccuracy.

### (c) New items, recomputed
**Curvature operator (curvop.py, exact, GA.py, Cl(1,3)).** I computed:
- the commutant of the six Lorentz adjoint actions on End(Λ²): dimension 2, spanned by the identity and B ↦ I₄B;
- the maps satisfying the cyclic identity: dimension 20 of 36, and each of them is self-adjoint for the bivector inner product;
- the Lorentz-invariant linear functionals restricted to that space: rank 1;
- the trace against the duality: zero on the whole space.

All as stated. "Weight −2" is labelled argued, and that is right.

**Turok and Boyle, arXiv:2302.00344 v1 (only version).** I fetched the PDF and the abstract page.
- Section VI, "The spectral tilt", says: "our result rests on some key theoretical assumptions which we have yet to verify". The entity's Reading ("rests on theoretical assumptions which they have yet to verify") and its note ("in its authors' words ... their section on the tilt") are accurate.
- The PDF's abstract and introduction say "two simple theoretical assumptions", which the note quotes correctly.
- The arXiv listing's abstract says "two key theoretical assumptions"; the first referee quoted that one. Both are right for their source; nothing to fix.

### (d) Scope against entity 3: consistent (see entity 3).

### Verdict: ACCEPT WITH SMALL FIXES
- **4a.** entity.md, extraction note.
  - Old: `(K-R) for the conformal factor, the one variable of the stored content` New: `(K-R) for the conformal factor (it shifts under rescaling), a variable of the stored content`
  - The rest of that sentence can stay. The stored scale σ of positive-structure ...(iii) also has a fourth-order equation, so "the one" is false.

---

## Remaining contradictions between entities
None. Entities 1 and 2 agree on κ = 0 against κ ≠ 0 and on the general W, and the closed form lives in entity 2 only. Entities 3 and 4 agree on scope, on the conformal factor's lack of a stored state, and on index 0.

## Nothing to return to an author
Each item above is a textual or few-line fix the orchestrator can apply. 3b to 3f correct a number that is wrong by 24 orders of magnitude but leave the clause's conclusion (negligible energy) intact.
