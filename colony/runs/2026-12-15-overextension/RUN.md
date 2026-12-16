# Run 2026-12-15-overextension: what is specific to this run

LAB = /home/claude/zero-divisors (branch run/2026-12-15-overextension, off main at be2d019e; pull requests #86
to #88 are merged and in this branch). Session name: 2026-12-15-overextension. Credit model: Claude Fable 5.2.
Read colony/BRIEF.md and colony/POLICIES.md first. This file overrides them where they differ.

## Request
Leon, 15 December 2026: a fresh attack on consolidating principles, taking the failed approaches into account,
with recent research and the chain from the bit to number. Of the ideas reported back he chose the first:
"the transport as over-extension", to be registered with its kill conditions and run to a pull request.

The idea. Near a spacelike singularity the homogeneous vacuum approach is a billiard on the space W of the
logarithmic scales, a quadratic space of signature (2,1). Its bounces are reflections in vectors with integer
coordinates; the lattice L they span is one direction of square 2 with one hyperbolic plane adjoined; the
group they generate is PGL_2(Z); and the Kasner parameter u, on which the stored BKL law acts by u -> u - 1
and u -> 1/(u - 1), is a coordinate on the null cone of W. The proposal: this is the series' own first
construction applied to a line. The transport principle completes a quadratic space where a reciprocal fails;
for the line with coordinate u the completion is a space of signature (2,1), the null cone is the line with
its point at infinity, and the reciprocal becomes total. Read over the integers (premise (F3)) the same
completion gives L, and the approach to the singularity alternates integer translations with the transported
reciprocal: Euclid's algorithm on u. Read modulo 2 (premises (F1), (F2)) the lattice is a quadratic space
over F_2 with the invariants of the blade form of Cl(3,0), the algebra of space. So the claim to test is one
statement with three readings: reals (the transport), integers (the bounce group), bits (the algebra of
space).

## Pre-test (made on 15 December before this registration, disclosed; exact integer and rational arithmetic)
1. With Q(b) = sum b_i^2 - (sum b_i)^2 on W = R^3, the stored BKL transition law is the reflection in
   a = (1, -1, -1), Q(a) = 2, followed by the normalisation sum p_i = 1; checked on u = 3/2, 7/3, 5, 22/7,
   1001/999, where it gives u - 1 or 1/(u - 1) up to the order of the axes.
2. Gram matrix of the three wall covectors (curvature wall 2 b_1, swaps b_2 - b_1, b_3 - b_2) under the
   inverse form: [[2,-2,0],[-2,2,-1],[0,-1,2]], determinant -2; in the basis (alpha_1, delta = alpha_1 +
   alpha_2, v = -(alpha_1 + alpha_2 + alpha_3)) it is diag(2) + hyperbolic plane; the change of basis has
   determinant -1.
3. The three reflections are integer matrices with s_i^2 = 1, (s_2 s_3)^3 = 1, (s_1 s_3)^2 = 1, and
   (s_1 s_2)^n != 1 for n <= 60.
4. L/2L with q = Q/2 mod 2: radical of dimension 1 on which q is not zero, Gauss sum 0; the same three
   invariants as the stored blade form of Cl(3,0). For d = 4, ..., 10 spatial dimensions, with the curvature
   wall taken as 2 b_1 + b_2 + ... + b_{d-2} (from memory of the literature, not read), the invariants equal
   those of the blade form of Cl(d,0).
These are a pre-test, not results. Nothing below may be reported as passed on their strength alone.

## What the store already holds (lookups made before this registration; no computation)
Read these first; a result that only restates them is not a result.
- The law and its source: synthesis.bkl-bounces-no-framewise-invariant (the transition law on the weights,
  u -> u - 1 and u -> 1/(u - 1); no framewise limit; every continuous invariant of the exponents constant),
  synthesis.bkl-bounce-invariant-holonomy-and-bound (the bounce lemma; what survives each bounce is the
  holonomy algebra), synthesis.kasner-curvature-wall-is-negative-weight-helicity (clause (iv): the law derived
  for the homogeneous curvature wall, the Bianchi II bounce),
  synthesis.kasner-wall-matter-maxwell-bounces-stiff-moves-residue (potentials on the logarithmic scales; a
  Maxwell wall "reflects the weights by the BKL law": read what it already says about a quadratic form on
  the logarithmic scales and about reflection), synthesis.diagonal-kasner-momentum-constraint,
  synthesis.unit-boost-residue-needs-nonpositive-exponent, the Taub results
  (synthesis.taub-nut-cauchy-horizon-is-taub-point-with-complex-residue).
- The transport: conformal.minimal-nondegenerate-completion (a space with radical of dimension r completes
  minimally to signature (p + r, q + r), uniquely up to an isometry fixing the space), transport.minimality
  (the hyperbolic-plane ascent, increment (+1, +1)), transport.rule-1-morita-trivial,
  note.transport.setting-totality-transported-reciprocal, rungs.fact-null-momenta-invite-one-rung (the
  transported reciprocal on the completion's quadric), the stored point embedding of the conformal model
  (find its id), transport.no-transport-terminates.
- The foundation: synthesis.premise-the-bit, synthesis.premise-minimal-non-commutativity,
  synthesis.premise-superposition-over-the-integers, synthesis.signed-directions-and-the-integer-clifford-algebra,
  synthesis.blade-square-signs-f2-quadratic-form (the form q on blades, its Gauss sum, radical and Arf
  invariant; the (1,1) ascent adds a summand of Arf invariant 0),
  synthesis.integer-clifford-algebras-contain-no-switch, synthesis.set-and-clear-of-a-bit-generate-the-hyperbolic-plane,
  synthesis.totally-singular-codes-of-blades-atoms-corners-and-the-clock-over-the-dyadic-ring,
  dark-matter.imported-eight-towers-mod-8-clock, std-algebra.periodicity.
- Tails and units: synthesis.infinite-strings-tail-classes-and-reading-rules-linear-and-not (tail classes of
  strings on the infinite tower), synthesis.pell-values-are-the-running-maxima-of-the-pure-state-chsh-values-over-the-rationals
  and the entity it cites on the Pell recursion (powers of 1 + sqrt 2).
- The open problem served: op.generic-weighted-limit. Its success clause asks for "a billiard-invariant limit
  theorem, or a proof that no framewise statement survives the mixmaster approach". The second half holds in
  negative form under the law (stored). This run asks what the billiard's group is and what its invariants are.
- A search of the store on 15 December found no entity that mentions a Weyl or Coxeter group, a root lattice,
  an over-extension, the modular group acting on u, continued fractions, or a quadratic form of signature
  (2,1) on the logarithmic scales under those names. Repeat the search under other words before any claim
  that something is new in the store (lesson of 14 December).

## Prior art (from the orchestrator's reading on 15 December; say "prior art" and cite, never a premise)
- Damour, Henneaux, Nicolai, "Cosmological billiards", Class. Quantum Grav. 20 (2003) R145: the supermetric
  sum (d b^i)^2 - (sum d b^i)^2 on the logarithmic scale factors (their eq. 3.15, read), walls as hyperplanes,
  billiards as Weyl chambers of Kac-Moody algebras, pure gravity chaotic for D <= 10. The explicit wall forms
  and the algebra for pure gravity were NOT read by the orchestrator: from memory.
- Feingold, Kleinschmidt, Nicolai, J. Algebra 322 (2009) 1295 (and Feingold, Frenkel 1983): the Weyl group of
  the rank 3 over-extended algebra is PGL_2(Z), its even part PSL_2(Z); ranks 4, 6, 10 with Eisenstein,
  Hurwitz and octavian integers. Read in part; an erratum exists and was not read.
- Hainke, Koehl, Levy, Muenster J. Math. 8 (2015) 181: generalized spin representations, one operator per
  vertex of square -1/4, anticommuting on joined vertices and commuting otherwise (simply laced case read in
  the introduction only).
- Hartnoll, Yang, JHEP 07 (2025) 281; De Clerck, Hartnoll, Yang, arXiv:2507.08788: the billiard in half the
  fundamental domain of SL(2,Z) in superspace, Wheeler-DeWitt wavefunctions as odd Maass cusp forms, an
  L-function per level. Their footnote: the decoupling of spatial points in the inhomogeneous equations is not
  established. Not a premise here; the run makes no claim about wavefunctions or L-functions.
- Classical and from memory: the Gauss map and continued fractions in the BKL map (Belinskii, Khalatnikov,
  Lifshitz; Khalatnikov, Lifshitz, Khanin, Shchur, Sinai); Serret's theorem (two irrationals are in one orbit
  of PGL_2(Z) exactly when their continued fractions have a common tail); Lagrange (periodic exactly for
  quadratic irrationals).

## The six clauses
(A) The reflection. Fix W, the space of logarithmic scales of the stored homogeneous diagonal class, with the
    quadratic form the stored equations give it (derive it from the stored entities or say exactly what is
    assumed; the pre-test used Q(b) = sum b_i^2 - (sum b_i)^2). Prove or refute, with lib/GA.py in Cl(W):
    the Kasner circle is the projectivised null cone of W; the stored transition law is the versor action of a
    vector a with Q(a) = 2 with integer coordinates; the exchanges of axes are reflections in vectors of
    square 2; the group they generate, with its relations, and its action on u by fractional linear maps with
    integer coefficients, faithful or not.
(B) The lattice and the transport. The lattice L spanned by the wall vectors; its Gram matrix; L as <2>
    plus a hyperbolic plane. Within one era only the curvature wall and one exchange act: their lattice is
    degenerate with radical Z delta. Prove or refute: W is the minimal nondegenerate completion, in the sense
    of conformal.minimal-nondegenerate-completion with r = 1, of the real span of that degenerate lattice;
    and say exactly what the integers add (is the integral completion unique up to an isometry fixing the
    degenerate lattice, or is a choice made: which plane, which scale, even or odd).
(C) The line and its reciprocal. Prove or refute: u -> p(u), the stored parametrisation of the Kasner circle,
    is, up to one fixed isometry and a scale, the stored point embedding of a one-dimensional quadratic space
    into the null cone of its completion; the step of an epoch is a translation of that model; the step of an
    era is a translation composed with the stored transported reciprocal; and the points where the reciprocal
    of the line fails (u = 0 and the point at infinity) are named Kasner points (which: the Taub points?).
    If so, state the BKL map as: integer translations and the transported reciprocal, in the store's words.
(D) Modulo 2. L/2L with q = Q/2 and its polar form against the stored blade form of Cl(3,0)
    (synthesis.blade-square-signs-f2-quadratic-form): equal invariants are computed in the pre-test. Is there
    a map from classes to blades that is canonical, that is, fixed by the structure and compatible with the
    action of the reflections on L/2L? What group do the versors of the root classes generate, and is it the
    group of premise (F2) for n = 3? For d = 4, ..., 10 state the table only under a named hypothesis (W_d)
    giving the wall forms, labelled as from the literature and not derived.
(E) What is invariant. The stored result: no continuous invariant of the exponents. With (A): the invariants
    of an approach that follows the law are the functions on the orbits of the group on the Kasner circle.
    Prove what can be proved in the store's terms (rational u end at a Taub point after finitely many steps;
    two irrational parameters are in one orbit exactly when their continued fractions share a tail; periodic
    approaches are the quadratic irrationals and each is fixed by a group element of infinite order, a unit),
    marking each as classical where it is. Compare with the stored holonomy invariant and with the stored
    tail classes on the infinite tower: a link, or only the same word? Draft the text this adds to the record
    of op.generic-weighted-limit.
