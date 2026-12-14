# Run 2026-12-13-tt-top-down: what is specific to this run

LAB = /home/claude/zero-divisors (branch run/2026-12-13-tt-top-down, off main at b750084, after pull request #81).
Session name: 2026-12-13-tt-top-down. Credit model: Claude Fable 5.2. Read colony/BRIEF.md and
colony/POLICIES.md first. This file overrides them where they differ.

## Request
Leon, 13 December 2026. He agreed that the adopted Premise (TT)
(synthesis.premise-canonical-pair-on-the-two-null-directions, a postulate) sits awkwardly with his stance that
quantisation is not a step (general relativity and quantum theory are two charts of one algebra,
one-relation.two-presentations), asked for a fresh approach that resolves the two consistently, and then said:
"build tt top down".

Top down means: do not start from the gravitational gauge field as a classical field and ask what to add to
its two free directions. Start from what the series already holds for every free field (the conformal storey
and its attachment, the statistics result) and ask what those objects give at helicity two, and whether that is
the free part of the stored first-order field. One open problem is in scope:
op.gravitational-field-at-null-momentum (its open item "a derivation of (TT)").

Any sound route is wanted (Leon, 3-4 December): standard physics that turns a premise into a theorem is a
result, labelled transport-absent. A fired kill condition, a counter-model, or a proof that the target cannot
be reached from the stated premises is a result too. Candour over enthusiasm: if the build reduces (TT) to
another hypothesis without removing it, the result is "reduced, not derived", and it is filed as that.

## The three clauses of the build
(E) Existence. field-theory.twistor-attachment holds, for every helicity s, a positive-energy module of the
    conformal storey with energies |s| + 1 + n and multiplicity (n+1)(n+2|s|+1), and hawking.imported-penrose-
    transform holds the massless fields of helicity s. The helicity-two module is therefore already among the
    series' objects. Claim to test: it is the module of the free first-order curvature. In geometric algebra
    the free first-order curvature of the stored gauge field is a map W of bivectors that commutes with I_4,
    is symmetric and trace-free and satisfies the first-order Bianchi equation; its homogeneous polynomial
    solutions of degree n should number (n+1)(n+5) over span{1, I_4}.
(S) Statistics. synthesis.locality-of-the-attached-free-fields-fixes-their-statistics proves, for polarisation
    sums of degree 0, 1, 2, that with a positive norm a free field is local exactly with the bracket sign
    eta = -(-1)^{2s}. Claim to test: the same at degree 4, for the polarisation sum of the two transverse
    trace-free directions, with the positive norm supplied by clause (iv) of the stored first-order theorem
    and not assumed. Then the bracket on the two directions is a commutator, and the pair of (TT) is forced
    once the field has states with a positive norm at all.
(I) Identification. Clause (vi) of synthesis.first-order-gravitational-field-has-two-free-directions-at-null-
    momentum-and-four-constraints: the curvatures of n_+, n_x span one line over span{1, I_4}. Claim to test:
    at each nonzero null k the map N_k -> (plane-wave solutions of the helicity-two equation at k) is a real-
    linear bijection that commutes with the stabiliser of k (a rotation of m_1, m_2 by an angle acting by
    twice the angle; the null rotations 1 + (1/2)kv acting by displacements, hence trivially on the curvature),
    and the free solutions of the first-order equation modulo displacements have no content beyond helicities
    +2 and -2 (positive frequency being positive helicity, as stored for every massless even field). Then the
    field operator has the Riemann-Silberstein form of field-theory.fock-space-maxwell-modes (4), and the
    invariant positive form on an irreducible module is unique up to one constant.

## Kill conditions, registered before any computation (committed in this file before the attack round)
K1 (existence). For some n <= 3 the number of degree-n homogeneous polynomial solutions of the free first-order
   curvature equation, over span{1, I_4}, differs from (n+1)(n+5); or at some sampled rational null k the
   plane-wave solutions do not form exactly one line over span{1, I_4}. Then the helicity-two module of the
   attachment is not the free first-order curvature and the build fails at its first step.
K2 (statistics). The degree-4 polarisation sum P is not even in k; or P(d)f vanishes at spacelike separation
   (f = 1/Q), so that locality does not decide the bracket; or the positive norm cannot be taken from a stored
   proved clause and has to be assumed. Then the commutator is not forced.
K3 (identification). The map of (I) is not a bijection, or does not commute with the stabiliser of k, or the
   free first-order solutions modulo displacements contain something beyond the two helicities (a further
   solution, a second mode per null momentum). Then the two free directions are not the storey's module.
K4 (circularity, and derived against reduced). The past cone of what is filed contains (TT), or the build
   rests on a clause of equal strength. Criterion fixed now: the build counts as a DERIVATION of (TT) only if
   every hypothesis is a stored proved result, a stored imported Fact, or a postulate the store already assumes
   for another field (the photon included). If it needs a new hypothesis (for instance "the free part of the
   gravitational gauge field is one of the series' attached free fields, with positive norm"), the verdict is
   REDUCED, NOT DERIVED: the hypothesis is named in the title or one-liner, compared in strength with (TT)
   clause by clause, and (TT) stays a postulate unless Leon decides otherwise.
K5 (proves too much). The argument of (E) and (S) applies word for word to helicity 3/2, or to helicities
   5/2 and above, and nothing stored selects two. Then (E) is no derivation of gravity's pair in particular:
   say what does select helicity two (the stored gauge field whose free part it is; a conserved source; or
   nothing), with its label.
A clause that passes is reported with its label (proved / computed / argued). A fired kill condition is filed
as the result.

## Not in scope
Anything beyond first order. A state of the pair (near a hole or elsewhere). The dipole obstruction. A
derivation of the palatial relation itself (the storey's commutator is an imported quantisation for the photon
too; that residue is named in the report and not attacked here). Changing the status of (TT), the conventions'
section "Gravity and the graviton", or the open-problem record: those are Leon's decisions and are drafted in
the findings files only.

## Imports
No new imported entity in this run. Pin stored Facts (hawking.imported-penrose-transform,
field-theory.imported-standard-field-theory, field-theory.imported-statistics-no-go-palatial-algebra,
synthesis.imported-free-field-spin-statistics-and-guido-longo-theorem) where they say what is needed at their
stored version, named as imported. Literature beyond them is prior art, flagged "from memory", never a
premise. Leon prefers a GA derivation inside the entity wherever the proof is short.

## Targets
### TA (constructive, gate lock 0)
Build (E), (I), (S) in that order. Suggested shape, at most two derived entities:
1. The free first-order gravitational field as the helicity-two module: (E) and (I) together. Work with the
   stored curvature R_k[h](B) = -(1/2) k ^ h(B . k), the stored n_+, n_x, G_k, and lib/GA.py (lib/gtg.py if
   useful). Momentum side first (rational null k, for instance 3e_0 + 2e_1 + 2e_2 + e_3 and e_0 + e_3), then
   the polynomial count for n = 0, 1, 2, 3 by exact rank over the rationals. State the field equation in GA
   and derive it from the stored definition at first order.
2. The pair on the two directions from locality and the invariant form: (S), the Riemann-Silberstein form of
   the field operator, uniqueness of the invariant positive form up to one constant (prove it for the mode line
   at each k from the stabiliser; do not cite Schur for the infinite-dimensional module unless you prove what
   you use), and the statement of (TT) as a conditional theorem with every hypothesis named. Apply K4 yourself
   and put the verdict in the one-liner.
If one entity holds it all within the length the store's entities have, file one.
### TB (cross-pollinating and adversarial, gate lock 1)
1. K5, in full: run the argument at helicity 3/2 and 3 against the stored content. What stops it, or does
   nothing? Search the store (higher helicity, gravitino, slot modules, the capacity results, the source
   result synthesis.source-of-the-gravitational-field-what-the-helicity-two-mode-fixes-and-four-models, the
   soft-momentum clause) before answering.
2. K4: the cone of the stored results TA must use. Does any of them rest on (TT), on a Reading, or on an
   "argued" clause where a proved one is needed? Is the positive norm of clause (iv) the norm of states, or
   only a statement about a classical bilinear? Is the photon's own pair derived anywhere, or is it a
   construction on the same footing (field-theory.fock-space-maxwell-modes (1) calls its relation to the
   palatial algebra "an analogy, not a construction")? If the photon's pair is itself posited, say exactly
   what one clause would carry both.
3. The attachment's domain: synthesis.attachment-transport-is-flat-only-where-weyl-vanishes and
   synthesis.weyl-flat-variations-carry-only-the-stress-trace-and-the-whole-stress-clause-is-the-trace-free-
   channel say the attachment lives on Weyl-flat fields. A helicity-two excitation is first-order Weyl
   curvature. Is the build self-consistent at first order, or does it leave the attachment's domain?
4. Counter-models to (S): a local quantisation of the two directions with positive norm that is not the
   commutator; the Krein case c = -1; a real (not span{1, I_4}) structure with half the modes.
5. If time allows: the other way named in (TT), the field as the response of the stored quantum fields. The
   stored Fact field-theory.imported-standard-field-theory names Weinberg-Witten. At first order on the flat
   background the stored matter has a covariant conserved stress. Does the Fact, as stored, close that way,
   or which hypothesis fails? Argue only from the stored statement; a closure that needs more than is stored
   is listed as a decision, not filed.
TB files at most one entity (an obstruction, a scope theorem or a counter-model that reaches the standard of a
stored result), or none. Read TA's findings file midway and send TA nothing directly: write what TA must
answer under "For TA" in your findings file; the orchestrator relays.

## How results are filed in this run
The run lands as one pull request, so you write directly into the store, but only inside new folders you own:
`store/claims/<your-new-id>/` with `entity.md`, `proof-main.tex`, `check.py` (and `coverage.yaml` if the
recent entities have one; copy their structure). Copy the structure of a recent AI-contributed entity exactly,
for example store/claims/synthesis.first-order-gravitational-field-has-two-free-directions-at-null-momentum-
and-four-constraints/ or an entity added by pull request #81. `extraction.open_problem:
op.gravitational-field-at-null-momentum`. `proposed_by: {kind: ai, session: 2026-12-13-tt-top-down}`,
`ai_involved: 'yes'`, credit `Leon Butler` (direction) and `Claude Fable 5.2` (proposal, proof and drafting),
source `run 2026-12-13-tt-top-down`. Pin premises as `id@version` under `derivations[].uses` and call
`premise("id")` inside each check function for each premise it relies on. Status `proved` only with a complete
proof; otherwise `conjectured`, every clause labelled proved / computed / argued. Do NOT add `assumes` edges: a
postulate or hypothesis the result needs is named in the statement and listed as a decision for Leon.

You must not: edit any other store file; edit `store/open_problems.yaml` or `store/conventions.md` (write the
proposed text in your findings file); create postulate entities or `assumes` edges; change the status of any
existing entity; run git commit, push, checkout, stash or reset; run the full-store `python -m tp check`; spawn
agents; kill processes; touch anything outside LAB except /home/claude/scratch/<your-name>/.

Scratch scripts: colony/runs/2026-12-13-tt-top-down/work/<your-name>/.
Findings: colony/runs/2026-12-13-tt-top-down/findings/attack-<your-name>.md, written early (routes, choice,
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
  parenthetical reading. No bare imaginary unit: the field theory's unit is I_4 (U1 of store/conventions.md);
  where truly impossible declare `outside_ga` with the reason.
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
- Transport-essential / convenient / absent stated in the entity. Expect transport-absent or -convenient here
  and say so plainly.

## Standards
Candour over enthusiasm. Flag every piece of literature cited from memory. If nothing reaches the standard of a
stored result, file nothing and say so in the findings file: a clear account of why a route fails is worth more
than a weak entity. Reply to the orchestrator at the end in at most 15 lines: what you filed (ids), labels,
kill conditions fired or not, decisions for Leon.
