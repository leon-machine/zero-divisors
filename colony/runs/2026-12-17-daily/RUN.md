# Run 2026-12-17-daily: what is specific to this run

LAB = /home/claude/zero-divisors (branch run/2026-12-17-daily, off main at 84b8ac16: the pull requests of days
1 to 3, #86, #90 and #91, are all merged, so this run is not stacked). Session name: 2026-12-17-daily. Credit
model: Claude Fable 5.2. Read colony/BRIEF.md and colony/POLICIES.md first. This file overrides them where they
differ.

## Request
Leon, 13 December 2026: "For the next three weeks set up a daily task to tackle outstanding problems and new
ideas in the physics graph. Tackle 3 ideas at a time. Look for promising routes, cross-pollinations, and
consider ideas from outside the graph. Work towards resolving the biggest, most impactful ideas long term. The
usual validation should occur and pull requests created."

This is day 4 of the campaign (log: colony/runs/daily-campaign.md). Pull requests #86, #90 and #91 were merged
without a comment of Leon's that answers a decision (the one comment on #91 is a note on the CI). So none of
the open decisions is applied here, and nothing in this run may depend on one of them being taken either way.

Any sound route is wanted (Leon, 3 to 4 December): standard physics that turns a premise or an open step into
a theorem is a result, labelled transport-absent. A fired kill condition, a counter-model, or a proof that a
target cannot be reached from stated premises is a result too. Candour over enthusiasm: a route that reduces a
premise to another hypothesis without removing it is filed as "reduced, not derived".

## The three ideas, and why these
Ranking of the threads: colony/runs/daily-campaign.md (kept). Days 1 to 3 took threads 1, 2, 1; 1, 1, 2;
1, 3, 2+3. Today: the two recorded next steps of thread 1 (the Einstein half, first in line since day 3 and
untouched there; the storey half, where two exact computations are what decision 1 of day 3 waits for), and
the first step on thread 6 (the matter asymmetry, on Leon's list of the big problems and untouched so far),
taken as an idea from outside the graph: the standard rate of lepton-number violation by exchange of a heavy
neutral singlet, set against the stored seesaw and the stored cap on the reheating temperature.

I1. Einstein's cross term on a plane-fronted field, the step from the on-shell term to a delay, and model D's
    coefficient (a step on an open problem; continues day 2's I2; the published causality argument is prior
    art from outside the graph).
    Problem: op.einstein-from-the-field-theory, attack item of 30 November ("The bound on derivatives from the
    requirement of no signal outside the light cone") and the record's "Not done: the passage from that term
    to a delay, the term of Einstein's theory in the same normalisation".
    Stored: synthesis.delay-maps-across-a-plane-fronted-field-see-the-profile-and-its-fourth-derivatives-only
    (day 2: under Hypothesis (DL) a covariant delay map is f(b)(alpha + alpha' J_N) + (gamma + gamma' J_N)
    D^4 f(b)); synthesis.source-of-the-gravitational-field-what-the-helicity-two-mode-fixes-and-four-models
    (model D, clause (viii): the bilinear part of its self-source at p = k1 + k2);
    synthesis.second-order-stress-of-the-first-order-gravitational-field and
    synthesis.self-coupling-in-the-frame-map-is-a-taylor-identity-of-the-polynomial-density (Einstein's second
    order). Working notes, unrefereed: colony/runs/2026-12-15-daily/work/A/i2_modelD_delay.py (model D's
    on-shell term on the two polarisations: a trace-free map of the fourth power of the transverse momentum).
    Why: (DL) is a hypothesis for every theory, and the one theory where the answer is known has not been run
    through the same computation. If Einstein's cross term in that normalisation is a multiple of the
    identity, (DL)'s classification passes the test it could have failed, the normalisation is fixed, and
    model D's coefficient becomes a number that can be set against Einstein's delay. That is the piece of the
    route "the series' own causality requirement replaces part of (Q')" that is computable in a day.
    Claims to test. (a) Einstein's theory in Gauge Theory Gravity at second order (the stored second-order
    stress, or the quadratic part of the stored Einstein map): the part bilinear in a plane-fronted component
    h_s(a) = f chi(u) (a.k) k (one Fourier component, as in the day 2 script) and a wave of the two free
    directions at null momentum l, paired with the two free directions at the outgoing null momentum p, on
    shell. Expected under (DL): a multiple of the identity of the two directions, proportional to (k.l)^2 and
    to the profile's component, with no trace-free part. (b) The step from the on-shell term to a delay,
    in geometric algebra: the linear equation for the wave on the plane-fronted field, a thin front, the
    first-order transport across it; what is done with the term in the derivative of the front function; the
    result as a linear map of the two free directions, the same normalisation for Einstein's theory and for
    model D. (c) Model D's delay map: Einstein's f(b) times the identity plus an exact rational coefficient
    times D^4 f(b), with the length of model D; for the logarithmic profile, the impact parameter at which the
    trace-free part equals the difference of Einstein's delay from its value at a reference impact parameter.
    (d) Whether the term is invariant under the first-order displacements and rotations of the two gauge
    fields (the affine freedom of the profile aside). (e) The verdict for (Q'), stated with its hypotheses:
    what a requirement of no signal outside a named cone would say about model D, and what is still missing
    (the cone, by decision 1 of day 2, is not chosen; the regime where an advance is resolvable).

I2. The storey against the free first-order curvature: the explicit map on the lowest states, the ratio of the
    two constants of the invariant form, and the match with the form of hypothesis (AF) (a step on an open
    problem; continues day 3's I1).
    Problem: op.gravitational-field-at-null-momentum, open item "a derivation of (TT)". Day 3
    (synthesis.storey-helicity-modules-are-simple-and-are-the-tube-point-levels-of-the-free-first-order-
    curvature) reduced hypothesis (SQ) to (H5), the existence of states, "with completeness, the ratio of the
    two constants and the match with the form of (AF) not shown". Decision 1 of day 3 (put the storey premise
    forward as the candidate source of the existence of states) is recommended "after the two computations".
    Stored: that entity; synthesis.conformal-action-on-the-free-first-order-curvature-and-the-energy-levels-
    of-a-tube-point (the maps C_t, the spaces V_{+I_4}, V_{-I_4}, one free real constant per sign);
    synthesis.premise-tt-reduced-to-free-field-states-of-positive-norm-on-the-free-first-order-curvature
    ((AF): a positive form on the two transverse trace-free directions at each null momentum, constant
    weights, a vector annihilated by the positive-frequency parts); field-theory.fock-space-maxwell-modes and
    field-theory.twistor-attachment (helicity one, the comparison case).
    Why: these are the two exact computations between the day 3 result and a statement Leon can decide on.
    If the ratio is fixed by a stored map and the invariant form is the form of (AF), then the storey premise
    of day 1 carries exactly the positive norm that (AF) asks for, with no constant left; if not, the storey
    premise must supply a constant or a weight, and the decision changes.
    Claims to test. (a) The explicit map from the five lowest states of each of the storey's helicity-two
    modules to the lowest level of the matching tube-point space, extended to the next level and checked to
    intertwine all fifteen generators there (the day 3 match is through a uniqueness lemma; no map is
    written). (b) The two constants: is there a stored map (the reflection of e_-, the reciprocal, a stored
    conjugation of the attachment, the reversal of the transverse orientation) that exchanges V_{+I_4} and
    V_{-I_4}, commutes with enough of the conformal algebra to carry one invariant form to the other, and so
    fixes the ratio; its exact value, or a proof that every stored candidate leaves it free. (c) The match
    with (AF): the invariant form on the tube-point spaces written on plane waves (the two-point function of
    the curvature at two tube points, or the reproducing kernel of the levels), against the form (AF) puts on
    the two directions at each null momentum: equal up to one constant when the curvature is written through
    the first-order field (the factor of the fourth power of the momentum between the field and its
    curvature accounted for), or the exact mismatch. (d) The same computations at helicity one, against the
    stored Maxwell modes. (e) What is then left between the storey premise and (AF), named.

I3. Hypothesis (W) of the stored inheritance theorem: the rate at which exchange of a virtual heavy neutral
    singlet changes B - L, against the expansion rate, on the stored seesaw (an idea from outside the graph:
    the standard treatment of lepton-number violation of second order in the Majorana element; first step on
    thread 6).
    Problem: op.matter-asymmetry-origin, attack items (b) and (W): "Premise (R) does not imply that they are
    slow: it takes the heavy singlets out of the plasma, not their exchange. The standard estimate, cited from
    memory and not stored, puts the rate below the expansion rate for temperatures well under about 10^13 GeV.
    Compute it on the stored seesaw and state the bound on the reheating temperature, or record (W) as a
    premise."
    Stored: synthesis.conditional-inheritance-of-b-minus-l-and-the-conversion-coefficient-as-a-gram-ratio
    (hypotheses (W), (T), (Gr)); neutrino.r-descent-reheats-below-lower-heavy (Premise (R), a postulate);
    synthesis.untuned-fit-caps-lightest-heavy-neutrino (under (EW) and a representative untuned fit the
    lightest heavy neutrino is below 7.3 x 10^8 GeV, so under (R) the descent reheats below that);
    neutrino.seesaw-what-gauge-invariance-proves-what, neutrino.rank-one-seesaw-ordering-sum-double,
    pred.neutrino-mass-sum-floor, quantity.heaviest-neutrino-mass (the light masses); standard-model.majorana-
    element; the stored tree-level amplitudes of the field theory in the spacetime algebra (search for them).
    Why: (W) is one of three unstored hypotheses of the inheritance theorem. If the rate on the stored seesaw
    is slow for every reheating temperature that (R) and the stored cap allow, (W) stops being an independent
    hypothesis on that branch and becomes a consequence of stored statements and standard physics; if not,
    the result is the bound on the reheating temperature and (W) stays, with its number. Either way item (b)
    of the record ("is Premise (R) needed for the inheritance or only sufficient") gets a quantitative answer.
    Claims to test. (a) At energies far below the heavy masses the exchange is one term of second order in the
    Majorana element, with the stored light mass map m as coefficient; in the spacetime algebra, the
    amplitudes of the two classes of processes that change lepton number by two (a lepton doublet and a rung
    doublet to their conjugates; two lepton doublets to two rung doublets) and their cross-sections, summed
    over flavours, as an exact rational multiple of Tr(m m~)/(pi v^4), with the convention for v stated
    against the stored one. (b) The rate per lepton doublet in a plasma at temperature T, with stated
    statistics (classical statistics give an exact rational multiple of powers of pi; say what quantum
    statistics change, as a bound), and the ratio to the stored expansion rate: Gamma_W/H = T/T_W, with T_W
    enclosed between exact rationals from the stored masses, the stored Planck mass and a stated number of
    plasma degrees of freedom. (c) Under (R) and the stored cap: the total change of B - L after the descent
    is at most an exact rational fraction of the datum, so on that branch (W) follows; the same bound as a
    function of the reheating temperature without the cap. (d) Without (R): what the stored masses give for
    the on-shell processes (the ratio of the effective light mass of the lightest heavy singlet to the
    equilibrium mass), and whether (R) is needed or only sufficient; argued is acceptable here if labelled.
    (e) A comparison with the published rate, read in this session (for instance Buchmuller, Di Bari and
    Plumacher, "Leptogenesis for pedestrians", or Giudice, Notari, Raidal, Riotto and Strumia 2004; both from
    memory, to be found and read): prior art, not an import.

## Kill conditions, registered before any computation (committed in this file before the attack round)
I1.
K1.1 ((DL) fails for Einstein's theory). Einstein's on-shell cross term, in the normalisation in which model
     D's term was computed, has a part on the two polarisations that is not a multiple of the identity (a
     trace-free part, or a part along J_N), after the first-order gauge freedom is used. Then either the day 2
     classification does not apply to on-shell terms (say why: which of its hypotheses the on-shell term
     violates), or (DL) is false for Einstein's theory as worded; the result is that statement, and model D's
     coefficient is not filed as a delay.
K1.2 (gauge dependence). The on-shell term of either theory changes under a first-order displacement or
     rotation of the gauge fields by more than the affine change of the profile that the stored result
     allows. Then there is no invariant coefficient at this order; the result is the list of what is
     invariant.
K1.3 (the step to a delay fails). The equation for the wave across a thin front does not reduce to a
     first-order transport on the two free directions: the term in the derivative of the front function
     neither drops on shell nor is removed by a displacement, or the constrained components mix in at the same
     order. Then no delay map is defined at this order for that theory, (DL) is false for it as worded, and
     the result says what replaces it.
K1.4 (model D's coefficient vanishes or is not a delay). After the step of K1.3 the trace-free part of model
     D's map is zero, or it is of the same order as terms dropped in the thin-front limit. Then delays do not
     separate model D from Einstein's theory at this order, and the route of 30 November closes at second
     order.
K1.5 (proves too much; the method must be able to fail). Run through the same computation, a wave of helicity
     one (the stored Maxwell field on the first-order gravitational field, if the store has the coupling) or a
     scalar must show the common delay f(b) and nothing else; and stored model C (the fourth-order term with a
     massive mode) or any theory whose answer is known otherwise must not be reported as "identity only" if it
     is not. A computation that returns the identity for every input is not a test.
K1.6 (scope; criterion fixed now). Nothing here says "model D is excluded" or "(Q') is derived". The
     requirement of no signal outside the light cone names no cone beyond first order (decision 1 of day 2,
     unanswered). The title and one-liner say: Einstein's cross term computed, (DL) tested in one theory,
     model D's coefficient with its normalisation, under the hypotheses named. A delay is a statement about a
     thin front and a wave of short wavelength; say whether the fourth-derivative term is resolvable in that
     regime, or that this is not decided.

I2.
K2.1 (the ratio is free). No stored map exchanges the two tube-point spaces while carrying one invariant form
     to a multiple of the other: every candidate fails to commute with a generator, reverses the sign of the
     energy, or is not stored. Then the two constants are independent as far as the store goes, the storey
     premise (or (AF)) must supply their ratio, and the result is the list of candidates with the exact reason
     each fails.
K2.2 (the form is not the form of (AF)). Written on plane waves, the invariant form of a tube-point space is
     not a constant multiple of the form of (AF) on the two directions once the curvature is expressed through
     the first-order field: the weight depends on the momentum beyond the stated power, or the form mixes the
     two directions. Then the storey's positive form is not the positive norm (AF) asks for; the result is the
     exact mismatch, and decision 1 of day 3 changes.
K2.3 (the explicit map contradicts the uniqueness lemma). The map written on the lowest level does not
     intertwine some generator at the next level, with the day 3 dictionary. Then either the dictionary or the
     map is wrong; nothing is filed until one exact computation says which, and if the day 3 dictionary is
     wrong that is the result (a correction of a stored entity is Leon's to accept: draft it, do not apply it).
K2.4 (circularity and hidden positivity). Any clause uses Premise (TT), hypothesis (AF), the storey premise
     of day 1 or the imported palatial relation as an input. Then it is named in the formal statement, the
     past cone is listed by id at limit 5000, and (TT) must not be in it.
K2.5 (proves too much). The same computations at helicity one must return the stored Maxwell form (the stored
     photon polarisation sum and its weight) and, if the stored Maxwell modes fix a ratio between the two
     helicities there, that ratio. A method that fixes a ratio at helicity two and contradicts the stored
     helicity-one case is wrong.
K2.6 (derived against reduced; criterion fixed now). (H5), the existence of states, is untouched by anything
     here, and completeness of the two spaces is not addressed. Title and one-liner must not say that (SQ) is
     constructed or that (AF) or (TT) is derived; they say what is computed and what remains.

I3.
K3.1 ((W) does not follow from (R) and the cap). T_W, with its exact enclosure, is below the stored cap
     7.3 x 10^8 GeV, or within a factor of ten of it (the margin covers quantum statistics, flavour and the
     number of plasma degrees of freedom). Then (W) is an independent hypothesis on the stored branch; the
     result is the bound on the reheating temperature and nothing more.
K3.2 (the store does not hold the coefficient). The amplitude needs something not stored: the light mass map
     is stored only through its eigenvalues or only on a rank-one branch, the normalisation of v or of the
     Majorana element is ambiguous by a factor that changes the bound, or the flavour sum needs mixing data
     that is not stored. Then each such input is a named hypothesis in the formal statement with the range it
     is varied over, and the bound is the worst case over that range.
K3.3 (statistics and the thermal average). The rate with classical statistics differs from the rate with
     quantum statistics by a factor that cannot be bounded by an exact rational in the proof text. Then the
     result is stated for classical statistics, labelled as such, and the verdict of K3.1 must hold with the
     margin of ten.
K3.4 (disagreement with the published rate). The coefficient found differs from the published one, read in
     this session and converted to the same conventions, by more than the stated difference of statistics and
     of the processes included. Then nothing is filed until the difference is traced to a line. If no paper
     can be read in session, the comparison is labelled "from memory" and carries no weight.
K3.5 (scope; criterion fixed now). The result is conditional on a thermal plasma after the descent (the
     theorem's hypothesis (T)), on the standard expansion law of a radiation plasma, and, for clause (c), on
     Premise (R) and the hypotheses of the stored cap (Premise (EW), a representative untuned fit). It does
     not prove the inheritance of B - L, and it says nothing of non-thermal injection or of (Gr). Title and
     one-liner name the conditions. Whether (W) is then struck from the theorem's list of hypotheses, and
     whether (R) is pinned, are Leon's decisions: (R) is a postulate, and no `assumes` edge is added here.
K3.6 (the spacetime-algebra standard). The amplitude is written with the stored Majorana element and the
     field theory's unit I_4 (rule U1), not with charge-conjugation matrices or a bare imaginary unit. If the
     cross-section cannot be reached that way in the day, the entity states the amplitude in the algebra and
     the phase-space and thermal integrals as ordinary scalar integrals (which need no declaration), and
     declares `outside_ga` only if a step is quoted in another formalism.

A clause that passes is reported with its label (proved / computed / argued). A fired kill condition is filed
as the result.

## Not in scope
Changing any existing entity, premise, convention or open-problem record: those are drafted in the findings
files under "What the maintainer would change, exactly" and "Decisions for Leon". The open decisions of pull
requests #83, #86 to #91. Any import: literature is prior art, read in session where it is described, and a
result that would have to be imported is listed as a decision for Leon and not filed. The unstored findings of
days 1 to 3 stay where they are; an entity of this run that needs one proves it inside itself.

## Targets
### A (constructive, gate lock 0)
One entity per idea at most, in this order of priority: I1, I3, I2. Build the claims (a) onward of each idea,
test every kill condition yourself, and file only what reaches the standard of a stored result. If an idea
fails, write why in the findings file; a clear account of a failure is a result of the run. Write each result
into your findings file when it is reached, not at the end: B reads that file midway.
### B (cross-pollinating and adversarial, gate lock 1)
For each idea, the kill conditions that are counter-models, obstructions or scope tests, and an independent
computation of the one number that matters. I1: Einstein's cross term by a second route (for instance the
exact plane-fronted solution, where the linear equation of a wave on it is known in closed form, against A's
second-order term), K1.2 (the gauge freedom), K1.5 (helicity one, a scalar, model C); read the four-dimensional
section of Camanho, Edelstein, Maldacena and Zhiboedov (WebSearch, then the ar5iv link it returns) and report
what it proves, under which hypotheses, and the regime of validity its critics state. I2: K2.1 (hunt the store
for every map that could exchange the two helicities: find_text for the reflection of e_-, the reciprocal, the
conjugations of the attachment), K2.5 (helicity one against the stored Maxwell modes), K2.4 (cones by id at
limit 5000). I3: read the published rate in session (WebSearch, then ar5iv) and convert it to the stored
conventions, independently of A; K3.2 (what exactly the store holds of the light mass map and of v, by id and
version), the on-shell side (clause (d)), and a search of the store for any result that already bounds the
washout (the stored leptogenesis result says "by Premise (R) against washout": what does its proof use?).
Search the store for results in other subjects that supply a premise, a technique or an obstruction
(search_claims, find_text, cone, neighbourhood). File at most two entities (a counter-model, an obstruction, a
scope theorem or an independent result that reaches the standard of a stored result), or none. Read A's
findings file midway; write what A must answer under "For A" in your findings file (the orchestrator relays).
Where A and B would file on the same idea, B files the adversarial half only if it is a separate theorem;
otherwise B's material goes to A through the findings file.

## How results are filed in this run
The run lands as one pull request, so you write directly into the store, but only inside new folders you own:
`store/claims/<your-new-id>/` with `entity.md`, `proof-main.tex`, `check.py` and `coverage.yaml` (copy the
structure of a recent AI-contributed entity exactly, for example
store/claims/synthesis.conformal-action-on-the-free-first-order-curvature-and-the-energy-levels-of-a-tube-point/).
`extraction.open_problem: <the idea's problem>`. `proposed_by: {kind: ai, session: 2026-12-17-daily}`,
`ai_involved: 'yes'`, credit `Leon Butler` (role: idea, direction and review) and `Claude Fable 5.2` (role:
proposal, proof and drafting, source: run 2026-12-17-daily). Pin premises as `id@version` under
`derivations[].uses` and call `premise("id")` inside each check function for each premise it relies on. A
stored result that is only compared with goes in `lineage.motivated_by`, not in `uses`, and no check calls
premise() on it: a pin used only for notation brings its whole past cone, so make the setting self-contained.
Status `proved` only with a complete proof and pinned premises; otherwise `conjectured`, every clause labelled
proved / computed / argued. Do NOT add `assumes` edges: a postulate or hypothesis the result needs is named in
the statement and listed as a decision for Leon. The entities of days 1 to 3 are on main and may be pinned at their stored versions.

You must not: edit any other store file; edit `store/open_problems.yaml` or `store/conventions.md` (write the
proposed text in your findings file); create postulate or imported entities or `assumes` edges; change the
status of any existing entity; run git commit, push, checkout, stash or reset; run the full-store
`python -m tp check` (the orchestrator's whole-store check is running for about two hours: leave it alone);
spawn agents; kill processes; touch anything outside LAB except /home/claude/scratch/<your-name>/.

Scratch scripts: colony/runs/2026-12-17-daily/work/<your-name>/.
Findings: colony/runs/2026-12-17-daily/findings/attack-<your-name>.md, written early (per idea: routes, choice,
which kill conditions you test and how, BEFORE computing) and kept current; it ends with "Kill conditions:
fired or not, each with its evidence", "Unexpected links", "Proposed text for the open-problem records",
"What the maintainer would change, exactly", "Next steps per thread" and "Decisions for Leon".

## Gates on your own entity
Two attackers share 2 CPUs and 8 GB with a whole-store check. Wrap every gate as
`flock /tmp/gate-<0|1>.lock <command>` (A lock 0, B lock 1) and keep scratch computations short and niced
(`nice -n 10`). A check that takes more than about two minutes under load is too slow for the store: shrink
it. GA.py at sixteen generators is slow: use a module of the algebra or a subalgebra where the statement allows.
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
  unit: the field theory's unit is I_4 (U1 of store/conventions.md), on a massive Dirac line the right unit;
  the conformal spinors' unit is right multiplication by I_6; where truly impossible declare `outside_ga` with
  the reason. Read the conventions' paragraphs "Where the unit stands" before writing a loop with a mass.
- Derive in geometric algebra inside the entity where the proof is short; literature is prior art, never a
  premise, unless it is a stored imported Fact that you pin and name as imported. Flag every piece of
  literature as "read in this session" (with what was read) or "from memory".
- No em dashes. Never "honest"/"honestly", never "load-bearing", never "clever". Q(v) for the square of a
  vector. Macros only from store/notation.yaml. No agent, run or method names in store text: the words "kill
  condition" and the labels K1.1 to K3.6 and I1 to I3 do not appear in entity.md, proof-main.tex, check.py or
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
- State a registered claim about a sign only against a stated reference.

## Standards
Candour over enthusiasm. If nothing reaches the standard of a stored result, file nothing and say so in the
findings file. Reply to the orchestrator at the end in at most 20 lines: what you filed (ids), labels, kill
conditions fired or not, decisions for Leon, next steps.

## Notes specific to this day
- All commands share 8 GB of memory with the whole-store check. Keep every scratch computation under 2 GB and
  under a few minutes; a computation of day 3 was killed at about 6 GB.
- WebFetch refuses constructed arxiv.org/abs URLs; ar5iv links returned by WebSearch work. A long paper is read
  in parts and paraphrased, not quoted.
- The cone tool truncates at its default limit and must be read by id at limit 5000. It returns a list.
- W215 (a proof that never cites a pinned premise) shows only in the store-wide layers 1 to 3: every pinned
  premise is cited with \claimref in the proof, or it is not pinned.
- An id that states a result is checked against what the entity proves: choose an id that names the subject
  of the result, not a verdict that the referee may change.
