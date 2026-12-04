# Run 2026-12-04-known-solutions: what is specific to this run

LAB = /home/claude/phys-graph (branch run/2026-12-04-known-solutions, stacked on run/2026-12-04-top-problems at
a829d50, PR #76 not yet merged). Session name: 2026-12-04-known-solutions. Credit model: Claude Opus 5.5 (the run started on Claude Fable 5.2,
which hit its usage limit after about twenty minutes; where a Fable 5.2 draft is continued, credit both).
Read colony/BRIEF.md first. This file overrides it where they differ.

## Request
Leon, 4 December 2026, after being told which open problems are solved in standard physics and open only in
the programme's own terms: "I want you to focus on the first group - as there are existing solutions. Look
at these and try to solve them."

So: for each target, bring the existing standard solution into the graph and make the open record's
remaining residue a theorem, given imported Facts that carry the standard results with verified provenance.
Results will be transport-absent and say so. Where the standard solution does not reach the store's exact
statement (a different object, a different scope), say precisely what is reached and what is left.

## Imports (the rule that differs from earlier runs)
You MAY create imported entities (status `imported`, `imported_from` with author, year, title, journal or
arXiv id, and the theorem or section number) for standard results you need, under these conditions:
- You looked the source up in this session (WebSearch / WebFetch: arXiv abstract or the publisher page,
  enough to confirm the statement and the theorem number). Record in the entity's extraction note the URL
  you read and what you confirmed. A result you could not confirm is cited from memory as prior art only,
  never imported, and listed as a decision.
- The statement is stated in the source's own scope and hypotheses, then restated in geometric algebra per
  the unit principle (U4 of store/conventions.md), with `extraction.source_formal` holding the source form.
- Search the store first (search_claims, find_text, grep store/) so you do not duplicate an existing Fact;
  pin the existing one if it says what you need.
- At most three imported entities per attacker. Each is listed in "Decisions for Leon" (he accepts imports).
- No checks are required on imported entities (evidence none, as for existing Facts); derived entities that
  use them pin them and call premise() for them.

## Targets (five clusters; A constructive, B cross-pollinating and adversarial, in each)

### H. The horizon state from the Hadamard condition (op.r-premises-external, op.null-positivity-curved-horizons)
Standard solution: physical states are Hadamard (the accepted criterion of QFT on a gravitational
background); Kay and Wald (1991) give uniqueness and KMS at kappa/2pi for a stationary quasi-free Hadamard
state at a bifurcate Killing horizon (an imported Fact already exists:
synthesis.imported-kay-wald-uniqueness-and-no-go); Fredenhagen and Haag (1990) derive the late-time Hawking
state for collapse from the Hadamard condition; Haefner (2009, Dirac field on a collapsing Kerr-Newman
background, from memory: verify) proves the Hawking effect for the Dirac field rigorously. Store state on
this: (H_E) synthesis.premise-boundary-state-regular-at-the-edge v2 is a postulate; the Hadamard deposit
premise synthesis.hadamard-deposit-premise (HD) is a postulate; HA's collapse entity
synthesis.collapse-hole-dirac-modes-near-the-horizon-are-carried-between-ingoing-sheets proves the double
limit per channel given (Had), (G), (S), (A).
HA: make (H_E) a theorem given (HD) (or the Hadamard condition as a named hypothesis), stationarity for the
eternal hole, and the collapse route for collapse holes; discharge (G) (gauge covariance of the stored
scaling-limit theorem) as a stored result, by proof; import what is needed. HB: the uniform-in-channel bound
for collapse holes (import the rigorous Dirac result if verified and say what it reaches), whether (S), (A)
can be discharged for a named collapse field, and attack HA. Kill condition H1: the standard results need a
hypothesis (for example a global Kruskal extension, or smoothness the store's fields lack) that the store
cannot supply; then the residue is that hypothesis, stated exactly.

### W. The weights and the count (op.residue-killing-weights, op.counted-mode-energy)
Standard solution: KMS antiperiodicity in imaginary time gives the fermionic Matsubara frequencies
(2pi/beta)(k + 1/2); the Bekenstein-Hawking entropy A/4 follows from the Euclidean action (Gibbons-Hawking
1977) or from Wald's Noether charge (an imported Fact exists: synthesis.imported-wald-noether-charge-entropy).
Store state: (Q) singularity.q-joint-quasi-freeness-s-wave v4 keeps only the weight clause (the array's
phase flow at Killing time 2pi/kappa acts as the grading); synthesis.split-of-q-under-the-edge-premise-and-the-
window-reading proved the weights are not forced by (H_E) and that real weights kappa(k+1/2) give the filled
sea. WA: find the standard statement that does yield the weights (the Euclidean mode decomposition of the KMS
state; the imaginary-time Green function) and prove, in the store's terms, exactly which object carries the
weights kappa(k + 1/2) as a theorem, so that the weight clause becomes a definition or a theorem about that
object; and whether the counted quarter (op.residue-killing-weights, "one counted unit is two arrays") then
follows from the standard Wald or Euclidean entropy. WB: attack WA, and test whether the store's counting
dependants can be repointed to the standard A/4 derivation without loss. Kill condition W1: the standard
object carrying the weights is not the one the dependants use (then say which they use).

### J. Helicity counting and J3 (op.helicity-per-boundary-mode)
Standard solution: near-horizon partial-wave reduction to two-dimensional chiral fields (spin-weighted
spherical harmonics, the s-wave and every (l, m) channel), and abelian bosonisation: a chiral Dirac field in
two dimensions has a U(1) current algebra whose current is a chiral boson (Sugawara, Kac-Moody; Coleman,
Mandelstam; Haag-Kastler-style rigorous forms exist). Store state: hawking.joint-j3-s-wave-reduction (J3) is
a postulate; the remaining parts per its record are the current-boson identification, the partial-wave lift
and harmonic-analysis facts cited from memory. JA: prove the current-boson identification for the stored
chiral CAR field per light ray (in exact form where possible: the commutator of currents, the Schwinger term
with its coefficient, the vacuum state of the current), and the partial-wave lift; import the harmonic-
analysis facts with verified provenance. JB: attack JA, and check the spin-2 and even-parity channels the
record mentions. Kill condition J1: the identification needs a state or normal-ordering choice the store does
not fix.

### K. Gauge fields beyond the free theory (op.qft-non-abelian-gauge-fields, op.qft-loops-and-renormalisation)
Standard solution: BRST quantisation; causal perturbation theory constructs the interacting theory order by
order with a nilpotent BRST charge and physical positivity (Duetsch, Fredenhagen 1999 and related; Hollands
2008 for curved backgrounds; Kugo-Ojima); Ward-Takahashi identities make the covariant photon propagator in
loops equivalent to a transverse one on gauge-invariant quantities. Store state: (KF) v4 keeps (K3) and the
existence of the interacting charge with covariant propagators in loops; KB's entity needs a hypothesis (T)
(tree rules of scalar matter, not stored); the abelian loop results use only the covariant propagator on
internal lines. KA: (1) prove the abelian Ward identity that the stored one-loop electrodynamics results need,
so the covariant-propagator clause is a theorem for them; (2) derive the tree rules (T) from the stored
couplings; (3) import the existence of the interacting BRST charge in causal perturbation theory if verified.
KB: attack KA; decide what of (K3) is then left; check the non-abelian order the store uses. Kill condition
K1: the stored loop results use more than the Ward identity gives.

### C. Kerr, the Cauchy horizon and the weighted limits (op.kerr-ring, op.cauchy-horizon-transport,
op.generic-weighted-limit)
Standard solution: the Kerr and Reissner-Nordstrom geometries, their maximal extensions and the ring are
classical (Carter, Boyer-Lindquist; Hawking-Ellis); Cauchy-horizon behaviour has rigorous results (Dafermos
and Luk: C^0 stability of the Kerr Cauchy horizon; mass inflation; Christodoulou); BKL and the Kasner map
for generic singularities. These answer different questions from the records, which ask how the series'
completion behaves there. CA: for each record, state exactly which part is a question about standard
geometry (and answer it by importing the verified standard result) and which is a question about the series'
construction (and resolve it given the import where possible). CB: attack CA; in particular whether the
records' claims about the Cauchy horizon survive the rigorous instability results. Kill condition C1: a stored
result about the Cauchy horizon assumes a regularity the rigorous results refute.

