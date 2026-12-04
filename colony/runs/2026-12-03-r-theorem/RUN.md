# Run 2026-12-03-r-theorem: what is specific to this run

LAB = /home/claude/phys-graph (branch run/2026-12-03-r-theorem, from main at cf977fa, already checked out).
Session name for proposals: 2026-12-03-r-theorem. Model for credit entries: Claude Fable 5.2.
Read colony/BRIEF.md (standards) first. This file overrides it where they differ.

## Request
Leon, 3 December 2026, on Premise (R) (singularity.r-regularity-fixed-locus, postulate, version 4, eleven
direct dependants, future cone 164): "It doesn't need to be derived via transport, just derived so it is a
theorem." Then: "spin up Fable 5.2 agents to tackle this."

So the goal is NOT the success clause of op.r-premises-external (which asks for a principle of the series).
The goal is: a proved theorem whose conclusion is the content of (R), holding given premises that carry no
temperature and no period (the Hadamard condition, quasi-freeness, gauge invariance, the time orientation,
J3 or a weaker reduction), with neither (R) nor (N+) anywhere in its past cone. Standard physics as premise
is acceptable, provided it is either already a stored Fact/postulate or listed as a decision for Leon. The
result will be transport-absent; that is expected and must be said. It is recovery, not evidence for the
programme; its value is that the thermal chain stops resting on a thermal postulate.

Known obstacle that no attacker may skip: the stored wording of (R) is on point spectrum (the ladders
{v_k, v_k^*} of the radial atom, a phase-acting Killing flow), while (N+) and every derivation route live on
the continuum of the generators, and (R)'s own note says the ladder wording is recovered "only for modes of
vanishing Mellin width". A theorem that delivers the continuum statement alone does not let the eleven
dependants repin; the gap must be closed by a discretisation clause with an exact error statement, or the
dependants must be shown to use only what the continuum statement gives, or the gap stated precisely.

## Targets (two clusters, one constructive and one adversarial attacker each)

### C. Collapse holes: (R) as a theorem from the state before collapse
Start from: synthesis.collapse-in-vacuum-regular-at-future-horizon-selects-hawking-temperature (null shell,
holds given J3 only), synthesis.collapsing-hole-flux-from-ground-state-on-the-ingoing-sheet (its cone
lists (R), (N+), (R_Lambda), (C_loc), the intrinsic clock (IC) and others: find out why),
synthesis.hadamard-scaling-limit-premise (now a theorem: every gauge-invariant quasi-free Hadamard Dirac
state has the null vacuum as generator scaling limit at every point of every local Rindler horizon),
synthesis.hadamard-deposit-premise (HD), synthesis.imported-haag-local-normality (Haag, Narnhofer, Stein
1984), hawking.joint-j3-s-wave-reduction (J3), op.helicity-per-boundary-mode, op.r-premises-external.

CA (constructive), route "Hadamard before collapse gives the late-time I-state":
1. Audit the past cones of the two collapse results (`cone`, past). Say exactly which steps bring in (R),
   (N+) and the rest; separate citations that are used from citations of clauses that do not need them
   (the store has done this before: see the 7 November reduction recorded in op.r-premises-external).
2. Prove, for a spherical collapse whose state is gauge-invariant quasi-free Hadamard near the forming
   horizon (no stationarity, no temperature), that the late-time state of the near-horizon outgoing modes
   is the continuum I-state at rapidity period 2pi, i.e. KMS at kappa/2pi, given J3. The scaling-limit
   theorem and the regular parameter U of the stored collapse result should do most of the work; the
   null shell is the model case, and the general case needs only that the ray-tracing map is C^1 with
   nonzero derivative at the last escaping ray (Fredenhagen and Haag 1990, from memory: prior art, read
   before citing, never a premise).
3. Deliver the discrete wording of (R) from it (coordinate with DA, who owns the discretisation clause:
   read findings/attack-DA.md midway).
4. Kill condition C1: a step needs (R), (N+), a stationarity of the state, or a period, that cannot be
   removed. C2: the general collapse needs more than C^1 of the ray-tracing map plus Hadamard.

