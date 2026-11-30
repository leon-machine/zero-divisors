# Referee N: report on two entities for op.the-number-n

Referee: referee-N (blind; did not read findings/attack-*.md or work/). Store at commit d8e9b50 plus the run's new folders.
Scratch: `colony/runs/2026-11-30-three-biggest/verify/referee-N/` (recompute.py and recompute.out, six perturbed checks p1-p3 and q1-q3, perturbations.out).

Kill conditions I set before computing:
- K1: the stored D-term potential vanishes at its stored vacuum for some level ξ ≠ 0. That would make entity 2 WRONG.
- K2: the entities' exact numbers (V*, H_dS², the reduced N̄², w0, the supremum, the record bound) do not come out the same by my own route.
- K3: some combination a·N + b·ξ + c·M_R with (a, b, c) ≠ 0 is in the row span of my own transcription of the table, with G pinned. That would make clause (ii) of entity 1 WRONG.
- K4: some stored formula at formal level fixes N and is in neither the table nor clauses (iii) and (iv) of entity 1.

None of K1 to K3 fired. For K4 I only spot-checked, so it is not settled (see 1.4).

## Gates run

`flock /tmp/gate-0.lock python -m tp.checkone <id> --store store` was run on both entities.
- Entity 1: 6 of 6 checks pass.
- Entity 2: 7 of 7 checks pass.

## Perturbations

Each perturbation is a copy of the check under `verify/referee-N/`, run with `colony/runcheck.py`.

| run | entity | change | result |
|---|---|---|---|
| p1 | 1 | frame of B: λ 49 → 50 | (i), (iii), (iv) and (vi) fail; (ii) and (v) pass, which is correct because they do not depend on that frame |
| p2 | 1 | weight of v² under R_s: 0 → 2 | (ii) fails, the others pass |
| p3 | 1 | add ξ·G as a factor in the row "S = πN²" | (i) and (ii) fail |
| q1 | 2 | κ: 1/5 → 0 | (ii), (iii), (iv), (v) and (vi) fail. In (v) the samples now satisfy V*(Q) = 0 at every norm, so the clause "agree at one norm at most" depends on κ ≠ 0 |
| q2 | 2 | sign of the vacuum stress in the frame equation flipped | the frame-equation check fails, the others pass |
| q3 | 2 | M_W: 80.37 → 85.37 GeV | the record-bound check fails, the others pass |

Conclusion: each check responds to the clause it tests.

One caveat on the entity 1 check. Most of its 93 evaluations confirm a definition against the relation that restates it. They are consistency checks and not tests. The parts that do test something are:
- the norms computed in Cl(3,5);
- the minima of the vacuum along the lift family;
- the closed form of the vacuum value;
- the rank computations.

## Independent recomputation (recompute.py; exact Fractions and GA.field_rank; 35 of 35 agree)

1. **Pure D-term vacuum value, by a different route and on fresh data.** I used the general form of the potential, V_D = ½(g²Σμ_j² + g'²(μ_Y − ζ)²) with Σμ_j² = (𝖭² − |Q|²)/4, not the boundary formula the entities use.
   - Data: g = 3/5, g' = 2/7, and three (H, λ) pairs including H = 1/3.
   - Result: V* = g²g'²ξ²/(8(g²+g'²)) > 0, and λ is critical in each case.
   - At κ = 0, V* is the same at every other norm tried (4H², H²/9, 17).
   - So K1 does not fire: the stored D-term part is positive at the stored vacuum.
2. **The stored models of entity 2, from the general form plus the stored vacuum condition of clause (4).**
   - Exact agreement for the vacuum condition, V* = 4539629056/405 and 5385637201/405, H_dS², and N̄_dS² = 2449900494720/5564196383 and 179192721899520/700740946663.
   - Relation (ii) holds.
   - Clause (v)(b) agrees: V*_B = 2088909 and H_dS²(B) = 149387197/37632.
   - The supremum 69997156992/229333 agrees.
   - The four-sphere action, computed by my own Euclidean route (−(1/16πG)∫(R − 2Λ) + V*·vol + πN_I²), equals π(N_I² − N_dS²) in both models.
3. **Record bound, with my own brackets** (v = 246.22 GeV, M_Z = 91.1876 GeV, M_P = 1.22089 × 10¹⁹ GeV, π > 3.14159).
   - v²X/8 = 2.193 × 10⁸ GeV⁴, which lies between 121⁴ and 122⁴.
   - The bound on N_dS² is 1.209 × 10⁶⁷, so N_dS < 3.5 × 10³³.
   - 3ρ_Λ/V_D = 3.4 × 10⁻⁵⁵.
   - All agree with the entity.