## Bridge-hunter
Midway, as before.

## How results are filed in this run
The run lands as one pull request (or a bundle if push is refused), so you write directly into the store,
but only inside new folders you own: `store/claims/<your-new-id>/` with `entity.md`, `proof-main.tex`,
`check.py`. At most two derived entities per attacker, plus the imported Facts they need (see "Imports" below); prefer one strong derived entity. Copy the structure of
`store/claims/synthesis.second-order-stress-of-the-first-order-gravitational-field/` exactly (front matter,
four levels, extraction note listing decisions for the maintainer). `extraction.open_problem:` the op id your cluster names (omit if none). `proposed_by: {kind: ai,
session: 2026-12-04-known-solutions}`, `ai_involved: 'yes'`, credit `Leon Butler` (direction) and `Claude Fable
5.2` (proposal, proof and drafting), source `run 2026-12-04-known-solutions`. Pin premises as `id@version` under
`derivations[].uses` and call `premise("id")` inside each check function for each premise it relies on.
Status `proved` only with a complete proof; otherwise `conjectured`, every clause labelled proved /
computed / argued. Do NOT add `assumes` edges: a postulate the result needs is named as a hypothesis in
the statement and listed as a decision for Leon.

You must not: edit any other store file (exception: APPEND a reference entry to `store/references.yaml`
with `cat >>` after checking the key does not exist); edit `store/open_problems.yaml` (write the proposed
record text in your findings file); create postulate entities or `assumes` edges, or imported entities other than as "Imports" allows (list them as
decisions for Leon); change the status of any existing entity; run git commit, push, checkout,
stash or reset; run the full-store `python -m tp check`; spawn agents; kill processes; touch anything
outside LAB except /home/claude/scratch/<your-name>/.

Scratch scripts: `colony/runs/2026-12-04-known-solutions/work/<your-name>/`.
Findings: `colony/runs/2026-12-04-known-solutions/findings/attack-<your-name>.md`, written early (routes, choice,
kill conditions BEFORE computing) and kept current; it ends with "Unexpected links", "Proposed text for
the open-problem record", "What would make the target premise a theorem (the maintainer's change, exactly)" and
"Decisions for Leon".

## Gates on your own entity
Ten attackers share 2 CPUs. Wrap every gate as `flock /tmp/gate-<0|1>.lock <command>` (every A attacker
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
