# Fixes, JB (synthesis.regge-wheeler-gauge-reached-uniquely-and-algebraically-for-l-at-least-two)

Source: verify/RWJ.md item 4 (verdict: correct, every recomputation agrees; one overclaim, one loose hypothesis,
one scope remark); findings/bridges.md L4, L5(c). All applied in place; no rebuttals.

1. Hypothesis of (4), (5) (RWJ 4, sharpness): "Let L not in {0, 2}" replaced in both clauses by the referee's
   wording verbatim: "Let P'' - cot(theta)P' be not identically zero (by (7): every L other than 0, 2, and every
   nonconstant P at L = 0 or non-multiple of cos theta at L = 2)". Clause (7) (formal) and the proof of (7) now
   say the vanishing cases are exactly P constant (L = 0) and P a multiple of cos theta (L = 2), that the
   second-kind solutions at L = 0, 2 do not vanish, and that L not in {0, 2} is sufficient, not necessary. The
   proof of (3) now justifies reading off (dK, dG) by the injectivity of (K, G) -> (KP + GP'', KP + G cot P'),
   which needs only that hypothesis. Note and technical text: "exactly at L = 0 and L = 2" changed to the
   referee's "exactly for P constant (L = 0) and P proportional to cos theta (L = 2), the regular harmonics
   l = 0, 1".
2. Overclaim (RWJ 4): one-liner, technical text, formal Consequence, proof's Consequence and note now carry the
   referee's weaker statement verbatim: "so, given (C1), (C2) holds channel by channel and for every finite sum
   of channels; for the full field it holds given also the convergence of the summed displacement". J3's spin-2
   reduction is said to rest on (C1) and, for the full field, on that convergence (no longer "(C1) alone"). Lay
   text restated the same way.
3. Scope r > 2M (RWJ 4 remark): Consequence (formal), technical, proof, note and lay now say the statement is on
   r > 2M, the displacement (factor 1/f) is not uniform up to the horizon, and the gauge-invariant closed forms
   of (6) are what the near-horizon limit can use.
4. Decisions in the note: added the referee's decision (whether (C2) of the linearised-field entity is marked
   "proved given (C1), channel by channel", convergence left open).
5. Bridges L5(c): the note records (argued, no pin) that JA's imports
   synthesis.imported-spherical-harmonic-decomposition-of-the-sphere and synthesis.imported-hodge-decomposition-theorem
   reduce (C1), apart from the axisymmetric reduction, to the absence of nonzero transverse trace-free symmetric
   2-tensors on the sphere (cited from memory). Not pinned: pinning would not discharge (C1), and the entity
   does not use (C1) in any proved clause.
6. Bridges L4: findings/attack-JB.md A1 scoped: "no charged sector at all" only for transforms with
   incommensurable row entries; in JA's exact octahedron case the charged sectors are JA's flip bilinears
   (least charge sqrt2) and the s-wave needs sqrt6. The criterion q O_alpha in Z^N stands.

Checks: unchanged (no check text was faulted; the referee's three perturbations were all caught).
`flock /tmp/gate-1.lock python3 colony/runcheck.py store/claims/<id>/check.py`: 8/8 pass.

check4: pending (orchestrator)
