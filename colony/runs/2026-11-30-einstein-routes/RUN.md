# Run 2026-11-30-einstein-routes: what is specific to this run

LAB = /home/claude/zero-divisors (branch run/2026-11-30-einstein-routes, from main at 710e79e, already
checked out). Session name for proposals: 2026-11-30-einstein-routes. Model for credit entries of
attackers: Claude Fable 5.2. Referees: Claude Opus 5.5, blind.
Read colony/BRIEF.md (standards) first. This file overrides it where they differ.

## Request
Leon, 30 November 2026, after reading the report of run 2026-11-30-three-biggest (pull request #72, merged):
"can you work on deriving the equations then", choosing all three routes below in one run.

Target: op.einstein-from-the-field-theory. The run of earlier today (COLONY_REPORT_2026-11-30-three-biggest.md,
section E, and colony/runs/2026-11-30-three-biggest/findings/attack-EA.md, attack-EB.md, fixes-E*.md: read
them first, do not redo them) left this map:
- Given (Q) a field equation affine in the curvature and (C) a conserved stress map as the whole source,
  the equation is Einstein's (synthesis.field-equation-linear-in-the-curvature-with-a-conserved-source-is-einsteins).
- Exactly two clauses remain underived: the SOURCE CLAUSE (the whole stress of matter is the source at
  first order) and the DERIVATIVE BOUND (at most two derivatives / affine in the curvature).
- Four exact independence models (synthesis.source-of-the-gravitational-field-what-the-helicity-two-mode-fixes-and-four-models):
  A scalar admixture in the source; B unequal couplings; C a fourth-order term with a massive mode;
  D a conserved self-source quadratic in the curvature at second order. So neither clause follows from
  the stored premises with (TT). Covariance with (TT) alone allows no coupling at all; one generator
  for the pair and the matter, hypothesis (U), gives the source clause on the cone and is close to the
  conclusion.
- Constraint closure at second order (synthesis.closure-of-the-first-order-gravitational-constraints-with-matter-at-second-order)
  derives the whole-stress response and one coupling given (CAN), (CON), (DS), (LOC2), (FC); (CON)
  contains the source clause, (LOC2) the derivative bound.

So the stored premises cannot give Einstein's equations: a derivation needs a further principle. This
run tests three candidate principles, each for whether it is (a) series-native (a reading of stored
objects, not a new postulate in disguise), (b) not equivalent to the clause it is meant to give
(circularity), and (c) what exactly it yields. "Solve" is the problem's success clause: Einstein's
equations from the field theory with FEWER premises than the present routes, or a proof that no algebra
of the series' objects does it. A principle that only renames a clause saves nothing, and saying so is
a result.

## Attackers and routes

### PA (constructive), route 1: path independence with one generator (targets the SOURCE CLAUSE)
Teitelboim 1973, Kuchar 1974 and Hojman, Kuchar and Teitelboim 1976 (all from memory; read before citing)
derive the constraint algebra from the requirement that evolution between two slices not depend on the
sequence of intermediate slices (embeddability, "path independence"), and with one generator of
deformations for gravity plus matter the matter's energy and momentum densities enter the constraints.
1. State path independence in the store's terms (GTG on flat spacetime, the displacement gauge of clause
   (e) of the stored definition, a slicing by spacelike or null planes). Decide whether it is a reading of
   anything stored: the transport principle (transport.transport-principle, which is about completion of
   algebras at zero divisors, so likely not), the displacement gauge invariance of the stored definition,
   the (TT) pair's null-plane data, the corner charges. Say plainly if it is new.
2. Show what it yields: does path independence for the TOTAL generator (gravity plus each stored matter
   field: scalar, Maxwell, the Dirac field of the spacetime algebra) force (CON), i.e. the source clause,
   from the matter's own deformation generators, without assuming (CON)? Compute in exact arithmetic at the
   order of the stored closure result, reusing its check.py engine.
3. Find what it does NOT yield: in particular whether a second gravitational variable (a scalar, such as the
   stored rung field with its open curvature coupling xi_R) gives a path-independent, one-generator theory
   that is not Einstein's (Brans-Dicke type). Then the route gives the source clause only relative to the
   gravitational variables being h-bar and Omega alone, and that must be stated.

