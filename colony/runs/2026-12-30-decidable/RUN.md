# Run 2026-12-30-decidable: what is specific to this run

LAB = /home/claude/zero-divisors (branch run/2026-12-30-decidable, off main at a5da4e3, after pull request #97).
Session name: 2026-12-30-decidable. Credit model: Claude Fable 5.2. Read colony/BRIEF.md and colony/POLICIES.md
first. This file overrides them where they differ.

## Request
Leon, 30 December 2026: "Take a look at the open problems in the physics graph - look for angles of attack and
try to solve them."

Background the orchestrator weighed. Since 30 November about fifteen runs have gone at the frontier problems
(Einstein's equations from the field theory, the number N, the primordial spectrum, positivity of values, (TT),
three consolidating principles); nearly all ended "reduced, not derived", transport-absent, with no problem
settled, and on 17 December Leon stopped the daily campaign saying the research felt at a dead end. This run
therefore does NOT go back to those. It takes the items in the open-problem records that are decidable: a
definite mathematical question, a computation that was queued and not run, or a premise whose derivation,
refutation or independence can be shown by a proof or a pair of models. The aim is to meet success clauses, or
named parts of them, and to say plainly when a clause cannot be met.

Any sound route is wanted (Leon, 3-4 December): a premise or open step turned into a theorem by standard physics
or mathematics is a result, labelled transport-absent. A fired kill condition, a counter-model or a proof that a
target cannot be reached from the stated premises is a result too. Do not redo settled work: the open-problem
records (`known`, `attack`) say what is settled; read your problems' records in full first
(`python3 colony/labcli.py get_open_problem '{"id": "op.x"}'`).

## Targets (A constructive, B cross-pollinating and adversarial, in each cluster)

### W. Walls and degenerations (op.eigenbundle-class-of-degenerations, op.wall-class-invariant)
Open in the first: the class of the eigenbundle of the position vector at an isolated degeneration in codimension
m >= 5 (stored for m = 3: synthesis.position-vector-eigenbundle-in-codimension-three-has-a-class-of-order-two),
whether the stored clock of period eight governs it, the class relative to the whole base, and whether the
two-sided rung count equals the stored one-sided k(Sigma). The record says a proof in codimension five "needs
an integer invariant of a three-sphere of rotations that the store does not hold".
WA: the orchestrator's lead, checked by hand only for m = 5 (treat it as a conjecture to test, and register your
own kill conditions before computing). With x on the unit sphere of R^m acting on a module M of Cl(m,0):
(1) Upper bounds by extension of the module. If M carries one more generator e_{m+1} anticommuting with all
x and of square +1, the rotor R(x) = (1 + x e_{m+1})/sqrt2 carries the positive eigenspace of e_{m+1} to that of
x for every x of the equator, an explicit global frame: the class of M vanishes. The least modules of Cl(m,0)
have dimensions 1, 2, 4, 8, 8, 16, 16, 16, 16, 32, ...; so the class of the least module vanishes for
m = 0, 4, 6, 7 mod 8, twice it vanishes for m = 2, 3 mod 8, and for m = 1 mod 4 the two inequivalent least
modules (pseudoscalar +1 and -1) have opposite classes. That pattern is the mod-8 clock; derive it from the
stored clock if the store holds it in a usable form.
(2) A real-valued invariant in place of the missing integer. For a clutching map g from the sphere S^{m-2}
into the invertible elements acting on the pole's eigenspace, the trace over the module of the (m-2)-th
power of the Maurer-Cartan form g^{-1}dg is a closed form (d of it is a trace of an even power, zero by
cyclicity), additive under direct sums, zero on constants, so its integral is a homotopy invariant that survives
adding flat directions and multiples. For the position vector the clutching map is u -> u e_1 (m = 5: at
u = e_1 the three Maurer-Cartan values are e_i e_1, their product is e_1e_2e_3e_4, which acts on the pole's
eigenspace as the pseudoscalar times e_5, that is as +1 or -1: trace 4 times 6, not zero). The top power is a
multiple of the pseudoscalar, central of square +1 exactly for m = 1 mod 4. If this stands: infinite order for
every m = 1 mod 4 with no import, and with the stored fixed-form completion theorem
(synthesis.fixed-form-completion-over-a-ball-exists-iff-the-eigenbundle-is-stably-trivial) no multiple of the
least module is repaired there.
(3) State exactly what is left: nontriviality for m = 2, 3 mod 8 with m >= 10 (classical periodicity; not
imported unless you look the source up and list it as a decision), and anything of (1)-(2) that fails.
Kill conditions registered by the orchestrator: KW1, the top-power trace vanishes or is not homotopy invariant
on the class of maps the stored completion theorem uses (continuous, not smooth: say how the gap is closed);
KW2, the frame of (1) fails on some stored module or signature convention (check which Clifford algebra the
stored m = 3 result uses); KW3, the result contradicts the stored m = 3 statement (order two, repaired exactly
on even multiples).
WB: (1) op.wall-class-invariant's success clause has two exits; go for the second: a pair of tame walls with
isomorphic ring data (integral cohomology ring with x, the class a where x^2 = 0, the side's signature) and
different k, or a proof that the stored results exclude such a pair in dimension four. Read the stored
lens-wall, Stolz-import and product results first; candidate pairs are walls with equal cohomology rings and
different KO-theory or different Steenrod operations (products, lens spaces L^n(4) against fake or twisted
ones, connected sums). (2) The two-sided count against the one-sided k(Sigma) on the smallest stored wall where
they could differ. (3) Attack WA: the continuous-against-smooth gap, the module and signature conventions,
whether "the stored clock" is the same clock, and whether the invariant of (2) is new to the store or already
there in another subject (search for Maurer-Cartan, winding, degree). Kill condition KW4: every candidate pair
has different ring data once the class a and the side are included.

### F. Fields: the scalars' curvature coupling and the harmonics (op.curvature-coupling-across-subjects, op.helicity-per-boundary-mode)
FA: op.curvature-coupling-across-subjects, last exit of the success clause: derive the curvature coupling of
the rung field's doublets beyond tree level. The record says the one-loop form "a multiple of the departure
from the conformal value, is cited from memory and not derived", and that the linear rung field has four
invariant couplings (synthesis.curvature-couplings-of-the-linear-rung-field-and-the-normal-pair-mixed-with-the-
first-order-field). Derive the one-loop logarithmic running of the four couplings on the stored content (scalar
loops with the stored quartics of the D-term action; gauge loops at gauge parameter one, clause (K1); the
family couplings), in the store's scheme (the stored heat-kernel or scaling-degree results; look them up), as a
linear system dX/dt = L X for the departure X from the conformal point. Then decide, as theorems or computed
statements: is the conformal point fixed at one loop; starting from the stored tree reading (all four zero),
can the coupling to N reach the tilt window [1.5225, 1.5481] at any scale between the weak scale and the stored
ceiling, or is the sign of the departure preserved; do the couplings to Re Q and Im Q stay zero if they start
zero. Kill conditions: KF1, the store lacks a loop rule the computation needs (name it; the result is then
conditional on it as a named hypothesis); KF2, the conformal point is not fixed at one loop on the stored
content (a first-class result: file it).
FB: (1) op.helicity-per-boundary-mode: the two harmonic-analysis facts still cited from memory, completeness of
the spinor harmonics (SH) and of the tensor harmonics (C1), derived in geometric algebra from what is stored
(synthesis.spherical-harmonics-of-the-two-sphere-derived-with-their-completeness,
synthesis.hodge-split-of-tangent-fields-on-the-two-sphere-derived): spinor harmonics as restrictions of
monogenic polynomials or by the rotor lift to the three-sphere; trace-free symmetric fields by two applications
of the stored split. Say exactly what J3 version 5 then still assumes. (2) Attack FA: is "the conformal point
is fixed" true of the stored content with its family couplings and two doublets, or only of the scalar loop;
does the stored tree reading survive (what in the store says the tree value is zero and not conformal); is the
tilt fit's scalar a field that exists before the descent at all. Kill condition KF3: completeness needs an
analytic fact the store does not hold (name it: for example density of polynomials on the sphere).

### Q. Queued derivations of 28 December (op.second-order-breaking item 6, op.matter-asymmetry-origin item (l), op.r-premises-external items 9 and 10)
Leon's decision of 24-28 December on three audit items was "record now, derive later". They are recorded as
attack items and not run. The chat computations behind them are unstored; redo them from the store.
QA: (1) op.second-order-breaking, the item "Premise (H) as a choice of point": the real texture with no 120,
diagonalised exactly, with a global and certified search (exact rational or interval arithmetic, not a local
float search): the region of breaking size and M_3/alpha where the lightest mass is at most 0.1 meV, on each
sign of M_3/alpha; whether an inverted-ordering solution exists within the stored ranges; what the mass-sum
prediction reads without (H). (2) op.matter-asymmetry-origin item (l): the stationarity of the full-equilibrium
state and the sensitivity of the mirror share to a deposit not thermal in its conserved charges (the unstored
values 1 + (7821/6734) y_e and 1 + (1221/922) y_e in the two phases: rederive, do not trust), and the lowest
temperature ratio at which the mirror has an unbroken phase with the anomalous weak process active (unstored
estimate 1.7 to 1.9e-3), as far as exact or certified statements reach; the rest stays in the proof text as
argued. Kill conditions: KQ1, the certified search contradicts the local one of 24 December (file the
contradiction); KQ2, the mirror estimate needs a thermal-field-theory input the store does not hold (name it).
QB: (1) op.r-premises-external item 10: read Hafner's theorem itself (arXiv:math/0612501, "Creation of fermions
by rotating charged black-holes"; WebFetch the abstract and the full text), set rotation and charge to zero, and
decide whether its hypotheses match the stored collapse model; if they do, write the imported Fact and the
derivation of the flux from it, so that Premise (I) becomes a theorem for the Dirac field in that model (a
decision for Leon: imports and status changes are his). Note that the run of 4 December dropped a Hafner import:
find out why before repeating it. (2) Item 9, one premise on the outgoing sector: state it on both branches,
rerun the null-vacuum and univalence arguments with the past horizon, list which stored results change, and
check the two-horizon case Lambda > 0. (3) Attack QA: recompute one number of each of its results by another
route. Kill condition KQ3: Hafner's hypotheses do not match (say which: the star's surface, the initial state,
the limit taken).

