# Run 2026-12-14-daily: what is specific to this run

LAB = /home/claude/zero-divisors (branch run/2026-12-14-daily, off main at dde6a37f, after pull request #85).
Session name: 2026-12-14-daily. Credit model: Claude Fable 5.2. Read colony/BRIEF.md and colony/POLICIES.md
first. This file overrides them where they differ.

## Request
Leon, 13 December 2026: "For the next three weeks set up a daily task to tackle outstanding problems and new
ideas in the physics graph. Tackle 3 ideas at a time. Look for promising routes, cross-pollinations, and
consider ideas from outside the graph. Work towards resolving the biggest, most impactful ideas long term. The
usual validation should occur and pull requests created."

This is the first day of the campaign (no earlier pull request titled "Daily run" exists; the campaign log
colony/runs/daily-campaign.md is created today). No decisions by Leon are waiting to be applied: pull request
#83 (run 2026-12-13-tt-top-down) was merged without comments, so its six decisions stay open and nothing of
them is applied here.

Any sound route is wanted (Leon, 3 to 4 December): standard physics that turns a premise or an open step into
a theorem is a result, labelled transport-absent. A fired kill condition, a counter-model, or a proof that a
target cannot be reached from stated premises is a result too. Candour over enthusiasm: a route that reduces
a premise to another hypothesis without removing it is filed as "reduced, not derived".

## The three ideas, and why these
The ranking of the long-term threads is in colony/runs/daily-campaign.md. Today takes one step on each of the
three threads ranked highest, one of each kind (an idea from outside the graph, a step on an open problem, a
cross-pollination):

I1. Einstein's equations from self-coupling, in Gauge Theory Gravity (outside idea).
    Problem: op.einstein-from-the-field-theory, attack item of 24 November ("The self-coupling iteration
    (Deser 1970) carried out in Gauge Theory Gravity: start from the stored first-order bilinear, couple the
    first-order field to its own stress, and iterate, with no imported action. It ends if the iteration cannot
    close without a premise equivalent to the field-space postulate. No stored result bears on closure").
    Why: every tested route to Einstein's equations has needed the whole-stress clause and a bound on
    derivatives. Self-coupling is the one named route never carried out. The store already holds the two ends
    it needs: the first-order field (synthesis.first-order-gravitational-field-has-two-free-directions-at-null-
    momentum-and-four-constraints) and its second-order stress (synthesis.second-order-stress-of-the-first-
    order-gravitational-field). Literature to read in session (prior art, never a premise): Deser, Gen. Rel.
    Grav. 1 (1970) 9 (arXiv:gr-qc/0411023); Padmanabhan, "From gravitons to gravity: myths and reality"
    (arXiv:gr-qc/0409089); Butcher, Hobson and Lasenby, "Bootstrapping gravity" (arXiv:0906.0926); Deser,
    "Gravity from self-interaction redux" (arXiv:0910.2975).
    Claims to test. (a) Polynomial form: with the frame map e, the inverse of the position gauge field h (so
    that e is what the determinant and the inverses of the stored density are built from), the stored
    gravitational density is a polynomial in (e, Omega, first derivatives of Omega), of degree two in e and at
    most two in Omega, with no inverse and no determinant left. (b) Iteration: for e = id + f the parts of
    degree two, three and four in (f, Omega) are generated from the degree-two part by coupling the field to
    the frame derivative of the part before, and the iteration stops after two steps. (c) The stored
    second-order stress is the self-source this produces. (d) Which hypotheses the iteration needs that the
    store does not hold.

I2. The flag-sector form of the record hypothesis, at three modes and at four (open-problem step).
    Problem: op.positivity-of-values, attack item of 24 November ("The flag-sector form of (RP) ... An exact
    test at three modes: decide whether the vacua of the maximal isotropic subspaces of Q^{3,3} are exactly the
    rational rays of the two blocks of size four ... Nothing of this is computed").
    Why: the Born rule part of the series rests on Premise (P). The flag-sector projectors are the only record
    labels the stored recording premise itself names (one-relation.recorded-sectors-superselected-premise). If
    non-negative additive frequencies on them are linear, then on the even subalgebra of three modes the Born
    form follows from frequencies on the projectors the premises already name. The stored tool is
    synthesis.additive-weights-on-the-even-projectors-are-linear-from-three-modes-on and the size-four theorem
    it cites.
    Claims to test. (a) In Cl_Q(3,3) with the adjoint of the split, every rational ray of each block of size
    four of the even subalgebra is the vacuum ray of a rational maximal isotropic subspace W, with (W, W^dagger)
    a Witt decomposition adapted to the split. (b) Every rational orthogonal frame of a block is the set of
    sector rays of one such flag. (c) Hence a non-negative, context-independent, additive frequency function on
    flag-sector projectors is the restriction of a state of (P) on the even subalgebra of three modes. (d) At
    four modes the flag vacua are a proper subfamily of the rational rays of a block of size eight: decide
    whether the conclusion survives, and whether the state is unique.

I3. The bracket on the conformal spinors: is the commutator forced? (cross-pollination)
    Problem: op.gravitational-field-at-null-momentum, open item "a derivation of (TT)"; residue 8 of run
    2026-12-13-tt-top-down ("a derivation of the commutator on the conformal spinor module from the Clifford
    structure (covariance plus positivity excluding the anticommutator there). That is where the stance would
    be earned for integer spin, if anywhere"), and its fired kill condition K2, prong 3 ("the positive norm is
    not supplied by any stored proved clause").
    Why: Leon's stance is that quantisation is not a step (one-relation.two-presentations). The store imports
    the palatial relation on the conformal spinors (field-theory.imported-statistics-no-go-palatial-algebra)
    and builds every attached free field on it (field-theory.twistor-attachment). The cross-pollination: the
    Clifford structure supplies the module CS, its unit (right multiplication by I_6) and its reversion form of
    signature (2,2); the entanglement results supply the positivity idea; the storey supplies the conformal
    action. Put together they may decide the sign of the bracket.
    Claims to test. (a) The invariant real bilinear forms on CS under the algebra preserving the reversion
    form are spanned by its symmetric and antisymmetric parts (real and I_6 parts), so a bracket of two
    conformal spinors with values in numbers, covariant under that algebra, is an anticommutator with the
    symmetric part or a commutator with the antisymmetric part. (b) The anticommutator lift (a Clifford
    algebra on CS) has a finite module on which the conformal action is not trivial; it has no positive
    definite invariant form and no positive conformal energy. (c) The commutator lift has the polynomial
    module with a positive definite invariant form and conformal energies |s| + 1 + n (the stored attachment).
    (d) So positivity of the form, or positivity of the conformal energy, with covariance, selects the
    commutator; and the positive form of the attached one-particle modules is then a consequence. (e) What
    this does to hypothesis (AF) of synthesis.premise-tt-reduced-to-free-field-states-of-positive-norm-on-the-
    free-first-order-curvature: which of its clauses become theorems and what is left.

## Kill conditions, registered before any computation (committed in this file before the attack round)
I1.
K1.1 (polynomial form). At some exact rational sample (h invertible, Omega and its first derivatives
     arbitrary) the stored density differs from the polynomial of degree two in e = h^{-1} and at most two in
     Omega, or a determinant or inverse cannot be removed. Then claim (a) is false and the iteration has no
     finite end on the series' variables.
K1.2 (the stored stress). The stored second-order stress, used as the self-source of the first-order
     equation, does not reproduce the second-order part of the stored Einstein map, even up to (i) a term that
     is conserved identically and (ii) a local redefinition of the field of second order. Then self-coupling to
     the stored stress is not Einstein's equation at second order, and the route ends there.
K1.3 (derived against reduced; criterion fixed now). The route counts as a derivation with fewer premises
     only if every hypothesis it uses is a stored proved result or a stored imported Fact. It is REDUCED, NOT
     DERIVED if closure needs any of: (i) a rule choosing the source among stresses that differ by identically
     conserved terms; (ii) the bound on derivatives ((L), or (Q') of the record); (iii) the whole-stress clause
     ((C') of the record) or a first-order source clause; (iv) a statement that field and background enter only
     through their sum, or any reading of the field-space postulate (synthesis.field-space-premise-parallel-
     frozen-point). Each hypothesis needed is named in the title or one-liner and compared with (FS), (Q') and
     (C'), clause by clause.
K1.4 (proves too much). The same iteration, started from a first-order density with the same first-order
     equations (one that differs by a divergence, by a first-order displacement or rotation gauge term, or by
     the scalar admixture of stored model A), closes on a different second-order theory. Then the iteration
     fixes nothing without a further choice, and that choice is the result.

I2.
K2.1 (three modes, rays and frames). Some rational ray of a block of size four is not the vacuum ray of a
     rational maximal isotropic subspace adapted to the split, or some rational orthogonal frame of a block is
     not the frame of one flag. Then the stored corollary does not apply and this route gives nothing at three
     modes.
K2.2 (hypotheses of the stored theorem). The size-four theorem that the corollary cites needs more than
     flag frames supply (weights on projectors that are not sums of sectors of one flag, or additivity across
     flags that the flag-sector form does not grant). Then the hypothesis list is longer than "frequencies on
     the sectors of flags", and the result says by how much.
K2.3 (relocation; criterion fixed now). Non-negativity, context-independence and additivity of the frequencies
     are hypotheses, not theorems. What may be claimed is linearity (the Born form) on the stated scope, given
     them. If the hypothesis set is (P) restricted to the same projectors in other words, the result is filed
     as a relocation of (P) with what is gained stated exactly, and never as a derivation of (P).
K2.4 (four modes). There is a non-negative additive function on the flag-sector projectors of four modes that
     is not the restriction of a state of (P) on the even subalgebra; or two different functionals, one of them
     not positive, with the same flag-sector weights. Either is filed as the result: the first refutes the
     four-mode extension, the second says flag-sector frequencies do not fix the state.

I3.
K3.1 (positivity does not exclude the anticommutator). The anticommutator lift has a module with a positive
     definite invariant form on which the conformal algebra acts non-trivially (for instance after exchanging
     creators and annihilators on the negative part of the reversion form), or it has positive conformal
     energy there. Then covariance and positivity do not select the commutator.
K3.2 (the alternative is itself the hypothesis). The covariant brackets on CS are not exhausted by the two
     signs (a mixed bracket, commutator on one chiral half and anticommutator on the other; a graded or
     trilinear relation; a bracket whose value is not a number), so that "one of two signs" is a hypothesis of
     the strength of the conclusion. Then it is named, and the result is conditional on it.
K3.3 (derived against reduced; circularity). The past cone of what is filed contains Premise (TT) or rests
     on the imported palatial Fact for the step it claims to derive (cone tool at limit 5000). Criterion fixed
     now: the palatial relation counts as DERIVED only if every hypothesis is a stored proved result or a
     stored Fact other than the palatial one. If it needs "the storey is an associative algebra generated by
     CS with a number-valued covariant bracket" or "states of positive norm", those are named, and the verdict
     is REDUCED with the comparison to (AF) made clause by clause.
K3.4 (proves too much). The same argument, applied to the vectors of the completion (the anticommutator chart
     of one-relation.two-presentations) or to the tower planes, excludes the stored anticommutator there; or it
     excludes the stored fermions (second quantisation by the tower's anticommutator over the positive-energy
     one-particle space). Then either the argument is wrong or the store is inconsistent; say which and why.

A clause that passes is reported with its label (proved / computed / argued). A fired kill condition is filed
as the result.

## Not in scope
Changing any existing entity, premise, convention or open-problem record: those are drafted in the findings
files under "What the maintainer would change, exactly" and "Decisions for Leon". The six decisions of run
2026-12-13-tt-top-down. Any import: literature is prior art, read in session where it is described, and a
result that would have to be imported is listed as a decision for Leon and not filed.

## Targets
### A (constructive, gate lock 0)
One entity per idea at most, in this order of priority: I3, I1, I2. Build the claims (a) onward of each idea,
test every kill condition yourself, and file only what reaches the standard of a stored result. If an idea
fails, write why in the findings file; a clear account of a failure is a result of the run.
### B (cross-pollinating and adversarial, gate lock 1)
For each idea, the kill conditions that are counter-models or scope tests: K1.4 and K1.3 (read the four
papers named under I1 and say which objection applies to the Gauge Theory Gravity form; test the stored models
A to D of synthesis.source-of-the-gravitational-field-what-the-helicity-two-mode-fixes-and-four-models against
the iteration); K2.4 and K2.2 (four modes: pure rays, the invariant quadratic form on a block of size eight,
counter-models; the hypotheses of the size-four theorem); K3.1, K3.2 and K3.4 (mixed brackets, the swap of
creators and annihilators, the vectors and the tower planes, the fermions). Search the store for results in
other subjects that supply a premise, a technique or an obstruction (search_claims, find_text, cone,
neighbourhood). File at most two entities (a counter-model, an obstruction or a scope theorem that reaches the
standard of a stored result), or none. Read A's findings file midway; write what A must answer under "For A"
in your findings file (the orchestrator relays).

## How results are filed in this run
The run lands as one pull request, so you write directly into the store, but only inside new folders you own:
`store/claims/<your-new-id>/` with `entity.md`, `proof-main.tex`, `check.py` and `coverage.yaml` (copy the
structure of a recent AI-contributed entity exactly, for example store/claims/synthesis.premise-tt-reduced-to-
free-field-states-of-positive-norm-on-the-free-first-order-curvature/). `extraction.open_problem: <the
idea's problem>`. `proposed_by: {kind: ai, session: 2026-12-14-daily}`, `ai_involved: 'yes'`, credit
`Leon Butler` (role: idea, direction and review) and `Claude Fable 5.2` (role: proposal, proof and drafting,
source: run 2026-12-14-daily). Pin premises as `id@version` under `derivations[].uses` and call
`premise("id")` inside each check function for each premise it relies on. Status `proved` only with a complete
proof and pinned premises; otherwise `conjectured`, every clause labelled proved / computed / argued. Do NOT
add `assumes` edges: a postulate or hypothesis the result needs is named in the statement and listed as a
decision for Leon.

You must not: edit any other store file; edit `store/open_problems.yaml` or `store/conventions.md` (write the
proposed text in your findings file); create postulate or imported entities or `assumes` edges; change the
status of any existing entity; run git commit, push, checkout, stash or reset; run the full-store
`python -m tp check`; spawn agents; kill processes; touch anything outside LAB except
/home/claude/scratch/<your-name>/.

Scratch scripts: colony/runs/2026-12-14-daily/work/<your-name>/.
Findings: colony/runs/2026-12-14-daily/findings/attack-<your-name>.md, written early (per idea: routes, choice,
which kill conditions you test and how, BEFORE computing) and kept current; it ends with "Kill conditions:
fired or not, each with its evidence", "Unexpected links", "Proposed text for the open-problem records",
"What the maintainer would change, exactly", "Next steps per thread" and "Decisions for Leon".

## Gates on your own entity
Two attackers share 2 CPUs. Wrap every gate as `flock /tmp/gate-<0|1>.lock <command>` (A lock 0, B lock 1)
and keep scratch computations short or niced (`nice -n 10`).
    python -m tp.lint <id> --store store
    python -m tp.checkone <id> --store store
    python -m tp.mutants <id> --store store      # slow; run once, when the checks are final
    python3 colony/check4.py store/claims/<id>   # the filing gate (E401 environmental is acceptable)
All clean before you report. W413 (weak check) means a check does not notice perturbed integer literals: pin
counted or computed values.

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
  vector. Macros only from store/notation.yaml. No agent, run or method names in store text. Sentence-case
  headings, short paragraphs.
- When describing the transport principle in general, say it adds one direction that squares to -1 and one
  that squares to +1.
- Theorem/Proof only for what is proved in the entity; every hypothesis named in the formal statement. A
  conditional result names its hypotheses in its title or one-liner.
- check.py: exact arithmetic only (Fractions, GA.py, lib/gtg.py). No floats, no true division on ints, no
  math/random. Functions return bool and report through `GA.check(label, ok)`. Analytic estimates go in the
  proof text; the check pins exact instances.
- Title at most 90 characters, a name for the result and not its statement.
- Transport-essential / convenient / absent stated in the entity. Expect transport-absent for I1 and say so
  plainly; for I2 and I3 say which it is and why.

## Standards
Candour over enthusiasm. If nothing reaches the standard of a stored result, file nothing and say so in the
findings file. Reply to the orchestrator at the end in at most 20 lines: what you filed (ids), labels, kill
conditions fired or not, decisions for Leon, next steps.
