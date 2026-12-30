# Referee RQ, run 2026-12-30-decidable

Blind: findings/, work/ and the Targets section of RUN.md were not read. Every pin of the three entities is at
the store's current version. The three gate logs read 0 errors, check pass; `tp.checkone` passes for all three
(6, 6 and 4 checks). My scripts are in `verify/RQ/`: `nu_own.py`, `heavy_fix.py`, `heavy_fix2.py`,
`mirror_own.py`, and the perturbed checks `e1 e2 n1 n2 m1 m2`.

## Verdicts

| entity | verdict |
|---|---|
| synthesis.edge-condition-on-the-outgoing-sector-past-horizon-late-ingoing-sheets-and-two-horizons | SOUND WITH FIXES |
| synthesis.lightest-neutrino-mass-on-the-real-texture-with-no-120 | OVERSTATED |
| synthesis.mirror-conversion-stationarity-deposit-sensitivity-and-the-charge-term | SOUND WITH FIXES |

## 1. Edge condition: SOUND WITH FIXES

**Clause by clause.**
- (i) Proved. Assembly of (K-ii) and (D-iv); I redid the sigma products and the fibre factor by hand.
- (ii) Proved. The pinned all-states and univalence theorems ask only for invariance under the group, and the
  reference kernel is the ground state of the translations to the future on N' as on N.
- (iii) Proved from the pins (instance check below).
- (iv), (v) Algebra of two modes, proved. Every sentence about the field's modes is a reading under (Sc), which
  the store does not hold; (Sc) is named in the statement, technical text and one-liner.

**The Painleve-Gullstrand field on r > 0 as an instance of the collapse setting.** Hypotheses one by one:

| hypothesis | holds? |
|---|---|
| spherically symmetric, smooth derived metric on O | yes on r > 0 |
| O globally hyperbolic | yes; also by a second route: {V > 0} is a future set of the Kruskal region, so J+(p) and J-(q) meet inside it |
| Schwarzschild field in this gauge on O_ext | yes, O_ext = O |
| neighbourhood of a piece of the sheet v = c across r = 2M | yes, every c |
| (S) | yes, rho_1 = infinity |
| (V), hence (A) | v is smooth and increases on timelike curves; "v > v_1 lies in O_ext" is trivial |
| (Had) satisfiable | yes, from the pinned existence Fact; the Cauchy surface is R x S^2, simply connected |

The words "a hole formed by collapse" and the pins' "not claimed: the eternal hole" are descriptions, not
hypotheses. I searched the three pinned proofs for uses of O and of matter and found only global hyperbolicity,
compactness and (A); I did not re-prove those three theorems line by line.
The Cauchy-surface argument in (b) is complete (all past and future end cases covered).

**The stored eternal branch with Premise (I)(b).** Recomputed: (1 - G) n_h = n with n_i = 0 gives
n_h = n/(1 - G) and flux G n/(1 - G), not G n. No state if n > 1 - G. Correct.

**Perturbations.** e1 (sign of one entry of the mixing matrix) and e2 (dv = dt + dr x/(2 + x)) both fail the
check they should.

**Fixes.**
1. (v)(b), "So the conditions on the two future horizons hold as well exactly when ...". Only the occupancies of
   the exterior modes are computed. The conditions are statements about the whole generator, including the
   correlations across the edge, so "exactly when" is proved in one direction. Replace by: "So the occupancies
   that the conditions on the two future horizons require, n_b and n_c, are met exactly when
   Gamma(n_c - n_b) = 0, that is, Gamma = 0 or kappa_b = kappa_c; this is necessary for those conditions, and
   sufficiency on the whole generators is not claimed." The later "only when" and the one-liner's "only if" stand.
2. (v)(b) uses the two past carriers as orthogonal summands. Add to (Sc): "for two horizons, the carrier spaces of
   the two past horizons are orthogonal in the one-particle space".
3. "What changes if branch (1) ... is posed on the outgoing sector" is unlabelled. Its sentence "(Had-K) with
   (Stat) gives both sectors at once" is stored for N only (clause (v) of the Kruskal theorem). Head the paragraph
   "(argued)", or prove the N' case in (ii).
4. Lay: "a single standard regularity condition covers both" should add "for late times and close to the horizon".

**Open problem.** Success clause of op.r-premises-external: not met, and the entity says so. The item of
28 December is met in its first two parts; the two-horizon part is met for a mode pair, given (Sc). Absent is the
right ledger label. The entity's correction ("fail together" is a statement about one state) is right.

