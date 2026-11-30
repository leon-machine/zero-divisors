# Second-pass referee E, run 2026-11-30-three-biggest

Narrow second pass on the two entities refereed in `verify/referee-E.md`, after the fix round (FIXROUND sections EB,
EA). I did not read `findings/` or `work/`. Scratch: `verify/second-pass-E/` (`modelsAC.py`, `mutant_EE.py`,
`check_E2_v1fix.py`, a copy of the fixed check). Exact arithmetic throughout. Gates run under `/tmp/gate-1.lock`.

## Entity 1: synthesis.source-of-the-gravitational-field-what-the-helicity-two-mode-fixes-and-four-models

**Verdict: ACCEPT WITH SMALL FIXES.** Gate: `tp.checkone` 8/8 pass (11 s).

### (a) First-pass fixes

| # | Fix | Status | Where |
|---|---|---|---|
| 1 | (Q')/(C') split, independence in those terms | applied (one imprecision, fix S1) | formal "The two conditions, as split here"; Reading (a)-(e); technical para 1; note; decision (5) |
| 2a | (N) only after reset to G/(1 - beta/3); cone factor observable | applied | formal (v); technical; note; check pins 3/2, 1/2, 6/5 |
| 2b | "nothing else named" replaced by the action-with-(R) route | applied | formal (v) "What it violates"; proof (v) |
| 2c | beta > 0 negative energy | applied | formal (v); proof (v); check (`stored_term * added < 0`) |
| 3 | model B excluded by the stored route; argued step labelled | applied | formal (vi) "The step ... is argued", "also excluded at first order by the stored route" |
| 4 | model C violates (N) | applied | formal (vii) with static factor; Reading (d); technical "C violates (Q') and the Newtonian matching"; check pins the factors |
| 5 | (U) with mode expansion over span{1, I4}; technical states all of (U) | applied | formal (U), (iv) "both sides have a part along 1 and a part along I4"; proof (iv); technical |
| 6 | (ii) restricted to h(k) = 0 representatives | applied | formal (ii) last two sentences; proof (ii) |
| 7 | lay: "proved" and "passes every test" | applied, but the replacement sentence overclaims (fix S2) | lay paras 2, 3 |
| 8 | literature | applied | Weinberg 1965 credited in "Source of the idea" and note; Deser dropped, Feynman (memory); Boulanger-Damour-Gualtieri-Henneaux abstract read (arXiv id hep-th/0007220 confirmed by search); Wald 1986 from memory |
| 9 | (TT) edge decision | applied | note decision (6) |
| FIXROUND | 21 fields a hand list; machine check recorded in the note | applied | formal (viii) "The 21 maps are a list made by hand"; note |
| FIXROUND | Reading on the closure result | applied, wording diverges from entity 2 (fix S3) | Reading "The closure of the constraints" |

### (b) Overstatement

- Clause labels carry their hypotheses: (iv) application "proved, given (TT), (R), (U)"; (vi) second-order exclusion
  argued; (viii) completeness argued, ranks computed. Nothing says Einstein's equation is derived; the positive clause
  is on the cone only and conditional on (U).
- "(Q') and (C') together are (Q) and (C) together" is not exact: the stored (C) also requires matter whose stress
  trace has a gradient that does not vanish identically (needed for beta = -alpha/2), and the stored (Q) includes
  covariance under the rotation gauge. Fix S1.
- Lay: "Each is ruled out only by one of the two assumptions, or by an assumption equivalent to it" contradicts the
  paragraph's own list (the third world is also ruled out by Newton's law, the second by one law for waves and matter,
  the first by the single-field route, none of which is equivalent to (C') or (Q')). Fix S2.
- Model C's Yukawa term needs mu > 0 (for mu < 0 the mode is tachyonic and e^{-r/sqrt(3mu)} is not real). Fix S4.

### (c) New items, recomputed

- (Q')/(C') vs the stored two-condition result: read its formal (vi). (Q) holds "T the stress map of the matter", (C) is
  conservation plus the trace-gradient condition; the entity quotes this correctly and every independence claim is in
  primed terms (no unprimed (Q)/(C) used for independence anywhere in entity.md or proof). Only S1 remains.