CB (adversarial and cross-pollinating), route "what is still thermal input":
1. Try to break CA's route: hidden thermal input (Premise (I) on the flux at infinity, the intrinsic clock
   (IC), (C_loc), the orientation of the unit I_4 relative to time), counter-models (a Hadamard state
   before collapse whose late-time marginal is not KMS at kappa/2pi: if none exists, say why exactly),
   and the dependence on J3.
2. Can J3 be avoided? Work on the full four-dimensional field restricted to the ingoing sheet, using the
   stored restriction results (synthesis.dirac-states-restrict-to-null-hypersurfaces-through-the-flux-
   contraction-and-are-thin-layer-limits-under-the-generator-car and relatives), and decide whether the
   single-mode KMS statement of (R) needs the partial-wave reduction at all.
3. The orientation datum: decide whether it can be stated as the time orientation (a convention every
   derivation of the Hawking temperature makes) without loss, or whether it carries content in the store
   (op.r-premises-external, 7 November paragraph).
4. Kill condition C3: a Hadamard pre-collapse state exists whose late-time single-mode marginal is not
   KMS at kappa/2pi (then (R) is not a theorem on that hypothesis and the counter-model is the result).

### D. Discretisation, the eternal hole, and the dependants
Start from: singularity.r-regularity-fixed-locus, synthesis.positive-null-energy-gives-r-premises,
synthesis.point-spectrum-boost-admits-no-half-sided-translations, obj.hawking.continuum-mode-space,
synthesis.microlocal-condition-on-a-generator-gives-the-local-null-ground-state,
synthesis.local-normality-at-the-edge-gives-the-null-ground-state,
synthesis.stationary-horizon-state-is-its-own-edge-scaling-limit,
synthesis.imported-kay-wald-uniqueness-and-no-go, and the eleven direct dependants of (R).

DA (constructive), route "continuum to ladder, then the eternal case":
1. The discretisation clause: from the continuum I-state at rapidity period 2pi (on the generator
   algebra), derive the ladder statement of (R) for wave-packet modes, with an exact statement of what is
   recovered: either an exact identity for a stated family of packets, or a bound in the Mellin width that
   is computed exactly. If only the limit is available, say so and state what the dependants then get.
2. For each of the eleven direct dependants of (R), decide from its proof which clause of (R) it uses
   (single-mode KMS at the period; positivity; the Euclidean wording) and whether the continuum statement
   or the discretised one suffices. Table it.