(F) Reach and ledger. Does anything in (A) to (E) bear on the two underived clauses of
    op.einstein-from-the-field-theory (the whole-stress clause and the derivative bound), on positivity, on
    Premise (TT) or on the number N? For each of (A) to (E): transport-essential, convenient or absent, with
    the reason. Scope: the stored law is derived for the homogeneous curvature wall; the run states plainly
    what is assumed about a sequence of bounces and makes no claim about inhomogeneous fields.

## Kill conditions, registered before any computation (committed in this file before the attack round)
K1 (analogy only). W with its form is not obtained from a stored object by a stored rule: neither (B) nor (C)
   holds as an instance of a stored theorem in the stored conventions. Then the match is a resemblance and is
   reported as that.
K2 (the null step). The degenerate lattice of an era does not complete to L without added choices: the
   integral completion is not unique, or the scale 2 or the evenness of L is an extra datum that nothing stored
   fixes. Then the integers are an input of the match, not an output, and the report says which choices.
K3 (stored or textbook). Everything provable in (A) to (E) is in the cited literature and no stored result is
   used in a way that is not a relabelling. Then at most the bridge statements new to the store are filed,
   labelled as known mathematics in the store's terms, and the verdict is negative as on 14 December.
K4 (modulo 2). There is no canonical map between L/2L and the blade form compatible with the reflections:
   only the equality of invariants (three numbers, in two families that are both periodic with period eight).
   Then (D) is reported as a coincidence of classification and is not filed as a link to (F1) and (F2).