- Model A (`modelsAC.py`, component route of the first pass, not the entity's helpers): static ratio = 1 - beta/3 at
  beta = 0, 1, -3, 1/2, 3 (1, 2/3, 2, 5/6, 0); after resetting the constant the cone factor is 3/2, 1/2, 6/5.
  **Agrees.**
- Model C: the entity now uses mu = 1/12 (it says so). Solving G^mu_p[h] = T exactly: 16/15, 16/13, 112/87 at Q = -1, -9,
  -25, each equal to 1 + (1/3)Q/(Q - 1/(3mu)); at mu = 1/27 the same formula gives the first pass's 31/30, 7/6, 127/102.
  **Agrees** (the values differ from the first pass only because mu changed). The proof's reduction of model C to model
  A with beta_p = -Q/(Q - 1/(3mu)) is right, and the transform -(Gm1m2/r)(1 + (1/3)e^{-mr}) is right.
- (U) restated: with h containing a eps_c-bar + a* eps_c, the response -1/2<h,T> is a multiple of a tau-bar + a* tau,
  [a, H] has A-element g tau, and the 1 and I4 parts separate because <eps_+, .> and <eps_x, .> carry no I4. Correct.
  The check exercises it on Cl(1,3) coefficients with tau = tau_+ + I4 tau_x and with unequal coefficients (H2).

### Small fixes (exact replacements, file `store/claims/synthesis.source-of-the-gravitational-field-what-the-helicity-two-mode-fixes-and-four-models/entity.md`)

- **S1.** old: `(Q$'$) and (C$'$) together are (Q) and (C) together;`
  new: `(Q$'$) and (C$'$) together, with covariance and the condition on the trace in (C), are (Q) and (C) together;`
- **S2.** old: `Each is ruled out only by one of the two assumptions, or by an assumption equivalent to it.`
  new: `Each is ruled out by one of the two assumptions, or by a further assumption named in the text: a single field that matter feels by its response, one law for waves and matter, or Newton's law at all distances.`
- **S3** (align with entity 2, see (d)). old: `its hypothesis that the canonical variables are those of the field alone, with the matter's energy and momentum densities as the sources of the constraints and the matter's equal-time relations, supplies at the order it reaches what (C$'$) supplies here, and its computation with two kinds of matter excludes model B under its closure hypothesis, as one generator does in (vi); its bound on the derivatives admitted is where (Q$'$) enters, and it states that closure at that order cannot supply the bound, which is what model D shows from the side of the field equation.`
  new: `its hypothesis that the matter's energy and momentum densities are the sources of the first-order constraints is (C$'$) at first order on the time components, assumed there and not derived; its canonical variables for the field alone, with closure, play the part of one generator here, derive the response that (R) assumes here, and with two kinds of matter exclude model B, as one generator does in (vi). Its first-order constraints, the stored ones, exclude model C, and its bound on the derivatives admitted excludes model D; it states that closure at that order cannot supply the bound, which is what model D shows from the side of the field equation. Neither result derives (C$'$) or the bound on derivatives.`
- **S4.** old: `the coupling of two bodies at rest gains a term $\tfrac13 e^{-r/\sqrt{3\mu}}$`
  new: `for $\mu > 0$ the coupling of two bodies at rest gains a term $\tfrac13 e^{-r/\sqrt{3\mu}}$`
- **S5** (house style (e): read/memory flags in the extraction note only). old: ` Both papers were read through their abstract pages only.` new: `` (delete). old: `, cited from memory in the note.` new: `.`

## Entity 2: synthesis.closure-of-the-first-order-gravitational-constraints-with-matter-at-second-order

**Verdict: ACCEPT WITH SMALL FIXES.** Gate: `tp.checkone` 13/13 pass (14 s).

### (a) First-pass fixes

| # | Fix | Status | Where |
|---|---|---|---|
| 1 | closure without matter does not select the normal form | applied | new clause (viii)(f) with rank 29 in 38; Reading "Premise (TT)" (referee's wording); Circularity paragraph; lay "given moving matter and at most two derivatives" and "a whole family"; technical; one-liner; check `check_without_matter_...` |
| 2 | derive alpha beta = -g from the matter's {E,E} | applied and effective | `energy_bracket_condition` uses `lf_EE()` as the left side; mutant below |
| 3 | ansatz has no pi-matter and no derivative couplings | applied | formal (LOC2) last sentence; note records the wider computation as the reviewer's. The technical still overclaims (fix T2) |
| 4 | (vii) momentum side | applied: proved for the scalar field, argued for other matter | formal (vii) last sentences; proof (vii) "With matter" |
| 5 | c = -1 negative energy; "or not at all" | applied | formal (vi); technical; lay "or not at all" |
| 6 | lay: classical brackets | applied | lay para 5 |
| 7 | (ix) a normalisation identity | applied | formal (ix) last sentences |
| 8 | Teitelboim, HKT not read | applied | formal Prior art; note decision (6) and citation list |
| FIXROUND | Reading on entity 1 | applied, one inaccuracy (fix T1) | Reading "Beside the result on the source of the field" |

### (b) Overstatement

- Title, one-liner, technical and Reading keep "first nontrivial order", "classical", the four constraint components,
  and the conditional matter side. Status proved is supported clause by clause; (viii)(d),(e) labelled argued.
- Lay, "Third" paragraph: "consistency alone does not give Einstein's theory here; it gives it together with that
  assumption" says closure plus (LOC2) gives Einstein's theory. What is shown is four constraint components at first
  nontrivial order under (CAN), (CON), (DS), (LOC2). Fix T3.
- Technical: "every algebraic coupling of the field to the matter's densities" is wider than (LOC2), which has no pi
  coupling and, in C_a, only h_ab P_b and tr h P_a (the reflection-odd eps_abc h_bd S_dc is absent; the first-pass
  enlargement added only the pi version). Fix T2.

### (c) New items, recomputed

- **Sign-flip mutant** (`mutant_EE.py`, on a copy of the fixed check.py): `lf_EE` returning P - Q in place of Q - P.
  Control: all 13 functions pass. Mutant: **killed** by three functions:
  `check_closure_fails_with_matter_alone`, `check_normal_form_one_constant_and_the_response_to_the_whole_stress`,
  `check_without_matter_closure_does_not_tie_the_kinetic_term_to_the_potential`. The right side in
  `energy_bracket_condition` is built from the structure (alpha times -beta P[v]) independently of `lf_EE`, so the
  relation is derived, not asserted. The check also confirms the other sign (alpha = +1 at beta = 1) solves the linear
  system and fails only the energy bracket.
- **Closure without matter:** rerun of the first pass's independent engine (`referee-E/vacuum_E2.py`): 38 unknowns,
  rank 29, null 9, with the kinetic direction {pp 1, trp2 -1/2, alpha 1} alone and a potential direction with a, c_a and
  no alpha. **Agrees** with (viii)(f) and its check; linearity gives every (lambda, mu). The sign convention
  R - lambda K here versus R + lambda K in the first pass is immaterial (all lambda).
- **(vii), momentum side for the scalar field:** checked by hand. With A.g = hb(A).grad phi: hb^{-1}(e_a).g = d_a phi,
  e0.g = d_0 phi (hb(e0) = e0 exactly, H1(e0) = 0), hb^{-1}(e_a).e0 = 0, so hb^{-1}(e_a).T(e0) = d_0 phi d_a phi; the
  label density is d L (the 4-determinant equals the 3-determinant since hb^{-1}(e0) = e0), so varpi = d d_0 phi and
  d hb^{-1}(e_a).T(e0) = varpi d_a phi = P_a, matching (ii)'s P_a. **Right.**

### Small fixes (file `store/claims/synthesis.closure-of-the-first-order-gravitational-constraints-with-matter-at-second-order/entity.md`)

- **T1** (model C changes the first-order operator, which (CON) fixes, not (LOC2), which bounds quadratic terms).
  old: `(LOC2) excludes its two models with higher derivatives, and (viii)(c) is the same freedom seen from this side.`
  new: `(CON), whose first-order constraints are the stored ones, excludes its model with a massive mode, and (LOC2) its self-source with higher derivatives; (viii)(c) is the same freedom seen from this side.`
- **T2.** old: `and every algebraic coupling of the field to the matter's densities:`
  new: `and the algebraic couplings of $h$ (none of $\pi$) to the matter's densities listed in (LOC2):`
- **T3.** old: `So consistency alone does not give Einstein's theory here; it gives it together with that assumption, and only at this level of approximation.`
  new: `So consistency alone does not give Einstein's theory here; with that assumption and those above it gives four of Einstein's equations, and only at this level of approximation.`
- **T4** (house style (e); note that FIXROUND EA (8) asked for the flag "where they are cited", and the note already
  carries it). old: ` These two carry the mechanism used here; they, and the first two, are cited from memory and were not read.`
  new: ` These two carry the mechanism used here.`

## (d) Cross-consistency

Both Reading paragraphs cite the other by title with no uses edge (checked: neither `uses` list nor `motivated_by`
contains the other). They agree on: model B excluded by closure with two kinds (entity 2 (vi)) as by one generator
(entity 1 (vi)); closure cannot supply the derivative bound (entity 2 (viii)(c), entity 1 model D). Two divergences,
neither a contradiction of substance:
- Entity 1 attributes the role of (C') to (CAN), (CON) and (DS) together; entity 2 (matching the first-pass table)
  gives it to (CON) alone and gives (CAN) with closure the role of one generator, deriving (R). Entity 1 also does not
  say in so many words that neither result derives the source clause. Fix S3 aligns it.
- Entity 2 assigns both models C and D to (LOC2); model C is excluded by (CON). Fix T1, mirrored in S3.
- Usage note, no fix needed: entity 2 reads the stored (C) as the whole-stress clause (the stored Reading's gloss),
  entity 1 by its letter; entity 2 speaks only of the stored conditions, so the two do not collide.

## (e) House style

No em or en dashes, no "honest"/"honestly", no "load-bearing", no agent, run or method names, no run paths in
entity.md, proof-main.tex or check.py of either entity ("reviewer"/"after review" appear in the extraction notes only, as
the fix round directed). Read/memory flags outside the note: entity 1 formal "Source of the idea" and entity 2 formal
"Prior art" (S5, T4).