4. **The exponent table of entity 1, transcribed by me from the formal text.**
   - 31 relations in 38 symbols, rank 28.
   - With G pinned, the rank is 29. Adjoining N, ξ and M_R gives 32.
   - As a control, a sham row ξ·G·N² = const lowers the gain to 2.
   - Agrees with the entity. K3 does not fire.
   - Finding: ξ and M_R each occur in exactly one row, with a partner that occurs nowhere else (m* for ξ; m_3 and the Dirac datum for M_R).
5. **Envelope at fixed constants.** dV*/dQ = W'(𝖭*)·Q/𝖭*, checked exactly for W = w0 + κ𝖭² at κ = 1/5 and κ = 1/3. Tuned at one norm, V* vanishes at that norm only among the samples.

## Entity 1: synthesis.audited-scale-relations-under-the-rescaling-that-moves-n-at-fixed-g

### 1.1 Is the family a model of what it says?

Yes, of the stored D-term theorems at κ = 0 with a constant added, plus (V0).
- Clause (4) of the D-term theorem allows any W(𝖭), and a constant is such a W.
- The vacuum for every H follows from clause (2) together with the lift family.
- (V0) makes T = 0, so the stored frame equation holds at rate √Q(I).

The models are not models of the record (m_h = M_Z, and a charged pair at M_W), and the entity says so in its note. It does not say so in its lay level, which calls them toy universes and should add this (fix F1.6).

A limit that the entity only half states. Its sentence "R_s acts at fixed constants of the action ... a family of solutions of one action" is true only in the pure D-term branch.
- From 5 above: V*(Q) is constant on an interval of norms only if W'(𝖭*) = 0 along it.
- Then m* is fixed, so 𝖭* = √(m*² + Q²) sweeps an interval, W'' = 0 there, and m_h = M_Z, m_± = M_W.
- So on every W that gives a different tree spectrum, (V0) needs a constant that moves with H. The rescaling is then a family of actions, not a symmetry of one action.
- Clause (iii) states this for W = κ𝖭². The general statement should be added (fix F1.4).

### 1.2 The rank, and what it supports

Rank 28 is right (recomputed). The conclusion "no monomial N^a(ξG)^b(M_R²G)^c = const follows" is correct.

But it follows trivially: ξ and M_R each enter one row only, with a private partner. The rank adds nothing for them. All of ξ's real connection to the scales runs through the non-monomial relation 𝖭*² = m*² + H⁴. That relation is handled by the explicit family in (i) and (iii), not by (ii).

The rank result is exact but shallow, and the entity should say so (fix F1.3).

### 1.3 Coverage of the audit

I cannot check the audit scripts, because they are in work/, which I may not read. Taking the extraction note at its word, the audit earned the following:
- **Listed by script:** all 2477 entities, by symbol matching.
- **Postulates:** of the 74, 13 were read in full at formal level, 13 more only in their symbol contexts, and the rest by one-liner.
- **Formulas:** 1685 listed. Only these were read one by one: the unique forms of the table class (381) and the sum class (244), the record values, and the seven of (iv).
- **Sorted by heuristic rules, not read one by one:** the "field equation with a free source" class (158), the "Λ or H alone" class (503) and the "other uses" class (127).
- **Sentences:** 661 searched and sampled, not read.

Overstatements against that record:
- (a) Clause (vii) says "with every formula of the listed classes read". That is false by the note's own account.
- (b) The one-liner says "argued, on the audit, for the store".
- (c) The Conclusion says "no stored relation fixes N, bounds it, or makes it a function...". Clause (v) of this same entity is a bound, though under hypotheses that are not premises. The companion entity derives an upper bound on the record's number from stored statements plus sign conditions on W.

Material point: the joint consequence that the companion entity found (frame equation with a source plus the stored vacuum value) lies in exactly the 158-formula class that was sorted by heuristic. That is a concrete instance of the audit's stated limit. The limit is real, not a formality.

### 1.4 Spot check of K4

I grepped the formal levels for non-square powers of N and for ln N. The hits are:
- the scrambling time t* = κ⁻¹ ln N, with S = πN² on horizons, which relates a derived time to N and is carried by R_s;
- tower cumulant rates, where N is a different count;
- the trichotomy entity's log₂ N².

None fixes N. This is a spot check, not an audit.

### 1.5 Other clauses

(iv), (v) and (vi) are right as stated:
- I recomputed 127/(45π), 508/(45π), k² = 1125000/6817 and 3969000000/24405761.
- The discriminant condition is right.
- The labels "computed" and "argued (irrationality of ln 2)" are right.

### 1.6 Verdict: SOUND WITH FIXES