### S. The outcome selector (op.outcome-selector-premises)
Success clause: for each of (A), (B), (C) a derivation from stored content, a refutation from stored content,
or a pair of models showing independence. No run has taken this problem as a target.
SA (constructive): independence by models. (1) The pair asked for in attack item 5: two models of the stored
premises, one with an actual string and the rule, one without, agreeing on every stored result; make precise
what "model of the stored premises" means here (which premises, which results are functions of the state
alone), and prove the agreement as a theorem and not as a remark. (2) A second rule with the same weights
(attack item 3), to show that (B) is not forced. (3) Whether any stored state-selection premise fixes the state
of the rungs beyond the first (attack item 2).
SB (adversarial): try to refute. (1) (C) against the store's own requirements: for two records at spacelike
separation on an entangled pair, the rule declares the second outcome with a threshold that depends on the
first, so the declared pair of outcomes depends on the order in which the two events read their rungs on a set
of strings of positive weight; compute that weight exactly for a stored two-party state; then decide whether
any stored structure supplies an order of spacelike events (attack item 4; the stored requirement of 18
November that no signal pass outside the light cone, the wall sequence, the flat background of Gauge Theory
Gravity with its displacement gauge) or whether (C) needs a datum that breaks a stored symmetry. (2) (A)
against the indifference premise in its stored wording (one-relation.imported-indifference-instrument, both
clauses). (3) Attack SA's pair of models: does a model "with a string" still satisfy every stored premise.
Kill conditions: KS1, the order dependence has weight zero for every stored state (then (C) is harmless);
KS2, the stored indifference premise decides (A) one way on its wording alone (then say which, and that it is
a matter of wording).

