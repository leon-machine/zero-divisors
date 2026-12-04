# Run 2026-12-04-top-problems: what is specific to this run

LAB = /home/claude/phys-graph (branch run/2026-12-04-top-problems, from main at 171bde8, checked out).
Session name for proposals: 2026-12-04-top-problems. Model for credit entries: Claude Fable 5.2.
Read colony/BRIEF.md (standards) first. This file overrides it where they differ.

## Request
Leon, 4 December 2026, after the merge of run 2026-12-03-r-theorem (Premise (R) made a theorem given two
temperature-free postulates): "take a similar approach with the other open problems - not everything
necessarily needs to be proved via the transport principle. Look at the most important open problems and
tackle those with Fable 5.2."

So, as in that run: the goal is to turn the most built-upon premises of the store into theorems, or to
weaken, refute or show them independent, using ANY sound route, standard physics included. A theorem that
holds given standard, non-thermal, physically accepted inputs (locality, covariance, the spectrum condition,
the Hadamard condition, cluster decomposition) is a success, provided each input is either a stored
Fact/postulate already or listed as a decision for Leon. Results will often be transport-absent; say so. The
value is that the store stops resting on ad hoc premises. Where the premise is false, a counter-model is the
result. Where a theorem would merely restate the premise under another name (on some algebra equivalent to
it), say so plainly, as the previous run did for (H_E): a change of kind is not a change of strength.

Importance was ranked by future cone (how much of the store rests on the premise). The four foundation
postulates are out of scope. The chosen targets, with future cones on 4 December 2026:
sheaf.tameness 324; standard-model.slot-module-hypothesis 284 (its fermionic-slots clause, op.hypothesis-s);
singularity.p-univalence 190; synthesis.premise-boundary-state-regular-at-the-edge (H_E) 176;
singularity.q-joint-quasi-freeness-s-wave 143; synthesis.krein-form-premise-indefinite-inner-product-for-gauge-
fields 82. The two indifference premises (272, 183) and P1, P3 were judged unlikely to yield to standard
physics in one run and are out of scope unless a bridge appears.

## Clusters (A constructive, B cross-pollinating and adversarial, in each)

### S. Statistics: univalence and the fermionic slots
Targets: singularity.p-univalence ((P): physical states of the boundary modes are even under the grading);
the clause of standard-model.slot-module-hypothesis that the slots are fermionic (op.hypothesis-s, read it).
Route ideas: univalence superselection from the 2 pi rotor (a 2 pi rotation acts as the grading on fermionic
modes; states invariant under a 2 pi rotation, or physical observables commuting with it, give omega o alpha =
omega); the stored wedge-reflection result (synthesis.wedge-reflections-compose-to-the-two-pi-rotor-so-
geometric-modular-conjugations-give-interacting-spin-statistics) and the stored spin-statistics results;
locality (odd elements at spacelike separation anticommute) plus cluster decomposition forcing even states;
the slots' fermionic character from the spin of the twistor slot operators (half-integer boost weight).
Kill conditions: S1, (P) is needed for a state class where no 2 pi rotor or locality structure exists (the
boundary modes at one point of E, a finite system): then say what replaces it. S2, the slot statistics cannot
follow from spin because the slot operators carry no rotation weight in the store's construction.
SA: derive (P) (and its scope) as a theorem. SB: the fermionic slots, and attack SA.

### H. The boundary state: (H_E) for collapse holes, and (Q)
Targets: synthesis.premise-boundary-state-regular-at-the-edge (H_E), for holes formed by collapse, through the
field-level double limit recorded as an attack item in op.r-premises-external on 4 December (the Dirac field's
outgoing movers are coupled through the sphere term, so per-ray transport fails; what is needed is a
propagation estimate between ingoing sheets: mode towards the horizon, then late Killing time, error of
order e^{-kappa s}); and singularity.q-joint-quasi-freeness-s-wave ((Q): the joint state quasi-free with
marginals from (P), (R) and weights kappa(k + 1/2)).
Start from: synthesis.hadamard-state-gives-the-late-time-hawking-state-of-a-collapse-hole,
synthesis.scope-of-the-collapse-route-to-r-orientation-rigid-transport-and-coupled-channels, the stored
Hadamard scaling-limit theorem and propagation Facts, singularity.r-regularity-fixed-locus@5, the window
reading postulate, op.r-premises-external, op.helicity-per-boundary-mode, op.residue-killing-weights.
HA: the double limit for the Dirac field, scoped as needed (s-wave or each fixed channel; massless first).
Kill condition H1: backscatter off the potential leaves a late-time remainder that does not decay, at fixed
channel. HB: (Q). Note that (H_E) already contains quasi-freeness; decide what of (Q) is then a theorem
(joint state, the weights kappa(k + 1/2) as antiperiodic (Matsubara) frequencies of the KMS period, the
half-integer offset from the boost weight 1/2), what is a choice of discretisation, and attack HA. Kill
condition H2: the weights are a choice of window family, not a consequence (then say exactly which choice).