## 2. Lightest neutrino mass: OVERSTATED

**What is certified.** Clauses (i), (ii), (iii) are proved. Clauses (iv) to (vi) are certified at nine rational
points: existence at points, not a search of a region. I recomputed all nine by another exact route
(characteristic polynomial, bisection to 10^-40, Lagrange projectors in rational intervals). All quoted
observables agree. Two of them:

| point | s12^2 | s23^2 | s13^2 | lightest mass (meV) | sum (meV) |
|---|---|---|---|---|---|
| (a) | 0.276890 | 0.435520 | 0.022386 | 0 | 58.07 to 59.24 |
| stored branch | 0.310045 | 0.513996 | 0.022165 | 2.764 to 2.820 | 61.35 to 62.59 |

**Defects.**
1. **The 45 meV point is outside the stored normal-ordering ranges.** It has sin^2 theta_23 = 0.596339. The pinned
   Fact gives, for normal ordering, [0.430, 0.596] and [0.435, 0.585]. It passes only because the window is the
   union with the inverted-ordering analyses (upper edge 0.597). With the upper edge at 0.596 the check of clause
   (v) fails (perturbation n1). So "fits in normal ordering with lightest mass above 44.9 meV" is not a fit of the
   normal-ordering data. The other eight points each lie inside one single analysis of their own ordering.
   Replacement points, certified by my route inside the first normal-ordering analysis ([0.430, 0.596],
   [0.02023, 0.02376]) and the other stored windows:
   - norms of A and B below 1, lightest mass above 25.8 meV, sum above 109.0 meV:
     (-33001/156250, -583413/2000000, -779997/10000000; 675633/2000000, 1657793/5000000, -1347787/2500000;
     144788387/10000000);
   - norm of B below 1.31, lightest mass above 47.5 meV, sum above 165.0 meV:
     (-315899/1250000, 62663/10000000, 67937/5000000; 94417/125000, 2587089/2000000, 592227/10000000;
     -17629327/2000000).
   Both have sin^2 theta_23 = 0.5955, close to the edge. They came from a local float search and are existence
   statements only. Define the windows per ordering and per analysis, not as the union.
2. **An interval is asserted from points.** "Without (H) the sum of the masses of the texture is any value from the
   floor to above 157 meV within ||B|| < 1" is not proved: no path of fitting points is given. Replace by:
   "Without (H) the texture has fitting points with sum at the floor, near 62 meV and above 109 meV; that every
   value between is taken is not proved."
3. **The one-liner is false as written.** "the lightest mass vanishes exactly on a surface with b_0 <= 0":
   B = b_0 E with b_0 = 0.286 has D = 0 and a massless state, and it is the stored first-stage instance; the
   entity's own (ii) says so. Same error in "the centre of that region is the surface D(b) = 0, on which
   b_0 <= 0". Replace by: "vanishes exactly when b_0 b_1^2 + (b_1 - 2b_2)^2 = 0, which with a second stage
   present needs b_0 <= 0".
4. **The reason given for not contradicting the stored exclusion is wrong.** The text says that exclusion holds
   "where the second stage is small against the first". The pinned sum rule and no-120 claim have no such
   hypothesis: X is an arbitrary odd matrix. What fails is the breaking lemma's expansion:
   ||B||^2 |M_3/alpha| is at least 4.6 at every point of (iv). At point (a) the lemma's order gives
   m_1/m_2 = 0.166 where the exact value is 0. Replace by: "is a statement at that order, which needs
   ||B||^2 |M_3/alpha| small; at every point of (iv) it is above 4". Drop the ratio argument from the formal text
   and the proof.
5. "(b_0 > 0), the sign of the stored instances": theta23-at-s3-s2-direction (iv) stores an instance with
   delta = -0.286, and it is the one inside the measured window. Write "the sign of the stored perturbative
   instance"; same for "the stored sign" in the technical text.
6. (iii), "every fitting point with rho > 0", and the technical "on every point that fits the data ... of order one
   or larger" need "with ||B|| < 3" and "with ||B|| <= 1" respectively.
7. Past cone: Premise (H) is in it, through neutrino.rank-one-seesaw-ordering-sum-double@9, used here only for the
   two splitting windows. The argument does not use (H), but the store lists the result as holding given (H). Take
   the windows from another source, or say this in the statement.