K5 (Einstein). Nothing in the run reaches the two underived clauses of op.einstein-from-the-field-theory.
   Then the report says the principle does not touch the series' central open problem.
A clause that passes is reported with its label (proved / computed / argued).

## Not in scope
Wavefunctions, automorphic forms, L-functions and the primon gas. Kac-Moody algebras beyond their root
lattices and reflection groups. The coset models of the literature. Inhomogeneous fields. The other ideas
reported on 15 December (entropies as logarithms of units; values on codes). Changing the status of any
premise, the conventions or the open-problem record: drafted in the findings files only.

## Imports
No new imported entity in this run. Pin stored Facts where they say what is needed at their stored version,
named as imported. Literature is prior art, flagged "read" or "from memory" as in the list above, never a
premise. The wall forms for d >= 4 enter only as the named hypothesis (W_d).

## Targets
### TA (constructive, gate lock 0)
(A), (B), (C) as exact algebra with lib/GA.py, then (E). At most two derived entities, suggested shape:
(1) the bounce group: the form on the logarithmic scales, the law as an integer reflection, the group and its
action on u, the lattice, the completion statement of (B) with what the integers add; (2) the line: the
Kasner parametrisation as a point embedding, the era map as translation and transported reciprocal, the
orbits and what is invariant. File only what the store does not hold. Write early in your findings file
which stored theorem each of (B) and (C) would be an instance of, with its hypotheses checked one by one.
### TB (cross-pollinating and adversarial, gate lock 1)
1. K3 first and in full: for each of (A) to (E), the stored results that already say it (ids and clauses)
   and the textbook statement it is. Search the store under other words (reflection, mirror, wall, weights,
   logarithmic scales, Mobius, fractional linear, inversion, reciprocal, lattice, Gram) and report the
   searches.
