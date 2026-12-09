# Run 2026-12-09-promising: what is specific to this run

LAB = /home/claude/zero-divisors (branch run/2026-12-09-promising, off main at 704e0e2, after pull request #80).
Session name: 2026-12-09-promising. Credit model: Claude Fable 5.2 (if Fable 5.2 hits its usage limit and a
draft is continued on another model, credit both). Read colony/BRIEF.md and colony/POLICIES.md first. This file
overrides them where they differ.

## Request
Leon, 9 December 2026: "Take the open problems in the physics graph - spin up fable 5.2 agents to tackle the
most promising open problems - pay attention to the latest results."

The orchestrator chose four clusters where the runs of 3 to 5 December left a concrete, tractable residue.
Read the latest reports before you start: COLONY_REPORT_2026-12-04-top-problems.md,
COLONY_REPORT_2026-12-04-known-solutions.md (both in LAB), and the body of pull request #80 summarised in
`git log -1` (rung quartics, de Sitter tube point for every Lambda, switch-tower numbers, (F4) notes).
Do not redo settled work: the open-problem records (`known`, `attack`) say what is settled.

Any sound route is wanted (Leon, 3-4 December): a premise or open step turned into a theorem by standard
physics is a result, labelled transport-absent. A fired kill condition, a counter-model or a proof that the
target cannot be reached from the stated premises is a result too.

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

### H. The horizon state (op.r-premises-external, op.null-positivity-curved-horizons, op.positivity-of-values)
Latest: (H_E) synthesis.premise-boundary-state-regular-at-the-edge v3 is now the Hadamard conditions: (Had-K)
with (Stat) for the eternal hole, (Had) before collapse for a collapse hole. Kay-Wald is imported
(synthesis.imported-kay-wald-uniqueness-and-no-go); Gerard-Stoskopf (Dirac Hadamard states exist on globally
hyperbolic fields) is imported. The records say what remains: for the eternal hole, the existence of a
stationary Hadamard Dirac state across the bifurcation sphere (clause (v) of
synthesis.h-e-on-the-eternal-hole-from-the-hadamard-condition-in-a-kruskal-gauge may be vacuous without it); a
bound uniform in the channel; fields other than Dirac. (P) is proved for stationary and late-time states
(singularity.p-univalence v3, synthesis.univalence-of-killing-stationary-states-of-the-generator-modes); a
scoped premise synthesis.premise-univalence-outside-the-edge-premise carries it for de Sitter and pre-ascent
cases.
HA: settle the existence question for the eternal hole: a Killing-stationary quasi-free Hadamard state of the
free Dirac field on the extended Schwarzschild field (the Hartle-Hawking-Israel state), by construction (Wick
rotation of the Kruskal gauge, Euclidean Dirac Green function on the cigar, restriction; or the Gerard-type
construction) or by a verified import; and say exactly what clause (v) and (H_E)'s eternal branch become. If
the literature reaches only scalar fields, say so and decide what of the scalar construction transfers to the
Dirac field in GA. Kill condition H1: existence for the Dirac field needs a hypothesis the store cannot supply
(analyticity of the field beyond what is stored, a wedge reflection the Dirac field lacks, an index or zero-mode
obstruction); then the residue is that hypothesis, stated exactly.
HB: (1) the de Sitter scope of (P): run the stationary route of singularity.p-univalence v3 on the static
patch of the de Sitter field with the Bunch-Davies (Euclidean) state, which is Hadamard and KMS for the static
patch flow at kappa/2pi; if it goes through, the scoped premise shrinks to the pre-ascent cases (state exactly
what is left). (2) Attack HA: does Kay-Wald uniqueness, as imported, cover the Dirac field (check the stored
Fact's scope); is the Hartle-Hawking-Israel state for spin one-half known to be Hadamard; is the store's (Stat)
the same stationarity. Kill condition H2: the de Sitter static patch needs a datum (a choice of observer, the
tube-point scale rho, a pre-ascent state) that the stored premises leave free.

### K. Gauge fields beyond the free theory (op.qft-non-abelian-gauge-fields, op.qft-loops-and-renormalisation)
Latest: (KF) synthesis.krein-form-premise-indefinite-inner-product-for-gauge-fields v5 premises only the
existence of the interacting BRST charge with covariant gauge lines inside loops for the series' matter content
(chiral couplings, two doublets, gauge fields with matter on gravitational backgrounds, the adiabatic limit).
(K3) is retired: one-loop self-energy and vertex by zero-momentum subtraction need no regulator field (abelian).
Yang-Mills with Dirac fermions is derived at first order and at second order on tree level; Hurth 1995 is
imported for the rest. The abelian Ward argument does not extend: contracting the cubic vertex leaves
(p.b)(p.c) - (q.b)(q.c) (computed, not stored).
KA: the one-loop non-abelian step. (1) The gluon self-energy at one loop (gluon, ghost and Dirac loops) is
transverse in the covariant gauge at gauge parameter one, with the ghost loop exactly what restores it; exact
rational coefficients (the C_A and T_F parts), in GA with the store's gauge algebra and structure constants.
(2) The one-loop Slavnov-Taylor identity that replaces the abelian Ward argument for the stored non-abelian
one-loop results (decide which stored results need which identity). (3) If time allows, the first coefficient
of the running for the stored gauge factors from (1), against what the store already records (check first).
Kill condition K1: transversality or the identity needs a ghost state or a gauge-fixing datum the store does not
carry; then that datum is the residue.
KB: the obstructions. (1) The gauge anomaly of the series' stored matter content (per generation sixteen
components, chiral couplings, the hypercharges as stored; the two doublets of the working branch): compute
every triangle coefficient exactly (SU(3)^3, SU(3)^2 U(1), SU(2)^2 U(1), U(1)^3, gravitational U(1)) and the
global SU(2) count, from the stored charges, not from memory, so that the standard obstruction to the
interacting BRST charge at one loop is decided for this content. (2) Attack KA. (3) Decide what of the (KF) v5
clause "for the series' matter content" is then left (chiral couplings, scalars, the adiabatic limit), and
whether any imported Fact already reaches it. Kill condition K2: the stored charges are not anomaly free (a
first-class result: file it).

### W. Walls (op.charged-centre, op.wall-class-invariant)
Latest: op.charged-centre was added on 4 December and has had no attack: at a charged centre the unweighted
Killing-time entry is of order two in r, first order counted in the dying entry with type (0,3)|(0,4), no
Painleve-Gullstrand gauge, exceptional weights (-1/2, 1/2, 1/2) off the Kasner variety
(synthesis.order-of-the-central-wall-in-the-killing-profile-charge-makes-it-second-order). sheaf.tameness is a
definition since 4 December (version 2) and fixes the counting convention. On op.wall-class-invariant the
definite side of the quarter-turn lens walls is decided from the Stolz import (n+2, n+3 or n+4 by n mod 8; the
value 6 on L^7(4) is flagged because it lies where the paper's bounds differ by its review); the indefinite
windows on L^5(4) and L^7(4) stay 4 <= k <= 5 and 4 <= k <= 6; the integral datum is unnamed.
WA: op.charged-centre, both attack items: the weighted limit of the rotation-gauge field Omega at a charged
centre and its residue relations with the Maxwell stress as source (the analogue of sum p = sum p^2 = 1); and
whether the wall of type (0,3)|(0,4) has a completion with the stated far side, in the module where the centre
is first order (or a proof that no selection principle of the series reaches it, which also meets the success
clause). Kill condition W1: the completion needs a counting function outside sheaf.tameness v2's scope.
WB: op.wall-class-invariant: (1) the indefinite windows: decide k on the indefinite side of L^5(4) (4 or 5)
by an explicit map or an obstruction computed exactly; then L^7(4) if possible; (2) check the flagged value 6 on
L^7(4) independently (adversarial: an explicit map with fewer components would refute it); (3) attack WA.
Kill condition W2: the indefinite side needs a cohomology operation the store neither stores nor can import with
a verified source.

### U. The unit audit (op.massive-dirac-unit-audit)
Latest: for the massive Dirac field in the even form, D psi I sigma_3 = m psi e_0, the unit is right
multiplication by I sigma_3; I_4 maps mass m to -m and serves only at m = 0 (store/conventions.md, "Where the
unit stands"). The record lists named candidates and 128 claims from a widened grep, unsorted.
UA: rebuild the candidate list by the record's grep ($e^{I_4\theta}$, span{1, I_4}, "gauge-invariant
quasi-free", I_4 near "mass" / "massive" / "Dirac") and sort the first half (ids in alphabetical order, first
half) into: (a) I_4 acts on the massive field's values (as a phase, the complex structure of the one-particle
space, or in the definition of gauge invariance) with m > 0: needs restatement; (b) I_4 only on numbers of
kernels, mass matrices, slot modules, regularising shifts, or at m = 0: no change; (c) unclear. For each (a)
draft the restatement (right I sigma_3, or a restriction to m = 0) with a note saying which, and decide whether
the stored conclusion survives; and file the relation of attack item 2 (on the range of the null projector the
two units agree on one half and are opposite on the other) as a stored result if any restatement needs it.
UB: the second half of the list, sorted the same way; plus the adversarial job across the whole list: hunt a
stored conclusion that FAILS with the right unit (that would be a stored counter-example and meets the success
clause in the other form). Start with the named high-risk ones (masses and mixing, the matter flag, the descent
spectrum).
Kill condition U1: a restatement changes a stored number or verdict; then file the corrected result and flag it.
How U files: corrected existing entities are NOT edited in the store by attackers. Draft each corrected entity in
full (every stored file kept; version + 1; credit and amendments entries as in BRIEF.md) under
colony/runs/2026-12-09-promising/work/<your-name>/patches/<id>/, with a working check.py run by runcheck.py
against a scratch copy if the check changes. The maintainer applies accepted patches. A new entity (the
null-projector relation, a counter-example) is filed in the store as below. The sorted table goes in your
findings file, one row per claim: id, kind (a/b/c), where I_4 acts (file and line), verdict, patch path.

## Bridge-hunter
Midway, as in BRIEF.md. Leads likely worth testing: the unit audit against the horizon-state results (the
Dirac Hadamard state's one-particle complex structure is a massive-field unit question when m > 0); the anomaly
coefficients against op.order-four-anomaly-and-sixteen; the charged centre against the Cauchy-horizon results
(Reissner-Nordstrom).

## How results are filed in this run
The run lands as one pull request, so you write directly into the store, but only inside new folders you own:
`store/claims/<your-new-id>/` with `entity.md`, `proof-main.tex`, `check.py`. At most two derived entities per
attacker, plus the imported Facts allowed above; prefer one strong derived entity. Copy the structure of a recent
AI-contributed entity exactly (for example store/claims/synthesis.second-order-stress-of-the-first-order-
gravitational-field/ or an entity of pull request #77). `extraction.open_problem:` your cluster's op id.
`proposed_by: {kind: ai, session: 2026-12-09-promising}`, `ai_involved: 'yes'`, credit `Leon Butler`
(direction) and `Claude Fable 5.2` (proposal, proof and drafting), source `run 2026-12-09-promising`. Pin
premises as `id@version` under `derivations[].uses` and call `premise("id")` inside each check function for each
premise it relies on. Status `proved` only with a complete proof; otherwise `conjectured`, every clause labelled
proved / computed / argued. Do NOT add `assumes` edges: a postulate the result needs is named as a hypothesis in
the statement and listed as a decision for Leon.

You must not: edit any other store file (exception: APPEND a reference entry to `store/references.yaml` with
`cat >>` after checking the key does not exist); edit `store/open_problems.yaml` (write the proposed record text
in your findings file); create postulate entities or `assumes` edges; change the status of any existing entity;
run git commit, push, checkout, stash or reset; run the full-store `python -m tp check`; spawn agents; kill
processes; touch anything outside LAB except /home/claude/scratch/<your-name>/.

Scratch scripts: colony/runs/2026-12-09-promising/work/<your-name>/.
Findings: colony/runs/2026-12-09-promising/findings/attack-<your-name>.md, written early (routes, choice, kill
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
