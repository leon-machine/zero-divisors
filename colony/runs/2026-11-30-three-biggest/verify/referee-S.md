# Referee S: the primordial spectrum (op.descent-state-and-spectrum)

Blind referee. Read: REFEREE.md, BRIEF.md (referee role), RUN.md (S target, filing, language, standards), both
entities in full (entity.md, proof-main.tex, check.py), the pinned premises at their pinned versions, the class-D
postulates' formal levels, the open-problem record. Not read: findings/, work/.
Scratch: `verify/referee-S/` (postulates.py, grep_postulates.py, e1_recompute.py, e2_recompute.py, perturb.py,
p1a..p1f/, p2a..p2c/).

Gates: `flock /tmp/gate-1.lock python -m tp.checkone <id> --store store`: both entities 6/6 pass.

---

## Entity 1. synthesis.band-data-of-the-descent-are-free-on-the-stored-postulates-and-no-stored-later-source-supplies-them

### Verdict: OVERSTATED (the computations are right; the headline rests on an argued reading and is filed as proved)

### What I recomputed (all agree)
- **The list of postulates.** I scanned every `store/claims/*/entity.md` independently for `status: postulate`:
  74 ids. They are exactly the 74 in the table, with the same versions, none missing and none extra. Store
  totals: proved 1119, imported 229, postulate 74, conjectured 31, refuted 16.
- **Clause (i).** I rebuilt the regular solution by a Frobenius recurrence, c_{n+2}(n+2)(n+5) = -c_n, with my own
  sin/cos recurrences. That gives: the stored projection is exactly 3/2 to order 26, so zeta_inf = -(3/2)A0;
  the comoving contrast over zeta_inf is 4/3 x^2 - 2/15 x^4; psi/A0 = 3/2 - x^2/4. For the variant on the
  flat slice, zeta = -psi.
- **Clause (vii)(b).** X^3 <= 16 sigma^2/(3 pi A_s) gives X < 947, 10 and 4 for the three variances. These hold
  using A_s >= 2.0e-9 and pi > 3.14; at A_s = 2.1e-9 the first bound is 932.
- **Clause (vii)(a).** The least aH/a0H0 lies in (0.878, 0.879).
- **Clause (iii).** The largest occupation is 20449/576. The energy share is below 1e-98 **only if the shell ends
  at k2 <= about 5 k_*** (with k2 = 8 k_* it is 2.4e-98). See fix 6.

### Perturbations of the check (copies in my scratch folder)
- P1a: projection weight 1/4 -> 1/3. Caught.
- P1b: causal range 2 eta -> 3 eta. Caught.
- P1c: member 2's index 0 -> -0.01. Caught.
- P1e: shell top 4 k_* -> 8 k_*. Caught.
- **P1d: I replaced a postulate id with a non-existent one. Not caught.**
- **P1f: I changed the version of the Hadamard-deposit premise 4 -> 3. Not caught.**

So the check never consults the store for the table. The entity says the ids and versions were compared with
the store, but that comparison was made by a session script that is not filed. As filed, the table is a
hard-coded dict that cannot go stale-detected.

### Findings
1. **The headline is argued, but the status is proved.** Clause (iv) is the claim "each of the 20 class-D
   postulates is satisfied by all members", and the entity labels it argued. The proof's own tests confirm that:
   - (HD) on the perturbed field is argued (a Hadamard state exists by deformation and propagation).
   - The Kasner premises are passed by constructing a pre-descent state and a rule, chosen by the authors
     (argued).
   - Test (14), `sheaf.tameness`, says outright that "the tameness of the perturbed bracket is not examined".
     Yet formal (iv) says all 20 are satisfied.

   The "Consequently ..." sentence and the title ("free on the 74 stored postulates") therefore rest on argued
   steps. The proved parts are (i), (ii), (iii), (vii)(a), and (vii)(b) given (CS).
