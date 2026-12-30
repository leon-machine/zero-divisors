# Referee RM3: decisions D9, D10, D11 (Premise (H) as a region; the mirror)

Scripts in verify/RM3/: `exact.py` (ten points, own route: characteristic polynomials over Q, 60 digits), `certify.py`
(new points, exact rational arithmetic through the stored check's own `observe`), `sample.py` (recount of the stored
sample), `cont*.py`, `counter*.py`, `aline.py`, `to66.py`, `last66.py` (continuation searches, float), `mirror.py`
(slopes from chemical potentials, exact, own route). `wide.py` is a random-start search that finds almost nothing;
its nulls carry no weight.

| entity | verdict |
|---|---|
| neutrino.h-second-stage-hierarchical v2 | WRONG in (C2), Refutation, technical, one-liner (norm limit dropped); the definition and (E1) to (E4) SOUND |
| records text, op.second-order-breaking | WRONG in the same sentences |
| synthesis.lightest-neutrino-mass... v1 | SOUND WITH FIXES (one missing qualifier, technical) |
| pred.neutrino-mass-sum-floor v5 | SOUND WITH FIXES (lay, first technical sentence, one-liner) |
| pred.no-neutrinoless-double-beta v2 | SOUND WITH FIXES (3.41 should be 3.39) |
| synthesis.georgi-jarlskog-weight-free... v2 | SOUND WITH FIXES (technical, lay, one-liner not narrowed; one phrase in (iv)) |
| synthesis.no-120-excludes... v2 | SOUND WITH FIXES (one-liner contradicts the stored premise) |
| neutrino.rank-one-seesaw... v9 | SOUND |
| dark-matter.premise-mirror-deposit... v2 | SOUND |
| synthesis.mirror-conversion... v1 | SOUND |

## 1. Premise (H): the main finding

R_H is defined with NO limit on the norm of B (and the certified point (e) has norm 1.338). Everything said about its
extent was sampled at norm at most 1. The premise drops that limit when it draws conclusions. Certified in exact
rational arithmetic, each inside one normal-ordering analysis, lightest mass at most 0.1 meV at every admissible scale:

- P1 = (35821/125000, -21127/500000, -20587/1000000; -1921469/500000, 390047/500000, 94019/100000; -3).
  STORED charged branch, a0 = +0.286568. Lightest mass at most 0.0698 meV. Norm of B 4.271, norm of A below 0.29. Fits both
  analyses (s12 0.2855, s23 0.5001, s13 0.02324; m_e/m_mu 0.004838, m_mu/m_tau 0.05957).
- P2 = (-252843/1000000, -7087/500000, 769/200000; -95441/100000, 18813/50000, 471707/1000000; 66).
  M3/alpha = 66 EXACTLY. Lightest mass at most 0.0881 meV. Norm of B 1.321, below that of (e). First analysis
  (s23 0.4308, s12 0.2763, s13 0.02361).
- P3 = (-253217/1000000, -7553/125000, -19073/1000000; -605959/500000, 425617/1000000, 558591/1000000; 40).
  Lightest mass at most 0.0805 meV, norm 1.624, both analyses.

So R_H as defined contains points with the stored a0 and points with the stored 66. False as written:
(C2) "The stored value ... is therefore outside the region as far as the sampling goes"; the one-liner "as computed it
excludes the stored charged-lepton branch and the stored M3/alpha = 66"; the technical "finds none on the stored
charged-lepton branch" and "not the stored +0.286"; the Refutation's charged-branch clause; the amendment and the
maintainer note. The premise's own rule applies: "A certified point of R_H on that branch would correct this clause
and not the premise." On the stored branch the computed minimum was a cap effect: least lightest mass 0.67 (norm 1),
0.55 (1.25), 0.45 (1.5), 0.29 (2), 0.18 (2.5), 0.10 (3), 0.02 (4) meV, falling to zero (float). The premise itself
notes "reached at norm 1", the edge of the domain. Not found: a point with a0 = +0.286 AND 66 together (float, few starts).
Nothing here touches (C4) or the bullets, which carry the norm limit. All sampled figures I rechecked agree: 654807
rows, 615008 inside one analysis, 1900 in the region, 117 with a0 > 0, least product 4.60, a0 ranges, rho from -4.6.

Exact fixes, if the definition stays unbounded (smallest change):
- (C2) heading: "Not the stored charged-lepton branch, at ||B|| <= 1 (computed, not proved)". Replace "The stored value
  ... is therefore outside the region as far as the sampling goes: on its branch the smallest lightest mass found is
  0.66 meV, and its instances (...) do not extend to points of R_H" by: "With ||B|| <= 1 no point of R_H was found on the
  branch of the stored value +0.286: the smallest lightest mass found there is 0.66 meV, reached at the edge
  ||B|| = 1. The limit matters: the definition of R_H has none, and at larger norm R_H does contain points of that
  branch (a certified one: P1, ||B|| = 4.27, M3/alpha = -3)." Delete the sentence "A certified point ... premise".
- (C4) append: "Beyond that norm it does not hold: P2 is a certified point of R_H at M3/alpha = 66 with ||B|| = 1.32."
- (E1), (E4) and "Ten certified points": add the two points, or say "ten in the cited Proposition". P1 and P2 need a stored
  check before the store calls them certified (add to the INST table of the lightest-mass entity; its code certifies
  them unchanged). Until then write "computed" and give the coordinates.