### T. Tameness
Target: sheaf.tameness (a tame corank-one degeneration: smooth closed degeneracy hypersurface, smooth radical
line bundle of corank one, first-order transversal degeneration). It is a definition-with-premise: find where
it is ASSUMED (the results that hold given it; cone future) versus where it is PROVED for a case (the stored
Schwarzschild boundary-tameness result). Goal: prove tameness for the physically relevant degenerations the
store uses (Schwarzschild done; Reissner-Nordstrom and the Cauchy horizon, Kasner and its weighted limits,
the Kerr ring, de Sitter's horizon if used), so each dependant holds given a theorem instead of the premise,
or find the cases where tameness fails (non-transversal or higher corank degeneration; the Kerr ring is a
codimension-two locus) and say which dependants are then unsupported. Read op.generic-weighted-limit,
op.kerr-ring, op.cauchy-horizon-transport, op.eigenbundle-class-of-degenerations, op.wall-class-invariant.
TA: the case-by-case proofs and a table of dependants by case. TB: the failures and counter-models, and
attack TA. Kill condition T1: a dependant is used on a degeneration that is provably not tame.

### K. The Krein form of the gauge fields
Target: synthesis.krein-form-premise-indefinite-inner-product-for-gauge-fields ((KF): Gupta-Bleuler indefinite
form, nilpotent self-adjoint BRST charge, positive ghost-number-zero cohomology by the quartet mechanism).
Route ideas: Strocchi's theorem (a local covariant vector potential satisfying Gauss's law cannot live on a
positive-definite space; from memory: read the store first and import only as a Fact with provenance,
decision for Leon); construct the Krein form and the BRST charge for the free abelian field in the series'
geometric algebra and prove nilpotency and positivity of the cohomology (Kugo-Ojima quartet) exactly, then
the free non-abelian case at the level the store needs; split (KF) into a proved part and an irreducible
choice. Read op.qft-non-abelian-gauge-fields, op.qft-loops-and-renormalisation, op.curvature-coupling-across-
subjects, and the photon Fock-space results (field-theory.fock-space-maxwell-modes).
KA: constructive. KB: adversarial (what of (KF) is a gauge choice; whether positivity of the cohomology holds
for the non-abelian free field at the order used; ghosts' statistics). Kill condition K1: positivity of the
physical subspace fails, or needs an input the store does not have.

## Bridge-hunter
Started midway, as before; links between clusters (S and H share (P); S and K share spin-statistics and
ghost statistics; T and H share the edge and the collar).

## How results are filed in this run
The run lands as one pull request (or a bundle if push is refused), so you write directly into the store,
but only inside new folders you own: `store/claims/<your-new-id>/` with `entity.md`, `proof-main.tex`,
`check.py`. At most two entities per attacker; prefer one strong one. Copy the structure of
`store/claims/synthesis.second-order-stress-of-the-first-order-gravitational-field/` exactly (front matter,
four levels, extraction note listing decisions for the maintainer). `extraction.open_problem:` the op id your cluster names (omit if none). `proposed_by: {kind: ai,
session: 2026-12-04-top-problems}`, `ai_involved: 'yes'`, credit `Leon Butler` (direction) and `Claude Fable
5.2` (proposal, proof and drafting), source `run 2026-12-04-top-problems`. Pin premises as `id@version` under
`derivations[].uses` and call `premise("id")` inside each check function for each premise it relies on.
Status `proved` only with a complete proof; otherwise `conjectured`, every clause labelled proved /
computed / argued. Do NOT add `assumes` edges: a postulate the result needs is named as a hypothesis in
the statement and listed as a decision for Leon.

You must not: edit any other store file (exception: APPEND a reference entry to `store/references.yaml`
with `cat >>` after checking the key does not exist); edit `store/open_problems.yaml` (write the proposed
record text in your findings file); create postulate or imported entities or `assumes` edges (list them as
decisions for Leon); change the status of any existing entity; run git commit, push, checkout,
stash or reset; run the full-store `python -m tp check`; spawn agents; kill processes; touch anything
outside LAB except /home/claude/scratch/<your-name>/.

Scratch scripts: `colony/runs/2026-12-04-top-problems/work/<your-name>/`.
Findings: `colony/runs/2026-12-04-top-problems/findings/attack-<your-name>.md`, written early (routes, choice,
kill conditions BEFORE computing) and kept current; it ends with "Unexpected links", "Proposed text for
the open-problem record", "What would make the target premise a theorem (the maintainer's change, exactly)" and
"Decisions for Leon".

## Gates on your own entity
Eight attackers share 2 CPUs. Wrap every gate as `flock /tmp/gate-<0|1>.lock <command>` (every A attacker
uses lock 0, every B attacker lock 1) and keep heavy scratch computations short or niced (`nice -n 10`).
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
Candour over enthusiasm. A fired kill condition, a counter-model or a proof that the target cannot be reached
from the stated premises is a result and is filed as one. Flag every piece of literature cited from
memory. If nothing reaches the standard of a stored result, file nothing and say so in the findings file:
a clear account of why a route fails is worth more than a weak entity.