### FA (constructive), route 2: the frozen point selects the two-derivative term (targets the DERIVATIVE BOUND)
Stored ground: synthesis.field-space-premise-parallel-frozen-point (FS, a postulate);
synthesis.frozen-point-integrand-on-tractor-transport-is-weyl-squared;
synthesis.frozen-point-integrand-gives-einstein-only-with-the-symmetric-slot-frozen;
synthesis.macdowell-mansouri-is-the-frozen-point-reduction-of-five-dimensional-chern-simons;
synthesis.macdowell-mansouri-principle-fixes-the-trace-free-part; synthesis.frozen-point-action-is-bf-transport-broken-by-the-blade-i-wedge-x;
the open problem's settled item op.derive-gravitational-action (negative, 1 November).
1. Classify the functionals of the Cl(2,4) tractor connection that are local, invariant under the stored
   gauge group, and built with the frozen point I: at most quadratic in the tractor curvature F, with the
   stated derivative count. Candidates: the MacDowell-Mansouri form epsilon(I,V,F,F), the tractor
   Yang-Mills form (F, star F), the Pontryagin and Euler forms, terms with D I. Compute exactly what each
   gives in GTG variables (Einstein, Weyl squared, R squared, topological).
2. Decide whether (FS) or any stored structure (the frozen point's stiffness, the 5D Chern-Simons reading,
   the tower, the duality structure) excludes the fourth-order ones. Expected (kill condition F1): it does
   not, since the tractor Yang-Mills form is gauge invariant with the frozen point present. If F1 fires,
   file the classification as the result: what the frozen point does select (the trace-free part of the
   MacDowell-Mansouri form), and what it leaves free (the coefficients of the fourth-order invariants).
3. If some stored structure does fix those coefficients (for example a Chern-Simons level, a quantised
   coefficient, a scale-free condition at the frozen point), compute it.

### LA (constructive), route 3: the low-energy reading (DERIVATIVE BOUND as leading order)
1. Restate the derivative bound as a statement about scales: the field equation is Einstein's plus terms
   suppressed by (curvature times l_P squared) times dimensionless coefficients, below a stated scale.
2. Compute what the stored content says about those coefficients: the trace-anomaly weights (888 for the
   Weyl square in channel units, 1016 Euler: synthesis.trace-anomaly-leaves-no-exact-radiation-field-at-a-tame-wall),
   the induced-gravity results (synthesis.series-content-induces-a-newton-coupling-only-through-an-unfixed-cut-off,
   the Krein-quartet result): the one-loop curvature-squared coefficients induced by the stored content,
   their running, and whether they are fixed or regulator dependent (the quadratic term B is; the
   logarithmic curvature-squared terms usually are not).
3. Show exactly what follows: models C and D excluded below which scale and under which named hypothesis
   (for example: no tree-level curvature-squared coefficient much larger than the induced one, a
   naturalness hypothesis; the massive mode of model C at the Planck scale and its ghost). State that the
   route cannot touch the source clause (models A and B are two-derivative) and check that by the models.
4. Decide whether the honest form of the problem's derivative clause is the low-energy statement, and
   propose the text.

### XB (adversarial and cross-route; also the run's bridge-hunter)
1. For each of the three principles, build the counter-model or the circularity: a theory satisfying the
   principle and every stored premise whose field equation is not Einstein's; or a proof, from stored
   results, that the principle is equivalent to (C) or (Q) given the stored premises (then it saves no
   premise). Leads: Brans-Dicke type coupling through the stored rung field and its open curvature coupling
   xi_R (route 1); unimodular gravity (the trace part of the source; stored: the unimodular mechanism in the
   Weyl-flat result); the tractor Yang-Mills term (route 2); large induced coefficients, or circularity of
   "low energy" when G itself comes only through an unfitted cut-off (route 3).
