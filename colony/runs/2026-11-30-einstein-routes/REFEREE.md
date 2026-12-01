# Referee brief, run 2026-11-30-einstein-routes

LAB = /home/claude/zero-divisors (branch run/2026-11-30-einstein-routes). Read colony/BRIEF.md (role: referee)
and the sections "Request", "How results are filed", "Language rules" and "Standards" of this run's RUN.md.
You are blind: do NOT read colony/runs/2026-11-30-einstein-routes/findings/ or work/. You may read the store
(python3 colony/labcli.py <tool> '<json>'; call conventions first), the entities under review (entity.md,
proof-main.tex, check.py) and anything they cite, and the earlier run's stored results.

Context. op.einstein-from-the-field-theory: Einstein's equation follows from (Q) a field equation affine in the
curvature and (C) a conserved stress map as the whole source (stored, R2). Two clauses remain underived: the
source clause and the derivative bound; four stored independence models (A scalar admixture, B unequal
couplings, C fourth-order term with a massive mode, D a curvature-squared self-source) show neither follows
from the stored premises. This run tested three candidate principles: path independence with one generator
(route 1), the frozen point selecting the two-derivative term (route 2), the low-energy reading (route 3), and
an adversarial attacker built counter-models. The maintainer wants the weakest true statement; an entity that
saves no premise must say so, and a principle that is a clause restated must be called that.

For each assigned entity:
1. Check every proof step; check that each pinned premise says what the proof needs at the pinned version.
2. Run the check (`flock /tmp/gate-<n>.lock python -m tp.checkone <id> --store store`) and break it with at
   least two targeted perturbations of your own (copy check.py to your scratch folder to perturb it; never
   edit the entity).
3. Recompute at least one key number or identity by a route of your own, in exact arithmetic, on fresh data,
   in scratch scripts under colony/runs/2026-11-30-einstein-routes/verify/<your-name>/.
4. Hunt hidden hypotheses; overclaiming in title, one-liner and lay level; labels (proved / computed /
   argued) stronger than the text supports; misquoted literature or literature cited from memory as if read;
   circularity; textbook results presented as new (Stelle, Hojman-Kuchar-Teitelboim, Brans-Dicke, Duff are
   prior art); house style (no em dashes; never "honest"/"honestly"/"load-bearing"; GA, GTG, no "curved
   spacetime").
5. Say where the entities assigned to you duplicate or contradict each other or a stored result.
6. Verdict per entity: SOUND, SOUND WITH FIXES (exact fixes), OVERSTATED (the true weaker statement, at every
   level), WRONG (counterexample), UNCLEAR (what decides it).
Write colony/runs/2026-11-30-einstein-routes/verify/<your-name>.md. Do not edit store files, do not run git
commands that change state, do not spawn agents, do not run the full-store check, do not kill processes.

## Referee R1 (route 1 and the scalar counter-model), lock 0
- synthesis.path-independence-with-one-generator-the-constraints-with-matter-and-what-it-leaves-free
- synthesis.first-order-field-with-one-scalar-mixing-in-two-frames
Points to settle:
1. First entity: is the structure-function identity (two energy densities bracket to the inverse derived
   metric times the momentum) proved for the stored scalar and Maxwell matter with the stored response, or
   assumed? Recompute the four cubic coefficients h pi pi (-2, 1/2, 1, -1/4) and the claim that they are the
   only choice making the mismatch equal the stored momentum constraint. Is "(PI) does work beyond a
   (U)-type hypothesis" proved? Are (PI) and (ONE) stated as hypotheses everywhere, and is it said plainly
   that the premise count does not fall? Hojman-Kuchar-Teitelboim and Teitelboim 1973 are cited from memory:
   is that flagged, and is anything attributed to them that they may not contain?
2. Second entity: is "a scalar mixes with the first-order field in exactly one way" proved on a stated scope
   (which operators, which derivative order)? Check the frame change exactly and the identification with
   stored model A (beta) and model C. Are the constants f0, c for curvature coupling xi_R labelled at the
   strength earned?
3. Both entities show a second scalar gravitational variable evades the source clause. Duplicate or
   complementary? If they overlap, say which clause belongs in which entity, exactly. Also compare with the
   stored four-models entity (synthesis.source-of-the-gravitational-field-what-the-helicity-two-mode-fixes-and-four-models).

## Referee R2 (routes 2 and 3: the derivative bound), lock 1
- synthesis.quadratic-invariants-of-the-frozen-point-field-strength-with-the-frame-metric
- synthesis.bound-on-derivatives-as-a-low-energy-statement-first-order-family-and-its-logarithms
Points to settle:
1. First entity: recompute the count of invariant quadratic forms of the frozen-point field strength (15 with
   the frame metric, 9 parity-even; 4 on torsion-free curvatures) and the identity eps(I,V,F,F) = Y(F,F) +
   tr(Ric0^2). Is the fourth-order symbol map's rank 2 with kernel exactly the wedge-only forms proved? Is
   "no stored structure fixes the two extra coefficients" labelled argued and scoped to the structures
   actually examined? Is the relation to Stelle-West / MacDowell-Mansouri and to the stored frozen-point
   results stated without novelty claims beyond what is new to the store?
2. Second entity: check the classification of first-order covariant conserved operators a(Q(p)) G_p + b(Q(p))
   S_p; the sign of the massive helicity-two partner; the logarithmic weights 888, 1016 and 40(1 - 6 xi_R)^2
   from the stored a_4 coefficients (recompute at least one from the stored field content); the long-range
   term 296/(45 pi) + 2(1 - 6 xi_R)^2/(9 pi) (compare with Duff and Liu if you can read it; note it is from
   the literature). Is hypothesis (L) named in title or one-liner? Is the exclusion-scale statement under
   (Nat) labelled as conditional? Does any level suggest the derivative clause is derived?
3. Do the two entities contradict each other or the stored model C (synthesis.source-of-the-gravitational-field-what-the-helicity-two-mode-fixes-and-four-models)
   on the massive mode's sign or the identification of the fourth-order terms with the Weyl square and R^2?