- **F1.1 (clause (vii)).** Replace "with every formula of the listed classes read" by: "with the unique forms of the table and of the relations with a sum, the record values and the seven of clause (iv) read one by one; the field equation with a free source (158 formulas), formulas in Λ or H alone (503) and other uses (127) sorted by heuristic rules and not read one by one; 13 of the 74 postulates read in full at formal level".
- **F1.2 (Conclusion and one-liner).**
  - Conclusion: replace "Argued, on the audit: no stored relation fixes N, bounds it, or makes it a function of another registered number" by "Argued, on the audit: no audited stored formula fixes N or makes it a function of another registered number; the bounds found (clause (v), and the upper bound of \claimref{synthesis.de-sitter-rate-and-frozen-point-norm-differ-by-the-vacuum-value-of-the-rung-potential}(iii)) rest on hypotheses that are not premises".
  - One-liner: replace "proved for the listed relations and argued, on the audit, for the store" by "proved for the listed relations and argued, on an audit of formal-level formulas (not proofs, words, or joint consequences), for the rest".
- **F1.3 (clause (ii) and technical).** Add: "The independence of ξ and M_R is immediate, since each enters one relation of the table with a quantity that enters no other; their connection to the scales is the non-monomial relation of (iii), and the freedom there is shown by the family (i), not by the rank."
- **F1.4 (clause (iii)).** After the κ𝖭² sentence add: "For any W, dV*/dQ = W'(𝖭*)Q/𝖭*, so one constant serves an interval of norms only if W' vanishes along the vacuum, which forces m_h = M_Z and m_± = M_W at tree level; on any W giving another tree spectrum, (V0) needs a constant that moves with H, and the family in H is a family of actions."
- **F1.5.** Cite the companion entity for the vacuum value, or let it cite this one, so that the closed form is stated once.
- **F1.6 (lay).** After "toy universes" add: "which, like the earlier toy models, have a Higgs-like particle exactly as heavy as the Z, which observation excludes".

## Entity 2: synthesis.de-sitter-rate-and-frozen-point-norm-differ-by-the-vacuum-value-of-the-rung-potential

### 2.1 Is the stored potential nonzero at its stored vacuum?

The D-term part is. At pinned version @6, V_D is a sum of squares with m* ≠ 0, and I recomputed this by the general form. The whole potential V_D + W is not fixed by the store: W, and its constant, are free.

The formal level states this correctly. The extraction note does not: "the value of the stored rung potential at its stored vacuum, which is not zero" should read "the value of the stored D-term part at the vacuum, which is positive, the full value depending on the free W".

### 2.2 Are (F) and (Min) in the store, or additions?

Both are essentially what the store says.
- **(F)** is the imported Fact @1, clauses (a) and (c), together with the stored sign of dark-energy.vacuum-region-registration-condition@8 clause (i). Its v3 → v4 note fixes T^Λ = +(Λ/8πG)·a. The normalisation T = ρ0·a for −ρ0∫det(h̄)⁻¹ is the same variation that gives T^Λ. It is not an independent addition.
- **(Min)** is stored. Theorem synthesis.tree-level-curvature-couplings-stay-blue-at-the-isotropic-kasner-point@4, clause (ii), says "the stored actions give ξ = 0 at tree level: the minimal coupling of [the Fact], the rung field's D-term action ...".
- Suggested fix: pin that theorem in `uses` and write "(Min), the stored tree-level reading of ...", instead of an unpinned hypothesis.

### 2.3 Recomputation

The vacuum value, the closed form in the tree masses, the bound and the model numbers all agree (see above).

The record bound N_dS < 3.5 × 10³³ and the floor (121 GeV)⁴ both need m_± ≥ M_W, that is W'(𝖭*) ≥ 0. The formal clause (iii) says so; the technical, lay and one-liner levels drop it. Without it, the floor is only the unconditional ⅛g²m*² ≈ v²M_W²/8 ≈ 4.9 × 10⁷ GeV⁴ ≈ (84 GeV)⁴.

### 2.4 Strength against the premise

Premise (N) defines N from Q(I) (that is, N_I) and takes its value from the record (that is, N_dS). programme.n-parameter-of-the-laws says "why Λ, and so N, is small is outside the series", but it speaks of Λ = 3Q(I) and nowhere names a matter vacuum value.

So the right strength is: the identification holds exactly only at V* = 0. Given the free constant of W, that is a choice of one constant (the tree-level cosmological-constant tuning), not a contradiction. The premise's refutation condition is not met.

The entity says this: K-V2 fired, and "the freedom of the premise stands for N_dS given a free constant". It is the textbook tree-level cosmological-constant problem, and the entity says so plainly at every level: Weinberg 1989 is flagged as cited from memory, the note says "no novelty is claimed", and the lay level says "the old cosmological-constant problem". Good.

Label: in (ii), the sentence identifying the record's rate with H_dS is a physical reading, not a proof step. Mark it "(argued: a stress ρ0·a cannot be told from the cosmological term in the frame equation)".