**Float results.** The region's boundary is said to be undetermined in the formal text and the sampled figures sit
in the record, labelled computed. The technical text carries one, "no lightest mass below 0.66 meV", labelled
"computed and not proved": acceptable; the record is a better place. Apart from defect 2 no level gives a region,
minimum or boundary as proved.

**Inverted ordering.** The exclusion is a proof, not a failed search: a real mixing matrix has sin delta_CP = 0 and
both stored inverted three-sigma ranges miss 180 and 360 degrees. It holds at three sigma. With the phase set
aside, existence is certified.

**Premise (H).** The text says (H) selects a region and is neither forced nor excluded. With defects 1 and 2
repaired that is supported. Whether (H) is restated is not decided in the statement; it should be listed as a
decision for the maintainer, which the record does not do now.

**Perturbations.** n1 above; n2 (b_1 + 2b_2 in D) fails the determinant and locus checks.

**Open problem.** Success clause of op.second-order-breaking: not met. The item of 28 December: the inverted
question and the mass-sum reading are answered; "the region ... certified" is not, only points in it.

## 3. Mirror conversion: SOUND WITH FIXES

**Recomputed** from the potentials of the physical multiplets, no charge basis and no Gram matrix, both phases:

| phase | n_B, flavours separate | slope | slope, flavours equilibrated |
|---|---|---|---|
| unbroken | 6/13 D1 + 12/37 (D2 + D3) + 198/481 n_e | 7821/6734 | 869/994 |
| broken | 206/461 D1 + 140/461 (D2 + D3) + 198/461 n_e | 1221/922 | 407/406 |

The condensate form gives 4(77 + 27x)/(869 + 333x), and the charge term is -(88/79) x/(869 + 333x). All agree with
the entity. The quoted slopes hold for separately conserved lepton flavours and an equal-flavour deposit; the
formal, technical and one-liner texts name the first. In (iv) the potential is convex in x, so the local minimum at
v = 0 is also the global one: "phase" is justified.

**Hypothesis (C)** is named in the setting, in (iii), in (iv) and in the one-liner. **Threshold ratios**: I get
1.77 to 1.84 x 10^-3 and 1.31 to 1.48 x 10^-3 from the stated inputs. They are labelled argued in the formal
reading, technical text, proof and record, and no ratio is in the check.

**Perturbations.** m1 (condensate weight 5 for 6) and m2 (weak boson weight 6 for 4) fail as they should.

**Fixes.**
1. Lay: "A mirror colder than roughly two thousandths of our temperature loses the conversion altogether"
   contradicts the entity: about 1.8 x 10^-3 is where the unbroken phase is lost, conversion ends at 1.3 to
   1.5 x 10^-3. Replace by: "Below roughly two thousandths of our temperature the mirror has no phase of unbroken
   weak symmetry, and somewhat colder still, near one and a half thousandths, the conversion stops; both figures
   are estimates, ...".
2. (ii), "The full-equilibrium values are n_e^eq = -3/79 n_{B-L} and -7/111 n_{B-L}" holds for equal flavours only.
   In general it is (-185 D1 + 52 D2 + 52 D3)/711 and (-95 D1 + 16 D2 + 16 D3)/333. Add "at equal flavours".
3. (M) must name T_0^2 > 0; (iv) uses 1 - T_0^2/T^2 < 1.
4. (L) uses the massless form, so mass corrections to the susceptibilities, which are also of first order in x,
   are left out of Delta V. Say so in (iii): "exact within (L)"; the record's "first order of an exact expression"
   needs the same words.
5. Past cone: the premise on the mirror's deposit, whose supporting calculation this entity stores, is in it
   through the pins. Add: "none of the postulates in the past cone, the deposit premise among them, is used in the
   argument". The ledger label (absent) is right.

**Open problem.** Success clause of op.matter-asymmetry-origin: not met. Item (l): stationarity and sensitivity are
done; the effective potential beyond mean field and the lowest ratio are not.

## Overlaps

No duplicates or contradictions among the three. The mirror entity revises the unstored 1.7 x 10^-3 quoted in
dark-matter.premise-mirror-deposit-thermal-in-conserved-charges to 1.3 to 1.5 x 10^-3 (argued); that premise's text
should point here. The neutrino entity's formal text and the open-problem record give different reasons for the
stored exclusion not extending; the record's reason (the lemma's order) is the right one.

# Second pass

Read again: the three folders as revised, still blind to findings/ and work/. `tp.checkone` passes for all three
(6, 6, 4 checks) and the three check4-final logs read 0 errors, 0 other findings. Script: `verify/RQ/second_pass.py`;
it parses the ten neutrino points from the formal statement itself, not from check.py.

