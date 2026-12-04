# Fixes, WA: synthesis.every-array-has-the-matsubara-frequencies-and-the-weight-clause-is-their-real-time-copy

Referee RWJ item 1 (OVERSTATED framing; clauses (i) to (iv)(a) correct). Every fix applied in place, version stays 1
(new entity, not yet accepted). Bridges K5/K6 and Leon's decision (weight clause reworded as an identification of the
counted array, not "a definition") followed.

1. Framing, every level, referee wording verbatim:
   - one-liner: "so it can be restated as the defining property of the counted array (the self-dual array), an
     identification that stays premise content, and not a consequence of the KMS condition";
   - formal (iii): the referee's true weaker statement appended verbatim as the clause's last three sentences;
   - technical paragraph 2, Reading ("...can be restated as the defining property of the counted array; the
     identification of the horizon's modes with it remains the premise"), lay ("a choice of which set the horizon's
     counted modes are, which the standard theory does not force"), extraction note (summary and decision (1), now
     recorded as decided on 4 December 2026 in the identification wording). No "definition" claim remains.
   - Title kept: it names the equivalence, which is proved.
2. (iv)(b) relabelled: the value D(w) = 2 cosh(beta w/2) is "computed" (brackets at w/kappa = 1/3, 1/2, 1); the identity
   for all w is Euler's product, DLMF 4.36.2 (verified by the referee; not imported by me, decision (3) kept for Leon).
   Header now: "(a) and the first sentence of (b) proved, (a) given the Hurwitz Fact; the value in (b) computed".
3. No-multiplicative-anomaly remark added to (iv)(b) as a proved sentence, with the referee's proof written out in
   proof-main.tex (binomial series, Z regular at s + j for j >= 1, derivative of binom(-s, j) at 0 is (-1)^j/j,
   uniform convergence for |w| < nu_0, extension in w by analyticity); new check
   check_binomial_coefficients_give_no_multiplicative_anomaly (exact coefficients for j <= 8).
4. Proof (iv)(a): "For a given beta > 0 put kappa := 2 pi/beta".
5. Extraction note "already stored": (iii)(a)<=>(b) and the affine classification are in (Q) v4's text and in
   synthesis.q-splits-maximum-entropy-affine-weights (ii), (iv); what (iii) adds is (c) and the Matsubara wording.
6. Reading's Wald paragraph shortened to a citation of clause (iii) of
   synthesis.area-law-repointed-to-the-noether-charge-entropy (proof's Reading line and note updated likewise).
7. Weak checks: check 3 now computes KMS quantities (Gibbs state on Cl(1,1) per mode, real-time ratio
   F(t + beta)/F(t) from exact quarter-turn phases, Matsubara coefficients) on 12 arrays with weights in (1/4)Z and
   pins the computed grading set {(1/2,1), (1/2,1/3), (1/4,1/2), (3/4,1/2)}; check 5 no longer hard-codes 2: Tr 1 is
   counted as the number of nonzero orthogonal idempotents of the mode summing to 1.
8. Found while fixing (not raised by the referee): check 2 used (-1) ** m with negative m, a Python float, so part
   of its arithmetic was floating point (it passed by luck of exact binary values). Replaced by an exact sign, and
   checks 2 and 3 now assert every coefficient is a Fraction. All 7 checks pass:
   flock /tmp/gate-0.lock python3 colony/runcheck.py store/claims/<id>/check.py -> 7 PASS, 0 FAIL.

check4: pending (orchestrator)

## Second pass (verify/R2.md, SOUND WITH FIXES)
- F1: formal (iv) header now "(a) and the first two sentences of (b) proved, (a) given the Hurwitz Fact; the value
  in (b) computed".
- F2: one-liner ends "and, by the area-law entity under its hypotheses, Wald's entropy does not fix the count unit".
runcheck (lock 0): 7/7 PASS.

check4: pending (orchestrator)