2. K1 and K2: try to break (B) and (C). Is the form on W forced by the stored equations or chosen? Is there
   an odd lattice, a different scale, or a different plane that serves equally? Is the "minimal completion"
   of the era's degenerate lattice really W, or does the third wall add information the completion does not
   have? Does the stored point embedding need a choice (origin, point at infinity) that the Kasner circle
   does not supply, or supplies in six ways (the six orders of the axes)?
3. K4 and (D): the action of the reflections on L/2L, the maps to blades, canonical or not; the group
   generated by root versors; the table for d = 4, ..., 10 under (W_d), with a check of whether equality of
   the invariants is forced by a general fact (then it carries no information).
4. (F) and K5: the reach, the ledger, the scope. Read the stored derivation of the law and say what is
   assumed about a sequence of bounces.
5. Read TA's findings file midway; write what TA must answer under "For TA".
TB files at most one entity (the modulo 2 statement if it survives K4, an obstruction, or a scope theorem
that reaches the standard of a stored result), or none.

## How results are filed in this run
The run lands as one pull request, so you write directly into the store, but only inside new folders you own:
`store/claims/<your-new-id>/` with `entity.md`, `proof-main.tex`, `check.py` (and `coverage.yaml` if the
recent entities have one; copy their structure). Copy the structure of a recent AI-contributed entity exactly,
for example store/claims/synthesis.zero-conformal-energy-vector-is-invariant-and-names-no-tube-point/ or
store/claims/synthesis.bkl-bounces-no-framewise-invariant/. `extraction.open_problem: op.generic-weighted-limit`.
`proposed_by: {kind: ai, session: 2026-12-15-overextension}`, `ai_involved: 'yes'`, credit `Leon Butler`
(direction) and `Claude Fable 5.2` (proposal, proof and drafting), source `run 2026-12-15-overextension`. Pin
premises as `id@version` under `derivations[].uses` and call `premise("id")` inside each check function for
each premise it relies on. Status `proved` only with a complete proof; otherwise `conjectured`, every clause
labelled proved / computed / argued. Do NOT add `assumes` edges: a postulate or hypothesis the result needs is
named in the statement and listed as a decision for Leon.

