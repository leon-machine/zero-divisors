# Fix round, run 2026-12-20-anomaly-stage

LAB = /home/claude/zero-divisors (branch run/2026-12-20-anomaly-stage). Role: fixer (colony/BRIEF.md). Apply every
fix the referee lists for your entity, in place, at every level (title, one-liner, lay, technical, formal,
proof, check, coverage). Rebut a point only with a computation. Run ONLY
`python3 colony/runcheck.py store/claims/<id>/check.py` (and `python -m tp.lint <id> --store store`, which is
quick); never check4, mutants or the store-wide check: the orchestrator reruns the gates centrally and returns
failures. No git state changes, no edits outside your own entities, no spawning, no killing processes. Write
colony/runs/2026-12-20-anomaly-stage/findings/fixes-<your name>.md: one line per referee point, what was changed
and where, with "check4: pending (orchestrator)". Reply in at most 10 lines.

Referee reports: verify/R1.md (E1, E2: for TA) and verify/R2.md (E3: for TB). Both verdicts are SOUND WITH
FIXES for every entity. Read the full report, not only the summary below.

## Already done by the orchestrator
E3 is renamed, as the referee asked (the stage dilutes deposits, not the decay). Its id is now
synthesis.decay-through-the-shared-metric-heats-a-mirror-copy-equally-and-the-stage-dilutes-earlier-deposits,
its folder is renamed, and the references to it in E1 and E2 are updated. TB: change the title to end
"earlier deposits diluted by the stage" and check every mention inside the entity.

## Orchestrator's rulings on the choices the referees left open
- E1 status: keep `proved` only by the referee's second option: move clause (iv) (the oscillating phase and the
  three numerical constants) out of the numbered proved clauses into the Reading, labelled argued, and remove
  "never joins the radiation field" from the one-liner as a flat statement. What may stay at statement level is
  what is proved: under (A) the constant C is a constant of the state (stored clause (iii)), so no term of the
  equation feeds the radiation; that the oscillation then persists with mean law a ~ t^(2/3) is argued, in the
  Reading. If that cannot be done cleanly, set the status to `conjectured` and say why in the fixes file.
- E2 status: `conjectured`, every clause labelled, since clause (iii) rests on two floating-point constants and
  (vi) on the bracket of (DR2). State in the entity which clauses are computed in exact arithmetic given the
  hypotheses (the comparison with the cap at the stored coupling is one) and which are not.
- The exposure against the newer combination of data: state both figures wherever it appears, the face-value
  distance and the source's own "about 2 sigma" for a direct fit, marked as not stored.
- The 0.5 fallback of K3 is a number of this run's registration, not of the store: remove it from E3.
- E3's hypothesis (G): rename and restate as the referee says, name (P1a), (P1c) and the common ceiling
  coupling as the stored postulates it carries, and drop the suggestion that it may follow from (P1a) alone.
- E3 cites E2 for N_0 and the temperature convention by \claimref (no uses edge) in place of "from memory".

## For TA (E1, E2): the referee's points, in short
E1: (1) status as ruled above; (2) "the start of the stage is free initial data which nothing in the series
supplies" at every level; (3) "every solution with H >= 0", stability only local when alpha > 0; (4) the count
60 to 60.28 is proved only at alpha = C = 0; (5) "a^2 Q is T^(1+f) up to the drift of N0"; (6) say that the
postulates in the past cone come in through whole-entity pins and that clauses (i) to (iii) use none of them.
E2: (1) redefine rho_o in (DR) as 3 Mbar^2 (mean H)^2 = (4/3) Mbar^2/t^2, matching the proof and c_R; (2) name
the split of hypotheses: (A) during the stage with the decay neglected there (argued, Gamma/H about 1e-12), or
(A) for the fermions and vectors only; (DR1) at xi = 0 and (DR2) both lie outside (A); (3) status as ruled, and
the formal (DR2) says its bracket spans two inconsistent readings of one source plus an estimate from memory;
(4) in (v): "reading T_desc as the temperature at which the radiation field begins", name Premise (EW) and the
representative untuned fit behind the cap, cite the cap entity at v2, cite the stored xi = 0 from
synthesis.no-single-curvature-coupling-serves-the-sakharov-zero-and-the-kasner-tilt; (5) name the assumption of
no entropy release (g_s from 116 to 43/11) and that g = 116 is one tower; (6) the exposure as ruled above;
(7) "if it thermalises at once (argued)" on the first heat.

## For TB (E3): the referee's points, in short
(1) (G) as ruled above, including that the mirror's fields are present during the decay and that the store
leaves open how the reversed-signature tower shares the connection; (2) (T)'s pin covers only a decay after the
descent; before it (T) is assumed: say so; (3) rename (Q) to (Qd): the stored premise (Q) is in the cone;
(4) clause (ii): replace "whatever a stage leaves, below e^(-4N)" as the referee words it; say the cap 0.3 is
from dark-matter.open-channels-their-costs v7 (xi < 0.448) and that pred.no-dark-radiation stores no number
(its kill threshold is one confirmed massless dark species, its observation Delta N_eff < 0.107); the epsilon
aside either says it holds without (R) to 2.4e-3 or goes; (5) reach: "any agent that satisfies (G)"; "26
e-folds, or 5 given (O), at the stated inputs, for charge carried by free fermions"; (6) never "contradicts"
for the asymmetry premise: it bounds where the deposit can sit and contradicts only together with the dating
conjecture; (7) cite E2 as above; (8) one-liner: "given (Qd) and the stated Hubble rates and temperatures".
