# fixes-TA (fix round, run 2026-12-04-top-problems)

Entity: synthesis.boundary-tame-degenerations-double-to-tame-walls-and-the-painleve-gullstrand-class
(referee RT, E1: SOUND WITH FIXES). All seven fixes applied in place; no rebuttal.

runcheck (lock 0): 7/7 PASS after the edits. check4: pending (orchestrator). lint, validate: pending
(orchestrator).

## Referee fixes
1. (X) versus (B). In the formal Reading and in the extraction note "(X) for the variable-weight boundary
   degenerations" is now "Setting (B) (smoothness in the defining element)". The note adds that given (B),
   (X) always holds by Seeley's theorem (from memory, not used), so the real restriction is smoothness in s.
2. Clause (1) carries the referee's sentence verbatim (smoothness in s cannot be weakened to smoothness in
   s^(1/2): [[0, u], [u, 0]], s = u^2). Proof: one paragraph. Technical level: one clause. Check: the
   example pinned in check_wall_data_and_jacobi_formula (det -u^2, rank 0 at u = 0, rank 2 elsewhere).
3. Lay: "as they can in the cases used" replaced by the referee's wording (centre of a non-rotating
   uncharged black hole, with or without a cosmological constant).
4. Clause (3c): added the region where 2M + Lambda r^3/3 > 0 (all r > 0 for Lambda >= 0;
   0 < r < (6M/|Lambda|)^(1/3) for Lambda < 0, outside which beta is not real and the class does not apply).
   Proof: same.
5. Reading: added the referee's precision (clause (2) covers results whose proofs use only the bundle with its
   form; results that use V = T^*M itself need the anchor of the weighted module and are not covered).
6. Check labels: "22 exact samples" -> "23"; the one-sided-limits check is now labelled (3b), the
   regular-centre check keeps (3d); docstring aligned.
7. Clause (4) extended: (2,4) "at least on" 0 <= r <= m^2, and for every r > r_* when 2|mu nu| < m^2 (proved:
   det h affine with positive slope and positive at 0; check samples r = 2 m^2 and r = 10 added). Technical
   level aligned.

## Bridge items
- L7: the extraction note now cites TB's Kerr-ring entity (filed alongside): its faces are the example for
  fix 2, and on its open annuli (B) and (X) hold so clause (2) applies. No pin (not a premise).
- L8: no change to the entity (it makes no claim about cluster H). My findings sentence under "Unexpected
  links" was wrong as written (the edge of (H_E) is on the horizon, which is corank zero by clause (3a), not
  at E); corrected in findings/attack-TA.md, keeping only the T-side support for HB's H2.
- C5(d): findings/attack-TA.md case table and proposed record text amended for the Kerr ring (two
  boundary-tame annuli, corank two on the faces) and for the charged centre (second order counted in r).
- C5(a): my proposal to re-kind with a new id would repoint 43 files; Leon's decision DT re-kinds in place
  semantics-wise (maintainer's choice of id). Entity text is consistent with DT either way: it calls
  sheaf.tameness a definition stored as a postulate and has no assumes edge.
- C5(c): the convention sentence for note.sheaf.boundary-tameness-stated (first order in r, order two in
  u = sqrt(r), entries smooth in the defining function itself) is the maintainer's; clause (1) and (3b) now
  state both halves.
- C9: the entity carries no extraction.open_problem field (nothing to drop).

## Not changed
Title, status, pins, version. No other store file touched.