2. **The "same state" in channel G holds only in the separate-universe sense.** Formal (ii) says the field state
   is "the same in both members, the stored thermal deposit, homogeneous and at rest". But the first-order field
   is sourced by that matter, and the proof itself gives delta ln T_d = -psi on the flat slice. The deposit is
   homogeneous only on each member's comoving slice, to O(x_d^2). In (v), "the matter state and its second
   moments are unchanged in channel G" is false on flat or uniform-expansion slices. The correct statement is
   that those stored results do not apply: their hypothesis is a homogeneous quasi-free deposit. (S2), "free test
   fields on the unperturbed collar", and (S1), "the matter sources the perturbation as a fluid", are two models
   glued together. The scope must say so.
3. **Indifference is applied to the ensemble, not to realisations.** Each realisation singles out positions (hot
   and cold spots). Read at the level of realisations, the structural indifference premise would forbid every
   nonzero zeta, which would tie the band data (to zero). Clause (vi) lists only the dilatation reading, so its
   list of strong readings is not exhaustive.
4. **Is the identification new?** It is proved, by computation from the stored constraint (i) and the stored
   time-shift direction of the modulation result. It is not new in substance: the growing datum is the
   comoving curvature, and it is a field of local delays. That is the slice result's clause (iii)/(iv) plus the
   modulation result, and it is the standard separate-universe statement. The new part is only the explicit
   variant (psi, 0, 0) -> delta_H = psi/(3X^2).
5. **The second half is scoped correctly in formal (vii)**: the stored stages, sources obeying (CS) before entry,
   the stored defects after entry, with the gaps named. It is **not** scoped in the title or in the lay text.
6. **Clause (iii) has an internal inconsistency.** t must equal 1 off the shell and be continuous. But t^2 = 64
   or 144 at k = k_*/4 and k = 4 k_*, so the shell must extend beyond [k_*/4, 4 k_*]. The energy bound, however,
   uses k2 = 4 k_*.
7. **Is the measured record "by hand" said at every level?** The formal and technical levels name it as the
   record's values, and the extraction note calls it an instance. The **lay and one-liner levels do not say that
   it is put in by hand and is not a mechanism.**
8. Clause (ii) omits a hypothesis that the proof uses: T_d <= 10^12 GeV.

### Fixes
- Status: either `conjectured`, or keep `proved` and restate, at every level, as follows (the true weaker
  statement):

  > Proved: two explicit first-order descents with the same zeroth-order deposit and band data (A_s, n_s) and
  > (A_s/10, 1), and two deposits of a free scalar related by a shell Bogoliubov map.
  > Mechanical: the 74-row table equals the store's postulates at the listed versions.
  > Argued: each class-D postulate is satisfied by every member, on the collar only (the perturbed field's
  > Hadamard property, the Kasner premises by construction, indifference read on the ensemble; tameness of
  > the perturbed wall not examined).
  > Proved given (CS): sources acting after the descent are bounded by (16/(3 pi)) sigma^2 X^-3.
  > Hence no stored source acting after the descent that obeys (CS), apart from the (TT) vacuum at second
  > order and unstored active sources, supplies the band data.

- Title (88 characters): "Band data of the descent: two models against the 74 postulates; later sources on a scope".
- Formal (ii): replace "the same in both members, the stored thermal deposit, homogeneous and at rest" with
  "the stored thermal deposit, homogeneous and at rest on each member's comoving slice up to relative order
  x_d^2 (locally the same state, displaced in time)". Add T_d <= 10^12 GeV.
- Formal (iv): exclude (14) from "satisfied", or state "on the collar; the wall-level postulates (14) and (2),
  (3) only as argued".
- (v): replace "unchanged" with "do not apply (their hypothesis is a homogeneous quasi-free deposit)".
- (vi): add the realisation-level reading of indifference (it forbids every nonzero zeta).
- (iii): state the shell as [k_*/8, 5 k_*] with t interpolating, or weaken the bound to "below 10^-97".
- Lay: "checked one at a time" -> "argued, one at a time, to obey". Add: "the observed ripples were put in by
  hand; this shows the assumptions allow them, not that they explain them". Replace "nothing the series
  contains that acts after the start can make the ripples" with "none of the later causes the series holds can
  make them, if no cause correlates regions beyond its light horizon; one quantum effect of gravitational
  waves is not examined".
- One-liner: add "the record's values put in by hand (an independence model, not a mechanism)".
- Check: have `check_table_...` call `premise(pid)` for each of the 74, or assert the versions against the
  store, so that P1d and P1f fail.