| entity | first pass | second pass |
|---|---|---|
| edge condition | SOUND WITH FIXES | SOUND WITH FIXES (one sentence) |
| lightest neutrino mass | OVERSTATED | SOUND WITH FIXES (one sentence); no longer overstated |
| mirror conversion | SOUND WITH FIXES | SOUND WITH FIXES (one clause) |

## Lightest neutrino mass

All ten points were recomputed by my route, each tested against one analysis at a time. The named analyses are
right for every point: (a), (d), (e) and the stored-branch point in both normal-ordering analyses; (b), (c) in the
second; (f) and the two new points in the first; the inverted point in the second inverted analysis.

| new point | lightest mass (meV) | sum (meV) | norm of B | s12^2, s23^2, s13^2 |
|---|---|---|---|---|
| first | 25.893 to 25.988 | 109.08 to 109.48 | 0.9950 | 0.343999, 0.595500, 0.020280 |
| second | 47.581 to 47.890 | 165.07 to 166.14 | 1.3000 | 0.344000, 0.595500, 0.023710 |

First-pass points, one by one:
1. Point outside the normal-ordering ranges: fixed. The 45 meV point is gone and the windows are per analysis.
2. Interval claimed from points: fixed at every level. The formal text, proof, technical text, lay text and
   one-liner say existence at points; none gives a region, minimum or boundary as proved. The float figures are in
   the record, and one (0.66 meV) in the technical text, labelled computed.
3. One-liner: fixed and true ("with a second stage present needs b_0 <= 0").
4. Reason for not contradicting the no-120 exclusion: fixed and true. ||B||^2 |M_3/alpha| is 4.69 at (b) and at
   least 12.7 at the others; the lemma's order gives 0.166 at (a).
5. "Stored perturbative instance": fixed. 6. Conditions on ||B|| in (iii): fixed.
7. Dependence on (H): described correctly. (H) is a tested threshold; the pin supplies two splitting windows; the
   record says that the store's "holds given" list comes from that pin. Restating (H) is left to the maintainer.

**Fix.** Under "What follows for Premise (H)", the sentence "On those points the mass sum of Proposition ...(2) is met
as its lower bound and not as a value" is wrong for point (a), whose sum is the floor. Replace by: "Over these
points the mass sum of Proposition ...(2) is a lower bound, reached at (a), and not a value."

## Mirror conversion

**The rebuttal stands.** At fixed flavour charges the full-equilibrium state has n_B = c n_{B-L} for every flavour
distribution, and n_B is linear in n_e, so the slopes hold for every deposit when y_e is measured from the
equilibrium value at its own flavour charges. Checked with my own coefficients in both phases at (1/2, 1/5, 3/10) and
(-3/4, 2, -1/4). My first-pass text and my reply were too strong in asking for an equal-flavour deposit; only the
values -3/79 and -7/111 need a condition on the flavours.

**Fix.** The statement overshoots in one place: with y_e measured from -3/79 and -7/111 "they hold for a deposit with
equal flavours only". They hold exactly when D_1 = n_{B-L}/3, whatever D_2 and D_3 are; for example
(1/3, 3/5, 1/15). Replace by: "they hold exactly for deposits with D_1 = n_{B-L}/3, equal flavours among them". The
proof's "for an equal-flavour deposit when it is measured from ..." is true as it stands.

The other first-pass fixes (lay figures, T_0^2 > 0, "exact within (L)", the past-cone sentence) are applied at every
level that needs them.

## Edge condition

(v)(b) is now a necessary condition in the formal text, proof, technical text, lay text and record, and the claim is
true. The "What changes" paragraph is labelled argued and says that the N' case of (Had-K) is not carried out. The lay
sentence has its late-time qualifier. (Sc) names the orthogonality of the two past carriers.

**Fix.** The proof of (v)(b) now takes that orthogonality from (Sc), while the statement still says that (Sc) is
"used only in the readings of (iv) and (v)" and (v)(b) concludes "the two modes are uncorrelated" without naming it.
In (v)(b), after "Let a_b, a_c be modes of the exterior halves of the past generators of two horizons", insert
"whose carrier spaces are orthogonal summands, as in (a)". In the proof replace "orthogonal summands of the
one-particle space by hypothesis (Sc)" by "orthogonal summands as assumed in (b) (for the field, part of (Sc))".

## Success clauses

Unchanged: none of the three is met; the items of 28 December stand as in the first pass.
