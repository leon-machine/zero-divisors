# Run 2026-12-15-daily: what is specific to this run

LAB = /home/claude/zero-divisors (branch run/2026-12-15-daily, off main at be2d019e, after pull request #88).
Session name: 2026-12-15-daily. Credit model: Claude Fable 5.2. Read colony/BRIEF.md and colony/POLICIES.md
first. This file overrides them where they differ.

## Request
Leon, 13 December 2026: "For the next three weeks set up a daily task to tackle outstanding problems and new
ideas in the physics graph. Tackle 3 ideas at a time. Look for promising routes, cross-pollinations, and
consider ideas from outside the graph. Work towards resolving the biggest, most impactful ideas long term. The
usual validation should occur and pull requests created."

This is day 2 of the campaign (log: colony/runs/daily-campaign.md). The day 1 pull request (#86) was merged
without comments, so its ten decisions stay open and none is applied here. No earlier daily pull request is
open, so this run branches from main. Pull request #89 (run 2026-12-15-overextension, not a daily run) is open
and is not part of this branch.

Any sound route is wanted (Leon, 3 to 4 December): standard physics that turns a premise or an open step into
a theorem is a result, labelled transport-absent. A fired kill condition, a counter-model, or a proof that a
target cannot be reached from stated premises is a result too. Candour over enthusiasm: a route that reduces a
premise to another hypothesis without removing it is filed as "reduced, not derived".

## The three ideas, and why these
Ranking of the threads: colony/runs/daily-campaign.md. Day 1 took threads 1, 2, 1. Today continues the recorded
next steps of threads 1 and 2: two steps on thread 1 (ranked first), one on thread 2. Thread 3 (the interacting
Standard Model) is first in line for day 3.

I1. (SQ): the free first-order curvature against the helicity-two modules of the storey (step on an open
    problem; continues day 1's I3).
    Problem: op.gravitational-field-at-null-momentum, open item "a derivation of (TT)". Day 1 ended at: (ST)
    reaches hypothesis (AF) "only with a further hypothesis (SQ), that the free part of the first-order
    gravitational gauge field is a Fock space over the storey's modules of helicity two, which is not
    constructed". Campaign log: "construct or refute an equivariant isomorphism between the polynomial
    solutions of the free first-order curvature (stored counts (n+1)(n+5), degree at most 5) and the helicity
    +2 and -2 modules of the positive polarisation".
    Why: it is the one constructive step between the storey and (AF), hence between the storey and Premise
    (TT). Stored ends: synthesis.free-first-order-gravitational-curvature-is-the-helicity-two-field-with-one-
    line-per-null-momentum (the free equation, the counts), field-theory.twistor-attachment (energies
    |s| + 1 + n, multiplicities (n+1)(n+2|s|+1)), synthesis.attachment-conformal-energy-is-generated-by-z,
    synthesis.number-bracket-on-the-conformal-spinors-reduced-to-a-positive-star-form (day 1),
    synthesis.reciprocal-on-points-acts-on-free-first-order-fields-exactly-at-zero-mass-whatever-the-type-of-
    the-symbol (14 December: the inversion acts on the solutions), synthesis.tube-points-as-splits-central-
    rotation-adjoint-boundary-and-de-sitter-horizon-algebra (14 December: the central rotation Z_m of a tube
    point).
    Claims to test. (a) The fifteen conformal generators act on the solutions of the free first-order
    curvature equation (translations, rotors, dilation with a stated weight, special conformal maps through
    the stored reciprocal), and preserve polynomial solutions graded by degree. (b) As a module of the real
    conformal algebra the polynomial solutions are NOT the storey's module: the dilation acts on degree n by a
    real number, so no positive definite invariant form exists there. (c) The identification, if any, is
    through the conformal energy of a tube point: the compact generator (the central rotation's generator) is
    diagonalisable on a space of solutions regular on spacetime, with eigenvalues 3 + n and multiplicities
    (n+1)(n+5) for each helicity, the lowest vectors being explicit rational fields; state exactly which space
    of solutions carries the storey's two helicity-two modules, and with which unit (I_4 on fields against
    right multiplication by I_6 on the conformal spinors). (d) Whether the positive form of the storey, carried
    to that space, is the form (AF) needs (the stored energy form of the wave, or the form of the stored
    two-point function), and with which sign. (e) What is then left of (SQ) and of (AF).

I2. The bound on derivatives from the requirement of no signal outside the light cone (idea from outside the
    graph).
    Problem: op.einstein-from-the-field-theory, attack item of 30 November ("The bound on derivatives from the
    requirement of no signal outside the light cone: the one conserved self-source found that is not affine in
    the curvature is quadratic in the curvature and vanishes on single plane waves but not on crossing ones
    (model D). A published argument that cubic curvature terms violate causality unless further massive states
    exist (Camanho, Edelstein, Maldacena and Zhiboedov 2014; from memory, to be read first) suggests that the
    series' own requirement..."). Day 1 found that model D's self-source is -2 times the first-order field
    derivative of (1/3) Tr(R[h]^3), so the published argument applies to a named density.
    Why: every tested route to Einstein's equations needs the bound on derivatives (Q'). The series already
    requires no signal outside the light cone (conventions, "Gravity and the graviton", 18 November). Gauge
    Theory Gravity has a flat background, so a delay or an advance has a reference. If the requirement excludes
    model D, part of (Q') becomes a consequence of a stored requirement.
    Literature to read in session before computing the comparison (prior art, never a premise): Camanho,
    Edelstein, Maldacena, Zhiboedov, "Causality constraints on corrections to the graviton three-point
    coupling" (arXiv:1407.5597); for the reference of the delay, Gao and Wald (arXiv:gr-qc/0007021); for
    objections and the regime of validity, Papallo and Reall (arXiv:1508.05303), Hollowood and Shore
    (arXiv:1512.04952), de Rham and Tolley (arXiv:1909.00881, 2007.01847). Use WebSearch and WebFetch (ar5iv
    links work; constructed arxiv.org/abs links are refused).
    Claims to test. (a) The shock field (an impulsive plane-fronted wave with profile f on the transverse
    plane) is an exact solution of the stored vacuum equations in Gauge Theory Gravity, and of model D's
    equations at the order model D is defined (its self-source vanishes on a single plane-fronted wave).
    (b) A first-order wave of the two free directions crossing the shock acquires, in Einstein's theory, the
    delay f(b) for both polarisations, non-negative against the background cone for a source of positive
    energy. (c) In model D the delay becomes a symmetric map on the two polarisations, f(b) plus the coupling
    times fourth derivatives of f, with eigenvalues of both signs in the correction, so one polarisation is
    advanced at small enough impact parameter. (d) What that excludes, under the series' requirement, and in
    which regime; whether the statement is invariant under displacement gauge; what it does to models A, B, C.

I3. Independence of positivity of values from the recording premises, by two models at four modes
    (cross-pollination; continues day 1's I2).
    Problem: op.positivity-of-values, attack item 1 ("prove it independent of the full premise set. The
    independence proof needs more than the counter-model ...: it needs an assignment of values that satisfies
    every other stored premise and violates positivity") and the item of 24 November on tensor powers.
    Why: the success clause of the problem has two arms, and day 1 produced a candidate for the second. In
    Cl_Q(4,4) the functionals x -> <(1 + c f1f2f3f4) x>_0 have the flag-sector weights of the trace for every c
    and are not positive for |c| > 1. Flag sectors are the only record labels the stored recording premise
    names. So "the trace" and "c = 2" are two candidate models of everything the recording premises say, one
    with (P) and one without. The cross-pollination: test the pair against every stored premise that speaks of
    values, states or records in the other subjects (univalence, the superselection premises, the record
    chain, the parity average of the descent, indifference, regularity at the edge), and against composition
    of systems, where the stored two-copy result suggests positivity may come back.
    Claims to test. (a) The list, by id and version, of every stored postulate or premise that constrains
    values, states or records, and for each whether both models satisfy it, exactly. (b) Composition: for two
    copies (eight modes) the product functional with |c| > 1 has, or has not, a negative weight on a sector
    projector of a rational flag adapted to the split of the eight modes (flags that mix the two copies).
    (c) The same for the companion element e1e2e3e4. (d) The verdict: independence of (P) from the listed
    premises at four modes, with the list as the scope; or a premise that excludes the model, which is then a
    step towards a derivation and is named.

## Kill conditions, registered before any computation (committed in this file before the attack round)
I1.
K1.1 (the action). Some conformal generator does not carry solutions of the stored free first-order curvature
     equation to solutions, for any weight of the dilation and of the special conformal maps; or polynomial
     solutions are not preserved; or the dimensions at degree n are not (n+1)(n+5) per helicity for n <= 3 by a
     rank computed in this run. Then there is no module to compare and (SQ) fails at the start.
K1.2 (no equivariant identification). No space of solutions of the free equation, with the real conformal
     algebra acting, has the compact generator of some tube point diagonalisable with eigenvalues 3 + n and
     multiplicities (n+1)(n+5) per helicity; or the two helicities do not separate as the stored attachment
     has them. Then (SQ) is refuted in the form asked, and the result says what the solutions carry instead.
K1.3 (the form). The positive invariant form on the identified space is not the form hypothesis (AF) uses, or
     it is fixed only up to a sign per helicity that nothing stored decides, or it is positive for one helicity
     and negative for the other under the one unit the field has. Then (SQ) does not carry positivity from the
     storey to the field, and the result says what further choice is needed.
K1.4 (derived against reduced; criterion fixed now). (SQ) counts as CONSTRUCTED only if the map, its
     equivariance for all fifteen generators and the match of the forms are proved, with exact checks at the
     lowest levels of each helicity. If equivariance is shown for a subalgebra only, or the map needs a unit
     or a completion that is a further hypothesis (the identification of I_4 on fields with right
     multiplication by I_6, a choice of tube point, a completion in a norm), each is named in the title or
     one-liner and the verdict is REDUCED. In either case Premise (TT) is derived only if (ST) and (NB) of day
     1 are also stored results, which they are not: the title and one-liner must not say that (TT) or (AF) is
     derived.
K1.5 (proves too much). The same construction at helicity one gives a form or a bracket that contradicts the
     stored photon modes (field-theory.fock-space-maxwell-modes), or at helicity one half contradicts the
     stored fermion modes. Then the construction is wrong or the store is inconsistent; say which.

I2.
K2.1 (no polarisation-dependent term). In model D, at the order at which it is defined, a first-order wave
     crossing the shock field has no correction to its delay, or a correction that is the same multiple of the
     identity on the two polarisations, or one whose eigenvalues have one sign at every impact parameter for
     every source profile of positive energy. Then the published argument does not apply to model D and the
     requirement does not exclude it this way.
K2.2 (the reference). The advance is not invariant: a displacement gauge transformation, or a change of the
     background cone's reference, changes its sign. Then only the difference of the two polarisations' delays
     (a birefringence) is a statement, and whether a birefringence violates the stored requirement is decided
     against its wording in the conventions, not assumed.
K2.3 (the regime). The advance exceeds the resolution of the probe wave only at impact parameters or
     amplitudes where the orders beyond the one at which model D is defined are not smaller than the term
     used. Then the exclusion is conditional on a completion and is filed as argued, with the condition named.
K2.4 (proves too much). The same computation applied to the second-order self-coupling of Einstein's theory
     itself (the stored second-order stress) gives a polarisation-dependent term or an advance. Then the
     computation is wrong or the criterion excludes the series' own equations; say which.
K2.5 (derived against reduced; criterion fixed now). (Q') counts as DERIVED from the requirement only if every
     conserved self-source that is not affine in the curvature, within a stated class, is excluded by a proof.
     If one model or one density is excluded, the verdict is "model D excluded under named hypotheses; (Q')
     not derived", at every level. The requirement of no signal outside the light cone is a stored requirement
     of the conventions, not a stored postulate entity: the result names it as a hypothesis and adds no
     `assumes` edge. Anything taken from the papers (the statement that an advance of this kind is a signal
     outside the cone; that only an infinite tower of states of higher spin repairs it) is labelled as prior
     art read in this session, and whatever the result needs of it is either proved inside the entity or named
     as a hypothesis; an import is a decision for Leon and is not made.

I3.
K3.1 (a stored premise excludes the model). Some stored postulate or premise other than (P), and not resting
     on (P), is violated by the functional with |c| > 1 at four modes, or makes f1f2f3f4 or e1e2e3e4 a record
     label. Then the pair is not an independence proof; the premise is named, and what it gives towards a
     derivation of (P) is stated exactly.
K3.2 (composition). For two copies, the product of the functional with itself (|c| > 1) has a negative weight
     on some sector projector of a rational flag adapted to the split of the eight modes. Then flag-sector
     records with composition exclude the model, the independence claim is restricted to one system of four
     modes with no composition, and the result is the bound on c that composition gives. If no negative weight
     exists for any number of copies tested, say how many were tested and what is proved for all.
K3.3 (scope; criterion fixed now). Independence may be claimed only from a list of premises given by id and
     version, each checked on both models, at four modes. "Independent of the full premise set" is not claimed
     unless every stored postulate is on the list or shown not to speak of values. A premise that cannot be
     evaluated on the models is listed as not tested. The result must also say that the two models agree on
     every element the recording premise names, so the independence is from the recording premises as worded,
     and that hypothesis (RP) (every self-adjoint rational projector labels a record) would separate them.
K3.4 (the model is not a model of anything). The functional with |c| > 1 fails a requirement that any
     assignment of values must meet whatever the premises say: it gives a negative weight to a projector that
     some stored result treats as an outcome (not only as a flag sector), for instance a product of mode
     numbers or parities of the four modes, or a coarse-grained sector. Then it is a functional on an algebra
     and not a second model, and the result says which stored outcomes separate it from a state.

A clause that passes is reported with its label (proved / computed / argued). A fired kill condition is filed
as the result.

## Not in scope
Changing any existing entity, premise, convention or open-problem record: those are drafted in the findings
files under "What the maintainer would change, exactly" and "Decisions for Leon". The open decisions of pull
requests #83, #86, #87, #88 and #89. Any import: literature is prior art, read in session where it is
described, and a result that would have to be imported is listed as a decision for Leon and not filed. Day 1's
unstored findings (the trilinear scope statement, model D's density as a sentence in the stored four-models
result) stay decisions for Leon; an entity of this run that needs model D's density proves it inside itself.

## Targets
### A (constructive, gate lock 0)
One entity per idea at most, in this order of priority: I1, I2, I3. Build the claims (a) onward of each idea,
test every kill condition yourself, and file only what reaches the standard of a stored result. If an idea
fails, write why in the findings file; a clear account of a failure is a result of the run.
### B (cross-pollinating and adversarial, gate lock 1)
For each idea, the kill conditions that are counter-models, obstructions or scope tests. I1: K1.2 (which real
form acts on which space; whether the identification needs an element outside the real conformal group),
K1.3 (signs of the form per helicity) and K1.5 (helicity one against the stored photon). I2: read the papers
named under I2 first and report what each says and what its objection is; then K2.2 (gauge invariance and the
reference cone in Gauge Theory Gravity), K2.3 (regime), K2.4 (Einstein's own second order) and the test of
models A, B, C. I3: K3.2 (composition, flags of eight modes that mix the copies), K3.1 and K3.4 (hunt the
store for a premise or a stored outcome that separates the model from a state). Search the store for results
in other subjects that supply a premise, a technique or an obstruction (search_claims, find_text, cone,
neighbourhood). File at most two entities (a counter-model, an obstruction, a scope theorem or an independence
result that reaches the standard of a stored result), or none. Read A's findings file midway; write what A must
answer under "For A" in your findings file (the orchestrator relays). Where A and B would file on the same
idea, B files the adversarial half only if it is a separate theorem; otherwise B's material goes to A through
the findings file.

## How results are filed in this run
The run lands as one pull request, so you write directly into the store, but only inside new folders you own:
`store/claims/<your-new-id>/` with `entity.md`, `proof-main.tex`, `check.py` and `coverage.yaml` (copy the
structure of a recent AI-contributed entity exactly, for example
store/claims/synthesis.number-bracket-on-the-conformal-spinors-reduced-to-a-positive-star-form/).
`extraction.open_problem: <the idea's problem>`. `proposed_by: {kind: ai, session: 2026-12-15-daily}`,
`ai_involved: 'yes'`, credit `Leon Butler` (role: idea, direction and review) and `Claude Fable 5.2` (role:
proposal, proof and drafting, source: run 2026-12-15-daily). Pin premises as `id@version` under
`derivations[].uses` and call `premise("id")` inside each check function for each premise it relies on. A
stored result that is only compared with goes in `lineage.motivated_by`, not in `uses`, and no check calls
premise() on it. Status `proved` only with a complete proof and pinned premises; otherwise `conjectured`, every
clause labelled proved / computed / argued. Do NOT add `assumes` edges: a postulate or hypothesis the result
needs is named in the statement and listed as a decision for Leon.

You must not: edit any other store file; edit `store/open_problems.yaml` or `store/conventions.md` (write the
proposed text in your findings file); create postulate or imported entities or `assumes` edges; change the
status of any existing entity; run git commit, push, checkout, stash or reset; run the full-store
`python -m tp check` (the orchestrator's baseline check is running for about two hours: leave it alone);
spawn agents; kill processes; touch anything outside LAB except /home/claude/scratch/<your-name>/.

Scratch scripts: colony/runs/2026-12-15-daily/work/<your-name>/.
Findings: colony/runs/2026-12-15-daily/findings/attack-<your-name>.md, written early (per idea: routes, choice,
which kill conditions you test and how, BEFORE computing) and kept current; it ends with "Kill conditions:
fired or not, each with its evidence", "Unexpected links", "Proposed text for the open-problem records",
"What the maintainer would change, exactly", "Next steps per thread" and "Decisions for Leon".

## Gates on your own entity
Two attackers share 2 CPUs with a full store check. Wrap every gate as `flock /tmp/gate-<0|1>.lock <command>`
(A lock 0, B lock 1) and keep scratch computations short and niced (`nice -n 10`). A check that takes more
than about two minutes under load is too slow for the store: shrink it.
    python -m tp.lint <id> --store store
    python -m tp.checkone <id> --store store
    python -m tp.mutants <id> --store store      # slow; run once, when the checks are final
    python3 colony/check4.py store/claims/<id>   # the filing gate (E401 environmental is acceptable)
All clean before you report. W413 (weak check) means a check does not notice perturbed integer literals: pin
counted or computed values. A circularity check with the cone tool is made by id at `limit` 5000 (the default
limit truncates; restated Facts carry the status proved).

## Language rules (the maintainer's standing rules; lint enforces several)
- Everything in real geometric algebra: vectors, multivectors, rotors, outermorphisms. Gravity in Gauge Theory
  Gravity (gauge fields h-bar and Omega on flat spacetime). Never "curved spacetime". No tensor-index, matrix,
  differential-form or two-spinor-index arguments except as a labelled parenthetical reading. No bare imaginary
  unit: the field theory's unit is I_4 (U1 of store/conventions.md), the conformal spinors' unit is right
  multiplication by I_6; where truly impossible declare `outside_ga` with the reason.
- Derive in geometric algebra inside the entity where the proof is short; literature is prior art, never a
  premise, unless it is a stored imported Fact that you pin and name as imported. Flag every piece of
  literature as "read in this session" (with what was read) or "from memory".
- No em dashes. Never "honest"/"honestly", never "load-bearing", never "clever". Q(v) for the square of a
  vector. Macros only from store/notation.yaml. No agent, run or method names in store text: the words "kill
  condition" and the labels K1.1 to K3.4 and I1 to I3 do not appear in entity.md, proof-main.tex, check.py or
  coverage.yaml (say "a test registered before the computation" if the fact matters). Sentence-case headings,
  short paragraphs.
- When describing the transport principle in general, say it adds one direction that squares to -1 and one
  that squares to +1.
- Theorem/Proof only for what is proved in the entity; every hypothesis named in the formal statement. A
  conditional result names its hypotheses in its title or one-liner.
- check.py: exact arithmetic only (Fractions, GA.py, lib/gtg.py). No floats, no true division on ints, no
  math/random. Functions return bool and report through `GA.check(label, ok)`. Analytic estimates go in the
  proof text; the check pins exact instances.
- Title at most 90 characters, a name for the result and not its statement.
- Transport-essential / convenient / absent stated in the entity. Expect transport-absent for I2; for I1 and
  I3 say which it is and why.

## Standards
Candour over enthusiasm. If nothing reaches the standard of a stored result, file nothing and say so in the
findings file. Reply to the orchestrator at the end in at most 20 lines: what you filed (ids), labels, kill
conditions fired or not, decisions for Leon, next steps.