- Extraction note: name the standard separate-universe and delta-N reading as prior art for the "local
  delays" identification.

---

## Entity 2. synthesis.weight-zero-scalars-against-the-anomaly-weights-count-order-and-no-stored-source

### Verdict: SOUND WITH FIXES

### What I recomputed (all agree)
- **The counts.** From the source's own table, z = -(4h + v)/3 = (-28, -8, 2), and det(s, h, z) = 75.
  rank(h, v, z) = 2, with s outside their span. A brute-force scan over n0 <= 20 and n' <= 200 finds that only
  (0, 36) cancels both weights for 48 Weyl fields and 12 vectors. n0 = 8 gives 254/7 against 37, and no whole n'
  cancels 1016 alone. No real solution of all three conditions exists for n0 in 1..30.
- **The operator identity of (iii).** I wrote my own polynomial engine:
  [Box^j, K] = 4j(Delta + j - 2) d_b Box^(j-1) holds for j = 1, 2, 3, Delta in {0, 1, -1/2, 3}, all b. At
  weight zero the operators that intertwine are j = 0 and j = 2.
- **Clause (vi).** I computed the centraliser in Cl(2,4) with GA.py as the kernel of the joint commutator map,
  using a non-blade (mixed) generating set for the Lorentz bivectors: dimension 4. It contains 1, I4, E, I4E.
  The reversion-odd part has dimension 36, and E and I4E are its only invariants.
