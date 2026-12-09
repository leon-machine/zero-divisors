# Run 2026-12-09-three-gaps: what is specific to this run

LAB = /home/claude/zero-divisors (branch run/2026-12-09-three-gaps, off main after pull request #81 (run 2026-12-09-promising, merged)).
Session name: 2026-12-09-three-gaps. Credit model: Claude Fable 5.2 (if Fable 5.2 hits its usage limit and a
draft is continued on another model, credit both). Read colony/BRIEF.md and colony/POLICIES.md first. This file
overrides them where they differ.

## Request
Leon, 9 December 2026, after asking which of three gaps the graph resolves (Einstein's equations with matter from
the field theory; the Standard Model's dynamics; the Born rule and measurement): "ok do those", meaning the three
next steps named in reply:
(E) the electroweak one-loop identity with the two doublets, and quantising the Higgs (rung field) sector;
(G) derive that the pair (h-bar, Omega) is the only gravitational variable (op.einstein-from-the-field-theory);
(S) derive or refute sharpness on an atom for physical states (the Born-rule part of op.positivity-of-values).
Read the latest reports first: COLONY_REPORT_2026-12-09-promising.md (this morning; its gauge-field entities are
your starting point for E), COLONY_REPORT_2026-11-30-einstein-routes.md and COLONY_REPORT_2026-11-30-three-biggest.md
(for G), COLONY_REPORT_2026-12-04-top-problems.md ((P) proved for stationary and late-time states, for S).
Do not redo settled work: the open-problem records (`known`, `attack`) say what is settled.
Any sound route is wanted: a premise or open step turned into a theorem by standard physics is a result, labelled
transport-absent. A fired kill condition, a counter-model or a proof that the target cannot be reached from the
stated premises is a result too, and here an independence proof is as valuable as a derivation.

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

## Targets (A constructive, B cross-pollinating and adversarial, in each cluster)

### E. Electroweak dynamics and the Higgs sector (op.qft-non-abelian-gauge-fields, op.qft-bosons-and-the-rung-field)
Latest: synthesis.one-loop-gauge-field-self-energy-at-gauge-parameter-one-ghost-loop-and-slavnov-taylor-logarithms
(ghost loop restores transversality, Slavnov-Taylor relation of logarithms; vector-coupled Dirac, unbroken
directions, hypotheses (R), (Sh)); synthesis.chiral-couplings-at-first-order-goldstone-couplings-from-the-masses-and-
vector-like-massless-fields (a Dirac mass forces three massive vectors with Goldstone couplings; chiral loop defect
-8 a^2 m^2); (KF) v6 leaves weak/hypercharge with the doublets beyond first order. The rung field is quantised only as
a free linear field on two doublets (synthesis.linear-rung-field-has-a-neutral-normal-pair-in-the-scalon-sum); its
D-term action and tree masses are stored (synthesis.rung-field-d-term-action-and-tree-masses-on-the-lift-locus); the
working branch is the level branch.
EA: the broken-phase one-loop identity: with the stored two doublets and their D-term potential, derive the
Goldstone-form Slavnov-Taylor (or Ward) identity for the massive vector self-energy at one loop in a covariant
(R_xi at xi = 1, 't Hooft-Feynman) gauge: the longitudinal part of the W/Z self-energy against the
Goldstone-vector mixing and the Goldstone self-energy, exactly, with the chiral fermion loops included (the
-8 a^2 m^2 defect must be cancelled by the Goldstone/scalar loops). Exact rational coefficients. Kill condition E1:
the identity needs a scalar-sector coupling (a Yukawa pattern, a potential term) that the stored rung field does not
fix; then name it exactly.
EB: the Higgs sector as a quantum field: (1) quantise the stored rung field with its D-term interactions at one loop
(the effective potential or the one-loop scalar self-energies on the level branch), deciding what the store fixes and
what is free; (2) the Yukawa pattern of the two doublets is not fixed in the stored scalar entity (this morning's
finding: mass forms need both hypercharge signs): decide whether the stored structures fix it or show it free by an
exact model; (3) attack EA. Kill condition E2: on the stored content the one-loop scalar sector needs a counterterm
outside the stored D-term form (then the D-term action is not closed under renormalisation: file that).

### G. The pair as the only gravitational variable (op.einstein-from-the-field-theory)
Latest: the one clause found under all three routes of 30 November: derive that the pair (h-bar, Omega) is the only
gravitational variable, equivalently that conserved sources exchange no state at null momentum besides the two free
directions of Premise (TT) (synthesis.premise-canonical-pair-on-the-two-null-directions), or fix the frame by a
premise on the source. Read the record's attack items and these entities: synthesis.source-of-the-gravitational-field-
what-the-helicity-two-mode-fixes-and-four-models (four independence models: scalar admixture, unequal couplings, a
massive fourth-order mode, a conserved self-source quadratic in curvature), synthesis.closure-of-the-first-order-
gravitational-constraints-with-matter-at-second-order, the 30 November route entities (grep "path-independence",
"bound-on-derivatives", "frozen-point"), and the GTG gauge-field definition of h-bar and Omega.
GA: derive the clause from a stated principle of the series (the GTG gauge principle: h-bar and Omega as the only
gauge fields of displacement and rotation; the frozen point; the tower's structure), showing that each of the four
models violates it, or find the weakest principle that does. Kill condition G1: every candidate principle is
equivalent to the clause restated (then say so exactly).
GB: adversarial: build an exact model inside the series' objects (a further field of the tower or the tractor
algebra, a conformal-scale mode, a second connection) that is consistent with every stored premise and adds a
gravitational variable, which would prove the clause independent; or show the series' objects admit none. Kill
condition G2: a counter-model needs an object not among the series' objects (say which).

### S. Sharpness on an atom for physical states (op.positivity-of-values, Born part; op.outcome-selector-premises)
Latest: synthesis.born-weights-under-positivity-a-state-sharp-on-an-atom-is-its-trace-functional (under (P) a state
sharp on an atom gives squared-norm weights; physical states are not shown to be sharp);
one-relation.measure-indifference-borns-rule-located; (P) proved for stationary and late-time states
(singularity.p-univalence v3, synthesis.univalence-of-killing-stationary-states-of-the-generator-modes); the record
chain (one-relation.record-chain-votes-measurement-without-collapse) gives measurement without collapse.
SA: decide sharpness for the states the store treats as physical: (1) for a record (a recorded sector of the chain),
is the conditional state on the record's atom sharp, so that the Born weights apply to outcomes conditional on
records; (2) for mixed physical states (the KMS states of the stationary route are mixed), restate the Born account
as the convex decomposition into sharp states (or show the weights of a mixed state are not squared norms of any
sharp decomposition in general), exactly in Cl_k(p,q). Kill condition S1: sharpness needs a premise not stored (a
purification, a choice of atom, a collapse); name it.
SB: adversarial: (1) attack SA with counter-models (a physical state under (P), stationary or late-time, with no
sharp decomposition adapted to the records; an atom-dependence of the weights); (2) decide whether the record
chain's recording limit forces the conditional states to be sharp, or whether sharpness is independent of every
stored premise (an exact model in a small Clifford algebra). Kill condition S2: sharpness on an atom is equivalent
to a premise already named (non-contextuality, (RP), (CP)); then say which and file the equivalence.

## Bridge-hunter
Midway, as in BRIEF.md. Leads worth testing: the Goldstone and scalar sector (E) against the scalar admixture model
of the gravitational source (G); the record-chain atoms (S) against the window reading of the atom's ladders.

## How results are filed in this run
The run lands as one pull request, so you write directly into the store, but only inside new folders you own:
`store/claims/<your-new-id>/` with `entity.md`, `proof-main.tex`, `check.py`. At most two derived entities per
attacker, plus the imported Facts allowed above; prefer one strong derived entity. Copy the structure of a recent
AI-contributed entity exactly (for example store/claims/synthesis.second-order-stress-of-the-first-order-
gravitational-field/ or an entity of pull request #77). `extraction.open_problem:` your cluster's op id.
`proposed_by: {kind: ai, session: 2026-12-09-three-gaps}`, `ai_involved: 'yes'`, credit `Leon Butler`
(direction) and `Claude Fable 5.2` (proposal, proof and drafting), source `run 2026-12-09-three-gaps`. Pin
premises as `id@version` under `derivations[].uses` and call `premise("id")` inside each check function for each
premise it relies on. Status `proved` only with a complete proof; otherwise `conjectured`, every clause labelled
proved / computed / argued. Do NOT add `assumes` edges: a postulate the result needs is named as a hypothesis in
the statement and listed as a decision for Leon.

You must not: edit any other store file (exception: APPEND a reference entry to `store/references.yaml` with
`cat >>` after checking the key does not exist); edit `store/open_problems.yaml` (write the proposed record text
in your findings file); create postulate entities or `assumes` edges; change the status of any existing entity;
run git commit, push, checkout, stash or reset; run the full-store `python -m tp check`; spawn agents; kill
processes; touch anything outside LAB except /home/claude/scratch/<your-name>/.

Scratch scripts: colony/runs/2026-12-09-three-gaps/work/<your-name>/.
Findings: colony/runs/2026-12-09-three-gaps/findings/attack-<your-name>.md, written early (routes, choice, kill
conditions BEFORE computing) and kept current; it ends with "Unexpected links", "Proposed text for the
open-problem record", "What the maintainer would change, exactly" and "Decisions for Leon".

## Gates on your own entity
Six attackers share 2 CPUs. Wrap every gate as `flock /tmp/gate-<0|1>.lock <command>` (every A attacker uses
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