You must not: edit any other store file; edit `store/open_problems.yaml` or `store/conventions.md` (write the
proposed text in your findings file); create postulate or imported entities or `assumes` edges; change the
status of any existing entity; run git commit, push, checkout, stash or reset; run the full-store
`python -m tp check`; spawn agents; kill processes; touch anything outside LAB except
/home/claude/scratch/<your-name>/.

Scratch scripts: colony/runs/2026-12-15-overextension/work/<your-name>/.
Findings: colony/runs/2026-12-15-overextension/findings/attack-<your-name>.md, written early (routes, choice,
which kill conditions you test and how, BEFORE computing) and kept current; it ends with "Kill conditions:
fired or not, each with its evidence", "Unexpected links", "Proposed text for the open-problem record",
"What the maintainer would change, exactly" and "Decisions for Leon".

## Gates on your own entity
Two attackers share 2 CPUs. Wrap every gate as `flock /tmp/gate-<0|1>.lock <command>` (TA lock 0, TB lock 1)
and keep scratch computations short or niced (`nice -n 10`).
    python -m tp.lint <id> --store store
    python -m tp.checkone <id> --store store
    python -m tp.mutants <id> --store store      # slow; run once, when the checks are final
    python3 colony/check4.py store/claims/<id>   # the filing gate (E401 environmental is acceptable)
All clean before you report. W413 (weak check) means a check does not notice perturbed integer literals: pin
counted or computed values.

## Language rules (the maintainer's standing rules; lint enforces several)
- Everything in real geometric algebra; gravity in Gauge Theory Gravity (gauge fields h-bar and Omega on flat
  spacetime). Never "curved spacetime". No tensor-index or two-spinor-index arguments except as a labelled
  parenthetical reading. No bare imaginary unit; where truly impossible declare `outside_ga` with the reason.
  Integer matrices of reflections are allowed as the coordinate form of versor actions that are stated in GA.
- Derive in GA inside the entity where the proof is short; literature is prior art, never a premise, unless it
  is a stored imported Fact that you pin and name as imported.
- No em dashes. Never "honest"/"honestly", never "load-bearing". Q(v) for the square of a vector. Macros only
  from store/notation.yaml. No agent, run or method names in store text.
- Theorem/Proof only for what is proved in the entity; every hypothesis named in the formal statement. A
  conditional result names its hypotheses in its title or one-liner.
- check.py: exact arithmetic only (Fractions, GA.py, lib/gtg.py). No floats, no true division on ints, no
  math/random. Functions return bool and report through `GA.check(label, ok)`. Analytic estimates go in the
  proof text; the check pins exact instances.
- Title at most 90 characters, a name for the result and not its statement.
- Transport-essential / convenient / absent stated in the entity, with the reason. Say it plainly either way.

## Standards
Candour over enthusiasm. Flag every piece of literature cited from memory. If nothing reaches the standard of a
stored result, file nothing and say so in the findings file: a clear account of why a route fails is worth more
than a weak entity. Reply to the orchestrator at the end in at most 15 lines: what you filed (ids), labels,
kill conditions fired or not, decisions for Leon.

## Lessons of the last runs, binding here
- Search the store before claiming anything is new. Every "new in the store" claim names the search that found
  nothing.
- Cite every pinned premise with \claimref{id} in proof-main.tex at the step that uses it (warning W215); a
  pin used by no proof step and no check is removed, not cited decoratively.
- Checks pin exact computed values (an exact rational, a count, the exact list), never "nonzero" or ">=".
- The cone tool's default limit truncates: pass limit 5000 for any cone used as a check.
- A hypothesis strictly stronger than a stored premise is a reformulation, not a weakening.
- Two imaginary units are never identified (conventions).
- The last two principles came out as textbook mathematics restated. A statement here earns its place only
  if a stored theorem is applied with its hypotheses checked, or a stored open problem's record changes.
