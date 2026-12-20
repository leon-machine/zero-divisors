# Run 2026-12-20-anomaly-stage: what is specific to this run

LAB = /home/claude/zero-divisors (branch run/2026-12-20-anomaly-stage, off main at 84b8ac1; pull requests up
to #91 are merged and in this branch). Session name: 2026-12-20-anomaly-stage. Credit model: Claude Fable 5.2.
Read colony/BRIEF.md and colony/POLICIES.md first. This file overrides them where they differ.

## Request
Leon, 20 December 2026: "Think about the primordial descent and whether you can make progress on this", then,
after the report below, "Run it": register the kill conditions and run the one route found, to a pull request.

The route. The open problem is op.descent-state-and-spectrum: the series has no mechanism for the measured
primordial spectrum. The stored result synthesis.trace-anomaly-leaves-no-exact-radiation-field-at-a-tame-wall
(hypotheses (A) and (E), neither a stored premise) gives the equation of the Robertson-Walker gauge field with
the whole expected stress of the stored content as source: density C/a^4 + 6 alpha H^4 + b(H R' - R^2/12 + H^2 R),
alpha = 127/(720 pi^2) from the stored Euler weight 1016, b the one coefficient the renormalisation leaves
free. That entity treats b = 0 (the bounded branch, ending at 0.86 reduced Planck masses) and the power-law
origins for b != 0, and records under "Not done": the solutions with a nonzero free coefficient b beyond their
power-law origins. The result of 30 November on the band data lists "a state of the conformal factor" as not
covered. The route: for one sign of b and |b| much larger than alpha, the same stored equation has a stage of
nearly constant H that ends by itself and joins the radiation field (the R-squared stage of Starobinsky 1980).
It would be the only stage in the store with an exit of de Sitter type before the descended phase and no added
field. One number, b, is then fixed by the measured amplitude, and the index, the tensor ratio and the running
follow. The run tests whether this is available to the series, at what price in stored premises, and whether
the series' own premises kill it.

This is standard physics, not a consequence of the transport principle. The run is not asked to dress it as
one. Its use to the store is the record of the open problem: either "one costed mechanism the stored content
admits, with its price", or "the stored premises exclude the one known mechanism that needs no added field".

## Pre-test (made in chat on 20 December before this registration, disclosed; floating point, by hand and one cell)
1. With A_s = 2.1e-9 and the slow-roll formulas of the literature quoted from memory (Delta^2 = N^2 M^2 /
   (24 pi^2 Mbar^2), n_s - 1 = -2/N, r = 12/N^2, running -2/N^2) and |b| = Mbar^2/M^2: for N = 50, 54, 60,
   |b| = 5.0e9, 5.9e9, 7.2e9 (|b|/alpha about 3e11), n_s = 0.9600, 0.9630, 0.9667, r = 0.0048, 0.0041, 0.0033.
2. Decay rate of the oscillating scalar curvature into a real scalar at xi = 0, Gamma = M^3/(192 pi Mbar^2) per
   scalar (Gorbunov and Panin, arXiv:1009.2448, Eq. (7), seen in a search excerpt only), with the stored eight
   real scalar components and g = 116: T = (90/(pi^2 g))^(1/4) sqrt(Gamma Mbar) between 6.0e9 and 7.9e9 GeV.
   The stored cap on the lower heavy neutrino scale is 7.3e8 GeV. So K2 below is expected to fire.
3. The de Sitter root of the stored equation at b = 0, C = 0 is H = 5.29 Mbar; on the stage with the fitted b the
   term in alpha is of relative size about 1e-12.
4. Read on the web on 20 December (search excerpts and abstracts only): the combination of Planck, ACT DR6 and
   DESI gives n_s = 0.9743 +- 0.0034 (arXiv:2511.06640, arXiv:2510.18656), Planck alone 0.9649 +- 0.0044 in the
   latter's quotation; published reheating temperatures of the R-squared model lie between 1e9 and 1e10 GeV
   (arXiv:2509.14306); the decay goes mainly to scalars that are not conformally coupled (arXiv:1902.05209);
   the conformal-phase reading of the conformal factor (Antoniadis, Mazur, Mottola, astro-ph/9611208, abstract)
   gives a spectral index greater than one.
These are a pre-test, not results. Nothing below may be reported as passed or fired on their strength alone.

## What the store already holds (lookups made before this registration; no computation)
Read these first; a result that only restates them is not a result.
- The problem: op.descent-state-and-spectrum in full (statement, known, attack items, the index ledger of
  10 November and its rule for a future match: "A future index match counts only with a second number, the
  amplitude or the running, obtained from the same structure with no further chosen number").
- The equation: synthesis.trace-anomaly-leaves-no-exact-radiation-field-at-a-tame-wall (v1; hypotheses (A),
  (E); clauses (iii) to (vi); the sign convention of the trace; Starobinsky's root cited from memory and not
  used), synthesis.imported-sakharov-induced-gravity-coefficients (Fact (d): the free coefficient),
  synthesis.imported-heat-kernel-coefficients-and-background-field-gauge,
  synthesis.imported-einstein-cartan-matter-coupling, synthesis.imported-renormalised-stress-tensor-of-hadamard-dirac-states,
  synthesis.radical-normal-tame-wall-is-a-regular-initial-surface-whose-smoothness-selects-no-state,
  synthesis.weight-zero-scalars-against-the-anomaly-weights-the-count-and-the-order-of-the-equation.
- The spectrum results: synthesis.red-tilt-criterion-on-power-law-stages-and-the-index-ledger-of-the-stored-sources,
  synthesis.descent-slice-constraints-and-the-three-readings-of-a-white-deposit (the slice datum; (UE), (LC),
  (FR), (FM)), synthesis.band-data-of-the-descent-two-models-against-the-postulates-and-later-sources-on-a-scope
  (the growing amplitude of the descent as the free datum; hypothesis (CS)),
  synthesis.finite-range-descent-deposit-cannot-seed-cmb, synthesis.frozen-point-geometry-reads-descent-as-vacuum,
  synthesis.frozen-phase-spectrum-not-red, synthesis.kasner-exit-needs-a-contracting-metric-stage-and-a-wall-matching,
  synthesis.local-conversion-cannot-redden-a-gaussian-spectator, synthesis.sudden-descent-feature-not-tilt,
  synthesis.adiabatic-deposit-modulation-is-a-time-shift, synthesis.holographic-thermal-fluctuations-fall-short-in-the-descent-window,
  synthesis.hadamard-condition-leaves-the-deposit-spectrum-free-on-bounded-bands.
- The premises a stage before the descent would meet: standard-model.dating-descent (a conjecture: the descent
  at the origin, "the descent event, not an inflationary epoch, would source the earliest correlations"),
  synthesis.pre-descent-contracting-kasner-stage-premise (P1) and
  synthesis.pre-descent-state-carried-into-descended-phase-premise (P2), synthesis.hadamard-deposit-premise (HD),
  synthesis.field-space-premise-parallel-frozen-point (FS: a parallel tractor I, Q(I) = Lambda/3 constant,
  "infinite stiffness"), dark-matter.p1-single-frozen-point, synthesis.c-loc-local-horizon-premise,
  synthesis.einstein-equations-from-c-loc-and-clausius, synthesis.inverse-problem-for-the-clausius-route,
  synthesis.rung-unit-second-free-number (N and v/H as initial data), the Henneaux-Teitelboim promotion.
- Reheating and Premise (R): neutrino.r-descent-reheats-below-lower-heavy (postulate; T_desc <= alpha, the lower
  heavy neutrino scale), synthesis.untuned-fit-caps-lightest-heavy-neutrino (the cap 7.3e8 GeV under (EW)),
  neutrino.leptogenesis-suppressed-alignment-reheating-premise-new, dark-matter.ceiling-valued-inherited-success
  (the ceiling 6e14 GeV, Hypothesis (U)), synthesis.seeding-remainder-excludes-perturbative-pati-salam, the
  curvature couplings: synthesis.tree-level-curvature-couplings-stay-blue-at-the-isotropic-kasner-point,
  synthesis.curvature-couplings-of-the-linear-rung-field-and-the-normal-pair-mixed-with-the-first-order-field,
  synthesis.no-single-curvature-coupling-serves-the-sakharov-zero-and-the-kasner-tilt (the stored reading of
  the rung doublets' curvature coupling is tree level, xi = 0), synthesis.rung-field-d-term-action-and-tree-masses-on-the-lift-locus.
- The towers: pred.no-dark-radiation (v6; Delta N_eff = 7.45 for a mirror as hot as this tower; its kill
  condition), synthesis.cold-mirror-needs-non-equilibrium-descent, dark-matter.mirror-tower-copy-one,
  dark-tower-matter.mirrors-temperature-p2, dark-matter.seeding-gravity-floor-dark-towers-temperature (the
  metric as the only channel between towers; the floor from gravitational pair production),
  dark-matter.coefficients-floors-they-give-what-gravity, dark-matter.radiation-audit-what-theorem-closes-what,
  dark-matter.open-channels-their-costs, synthesis.common-ceiling-coupling-premise,
  synthesis.gravitational-pair-production-from-the-operator-source-at-first-order.
- Data in the store: synthesis.imported-planck-2018-lcdm-parameters (v3: A_s = (2.100 +- 0.030)e-9 at
  0.05 per Mpc, n_s = 0.9649 +- 0.0042), synthesis.imported-planck-2018-isocurvature-and-isotropy-bounds.
- A search of the store on 20 December for "Starobinsky" and "scalaron" found three files: the trace-anomaly
  entity (twice) and synthesis.audited-scale-relations-under-the-rescaling-that-moves-n-at-fixed-g. Repeat the
  search under other words (curvature squared, quasi de Sitter, slow roll, e-folds, exit, reheating, decay of
  the curvature, oscillating scalar curvature) before any claim that something is new in the store.

## Prior art (say "prior art" and cite, never a premise; flag each "read" or "from memory")
Starobinsky 1980 (the de Sitter root and the stage); Mukhanov and Chibisov 1981 and Starobinsky 1983 (the
spectrum of the stage); Vilenkin 1985; Fischetti, Hartle, Hu 1979 and Anderson 1983 (solutions of the
anomaly-corrected equation); Zeldovich and Starobinsky 1977, Vilenkin 1985, Gorbunov and Panin 2010-2012
(decay of the oscillating curvature, reheating); Planck 2018 X (constraints on the model); the ACT DR6 papers of
2025 and the papers on the tension listed in the pre-test. All of it from memory or from excerpts so far. An
attacker may read a primary source on the web and then flags it "read", with what was read.

## The six clauses
(A) The stage. From the stored equation under (A) and (E), with b != 0: which sign of b makes the flat field
    stable against the scalar mode the term in b adds (state the linearised equation in the store's sign
    convention and compare with the two ranges of the stored clause (iv)); for that sign and |b| >> alpha,
    prove or refute that there are solutions with a stage of slowly decreasing H, give the stage in closed
    form to the order needed (H(t), the number of e-folds as a function of the starting H, the end of the
    stage, the oscillating phase after it and its mean expansion law), and say what the stage needs as initial
    data and where it comes from (the root H^2 = Mbar^2/(2 alpha) is at 5.3 Mbar: is it used, is anything above
    the stage needed, is the origin of the stage a stored wall, a power-law origin of clause (iv), or left
    open). Exact arithmetic on jets or series for every identity; closed-form asymptotics in the proof text.
(B) The spectrum. The scalar perturbation of the stage and its index, amplitude, tensor ratio and running as
    functions of b and of N, the number of e-folds between the exit of the pivot scale and the end. Derive in
    the store's own terms as much as is short (the stage in the stored form of the mode equation of the
    red-tilt criterion, or the reason it is not of that form; which stored slice reading (UE), (LC), (FR),
    (FM) the stage selects for the descent slice, if "descent" is read as the end of the stage). What is not
    derived is a named hypothesis (SR) with the literature result stated exactly and flagged read or from
    memory; nothing is imported. Then: the value of b fixed by the stored A_s, with its error.
(C) The end of the stage and Premise (R). The decay of the oscillating scalar curvature into the stored
    content: the eight real scalar components at the stored tree-level coupling xi = 0, and whatever else the
    stored content allows (masses, the anomaly, heavy neutrinos of mass below M/2 produced directly, the second
    doublet). The rate, derived or as a named hypothesis with its source; the temperature at which the
    radiation field begins, with the convention stated; N for the pivot from it; the comparison with Premise
    (R) and the stored cap; the consequences for the results that depend on (R) (its future cone) and for the
    stored reheating window of the deposit results.
(D) The towers. The metric is the stored only channel between towers. The decay of the scalar curvature is
    such a channel. Compute, from the stored content of each populated tower (mirror: a copy; the others: what
    is stored), the share of the stage's energy each tower receives, the temperature ratio xi and Delta N_eff,
    against pred.no-dark-radiation and synthesis.cold-mirror-needs-non-equilibrium-descent. Say what stored
    rule, if any, would make the shares unequal, without inventing one.
(E) The data. The predicted n_s, r and running for the N of (C), against the stored Planck import; and, as an
    exposure outside the store, against the newer combination of the pre-test.
(F) Standing and ledger. Each stored premise or conjecture the stage contradicts, weakens or makes moot, one by
    one: the dating conjecture, (P1) and (P2), (HD), (FS), the single frozen point fixed at the origin with
    w = -1, the Clausius route's (H3), the stored no-go results on the spectrum whose hypothesis "no mode leaves
    the Hubble length after the descent" would then be about a different event. Whether any stored structure
    fixes b (candidates to be listed BEFORE any is computed: the rung scale, the ceiling, the heavy neutrino
    scales, N, v/H, the Sakharov weights; a match found by trying several counts for nothing). What the record
    of op.descent-state-and-spectrum would say. Transport-essential, convenient or absent, for each clause.

## Kill conditions, registered before any computation (committed in this file before the attack round)
K1 (no stage). Under (A) and (E), for no sign and size of b does the stored equation have a solution with a
   stage of at least 60 e-folds joined to the late radiation field; or the sign that gives the stage makes the
   flat field unstable. Then the route is dead and the "Not done" item of the stored entity is closed negatively.
K2 (Premise (R)). The temperature at which the radiation field begins, computed in (C) from the stored content
   with the stated convention, exceeds the stored cap 7.3e8 GeV by more than a factor of 2 (above 1.46e9 GeV).
   Then the route contradicts Premise (R) with the stored untuned fit. Between 7.3e8 and 1.46e9 GeV: marginal,
   reported as that. The report then says what would have to give: (R), the cap, the coupling xi = 0, or the
   route.
K3 (the towers). The decay heats a second tower so that Delta N_eff exceeds the kill value stored in
   pred.no-dark-radiation (to be read from the entity before computing; if it stores none, 0.5). If the mirror
   is a copy and no stored rule distinguishes the shares, this fires.
K4 (the data). For the N of (C), n_s lies outside 0.9649 +- 3 x 0.0042, that is outside [0.9523, 0.9775], or r
   exceeds 0.036 (the bound from memory, BICEP/Keck 2021): dead against the stored record. Separately, as an
   exposure and not a kill: the distance from 0.9743 +- 0.0034; above 3 sigma it is reported as "refuted at
   face value by that combination, which the store has not imported".
K5 (the free number). Nothing stored fixes b. Then the amplitude is fitted with one new free number, and by the
   stored rule the route counts only for the index and the further numbers it predicts with no second choice.
   If a second number has to be chosen (N not fixed by (C), or the sign or the stage's start), the route gives
   no prediction and is reported as a family, like the one-parameter rows already in the ledger.
K6 (the premises). The stage contradicts a stored postulate (not only the dating conjecture). Then the route is
   available only at the price of that postulate, named, with the size of its future cone.
K7 (standard physics). Every clause is the literature's and no stored theorem is used beyond the stored
   equation. Then what is filed is filed as a costed standard mechanism, transport-absent, and the verdict on
   the transport principle is that it adds nothing here.
A clause that passes is reported with its label (proved / computed / argued).

## Not in scope
A new postulate, an imported entity or an assumes edge. Changing the status of any premise, the conventions or
the open-problem record: drafted in the findings files only. Extensions of the model (higher powers of the
curvature, added fields, non-minimal couplings chosen to fit) except to say in one line that they exist as
prior art. The conformal-phase reading of the conformal factor beyond the one line of the pre-test. Trans-
Planckian questions, the measure on initial data, eternal inflation.

## Imports
No new imported entity in this run. Pin stored Facts where they say what is needed at their stored version,
named as imported. Literature is prior art, flagged "read" or "from memory", never a premise. Formulas of the
literature that a result rests on enter only as named hypotheses of that result ((SR) for the spectrum, (DR)
for a decay rate not derived here), stated exactly, with the source and the flag.

## Targets
### TA (constructive, gate lock 0)
(A), (B), then (C) and (E). At most two entities, suggested shape: (1) the stage of the stored equation with
b != 0 (the sign, the stage, the join, what is initial data), with the spectrum under (SR), b from the stored
A_s, and the predicted numbers as functions of N; (2) the end of the stage for the stored content: the rate,
the temperature, N, the numbers, and the comparison with Premise (R). File only what reaches the standard of a
stored result. Write early in your findings file which stored results each clause uses, with their hypotheses
checked one by one, and which statements are prior art.
### TB (cross-pollinating and adversarial, gate lock 1)
1. K7 and novelty first: for each clause, the stored results that already say it (ids and clauses) and the
   literature statement it is. Report the searches.
2. (F) and K6 in full: the premise audit, postulate by postulate, with cones (limit 5000). Is (E) compatible
   with (FS)? Does a stage before the radiation field contradict (HD), (P1), (P2), the single frozen point, the
   w = -1 registration, the stored reading of N as fixed at the origin? Which stored results on the spectrum
   keep their statements and which change their subject?
3. (D) and K3: the towers. Read the stored content of each tower before computing. Try to save the route (a
   stored rule that makes the shares unequal) and try to kill it (equal shares for the mirror).
4. K1 and K2 adversarially: is the stage an artefact of (E)? Does the stored bound of clause (v) or anything
   else forbid joining it to radiation? Can the temperature be lowered below the cap within the stored content
   (conformal coupling of the doublets instead of the tree-level xi = 0, decay through the anomaly only), and
   what does each cost; does direct production of heavy neutrinos by the decay defeat the purpose of (R) even
   below the cap?
5. K5: the candidates for b, listed before computing, then computed once each.
6. Read TA's findings file midway; write what TA must answer under "For TA".
TB files at most one entity (the tower obstruction, or the premise audit if it reaches the standard of a stored
result), or none.

## How results are filed in this run
The run lands as one pull request, so you write directly into the store, but only inside new folders you own:
`store/claims/<your-new-id>/` with `entity.md`, `proof-main.tex`, `check.py` (and `coverage.yaml` if the
recent entities have one; copy their structure). Copy the structure of a recent AI-contributed entity exactly,
for example store/claims/synthesis.trace-anomaly-leaves-no-exact-radiation-field-at-a-tame-wall/ or
store/claims/synthesis.band-data-of-the-descent-two-models-against-the-postulates-and-later-sources-on-a-scope/.
`extraction.open_problem: op.descent-state-and-spectrum`. `proposed_by: {kind: ai, session:
2026-12-20-anomaly-stage}`, `ai_involved: 'yes'`, credit `Leon Butler` (direction) and `Claude Fable 5.2`
(proposal, proof and drafting), source `run 2026-12-20-anomaly-stage`. Pin premises as `id@version` under
`derivations[].uses` and call `premise("id")` inside each check function for each premise it relies on. Status
`proved` only with a complete proof; otherwise `conjectured`, every clause labelled proved / computed / argued.
Do NOT add `assumes` edges: a postulate or hypothesis the result needs is named in the statement and listed as
a decision for Leon.

You must not: edit any other store file; edit `store/open_problems.yaml` or `store/conventions.md` (write the
proposed text in your findings file); create postulate or imported entities or `assumes` edges; change the
status of any existing entity; run git commit, push, checkout, stash or reset; run the full-store
`python -m tp check`; spawn agents; kill processes; touch anything outside LAB except
/home/claude/scratch/<your-name>/.

Scratch scripts: colony/runs/2026-12-20-anomaly-stage/work/<your-name>/.
Findings: colony/runs/2026-12-20-anomaly-stage/findings/attack-<your-name>.md, written early (routes, choice,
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
- Derive in GA inside the entity where the proof is short; literature is prior art, never a premise, unless it
  is a stored imported Fact that you pin and name as imported.
- No em dashes. Never "honest"/"honestly", never "load-bearing". Q(v) for the square of a vector. Macros only
  from store/notation.yaml. No agent, run or method names in store text.
- Theorem/Proof only for what is proved in the entity; every hypothesis named in the formal statement. A
  conditional result names its hypotheses in its title or one-liner.
- check.py: exact arithmetic only (Fractions, GA.py, lib/gtg.py). No floats, no true division on ints, no
  math/random. Functions return bool and report through `GA.check(label, ok)`. Analytic estimates go in the
  proof text; the check pins exact instances and rational enclosures of the quoted numbers.
- Title at most 90 characters, a name for the result and not its statement.
- Transport-essential / convenient / absent stated in the entity, with the reason. Say it plainly either way.
- The stage is called what it is. Do not write that the transport principle explains, derives or predicts it.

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
- The last three registered ideas came out as known structure restated. Here that is expected and said at the
  start: the question is not novelty but whether the stored premises admit the mechanism and at what price.