### 2.5 Verdict: SOUND WITH FIXES

- **F2.1 (point 3, the conflict).** Change the one-liner, the Reading (b), extraction decision (2) and clause (v)(b); the exact wording is under "Ruling on the conflict" below.
- **F2.2.** In the technical, one-liner and lay levels, add the condition "if the charged pair is at least as heavy as the W (m_± ≥ M_W)" to the (121 GeV)⁴ floor and to the bound N_dS < 3.5 × 10³³. The lay level's "at least the fourth power of about 120 GeV" needs the same condition, or should be replaced by "at least the fourth power of about 84 GeV, and about 120 GeV if the predicted charged scalar is no lighter than the W".
- **F2.3.** Extraction note: change "the stored rung potential ... which is not zero" to "the stored D-term part of the rung potential ... which is positive".
- **F2.4.** Pin curvature-couplings@4 for (Min) and the registration condition @8 for the sign used in (F). Mark the record identification in (ii) as "argued".

## Ruling on the conflict (point 3)

Case κ = 0 (pure D-term plus a constant): V* does not depend on the norm, as I checked exactly at three norms per model. So at fixed constants the two rates agree at every norm (w0 = −V_D(m*), which is entity 1's (V0) family) or at none.

Entity 2's formal (v)(b) is correctly restricted to κ ≠ 0. Its one-liner ("at fixed constants of the action they agree at one norm at most") and its Reading (b) ("holds at isolated norms, so that on that position N would be a function of the level and the other constants") are false at κ = 0. Entity 1 is consistent. **Entity 2 must change.** Exact wording:

**One-liner.** Replace "at fixed constants of the action they agree at one norm at most" by:

> "at fixed constants of the action they agree at one norm at most when $W = w_{0} + \kappa\mathsf{N}^{2}$ with $\kappa \neq 0$, at every norm or none when $\kappa = 0$, and on an interval of norms only if $m_{h} = M_{Z}$ and $m_{\pm} = M_{W}$ at tree level"

**Formal (v)(b).** Append:

> "For $\kappa = 0$, $V^{*}$ does not depend on the norm, so the two rates agree at every norm (when $w_{0} = -V_{D}(m^{*})$) or at none. For a general $W$, $\partial V^{*}/\partial Q = W'(\mathsf{N}^{*})Q/\mathsf{N}^{*}$ (clause (vi)), so $V^{*}$ vanishes on an interval of norms only if $W' = 0$ along the vacuum there, which forces $W'' = 0$ and the tree spectrum $m_{h} = M_{Z}$, $m_{\pm} = M_{W}$ that the record excludes."

**Reading (b).** Replace "which under the promotion holds at isolated norms, so that on that position $N$ would be a function of the level and the other constants of the action" by:

> "which under the promotion holds at isolated norms whenever the vacuum value depends on the norm ($W'(\mathsf{N}^{*}) \neq 0$; for $W = w_{0} + \kappa\mathsf{N}^{2}$, $\kappa \neq 0$), and at every norm only in the pure D-term branch with a tuned constant, which the record excludes; on that position $N$ would be a function of the constants of the action, $w_{0}$ among them, itself a free constant"

**Extraction decision (2).** Change "holds at isolated norms only (clause (v))" to "holds at isolated norms only when the vacuum value depends on the norm (clause (v)(b))".

## Point 4: does the pair move op.the-number-n to partial?

Yes, modestly, and only after the fixes. What the pair earns:
- The "Freedom" and "Freedom by two models, for N and v/H together" attack items are now done on a stated scope. There is an explicit exact family, (N, ξG, M_R²G) free and (N, v/H) free on v/H > √2, together with a scripted formula audit.
- They show that the premise's N must be qualified (N_I against N_dS, joined by the vacuum value), with a free constant of W as a possible third continuous input.

What stays open:
- (a) Completeness of the audit is argued, not proved. Proofs, statements in words and joint consequences are not covered, and the companion result is itself a joint consequence the audit missed.
- (b) The counting-rule item (3, 8, 256, 2²⁵⁶ against 3, 4, 8, 128, 2¹²⁷) is untouched by both entities.
- (c) The selection claim is untouched.
- (d) The global-pair item (the orientation datum) is untouched.
- (e) The six conjectured claims have not been restated, which the success clause requires.
- (f) The register must decide whether Premise (N) registers N_dS or N_I, and whether the constant of W (the vacuum value in Planck units) is a third input.
- (g) Everything is tree level. Loop contributions to the vacuum value, the other scalars of the chain, a curvature coupling, and epochs before the rung field settled are not treated.

The success clause is not met. "Partial" is right; "settled" is not.

## Memory note

Nothing in memory bore on this task beyond the project's house rules.