- **Clause (viii).** I verified the identity by a different route, through a(eta) as an exact rational function
  (GA.RF), not through s:
  - a^4 E = 8(s'^3)'
  - a^4 Box R = 6s'''' - 36 s'^2 s''
  - a^4 (E + 2/3 Box R) = 4 s''''

  Under (S), 1/(192 pi^2 b) = 45/w. The ratio to A_s lies in (2.0e7, 2.2e7).
- **The McFadden-Skenderis count.** 16/(pi^2 A_s) lies in (7.6e8, 7.9e8).

### Perturbations of the check
- P2a: Weyl Euler weight 11/2 -> 5. Caught.
- P2b: 2 Delta -> 3 Delta in K_b. Caught.
- P2c: 8 doublet components -> 0. Caught.

### Literature, fetched 30 Nov
- **Boyle and Turok, 2110.06258.** Eq. (13) gives the vacuum energy as [n0 - 2n_1/2 + 2n1 + 2n0'], so the weight
  +2 is right. Eqs. (16a, b) give -28 and -8. Eq. (17) is n_1/2 = 4n1, n0' = 3n1, n0 = 0. Eq. (18) is 1/(4k^3).
  They write "As yet, we have no conclusive answer" on why 36. All of these agree with what the entity attributes.
- **Turok and Boyle, 2302.00344.** The abstract says the amplitude and tilt match "subject to two key theoretical
  assumptions". I could not confirm the entity's "assumptions its authors call unverified" from the abstract;
  check the wording against the body.
- **McFadden and Skenderis, 0907.5542.** Eq. (16) is Delta^2 = -q^3/(16 pi^2 Im B). B = N^2 q^3/256 per minimal
  scalar or vector; conformal scalars and fermions give B = 0. This agrees with the entity.

### Fixes
1. **Clause (ii) is not new in its qualitative content.** n0 = 0 is part of the source's unique solution
   (Eq. 17), and their abstract conditions the cancellation on the Higgs being emergent. The stored Fact (c)
   already records n0 = 0. So the extraction note's "the stored Fact (c) records the count relation only" is
   inaccurate. State in (ii) and in the Reading that the incompatibility with an elementary doublet is the
   source's own condition. The new part is the n0 = 8 arithmetic (254/7, 37, 1016 = 8 x 127).
2. **A candidate is missing.** The source's own second candidate for 36 is "the 36 components of the
   gravitational spin-connection field strength". That object is native to Gauge Theory Gravity: the field
   strength of Omega, a bivector-valued map of bivectors, 6 x 6. Add it to the candidates and dismiss it by the
   same test (its components are not Lorentz scalars), or list it as not tested.
3. **A near entry is missing.** The note says "no stored result treats a fourth-order scalar equation". That is
   false: `synthesis.positive-structure-and-natural-scale-actions-do-not-select-the-almost-einstein-scale` derives
   (3/2) Box^2 sigma = 0, and the biharmonic equation from the tractor Dirichlet functional, for a scale. Cite it.
   In the Reading, change "no stored field obeys it" to "no stored quantum field; the stored scale functionals
   give Box^2 on a scale of weight one, where by (iii) it is not covariant".
4. **Clause (viii) wording.** ln a is not a weight-zero density: it shifts under rescaling. Replace "the one
   weight-zero variable the stored content already has" (formal (viii), Reading, lay) with "the conformal factor
   (it shifts under rescaling)", and drop "the one".
5. **Where the amplitude belongs.** The amplitude 45/w rests on (S) and (Q), which no stored result holds, and
   without (S) it is a fit. It does not belong in the formal statement or the one-liner as a result. Keep the
   identity in formal (viii) as proved. Move the amplitude to the Reading, labelled "computed under (A), (E),
   (S), (Q); (S) and (Q) held by no stored result". Drop it from the one-liner. In the lay text, add "under two
   further assumptions the series does not make" to "twenty million times too strong".
6. **Title.** "no stored source" is argued (by search), and only the Cl(2,4) part of it is proved (clause (vi)).
   Retitle "Weight-zero scalars against the anomaly weights: the count and the order of the equation" (88
   characters), or label the clause argued wherever it appears.
7. **Clause (iv) label.** It uses the tractor-valued Thomas operator, which is not in the stored Fact, and fixes
   the sign of the tractor connection by a prolongation property. Label it "computed, with a form of the
   operator cited from memory".
8. **The McFadden-Skenderis comparison.** The count is of fields of a three-dimensional dual theory, to which
   fermions contribute nothing. Comparing it with the stored four-dimensional counts 1008 and 1016 gives size
   only. Say so in place.

---

## Point 3: consistency, and the status of op.descent-state-and-spectrum

**Consistency.** The two entities agree on scope and do not contradict each other or the stored results.
- Entity 1 puts outside itself "a structure not yet stored" and "a later premise", and it reads the scalar part
  of the gravitational field as carrying no state of its own (Premise (TT) grants states only to the
  transverse trace-free directions).
- Entity 2's (Q) is precisely such an extra grant, and entity 2 says that the series does not make it. The two
  readings coincide.
- The published weight-zero-scalar mechanism, as entity 2 restates it, is a super-Hubble datum whose correlations
  are not of finite range. In entity 1's terms that is a source that violates (CS), so a datum of the descent in
  the sense of channel G. Entity 1 classifies it consistently and does not exclude it.
- Both give index 0 for a dilatation-invariant datum, 8 to 9 standard deviations from the measured index.

**What entity 2 bounds and what it does not.** It closes the "added content that cancels the Euler weight" option
on the stored, elementary-doublet content through weight-zero scalars. That route lives at the wall and the
junction, which entity 1's collar scope does not cover. It does not touch entity 1's named gaps: the (TT)
vacuum at second order, active sources at entry other than the defects, and sources that violate (CS).
Entity 1's "not covered" list should add two items: "a state of the conformal factor (hypothesis (Q))" and
"added content (bounded by the weight-zero entity for weight-zero scalars on the elementary branch)".

**Status.** The record should **stay `reformulated`**, not move to settled or closed. After the fixes, its
"known" paragraph may record two things:
- the negative clause, on a stated scope: the band data are left free by the 74 postulates as read (argued), and
  are not supplied by the stored later sources under (CS);
- that the weight-zero-scalar route is closed on the elementary-doublet branch.

**Still open:**
1. A mechanism, or a premise or junction rule (the form of the rule in (P2)), that fixes the band data.
2. The (TT) vacuum acting at second order on the expansion of null congruences.
3. Active sources at entry other than the stored defects, and any source that violates (CS). (CS) itself is not
   derived.
4. The composite-rung branch, where 36 weight-zero scalars are forced and the lead stays alive.
5. Whether the growing amplitude is to be registered as a free input. This is a decision for Leon; it would turn
   the first half into a registration.
6. Wall-level postulates (tameness, the Kasner premises) for perturbed members, examined beyond the collar.