- "Beyond the sampled norm a continuation reaches rho = 10^3 at ||B|| = 1.23": add "and rho near 63 at ||B|| = 1.30".
- Refutation: "on the stored positive branch at ||B|| <= 1, or fixes M3/alpha positive and below 10^3 at ||B|| <= 1".
- Technical, both paragraphs, the amendment and the maintainer note: insert "at norm at most one" beside every
  mention of the stored branch.
- One-liner, end: "and as computed at ||B|| <= 1 it contains no point of the stored charged-lepton branch
  delta_c = +0.286 and none at the stored M3/alpha = 66; at larger norm it contains both kinds."
- Lay: "are not among those found" -> "are not among those found in the range searched".
Alternative, the owner's to choose: put ||B|| <= 1 into the definition. Then the exclusions are right as computed, (e)
leaves the region (five certified points inside, not six) and every "six" changes.

Other points of the brief. Definition otherwise precise (variables, windows, one analysis, threshold at every scale). The
computed/certified label is present at all four levels. The ten certified points: all ten reproduced, six inside, four
outside, norms and products as stated (least product 4.691 at (b)). "Negative branch" is indeed too strong; the premise
says "at most +0.0014", correct at norm at most 1. (E2), (E3) follow from the cited clauses.

Records (op.second-order-breaking): "as computed, a charged-lepton first stage that is not the stored +0.286 and a ratio
that is not the stored 66" needs "at ||B|| <= 1"; "(M3/alpha = 66, 176, ...) are not points of the region": true
of those instances (no second stage, so no fit), but "and the branch of Remark ... " needs the norm limit; "on the region |alpha| is
|M3|/|rho| with rho <= -4.6" is false (P1 has rho = -3): move "at ||B|| <= 1" to the front so it covers both signs; "none with
negative M3/alpha above -4.6" likewise. Attack item 3 needs the same limit; item 7(c) is answered: the region does not
exclude the stored branch, so ask it at ||B|| <= 1.

## 2. The lightest-mass entity
Formal untouched and right. Technical, "on the stored branch the search finds no lightest mass below 0.66 meV" ->
add "at ||B|| <= 1 (the value is reached at that edge)". Same addition in the first 30 December paragraph of the record.

## 3. pred.neutrino-mass-sum-floor
Excess at m1 = 0.1 meV: 0.100686 (splittings 7.3e-5, 2.45e-3), 0.100669 at the upper ends; "0.1007" right, "at most" right.
Floor 58.04 to 59.27: right. Kill condition block byte-identical to 86523db and matches the 29 December rule. The value does
not use the extent, so section 1 does not touch it. Normal ordering by definition is said in the formal and technical
levels only. Fixes: technical, first sentence: "At leading order the rank-one seesaw gives normal ordering with
m_1 = m_2 = 0" ; lay, after "with the normal ordering": "(the ordering is part of what Premise (H) now assumes)";
one-liner: "a region ... that fits the data in normal ordering, with lightest mass at most 0.1 meV".

## 4. pred.no-neutrinoless-double-beta
Over the admissible scales the five points give 3.396 to 3.519 meV ((f): 3.396 to 3.415), the sixth 1.237 to 1.262. "3.41 to
3.52" -> "3.39 to 3.52" (technical note, maintainer note, record). Angles 0.2769 to 0.2834: right. No effect on the prediction.

## 5. Georgi-Jarlskog casualty
A real casualty, and the restatement to the inequality is the right one. It was not carried up. (iv) still opens "satisfies
every postulate of the cone and of the relations audited" -> add "with Premise (H) read as its inequality". Technical "unconstrained by every
relation the store holds" -> add "(Premise (H) taken as its inequality; the premise as restated on 30 December 2026 is not
covered)". Lay "leaves every stored relation true, including the assumptions about the heavy neutrino and the top quark" -> append
"(in the form the light-neutrino assumption had before 30 December 2026)". One-liner "fixes every stored relation (...)" -> "fixes every stored relation audited (..., Premise (H) as its inequality)".
Version, amendment and credit follow the rule. Checks pass (4 of 4); no check line changed, so nothing to perturb.

## 6. Missed or underhandled users
- synthesis.no-120-excludes-hierarchical-second-stage, one-liner: "contradicting Premise (H): (H) needs a 120" now
  contradicts the stored premise. -> "contradicting the inequality of Premise (H), which at that order needs a 120".
  Title: "At the breaking lemma's order, no 120 excludes a nearly massless lightest neutrino" (owner's call).
- The maintainer's list of users of +0.286 and 66 matches my search. No entity becomes false. note.neutrino.branch-m-3
  and Premise (R) ("nearly two orders below M3 on the branch taken") describe a branch (H) no longer singles out: dated notes, not restatements.
- rank-one entity: note accurate (sums 109.08, 165.07; masses 25.89 to 25.99, above 47.58).

## 7. The mirror (D10, D11)
Slopes recomputed from chemical potentials, exactly: 7821/6734, 1221/922 (flavours separate, also for unequal flavours
(1/2, 1/5, 3/10)), 869/994, 407/406 (equilibrated); equilibrium values -3/79, -7/111. Convention stated as adopted, not derived,
in both entities. Thresholds rerun with the attacker's script (not an independent derivation): 1.778 to 1.832 and
1.316 to 1.482 e-3, first-order form 1.619 to 1.715; the stored roundings are right and labelled argued. Scope 2e-3 and
refutation clause unchanged; "no claim" at every level. No stored result uses 1.7e-3 or either slope: confirmed by search.