3. The eternal hole: assemble the temperature-free derivation that the store already nearly has
   (Hadamard on the generators at the bifurcation surface plus boost stationarity gives (N+) by the
   microlocal and edge-scaling results; (N+) gives (R) by the stored theorem). Say whether this is
   already a theorem in the store up to assembly, and whether its premises are thermal in disguise
   (Hadamard across the bifurcation surface is Kay and Wald's hypothesis).
4. Kill condition D1: the discretisation needs a choice of packet that is itself a period or temperature.
   D2: some dependant uses a clause of (R) that no temperature-free theorem delivers.

DB (adversarial), route "break the discretisation and the eternal case":
1. Attack DA's discretisation with the stored obstruction synthesis.point-spectrum-boost-admits-no-half-
   sided-translations: does point spectrum of the boost make the ladder wording of (R) unreachable from
   the continuum, rather than only approximable?
2. Build counter-models: a state satisfying every temperature-free premise DA uses whose ladder marginals
   are KMS at another period, or not KMS at all.
3. Decide whether "Hadamard across the bifurcation surface" (the eternal case) is a thermal input in
   disguise: is it equivalent, within stationary quasi-free states, to (R) itself? If so the eternal case
   gives a renaming, not a derivation, and that is the result.
4. Kill condition D3: within stationary gauge-invariant quasi-free states, the eternal-case premise is
   equivalent to (R) (renaming only).

## Bridge-hunter
Started about midway. Reads findings/attack-*.md, tests links between C and D (for example: CA's late-time
statement is exactly the input DA's discretisation needs; CB's J3-free restriction feeds DA's dependants
table; DB's obstruction bounds CA's step 3), relays through the orchestrator.

## How results are filed in this run
The run lands as one pull request (or a bundle if push is refused), so you write directly into the store,
but only inside new folders you own: `store/claims/<your-new-id>/` with `entity.md`, `proof-main.tex`,
`check.py`. At most two entities per attacker; prefer one strong one. Copy the structure of
`store/claims/synthesis.second-order-stress-of-the-first-order-gravitational-field/` exactly (front matter,
four levels, extraction note listing decisions for the maintainer). `extraction.open_problem:
op.r-premises-external` (or op.helicity-per-boundary-mode for a J3 result). `proposed_by: {kind: ai,
session: 2026-12-03-r-theorem}`, `ai_involved: 'yes'`, credit `Leon Butler` (direction) and `Claude Fable
5.2` (proposal, proof and drafting), source `run 2026-12-03-r-theorem`. Pin premises as `id@version` under
`derivations[].uses` and call `premise("id")` inside each check function for each premise it relies on.
Status `proved` only with a complete proof; otherwise `conjectured`, every clause labelled proved /
computed / argued. Do NOT add `assumes` edges: a postulate the result needs is named as a hypothesis in
the statement and listed as a decision for Leon.

You must not: edit any other store file (exception: APPEND a reference entry to `store/references.yaml`
with `cat >>` after checking the key does not exist); edit `store/open_problems.yaml` (write the proposed
record text in your findings file); create postulate or imported entities or `assumes` edges (list them as
decisions for Leon); change the status of (R) or any existing entity; run git commit, push, checkout,
stash or reset; run the full-store `python -m tp check`; spawn agents; kill processes; touch anything
outside LAB except /home/claude/scratch/<your-name>/.

Scratch scripts: `colony/runs/2026-12-03-r-theorem/work/<your-name>/`.
Findings: `colony/runs/2026-12-03-r-theorem/findings/attack-<your-name>.md`, written early (routes, choice,
kill conditions BEFORE computing) and kept current; it ends with "Unexpected links", "Proposed text for
the open-problem record", "What would make (R) a theorem (the maintainer's change, exactly)" and
"Decisions for Leon".

## Gates on your own entity
Four attackers share 2 CPUs. Wrap every gate as `flock /tmp/gate-<0|1>.lock <command>` (CA and DA use
lock 0; CB and DB use lock 1) and keep heavy scratch computations short or niced (`nice -n 10`).
    python -m tp.lint <id> --store store
    python -m tp.checkone <id> --store store
    python -m tp.mutants <id> --store store      # slow; run once, when the checks are final
    python3 colony/check4.py store/claims/<id>   # the filing gate (E401 environmental is acceptable)
All clean before you report. W413 (weak check) means a check does not notice perturbed integer literals:
pin counted or computed values.

## Language rules (the maintainer's standing rules; lint enforces several)
- Everything in real geometric algebra; gravity in Gauge Theory Gravity (gauge fields h-bar and Omega on
  flat spacetime). Never "curved spacetime". No tensor-index arguments except as a labelled parenthetical
  reading. No bare imaginary unit: on the radial atom's ladders the unit is J = e_2e_3 (U2), on the
  horizon's continuum modes I_4 (U1), per store/conventions.md; where truly impossible declare
  `outside_ga` with the reason.
- Derive in GA inside the entity where the proof is short; literature is prior art, never a premise,
  unless it is already a stored imported Fact that you pin and name as imported.
- No em dashes. Never "honest"/"honestly", never "load-bearing". Q(v) for the square of a vector. Macros
  only from store/notation.yaml. No agent, run or method names in store text.
- Theorem/Proof only for what is proved in the entity; every hypothesis is named and stated in the formal
  statement. A conditional result names its hypotheses in its title or one-liner.
- check.py: exact arithmetic only (Fractions, GA.py, lib/gtg.py). No floats, no true division on ints, no
  math/random. Functions return bool and report through `GA.check(label, ok)`. Analytic estimates that
  cannot be checked exactly go in the proof text; the check pins exact instances.
- Title at most 90 characters, a name for the result and not its statement.
- Transport-essential / convenient / absent stated in the entity (here: absent, expected).

## Standards
Candour over enthusiasm. A fired kill condition, a counter-model or a proof that (R) cannot be reached
from the stated premises is a result and is filed as one. Flag every piece of literature cited from
memory. If nothing reaches the standard of a stored result, file nothing and say so in the findings file:
a clear account of why a route fails is worth more than a weak entity.