## Bridge pass
After the attack round the orchestrator reads every findings file and relays cross-cluster links with the fix
round. Write an "Unexpected links" section.

## Imports
You MAY create imported entities (status `imported`, `imported_from` with author, year, title, journal or
arXiv id, theorem or section number) only if you looked the source up in this session (WebSearch / WebFetch:
arXiv abstract or full text, or the publisher page, enough to confirm the statement, its hypotheses and the
theorem number). Record the URL and what you confirmed in the extraction note; `extraction.source_formal` holds
the source's form, the statement is then restated in GA (U4 of store/conventions.md) without strengthening it.
A result you could not confirm is cited from memory as prior art only, never imported, and is listed as a
decision. Search the store first (grep store/, search_claims) and pin an existing Fact if it says what you need.
At most two imported entities per attacker; each is listed under "Decisions for Leon". Leon prefers a GA
derivation inside the entity over an import wherever the proof is not long.

## How results are filed in this run
The run lands as one pull request, so you write directly into the store, but only inside new folders you own:
`store/claims/<your-new-id>/` with `entity.md`, `proof-main.tex`, `check.py`. At most two derived entities per
attacker, plus the imported Facts allowed above; prefer one strong derived entity. Copy the structure of a recent
AI-contributed entity exactly (for example store/claims/synthesis.second-order-stress-of-the-first-order-
gravitational-field/ or an entity of pull request #97). `extraction.open_problem:` your cluster's op id.
`proposed_by: {kind: ai, session: 2026-12-30-decidable}`, `ai_involved: 'yes'`, credit `Leon Butler`
(direction) and `Claude Fable 5.2` (proposal, proof and drafting), source `run 2026-12-30-decidable`. Pin
premises as `id@version` under `derivations[].uses` and call `premise("id")` inside each check function for each
premise it relies on. Status `proved` only with a complete proof; otherwise `conjectured`, every clause labelled
proved / computed / argued. Do NOT add `assumes` edges: a postulate the result needs is named as a hypothesis in
the statement and listed as a decision for Leon.

You must not: edit any other store file (exception: APPEND a reference entry to `store/references.yaml` with
`cat >>` after checking the key does not exist); edit `store/open_problems.yaml` (write the proposed record text
in your findings file); create postulate entities or `assumes` edges; change the status of any existing entity;
run git commit, push, checkout, stash or reset; run the full-store `python -m tp check`; spawn agents; kill
processes; touch anything outside LAB except /home/claude/scratch/<your-name>/.

Scratch scripts: colony/runs/2026-12-30-decidable/work/<your-name>/.
Findings: colony/runs/2026-12-30-decidable/findings/attack-<your-name>.md, written early (routes, choice, kill
conditions BEFORE computing) and kept current; it ends with "Unexpected links", "Proposed text for the
open-problem record", "What the maintainer would change, exactly" and "Decisions for Leon".

## Gates on your own entity
Eight attackers share 2 CPUs. Wrap every gate as `flock /tmp/gate-<0|1>.lock <command>` (every A attacker uses
lock 0, every B attacker lock 1) and keep scratch computations short or niced (`nice -n 10`).
    python -m tp.lint <id> --store store
    python -m tp.checkone <id> --store store
    python -m tp.mutants <id> --store store      # slow; run once, when the checks are final
    python3 colony/check4.py store/claims/<id>   # the filing gate (E401 environmental is acceptable)
All clean before you report. W413 (weak check) means a check does not notice perturbed integer literals: pin
counted or computed values.

## Language rules (the maintainer's standing rules; lint enforces several)
- Everything in real geometric algebra; gravity in Gauge Theory Gravity (gauge fields h-bar and Omega on flat
  spacetime). Never "curved spacetime". No tensor-index arguments except as a labelled parenthetical reading. No
  bare imaginary unit: on the radial atom's ladders the unit is J = e_2e_3 (U2), on the horizon's continuum modes
  I_4 (U1), on a massive Dirac line the right unit I sigma_3, per store/conventions.md; where truly impossible
  declare `outside_ga` with the reason.
- Derive in GA inside the entity where the proof is short; literature is prior art, never a premise, unless it
  is a stored imported Fact that you pin and name as imported.
- No em dashes. Never "honest"/"honestly", never "load-bearing". Q(v) for the square of a vector. Macros only from
  store/notation.yaml. No agent, run or method names in store text.
- Theorem/Proof only for what is proved in the entity; every hypothesis named in the formal statement. A
  conditional result names its hypotheses in its title or one-liner.
- check.py: exact arithmetic only (Fractions, GA.py, lib/gtg.py). No floats, no true division on ints, no
  math/random. Functions return bool and report through `GA.check(label, ok)`. Analytic estimates go in the proof
  text; the check pins exact instances.
- Title at most 90 characters, a name for the result and not its statement.
- Transport-essential / convenient / absent stated in the entity.

## Standards
Candour over enthusiasm. Flag every piece of literature cited from memory. If nothing reaches the standard of a
stored result, file nothing and say so in the findings file: a clear account of why a route fails is worth more
than a weak entity. Reply to the orchestrator at the end in at most 15 lines: what you filed (ids), labels,
kill conditions fired, decisions for Leon.