2. Read PA, FA, LA findings at the midpoint and test cross-route links (for example: does the frozen point
   plus path independence together give more than either; does the low-energy reading of the closure
   result's (LOC2) remove a hypothesis). Write findings/bridges.md with the links tested.
3. Say, at the end, which combination of principles (if any) gives Einstein's equations with fewer premises
   than the present routes (C_loc, N+, Loc for Clausius; the imported action with (FS)), counted honestly.

## Kill conditions, registered before computing (attackers add their own in their findings file first)
- P1. A theory with a second gravitational variable (scalar) is path independent with one generator for
  gravity and matter, satisfies the stored premises and is not Einstein's: route 1 gives the source clause
  only for h-bar and Omega as the sole gravitational variables.
- P2. Path independence with one generator gives the source clause only through an input equivalent to
  (CON) or (U) (circular), or it is not a reading of any stored object (then it is a new postulate, to be
  counted as one).
- F1. A local gauge-invariant functional of the frozen-point tractor connection gives fourth-order field
  equations and is consistent with every stored premise: the frozen point does not bound derivatives.
- F2. The frozen point bounds derivatives only through a premise equivalent to (Q).
- L1. The induced curvature-squared coefficients are regulator or gauge dependent with no stored datum
  fixing them: the low-energy route gives no size, only a hypothesis.
- L2. The suppression needs a hypothesis on tree-level coefficients that is (Q) restated at low energy.
- X1. Each principle is equivalent to (C) or (Q) given the stored premises: no premise is saved.

## How results are filed (as in run 2026-11-30-three-biggest)
The run lands as one pull request, so you write directly into the store, but only inside new folders you
own: `store/claims/<your-new-id>/` with `entity.md`, `proof-main.tex`, `check.py`. At most two entities per
attacker; prefer one strong one; an exact independence model or a classification is a fine entity. Copy
the structure of `store/claims/synthesis.source-of-the-gravitational-field-what-the-helicity-two-mode-fixes-and-four-models/`
or `store/claims/synthesis.second-order-stress-of-the-first-order-gravitational-field/` exactly (front
matter, four levels, extraction note listing decisions for the maintainer). `extraction.open_problem:
op.einstein-from-the-field-theory`. `proposed_by: {kind: ai, session: 2026-11-30-einstein-routes}`,
`ai_involved: 'yes'`, credit `Leon Butler` (direction) and `Claude Fable 5.2` (proposal, proof and
drafting), source `run 2026-11-30-einstein-routes`. Pin premises as `id@version` under `derivations[].uses`
and call `premise("id")` inside each check function for each premise it relies on. Status `proved` only
with a complete proof; otherwise `conjectured`, and label every clause proved / computed / argued.

You must not: edit any other store file (exception: you may APPEND a reference entry to
`store/references.yaml` with `cat >>` after checking the key does not exist); edit
`store/open_problems.yaml` (write the text you propose for the problem record in your findings file);
create postulate or imported entities or `assumes` edges (list them as decisions for Leon); run git
commit, push, checkout, stash or reset; run the full-store `python -m tp check`; spawn agents; kill
processes; touch anything outside LAB except /home/claude/scratch/<your-name>/.

Scratch scripts: `colony/runs/2026-11-30-einstein-routes/work/<your-name>/`.
Findings: `colony/runs/2026-11-30-einstein-routes/findings/attack-<your-name>.md`, written early (routes,
choice, kill conditions BEFORE computing) and kept current; it ends with "Unexpected links", "Proposed text
for the open-problem record" and "Decisions for Leon". Read the other attackers' findings files at the
midpoint and before filing; never file what another attacker filed.

## Gates on your own entity
Four attackers share 2 CPUs (and a baseline store check may be running at the start). Wrap every gate as
`flock /tmp/gate-<0|1>.lock <command>` (PA and FA use lock 0; LA and XB use lock 1) and keep heavy scratch
computations short or niced (`nice -n 10`).
    python -m tp.lint <id> --store store
    python -m tp.checkone <id> --store store
    python -m tp.mutants <id> --store store      # slow; run once, when the checks are final
All three clean before you report. W413 (weak check) means a check does not notice perturbed integer
literals: pin counted or computed values.

## Language rules (the maintainer's standing rules; lint enforces several)
- Everything in real geometric algebra; gravity in Gauge Theory Gravity (gauge fields h-bar and Omega on
  flat spacetime). Never "curved spacetime". No tensor-index arguments except as a labelled parenthetical
  reading. No bare imaginary unit i where a pseudoscalar or bivector does the work (I_4, or the plane's unit
  bivector); where truly impossible declare `outside_ga` with the reason.
- Derive in GA inside the entity where the proof is short; literature is prior art, never a premise, unless
  it is already a stored imported Fact that you pin and name as imported.
- No em dashes. Never "honest"/"honestly", never "load-bearing". Q(v) for the square of a vector. Macros
  only from store/notation.yaml. No agent, run or method names in store text.
- Theorem/Proof only for what is proved in the entity; every hypothesis is named and stated in the formal
  statement. A conditional result names its hypotheses in its title or one-liner.
- check.py: exact arithmetic only (Fractions, GA.py, lib/gtg.py). No floats, no true division on ints, no
  math/random. Functions return bool and report through `GA.check(label, ok)`.
- Title at most 90 characters, a name for the result and not its statement.
- Transport-essential / convenient / absent stated in the entity.

## Standards
Candour over enthusiasm. A refutation, a fired kill condition or an independence proof is filed as a
result. Do not fit the number being predicted. Flag every piece of literature cited from memory (fetch and
read abstracts with WebFetch where it matters). If nothing reaches the standard of a stored result, file
nothing and say so in the findings file: a clear account of why a route fails is worth more than a weak
entity. Keep within about 400k tokens each.
