# Fixes QA, run 2026-12-30-decidable (referee RQ, sections 2 and 3)

Gates run after the fixes: `python3 colony/runcheck.py store/claims/<id>/check.py` (6 of 6 and 4 of 4 pass) and
`python -m tp.lint <id> --store store` (0 errors, 0 warnings) for both entities.
check4: pending (orchestrator). Mutation test: pending (orchestrator).
Copies of the files before the fix round: work/QA/*_before_fix.*. Recomputation of the sampled figures:
work/QA/recompute.py, recompute.log.

## synthesis.lightest-neutrino-mass-on-the-real-texture-with-no-120 (OVERSTATED: restated)

1. The 45 meV point. ACCEPTED. It had sin^2 theta_23 = 0.596339, admitted only by the union with the
   inverted-ordering windows. Removed from the entity, the proof and the check. Replaced by BOTH of the referee's
   points, re-certified by my own exact route (inertia bisection and eigenprojectors in rational intervals, inside
   the entity's check), with my numbers: point one (||A|| < 0.35, ||B|| = 0.9950 < 1): sin^2 = (0.343999, 0.595500,
   0.020279), lightest mass 25.893 to 25.988 meV, sum 109.08 to 109.48 meV; point two (||B|| = 1.29999997 < 1.31):
   (0.344000, 0.595500, 0.023710), lightest mass 47.581 to 47.890 meV, sum 165.07 to 166.14 meV. Both lie inside
   the first normal-ordering analysis only, and the statement says they sit near two of its edges.
   The windows are now per ordering and per analysis in the statement and in the check (`ANALYSES`,
   `analyses_met`): a point fits an ordering only inside one single analysis of that ordering. The check pins, for
   each of the ten points, the list of analyses it lies inside: (a), (d), (e) and the stored-branch point both
   normal analyses; (b), (c) the second; (f) and the two heavy points the first; the inverted point the second
   inverted analysis. The referee's perturbation n1 (upper edge 0.596) is now the stored value, and moving an
   edge of the first analysis by 0.001 fails the check of clause (v).
   Numbers that depended on the old point, corrected at every level: "45 meV" and "sum above 157 meV" are gone;
   the statement, technical text, lay text and one-liner now quote 25.9 meV (sum above 109.0 meV) at norm below
   one and 47.6 meV (sum above 165.0 meV) at norm 1.30.
   Float figures in the record: all recomputed with the per-analysis normal-ordering windows (615008 of the 654807
   sampled solutions lie inside one normal analysis). Changes: smallest norm under (H) 0.52 -> 0.53; "no solution
   with positive M3/alpha below 10 or |M3/alpha| below 3" -> "below 12, or negative above -4.6"; "b0 > 0 under (H)
   only above about 1e5" -> "above 3e4" (the earlier figure was a refinement that had not moved, the sample
   minimum is 3.4e4); "largest lightest mass at norm at most 1: 45 meV" -> "47 meV, on the stored charged-lepton
   branch near M3/alpha = -14, NOT certified; the certified point at norm below 1 has 25.9 meV". Unchanged:
   0.057 / 0.021 and 0.66 / 0.22 / 0.022 for |b0|, 0.40 and 0.041 for the norm, 0.16 / 0.15 / 0.015 meV for the
   smallest lightest mass at positive M3/alpha, 0.66 meV on the stored branch, 0.61 and 0.72 meV at the stored size.
2. Interval from points. ACCEPTED. The sentence is replaced by existence at the certified points (sum at the floor,
   61.3 to 62.6 meV, above 109.0 meV, above 165.0 meV at norm 1.30) with "that every value between is taken is
   not proved"; the setting now says that clauses (iv) to (vi) are existence statements at the listed points; the
   proof opens with what is proved; the lay text says the range was explored by computer search only.
3. One-liner. ACCEPTED. Now "vanishes exactly when b0 b1^2 + (b1 - 2b2)^2 = 0, which with a second stage present
   needs b0 <= 0"; the same wording in the formal reading; "the centre of that region is the surface ... on which
   b0 <= 0" is removed.
4. Reason for not contradicting the stored exclusion. ACCEPTED. The ratio argument is dropped from the formal text
   and the proof. New text: the exclusion is a statement at the Lemma's order, which needs ||B||^2 |M3/alpha| small;
   at every point of (iv) it is above 4. Added to the check (clause (iv) function): a rational lower bound of the
   operator norm (`norm_floor`), ||B||^2 |M3/alpha| > 4 at each of the six points (least value between 4.69 and
   4.70, at (b); the others above 12), and the Lemma-order value of m1/m2 at (a), between 0.166 and 0.167
   (`lemma_order_ratio`), which confirms the referee's 0.166.
5. "the sign of the stored instances". ACCEPTED: "the sign of the stored perturbative instance" in (ii), in the
   technical text and in the check's comment.
6. (iii). ACCEPTED: "with rho > 0 and ||B|| < 3" in the formal clause; "with ||B|| <= 1 and positive M3/alpha ...
   above 0.67" in the technical text.
7. Premise (H) in the past cone. ACCEPTED by saying exactly how the result is independent: a paragraph "Standing of
   Premise (H)" in the setting (the rank-one proposition is used only for the two splitting windows it quotes from
   the data; none of its clauses or premises enters any step; (H) is a threshold that is tested), repeated in the
   technical text, the proof's opening, the one-liner ("which is not assumed") and the record. I did not move the
   windows to another source: no other stored entity holds the two splitting windows. The store will still list the
   result as holding given the postulates of that pin's cone; removing that listing needs the windows as an
   imported Fact of their own, which is the maintainer's to create (decision below).
Also: the record now says that restating (H) is left to the maintainer (the referee's last remark).
Not changed: title (neutral); clauses (i), (ii), (iii) and the inverted-ordering clause apart from naming the
analysis the inverted point lies inside. Status stays proved: every clause is a theorem or an existence statement
certified at points.

## synthesis.mirror-conversion-stationarity-deposit-sensitivity-and-the-charge-term (SOUND WITH FIXES)

1. Lay text. ACCEPTED, the referee's sentence in substance: no unbroken phase below roughly two thousandths,
   conversion stops near one and a half thousandths, both estimates.
2. n_e^eq. ACCEPTED: the general values (-185 D1 + 52 D2 + 52 D3)/711 and (-95 D1 + 16 D2 + 16 D3)/333 are in (ii),
   with "at equal flavours" for -3/79 and -7/111; both are now pinned in the check.
3. (M) names T0^2 > 0; the proof of (iv) cites it.
4. "Exact within (L) and (C)" with the sentence on mass corrections to the susceptibilities: added to (iii), the
   technical text, the proof and the record; the one-liner says "within linear response with the massless form".
5. Past cone: the sentence is in the hypotheses paragraph, the technical text and the record.
6. Coordinator's point, "the quoted slopes need separately conserved flavours and an equal-flavour deposit".
   First half ACCEPTED and stated in (ii), the technical text and the one-liner, with the other pair (869/994,
   407/406) for equilibrated flavours and the sentence that the convention is not decided here. Second half:
   PARTIAL REBUTTAL, by computation (now in the check). The slopes 7821/6734 and 1221/922 hold for EVERY
   distribution of the deposit over the flavours provided y_e is measured from the full-equilibrium value of n_e at
   the deposit's own flavour charges: the full equilibrium has n_B = c (B - L) for every distribution (stored
   clause (vi); 6/13 - (198/481)(185/711) = 12/37 + (198/481)(52/711) = 28/79, and the broken analogue = 12/37) and is
   stationary by (i). The check verifies this at the unequal deposit (1/2, 1/5, 3/10) in both phases, and verifies
   that with y_e measured from the equal-flavour value the same deposit does NOT give that slope. So what needs
   an equal-flavour deposit is the pair of quoted equilibrium values, and the statement now says both things.
7. Bridge notes for cluster Q: the flavour convention is stated as undecided (it stays a decision); the sentence on
   the stored gravitational floor now says none of the three figures is certified.

## Could not fix
- The stored listing "holds given (H)" for the neutrino entity (see 7 above): needs a new imported Fact for the
  splitting windows, which I may not create in the fix round.
- The boundary of the (H) region remains computed, not certified, as before.

## Changes to "Decisions for Leon"
- New: import the two splitting windows as a Fact of their own (source: the global fit already imported for the
  angles, whose table also carries the splittings), so that results using only the windows do not inherit
  Premise (H) through neutrino.rank-one-seesaw-ordering-sum-double.
- Decision 2 of my findings (whether the delta_CP range counts as a stored window) now has a companion: the angle
  windows are per analysis, and three of the ten certified points lie inside one normal-ordering analysis only;
  say which analysis the series takes as its reference, or keep "at least one".
- Decision 3 is sharpened: the largest lightest mass found at norm at most 1 (47 meV, uncertified) sits on the
  stored charged-lepton branch; if the certified exclusion on that branch is queued, certify this maximum with it.
- Decision 5 (flavour convention of the mirror slopes) stands, with the addition that the slopes do not need an
  equal-flavour deposit when y_e is measured from the deposit's own equilibrium value.
- Superseded figures in my findings file attack-QA.md: the 45 meV point and "sum above 157 meV", and the three
  sampled figures listed under point 1 above.

## Second pass (referee RQ, section "Second pass")
- Neutrino entity, formal reading: the sentence is replaced by the referee's wording, "Over these points the mass
  sum of Proposition ...(2) is a lower bound, reached at (a), and not a value."
- Mirror entity, clause (ii): "they hold for a deposit with equal flavours only" is replaced by "they hold exactly
  for deposits with D_1 = n_{B-L}/3, equal flavours among them". Confirmed by computation and added to the check:
  n_e^eq = (52 n - 237 D_1)/711 and (16 n - 111 D_1)/333 at total n, which equal -3n/79 and -7n/111 exactly when
  D_1 = n/3; the check now verifies the slope at the deposit (1/3, 3/5, 1/15) in both phases. The proof's sentence
  is left as it stands, as the referee says it is true.
- Gates after these edits: runcheck 6 of 6 and 4 of 4 pass; tp.lint 0 errors, 0 warnings on both.
  check4: pending (orchestrator).

## Final gate (W215)
- Both proofs now cite every pinned premise with \\claimref at the step where it is used (neutrino: the direction and the m_mu/m_tau window, the P12-odd second stage, the no-120 symmetry and the stored exclusion; mirror: the cited theorem, the charges of the sixteen, the imported relation). No pin removed. Store check layers 1 to 3: no W or E line for either entity; runcheck 6/6 and 4/4; tp.lint clean.
